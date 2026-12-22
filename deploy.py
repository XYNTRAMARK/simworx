from ftplib import FTP_TLS,error_perm
import ssl,os,io,hashlib,subprocess,json,time,secrets,sys
from pathlib import Path
plan=json.loads(Path('plan.json').read_text())

def sha(b):return hashlib.sha256(b).hexdigest()
def fetch(p):
 return subprocess.check_output(['curl','-fsSL','--proto','=https','--max-time','25','--retry','1','https://www.sim-worx.com/'+p])
def connect():
 c=FTP_TLS(context=ssl.create_default_context(),timeout=35)
 c.connect(os.environ.get('FTP_HOST') or 'ftp.fasthosts.co.uk')
 c.login(os.environ['FTP_USERNAME'],os.environ['FTP_PASSWORD'])
 c.prot_p();c.cwd('/htdocs');return c
original_connect=connect
class Session:
 def __init__(self):
  self.c=original_connect()
  self.counter=0
 def reset(self):
  self.c.close();time.sleep(1)
  self.c=original_connect();self.counter=0
 def close(self):self.c.close()
 def __getattr__(self,key):
  return getattr(self.c,key)
 def transfer(self,method,cmd,buf=None):
  for attempt in range(4):
   if self.counter>=12 or attempt:self.reset()
   self.counter+=1
   try:
    if method=='read':
     b=io.BytesIO()
     self.c.retrbinary(cmd,b.write,blocksize=131072)
     return b.getvalue()
    self.c.storbinary(cmd,io.BytesIO(buf),blocksize=131072)
    return
   except (OSError,EOFError,__import__('ftplib').error_temp):
    if attempt==3:raise
    time.sleep(2+attempt)
def connect():return Session()
def get(c,p):
 b=io.BytesIO()
 try:return c.transfer('read','RETR '+p)
 except error_perm as e:
  if str(e).startswith('550'):return None
  raise
 return b.getvalue()
def match(c,p,h):
 b=get(c,p);return (sha(b) if b is not None else None)==h
def put(c,p,b):
 c.transfer('write','STOR '+p,b)
 assert match(c,p,sha(b)),p
def exists(c,p):
 c.voidcmd('TYPE I')
 try:return c.size(p)!=None
 except error_perm as e:
  if str(e).startswith('550'):return False
  raise
def commit(c,p,b,h):
 temp=p+'.'+secrets.token_hex(12)+('.php' if p.endswith('.php') else '.tmp')
 try:
  put(c,temp,b)
  assert match(c,p,h),p
  c.rename(temp,p)
  assert match(c,p,sha(b)),p
 finally:
  if exists(c,temp):c.delete(temp)
def verify_web(n,h):
 for t in (0,2,5):
  time.sleep(t)
  if sha(fetch(n))==h:return
 raise RuntimeError(n)
from prepare import build,check
import concurrent.futures
from pathlib import PurePosixPath
def verify_http(pair):
 n,h=pair
 verify_web(n,h)
def main():
 assert os.environ.get('GITHUB_RUN_ATTEMPT')=='1'
 before=plan['before'];after=plan['after']
 pages=[n for n in before if n.endswith('.html')]
 assert set(pages)=={'f16-frames.html','frames.html','a320-single-seat.html','a320-full-cockpit.html','a320-supershort.html'}
 files={}
 for n,h in after.items():
  assert n in pages or (n.startswith(('assets/js/swx-fr-','assets/css/swx-fr-','assets/images/frames/swx-fr-')) and '..' not in n)
  b=Path('site',n).read_bytes();assert sha(b)==h
  files[n]=b
  if n.endswith('.js'):subprocess.run(['node','--check',str(Path('site',n))],check=True)
 c=connect();backup={}
 for n,h in before.items():
  b=get(c,n);assert b is not None and sha(b)==h,'Origin differs from verified backup: '+n
  backup[n]=b
 c.close()
 print('Origin matches verified private backup including gateway, header and footer',flush=True)
 pay='stripe/create-checkout-session.php'
 server=build(backup[pay]);check(server)
 assert set(server)=={'stripe/catalog.php',pay}
 for n,b in server.items():assert sha(b)==plan['server'][n]
 if os.getenv('CHECK_ONLY')=='yes':return
 c=connect()
 assets=[n for n in after if n not in pages]
 for i,n in enumerate(assets):
  if not exists(c,n):commit(c,n,files[n],None)
  else:assert match(c,n,after[n]),n
  if i%8==0:print('Staged',i+1,'of',len(assets),flush=True)
 c.close()
 with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(verify_http,[(n,after[n]) for n in assets]))
 print('All public assets verified over HTTPS before cutover',flush=True)
 c=connect();changed=[]
 files.update(server)
 try:
  for n in [pay,'stripe/catalog.php']+pages:
   changed.append(n)
   commit(c,n,files[n],before[n])
   print('Updated',n,flush=True)
  for n in pages:verify_web(n,after[n])
  for n in before:
   assert match(c,n,sha(files[n]) if n in files else before[n]),n
  print('All five public pages verified. Shared navigation, footer, sales handler, Stripe bootstrap, webhook and success page unchanged.',flush=True)
 except BaseException:
  c.close();c=connect();failed=[]
  for n in reversed(changed):
   try:
    if match(c,n,sha(files[n])):commit(c,n,backup[n],sha(files[n]))
    assert match(c,n,before[n]),n
   except Exception:failed.append(n)
  print('Rollback verified' if not failed else 'Check rollback for '+str(failed),flush=True)
  raise
 finally:c.close()
if __name__=='__main__':main()

