from deploy import connect,get,commit,match,verify_web,sha,Path,json,plan
pages=json.loads(Path('pin.json').read_text())
assert set(pages)=={'f16-frames.html','a320-single-seat.html','a320-full-cockpit.html','a320-supershort.html'}
c=connect()
backup={};new={};changed=[]
try:
 for n,(old,h) in pages.items():
  backup[n]=get(c,n);new[n]=Path('site',n).read_bytes()
  assert sha(backup[n])==old==plan['after'][n] and sha(new[n])==h,n
  import re
  assert re.sub(b'<style>html,body.*?</style></head>',b'</head>',new[n],flags=re.S)==backup[n]
 print('All four originals match backup. Only page styles changed.',flush=True)
 for n,(old,h) in pages.items():
  changed.append(n)
  commit(c,n,new[n],old)
  print('Updated',n,flush=True)
 for n,(_,h) in pages.items():verify_web(n,h)
 print('All four pages verified over HTTPS.')
except BaseException:
 c.close();c=connect();failed=[]
 for n in reversed(changed):
  try:
   if match(c,n,pages[n][1]):commit(c,n,backup[n],pages[n][1])
   assert match(c,n,pages[n][0])
  except Exception:failed.append(n)
 print('Rollback verified' if not failed else 'Check rollback for '+str(failed))
 raise
finally:c.close()
