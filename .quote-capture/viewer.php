<?php
declare(strict_types=1);
require_once __DIR__.'/../website-quote-register-core.php';
header('Cache-Control: no-store, private');header('X-Robots-Tag: noindex, nofollow, noarchive');header('X-Content-Type-Options: nosniff');header('Referrer-Policy: no-referrer');
header("Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'");
session_name('SIMWORXQUOTEREGISTER');session_start(['use_strict_mode'=>1,'cookie_secure'=>true,'cookie_httponly'=>true,'cookie_samesite'=>'Strict','cookie_path'=>'/admin/website-quotes.php']);
if(empty($_SESSION['csrf']))$_SESSION['csrf']=bin2hex(random_bytes(32));
function h($value):string{return htmlspecialchars((string)$value,ENT_QUOTES|ENT_SUBSTITUTE,'UTF-8');}
function staff_verify(string $pin):bool {
    $key='__SWQR_PUBLIC_API_KEY__';
    $url='https://euttubfvsrgkeiescsdm.supabase.co/functions/v1/staff-pin-admin';
    $json=json_encode(['pin'=>$pin,'action'=>'verify','payload'=>(object)[]],JSON_THROW_ON_ERROR);
    if(function_exists('curl_init')){
        $ch=curl_init($url);curl_setopt_array($ch,[CURLOPT_POST=>true,CURLOPT_POSTFIELDS=>$json,CURLOPT_HTTPHEADER=>['Content-Type: application/json','apikey: '.$key],CURLOPT_RETURNTRANSFER=>true,CURLOPT_CONNECTTIMEOUT=>5,CURLOPT_TIMEOUT=>12,CURLOPT_FOLLOWLOCATION=>false]);
        $body=curl_exec($ch);$code=curl_getinfo($ch,CURLINFO_RESPONSE_CODE);curl_close($ch);
    }else{
        $ctx=stream_context_create(['http'=>['method'=>'POST','header'=>"Content-Type: application/json\r\napikey: ".$key,'content'=>$json,'timeout'=>12,'ignore_errors'=>true,'follow_location'=>0]]);
        $body=@file_get_contents($url,false,$ctx);$code=0;foreach($http_response_header??[] as $line)if(preg_match('/^HTTP\/\S+ (\d{3}) /',$line,$m))$code=(int)$m[1];
    }
    $data=is_string($body)?json_decode($body,true):null;
    // Existing staff portal treats a valid 2xx JSON response to verify as success.
    return $code===200&&is_array($data)&&($data["ok"]??false)===true&&!isset($data["error"]);
}
$error='';
if(($_SERVER['REQUEST_METHOD']??'')==='POST'){
    if(!is_string($_POST['csrf']??null)||!hash_equals($_SESSION['csrf'],$_POST['csrf'])){http_response_code(403);exit('Please reload this page.');}
    if(isset($_POST['logout'])){$_SESSION=[];session_destroy();header('Location: website-quotes.php');exit;}
    try{
      swqr_limit('login:'.($_SERVER['REMOTE_ADDR']??'unknown'),5,900);swqr_limit('login-global',50,900);
      $pin=$_POST['pin']??'';if(!is_string($pin)||strlen($pin)>128||$pin===''||!staff_verify($pin))throw new RuntimeException('Access denied.');
      session_regenerate_id(true);$_SESSION['until']=time()+1800;$_SESSION['csrf']=bin2hex(random_bytes(32));header('Location: website-quotes.php');exit;
    }catch(Throwable $e){$error='Unable to sign in. Check your existing staff PIN or try again later.';}
}
$auth=($_SESSION['until']??0)>time();
$rows=[];if($auth){try{$rows=swqr_entries();}catch(Throwable $e){$error='Quote register unavailable.';}}
?><!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Website quote register | Sim-Worx</title><style>body{margin:0;font:15px Arial,sans-serif;background:#f4f5f7;color:#18232d}header{background:#111a23;color:white;padding:22px 5%}header b{color:#ffbf00}main{max-width:1250px;margin:24px auto;padding:0 18px}.card{background:white;border:1px solid #d5dbe0;border-radius:10px;padding:20px;margin-bottom:18px}label{display:block;margin:10px 0}input,button{font:inherit;border:1px solid #9da6ad;border-radius:5px;padding:10px}button{background:#ffbf00;color:#18232d;font-weight:bold;cursor:pointer}h1{margin:8px 0}p{line-height:1.5;color:#52616e}.table{overflow:auto}table{border-collapse:collapse;width:100%}th,td{padding:12px;border-bottom:1px solid #e3e7ea;text-align:left;white-space:nowrap}th{background:#f1f3f5}strong.yes{color:#176340}strong.no{color:#81500b}details{white-space:normal;max-width:380px}pre{white-space:pre-wrap;font:13px Arial,sans-serif}.error{color:#a01717}.top{display:flex;justify-content:space-between;gap:12px;align-items:center;flex-wrap:wrap}</style></head><body><header>SIM-WOR<b>X</b> / STAFF</header><main>
<?php if(!$auth):?><section class="card"><h1>Website quote register</h1><p>Enter your existing Sim-Worx staff portal PIN.</p><?php if($error):?><p class="error"><?=h($error)?></p><?php endif?><form method="post"><input type="hidden" name="csrf" value="<?=h($_SESSION['csrf'])?>"><label for="pin">Staff PIN</label><input id="pin" name="pin" type="password" autocomplete="current-password" required maxlength="128"> <button>Sign in</button></form></section>
<?php else:?><div class="top"><h1>Website quotes</h1><form method="post"><input type="hidden" name="csrf" value="<?=h($_SESSION['csrf'])?>"><button name="logout" value="1">Sign out</button></form></div><p>LED and projection quote requests, including info-only requests. “Accepted” means accepted by the website mail submission service, not confirmed inbox delivery. Only follow up where the visitor requested contact.</p><section class="card"><strong><?=count($rows)?> records</strong><?php if($error):?><p class="error"><?=h($error)?></p><?php endif?><div class="table"><table><thead><tr><th>Date (UTC)</th><th>Email address</th><th>Type</th><th>Contact preference</th><th>Estimate</th><th>Customer mail</th><th>Staff copy</th><th>Reference / details</th></tr></thead><tbody><?php foreach($rows as $q):?><tr><td><?=h(str_replace(['T','+00:00'],[' ',''], $q['created']))?></td><td><?=h($q['email'])?></td><td><?=h($q['type'])?></td><td><strong class="<?=$q['contact']==='yes'?'yes':'no'?>"><?=$q['contact']==='yes'?'Contact requested':'Info only — no contact'?></strong></td><td>€<?=h(number_format((float)$q['total'],2))?></td><td><?=h($q['customerMail'])?></td><td><?=h($q['staffMail'])?></td><td><details><summary><?=h($q['reference'])?></summary><pre><?=h($q['quote'])?></pre></details></td></tr><?php endforeach?></tbody></table><?php if(!$rows):?><p>No records yet.</p><?php endif?></div></section><?php endif?></main></body></html>
