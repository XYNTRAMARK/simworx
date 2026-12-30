from deploy import connect,get,commit,match,verify_web,sha
n='led-screen-configurator.html'
h='b620910701ffb3884ce288f6fc32274a2bfceb7cf809ca87ef61bf42a6fdf6ec'
a=b'if(document.activeElement!==i)i.value=fmt'
b=b'if(interacting||document.activeElement!==i)i.value=fmt'
c=connect()
old=get(c,n)
assert sha(old)==h and old.count(a)==1,'Production differs from tested backup'
new=old.replace(a,b)
try:
 commit(c,n,new,h)
 verify_web(n+'?arc-check=301226',sha(new))
 print('LED arc update verified',sha(new))
except BaseException:
 c.close();c=connect()
 if match(c,n,sha(new)):commit(c,n,old,sha(new))
 assert match(c,n,h)
 raise
finally:c.close()
