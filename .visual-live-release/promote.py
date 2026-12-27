"""Promote LED V6 and projection V7 only; leave legacy APIs, navigation and assets alone."""
from pathlib import Path
import importlib.util, re, json, hashlib, io, os, sys, time, subprocess, secrets
from urllib.request import Request, build_opener, HTTPCookieProcessor
from urllib.error import HTTPError
from http.cookiejar import CookieJar

ROOT='/htdocs'
BASE='https://www.sim-worx.com'
OUT=Path(os.environ.get('RUNNER_TEMP','/tmp'))/'simworx-visual-live-release'
BACKUP=OUT/'rollback'
STAGED=OUT/'payload'
KINDS={
 'led':('led-screen-configurator.html','led-configurator-quote-v6.php',Path('tactile-led-review-output/simworx-tactile-led-review-v6.php'),Path('.tactile-led-review/quote.php'),'LED Screen Configurator & Quotation | SIMWORX','Configure your curved LED visual system, choose pixel pitch and equipment, and email an indicative estimate.','led-v6-tactile-live'),
 'projection':('projection-screen-configurator.html','projection-configurator-quote-v7.php',Path('tactile-model-review-output/simworx-tactile-cockpit-review-v7.php'),Path('.tactile-model-review/quote.php'),'Projection Screen Configurator & Quotation | SIMWORX','Configure your projection screen, projectors, enclosure and warping service, and email an indicative estimate.','projection-v7-tactile-live')
}
spec=importlib.util.spec_from_file_location('brand',Path('.visual-brand-review/build.py'))
brand=importlib.util.module_from_spec(spec);spec.loader.exec_module(brand)
def sha(b):return hashlib.sha256(b).hexdigest()
def replace(s,a,b):
 if s.count(a)!=1: raise ValueError('Expected exactly one occurrence of '+a[:90])
 return s.replace(a,b,1)
def extract(s,pattern):
 m=re.search(pattern,s,re.S|re.I)
 if not m:raise ValueError('Required public site chrome not present: '+pattern[:100])
 return m.group(0)
def get(url,opener=None):
 with (opener or build_opener()).open(Request(url,headers={'Cache-Control':'no-cache','User-Agent':'Simworx-public-release-verifier'}),timeout=90) as r:
  return r.read()
