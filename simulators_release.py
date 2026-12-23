from deploy import connect,get,commit,match,verify_web,sha,Path,concurrent,error_perm
import re
n='simulators.html'
folder='assets/swx-simulators-261223'
h='06e218643480d83906fda52b118147d9815601b00940e5d237f91ce8fb7cca7b'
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
 assert old.replace(b'<p class="sim-accent-copy">Coming Soon</p>', b'')==new and b'Coming Soon' not in new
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

