import importlib.util,io,os,sys,hashlib,json,secrets,re
from pathlib import Path
from urllib.request import urlopen,Request
from patch import page,report
ROOT='/htdocs';URL='https://www.sim-worx.com';WORK=Path(os.environ.get('RUNNER_TEMP','/tmp'))/'sw-tracking'
OUT=WORK/'payload';BACKUP=WORK/'rollback'
PAGES=['led-screen-configurator.html','projection-screen-configurator.html','reports/app.js','reports/index.html']
spec=importlib.util.spec_from_file_location('brand',Path('.visual-brand-review/build.py'));brand=importlib.util.module_from_spec(spec);spec.loader.exec_module(brand)
def sha(b):return hashlib.sha256(b).hexdigest()
def get(n):return urlopen(Request(URL+'/'+n,headers={'Cache-Control':'no-cache','User-Agent':'SimWorx-tracking-verify'}),timeout=90).read()
def put(d,n,b):p=d/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def prepare():
 OUT.mkdir(parents=True);BACKUP.mkdir(parents=True);m={'original':{},'payload':{},'protected':{}}
 with brand.connect() as f:
  for n in PAGES:
   b=brand.read(f,ROOT+'/'+n);put(BACKUP,n,b);m['original'][n]=sha(b)
   edited=(report(b.decode()) if n=='reports/app.js' else b.decode().replace('./app.js?v=20261029-arrivals-4','./app.js?v=20261227-tactile-events') if n=='reports/index.html' else page(b.decode(),n.split('-')[0])).encode();
   if edited==b:raise ValueError('No change: '+n)
   put(OUT,n,edited);m['payload'][n]=sha(edited)
  for n in ['index.html','led-configurator-quote-v6.php','projection-configurator-quote-v7.php','website-quote-register-core.php','admin/website-quotes.php','assets/js/simworx-intelligence-tracker-v2.js']:m['protected'][n]=sha(brand.read(f,ROOT+'/'+n))
 (BACKUP/'manifest.json').write_text(json.dumps(m))
def publish():
 m=json.loads((BACKUP/'manifest.json').read_text());done=[];temps=[]
 def stage(f,n,b):
  p=ROOT+'/.swtracking-'+secrets.token_hex(10)+('.js' if n.endswith('.js') else '.html');temps.append(p);f.storbinary('STOR '+p,io.BytesIO(b))
  if sha(brand.read(f,p))!=sha(b):raise ValueError('Staging mismatch')
  return p
 try:
  with brand.connect() as f:
   for n,h in m['original'].items():
    if sha(brand.read(f,ROOT+'/'+n))!=h:raise ValueError('Concurrent change '+n)
   for n,h in m['payload'].items():
    p=stage(f,n,(OUT/n).read_bytes());f.rename(p,ROOT+'/'+n);temps.remove(p);done.append(n)
    if sha(brand.read(f,ROOT+'/'+n))!=h:raise ValueError('FTP mismatch '+n)
   for n,h in m['protected'].items():
    if sha(brand.read(f,ROOT+'/'+n))!=h:raise ValueError('Unrelated page changed '+n)
  for n,h in m['payload'].items():
   if sha(get(n+('?v=20261227-tactile-events' if n.endswith('.js') else '')))!=h:raise ValueError('Public mismatch '+n)
  print('VERIFIED: restored tracking on both configurators and projection funnel; mail/register unchanged.')
 except Exception:
  with brand.connect() as f:
   for n in reversed(done):
    if sha(brand.read(f,ROOT+'/'+n))!=m['payload'][n]:raise ValueError('Concurrent change, rollback refused '+n)
    p=stage(f,n,(BACKUP/n).read_bytes());f.rename(p,ROOT+'/'+n);temps.remove(p)
   for p in temps:
    try:f.delete(p)
    except Exception:pass
  raise
if __name__=='__main__':{'prepare':prepare,'publish':publish}[sys.argv[1]]()