def prepare():
 BACKUP.mkdir(parents=True,exist_ok=False);STAGED.mkdir(parents=True,exist_ok=False)
 protected=['/index.html','/visual-systems.html','/assets/swx-menu-261223/menu.js','/assets/swx-menu-261223/mobile-native-261224.css','/assets/js/global-header-approved.js','/led-quote-submit.php','/projection-quote-submit.php']
 manifest={'original':{},'protected':{},'payload':{}}
 with brand.connect() as f:
  for kind,(page,api,*_) in KINDS.items():
   old=brand.read(f,ROOT+'/'+page)
   if sha(get(BASE+'/'+page))!=sha(old):raise ValueError('Public and FTP source differ: '+page)
   (BACKUP/page).write_bytes(old);manifest['original'][page]=sha(old)
   if api in {n for n,_ in f.mlsd(ROOT)}:raise ValueError('New public quote endpoint already exists: '+api)
  for p in protected:manifest['protected'][p]=sha(brand.read(f,ROOT+p))
 # Backups contain only previously public HTML, not credentials or quote data.
 for kind,(page,api,preview,quote,title,desc,version) in KINDS.items():
  old=(BACKUP/page).read_text()
  header=extract(old,r'<header class="global-header">.*?</header>')
  links=[extract(old,r'<link[^>]*href="/assets/css/global-header-approved\.css[^"]*"[^>]*>'),extract(old,r'<link[^>]*href="/assets/swx-menu-261223/menu\.css"[^>]*>'),extract(old,r'<link[^>]*href="/assets/swx-menu-261223/mobile-native-261224\.css"[^>]*>')]
  # Keep the actual shared site header/footer, and its cookie settings.
  footer_style=extract((BACKUP/'led-screen-configurator.html').read_text(),r'<style>\s*/\* SIMWORX shared global footer \*/.*?</style>')
  scripts=[extract(old,r'<script src="/assets/js/global-header-approved\.js[^"]*"[^>]*>\s*</script>'),extract(old,r'<script src="/assets/swx-menu-261223/menu\.js"[^>]*>\s*</script>')]
  src=preview.read_text();i=src.lower().find('<!doctype html>')
  if i<0:raise ValueError('Missing preview HTML')
  html=src[i:]
  if 'sw-mesh-data' not in html or 'sw-quote-form' not in html:raise ValueError('Preview shape changed')
  html=replace(html,'<meta name="viewport" content="<?php echo (($_GET["desktop"]??"")==="1")?"width=1280":"width=device-width, initial-scale=1, viewport-fit=cover"; ?>">','<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">')
  html=replace(html,'<meta name="robots" content="noindex,nofollow,noarchive">','<link rel="canonical" href="'+BASE+'/'+page+'"><meta name="description" content="'+desc+'">')
  html=re.sub(r'<title>[^<]+</title>','<title>'+title+'</title>',html,count=1)
  html=replace(html,'</head><body>', ''.join(links)+footer_style+'<script id="simworx-intelligence-tracking" defer src="/assets/js/simworx-intelligence-bootstrap-v2.js" data-configurator="'+kind+'" data-configurator-version="'+version+'"></script></head><body>'+header)
  html=replace(html,'<?php echo htmlspecialchars($quoteToken,ENT_QUOTES,\'UTF-8\'); ?>','')
  html=replace(html,"fetch(location.pathname+'?action=quote'","fetch('/"+api+"?action=quote'")
  # Request a fresh quote session token from the same-origin dedicated backend.
  marker="    $('#sw-quote-form').addEventListener('submit',async e=>{"
  html=replace(html,marker,"""    const publicQuoteEndpoint='/"""+api+"""';
    const sendButton=$('#sw-send'),quoteStatus=$('#sw-quote-status');
    sendButton.disabled=true;
    async function initQuote(){
      try{
        const r=await fetch(publicQuoteEndpoint+'?action=capabilities',{credentials:'same-origin',cache:'no-store'});
        const data=await r.json();if(!r.ok||!data.ok||!data.token)throw Error('Quote not available');
        $('#sw-quote-token').value=data.token;sendButton.disabled=false;quoteStatus.textContent='';
      }catch(e){quoteStatus.textContent='Email quote service temporarily unavailable. Please refresh to try again or contact info@sim-worx.com.';}
    }
    initQuote();
"""+marker)
  # Do not let stale development language appear in live text.
  html=html.replace('indicative development estimate','indicative estimate')
  html=replace(html,'</body></html>','<footer id="sw-global-footer" class="sw-global-footer"></footer><script src="/assets/js/global-footer.js"></script>'+''.join(scripts)+'</body></html>')
  # No PHP processing is required for the existing .html canonical URLs.
  if '<?php' in html or 'noindex,nofollow,noarchive' in html[:2000]:raise ValueError('Development-only HTML remains')
  (STAGED/page).write_text(html)
  php=quote.read_text()
  php=replace(php,"'cookie_path'=>'/admin/'","'cookie_path'=>'/'")
  php=re.sub(r"session_name\('[^']+'\);","session_name('SIMWORXPUBLIC"+kind.upper()+"QUOTE');",php,count=1)
  php=replace(php,"['ok'=>$sessionOK&&function_exists('mail'),'quote'=>true,'contactPreference'=>true]","['ok'=>$sessionOK&&function_exists('mail'),'quote'=>true,'contactPreference'=>true,'token'=>$quoteToken]")
  php=php.replace('indicative development estimate','indicative estimate')
  # Endpoint remains non-indexable, validates origin, session and configuration.
  (STAGED/api).write_text(php);subprocess.run(['php','-l',str(STAGED/api)],check=True)
  for name in (page,api):manifest['payload'][name]=sha((STAGED/name).read_bytes())
 (BACKUP/'manifest.json').write_text(json.dumps(manifest,indent=2))
 print('Prepared both canonical pages and dedicated quote endpoints; original public HTML backed up and checksummed.',flush=True)

