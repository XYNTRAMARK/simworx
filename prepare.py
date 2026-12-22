from pathlib import Path
import json,subprocess,hashlib
plan=json.loads(Path('plan.json').read_text(encoding='utf-8-sig'))
def build(old):
 cat=plan['catalog']
 def literal(x):
  if isinstance(x,str):return "'"+x.replace('\\','\\\\').replace("'","\\'")+"'"
  if x is None:return 'null'
  return str(x)
 catalog='<?php\nreturn [\n'+''.join('  '+literal(k)+' => ['+', '.join(literal(n)+'=>'+literal(y) for n,y in item.items())+(",'quote_only'=>true" if item['price'] is None else '')+'],\n' for k,item in cat.items())+'];\n'
 endpoint=old.decode()
 def replace(a,b):
  nonlocal endpoint
  assert endpoint.count(a)==1,a
  endpoint=endpoint.replace(a,b)
 replace("if ($region==='eu' && $type==='business')", """if (($input['frames_version'] ?? null)!==3) fail_json('Please reload the configurator for the latest prices before paying.',409);
if (!in_array($region,['eu','uk','spain'],true)) fail_json('Please request a delivery quote.',409);
if (count($itemIds)!==count(array_unique($itemIds,SORT_STRING))) fail_json('Duplicate item. Please review your order.',409);
if ($region==='eu' && $type==='business' && (($input['vat_included'] ?? false)!==true || !empty($input['eu_vat_number'])))""")
 replace("($type!=='personal' || !isset($euRates[$euCountry]))","!isset($euRates[$euCountry])")
 replace('$total=$productSubtotal+$shipping+$vatAmount;',"""$total=$productSubtotal+$shipping+$vatAmount;
if (($input['expected_total'] ?? null)!==$total) fail_json('The price has changed. Please refresh and review your order.',409);""")
 return {'stripe/catalog.php':catalog.encode(),'stripe/create-checkout-session.php':endpoint.encode()}
def check(files):
 for n,b in files.items():
  p=Path('private',n);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
  subprocess.run(['php','-l',str(p)],check=True)
 src=files['stripe/create-checkout-session.php'].decode()
 # Run the production calculations and Stripe parameter assembly offline, stopping before any network call.
 cli="""<?php
function fail_json($message,$status=400){echo json_encode(['error'=>$message]);exit;}
$input=json_decode(stream_get_contents(STDIN),true);
$catalog=require __DIR__.'/catalog.php';
$host='www.sim-worx.com';
$_SERVER['HTTPS']='on';
$_SERVER['SCRIPT_NAME']='/stripe/create-checkout-session.php';
"""+src[src.index('$productCode='):src.index("$ch=curl_init('https://api.stripe.com")]+"""
echo json_encode($params);
"""
 file=Path('private/stripe/test.php');file.write_text(cli)
 def run(x):
  p=subprocess.run(['php',str(file)],input=json.dumps(x),text=True,capture_output=True,check=True)
  assert not p.stderr,p.stderr[:90]
  return json.loads(p.stdout)
 def verify(x):
  r=run(x)
  assert 'error' not in r,r.get('error')
  assert sum(v for k,v in r.items() if k.endswith('[unit_amount]'))==x['expected_total']
  assert r['metadata[customer_type]']==x['customer_type'] and r['mode']=='payment'
  assert r['shipping_address_collection[allowed_countries][0]']=={'spain':'ES','uk':'GB','eu':'DE'}[x['region']]
  assert 'error' in run(dict(x,expected_total=x['expected_total']+1))
 for x in json.loads(Path('samples.json').read_text()):verify(x)
 for code,it in plan['catalog'].items():
  for region in ['spain','uk','eu']:
   shipping=30000 if region=='uk' else 25000
   if code.startswith('f16-full-'):shipping+=20000
   cost=(it['price'] or 0)+shipping
   total=cost+round(cost*{'uk':0,'spain':.21,'eu':.19}[region])
   x=dict(product_code=it['family'],items=[code],options=[],currency='EUR',customer_type='personal',region=region,eu_country='DE' if region=='eu' else '',frames_version=3,expected_total=total)
   if it['price'] is None:assert 'error' in run(x)
   else:verify(x)
 assert 'error' in run(dict(x,region='usa'))
 print('All checkout simulations passed without contacting Stripe',flush=True)

