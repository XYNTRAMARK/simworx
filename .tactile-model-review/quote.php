<?php
declare(strict_types=1);
function sw_quote_prepare(array $p):array {
    $modelNames=['light-twin'=>'Light twin cockpit','helicopter'=>'H135 helicopter','fighter'=>'F16 Block 52','airliner'=>'Airbus A320','car'=>'Car / racing cockpit'];
    $projects=['none'=>['No projectors',0],'ust'=>['UST HD - 3 projectors and mounts',3500],'laser'=>['Laser HD - 3 projectors and mounts',9000]];
    $services=['no'=>['No warping service',0],'yes'=>['Screen warping and configuration',2500]];
    $enclosures=['open'=>['Open screen',0],'full'=>['Fully enclosed projection screen',3000]];
    $email=$p['email']??null;
    if(!is_string($email)||strlen($email)>254||preg_match('/[\r\n]/',$email)||!filter_var($email,FILTER_VALIDATE_EMAIL))throw new InvalidArgumentException('Enter a valid email address.');
    $contact=$p['contact']??null;if(!in_array($contact,['yes','no'],true))throw new InvalidArgumentException('Select your contact preference.');
    $model=$p['model']??null;$projector=$p['projectors']??null;$warp=$p['warp']??null;$enclosure=$p['enclosure']??null;
    if(!is_string($model)||!isset($modelNames[$model])||!is_string($projector)||!isset($projects[$projector])||!is_string($warp)||!isset($services[$warp])||!is_string($enclosure)||!isset($enclosures[$enclosure]))throw new InvalidArgumentException('Choose valid configuration options.');
    $numeric=[];foreach(['diameter'=>[2.5,6],'arc'=>[90,240],'top'=>[1,4],'bottom'=>[0,1.8],'cx'=>[-1.2,1.2],'cz'=>[-1.2,1.2]] as $k=>[$min,$max]){
      $value=$p[$k]??null;if(!is_int($value)&&!is_float($value))throw new InvalidArgumentException('Invalid screen dimensions.');
      if(!is_finite((float)$value)||$value<$min-0.000001||$value>$max+0.000001)throw new InvalidArgumentException('Dimensions outside the preview limits.');$numeric[$k]=max($min,min($max,(float)$value));
    }
    extract($numeric);if($top-$bottom<.799999)throw new InvalidArgumentException('The viewable height must be at least 0.8 m.');
    $structure=(int)round(9000*($diameter/3.5)*($arc/180)*(($top-$bottom)/2.4));
    return ['email'=>$email,'contact'=>$contact,'model'=>$modelNames[$model],'diameter'=>$diameter,'arc'=>$arc,'top'=>$top,'bottom'=>$bottom,'cx'=>$cx,'cz'=>$cz,'area'=>M_PI*$diameter*$arc/360*($top-$bottom),'structure'=>$structure,'projectors'=>$projects[$projector][0],'projectorPrice'=>$projects[$projector][1],'warp'=>$services[$warp][0],'warpPrice'=>$services[$warp][1],'enclosure'=>$enclosures[$enclosure][0],'enclosurePrice'=>$enclosures[$enclosure][1],'total'=>$structure+$projects[$projector][1]+$services[$warp][1]+$enclosures[$enclosure][1]];
}
function sw_quote_text(array $q,string $reference):string {
    $eur=static fn(int $n):string=>'EUR '.number_format($n,0,'.',',');
    return "SIM-WORX FLIGHT SIMULATORS\nPROJECTION SYSTEM - INDICATIVE ESTIMATE\nReference: ".$reference."\n\n".
      "Cockpit reference: ".$q['model']."\nScreen diameter: ".number_format($q['diameter'],2)." m\nScreen arc: ".number_format($q['arc'],0)." degrees\nScreen top / bottom: ".number_format($q['top'],2)." m / ".number_format($q['bottom'],2)." m above floor\nViewable area: ".number_format($q['area'],1)." square metres\nCockpit offsets (left/right, forward/back): ".number_format($q['cx'],2)." m, ".number_format($q['cz'],2)." m\n\n".
      "Projection screen structure: ".$eur($q['structure'])."\n".$q['projectors'].": ".$eur($q['projectorPrice'])."\n".$q['warp'].": ".$eur($q['warpPrice'])."\n".$q['enclosure'].": ".$eur($q['enclosurePrice'])."\n\nEstimated total: ".$eur($q['total'])." (excludes VAT, shipping and installation)\n\n".
      "This is an indicative development estimate, not a binding quotation. Custom screen structure pricing is illustrative and final pricing and engineering suitability must be confirmed, including enclosure fit. Cockpit model is a planning reference, not included in the screen price.\nContact preference: ".($q['contact']==='yes'?'Contact me - interested':'Info only - do not contact at this stage')."\n\nSim-Worx | info@sim-worx.com\n";
}
function sw_quote_deliver(array $q,string $ref,callable $send):array {
    $body=sw_quote_text($q,$ref);
    $headers="From: SIM-WORX <info@sim-worx.com>\r\nReply-To: info@sim-worx.com\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8";
    if(!$send($q['email'],'Sim-Worx projection estimate '.$ref,$body,$headers))return ['ok'=>false,'message'=>'Your estimate could not be emailed. Please try again.'];
    if($q['contact']==='yes'){
      $salesBody="VISITOR REQUESTED SALES CONTACT\nEmail: ".$q['email']."\n\n".$body;
      if(!$send('info@sim-worx.com','Projection contact request '.$ref,$salesBody,$headers))return ['ok'=>true,'message'=>'Your estimate was sent, but the contact request could not be delivered. Please contact info@sim-worx.com.'];
      return ['ok'=>true,'message'=>'Your estimate and contact request have been sent.'];
    }
    return ['ok'=>true,'message'=>'Your estimate has been sent. No sales contact requested.'];
}
function sw_quote_limit(string $key,int $max,int $window):void {
    $dir=sys_get_temp_dir().'/simworx-tactile-quote-limit-v1';
    if(is_link($dir)||(!is_dir($dir)&&!@mkdir($dir,0700,true)&&!is_dir($dir))||!is_writable($dir))throw new RuntimeException('Quote service temporarily unavailable.');
    $path=$dir.'/'.hash('sha256',$key).'.json';if(is_link($path))throw new RuntimeException('Quote service temporarily unavailable.');
    $f=@fopen($path,'c+');if(!$f||!flock($f,LOCK_EX))throw new RuntimeException('Quote service temporarily unavailable.');
    try{@chmod($path,0600);$d=json_decode(stream_get_contents($f),true);$now=time();if(!is_array($d)||($d['until']??0)<=$now)$d=['count'=>0,'until'=>$now+$window];
      if($d['count']>=$max)throw new OverflowException('Too many quote requests. Please try again later.');
      $d['count']++;rewind($f);ftruncate($f,0);fwrite($f,json_encode($d));fflush($f);
    }finally{flock($f,LOCK_UN);fclose($f);}
}
if(PHP_SAPI==='cli')return;
header('X-Robots-Tag: noindex, nofollow, noarchive');header('Cache-Control: no-store');header('X-Content-Type-Options: nosniff');header('Referrer-Policy: same-origin');
$reply=static function(int $status,array $data):never{http_response_code($status);header('Content-Type: application/json; charset=utf-8');echo json_encode($data,JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES);exit;};
session_name('SIMWORXTACTILEQUOTE');
$sessionOK=@session_start(['use_strict_mode'=>1,'cookie_secure'=>true,'cookie_httponly'=>true,'cookie_samesite'=>'Strict','cookie_path'=>'/admin/']);
if($sessionOK&&(!isset($_SESSION['token'])||!isset($_SESSION['issued'])||time()-$_SESSION['issued']>3600)){$_SESSION['token']=bin2hex(random_bytes(32));$_SESSION['issued']=time();}
$quoteToken=$sessionOK?$_SESSION['token']:'';
if(($_GET['action']??'')==='capabilities'){$reply(200,['ok'=>$sessionOK&&function_exists('mail'),'quote'=>true,'contactPreference'=>true]);}
if(($_GET['action']??'')==='quote'){
    if(($_SERVER['REQUEST_METHOD']??'')!=='POST')$reply(405,['ok'=>false,'message'=>'Use the email quote form.']);
    if(!$sessionOK||!function_exists('mail'))$reply(503,['ok'=>false,'message'=>'Quote sending is temporarily unavailable.']);
    if(!in_array($_SERVER['HTTP_ORIGIN']??'',['https://www.sim-worx.com','https://sim-worx.com'],true))$reply(403,['ok'=>false,'message'=>'Please use the Sim-Worx quote form.']);
    if((int)($_SERVER['CONTENT_LENGTH']??0)>6000)$reply(413,['ok'=>false,'message'=>'Invalid quote request.']);
    $p=json_decode(file_get_contents('php://input',false,null,0,6001),true);
    if(!is_array($p)||!is_string($p['token']??null)||!hash_equals($quoteToken,$p['token'])||time()-$_SESSION['issued']<1||($p['website']??null)!=='')$reply(403,['ok'=>false,'message'=>'Please refresh the page and try again.']);
    try{
      $q=sw_quote_prepare($p);sw_quote_limit('ip:'.($_SERVER['REMOTE_ADDR']??'unknown'),5,600);sw_quote_limit('email:'.strtolower($q['email']),3,3600);
      $_SESSION['token']=bin2hex(random_bytes(32));$_SESSION['issued']=time();$next=$_SESSION['token'];session_write_close();
      $ref=gmdate('Ymd').'-'.strtoupper(bin2hex(random_bytes(4)));
      $result=sw_quote_deliver($q,$ref,static fn($to,$sub,$body,$headers)=>@mail($to,$sub,$body,$headers));
      $reply($result['ok']?200:503,$result+['token'=>$next]);
    }catch(InvalidArgumentException $e){$reply(422,['ok'=>false,'message'=>$e->getMessage()]);}
    catch(OverflowException $e){$reply(429,['ok'=>false,'message'=>$e->getMessage()]);}
    catch(Throwable $e){$reply(503,['ok'=>false,'message'=>'Quote sending is temporarily unavailable. Please try again.']);}
}
if(($_SERVER['REQUEST_METHOD']??'')!=='GET'&&($_SERVER['REQUEST_METHOD']??'')!=='HEAD')$reply(405,['ok'=>false,'message'=>'Use the configurator.']);
if($sessionOK)session_write_close();
?>
