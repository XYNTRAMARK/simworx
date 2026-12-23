from deploy import connect,get,commit,match,verify_web,sha,Path,json,plan
import concurrent.futures as cf
pages=json.loads(Path('meta-edits.json').read_text())
cfg=json.loads(Path('routes.json').read_text())
assert set(pages)=={n or 'index.html' for n in cfg['original'] if cfg['routes'][n]==n}
c=connect()
backup={};new={};changed=[]
def confirm(n):
 verify_web('' if n=='index.html' else n,pages[n]['new'])
try:
 for n,item in pages.items():
  backup[n]=get(c,n);assert sha(backup[n])==item['old'],'Unexpected live change '+n
  text=backup[n].decode('utf8')
  for old,repl in item['edits']:
   assert text.count(old)==1
   text=text.replace(old,repl)
  new[n]=text.encode('utf8')
  assert sha(new[n])==item['new']
 print('All public pages match private backups. Edits verified.',flush=True)
 for n in sorted(pages,key=lambda n:len(new[n])):
  changed.append(n)
  commit(c,n,new[n],pages[n]['old'])
  print('Updated',n,flush=True)
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(confirm,pages))
 print('All 24 public pages verified over HTTPS.',flush=True)
except BaseException:
 c.close();failed=[]
 for n in reversed(changed):
  try:
   c=connect()
   if match(c,n,pages[n]['new']):commit(c,n,backup[n],pages[n]['new'])
   assert match(c,n,pages[n]['old']);c.close()
  except Exception:failed.append(n)
 print('Rollback verified' if not failed else 'Check rollback for '+str(failed),flush=True)
 raise
finally:c.close()
