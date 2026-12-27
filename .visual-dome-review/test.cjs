const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('node:fs'),http=require('node:http'),path=require('node:path');
const file=process.argv[2];const server=http.createServer((q,r)=>{if(q.url.split('?')[0]!='/preview'){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':'text/html'});fs.createReadStream(file).pipe(r);});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const browser=await chromium.launch({executablePath:['/usr/bin/google-chrome','/usr/bin/google-chrome-stable','/usr/bin/chromium'].find(x=>fs.existsSync(x)),headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 try{for(const width of [393,1280]){
 const p=await browser.newPage({viewport:{width,height:900}}),errs=[];p.on('pageerror',e=>errs.push(String(e)));
 await p.route(/\?action=capabilities$/,r=>r.fulfill({contentType:'application/json',body:JSON.stringify({ok:true,token:'test-token'})}));
 await p.goto('http://127.0.0.1:'+server.address().port+'/preview',{waitUntil:'domcontentloaded'});
 await p.locator('#sw-model-status').filter({hasText:'wide'}).waitFor({timeout:60000});
 const price=()=>p.locator('#sw-price').innerText(),field=async(k,val)=>{const t=p.locator('#sw-card-'+k);await t.fill(String(val));await t.press('Enter');}, val=k=>p.locator('#sw-card-'+k).inputValue();
 assert.equal(await price(),'€0');await field('d',4);assert.notEqual(await price(),'€0');const curvedPrice=await price();
 await p.locator('[data-geometry="hemispherical"]').click();assert.equal(await price(),'POA');assert.equal(await val('d'),'5.0');assert.equal(await p.locator('#sw-card-h').getAttribute('aria-label'),'Upper coverage (%)');assert.equal(await p.locator('#sw-quote-form').isVisible(),false);assert.equal(await p.locator('#sw-dome-enquiry').isVisible(),true);
 await field('a',270);await field('h',60);await field('b',40);const geom1=await p.locator('#sw-area').innerText();assert.match(geom1,/m²/);await field('h',90);assert.notEqual(await p.locator('#sw-area').innerText(),geom1);
 await p.locator('#sw-full-dome').click();assert.equal(await val('a'),'360');assert.equal(await val('h'),'100');assert.equal(await val('b'),'0');assert.match(await p.locator('#sw-area').innerText(),/39.3 m²/);
 assert.match(decodeURIComponent(await p.locator('#sw-dome-mail').getAttribute('href')),/Wrap: 360°/);
 await p.locator('#sw-dome-xray').click();assert.equal(await p.locator('#sw-dome-xray').getAttribute('aria-pressed'),'false');
 await p.locator('[data-view="side"]').click();
 await p.locator('[data-geometry="curved"]').click();assert.equal(await price(),curvedPrice);assert.equal(await val('d'),'4.0');assert.equal(await p.locator('#sw-quote-form').isVisible(),true);await p.locator('#sw-reset').click();assert.equal(await price(),'€0');
 assert.deepEqual(errs,[]);console.log('PASS',width,'curved zero and pricing, dome custom pricing, exact area, full dome, email specification, restored curved settings');
 await p.close();
 }}finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);server.close();process.exitCode=1});
