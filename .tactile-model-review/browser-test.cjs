const { chromium } = require('playwright');
const {spawn}=require('node:child_process');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const mode=process.argv[2];
const filename=mode==='led'?'tactile-led-review-output/simworx-tactile-led-review-v5.php':'tactile-model-review-output/simworx-tactile-cockpit-review-v7.php';
const prefix=mode==='led'?'tactile-led-review-output':'tactile-model-review-output';
const port=8371;
const server=spawn('php',['-S','127.0.0.1:'+port,'-t',prefix],{stdio:'ignore'});
const url='http://127.0.0.1:'+port+'/'+filename.split('/').pop();
const n=s=>Number(s.replace(/[^\d.]/g,''));
(async()=>{let browser;try{
  const chrome=['/usr/bin/google-chrome','/usr/bin/google-chrome-stable','/usr/bin/chromium'].find(p=>fs.existsSync(p));
  browser=await chromium.launch({executablePath:chrome,headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  for(let i=0;i<40;i++){try{if((await fetch(url)).ok)break;}catch{}await new Promise(r=>setTimeout(r,200));}
  const context=await browser.newContext({viewport:{width:393,height:852},deviceScaleFactor:3,isMobile:true,hasTouch:true});
  const p=await context.newPage();const errors=[];const mock=[];p.on('pageerror',e=>errors.push(String(e)));
  await p.route(/\?action=quote$/,async r=>{mock.push(r.request().postDataJSON());await r.fulfill({status:200,contentType:'application/json',body:JSON.stringify({ok:true,message:'Test quote only'})});});
  await p.goto(url,{waitUntil:'domcontentloaded'});await p.locator('#sw-model-status').filter({hasText:'wide'}).waitFor({timeout:60000});
  assert.equal(await p.locator('.sw-gpu-canvas').count(),1,'GPU viewport must be active in the controlled Chromium test');
  console.log(mode,await p.locator('#sw-model-status').innerText());
  const value=()=>p.locator('#sw-price').innerText();
  const set=async(k,v)=>{const field=p.locator('#sw-card-'+k);await field.fill(v);await field.press('Enter');};
  await set('d','3.25');await set('a','187');assert.equal(await p.locator('#sw-card-d').inputValue(),'3.25');assert.equal(await p.locator('#sw-card-a').inputValue(),'187');
  await set('d','3');await set('a','240');await set('h','1.2');assert.equal(await p.locator('#sw-card-d').inputValue(),'3.0');
  const price=await value();if(mode==='projection')assert.equal(price,'€5,143');
  await p.locator('#sw-orbit').click();const angle=await p.locator('#sw-angle').innerText();const box=await p.locator('#sw-canvas').boundingBox();assert(box);
  const first=await p.locator('#sw-canvas').screenshot();await p.mouse.move(box.x+box.width*.5,box.y+box.height*.45);await p.mouse.down();await p.mouse.move(box.x+box.width*.65,box.y+box.height*.55,{steps:10});await p.mouse.up();await p.waitForTimeout(200);assert.notEqual(await p.locator('#sw-angle').innerText(),angle);assert.equal(await value(),price);
  assert.equal(await p.locator('.sw-gpu-canvas').count(),1,'GPU must not drop to software after orbit');
  assert.notDeepEqual(await p.locator('#sw-canvas').screenshot(),first,'orbit must visibly move the preview');
  if(mode==='projection'){
    await p.locator('[data-choice="projectors"][data-value="ust"]').click();await p.locator('[data-choice="warp"][data-value="yes"]').click();let open=n(await value());
    await p.locator('[data-choice="enclosure"][data-value="full"]').click();assert.equal(n(await value()),open+3000);await p.locator('#sw-enclosure-view').click();assert.equal(n(await value()),open+3000);await p.locator('#sw-enclosure-view').click();
  }else{await p.locator('[data-choice="pitch"][data-value="p1.25"]').click();assert.match(await p.locator('#sw-modules').innerText(),/modules/);}
  await p.locator('#sw-email').fill('browser-test@example.invalid');await p.locator('input[name=contact][value=no]').check();await p.locator('#sw-send').click();await p.getByText('Test quote only').waitFor({timeout:10000});assert.equal(mock.length,1);assert.deepEqual([mock[0].diameter,mock[0].arc,mock[0].top,mock[0].contact],[3,240,1.2,'no']);
  await p.locator('#sw-model-type').selectOption('airliner');await p.locator('#sw-model-status').filter({hasText:'wide'}).waitFor({timeout:60000});assert.equal(await p.locator('.sw-gpu-canvas').count(),1);assert.deepEqual(errors,[]);
  console.log(mode,'GPU rendering, direct dimensions, fixed price during orbit and mocked quote passed');
  await context.close();
}finally{if(browser)await browser.close();server.kill();}})().catch(e=>{console.error(e);process.exit(1)});
