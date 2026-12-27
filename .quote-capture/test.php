<?php
declare(strict_types=1);
$_SERVER['DOCUMENT_ROOT']=sys_get_temp_dir().'/swqr-test-'.bin2hex(random_bytes(6)).'/htdocs';mkdir($_SERVER['DOCUMENT_ROOT'],0700,true);
require $argv[1];
function sw_quote_text(array $q,string $ref):string{return 'Quote '.$ref.' contact '.$q['contact'];}
function check($v,$label){if(!$v)throw new RuntimeException($label);}
$q=['email'=>'verification@example.test','contact'=>'no','model'=>'Light twin','diameter'=>4,'arc'=>180,'total'=>12000];$sent=[];
$send=static function($to,$sub,$body,$headers)use(&$sent){$sent[]=[$to,$sub,$body];return true;};
$r=swqr_deliver($q,'20261227-ABCDEF12','LED',$send);check($r['ok']&&count($sent)===2,'both email calls');check($sent[0][0]===$q['email']&&$sent[1][0]==='info@sim-worx.com'&&str_contains($sent[1][1],'INFO ONLY'),'info-only copy');
$q['contact']='yes';$r=swqr_deliver($q,'20261227-ABCDEF13','projection',$send);check($r['ok']&&str_contains($sent[3][1],'CONTACT REQUEST'),'opt-in copy');
$r=swqr_deliver($q,'20261227-ABCDEF14','LED',static fn($to,$sub,$body,$headers)=>false);check(!$r['ok'],'mail failure response');
$rows=swqr_entries();check(count($rows)===3,'all captured');$by=array_column($rows,null,'reference');check($by['20261227-ABCDEF12']['customerMail']==='accepted'&&$by['20261227-ABCDEF12']['contact']==='no','info-only stored');check($by['20261227-ABCDEF14']['customerMail']==='failed','failure stored');
check(!str_starts_with(swqr_dir(),$_SERVER['DOCUMENT_ROOT'].'/'),'outside public root');echo "PASS: opt-in, info-only, failures, private persistence\n";
