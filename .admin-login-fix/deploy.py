import importlib.util,io,os,sys,hashlib,json,secrets,subprocess,re
from pathlib import Path
from urllib.request import urlopen,Request
ROOT='/htdocs';BASE='https://www.sim-worx.com';WORK=Path(os.environ.get('RUNNER_TEMP','/tmp'))/'sw-admin-login'
OUT=WORK/'payload';BACKUP=WORK/'rollback'
PAGES=['admin/index.html','admin/website-quotes.php']
spec=importlib.util.spec_from_file_location('brand',Path('.visual-brand-review/build.py'));brand=importlib.util.module_from_spec(spec);spec.loader.exec_module(brand)
def sha(b):return hashlib.sha256(b).hexdigest()
def get(path,base=BASE):return urlopen(Request(base+'/'+path,headers={'Cache-Control':'no-cache','User-Agent':'SimWorx-login-verifier'}),timeout=90).read()
def once(s,a,b):
 if s.count(a)!=1:raise ValueError('Expected once: '+a[:120])
 return s.replace(a,b,1)
def patch(name,s):
 if name.endswith('index.html'):
  s=once(s,'<html lang="en"><head>','<html lang="en"><head>\n<script>if(location.hostname==="www.sim-worx.com"){location.replace("https://sim-worx.com"+location.pathname+location.search+location.hash);}</script>')
  s=once(s,'<button data-view="builds">Build Updates</button>','<button data-view="builds">Build Updates</button><a href="/admin/website-quotes.php" style="display:block;color:#fff;padding:12px 14px;text-decoration:none">Website Quotes</a>')
  return s
 s=once(s,"session_name('SIMWORXQUOTEREGISTER');session_start(['use_strict_mode'=>1,'cookie_secure'=>true,'cookie_httponly'=>true,'cookie_samesite'=>'Strict','cookie_path'=>'/admin/website-quotes.php']);","session_name('SIMWORXQUOTEREGISTERV2');session_start(['use_strict_mode'=>1,'cookie_secure'=>true,'cookie_httponly'=>true,'cookie_samesite'=>'Lax','cookie_path'=>'/admin/']);")
 s=once(s,'function staff_verify(string $pin):bool {','function staff_verify_once(string $pin):?bool {')
 s=once(s,'return $code===200&&is_array($data)&&($data["ok"]??false)===true&&!isset($data["error"]);','if($code===0||$code>=500||($code===200&&!is_array($data)))return null;\n    return $code===200&&is_array($data)&&($data["ok"]??false)===true&&!isset($data["error"]);')
 s=once(s,"$error='';","function staff_verify(string $pin):bool {\n    $ok=staff_verify_once($pin);if($ok===null)$ok=staff_verify_once($pin);\n    if($ok===null)throw new RuntimeException('Staff verification service is temporarily unavailable. Please try again.');\n    return $ok;\n}\n$error='';")
 s=once(s,"$pin=$_POST['pin']??'';if(!is_string($pin)||strlen($pin)>128||$pin===''||!staff_verify($pin))throw new RuntimeException('Access denied.');","$pin=$_POST['pin']??'';if(!is_string($pin)||strlen($pin)>128||trim($pin)===''||!staff_verify(trim($pin)))throw new RuntimeException('The staff PIN was not accepted.');")
 s=once(s,"catch(Throwable $e){$error='Unable to sign in. Check your existing staff PIN or try again later.';}","catch(Throwable $e){$message=$e->getMessage();$error=in_array($message,['The staff PIN was not accepted.','Staff verification service is temporarily unavailable. Please try again.','Please try again later.'],true)?$message:'Unable to sign in. Please reload and try again.';}")
 s=s.replace("header('Location: website-quotes.php');exit;","header('Location: /admin/website-quotes.php',true,303);exit;")
 s=once(s,'id="pin" name="pin" type="password" autocomplete="current-password"','id="pin" name="pin" type="password" inputmode="numeric" autocomplete="off"')
 return s
def put(d,n,b):p=d/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def prepare():
 OUT.mkdir(parents=True);BACKUP.mkdir(parents=True);m={'original':{},'payload':{},'protected':{}}
 with brand.connect() as f:
  for n in PAGES:
   b=brand.read(f,ROOT+'/'+n);put(BACKUP,n,b);m['original'][n]=sha(b);edited=patch(n,b.decode()).encode();put(OUT,n,edited);m['payload'][n]=sha(edited)
  for n in ['admin/admin.js','led-screen-configurator.html','projection-screen-configurator.html','website-quote-register-core.php']:m['protected'][n]=sha(brand.read(f,ROOT+'/'+n))
 subprocess.run(['php','-l',str(OUT/PAGES[1])],check=True)
 (BACKUP/'manifest.json').write_text(json.dumps(m))
def publish():
 m=json.loads((BACKUP/'manifest.json').read_text());done=[];temps=[]
 def stage(f,b):
  p=ROOT+'/admin/.sw-login-'+secrets.token_hex(10)+'.php';temps.append(p);f.storbinary('STOR '+p,io.BytesIO(b))
  if sha(brand.read(f,p))!=sha(b):raise ValueError('Staging mismatch')
  return p
 try:
  with brand.connect() as f:
   for n,h in m['original'].items():
    if sha(brand.read(f,ROOT+'/'+n))!=h:raise ValueError('Concurrent edit '+n)
   for n,h in m['payload'].items():
    p=stage(f,(OUT/n).read_bytes());f.rename(p,ROOT+'/'+n);temps.remove(p);done.append(n)
    if sha(brand.read(f,ROOT+'/'+n))!=h:raise ValueError('FTP mismatch '+n)
   for n,h in m['protected'].items():
    if sha(brand.read(f,ROOT+'/'+n))!=h:raise ValueError('Unrelated file changed '+n)
  for base in [BASE,'https://sim-worx.com']:
   h=get(PAGES[0],base);v=get(PAGES[1],base)
   if b'location.replace("https://sim-worx.com"' not in h or b'Website Quotes' not in h:raise ValueError('Dashboard not updated')
   if b'Enter your existing Sim-Worx staff portal PIN' not in v or b'<th>Email address</th>' in v:raise ValueError('Register not locked')
  print('VERIFIED: canonical dashboard redirect; private register locked, mobile PIN input, session fix.')
 except Exception:
  with brand.connect() as f:
   for n in reversed(done):
    if sha(brand.read(f,ROOT+'/'+n))!=m['payload'][n]:raise ValueError('Concurrent edit, rollback refused '+n)
    p=stage(f,(BACKUP/n).read_bytes());f.rename(p,ROOT+'/'+n);temps.remove(p)
   for p in temps:
    try:f.delete(p)
    except Exception:pass
  raise
if __name__=='__main__':{'prepare':prepare,'publish':publish}[sys.argv[1]]()
