(()=>{

const product='a320-full-cockpit',base='a320-full-cockpit.webp',items=[{"name": "Cockpit shell only", "desc": "Full-width all-metal cockpit shell, powder-coated for durability and engineered as the structural foundation for a complete cockpit build.", "price": 6499, "images": ["a320-full-cockpit-shell-v18.webp"], "group": "", "weeks": 12, "default": false, "raw": "Cockpit Shell Only", "sku": "a320-full-shell"}, {"name": "Base", "desc": "All-metal full-cockpit structural base engineered to support the shell and cockpit modules as one rigid assembly.", "price": 1450, "images": ["a320-full-base-v17.webp"], "group": "", "weeks": 10, "default": false, "raw": "Base", "sku": "a320-full-base"}, {"name": "Liners", "desc": "Interior liner set for the cockpit sidewalls, window surrounds and overhead areas, completing the internal cockpit finish.", "price": 1999, "images": ["a320-shell-liners-2.webp", "a320-shell-liners-3.webp", "a320-shell-liners-1.webp"], "group": "", "weeks": 10, "default": false, "raw": "Liners", "sku": "a320-full-liners"}, {"name": "MIP without monitors", "desc": "Powder-coated aluminium full-width MIP structure, ready for your own panels and monitor installation.", "price": 1499, "images": ["a320-full-mip-front-v17.webp", "a320-full-mip-angle-v17.webp", "a320-full-mip-angle2-v17.webp", "a320-full-mip-top-v17.webp"], "group": "mip", "weeks": 8, "default": false, "raw": "MIP No Monitors", "sku": "a320-full-mip-no-monitors"}, {"name": "MIP with monitors", "desc": "Powder-coated aluminium full-width MIP with integrated HDMI monitor provision and adjustable mounting.", "price": 1999, "images": ["a320-full-mip-front-v17.webp", "a320-full-mip-angle-v17.webp", "a320-full-mip-angle2-v17.webp", "a320-full-mip-top-v17.webp"], "group": "mip", "weeks": 8, "default": false, "raw": "MIP Monitors", "sku": "a320-full-mip-monitors"}, {"name": "Pedestal", "desc": "Powder-coated aluminium centre pedestal structure designed for straightforward assembly and panel integration.", "price": 1199, "images": ["a320-pedestal-v17.webp", "a320-pedestal-annotated-v17.webp", "a320-pedestal-photo-v17.webp"], "group": "", "weeks": 8, "default": false, "raw": "Pedestal", "sku": "a320-full-pedestal"}, {"name": "Captain’s side box", "desc": "Captain-side control-box structure for tiller, sidestick and side-panel integration.", "price": 699, "images": ["a320-sidebox-front.webp", "a320-sidebox-rear.webp", "a320-sidebox-alt.webp"], "group": "side-box", "weeks": 8, "default": false, "raw": "Side Box CPTN", "sku": "a320-full-sidebox-captain"}, {"name": "First officer’s side box", "desc": "First-officer side control-box structure for side-panel and control integration.", "price": 699, "images": ["a320-sidebox-front.webp", "a320-sidebox-rear.webp", "a320-sidebox-alt.webp"], "group": "side-box", "weeks": 8, "default": false, "raw": "Side Box FO", "sku": "a320-full-sidebox-fo"}, {"name": "Both side boxes", "desc": "Matched captain and first-officer side-box structures supplied as a pair.", "price": 1299, "images": ["a320-sidebox-front.webp", "a320-sidebox-rear.webp", "a320-sidebox-alt.webp"], "group": "side-box", "weeks": 8, "default": false, "raw": "Both Sides Side Box", "sku": "a320-full-sidebox-both"}, {"name": "Aft Boxes", "desc": "Aft console structures behind the side boxes.", "price": 1999, "images": ["a320-aft-boxes-coming-soon-v17.webp"], "group": "", "weeks": 12, "default": false, "raw": "Aft Boxes", "sku": "a320-full-aft-boxes"}, {"name": "Carpet only", "desc": "Pre-cut carpet for an existing floor. Wooden floor and metal base sold separately.", "price": 499, "images": [], "group": "floor-cover", "weeks": 0, "default": false, "raw": "Carpet", "sku": "a320-full-carpet"}, {"name": "Instructor station (IOS)", "desc": "Aluminium instructor operating-system enclosure with integrated LED light and work table for the IOS display and controls.", "price": 6999, "images": ["a320-ios-box-render-v17.webp", "a320-ios-box-render2-v17.webp"], "group": "", "weeks": 12, "default": false, "raw": "IOS Box", "sku": "a320-full-ios-box"}, {"name": "OEM MIP (standard)", "desc": "", "price": 0, "images": ["a320-mip-front.webp", "a320-mip-angle.webp"], "group": "mount", "weeks": 0, "default": true, "raw": "OEM MIP dimensions (standard)"}, {"name": "SL3 MIP", "desc": "", "price": 0, "images": ["a320-mip-front.webp", "a320-mip-angle.webp"], "group": "mount", "weeks": 0, "default": false, "raw": "SL3 MIP compatible"}, {"name": "Winwing FCU", "desc": "", "price": 0, "images": ["a320-mip-front.webp", "a320-mip-angle.webp"], "group": "fcu", "weeks": 0, "default": false, "raw": "Winwing FCU compatible"}, {"name": "Skalarki FCU", "desc": "", "price": 0, "images": ["a320-mip-front.webp", "a320-mip-angle.webp"], "group": "fcu", "weeks": 0, "default": false, "raw": "Skalarki FCU compatible"}, {"name": "Wooden floor and carpet tiles", "raw": "Wooden floor and carpet tiles", "price": 999, "desc": "Wooden floor supplied with carpet tiles. The metal base is a separate option.", "group": "floor-cover", "weeks": 0, "images": [], "default": false, "sku": "a320-full-floor-kit"}, {"name": "Perspex window set", "raw": "Perspex window set", "price": 550, "desc": "Six clear acrylic panes for the two windscreens and four side windows. Shell and liners sold separately.", "group": "", "weeks": 0, "images": [], "default": false, "sku": "a320-full-perspex"}],pics={"a320-aft-boxes-coming-soon-v17.webp": "assets/images/frames/swx-fr-2810b0c0d4ef32f8.webp", "a320-full-base-v17.webp": "assets/images/frames/swx-fr-de7b7b54b142a4a6.webp", "a320-full-cockpit-shell-v18.webp": "assets/images/frames/swx-fr-733167c19075afd4.webp", "a320-full-cockpit.webp": "assets/images/frames/swx-fr-9ff6979fe6e181d4.webp", "a320-full-mip-angle-v17.webp": "assets/images/frames/swx-fr-849a7b50788a43c8.webp", "a320-full-mip-angle2-v17.webp": "assets/images/frames/swx-fr-a002412f21e71beb.webp", "a320-full-mip-front-v17.webp": "assets/images/frames/swx-fr-2f394d53605fe671.webp", "a320-full-mip-top-v17.webp": "assets/images/frames/swx-fr-92795c280971a276.webp", "a320-ios-box-render-v17.webp": "assets/images/frames/swx-fr-1e943d2a47f642cc.webp", "a320-ios-box-render2-v17.webp": "assets/images/frames/swx-fr-47195d84db921127.webp", "a320-mip-angle.webp": "assets/images/frames/swx-fr-92795c280971a276.webp", "a320-mip-front.webp": "assets/images/frames/swx-fr-cbf2b3b87ff94d47.webp", "a320-pedestal-annotated-v17.webp": "assets/images/frames/swx-fr-da8aaff24cbe179f.webp", "a320-pedestal-photo-v17.webp": "assets/images/frames/swx-fr-603be003454940fb.webp", "a320-pedestal-v17.webp": "assets/images/frames/swx-fr-d4975e9472ae05de.webp", "a320-shell-liners-1.webp": "assets/images/frames/swx-fr-80759acf823c4ae0.webp", "a320-shell-liners-2.webp": "assets/images/frames/swx-fr-519a10ffd825679a.webp", "a320-shell-liners-3.webp": "assets/images/frames/swx-fr-6e23e7f7b36596cf.webp", "a320-sidebox-alt.webp": "assets/images/frames/swx-fr-48b2d10262dd8835.webp", "a320-sidebox-front.webp": "assets/images/frames/swx-fr-8566cf36b1cb5889.webp", "a320-sidebox-rear.webp": "assets/images/frames/swx-fr-b06c1e9b1e3d020e.webp"},family="a320-full";
const $=id=>document.getElementById(id), euro=(v,c=0)=>v.toLocaleString('en-IE',{style:'currency',currency:'EUR',minimumFractionDigits:c,maximumFractionDigits:c});
const defaults=()=>new Set(items.flatMap((it,i)=>it.default?[i]:[]));
let chosen=defaults(),type='',net=0,quote=false;
const standalone=()=>product==='a320-single-seat'&&chosen.has(2)&&!chosen.has(0)&&!chosen.has(1);
$('keep').onclick=()=>$('conversion').close();
$('undo').onclick=()=>{$('conversion').close();$('part2').click()};
let lastPart=0;
if($('toParts')){
 $('toPhotos').onclick=()=>gallery();
 $('toParts').onclick=()=>gallery(items[lastPart].images.length?lastPart:0);
}
$('enlarge').onclick=()=>{$('largeImage').src=$('hero').src;$('largeImage').alt=$('hero').alt;$('largeTitle').textContent=$('hero').alt;$('large').showModal()};
$('shut').onclick=()=>$('large').close();

function summarise(){
 const ids=paid();$('emptyHint').hidden=ids.length>0;$('clear').hidden=!ids.length;
 $('selectedList').replaceChildren();
 for(const i of ids){const row=document.createElement('div'),label=document.createElement('span'),price=document.createElement('b');row.className='row';label.textContent=items[i].name;price.textContent=items[i].price===null?"Quote":euro(items[i].price);row.append(label,price);$('selectedList').append(row)}
 const item=items[lastChoice];
 $('choiceTitle').textContent=item?.name||'Component details';
 $('choiceInfo').textContent=item?.desc||'Select a component for details. Prices exclude VAT and delivery.';
 const labels=product==='a320-single-seat'?['MIP only','MIP + HDMI monitors','Full-width conversion','Pedestal','Captain side box','First officer side box']:isJet?['Full + ACES II + HUD','Full + HUD','VR Pro','VR Pro + HUD','VR Pro + HUD + ACES II','ACES II seat','Tactical trainer','F-16 MIP','ICP + HUD box']:['Shell','Base',product==='a320-supershort'?'Liners + LED':'Liners','MIP only','MIP + monitors','Pedestal','Captain side box','First officer side box','Both side boxes',product==='a320-supershort'?'Carpet only':'Aft boxes','Carpet only','IOS box','','','Acrylic windows','Wood floor + carpet tiles','Wood floor + carpet tiles','Perspex windows'];
 for(const b of $('quick').querySelectorAll('button')){
 const i=+b.id.slice(4);b.title=items[i].desc;const label=b.querySelector('b');if(!label.dataset.compact){label.dataset.compact=labels[i]||items[i].name;label.dataset.long=items[i].name;label.textContent='';const long=document.createElement('span'),compact=document.createElement('span');long.className='wideName';compact.className='compactName';long.textContent=label.dataset.long;compact.textContent=label.dataset.compact;label.append(long,compact)}
 }
}

let lastChoice=null;
const paid=()=>[...chosen].filter(i=>items[i].price!==0);
function shipping(d){
 if(d!=='UK'&&d!=='ES'&&!Array.from($('dest').options).some(o=>o.value===d&&o.hasAttribute('data-vat')))return null;
 const parts=paid().map(i=>items[i].raw);
 const two=product==='a320-full-cockpit'&&parts.includes('Cockpit Shell Only')&&parts.some(n=>!['Cockpit Shell Only','Base','Liners'].includes(n));
 const full=product==='f16-frames'&&parts.some(n=>n.startsWith('Full Cockpit,'));
 return (d==='UK'?(two?550:300):(two?450:250))+(full?200:0)
}
// Keep photo sets separate from component pricing and 3D state.
let showReferences=false;let slide=0,slides=[],section='photos';
const isJet=product==='f16-frames';
function collection(i,roof=false){
 const short=product==='a320-supershort',single=product==='a320-single-seat';
 const entries=[],add=(f,title,group)=>{if(pics[f]&&!entries.some(x=>x.f===f))entries.push({f,title,group})};
 if(isJet){
  add(base,'F-16 cockpit · Example build','Overview');
  items.forEach((it,j)=>it.images.forEach(f=>add(f,j<2?'F-16 cockpit · Reference view':j===2||j===3?'VR Pro frame · Reference view':it.name,'Components')));
 }else{
  if(short){
   add('roof-1.png','Supershort · Window surrounds and ceiling','Liners');
   add('roof-0.png','Ceiling liners and LED diffusers','Liners');
   add('roof-3.png','Ceiling panel detail','Liners');
   add('roof-2.png','Forward overhead opening','Liners');
   if(roof)return entries;
   add('a320-supershort-detail-v16.webp','Supershort · Shell detail','Shell');
  }else if(!single){
   add(base,'Full cockpit · Workshop assembly','Shell');
   add('a320-shell-liners-2.webp','Cockpit enclosure and finished floor','Liners');
   add('a320-shell-liners-3.webp','Interior window and roof liners','Liners');
   add('a320-shell-liners-1.webp','Side view of the enclosure','Shell');
   add('a320-full-base-v17.webp','Metal base with shell fitted','Base');
  }
  if(single)add(base,'Single seat · Equipped example','Example');
  if(!single)items[3].images.forEach((f,j)=>add(f,['Full-width MIP · Front','Panel detail','Instrument panel structure','Glareshield detail'][j],'MIP'));
  add('a320-pedestal-photo-v17.webp','Centre pedestal · Workshop view','Pedestal');
  for(const [suffix,angle] of [['front','Top and front'],['rear','Rear panel'],['alt','Side detail']])add('a320-sidebox-'+suffix+'.webp','Side box · '+angle,'Side box');
  if(single){
   add('a320-single-seat-mip-v17.webp','Single-seat MIP · Render','MIP');
   add('mip-displays.png','HDMI displays · Illustration','HDMI');
   add('a320-full-mip-front-v17.webp','Full-width MIP · Assembled example','Conversion');
  }
  for(const [n,f] of ['a320-ios-box-render2-v17.webp','a320-ios-box-render-v17.webp'].entries())add(f,'Instructor station · '+(n?'Interior render':'Exterior render'),'IOS');
 }
 const group=single?['MIP','HDMI','Conversion','Pedestal','Side box','Side box'][i]:['Shell','Base','Liners','MIP','MIP','Pedestal','Side box','Side box','Side box','','','IOS'][i];
 let first=isJet?entries.findIndex(x=>x.f===items[i]?.images[0]):entries.findIndex(x=>x.group===group);
 return first>0?[...entries.slice(first),...entries.slice(0,first)]:entries;
}
function paintPhoto(n){
 slide=(n+slides.length)%slides.length;
 let {f,title}=slides[slide],pos=(slide+1)+' / '+slides.length;
 $('hero').src=pics[f];$('hero').alt=title;$('caption').textContent=title;
 $('detail').textContent=pos;
 $('largeTitle').textContent=title+'  ·  '+pos;
 if($('large').open){$('largeImage').src=pics[f];$('largeImage').alt=title}
 for(const [j,b] of Array.from($('thumbs').children).entries())b.setAttribute('aria-pressed',j===slide);
 let b=$('thumbs').children[slide];if(b)$('thumbs').scrollLeft=b.offsetLeft-($('thumbs').clientWidth-b.offsetWidth)/2;
 if($('toParts')){$('toPhotos').setAttribute('aria-pressed',f===base);$('toParts').setAttribute('aria-pressed',f!==base)}
}
function openPhotos(i,roof=false){
 section=roof?'roof':'photos';slides=collection(i,roof);
 const references=x=>/render|illustration|equipped example/i.test(x.title)||isJet&&!['f16-frames.webp','f16-vrpro-only.webp'].includes(x.f);
 if($('toModel')){
 const all=slides;slides=all.filter(x=>!references(x));
 if(!slides.length)slides=all;
 if(section==='photos'&&$('toRefs')&&showReferences){section='refs';slides=all.filter(references)}
 }$('thumbs').replaceChildren();
 slides.forEach(({f,title},k)=>{let b=document.createElement('button'),im=new Image();im.src=pics[f];im.alt='';b.title=title;b.setAttribute('aria-label',title);b.onclick=()=>paintPhoto(k);b.append(im);$('thumbs').append(b)});
 if($('toModel'))showModel(false);paintPhoto(0);
}
function gallery(i,n=0){
 if($('toParts')){if(i!==undefined)lastPart=i;openPhotos(i);return}
 if(!enabled){showReferences=false;openPhotos(i);return}
 showModel(true);
 if(!$('hero').getAttribute('src'))$('hero').src=pics[base];
}
$('previous').onclick=$('prevBig').onclick=()=>paintPhoto(slide-1);
$('following').onclick=$('nextBig').onclick=()=>paintPhoto(slide+1);
$('hero').onclick=()=>$('enlarge').click();
$('large').onkeydown=e=>{if(['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();paintPhoto(slide+(e.key==='ArrowRight'?1:-1))}};
for(const el of [$('hero'),$('largeImage')]){let x,y;el.ontouchstart=e=>{x=e.touches[0].clientX;y=e.touches[0].clientY};el.ontouchend=e=>{let dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy))paintPhoto(slide+(dx<0?1:-1))}}


items.forEach((it,i)=>{
 const b=$('part'+i);b.className='option '+(it.group?'round':'');
 b.innerHTML='<i aria-hidden=true></i><span><b></b><em></em></span>';
 b.querySelector('b').textContent=it.name;b.querySelector('em').textContent=it.desc;
 if(it.price!==0){let price=document.createElement('strong');price.textContent=it.price===null?'Quote':euro(it.price);b.append(price)}
 b.onclick=()=>{const wasStandalone=standalone();if($("selectedList"))lastChoice=i;if(chosen.has(i)){chosen.delete(i);if(it.group==='mount')chosen.add(items.findIndex(x=>x.default))}else{
 if(it.group)for(let j of chosen)if(items[j].group===it.group)chosen.delete(j);
 chosen.add(i)}update();gallery(chosen.has(i)?i:paid().pop());if(!wasStandalone&&standalone())$('conversion').showModal()}
})
function update(){sync3d();
 if($("selectedList"))summarise();
 const parts=paid().map(i=>items[i]);quote=parts.some(x=>x.price===null);net=parts.reduce((s,x)=>s+(x.price||0),0);
 $('sum').textContent=quote?(net?euro(net)+' + quote':'On request'):euro(net);
 $('count').textContent=parts.length+(parts.length===1?' item':' items');
 for(let id of ['checkout','next']){$(id).disabled=!parts.length;$(id).textContent=quote?'Get quote →':'Checkout →'}
 $('reset').hidden=!parts.length;
 let lead=parts.length?parts.some(x=>!x.weeks)?'Lead time to confirm':'Approx. '+Math.max(...parts.map(x=>x.weeks))+' weeks':'Built to order';
 $('lead').textContent=lead;$('leadBottom').textContent=lead+'.';
 items.forEach((_,i)=>{let b=$('part'+i);b.setAttribute('aria-pressed',chosen.has(i));b.firstChild.textContent=chosen.has(i)?'✓':'+'})
}
$('reset').onclick=$('clear').onclick=()=>{if($("selectedList"))lastChoice=null;chosen=defaults();type='';for(let id of ['dest','vatID','address','replyTo','access','buyerName'])$(id).value='';update();gallery()};
const line=(a,b,c='')=>'<div class="row '+c+'"><span>'+a+'</span><b>'+b+'</b></div>';
let review=false,finalStep=false,busy=false;
const stateKey='swx-config-v3-'+product;
const details=()=>{
 const o=$('dest').selectedOptions[0],d=o.value,eu=o.hasAttribute('data-vat'),company=eu&&type==='business';
 const region=d==='ES'?'spain':d==='UK'?'uk':eu?'eu':'rest-world';
 const vatID=company?$('vatID').value.trim():'',request=!!d&&(region==='rest-world'||quote||!!vatID);
 const ship=!d||region==='rest-world'||quote?null:shipping(d);
 const rate=d==='ES'?21:Number(o.dataset.vat||0),vat=Math.round((net+ship)*rate)/100;
 return {d,eu,company,region,vatID,request,ship,rate,vat,total:Math.round((net+ship+vat)*100),country:o.text};
};
function calc(){
 const {d,company,region,vatID,request,ship,rate,vat,total,country}=details();
 const poa=region==='rest-world',kind=quote?'quote':vatID?'VAT review':'shipping enquiry';
 for(const t of ['personal','business'])$(t).setAttribute('aria-pressed',type===t);
 $('questions').hidden=review;$('reviewText').hidden=!review;
 $('heading').textContent=finalStep?'Enquiry sent':review?(request?'Review '+kind:'Review order'):'Delivery & VAT';
 $('vatBox').hidden=!company;$('freight').hidden=!request;
 $('freight').querySelector('label').textContent=d==='ROW'?'Country, delivery address and postcode if used':'Delivery address and postcode if used';
 $('address').placeholder=d==='ROW'?'Country, street, city, postcode':'Street, city, region, postcode';
 $('reviewText').textContent=[type==='business'?'Company':'Individual',d==='ROW'?'':country,request?[$('address').value.trim(),$('access').value,$('buyerName').value.trim(),$('replyTo').value.trim()].filter(Boolean).join(' · '):'',vatID?'VAT number '+vatID:''].filter(Boolean).join(' · ');
 $('breakdown').innerHTML=line(quote?'Priced components':'Net components',net?euro(net,2):'On request')+line('Delivery',ship===null?(!d?'Choose location':poa?'Shipping POA':'On request'):euro(ship,2))+
 (type&&d&&!request?line(region==='uk'?'Spanish VAT':'Estimated VAT ('+rate+'%)',euro(vat,2))+line(region==='uk'?'Before import charges':'Total',euro(total/100,2),'total'):'');
 $('note').textContent=finalStep?'Thank you. SIMWORX Sales will reply by email. No payment has been taken.':
 !type||!d?'Choose a buyer type and delivery destination.':
 quote?'Your configuration includes a part priced on request. We’ll confirm pricing and delivery by email.':
 vatID?'We’ll verify your VAT number and email the total before payment. Clear the number to pay with VAT included.':
 request?'We’ll check delivery with the carrier and email your quote before payment. Import duties and local taxes may apply.':
 company?'Continue with VAT included or enter your VAT number for review. Contact us if you need a company invoice.':
 region==='uk'?'Import duties and local taxes may be payable on delivery.':'VAT includes delivery. Your shipping address must match the selected country.';
 $('proceed').disabled=busy||!type||!d||(request&&(!$('address').value.trim()||!$('buyerName').value.trim()||!$('replyTo').value.trim()||!$('replyTo').validity.valid));
 $('proceed').textContent=finalStep?'Done':review?(request?'Send '+kind+' request →':'Pay securely with Stripe →'):(request?'Review '+kind+' →':'Review order →');
 $('back').hidden=finalStep;$('back').textContent=review?'Edit delivery & VAT':'Back to configuration';
}
for(const id of ['vatID','address','buyerName','replyTo'])$(id).oninput=calc;
$('back').onclick=()=>{if(busy)return;if(!review)return $('order').close();review=false;calc();$('order').scrollTop=0};
$('personal').onclick=$('business').onclick=e=>{type=e.currentTarget.id;calc()};
$('dest').onchange=()=>{$('access').value='';$('address').value='';$('vatID').value='';calc()};
$('order').oncancel=e=>{if(busy)e.preventDefault()};
function lock(v){busy=v;for(const id of ['proceed','back','closeBtn'])$(id).disabled=v}
$('proceed').onclick=async()=>{
 if(busy)return;
 if(finalStep)return $('order').close();
 if(!review){review=true;calc();$('order').scrollTop=0;$('closeBtn').focus();return}
 const {d,eu,region,vatID,request,total,country,ship}=details();
 lock(true);$('proceed').textContent=request?'Sending enquiry…':'Opening Stripe…';
 try{
  const opts=[...chosen].filter(i=>items[i].price===0).map(i=>items[i].raw);
  let response;
  if(request){
   const fields={name:$('buyerName').value.trim(),email:$('replyTo').value.trim(),website:$('website').value,intent:'buy',product:document.querySelector('h1').textContent,configuration:[...chosen].map(i=>items[i].name).join(' | '),shipping_region:region,country:d==='ROW'?$('address').value.trim():country,customer_type:type,eu_vat_number:vatID,subtotal_eur:quote?net+' + quote':net,shipping_eur:ship===null?'POA':ship,display_currency:'EUR',lead_time:$('lead').textContent,page:location.origin+location.pathname,message:['Please quote before payment.', $('address').value.trim(),$('access').value].join(' ')};
   response=await fetch('/frames-sales-submit.php',{method:'POST',body:new URLSearchParams(fields)});
   const data=await response.json();
   if(!response.ok||!data.ok)throw Error(data.message||'Unable to send the enquiry.');
   finalStep=true;lock(false);calc();$('order').scrollTop=0;return
  }
  try{sessionStorage.setItem(stateKey,JSON.stringify({selected:[...chosen],type,d}))}catch{}
  response=await fetch('/stripe/create-checkout-session.php',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({product_code:family,items:paid().map(i=>items[i].sku),options:opts,customer_type:type,region,eu_country:eu?d:'',currency:'EUR',expected_total:total,frames_version:3,vat_included:true})});
  const data=await response.json();
  if(!response.ok||!data.checkout_url)throw Error(data.error||'Unable to start checkout.');
  const url=new URL(data.checkout_url);
  if(url.origin!=='https://checkout.stripe.com')throw Error('Unexpected checkout destination.');
  window.location.assign(url.href);
 }catch(e){lock(false);calc();$('note').textContent=(e instanceof SyntaxError?'The server did not return a confirmation.':e.message)+' Please try again or email sales@sim-worx.com.';$('note').scrollIntoView({block:'nearest'})}
};
window.addEventListener('pageshow',e=>{
 if(e.persisted&&busy){lock(false);calc()}
 if(new URLSearchParams(location.search).get('checkout')!=='cancelled')return;
 try{const state=JSON.parse(sessionStorage.getItem(stateKey));if(!state||!state.selected.every(i=>Number.isInteger(i)&&items[i]))return;
 chosen=new Set(state.selected);type=state.type;$('dest').value=state.d;update();gallery();sessionStorage.removeItem(stateKey);history.replaceState(null,'',location.pathname);$('checkout').click()}catch{}
});

$('checkout').onclick=$('next').onclick=()=>{if(!net&&!quote)return;finalStep=review=false;$('lines').replaceChildren();for(const i of chosen){const it=items[i],r=document.createElement('div'),n=document.createElement('span'),p=document.createElement('b');r.className='row';n.textContent=it.name;p.textContent=it.price===null?'Quote':it.price?euro(it.price):'Included';r.append(n,p);$('lines').append(r)};calc();$('order').showModal();$('order').scrollTop=0};
$('closeBtn').onclick=()=>$('order').close();function makeViewer([meshes,windows]){
const T=THREE,canvas=$('model'),scene=new T.Scene(),camera=new T.PerspectiveCamera(32,1,10,30000);
const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:true,preserveDrawingBuffer:true});renderer.setPixelRatio(Math.min(2,devicePixelRatio));
const groups=Array.from({length:17},(_,i)=>i).map(()=>new T.Group());scene.add(...groups);
const mat=(color,opts={})=>new T.MeshStandardMaterial({color,side:T.DoubleSide,roughness:.65,metalness:.18,...opts});
const steel=mat(0x29333f),trim=mat(0x465564),shellBlack=mat(0x191a1c,{roughness:.96,metalness:0}),floor=mat(0x596978),liner=mat(0x89949f),dark=mat(0x192331);
const add=(g,geo,m)=>{let mesh=new T.Mesh(geo,m);groups[g].add(mesh);return mesh};
const unpack=(s,C)=>new C(Uint8Array.from(atob(s),x=>x.charCodeAt(0)).buffer);
for(const [id,p,n,f,layer] of meshes){
 let geo=new T.BufferGeometry(),v=Float32Array.from(unpack(p,Int16Array),x=>x/10);
 geo.setAttribute('position',new T.BufferAttribute(v,3));geo.setAttribute('normal',new T.BufferAttribute(unpack(n,Int8Array),3,true));geo.setIndex(new T.BufferAttribute(unpack(f,Uint16Array),1));
 let g=layer??(id>=74&&id<=75?2:id>=52&&id<=73?1:0);
 // IOS BOX.step   •   Instructor Box, ios base, DOOR
 if(g===15||g===16){
  const part=id-300;
  const color=g===16?0x788591:[2,4,9,11].includes(part)?0x454e61:[5,14].includes(part)?0xe4e6df:part>=52||[26,32].includes(part)?0x555d64:0x292c30;
  const panel=add(g,geo,mat(color,{roughness:.89,metalness:.08}));
  const edge=new T.LineSegments(new T.EdgesGeometry(geo,38),new T.LineBasicMaterial({color:0x0b121a,transparent:true,opacity:.43}));
  panel.add(edge);continue;
 }
 if(isJet){
  geo.deleteAttribute('normal');geo.computeVertexNormals();
  let color=g===7?0x252d32:g===6?0x393e44:g===5?0x68737c:g===4?0x48535e:0x96a1a8;
  const finish=mat(color,{flatShading:true,metalness:.12,roughness:.72});
  if(id===256){finish.transparent=true;finish.opacity=.43;finish.color.setHex(0x75cfcb)}
  add(g,geo,finish);continue;
 }
 if(g===1||g===0&&[0,1,2,4,18,19,20,21,28,42,35,41,12,30,78,79].includes(id)){
 const edge=new T.LineSegments(new T.EdgesGeometry(geo,38),new T.LineBasicMaterial({color:g===1?0x152535:0x101923,transparent:true,opacity:.32}));groups[g].add(edge)}
 add(g,geo,g===2?liner:g===1?floor:g>=4?(g===6||g===7||g===8||g===9?steel:[188,189,204,164,205,193,195].includes(id)?trim:dark):shellBlack);
}
function line(g,points,color,opacity=1){let l=new T.Line(new T.BufferGeometry().setFromPoints(points),new T.LineBasicMaterial({color,transparent:true,opacity}));groups[g].add(l);return l}
for(let s of (product==='a320-full-cockpit'?[1]:[-1,1]))for(let arr of windows){
 let pts=arr.map(([x,y,z])=>new T.Vector3(s*x,y,z)),ctr=pts.reduce((a,b)=>a.add(b),new T.Vector3()).divideScalar(pts.length);
 let geo=new T.BufferGeometry().setFromPoints([ctr,...pts]);geo.setIndex(pts.flatMap((_,i)=>[0,i+1,(i+1)%pts.length+1]));geo.computeVertexNormals();
 let glass=mat(0x60b6d6,{transparent:true,opacity:.43,depthWrite:false,roughness:.16,metalness:.06});
 add(3,geo,glass);line(3,[...pts,pts[0]],0x457786,.86);
}
const led=mat(0xfffaf0,{emissive:0xfff4d0,emissiveIntensity:1.6}),bezel=mat(0x394550),red=mat(0xc72031);
const V=(x,y,z)=>new T.Vector3(x,y-2100,z-615);
function patch(fn,m,n=12,k=10){
 let a=[],f=[];for(let j=0;j<=k;j++)for(let i=0;i<=n;i++){a.push(fn(i/n,j/k));let q=j*(n+1)+i;if(i&&j)f.push(q-n-2,q-n-1,q,q-n-2,q,q-1)}
 let g=new T.BufferGeometry().setFromPoints(a);g.setIndex(f);g.computeVertexNormals();return add(2,g,m)
}
if(product==="a320-supershort")for(const s of [-1,1]){
 const roof=(u,v,h=0)=>V(s*(320+u*(355+142*v)),2644+v*214-((28+204*v)*Math.pow(u,2.7))-h,710+u*268+v*(698-u*268));
 const tile=(u,w,v,z,h,m)=>patch((a,b)=>roof(u+(w-u)*a,v+(z-v)*b,h),m);
 tile(0,1,0,1,0,liner);
 for(let v of [.33,.74])tile(0,1,v,v+.006,2,bezel);
 for(let u of [.012,.97])tile(u,u+.009,0,1,2,bezel);
 tile(.07,.304,.334,.74,5,bezel);tile(.087,.287,.35,.723,9,led);
 tile(.385,.43,.48,.61,7,dark);tile(.45,.527,.49,.61,7,red);
 tile(.695,.94,.384,.69,6,dark);tile(.95,1.04,0,1,15,trim);
 patch((u,v)=>V(s*u*320,2640+v*217-5*u,705+v*705),dark);
 patch((u,v)=>V(s*(310+12*u),2633+v*216,705+v*705),steel);
 patch((u,v)=>V(s*(u*40),2632+(.53+.052*u+.009*v)*217,705+(.53+.052*u+.009*v)*705),led);
}
// Interior geometry uses the common front bulkhead datum from both STEP assemblies.
const single=product==='a320-single-seat',short=product==='a320-supershort',full=product==='a320-full-cockpit';
const box=(g,x,y,z,w,h,d,m)=>{let mesh=add(g,new T.BoxGeometry(w,h,d),m);mesh.position.copy(V(x,y,z));return mesh};
if(!single&&!isJet){
 const side=short?1510:1785,end=short?1415:2260;
 const outline=[[-866,-146],[866,-146],[1118,480],[1510,1415],...(full?[[1785,2260],[-1785,2260]]:[]),[-1510,1415],[-1118,480]];
 const shape=new T.Shape(outline.map(([x,z])=>new T.Vector2(x,z-615)));
 const deck=add(11,new T.ExtrudeGeometry(shape,{depth:12,bevelEnabled:false}),mat(0xb28152,{metalness:0}));deck.rotation.x=Math.PI/2;deck.position.y=-762;
 const c=document.createElement('canvas');c.width=c.height=256;let ctx=c.getContext('2d'),seed=37;
 for(let i=0;i<2;i++)for(let j=0;j<2;j++){ctx.fillStyle=i===j?'#4c545d':'#545c65';ctx.fillRect(i*128,j*128,128,128)}
 for(let i=0;i<36000;i++){seed=seed*16807%2147483647;let x=seed%256;seed=seed*16807%2147483647;let y=seed%256;ctx.fillStyle=seed%3?'#131a232b':'#ffffff21';ctx.fillRect(x,y,1,2)}
 ctx.strokeStyle='#313a44';ctx.lineWidth=1.6;for(let i=0;i<=256;i+=128){ctx.strokeRect(i,0,128,256);ctx.strokeRect(0,i,256,128)}
 let tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace;tex.wrapS=tex.wrapT=T.RepeatWrapping;tex.repeat.set(.001,.001);
 let carpet=add(10,new T.ExtrudeGeometry(shape,{depth:3,bevelEnabled:false}),mat(0xffffff,{map:tex,roughness:1,metalness:0}));carpet.rotation.x=Math.PI/2;carpet.position.y=-759;
}
function instrument(x,y,w,h,kind,g){
 let c=document.createElement('canvas');c.width=c.height=256;let a=c.getContext('2d');
 a.fillStyle='#061117';a.fillRect(0,0,256,256);
 function stroke(color,...p){a.beginPath();a.strokeStyle=color;a.lineWidth=3;p.forEach(([x,y])=>a.lineTo(x,y));a.stroke()}
 a.font='bold 13px monospace';a.fillStyle='#35eb85';a.fillText(kind===0?'SPD   ALT   NAV':kind===1?'GS 240  TAS 260':'  ENG      SYS',28,23);
 if(kind===0){
 a.save();a.beginPath();a.arc(128,130,86,0,7);a.clip();a.fillStyle='#1382ef';a.fillRect(30,30,196,104);a.fillStyle='#99542a';a.fillRect(30,134,196,110);
 for(let y=72;y<202;y+=12)stroke('white',[y===132?20:107,y],[y===132?230:149,y]);a.restore();
 stroke('#ffe444',[75,131],[109,131],[109,143]);stroke('#ffe444',[181,131],[148,131],[148,143]);
 for(let y=40;y<220;y+=15){stroke('white',[24,y],[35,y]);stroke('white',[223,y],[235,y])}
 }else if(kind===1){
 for(let r=38;r<200;r+=38){a.beginPath();a.arc(128,220,r,3.8,5.63);a.strokeStyle='#bddded';a.lineWidth=2;a.stroke()}
 stroke('#14fc79',[128,217],[119,146],[165,85],[165,34]);stroke('#ffea30',[109,219],[128,210],[147,219]);
 }else{for(let x of [70,182])for(let y of [81,157]){a.beginPath();a.arc(x,y,37,3,6.1);a.strokeStyle='#e3f8f6';a.stroke();stroke('#2df575',[x,y],[x+22,y-24]);a.fillText('82.5',x-18,y+18)}}
 const tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace;
 const face=add(g,new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tex}));
 face.rotation.x=-.349;face.position.copy(V(x-3009.7,y,441-(y-1900)*.364-6));
}
if(!isJet)for(const [x,k,g] of [[2438,0,13],[2636,1,13],[3382,1,14],[3580,0,14]])instrument(x,2040,197,208,k,g);
if(!isJet){instrument(3009,2058,200,200,2,13);instrument(3009,1870,200,199,2,13);}
if(full){
 // Continue the window surrounds into a curved roof lining.
 for(const s of [-1,1]){
  const panel=(a,b,c,d,h,m)=>patch((u,v)=>{
   u=a+u*(b-a);v=c+v*(d-c);
   return V(s*(310+u*(355+525*v)),2640+v*525-(28+505*v)*Math.pow(u,2.4)-h,710+u*265+v*(1510-u*265))
  },m);
  panel(0,1,0,1,0,liner);
  for(const z of [.32,.66])panel(0,1,z,z+.005,3,bezel);
  panel(.955,1,0,1,10,trim);panel(.1,.31,.34,.63,8,bezel);panel(.11,.3,.35,.62,14,led);
  panel(.68,.91,.38,.58,9,dark);panel(.43,.48,.43,.51,7,red);
  patch((u,v)=>V(s*u*315,2635+v*520,705+v*1515),dark);
 }
}

