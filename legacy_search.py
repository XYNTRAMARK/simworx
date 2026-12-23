from migrate import *
n='.htaccess'
hud='product/f16-viper/f16/f16-cockpit-kits-for-home-builders/f16-glare-and-hud-combination'
paths={hud:'f16-frames.html',hud+'/':'f16-frames.html','page-sitemap.xml':'sitemap.xml'}
def build(old,code):
 extra=['','# Legacy Google search links']
 for key,target in [(hud,'f16-frames.html'),('page-sitemap.xml','sitemap.xml')]:
  extra+=['RewriteCond %{REQUEST_METHOD} ^(?:GET|HEAD)$','RewriteRule ^'+re.escape(key)+'/?$ '+base+target+' [R='+str(code)+',L,NC]']
 return old+('\n'.join(extra)+'\n').encode()
if __name__=='__main__':
 c=connect();old=get(c,n)
 assert old.endswith(rules(301)) and sha(old[:-len(rules(301))])==before[n]
 assert sha(old)==Path('legacy-backup.sha256').read_text().strip()
 print('Verified prior rules and original backup')
 try:
  prev=old
  for code in (302,301):
   new=build(old,code);commit(c,n,new,sha(prev));prev=new
   checks=[(host,key,code,base+t) for key,t in paths.items() for host in ['','www.']]
   checks+=[('www.',t,200,'') for t in ['','f16-frames.html','sitemap.xml','frames.html','contact.html']]
   with cf.ThreadPoolExecutor(3) as pool:list(pool.map(probe,checks))
   print('Passed legacy checks',code,flush=True)
  test(301,True)
 except BaseException:
  c.close();c=connect();current=get(c,n)
  if current in [build(old,302),build(old,301)]:commit(c,n,old,sha(current))
  assert match(c,n,sha(old))
  print('Rollback verified');raise
 finally:c.close()
