from deploy import connect,get,commit,match,verify_web,sha,Path,concurrent,error_perm
import re
n='index.html'
folder='assets/swx-home-261223'
h='b28da9950665d1febdea680c5cf9466652a0f0e963926a956d5c88f0f95a2ffc'
new=Path('site',n).read_bytes()
assets={p.relative_to('site').as_posix():p.read_bytes() for p in Path('site',folder).iterdir()}
assert set(assets)=={folder+'/'+f for f in ('home.js','home.css','frame-studio.webp','simstarter.webp','a320.webp')}
assert new.count(b'Transport Canada')==1 and b'noindex' not in new and b'global-header-approved.js' in new and b'/news.html' in new
c=connect()
old=get(c,n)
assert sha(old)==h,'Live HTML differs from local backup'
print('Live homepage matches backup')
try:
 try:c.mkd(folder)
 except error_perm as e:
  if not str(e).startswith('550'):raise
 for f,data in assets.items():
  if not match(c,f,sha(data)):commit(c,f,data,None)
  print('Verified',f)
 with concurrent.futures.ThreadPoolExecutor(4) as pool:
  list(pool.map(lambda f:verify_web(f,sha(assets[f])),assets))
 print('Assets verified via HTTPS')
 commit(c,n,new,h)
 verify_web('',sha(new))
 print('Homepage verified via HTTPS',sha(new))
except BaseException:
 c.close();c=connect()
 if match(c,n,sha(new)):commit(c,n,old,sha(new))
 assert match(c,n,h)
 print('Original homepage verified')
 raise
finally:c.close()