if(isJet){
 // Separate illustrative seat and trainer fittings from the frame mesh.
 const pad=mat(0x54583e),strap=mat(0xaba58a),metal=mat(0x505c65),safety=mat(0xc69b2e);
 function block(x,y,z,w,h,d,m,r=0,g=9){const part=add(g,new T.BoxGeometry(w,h,d),m);part.position.set(x,y,z);part.rotation.x=r;return part}
 block(0,-243,437,485,136,527,metal);block(0,-153,432,423,85,447,pad);
 block(0,132,615,450,785,105,steel,.24);block(0,131,535,390,630,99,pad,.24);
 block(0,573,731,340,270,218,metal,.24);block(0,573,611,267,175,65,pad,.24);
 for(let side of [-1,1]){
  block(side*230,119,630,36,932,114,metal,.24);
  block(side*223,-111,422,39,192,437,steel);
  block(side*98,128,474,39,605,12,strap,.24);
  block(side*99,-100,385,43,12,200,strap);
  block(side*164,616,671,19,78,94,red,.24);
  block(side*208,-12,306,22,34,152,safety);
  block(side*296,-450,173,60,55,1200,steel,0,10);
  block(side*300,-230,284,72,393,70,metal,0,10);
  block(side*310,-5,300,189,48,380,trim,0,10);
  block(side*310,61,263,78,87,135,dark,0,10);
 }
 for(let z of [-356,653])block(0,-440,z,640,45,65,steel,0,10);
 for(let y of [-70,0,70,140,210,280,350])block(0,y,480+(y-130)*.245,374,6,9,dark,.24);
}
const layers=()=>{
 let has=i=>chosen.has(i), demo=!paid().length;
 if(isJet){
  const result=new Set();
  if(demo||has(0)||has(1))result.add(8);
  if(demo||[0,1,2,3,4].some(has))result.add(4);
  if(demo||[0,1,2,3,4,7].some(has))result.add(5);
  if(demo||[0,1,3,4].some(has))result.add(6);
  if(demo||[0,1,3,4,8].some(has))result.add(7);
  if(demo||[0,4,5,6].some(has))result.add(9);
  if(has(6))result.add(10);
  return [...result];
 }
 if(single){let mip=has(0)||has(1);return demo?[4,6,7,12,13]:[...(mip?[4]:[]),...(has(2)?[5]:mip?[12]:[]),...(has(1)?[13]:[]),...(has(3)?[6]:[]),...(has(4)?[7]:[]),...(has(5)?[8]:[])]}
 if(demo)return [0,1,2,4,5,6,7,8,10,11,13,14,...(short?[3]:[3,9])];
 let result=[0,1,2].filter(has);
 if((short&&has(14))||(full&&has(17)))result.push(3);
 if(has(3)||has(4))result.push(4,5);
 if(has(4))result.push(13,14);
 if(has(5))result.push(6);
 if(has(6)||has(8))result.push(7);
 if(has(7)||has(8))result.push(8);
 if(full&&has(11))result.push(15,16);
 if(full&&has(9))result.push(9);
 if(has(short?9:10)||has(short?15:16))result.push(10);
 if(has(short?15:16))result.push(11);
 return result;
};
const offsets=[[0,0,0],[0,-1100,0],[0,1520,1150],[0,0,-1700],[0,180,1850],[0,180,1850],[0,-530,2770],[-1380,0,1260],[1380,0,1260],[0,0,2440],[0,-360,0],[0,-610,0],[0,180,1850],[0,180,1850],[0,180,1850],[0,0,3200],[0,-1100,3200]];
if(isJet)offsets.splice(4,7,[0,-530,0],[0,0,-580],[0,570,-580],[0,890,-860],[0,0,0],[0,380,780],[0,-290,0]);
const boxes=groups.map(g=>new T.Box3().setFromObject(g));
function bounds(exploded){
 const total=new T.Box3();
 groups.forEach((g,i)=>{if(g.visible){let b=boxes[i].clone();if(exploded)b.translate(new T.Vector3(...offsets[i]));total.union(b)}});
 return total;
}


