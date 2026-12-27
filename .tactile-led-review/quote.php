<?php
declare(strict_types=1);
function sw_led_tariff():array {return json_decode('{"pitches":{"p2.5":{"label":"P2.5","w":0.32,"h":0.16,"unit":42.74474352,"spareUnit":42.74474352},"p2":{"label":"P2","w":0.32,"h":0.16,"unit":50.75938293,"spareUnit":50.75938293},"p1.86":{"label":"P1.86","w":0.32,"h":0.16,"unit":54.766702634999994,"spareUnit":54.766702634999994},"p1.538":{"label":"P1.538","w":0.32,"h":0.16,"unit":73.467527925,"spareUnit":73.467527925},"p1.25":{"label":"P1.25","w":0.32,"h":0.16,"unit":114.87649821,"spareUnit":114.87649821},"p0.9":{"label":"P0.9","w":0.24,"h":0.12,"unit":260.475780825,"spareUnit":260.475780825}},"services":{"self":{"label":"Customer installation, software & warping","price":0,"description":"You supply the warp software and handle screen assembly and calibration. No Simworx service charge."},"spain":{"label":"Spain assembly & calibration — licence included","price":3500,"description":"Software licence, screen assembly, calibration and dismantling in Spain included. Shipping and export packing are additional."},"onsite":{"label":"Onsite installation & warping — licence included","price":5000,"description":"Screen assembly, software licence and image calibration at your site included. Shipping, flights, travel, accommodation and expenses are additional."}},"controller":{"complete":{"label":"Sim-Worx system controller","price":2226.29,"provisional":true},"integration":{"label":"Customer-supplied compatible controller","price":0,"provisional":false}},"warranty":{"standard":{"label":"Standard cover","price":0,"provisional":false},"extended":{"label":"5-year extended warranty","price":1335.77,"provisional":true}}}',true,512,JSON_THROW_ON_ERROR);}
function sw_led_layout(string $id,float $d,float $a,float $h):array {
    $t=sw_led_tariff()['pitches'][$id];$cols=max(1,(int)round(M_PI*$d*$a/360/$t['w']));$rows=max(1,(int)round($h/$t['h']));$count=$cols*$rows;
    return ['cols'=>$cols,'rows'=>$rows,'count'=>$count,'diameter'=>$cols*$t['w']*360/(M_PI*$a),'height'=>$rows*$t['h'],'area'=>$count*$t['w']*$t['h'],'price'=>round($count*$t['unit'],2)];
}
function sw_quote_prepare(array $p):array {
    $modelNames=['light-twin'=>'Light twin cockpit','helicopter'=>'H135 helicopter','fighter'=>'F16 Block 52','airliner'=>'Airbus A320','car'=>'Car / racing cockpit'];
    $tariff=sw_led_tariff();$pitches=$tariff['pitches'];$services=$tariff['services'];
    $email=$p['email']??null;
    if(!is_string($email)||strlen($email)>254||preg_match('/[\r\n]/',$email)||!filter_var($email,FILTER_VALIDATE_EMAIL))throw new InvalidArgumentException('Enter a valid email address.');
    $contact=$p['contact']??null;if(!in_array($contact,['yes','no'],true))throw new InvalidArgumentException('Select your contact preference.');
    $model=$p['model']??null;$pitch=$p['pitch']??null;$service=$p['service']??null;
    if(!is_string($model)||!isset($modelNames[$model])||!is_string($pitch)||!isset($pitches[$pitch])||!is_string($service)||!isset($services[$service]))throw new InvalidArgumentException('Choose valid configuration options.');
    $controller=$p['controller']??null;$spares=$p['spares']??null;$warranty=$p['warranty']??null;
    if(!is_string($controller)||!isset($tariff['controller'][$controller])||!is_string($spares)||!in_array($spares,['0','2','5','10','custom'],true)||!is_string($warranty)||!isset($tariff['warranty'][$warranty]))throw new InvalidArgumentException('Choose valid LED equipment options.');
    $custom=$spares==='custom';$percent=$custom?($p['customSpares']??null):(int)$spares;
    if(!is_int($percent)||$percent<($custom?1:0)||$percent>100)throw new InvalidArgumentException('Enter a spare percentage between 1 and 100.');
    $controllerChoice=$tariff['controller'][$controller];$warrantyChoice=$tariff['warranty'][$warranty];
    $numeric=[];foreach(['diameter'=>[2.5,6],'arc'=>[90,240],'top'=>[1,4],'bottom'=>[0,1.8],'cx'=>[-1.2,1.2],'cz'=>[-1.2,1.2]] as $k=>[$min,$max]){
      $value=$p[$k]??null;if(!is_int($value)&&!is_float($value))throw new InvalidArgumentException('Invalid screen dimensions.');
      if(!is_finite((float)$value)||$value<$min-0.000001||$value>$max+0.000001)throw new InvalidArgumentException('Dimensions outside the preview limits.');$numeric[$k]=max($min,min($max,(float)$value));
    }
    extract($numeric);if($top-$bottom<.799999)throw new InvalidArgumentException('The viewable height must be at least 0.8 m.');
    $recommendedMinimum=['p2.5'=>4.0,'p2'=>3.4,'p1.86'=>3.0,'p1.538'=>2.4,'p1.25'=>2.0,'p0.9'=>1.6];
    if($diameter+1e-8<$recommendedMinimum[$pitch])throw new InvalidArgumentException('Choose a pixel pitch recommended for the selected screen diameter.');
    $base=sw_led_layout('p2.5',$diameter,$arc,$top-$bottom);$actual=sw_led_layout($pitch,$diameter,$arc,$top-$bottom);
    $spareCount=(int)ceil($actual['count']*$percent/100-1e-9);$sparePrice=$custom?null:round($spareCount*$pitches[$pitch]['spareUnit'],2);
    return ['controller'=>$controllerChoice['label'],'controllerPrice'=>$controllerChoice['price'],'controllerProvisional'=>$controllerChoice['provisional'],'warranty'=>$warrantyChoice['label'],'warrantyPrice'=>$warrantyChoice['price'],'warrantyProvisional'=>$warrantyChoice['provisional'],'spareCount'=>$spareCount,'sparePercent'=>$percent,'sparePrice'=>$sparePrice,'email'=>$email,'contact'=>$contact,'model'=>$modelNames[$model],'diameter'=>$diameter,'arc'=>$arc,'top'=>$top,'bottom'=>$bottom,'cx'=>$cx,'cz'=>$cz,'actual'=>$actual,'structure'=>$base['price'],'pitch'=>$pitches[$pitch]['label'],'modifier'=>round($actual['price']-$base['price'],2),'service'=>$services[$service]['label'],'servicePrice'=>$services[$service]['price'],'total'=>round($actual['price']+$services[$service]['price']+$controllerChoice['price']+$warrantyChoice['price']+($sparePrice??0),2)];
}
function sw_quote_text(array $q,string $reference):string {
    $eur=static fn(float $n):string=>'EUR '.number_format($n,2,'.',',');$a=$q['actual'];
    return "SIM-WORX FLIGHT SIMULATORS\nLED SCREEN - INDICATIVE ESTIMATE\nReference: ".$reference."\n\n".
      "Cockpit reference: ".$q['model']."\nRequested diameter: ".number_format($q['diameter'],2)." m\nScreen arc: ".$q['arc']." degrees\nScreen top / bottom: ".$q['top']." / ".$q['bottom']." m\nCockpit offsets: ".$q['cx']." / ".$q['cz']." m\n".
      "Actual module diameter: ".number_format($a['diameter'],2)." m\nActual viewable height: ".number_format($a['height'],2)." m\nModules: ".$a['cols']." x ".$a['rows']." (".$a['count'].")\nViewable area: ".number_format($a['area'],2)." m2\n\n".
      "LED screen P2.5 reference: ".$eur($q['structure'])."\nPixel pitch ".$q['pitch']." modifier: ".$eur($q['modifier'])."\n".$q['controller'].": ".$eur($q['controllerPrice']).($q['controllerProvisional']?' (provisional estimate)':'')."\nSpare modules: ".$q['spareCount']." (".$q['sparePercent']."%): ".($q['sparePrice']===null?'POA':$eur($q['sparePrice']))."\n".$q['warranty'].": ".$eur($q['warrantyPrice']).($q['warrantyProvisional']?' (provisional estimate)':'')."\n".$q['service'].": ".$eur($q['servicePrice'])."\n\n".($q['sparePrice']===null?'Priced subtotal (custom spares extra): ':'Estimated total: ').$eur($q['total'])."\n\n".
      "NET of VAT, delivery, travel and expenses. Other hardware and final technical scope confirmed by quotation. Cockpit model is a planning reference only.\nContact preference: ".($q['contact']==='yes'?'Contact me - interested':'Info only - do not contact at this stage')."\n\nSim-Worx | info@sim-worx.com\n";
}
function sw_quote_deliver(array $q,string $ref,callable $send):array {
    $body=sw_quote_text($q,$ref);
    $headers="From: SIM-WORX <info@sim-worx.com>\r\nReply-To: info@sim-worx.com\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8";
    if(!$send($q['email'],'Sim-Worx LED estimate '.$ref,$body,$headers))return ['ok'=>false,'message'=>'Your estimate could not be emailed. Please try again.'];
    if($q['contact']==='yes'){
      $salesBody="VISITOR REQUESTED SALES CONTACT\nEmail: ".$q['email']."\n\n".$body;
      if(!$send('info@sim-worx.com','LED contact request '.$ref,$salesBody,$headers))return ['ok'=>true,'message'=>'Your estimate was sent, but the contact request could not be delivered. Please contact info@sim-worx.com.'];
      return ['ok'=>true,'message'=>'Your estimate and contact request have been sent.'];
    }
    return ['ok'=>true,'message'=>'Your estimate has been sent. No sales contact requested.'];
}
function sw_quote_limit(string $key,int $max,int $window):void {
    $dir=sys_get_temp_dir().'/simworx-tactile-led-quote-limit-v2';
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
session_name('SIMWORXTACTILELEDQUOTE2');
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
