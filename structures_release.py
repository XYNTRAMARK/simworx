from deploy import connect,get,commit,match,verify_web,sha,Path,concurrent,error_perm
import re
n='frames.html'
folder='assets/swx-structures-261223'
h='564b213249cf915469824bceeff482ae5d1f70a9278d214e7251eb994d42a332'
new=Path('site',n).read_bytes()
assets={folder+'/'+f:Path('site',folder,f).read_bytes() for f in ('single-seat.webp','f16.webp','full-cockpit.webp','supershort.webp')}
assert b'Fully Configurable Cockpit Structures' in new and b'noindex' not in new and b'/news.html' in new
c=connect()
old=get(c,n)
assert sha(old)==h,'Live HTML differs from local backup'
assert new.split(b'</style>')[1]==old.split(b'</style>')[1] and new.startswith(old.split(b'</style>')[0])
assert re.findall(rb'href=.([a-z0-9-]+[.]html)',old)==re.findall(rb'href=.([a-z0-9-]+[.]html)',new)
print('Live Frames page matches backup')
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
 print('Frames page verified via HTTPS',sha(new))
except BaseException:
 c.close();c=connect()
 if match(c,n,sha(new)):commit(c,n,old,sha(new))
 assert match(c,n,h)
 print('Original Frames page verified')
 raise
finally:c.close()