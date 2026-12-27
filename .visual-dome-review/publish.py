import importlib.util,io,os,sys,hashlib,json
from pathlib import Path
from urllib.request import urlopen,Request
from patch import patch
ROOT='/htdocs'
URL='https://www.sim-worx.com'
SOURCE='led-screen-configurator.html'
TARGET='simworx-tactile-led-review-v7.php'
OUT=Path(os.environ.get('RUNNER_TEMP','/tmp'))/'sw-dome-review'
spec=importlib.util.spec_from_file_location('brand',Path('.visual-brand-review/build.py'));brand=importlib.util.module_from_spec(spec);spec.loader.exec_module(brand)
PROTECTED=['index.html',SOURCE,'projection-screen-configurator.html','led-configurator-quote-v6.php','projection-configurator-quote-v7.php','assets/swx-menu-261223/menu.js']
def sha(b):return hashlib.sha256(b).hexdigest()
def get(path):return urlopen(Request(URL+'/'+path,headers={'Cache-Control':'no-cache','User-Agent':'SimWorx-dome-review-verifier'}),timeout=90).read()
def build():
 OUT.mkdir(exist_ok=True)
 with brand.connect() as f:original=brand.read(f,ROOT+'/'+SOURCE)
 assert sha(original)==sha(get(SOURCE)),'Public source and FTP mismatch'
 assert b'sw-screen-price-gate-v1' in original,'Missing current pricing gate'
 (OUT/TARGET).write_bytes(patch(original.decode()).encode())
 print('Review generated from current LED page; public source hash',sha(original))
def publish():
 data=(OUT/TARGET).read_bytes()
 with brand.connect() as f:
  before={p:sha(brand.read(f,ROOT+'/'+p)) for p in PROTECTED}
  path=ROOT+'/admin/'+TARGET
  if TARGET in {n for n,_ in f.mlsd(ROOT+'/admin')}:raise ValueError('Review name already exists')
  f.storbinary('STOR '+path,io.BytesIO(data))
  if sha(brand.read(f,path))!=sha(data):raise ValueError('Preview FTP mismatch')
  for p,h in before.items():
   if sha(brand.read(f,ROOT+'/'+p))!=h:raise ValueError('Unexpected public file change '+p)
 assert sha(get('admin/'+TARGET))==sha(data),'Preview HTTP mismatch'
 print('VERIFIED REVIEW',URL+'/admin/'+TARGET,'Public pages unchanged')
if __name__=='__main__':{'build':build,'publish':publish}[sys.argv[1]]()
