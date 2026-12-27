<?php
declare(strict_types=1);
function swqr_dir(): string {
    $root=realpath($_SERVER['DOCUMENT_ROOT']??'');
    if(!$root||$root==='/')throw new RuntimeException('Quote register unavailable.');
    $dir=dirname($root).'/simworx-website-quote-register';
    if(is_link($dir)||(!is_dir($dir)&&!@mkdir($dir,0700,true)&&!is_dir($dir)))throw new RuntimeException('Quote register unavailable.');
    $real=realpath($dir);
    if(!$real||$real===$root||str_starts_with($real,$root.'/')||!is_writable($real))throw new RuntimeException('Quote register unavailable.');
    @chmod($real,0700);
    return $real;
}
function swqr_write(array $entry): void {
    $ref=$entry['reference'];
    if(!preg_match('/^\d{8}-[A-F0-9]{8}$/D',$ref))throw new RuntimeException('Invalid quote reference.');
    $dir=swqr_dir();$file=$dir.'/'.$ref.'.json';
    if(is_link($file))throw new RuntimeException('Quote register unavailable.');
    $json=json_encode($entry,JSON_THROW_ON_ERROR|JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES);
    $tmp=$dir.'/.tmp-'.bin2hex(random_bytes(16));
    $f=@fopen($tmp,'xb');if(!$f)throw new RuntimeException('Quote register unavailable.');
    @chmod($tmp,0600);
    try{if(fwrite($f,$json)!==strlen($json)||!fflush($f))throw new RuntimeException('Quote register unavailable.');}
    finally{fclose($f);}
    if(!@rename($tmp,$file)){@unlink($tmp);throw new RuntimeException('Quote register unavailable.');}
}
function swqr_record(array $q,string $ref,string $type):array {
    $entry=['reference'=>$ref,'created'=>gmdate('c'),'type'=>$type,'email'=>$q['email'],'contact'=>$q['contact'],'model'=>$q['model'],'diameter'=>$q['diameter'],'arc'=>$q['arc'],'total'=>$q['total'],'quote'=>sw_quote_text($q,$ref),'customerMail'=>'pending','staffMail'=>'pending'];
    swqr_write($entry);return $entry;
}
function swqr_deliver(array $q,string $ref,string $type,callable $send):array {
    // Persist before attempting either email; no successful submission can be unrecorded.
    $entry=swqr_record($q,$ref,$type);
    $headers="From: SIM-WORX <info@sim-worx.com>\r\nReply-To: info@sim-worx.com\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8";
    $ok=$send($q['email'],'Sim-Worx '.$type.' estimate '.$ref,$entry['quote'],$headers);
    $entry['customerMail']=$ok?'accepted':'failed';swqr_write($entry);
    $tag=$q['contact']==='yes'?'CONTACT REQUEST':'INFO ONLY - DO NOT CONTACT';
    $body="WEBSITE QUOTE RECORD — ".$tag."\nCustomer email: ".$q['email']."\nCustomer mail submission: ".$entry['customerMail']."\n\n".$entry['quote'];
    $staff=$send('info@sim-worx.com','Website quote record | '.$type.' | '.$tag.' | '.$ref,$body,$headers);
    $entry['staffMail']=$staff?'accepted':'failed';swqr_write($entry);
    if(!$ok)return ['ok'=>false,'message'=>'Your estimate could not be emailed. Please try again.','reference'=>$ref];
    return ['ok'=>true,'message'=>$q['contact']==='yes'?'Your estimate has been submitted for email delivery and your contact request is recorded.':'Your estimate has been submitted for email delivery. No sales contact requested.','reference'=>$ref];
}
function swqr_entries():array{
    $entries=[];foreach(glob(swqr_dir().'/*.json')?:[] as $file){
      if(is_link($file)||!preg_match('/^\d{8}-[A-F0-9]{8}\.json$/D',basename($file)))continue;
      $data=json_decode((string)@file_get_contents($file),true);
      if(is_array($data)&&isset($data['reference'],$data['email'],$data['created']))$entries[]=$data;
    }
    usort($entries,static fn($a,$b)=>strcmp($b['created'],$a['created']));return $entries;
}
function swqr_limit(string $id,int $max,int $window):void{
    $file=swqr_dir().'/.limit-'.hash('sha256',$id);if(is_link($file))throw new RuntimeException('Not available.');
    $f=@fopen($file,'c+');if(!$f||!flock($f,LOCK_EX))throw new RuntimeException('Not available.');
    try{$d=json_decode(stream_get_contents($f),true);$now=time();if(!is_array($d)||($d['until']??0)<=$now)$d=['count'=>0,'until'=>$now+$window];
    if($d['count']>=$max)throw new RuntimeException('Please try again later.');
    $d['count']++;rewind($f);ftruncate($f,0);fwrite($f,json_encode($d));fflush($f);@chmod($file,0600);}
    finally{flock($f,LOCK_UN);fclose($f);}
}
