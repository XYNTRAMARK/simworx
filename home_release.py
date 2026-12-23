from deploy import connect,get,commit,match,verify_web,sha,Path,concurrent,error_perm
import re
n='index.html'
folder='assets/swx-home-261223'
h='a04b4c42202df762c1758db1a52fc1b30d08120a2299d6c251d223fce48d4733'
new=Path('site',n).read_bytes()
assets={folder+'/'+f:Path('site',folder,f).read_bytes() for f in ('footer.js','easa.svg','faa.svg','transport.svg')}
assert b'class="slider"' not in new and b'footer.js' in new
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
