from pathlib import Path
import hashlib, re, subprocess, ftplib, io, os, ssl, sys
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = '/htdocs'
BASE = 'https://www.sim-worx.com'
OUT = Path('visual-brand-review-output')
LED = Path('.led-preview/simworx-led-preview-v30.php')
# Read the exact versioned development HTML from the repository. Never promote
# the review copy or rewrite any canonical page.
PROJECTION = 'projection-screen-configurator-preview.html'
TARGETS = {
    'simworx-led-brand-review-v32.php': ROOT+'/admin/simworx-led-brand-review-v32.php',
    'simworx-projection-brand-review-v2.html': ROOT+'/admin/simworx-projection-brand-review-v2.html',
}
def sha(data): return hashlib.sha256(data).hexdigest()
def get(url):
    with urlopen(Request(url, headers={'Cache-Control':'no-cache','User-Agent':'Simworx-private-review-builder'}),timeout=90) as r:
        return r.read()
def scripts(text):
    return [sha(m.group(0).encode()) for m in re.finditer(r'<script\b[^>]*>[\s\S]*?</script\s*>',text,re.I)]
def transform(source, kind):
    original=source.decode('utf-8')
    marker='visual-brand-review-v1'
    if marker in original: raise ValueError('Source already restyled')
    # Only HTML body text is changed, outside scripts and PHP. The code and data remain byte-identical.
    doctype=re.search(r'<!DOCTYPE html>',original,re.I)
    if not doctype: raise ValueError('HTML document missing')
    prefix=original[:doctype.start()]; doc=original[doctype.start():]
    if not re.search(r'class=["\x27][^"\x27]*led-shell',doc): raise ValueError('Cannot identify the configurator shell')
    changes={
        'led':[
            ('Configure your LED visual system.','Configure your LED screen.'),
            ('Curved and hemispherical LED screens built around your simulator. Configure your screen and equipment, then print or email your quote.','Choose your screen geometry, pixel pitch and equipment. See your specification, 3D preview and estimated price update as you build.'),
            ('Make each choice with a little help.','Choose the right LED system.'),
            ('Start with the shape.','Choose your screen shape.'),
            ('Build your complete system.','Configure your equipment.'),
            ('Review version 30 · Configure your LED visual system.','Brand review version 32 · LED configurator.')
        ],
        'projection':[
            ('Projection Screen Configurator','Configure your projection screen.'),
            ('Design the screen around your room and cockpit, then see the best projector arrangement achievable for your budget.','Choose your room, screen and cockpit. Compare projector layouts and review your estimated price.'),
            ('Your simulator. Your field of view.','Design your projection system.'),
            ('How to use this planner','Planner guide'),
            ('Choose your enclosure.','Choose your screen enclosure.')
        ],
    }[kind]
    # Restrict copy changes to element text. Never modify script or style contents or attribute values.
    protected=re.compile(r'(<script\b[^>]*>[\s\S]*?</script\s*>|<style\b[^>]*>[\s\S]*?</style\s*>|<\?[\s\S]*?\?>)',re.I)
    chunks=protected.split(doc)
    for i in range(0,len(chunks),2):
        for old,new in changes: chunks[i]=chunks[i].replace('>'+old+'<','>'+new+'<')
    doc=''.join(chunks)
    css=Path('.visual-brand-review/review.css').read_text()
    # Match the document head immediately preceding its real body, rather
    # than an earlier head string embedded inside a generated quote/template.
    heads=list(re.finditer(r'</head\s*>\s*<body\b[^>]*>',doc,re.I))
    if kind=='led': heads=[m for m in heads if 'class="led-page"' in m.group(0)]
    if not heads: raise ValueError('Real document head/body boundary missing')
    head=heads[-1]
    doc=doc[:head.start()]+'<meta name="robots" content="noindex,nofollow,noarchive"><style id="'+marker+'">'+css+'</style>\n'+doc[head.start():]
    if kind=='projection':
        shell=re.search(r'<main\b[^>]*class=["\x27][^"\x27]*led-shell[^>]*>',doc,re.I)
        if not shell: raise ValueError('Projection workbench not found')
        doc=doc[:shell.end()]+'<div class="brand-review-notice" role="note">Development review · Visual design only. Live website unchanged.</div>'+doc[shell.end():]
    new=prefix+doc
    if scripts(new)!=scripts(original): raise ValueError('Script contents changed')
    if new.count(marker)!=1: raise ValueError('Restyle marker missing')
    # Count the actual IDs, names and control input fields; CSS-only and copy adjustments cannot change them.
    for pattern in [r'<(?:button|input|select|textarea)\b[^>]*>',r'<(?:script)\b[^>]*>']:
        if re.findall(pattern,original,re.I)!=re.findall(pattern,new,re.I): raise ValueError('Control or script attributes changed')
    return new.encode('utf-8')
