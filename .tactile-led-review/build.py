from pathlib import Path
import json,re,sys,hashlib,io,importlib.util,subprocess
from urllib.request import urlopen,Request
ROOT=Path('.tactile-led-review')
OUTPUT=Path('tactile-led-review-output')
FILENAME='simworx-tactile-led-review-v6.php'
TARGET='/htdocs/admin/'+FILENAME
spec=importlib.util.spec_from_file_location('brand',Path('.visual-brand-review/build.py'))
brand=importlib.util.module_from_spec(spec);spec.loader.exec_module(brand)
def build():
    source=Path('projection-screen-configurator-preview.html').read_text()
    m=re.search(r'<script\b[^>]*id=["\']projection-standalone-data["\'][^>]*>(.*?)</script>',source,re.S)
    if not m: raise ValueError('Embedded original model catalogue missing')
    data=json.loads(m.group(1))
    models={k:v for k,v in data['modules'].items() if k.endswith(('-mesh.js','-model.js')) and '/assets/js/led/' in k and not k.endswith('/simulator-model.js')}
    models['/assets/vendor/three/three.module.min.js']=data['modules']['/assets/vendor/three/three.module.min.js']
    if len(models)!=11: raise ValueError('Unexpected catalogue model count: '+str(len(models)))
    # Ensure no model module dependency has been omitted.
    for k,v in models.items():
        for dep in re.findall(r'["\']projection:([^"\']+)["\']',v):
            if dep not in models: raise ValueError('Missing model dependency: '+dep)
    payload=json.dumps({'modules':models,'references':data['reference']['simulatorReferences']},separators=(',',':')).replace('</','<\\/')
    html='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="<?php echo (($_GET["desktop"]??"")==="1")?"width=1280":"width=device-width, initial-scale=1, viewport-fit=cover"; ?>"><meta name="robots" content="noindex,nofollow,noarchive"><title>Sim-Worx Tactile LED Review</title><style>body{margin:0;background:#101820;font-family:Arial,sans-serif}</style></head><body><script id="sw-mesh-data" type="application/json">'+payload+'</script><script>'+ (ROOT/'loader.js').read_text()+'</script>'+ (ROOT/'tactile.html').read_text()+'</body></html>'
    OUTPUT.mkdir(exist_ok=True);(OUTPUT/FILENAME).write_text((ROOT/'quote.php').read_text()+html)
    # The existing shared browser test uses the V5 name. Provide a local CI-only alias; only V6 is published.
    (OUTPUT/'simworx-tactile-led-review-v5.php').write_bytes((OUTPUT/FILENAME).read_bytes())
    # Verify the same browser-side eligibility thresholds and fallback at each diameter.
    source=(ROOT/'tactile.html').read_text()
    eligibility=re.search(r'const minRecommendedDiameter=.*?\n    function lowestRecommendedPitch\(diameter\)\{[^\n]*\}',source,re.S)
    if not eligibility: raise ValueError('Missing pitch eligibility functions')
    test=eligibility.group(0)+"\nconst assert=require('node:assert/strict'); for(const [id,d] of Object.entries(minRecommendedDiameter)){assert.equal(pitchAvailable(id,d),true);assert.equal(pitchAvailable(id,d-.01),false);} assert.equal(lowestRecommendedPitch(3.5),'p2');assert.equal(lowestRecommendedPitch(3.0),'p1.86');assert.equal(lowestRecommendedPitch(2.5),'p1.538');assert.equal(lowestRecommendedPitch(4),'p2.5');console.log('PASS recommended pitch boundaries and automatic fallback');"
    subprocess.run(['node','-e',test],check=True)
    subprocess.run(['php','-l',str(OUTPUT/FILENAME)],check=True)
    subprocess.run(['php',str(ROOT/'quote-test.php')],check=True)
    # Verify each original mesh factory in Node using precisely preserved source.
    tmp=OUTPUT/'check-modules';tmp.mkdir(exist_ok=True)
    for k,v in models.items():
        name=k.split('/')[-1]+'.mjs'
        v=re.sub(r'projection:([^"\']+)',lambda m:'./'+m.group(1).split('/')[-1]+'.mjs',v)
        (tmp/name).write_text(v)
    test="""import * as THREE from './three.module.min.js.mjs';
for (const n of ['racing','fighter','airliner','helicopter','light-twin']) {
 const m=await import('./'+n+'-model.js.mjs'); const f=Object.entries(m).find(([k,v])=>k.startsWith('create')&&typeof v==='function'); if(!f) throw Error(n+' missing factory');
 const obj=await f[1](); obj.updateMatrixWorld(true);const box=new THREE.Box3().setFromObject(obj); if(box.isEmpty())throw Error(n+' empty geometry');console.log('Verified original mesh:',n,box.getSize(new THREE.Vector3()).toArray());
}"""
    (tmp/'verify.mjs').write_text(test)
    subprocess.run(['node',str(tmp/'verify.mjs')],check=True)
    print('Five original meshes retained. New standalone development page built.')
def publish():
    protected=['/htdocs/index.html','/htdocs/led-screen-configurator.html','/htdocs/projection-screen-configurator.html']
    with brand.connect() as f:
        baseline={p:brand.sha(brand.read(f,p)) for p in protected}
        if FILENAME in {n for n,_ in f.mlsd('/htdocs/admin')}:raise ValueError('Refusing to overwrite review target')
        data=(OUTPUT/FILENAME).read_bytes();f.storbinary('STOR '+TARGET,io.BytesIO(data))
        if brand.sha(brand.read(f,TARGET))!=brand.sha(data):raise ValueError('Upload hash mismatch')
        if any(brand.sha(brand.read(f,p))!=h for p,h in baseline.items()):raise ValueError('Protected live files changed')
    url='https://www.sim-worx.com/admin/'+FILENAME
    html=brand.get(url)
    if b'sw-mesh-data' not in html or b'sw-model-type' not in html or b'sw-quote-form' not in html or b'light-twin-mesh.js' not in html:raise ValueError('Review URL not verified')
    print('VERIFIED REVIEW:',url)
if __name__=='__main__': {'build':build,'publish':publish}[sys.argv[1]]()
