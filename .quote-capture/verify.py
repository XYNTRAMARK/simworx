import json,time,sys,urllib.request,urllib.error,http.cookiejar
BASE='https://www.sim-worx.com'
CASES={'led':('led-configurator-quote-v6.php',dict(pitch='p2.5',service='self',controller='complete',spares='0',customSpares=5,warranty='standard')),'projection':('projection-configurator-quote-v7.php',dict(projectors='ust',warp='yes',enclosure='full'))}
def call(opener,url,p=None):
 req=urllib.request.Request(url,headers={'User-Agent':'SimWorx quote delivery verification','Cache-Control':'no-cache'} if p is None else {'Content-Type':'application/json','Origin':BASE,'User-Agent':'SimWorx quote delivery verification'},data=None if p is None else json.dumps(p).encode())
 try:
  with opener.open(req,timeout=45) as r:return r.status,json.loads(r.read())
 except urllib.error.HTTPError as e:return e.code,json.loads(e.read())
def submit(k,email,contact):
 endpoint,opts=CASES[k];url=BASE+'/'+endpoint
 op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
 status,data=call(op,url+'?action=capabilities')
 assert status==200 and data.get('ok') and data.get('token'),(k,status,{x:data[x] for x in data if x!='token'})
 time.sleep(1.2)
 p=dict(email=email,contact=contact,website='',token=data['token'],model='light-twin',diameter=4,arc=180,top=2.4,bottom=0,cx=0,cz=0,**opts)
 status,data=call(op,url+'?action=quote',p)
 safe={x:data[x] for x in data if x!='token'}
 print(k,contact,status,safe,flush=True);return status,data
if __name__=='__main__':
 for k in CASES:submit(k,sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'no')