def build():
    OUT.mkdir(exist_ok=True)
    led=LED.read_bytes()
    if not all(x in led for x in [b'SimworxLedProfiles',b'led-running-total',b'led-geometry',b'captureViews']): raise ValueError('Unexpected LED source')
    projection=Path(PROJECTION).read_bytes()
    if not all(x in projection for x in [b'projection-app',b'led-running-total',b'projection-currency']): raise ValueError('Unexpected projection dev source')
    (OUT/list(TARGETS)[0]).write_bytes(transform(led,'led'))
    (OUT/list(TARGETS)[1]).write_bytes(transform(projection,'projection'))
    subprocess.run(['php','-l',str(OUT/list(TARGETS)[0])],check=True)
    print('Both review copies built. Original script and control tags preserved exactly.')
def connect():
    raw=os.environ['FTP_HOST'].strip()
    p=urlsplit(raw if '://' in raw else 'ftp://'+raw)
    if not p.hostname or p.username or p.password or p.path not in ('','/'): raise ValueError('Unexpected FTP host configuration')
    f=ftplib.FTP_TLS(context=ssl.create_default_context(),timeout=60)
    f.connect(p.hostname,p.port or 21);f.login(os.environ['FTP_USERNAME'],os.environ['FTP_PASSWORD']);f.prot_p()
    return f
def read(f,path):
    a=[];f.retrbinary('RETR '+path,a.append);return b''.join(a)
def publish():
    # New isolated paths only. No overwrite, no deletes, no navigation or canonical page changes.
    protected=[ROOT+'/index.html',ROOT+'/led-screen-configurator.html',ROOT+'/projection-screen-configurator.html']
    with connect() as f:
        baseline={path:sha(read(f,path)) for path in protected}
        for filename,target in TARGETS.items():
            parent,name=target.rsplit('/',1)
            existing={n for n,_ in f.mlsd(parent)}
            if name in existing: raise ValueError('Review target already exists; refusing overwrite: '+name)
        for filename,target in TARGETS.items():
            data=(OUT/filename).read_bytes()
            # The target names are unique versioned review copies; check again immediately before the write.
            parent,name=target.rsplit('/',1)
            if name in {n for n,_ in f.mlsd(parent)}: raise ValueError('Review target appeared; stopped')
            f.storbinary('STOR '+target,io.BytesIO(data))
            if sha(read(f,target))!=sha(data): raise ValueError('Review transfer hash mismatch')
        if any(sha(read(f,path))!=digest for path,digest in baseline.items()): raise ValueError('Protected live source changed concurrently')
    for target in TARGETS.values():
        url=BASE+target.removeprefix(ROOT)
        html=get(url)
        if b'visual-brand-review-v1' not in html or b'led-running-total' not in html: raise ValueError('Review URL missing expected content: '+url)
        print('VERIFIED REVIEW:',url)
if __name__=='__main__':
    if sys.argv[1]=='build': build()
    elif sys.argv[1]=='publish': publish()
    else: raise SystemExit('build or publish required')
