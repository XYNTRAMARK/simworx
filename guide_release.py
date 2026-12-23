from ftplib import FTP_TLS,error_perm
import ssl,os,io,hashlib,subprocess,json,time,secrets,sys
from pathlib import Path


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

page='a320-full-cockpit.html'
pdf='Simworx-A320-Full-Cockpit-Rev-A-Draft.pdf'
old='adc85e583c811afff25b803b0e8c1faa90c7cf8002c42f689a7f866d85b1cb00'
new='866e8498c106133017336cad26cb66464ba1f638880b9260801e8cb8a0262f05'
approved='24c5d9c944ed66801cc0a7817632233d22d9bdfb3b86e9ee6c2f7b9cce4d5e7b'
html=Path('guide/'+page).read_bytes()
data=Path('guide/'+pdf).read_bytes()
assert sha(data)==approved and sha(html)==new
c=connect()
try:
 assert match(c,page,old) and sha(fetch(page))==old, 'Live page changed'
 if not exists(c,pdf):commit(c,pdf,data,None)
 assert match(c,pdf,approved)
 verify_web(pdf,approved)
 print('Public PDF verified')
 commit(c,page,html,old)
 verify_web(page,new)
 print('Product page verified')
finally:c.close()
