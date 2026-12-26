<?php
require __DIR__.'/quote.php';
function eq($a,$b,$label){if($a!==$b)throw new RuntimeException($label.' expected '.var_export($b,true).' got '.var_export($a,true));}
$base=['email'=>'visitor@example.test','contact'=>'no','model'=>'light-twin','diameter'=>3.5,'arc'=>180,'top'=>2.4,'bottom'=>0,'cx'=>0,'cz'=>0,'projectors'=>'ust','warp'=>'yes','enclosure'=>'open'];
$q=sw_quote_prepare($base);
eq($q['structure'],9000,'Structure');eq($q['total'],15000,'UST and warp');
$calls=[];$send=function($to,$subject,$body,$headers)use(&$calls){$calls[]=[$to,$subject,$body,$headers];return true;};
eq(sw_quote_deliver($q,'TEST',$send)['ok'],true,'Visitor email');eq(count($calls),1,'Info only message count');eq($calls[0][0],'visitor@example.test','Visitor recipient');
$q=sw_quote_prepare(array_replace($base,['arc'=>220,'projectors'=>'laser','contact'=>'yes']));eq($q['total'],22500,'220 laser and warp');
$calls=[];eq(sw_quote_deliver($q,'TEST',$send)['ok'],true,'Contact request');eq(count($calls),2,'Contact message count');eq($calls[1][0],'info@sim-worx.com','Sales recipient');
try{sw_quote_prepare(array_replace($base,['email'=>"a@b.com\r\nBCC: x@y.com"]));throw new RuntimeException('Invalid email accepted');}catch(InvalidArgumentException $e){}
try{sw_quote_prepare(array_replace($base,['top'=>1,'bottom'=>.8]));throw new RuntimeException('Invalid height accepted');}catch(InvalidArgumentException $e){}
$q=sw_quote_prepare(array_replace($base,['enclosure'=>'full']));
eq($q['enclosurePrice'],3000,'Enclosure price');eq($q['total'],18000,'UST, warping and enclosure total');
if(!str_contains(sw_quote_text($q,'TEST'),'Fully enclosed projection screen: EUR 3,000'))throw new RuntimeException('Enclosure missing from email');
try{sw_quote_prepare(array_replace($base,['enclosure'=>'invalid']));throw new RuntimeException('Invalid enclosure accepted');}catch(InvalidArgumentException $e){}
echo "PASS: structure and package totals; info-only sends only to visitor; opt-in sends visitor plus sales; invalid inputs rejected.\n";
