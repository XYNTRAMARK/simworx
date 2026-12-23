from deploy import connect,get,commit,match,verify_web,sha,Path,json,subprocess
import re,concurrent.futures as cf,sys,time
cfg=json.loads(Path('routes.json').read_text())
routes=cfg['routes'];before=cfg['before']
base='https://www.sim-worx.com/'
assert set(before)=={'.htaccess','frames.html','sitemap.xml'}
assert len(cfg['original'])==36
def rules(code):
 lines=['','# SIMWORX public HTML migration 2026-12-23','RewriteEngine On']
 for t in sorted(set(routes.values())):
  assert re.fullmatch(r'(?:[a-z0-9-]+\.html)?',t)
  names=[re.escape(n) for n,v in routes.items() if v==t and n!=t and n!='index.html']
  if names:
   lines+=['RewriteCond %{REQUEST_METHOD} ^(?:GET|HEAD)$','RewriteRule ^(?:'+'|'.join(names)+')/?$ '+base+t+' [R='+str(code)+',L,NC]']
 lines+=['RewriteCond %{REQUEST_METHOD} ^(?:GET|HEAD)$',r'RewriteCond %{THE_REQUEST} \s/+index\.html(?:[?\s/]) [NC]','RewriteRule ^index\.html/?$ '+base+' [R='+str(code)+',L,NC]']
 names='|'.join(re.escape(n) for n in sorted(set(routes.values())) if n)
 lines+=['RewriteCond %{REQUEST_METHOD} ^(?:GET|HEAD)$',r'RewriteCond %{HTTP_HOST} ^sim-worx\.com(?::[0-9]+)?$ [NC]',r'RewriteRule ^('+names+r'|sitemap\.xml)?$ '+base+'$1 [R='+str(code)+',L]','# End SIMWORX public HTML migration','']
 return '\n'.join(lines).encode()
def probe(args):
 host,n,code,t=args
 u='https://'+host+'sim-worx.com/'+n
 for i in range(3):
  p=subprocess.run(['curl','-sSI','--connect-timeout','8','--max-time','20','-o','/dev/null','-w','%{http_code} %{redirect_url}',u],capture_output=True,text=True)
  if p.stdout.strip()==(str(code)+' '+t).strip():return
  time.sleep(1)
 raise RuntimeError((u,p.stdout[:150],code,t))
def test(code,full):
 paths=list(routes) if full else ['','index.html','shop.html','a320-frame.html','frames.html','simulators.html','about-us-simworx-flight-simulators/da62-flight-simulator/','a320-full-cockpit.html','contact.html']
 checks=[]
 for n in paths:
  for host in ['www.','']:
   redirect=not host or routes[n]!=n
   checks.append((host,n,code if redirect else 200,base+routes[n] if redirect else ''))
 checks+=[('','shop.html?utm_source=swx',code,base+'frames.html?utm_source=swx'),('www.','a320-frame.html?ref=swx',code,base+'a320-full-cockpit.html?ref=swx'),('www.','sitemap.xml',200,'')]
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(probe,checks))
 print('Passed',len(checks),'checks',code,flush=True)
if __name__=='__main__':
 c=connect();backup={};current={};changed=[]
 try:
  for n,h in before.items():
   backup[n]=get(c,n);assert backup[n] and sha(backup[n])==h,'Backup mismatch '+n
   current[n]=backup[n]
  print('All backups matched',flush=True)
  def change(n,b):
   if n not in changed:changed.append(n)
   old=current[n];current[n]=b
   commit(c,n,b,sha(old))
  change('.htaccess',backup['.htaccess']+rules(302))
  test(302,False);c.reset()
  for n in ['frames.html','sitemap.xml']:
   change(n,Path('site',n).read_bytes());verify_web(n,sha(current[n]))
  change('.htaccess',backup['.htaccess']+rules(301))
  test(301,True)
  print('All 36 paths on both hosts and retired aliases verified.',flush=True)
 except BaseException:
  c.close();failed=[]
  for n in reversed(changed):
   try:
    c=connect()
    if not match(c,n,before[n]):
     h=sha(get(c,n))
     assert h in [sha(current[n]),sha(backup['.htaccess']+rules(302))]
     commit(c,n,backup[n],h)
    assert match(c,n,before[n]);c.close()
   except Exception:failed.append(n)
  print('Rollback verified' if not failed else 'Check rollback for '+str(failed),flush=True)
  raise
 finally:c.close()
