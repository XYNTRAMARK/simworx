from deploy import connect,get,commit,match,verify_web,sha,Path,concurrent,error_perm
n='custom-simulator.html'
folder='assets/swx-custom-261223'
h='fb462e1dda5d3ad98ad35bac9380feb063d9c8ccde225ad7329245229cb75fbf'
new=Path('site',n).read_bytes()
assets={p.relative_to('site').as_posix():p.read_bytes() for p in Path('site',folder).iterdir()}
assert len(assets)==23 and all(Path(f).suffix in {'.css','.js','.webp','.jpg','.png'} for f in assets)
assert b'noindex' not in new and b'global-header-approved.js' in new
c=connect()
old=get(c,n)
assert sha(old)==h,'Live HTML differs from local backup'
assert old.split(b'<header')[1].split(b'</header>')[0]==new.split(b'<header')[1].split(b'</header>')[0]
print('Live page matches verified backup and shared navigation')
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
 print('Custom simulator page verified via HTTPS',sha(new))
except BaseException:
 c.close();c=connect()
 if match(c,n,sha(new)):commit(c,n,old,sha(new))
 assert match(c,n,h)
 print('Original page verified')
 raise
finally:c.close()
