from deploy import connect,get,commit,match,verify_web,sha,Path,json
n='frames.html'
h=json.loads(Path('meta-edits.json').read_text())[n]['new']
new=Path('site',n).read_bytes()
c=connect()
old=get(c,n)
assert sha(old)==h
css=b'.frames-select-page .fr-card .fr-card-image-link{aspect-ratio:16/9}.frames-select-page .fr-card .fr-card-image-link img{display:block;height:100%!important;width:100%;object-fit:cover}'
assert old.replace(b'</style>',css+b'</style>')==new
try:
 commit(c,n,new,h)
 verify_web(n,sha(new))
 print('Frames spacing verified over HTTPS.')
except BaseException:
 c.close();c=connect()
 if match(c,n,sha(new)):commit(c,n,old,sha(new))
 assert match(c,n,h)
 print('Rollback verified')
 raise
finally:c.close()
