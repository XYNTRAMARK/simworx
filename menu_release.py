from deploy import connect,get,commit,match,verify_web,sha,Path,json,concurrent,error_perm
import threading
before=json.loads(Path('menu-before.json').read_text())
folder='assets/swx-menu-261223'
pages=list(before)
assert len(pages)==31
assets=[p.relative_to('site').as_posix() for p in Path('site',folder).iterdir()]
new={n:Path('site',n).read_bytes() for n in assets}
oldmenu=b'<div class="global-dropdown"><a class="global-dropdown-trigger" href="/mission-systems.html">Mission Systems<span class="global-chevron" aria-hidden="true"></span></a><div class="global-dropdown-menu"><a href="/mission-systems.html">Mission Systems<span class="menu-description">Integrated mission training solutions</span></a><a href="/mission-scenarios.html">Mission Scenarios<span class="menu-description">Scenario planning &amp; simulation</span></a></div></div><a href="/software.html">Software &amp; Downloads</a>'
def group(key,title,items):
 return f'<div class="global-dropdown swx-group"><button type="button" class="global-dropdown-trigger" aria-expanded="false" aria-controls="swx-{key}">{title}<span class="global-chevron" aria-hidden="true"></span></button><div class="global-dropdown-menu" id="swx-{key}">{items}</div></div>'
def item(url,title,desc):
 return f'<a href="{url}">{title}<span class="menu-description">{desc}</span></a>'
software=group('software','Custom Software',item('/mission-systems.html','Mission Systems','Integrated mission training solutions')+item('/mission-scenarios.html','Mission Scenarios','Scenario planning and simulation')+item('/software.html#custom-development','Custom Software Development','Bespoke simulator tools and workflows'))
guides='<div class="swx-guides">Assembly Instructions<a download href="/assets/swx-menu-261223/Simworx-A320-Full-Width-MIP-Rev-B.pdf">Full Size MIP Assembly Guide<span>A320 &middot; PDF &darr; &middot; Rev B</span></a><a download href="/Simworx-A320-Full-Cockpit-Rev-A-Draft.pdf">Full Cockpit Assembly Guide<span>A320 &middot; PDF &darr; &middot; Rev A Draft</span></a></div>'
downloads=group('downloads','Downloads','<div class="swx-pending">SimStarter Download<span class="menu-description">Installer not yet available</span></div>'+guides)
def patch(n,data):
 assert data.count(oldmenu)==1 and data.count(b'</head>')==data.count(b'</body>')==(2 if n=='projection-screen-configurator.html' else 1),n
 out=data.replace(oldmenu,(software+downloads).encode()).replace(b'</head>',b'<link rel="stylesheet" href="/assets/swx-menu-261223/menu.css"></head>',1).replace(b'approved-menu-20261111"></script>',b'approved-menu-20261111"></script><script src="/assets/swx-menu-261223/menu.js"></script>')
 if n=='software.html':
  assert out.count(b'<section class="sw-bespoke">')==1
  out=out.replace(b'<section class="sw-bespoke">',b'<section class="sw-bespoke" id="custom-development">')
 if n=='simulators.html':
  assert out.count(b'assets/images/simulators-hero.png')==1
  out=out.replace(b'assets/images/simulators-hero.png',b'/assets/swx-menu-261223/da62-runway-26.webp').replace(b'alt="Professional flight simulator cockpit"',b'fetchpriority="high" alt="DA62 simulator cockpit lined up on Runway 26"')
 assert out.count(b'/assets/swx-menu-261223/menu.js')==1
 return out
def parallel(fn,names,k=2):
 with concurrent.futures.ThreadPoolExecutor(k) as pool:list(pool.map(fn,names))
def main():
 old={};sessions=[];local=threading.local();changed=[]
 def conn():
  if not hasattr(local,'ftp'):
   local.ftp=connect();sessions.append(local.ftp)
  return local.ftp
 def close():
  for c in sessions:c.close()
  sessions.clear()
  if hasattr(local,'ftp'):del local.ftp
 def backup(n):
  b=get(conn(),n)
  assert b is not None and sha(b)==before[n],n
  old[n]=b;new[n]=patch(n,b)
 def install(n):
  c=conn()
  if n in old:changed.append(n)
  elif match(c,n,sha(new[n])):return
  commit(c,n,new[n],before.get(n));print('Installed',n)
 def web(n):verify_web(('' if n=='index.html' else n)+'?menu-release=261223b',sha(new[n]))
 try:
  parallel(backup,list(before));close()
  print('All production originals verified against local backup')
  c=conn()
  try:c.mkd(folder)
  except error_perm as e:
   if not str(e).startswith('550'):raise
  close()
  parallel(install,assets);close();parallel(web,assets,4)
  install('software.html');web('software.html')
  parallel(install,[n for n in pages if n!='software.html']);close();parallel(web,pages,5)
  print('All menus verified via HTTPS')
 except BaseException:
  close();c=connect()
  try:
   for n in reversed(changed):
    b=get(c,n)
    if b==new[n]:commit(c,n,old[n],sha(b))
    assert match(c,n,before[n]),n
   print('Original site files verified after rollback')
  finally:c.close()
  raise
 finally:close()
if __name__=='__main__':main()


