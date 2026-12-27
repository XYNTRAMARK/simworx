import importlib.util,io,os,sys,hashlib,json,secrets,subprocess
from pathlib import Path
from urllib.request import urlopen,Request
from patch import backend,page,viewer
ROOT='/htdocs';URL='https://www.sim-worx.com';WORK=Path(os.environ.get('RUNNER_TEMP','/tmp'))/'swqr-deploy'
OUT=WORK/'payload';BACKUP=WORK/'rollback'
BACKENDS={'led-configurator-quote-v6.php':'LED','projection-configurator-quote-v7.php':'projection'}
PAGES=['led-screen-configurator.html','projection-screen-configurator.html']
CORE='website-quote-register-core.php';VIEW='admin/website-quotes.php'
spec=importlib.util.spec_from_file_location('brand',Path('.visual-brand-review/build.py'));brand=importlib.util.module_from_spec(spec);spec.loader.exec_module(brand)
def sha(b):return hashlib.sha256(b).hexdigest()
def get(path):return urlopen(Request(URL+'/'+path,headers={'Cache-Control':'no-cache','User-Agent':'SimWorx-quote-register-verifier'}),timeout=90).read()
def put(folder,name,data):
 p=folder/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
def prepare():
 OUT.mkdir(parents=True);BACKUP.mkdir(parents=True)
 files={}
 with brand.connect() as f:
  for name in [*BACKENDS,*PAGES]:
   data=brand.read(f,ROOT+'/'+name);put(BACKUP,name,data);files[name]=sha(data)
   if name in PAGES and sha(get(name))!=sha(data):raise ValueError('Public page mismatch '+name)
   updated=backend(data.decode(),BACKENDS[name]) if name in BACKENDS else page(data.decode())
   put(OUT,name,updated.encode())
  for name in [CORE,VIEW]:
   folder,base=name.rsplit('/',1) if '/' in name else ('',name)
   if base in {n for n,_ in f.mlsd(ROOT+('/'+folder if folder else ''))}:raise ValueError('New feature target already exists '+name)
  admin=brand.read(f,ROOT+'/admin/admin.js').decode()
  protected={name:sha(brand.read(f,ROOT+'/'+name)) for name in ['index.html','admin/index.html','admin/admin.js','assets/swx-menu-261223/menu.js']}
 put(OUT,CORE,Path('.quote-capture/core.php').read_bytes());put(OUT,VIEW,viewer(Path('.quote-capture/viewer.php').read_text(),admin).encode())
 manifest={'original':files,'protected':protected,'payload':{n:sha((OUT/n).read_bytes()) for n in [CORE,VIEW,*BACKENDS,*PAGES]}}
 (BACKUP/'manifest.json').write_text(json.dumps(manifest))
 for n in [CORE,VIEW,*BACKENDS]:subprocess.run(['php','-l',str(OUT/n)],check=True)
 subprocess.run(['php','.quote-capture/test.php',str(OUT/CORE)],check=True)
def publish():
 m=json.loads((BACKUP/'manifest.json').read_text());changed=[];temps=[]
 def upload(f,data):
  tmp=ROOT+'/.swqr-'+secrets.token_hex(8)+'.php';temps.append(tmp)
  f.storbinary('STOR '+tmp,io.BytesIO(data))
  if sha(brand.read(f,tmp))!=sha(data):raise ValueError('Upload hash mismatch')
  return tmp
 def protect(f):
  for name,h in m['protected'].items():
   if sha(brand.read(f,ROOT+'/'+name))!=h:raise ValueError('Protected file changed '+name)
 try:
  with brand.connect() as f:
   protect(f)
   for name,h in m['original'].items():
    if sha(brand.read(f,ROOT+'/'+name))!=h:raise ValueError('Concurrent edit '+name)
   for name,h in m['payload'].items():
    data=(OUT/name).read_bytes()
    if sha(data)!=h:raise ValueError('Payload changed '+name)
    tmp=upload(f,data);f.rename(tmp,ROOT+'/'+name);temps.remove(tmp);changed.append(name)
    if sha(brand.read(f,ROOT+'/'+name))!=h:raise ValueError('FTP verification failed '+name)
   protect(f)
  for name in PAGES:
   if sha(get(name))!=m['payload'][name]:raise ValueError('Public page verification failed '+name)
  for name in BACKENDS:
   cap=json.loads(get(name+'?action=capabilities'))
   if not cap.get('ok') or not cap.get('token'):raise ValueError('Quote endpoint not ready '+name)
  # No authentication = no data; verify the viewer is locked.
  html=get(VIEW)
  if b'Enter your existing Sim-Worx staff portal PIN' not in html or b'<th>Email address</th>' in html:raise ValueError('Staff view failed authentication check')
  if get(CORE).strip():raise ValueError('Core direct request exposed content')
  print('VERIFIED: both public forms enabled; private register locked; staff portal unaffected')
 except Exception:
  with brand.connect() as f:
   for name in reversed(changed):
    if sha(brand.read(f,ROOT+'/'+name))!=m['payload'][name]:raise ValueError('Concurrent edit, rollback refused '+name)
    if name in m['original']:
     tmp=upload(f,(BACKUP/name).read_bytes());f.rename(tmp,ROOT+'/'+name);temps.remove(tmp)
    else:f.delete(ROOT+'/'+name)
   for tmp in temps:
    try:f.delete(tmp)
    except Exception:pass
  raise
if __name__=='__main__':{'prepare':prepare,'publish':publish}[sys.argv[1]]()
