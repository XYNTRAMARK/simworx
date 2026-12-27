const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const http=require('node:http');
const folder=process.argv[2], pages=process.argv.slice(3);
const server=http.createServer((req,res)=>{
 const file=path.basename(new URL(req.url,'http://localhost').pathname);
 if(!pages.includes(file)){res.writeHead(404);return res.end();}
 res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});fs.createReadStream(path.join(folder,file)).pipe(res);
});
const run=async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const port=server.address().port;
 const executablePath=['/usr/bin/google-chrome','/usr/bin/google-chrome-stable','/usr/bin/chromium'].find(x=>fs.existsSync(x));
 const browser=await chromium.launch({executablePath,headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 try{
 for(const pageName of pages){
  const led=pageName.includes('led');
  for(const [width,height] of [[393,852],[1280,900]]){
   const context=await browser.newContext({viewport:{width,height}});
   const p=await context.newPage();const errors=[];p.on('pageerror',e=>errors.push(String(e)));
   await p.route(/\?action=capabilities$/,r=>r.fulfill({status:200,contentType:'application/json',body:JSON.stringify({ok:true,token:'test-token'})}));
   await p.route(/\?action=quote$/,r=>r.fulfill({status:200,contentType:'application/json',body:JSON.stringify({ok:true,message:'Mock quote'})}));
   await p.goto('http://127.0.0.1:'+port+'/'+pageName,{waitUntil:'domcontentloaded'});
   await p.locator('#sw-model-status').filter({hasText:'wide'}).waitFor({timeout:60000});
   const price=()=>p.locator('#sw-price').innerText(), button=p.locator('#sw-send'), zero=async()=>{assert.equal(await price(),'€0');assert.equal(await p.locator('#sw-structure').innerText(),'€0');assert.equal(await p.locator('#sw-item-total').innerText(),'€0');assert.equal(await button.isEnabled(),false);};
   await zero();assert.match(await p.locator('#sw-screen-price-gate-v1').innerText(),/Design your perfect screen by manipulating the dimensions below/);
   await p.locator('[data-view="top"]').click();await zero();
   await p.locator(led?'[data-choice="pitch"][data-value="p1.25"]':'[data-choice="enclosure"][data-value="full"]').click();await zero();
   await p.locator('#sw-card-d').fill('4');await p.locator('#sw-card-d').press('Enter');
   assert.notEqual(await price(),'€0');assert.equal(await button.isEnabled(),true);assert.equal(await p.locator('#sw-size-price-hint').isVisible(),false);
   await p.locator(led?'[data-choice="pitch"][data-value="p2.5"]':'[data-choice="projectors"][data-value="ust"]').click();assert.notEqual(await price(),'€0');
   await p.locator('#sw-reset').click();await zero();assert.equal(await p.locator('#sw-size-price-hint').isVisible(),true);
   await p.locator('#sw-card-a').fill('190');await p.locator('#sw-card-a').press('Enter');assert.notEqual(await price(),'€0');assert.equal(await button.isEnabled(),true);
   assert.deepEqual(errors,[]);console.log('PASS',pageName,width,'initial zero, option/orbit unchanged, resize activates, reset zero, quote gate');
   await context.close();
  }
 }
 }finally{await browser.close();server.close();}
};
run().catch(e=>{console.error(e);server.close();process.exitCode=1;});
