"""Safely deploy only the public LED and projection HTML with price gating."""
import importlib.util, json, io, sys, os, secrets, hashlib
from pathlib import Path
from urllib.request import Request,urlopen
from patch import patch,PAGES,MARKER
ROOT='/htdocs'; BASE='https://www.sim-worx.com'
WORK=Path(os.environ.get('RUNNER_TEMP','/tmp'))/'simworx-price-gate'
BACKUP=WORK/'rollback'; OUT=WORK/'payload'
spec=importlib.util.spec_from_file_location('brand',Path('.visual-brand-review/build.py'))
brand=importlib.util.module_from_spec(spec);spec.loader.exec_module(brand)
def sha(b):return hashlib.sha256(b).hexdigest()
def get(path):
 with urlopen(Request(BASE+'/'+path,headers={'Cache-Control':'no-cache','User-Agent':'Simworx-price-gate-verification'}),timeout=90) as r:return r.read()
def prepare():
 BACKUP.mkdir(parents=True,exist_ok=False);OUT.mkdir(parents=True,exist_ok=False)
 m={'original':{},'payload':{},'protected':{}}
 with brand.connect() as f:
  # Capture the current canonical pages and protect the rest of the site.
  for kind,page in PAGES.items():
   original=brand.read(f,ROOT+'/'+page)
   if sha(get(page))!=sha(original):raise ValueError('FTP and public source differ: '+page)
   (BACKUP/page).write_bytes(original);m['original'][page]=sha(original)
   edited=patch(original.decode('utf-8'),kind).encode('utf-8');(OUT/page).write_bytes(edited);m['payload'][page]=sha(edited)
  for file in ['index.html','visual-systems.html','assets/swx-menu-261223/menu.js','assets/js/global-header-approved.js','led-configurator-quote-v6.php','projection-configurator-quote-v7.php']:
   m['protected'][file]=sha(brand.read(f,ROOT+'/'+file))
 (BACKUP/'manifest.json').write_text(json.dumps(m,indent=2))
 print('Original public pages backed up; only the two requested pages patched.')
def publish():
 m=json.loads((BACKUP/'manifest.json').read_text());changed=[];temps=[]
 for name,h in m['payload'].items():
  if sha((OUT/name).read_bytes())!=h or sha((BACKUP/name).read_bytes())!=m['original'][name]:raise ValueError('Artifact has changed')
 def upload(f,name,data):
  tmp=ROOT+'/.swx-pricegate-'+secrets.token_hex(8)+'.html';temps.append(tmp)
  f.storbinary('STOR '+tmp,io.BytesIO(data))
  if sha(brand.read(f,tmp))!=sha(data):raise ValueError('Staged file SHA mismatch '+name)
  return tmp
 def protected(f):
  for name,h in m['protected'].items():
   if sha(brand.read(f,ROOT+'/'+name))!=h:raise ValueError('Unrelated file changed '+name)
 try:
  with brand.connect() as f:
   protected(f)
   for name,h in m['original'].items():
    if sha(brand.read(f,ROOT+'/'+name))!=h:raise ValueError('Page changed since backup '+name)
   staged={name:upload(f,name,(OUT/name).read_bytes()) for name in m['payload']}
   for name,tmp in staged.items():
    if sha(brand.read(f,ROOT+'/'+name))!=m['original'][name]:raise ValueError('Concurrent edit '+name)
    f.rename(tmp,ROOT+'/'+name);temps.remove(tmp);changed.append(name)
    if sha(brand.read(f,ROOT+'/'+name))!=m['payload'][name]:raise ValueError('Live SHA mismatch '+name)
   protected(f)
  for name,h in m['payload'].items():
   content=get(name)
   if sha(content)!=h or MARKER.encode() not in content:raise ValueError('Public verification failed '+name)
   print('VERIFIED PUBLIC:',BASE+'/'+name,flush=True)
 except Exception:
  if changed or temps:
   with brand.connect() as f:
    for name in reversed(changed):
     if sha(brand.read(f,ROOT+'/'+name))!=m['payload'][name]:raise ValueError('Unexpected concurrent change: rollback refused for '+name)
     tmp=upload(f,name,(BACKUP/name).read_bytes());f.rename(tmp,ROOT+'/'+name);temps.remove(tmp)
     if sha(brand.read(f,ROOT+'/'+name))!=m['original'][name]:raise ValueError('ROLLBACK SHA FAILED: '+name)
    for tmp in temps:
     try:f.delete(tmp)
     except Exception:pass
   print('Rollback verified.',flush=True)
  raise
 print('Both public price gates published; home, menu and quote endpoints unchanged.')
if __name__=='__main__':{'prepare':prepare,'publish':publish}[sys.argv[1]]()
