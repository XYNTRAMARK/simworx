from deploy import connect,get,commit,match,verify_web,sha,Path,concurrent,error_perm
import re
n='simulators.html'
folder='assets/swx-simulators-261223'
h='c1b8c61211737e66f04a17dd8dd64fd210ee75df11b890ef08ddcf43ad9563d2'
new=Path('site',n).read_bytes()
assets={p.relative_to('site').as_posix():p.read_bytes() for p in Path('site',folder).glob('*.webp')}
assert b'Our Simulator Platforms' in new and b'noindex' not in new and b'/news.html' in new
c=connect()
old=get(c,n)
assert sha(old)==h,'Live HTML differs from local backup'
assert len(assets)==9 and all(f.encode() in new for f in assets)
assert re.findall(rb'href=.([a-z0-9-]+[.]html)',old)==re.findall(rb'href=.([a-z0-9-]+[.]html)',new)
print('Live Simulators page matches backup')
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
 verify_web(n,sha(new))
 print('Simulators page verified via HTTPS',sha(new))
except BaseException:
 c.close();c=connect()
 if match(c,n,sha(new)):commit(c,n,old,sha(new))
 assert match(c,n,h)
 print('Original Simulators page verified')
 raise
finally:c.close()