scene.add(new T.HemisphereLight(0xf6faff,0xc3cfdd,1.25));
for(const [x,y,z,p] of [[4,7,5,2.7],[-5,2,-3,1.6],[0,-3,4,1.05]]){let l=new T.DirectionalLight(0xffffff,p);l.position.set(x,y,z);scene.add(l)}
let yaw=.38,pitch=.16,radius=6540,focus=new T.Vector3(),mode='home',spread=0,goal=0,anim=0;
function draw(){
 let w=canvas.clientWidth,h=canvas.clientHeight;if(!w||!h)return;
 if(canvas.width!==Math.floor(w*renderer.getPixelRatio())||canvas.height!==Math.floor(h*renderer.getPixelRatio()))renderer.setSize(w,h,false);
 camera.fov=full&&mode==="roof"?70:full&&mode==="inside"&&groups[15].visible?67:32;camera.aspect=w/h;camera.updateProjectionMatrix();let d=radius*Math.max(1,1.25/camera.aspect);
 camera.position.set(Math.sin(yaw)*Math.cos(pitch)*d,Math.sin(pitch)*d,Math.cos(yaw)*Math.cos(pitch)*d).add(focus);camera.lookAt(focus);
 groups.forEach((g,i)=>{g.position.set(...offsets[i]).multiplyScalar(spread);if(i===10&&!groups[11].visible)g.position.y-=10});
 
 renderer.render(scene,camera);
}
function preset(m){
 mode=m;let b=bounds(m==='apart');if(b.isEmpty())return draw();
 let size=b.getSize(new T.Vector3());b.getCenter(focus);
 yaw=isJet?.88:.32;pitch=groups[0].visible?.12:.29;
 if(isJet&&m==='home')pitch=.42;
 if(m==='apart'){yaw=.73;pitch=.32}
 if(m==='front'){yaw=full?2.45:2.65;pitch=.18}
 if(m==='headOn'){yaw=Math.PI;pitch=.045}
 if(m==='rear'){yaw=groups[0].visible?1.13:.48;pitch=.165}
 if(m==='inside'){yaw=.015;pitch=.16}
 if(!groups[0].visible&&size.y<380)pitch=.78;
 const fit=()=>{let w=Math.abs(Math.cos(yaw))*size.x+Math.abs(Math.sin(yaw))*size.z,d=Math.abs(Math.sin(yaw))*size.x+Math.abs(Math.cos(yaw))*size.z;
 return Math.max(w/1.36,(size.y*Math.cos(pitch)+d*Math.sin(pitch)))*1.84+d*.39};
 radius=fit();if(m==="apart"&&groups[15].visible)radius*=1.22;else if(m==="apart"&&size.x>4000)radius*=.81;
 if(m==="home"&&groups[15].visible){yaw=.66;radius=groups[0].visible?9900:8200}else if(m==="home"&&groups[0].visible){radius=full?6970:5860;if(full)yaw=.15}
 if(m==='inside'&&groups[0].visible){radius=full?5150:4600;focus.set(0,-242,0);pitch=.07}
 if(m==='home'&&groups[15].visible){yaw=groups[0].visible?2.45:2.79;pitch=.18}
 if(m==='inside'&&groups[15].visible&&groups[0].visible){radius=1590;focus.set(0,-195,-85);pitch=.055;yaw=0}
 if(m==='inside'&&groups[15].visible&&!groups[0].visible){yaw=Math.PI;pitch=0;radius=5700}
 if(m==='roof'&&full){focus.set(0,720,790);yaw=.015;pitch=-.89;radius=1170}else if(m==='roof'){focus.set(0,590,440);yaw=.035;pitch=-.65;radius=2630}
 if(full){
  $('headOn').setAttribute('aria-pressed',m==='headOn');
  $('rearView').setAttribute('aria-pressed',m==='rear');
  if(m==='rear'||m==='headOn'||m==='front'||(m==='home'&&groups[15].visible)){
   const aspect=canvas.clientWidth/Math.max(1,canvas.clientHeight)||1.3;
   const width=Math.abs(Math.cos(yaw))*size.x+Math.abs(Math.sin(yaw))*size.z;
   radius=Math.max(size.y*(m==="rear"?3.06:groups[15].visible&&!groups[0].visible?2.85:2.42),width*1.95/Math.max(aspect,1.25))+size.z*.34;
  }
 }
 $('inside').setAttribute('aria-pressed',m==='inside');
 goal=+(m==='apart');$('explode').setAttribute('aria-pressed',!!goal);$('roof').setAttribute('aria-pressed',m==='roof');$('front').setAttribute('aria-pressed',m==='front');
 cancelAnimationFrame(anim);function tick(){spread+=Math.sign(goal-spread)*Math.min(.075,Math.abs(goal-spread));draw();if(spread!==goal)anim=requestAnimationFrame(tick)}tick();
}
if(full)$('rearView').onclick=()=>preset('rear');
if(full)$('headOn').onclick=()=>preset('headOn');
$('inside').onclick=()=>preset(mode==='inside'?'home':'inside');$('home').onclick=()=>preset('home');$('front').onclick=()=>preset(mode==='front'?'home':'front');$('explode').onclick=()=>preset(goal?'home':'apart');$('roof').onclick=()=>preset(mode==='roof'?'home':'roof');
function zoom(f){radius=Math.max(isJet?150:850,Math.min(25000,radius*f));draw()}
$('plus').onclick=()=>zoom(.8);$('minus').onclick=()=>zoom(1.25);
const pts=new Map();let dist=0;
canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);pts.set(e.pointerId,[e.clientX,e.clientY]);dist=0};
canvas.onpointermove=e=>{let old=pts.get(e.pointerId);if(!old)return;pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size===2){let [a,b]=pts.values(),d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(dist&&d)zoom(dist/d);dist=d;return}yaw-=(e.clientX-old[0])*.009;pitch=Math.max(-1.5,Math.min(1.5,pitch+(e.clientY-old[1])*.009));draw()};
canvas.onlostpointercapture=canvas.onpointerup=canvas.onpointercancel=e=>pts.delete(e.pointerId);
canvas.onwheel=e=>{if(document.activeElement!==canvas)return;e.preventDefault();zoom(e.deltaY>0?1.1:.91)};
canvas.onkeydown=e=>{if(!e.key.startsWith('Arrow'))return;e.preventDefault();yaw+=e.key==='ArrowRight'?.12:e.key==='ArrowLeft'?-.12:0;pitch=Math.max(-1.5,Math.min(1.5,pitch+(e.key==='ArrowUp'?.12:e.key==='ArrowDown'?-.12:0)));draw()};
new ResizeObserver(draw).observe(canvas);
return function sync(){
 const selectedLayers=layers(),demo=!paid().length;
 groups.forEach((g,i)=>g.visible=selectedLayers.includes(i));
 $('roof').disabled=single||!groups[2].visible;
 $('explode').disabled=new Set(selectedLayers.map(i=>offsets[i].join())).size<2;
 const selected=paid();
 $('modelLabel').textContent=demo?'Example build':selected.length===1?items[selected[0]].name:selected.length?selected.length+' options shown':'Select a component';
 $('model').dataset.layers=groups.map(g=>Number(g.visible)).join('');
 preset(mode==='roof'&&$('roof').disabled||mode==='apart'&&$('explode').disabled?'home':mode);
}
}







