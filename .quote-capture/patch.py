from pathlib import Path
import re
def once(s,a,b):
 if s.count(a)!=1:raise ValueError('Expected single match: '+a[:90])
 return s.replace(a,b,1)
def backend(s,kind):
 if 'swqr_deliver' in s:raise ValueError('Already patched')
 s=once(s,'<?php','<?php\nrequire_once __DIR__."/website-quote-register-core.php";')
 # Keep declare(strict_types=1) first in the source.
 if 'declare(strict_types=1);' in s:
  s=s.replace('<?php\nrequire_once __DIR__."/website-quote-register-core.php";','<?php',1)
  s=once(s,'declare(strict_types=1);','declare(strict_types=1);\nrequire_once __DIR__."/website-quote-register-core.php";')
 start=s.index('function sw_quote_deliver(');end=s.index('function sw_quote_limit(',start)
 s=s[:start]+f"function sw_quote_deliver(array $q,string $ref,callable $send):array {{\n    return swqr_deliver($q,$ref,'{kind}',$send);\n}}\n"+s[end:]
 # Validate durable nonpublic storage before enabling the form.
 s=once(s,"if(($_GET['action']??'')==='capabilities')", "if(($_GET['action']??'')==='capabilities'){try{swqr_dir();}catch(Throwable $e){$reply(503,['ok'=>false,'message'=>'Quote service temporarily unavailable.']);}}\nif(($_GET['action']??'')==='capabilities')")
 return s
def page(s):
 a='We use your email to send your quote. If you choose info only, no sales contact will be requested.'
 b='We use your email to send your quote and retain a private record of the request. If you choose info only, we will not contact you for sales follow-up.'
 return once(s,a,b)
def viewer(s,admin):
 k=re.search(r"const KEY = ['\"]([^'\"]+)['\"]",admin)
 if not k:raise ValueError('Cannot identify existing public key')
 return once(s,'__SWQR_PUBLIC_API_KEY__',k.group(1))
