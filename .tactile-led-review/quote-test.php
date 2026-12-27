<?php
require __DIR__.'/quote.php';
function eq($a,$b,$label){if($a!==$b)throw new RuntimeException($label.' expected '.var_export($b,true).' got '.var_export($a,true));}
$base=['email'=>'visitor@example.test','contact'=>'no','model'=>'light-twin','diameter'=>3.5,'arc'=>180,'top'=>2.4,'bottom'=>0,'cx'=>0,'cz'=>0,'pitch'=>'p1.25','service'=>'spain','controller'=>'integration','spares'=>'0','warranty'=>'standard'];
$q=sw_quote_prepare($base);
eq($q['structure'],10899.91,'P2.5 reference');eq($q['total'],32793.51,'P1.25 and calibration');
$calls=[];$send=function($to,$subject,$body,$headers)use(&$calls){$calls[]=[$to,$subject,$body,$headers];return true;};
eq(sw_quote_deliver($q,'TEST',$send)['ok'],true,'Visitor email');eq(count($calls),1,'Info only message count');eq($calls[0][0],'visitor@example.test','Visitor recipient');
$q=sw_quote_prepare(array_replace($base,['arc'=>220,'pitch'=>'p0.9','contact'=>'yes']));eq($q['total'],149366.44,'220 P0.9 and calibration');
$calls=[];eq(sw_quote_deliver($q,'TEST',$send)['ok'],true,'Contact request');eq(count($calls),2,'Contact message count');eq($calls[1][0],'info@sim-worx.com','Sales recipient');
try{sw_quote_prepare(array_replace($base,['email'=>"a@b.com\r\nBCC: x@y.com"]));throw new RuntimeException('Invalid email accepted');}catch(InvalidArgumentException $e){}
try{sw_quote_prepare(array_replace($base,['top'=>1,'bottom'=>.8]));throw new RuntimeException('Invalid height accepted');}catch(InvalidArgumentException $e){}
$q=sw_quote_prepare(array_replace($base,['controller'=>'complete','spares'=>'5','warranty'=>'extended']));
eq($q['spareCount'],13,'Whole spare modules');eq($q['sparePrice'],1493.39,'Spare module price');eq($q['total'],37848.96,'Full options total');
eq($q['controllerProvisional'],true,'Controller provisional');eq($q['warrantyProvisional'],true,'Warranty provisional');
$q=sw_quote_prepare(array_replace($base,['spares'=>'custom','customSpares'=>7]));
eq($q['spareCount'],18,'Custom spares');eq($q['sparePrice'],null,'Custom spares POA');eq($q['total'],32793.51,'Priced subtotal');
try{sw_quote_prepare(array_replace($base,['spares'=>'custom','customSpares'=>101]));throw new RuntimeException('Invalid custom spares accepted');}catch(InvalidArgumentException $e){}
if(!str_contains(sw_quote_text($q,'TEST'),'Priced subtotal'))throw new RuntimeException('Missing POA quote notice');
foreach(['p2.5'=>4.0,'p2'=>3.4,'p1.86'=>3.0] as $pitch=>$minimum){
    $at=sw_quote_prepare(array_replace($base,['diameter'=>$minimum,'pitch'=>$pitch]));
    try{sw_quote_prepare(array_replace($base,['diameter'=>$minimum-.01,'pitch'=>$pitch]));throw new RuntimeException('Below recommended diameter accepted: '.$pitch);}catch(InvalidArgumentException $e){if(!str_contains($e->getMessage(),'recommended'))throw $e;}
}
echo "PASS: structure and package totals; info-only sends only to visitor; opt-in sends visitor plus sales; invalid inputs rejected.\n";