let sync3d=()=>{},enabled=true;
function showModel(on){on=enabled&&on;if($('toRefs'))$('toRefs').setAttribute('aria-pressed',!on&&section==='refs');$('studio').hidden=!on;$('photos').hidden=on;$('toModel').setAttribute('aria-pressed',on);$('toPhotos').setAttribute('aria-pressed',!on&&section==='photos');$('toRoof').setAttribute('aria-pressed',!on&&section==='roof')}
$('toModel').onclick=()=>showModel(true);$('toPhotos').onclick=()=>{showReferences=false;openPhotos(paid().pop())};
if($('toRefs'))$('toRefs').onclick=()=>{showReferences=true;openPhotos(paid().pop())};$('toRoof').onclick=()=>openPhotos(2,true);
let modelReady=false;
 const fallback=()=>{enabled=false;$('toModel').textContent='3D unavailable';$('toModel').disabled=true;openPhotos(paid().pop())};
 window.swxLoadModel=data=>{try{sync3d=makeViewer(data);modelReady=true;sync3d();$('loadingModel').hidden=true}catch(e){console.error(e);fallback()}finally{delete window.swxLoadModel}};
 const load=document.createElement('script');load.src='assets/js/swx-fr-e697c7637df9a5e9.js';load.onerror=fallback;document.body.appendChild(load);
 let initialised=false;
function openBuilder(){
 if($('large').open)$('large').close();
 showReferences=false;
 section='photos';
 if(!enabled){openPhotos(paid().pop());return}
 showModel(true);
 if(initialised)sync3d();
 initialised=true;
}
if('scrollRestoration' in history)history.scrollRestoration='manual';
window.addEventListener('pageshow', event=>{
 if(event.persisted)openBuilder();
 window.scrollTo(0,0);
});

openBuilder();update();

})();