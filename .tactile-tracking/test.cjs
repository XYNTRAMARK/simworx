const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('node:fs'),http=require('node:http'),path=require('node:path');
const folder=process.argv[2],pages=['led-screen-configurator.html','projection-screen-configurator.html'];
const server=http.createServer((q,r)=>{const name=q.url.split('?')[0].slice(1);if(!pages.includes(name)){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});fs.createReadStream(path.join(folder,name)).pipe(r);});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const browser=await chromium.launch({executablePath:['/usr/bin/google-chrome','/usr/bin/google-chrome-stable','/usr/bin/chromium'].find(x=>fs.existsSync(x)),headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 try{for(const name of pages)for(const width of [393,1280]){
 const p=await browser.newPage({viewport:{width,height:900}}),errors=[];
 p.on('pageerror',e=>errors.push(String(e)));
 await p.addInitScript(()=>{window.__simworxIntelligenceBootstrapped=true;window.testEvents=[];window.analyticsAllowed=false;const rec=(event,data)=>window.testEvents.push({event,data});window.SimworxIntelligence={getContext:()=>({enabled:window.analyticsAllowed,session_id:'testing'}),openConfigurator:(...d)=>rec('open',d),startConfigurator:(...d)=>rec('start',d),step:(e,d)=>rec(e,d),completeConfiguration:(d,p)=>{rec('configuration_completed',p);return 'CFG-TEST';},newConfiguration:()=>rec('new'),trackEvent:rec,identify:(d,p)=>rec('identify',{d,p}),flush:()=>Promise.resolve(true)};});
 await p.route(/\?action=capabilities$/,r=>r.fulfill({contentType:'application/json',body:JSON.stringify({ok:true,token:'mock-token'})}));await p.route(/\?action=quote$/,r=>r.fulfill({contentType:'application/json',body:JSON.stringify({ok:true,reference:'TEST-REFERENCE',message:'Submitted',token:'next-token'})}));
 await p.goto('http://127.0.0.1:'+server.address().port+'/'+name,{waitUntil:'domcontentloaded'});
 await p.locator('#sw-model-status').filter({hasText:'wide'}).waitFor({timeout:60000});
 const price=()=>p.locator('#sw-price').innerText(),field=async(n,v)=>{const t=p.locator('#sw-card-'+n);await t.fill(String(v));await t.press('Enter');};
 assert.equal(await price(),'€0');await field('d',4);await p.waitForTimeout(1500);assert.equal(await p.evaluate(()=>window.testEvents.length),0,'no events without consent');
 await p.locator('#sw-reset').click();await p.evaluate(()=>{window.analyticsAllowed=true;window.dispatchEvent(new Event('simworx:intelligence-ready'));});
 await field('d',4.2);await p.waitForFunction(()=>window.testEvents.some(x=>x.event==='configuration_completed'),{timeout:10000});
 let events=await p.evaluate(()=>window.testEvents);assert(events.some(x=>x.event==='screen_dimensions_changed'&&x.data.diameter===4.2));assert(events.some(x=>x.event==='screen_configuration_completed'));assert(events.some(x=>x.event==='configuration_completed'&&x.data.price_total>0));assert.notEqual(await price(),'€0');
 await p.locator(name.startsWith('led')?'[data-choice="pitch"][data-value="p1.25"]':'[data-choice="projectors"][data-value="ust"]').click();
 await p.waitForFunction(()=>window.testEvents.some(x=>x.event==='configuration_option_selected'),{timeout:10000});
 await p.locator('#sw-email').fill('tracking-test@example.test');await p.locator('input[name=contact][value=no]').check();await p.locator('#sw-send').click();
 await p.waitForFunction(()=>window.testEvents.some(x=>x.event==='configuration_emailed'),{timeout:10000});
 events=await p.evaluate(()=>window.testEvents);assert(events.some(x=>x.event==='identify'&&x.data.d.email==='tracking-test@example.test'));assert(events.some(x=>x.event==='configuration_emailed'&&x.data.mail_submission_accepted===true&&x.data.contact_preference==='info_only'));assert(!JSON.stringify(events).includes('mock-token'));assert.deepEqual(errors,[]);console.log('PASS',name,width,'consent, sizing, choices, estimate, quote email, no token');await p.close();
 }}finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);server.close();process.exitCode=1});