def endpoint_check(api):
 # Real HTTP session readiness and request validation, without sending an email.
 opener=build_opener(HTTPCookieProcessor(CookieJar()))
 data=json.loads(get(BASE+'/'+api+'?action=capabilities',opener))
 if not data.get('ok') or not data.get('token'):raise ValueError('Endpoint not ready: '+api)
 time.sleep(1.2)
 invalid={'token':data['token'],'website':'','email':''}
 try:
  with opener.open(Request(BASE+'/'+api+'?action=quote',data=json.dumps(invalid).encode(),headers={'Origin':BASE,'Content-Type':'application/json','User-Agent':'Simworx-public-release-verifier'}),timeout=60) as r:raise ValueError('Invalid quote accepted: '+api)
 except HTTPError as e:
  if e.code!=422 or 'valid email' not in json.loads(e.read()).get('message',''):raise ValueError('Quote validation/session check failed: '+api+' HTTP '+str(e.code))
 print('Verified quote session and safe rejection of invalid input:',api,flush=True)

def publish():
 manifest=json.loads((BACKUP/'manifest.json').read_text())
 for group,path in [('original',BACKUP),('payload',STAGED)]:
  for name,expected in manifest[group].items():
   if sha((path/name).read_bytes())!=expected:raise ValueError('Checksum mismatch '+name)
 changed=[];new=[];temps=[]
 def verify_protected(f):
  for p,h in manifest['protected'].items():
   if sha(brand.read(f,ROOT+p))!=h:raise ValueError('Protected file changed: '+p)
 def upload(f,name,data):
  tmp=ROOT+'/.swx-visual-release-'+secrets.token_hex(8)+('-stage.php' if name.endswith('.php') else '-stage.html')
  temps.append(tmp);f.storbinary('STOR '+tmp,io.BytesIO(data))
  if sha(brand.read(f,tmp))!=sha(data):raise ValueError('Staged upload hash mismatch '+name)
  return tmp
 def rollback():
  with brand.connect() as f:
   for name in reversed(changed):
    tmp=upload(f,name,(BACKUP/name).read_bytes());f.rename(tmp,ROOT+'/'+name);temps.remove(tmp)
    if sha(brand.read(f,ROOT+'/'+name))!=manifest['original'][name]:raise ValueError('ROLLBACK HASH FAILED '+name)
   for name in reversed(new):f.delete(ROOT+'/'+name)
   for tmp in list(temps):
    try:f.delete(tmp)
    except Exception:pass
  print('Rollback verified: both original public pages restored.',flush=True)
 try:
  with brand.connect() as f:
   verify_protected(f)
   for name,h in manifest['original'].items():
    if sha(brand.read(f,ROOT+'/'+name))!=h:raise ValueError('Live source changed since backup: '+name)
   # Stage and activate quote endpoints first. Existing URLs still untouched.
   names={n for n,_ in f.mlsd(ROOT)}
   for _,api,*_ in KINDS.values():
    if api in names:raise ValueError('Endpoint appeared since prepare: '+api)
    tmp=upload(f,api,(STAGED/api).read_bytes());f.rename(tmp,ROOT+'/'+api);temps.remove(tmp);new.append(api)
  for _,api,*_ in KINDS.values():endpoint_check(api)
  with brand.connect() as f:
   verify_protected(f)
   for name,h in manifest['original'].items():
    if sha(brand.read(f,ROOT+'/'+name))!=h:raise ValueError('Live source changed before replacement: '+name)
   staged={}
   for page,*_ in KINDS.values():staged[page]=upload(f,page,(STAGED/page).read_bytes())
   for page,tmp in staged.items():
    if sha(brand.read(f,ROOT+'/'+page))!=manifest['original'][page]:raise ValueError('Unexpected concurrent change: '+page)
    f.rename(tmp,ROOT+'/'+page);temps.remove(tmp);changed.append(page)
    if sha(brand.read(f,ROOT+'/'+page))!=manifest['payload'][page]:raise ValueError('Published FTP checksum mismatch '+page)
   verify_protected(f)
  for page,api,*_ in KINDS.values():
   live=get(BASE+'/'+page)
   if sha(live)!=manifest['payload'][page] or b'sw-mesh-data' not in live or b'sw-quote-form' not in live:raise ValueError('Public HTML verification failed: '+page)
   print('VERIFIED PUBLIC:',BASE+'/'+page,flush=True)
 except Exception:
  if changed or new or temps:rollback()
  raise
 print('Both original public URLs promoted. Homepage, menus, existing quote APIs and other files verified unchanged.',flush=True)
if __name__=='__main__': {'prepare':prepare,'publish':publish}[sys.argv[1]]()
