from deploy import connect,get,commit,match,verify_web,sha,Path,json,concurrent,error_perm
from migrate import probe,base
import re,threading,xml.etree.ElementTree as ET
before=json.loads(Path('news-before.json').read_text())
folder='assets/swx-news-261223'
pages=[p for p in before if p.endswith('.html')]
stories=sorted(p.name for p in Path('site').glob('news-*.html'))+['news.html']
assets=[p.relative_to('site').as_posix() for p in Path('site',folder).iterdir()]
assert len(pages)==24 and len(stories)==7 and len(assets)==9
assert all(re.fullmatch(r'news[-a-z0-9]*\.html',p) for p in stories)
assert all(re.fullmatch(folder+r'/[a-z0-9-]+\.(webp|css)',p) for p in assets)
new={n:Path('site',n).read_bytes() for n in assets+stories}
marker=b'<a href="/about.html">About</a></nav>'
link=b'<a href="/news.html">News</a>'
def patch(n,data,code=301):
 if n in pages:
  assert data.count(marker)==1 and link not in data,n
  return data.replace(marker,link+marker)
 if n=='sitemap.xml':
  assert b'/news.html' not in data
  out=data.replace(b'</urlset>',(''.join('  <url><loc>'+base+p+'</loc></url>\n' for p in stories)+'</urlset>').encode())
  assert len(ET.fromstring(out))==len(ET.fromstring(data))+7
  return out
 assert n=='.htaccess'
 keys='|'.join(p[:-5] for p in stories)
 return data+('\n# News index and individual stories\nRewriteEngine On\nRewriteCond %{REQUEST_METHOD} ^(?:GET|HEAD)$\nRewriteRule ^('+keys+')/?$ '+base+'$1.html [R='+str(code)+',L]\nRewriteCond %{REQUEST_METHOD} ^(?:GET|HEAD)$\nRewriteCond %{HTTP_HOST} ^sim-worx\\.com(?::[0-9]+)?$ [NC]\nRewriteRule ^('+keys+')\\.html$ '+base+'$1.html [R='+str(code)+',L]\n').encode()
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
 def web(n):verify_web('' if n=='index.html' else n,sha(new[n]))
 try:
  parallel(backup,list(before));close()
  print('All production originals verified against local backup')
  c=conn()
  for n in stories:assert get(c,n) in (None,new[n]),n
  try:c.mkd(folder)
  except error_perm as e:
   if not str(e).startswith('550'):raise
  close()
  parallel(install,assets);close();parallel(web,assets,4)
  parallel(install,stories[:-1]);close();install('news.html');parallel(web,stories,4)
  print('News and six stories verified')
  n='.htaccess';changed.append(n);prev=old[n]
  for code in (302,301):
   data=patch(n,old[n],code);commit(conn(),n,data,sha(prev));prev=data
   parallel(probe,[('',p,code,base+p) for p in stories]+[('www.',p[:-5],code,base+p) for p in stories]+[('www.',p,200,'') for p in ['','news.html','frames.html','contact.html']],4)
  install('sitemap.xml');web('sitemap.xml')
  parallel(install,pages);parallel(web,pages,4)
  print('All 24 navigation updates, sitemap, news pages and redirects verified')
 except BaseException:
  close();c=connect()
  try:
   for n in reversed(changed):
    b=get(c,n)
    if b in (new[n],patch(n,old[n],302)):commit(c,n,old[n],sha(b))
    assert match(c,n,before[n]),n
   print('Original site files verified after rollback')
  finally:c.close()
  raise
 finally:close()
if __name__=='__main__':main()
