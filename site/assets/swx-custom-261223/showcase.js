(()=>{
const $=s=>document.querySelector(s),el=(tag,text)=>{let n=document.createElement(tag);if(text)n.textContent=text;return n};
const original=[
['b23-chief-pilot-test','B23 flight test','The manufacturer’s chief pilot puts the prototype through its paces.'],
['av8b-training-platform','AV-8B Harrier trainer','Replica controls and cockpit geometry for military training.'],
['vulcan-cockpit','Vulcan bomber experience','A networked cockpit for a themed entertainment centre.'],
['b23-prototype-cockpit','B23 prototype cockpit','The instrument panel and visual system working together.'],
['787-main-instrument-panel','787 instrument panel','Panel and structural work for an airliner cockpit.'],
['concorde-engineers-station','Concorde engineer’s station','A specialist crew station for a Concorde simulator.'],
['av8b-training-mfd','AV-8B displays','Replica multifunction displays for the Harrier trainer.'],
['av8b-landing-gear-panel','AV-8B landing gear panel','A dedicated control unit for a tactical training platform.'],
['vulcan-side-panel','Vulcan side panel','A hand-weathered finish for a cockpit experience.'],
['vulcan-throttle-unit','Vulcan throttle unit','Custom throttle hardware for the Vulcan cockpit.'],
['cockpit-bulkheads-cabins','Cockpit bulkhead','A modular cabin section for a simulator installation.']
].map(([file,title,desc],i)=>({src:'/assets/swx-custom-261223/'+file+'.webp',title,desc,fit:i<4?'cover':'contain'}));
const extra=[{"src":"/assets/swx-custom-261223/concorde-installed.jpg","title":"Concorde in the cockpit","desc":"The flight engineer’s position behind the seat.","fit":"contain"},{"src":"/assets/swx-custom-261223/concorde-assembly.jpg","title":"Concorde station assembly","desc":"The panel layout before installation.","fit":"contain"},{"src":"/assets/swx-custom-261223/concorde-illuminated.jpg","title":"Concorde lighting test","desc":"The complete station with its instruments illuminated.","fit":"contain"},{"src":"/assets/swx-custom-261223/concorde-bleed.jpg","title":"Concorde air bleed controls","desc":"A closer look at the illuminated gauges and switches.","fit":"cover"},{"src":"/assets/swx-custom-261223/concorde-conditioning.jpg","title":"Concorde air conditioning controls","desc":"Detail of the air conditioning panel and its backlit markings.","fit":"cover"}];function insertConcorde(list){let anchor=list.findIndex(v=>v.src==='/assets/swx-custom-261223/concorde-engineers-station.webp');list.splice(anchor<0?list.length:anchor+1,0,...structuredClone(extra).filter(v=>!list.some(x=>x.src===v.src)));return list}
const deck={src:'/assets/swx-custom-261223/concorde-flight-deck.png',title:'Concorde flight deck',desc:'A view from behind the pilots, with the engineer’s station on the right.',fit:'cover'};
function withDeck(list){
 const i=list.findIndex(v=>v.src.startsWith('/assets/swx-custom-261223/concorde-'));
 if(!list.some(v=>v.src===deck.src))list.splice(i<0?list.length:i,0,{...deck});
 return list;
}
const studies=[{"src":"/assets/swx-custom-261223/apache-studio.jpg","title":"Apache simulator cockpit","desc":"CAD render with a matte olive finish and illustrative glazing and rivets.","fit":"contain"},{"src":"/assets/swx-custom-261223/apache-detail.jpg","title":"Apache canopy detail","desc":"A closer look at the proposed finish and fastener layout.","fit":"cover"},{"src":"/assets/swx-custom-261223/apache-drawing.png","title":"Apache engineering study","desc":"Four views from our cockpit model. Expand to see the dimensions.","fit":"contain"},{"src":"/assets/swx-custom-261223/a320-drawing.png","title":"A320 Supershort engineering study","desc":"The cockpit shell and base in plan, elevation and 3D.","fit":"contain"}];
function withStudies(list){
 const i=list.findIndex(v=>v.src==='/assets/swx-custom-261223/b23-prototype-cockpit.webp');
 list.splice(i<0?list.length:i+1,0,...structuredClone(studies).filter(v=>!list.some(x=>x.src===v.src)));
 return list
}
const openApache=new URLSearchParams(location.search).get('show')==='apache';
const openDeck=new URLSearchParams(location.search).get('show')==='concorde';
let photos=withStudies(withDeck(insertConcorde(structuredClone(original)))),at=openApache?photos.findIndex(v=>v.src===studies[0].src):openDeck?photos.findIndex(v=>v.src===deck.src):0,db;
function show(i){at=(i+photos.length)%photos.length;let item=photos[at];$('.stage').classList.toggle('technical',item.src.endsWith('-drawing.png')||item.src===studies[0].src);$('#shot').style.objectPosition=item.src===deck.src?'50% 54%':'center';$('#shot').src=item.src;$('#shot').style.objectFit=item.fit;$('#shot').alt=item.title;$('#caption').textContent=item.title;$('#desc').textContent=item.desc;$('#count').textContent='PROJECT GALLERY   /   '+String(at+1).padStart(2,'0')+'   —   '+String(photos.length).padStart(2,'0');let strip=$('#thumbs');[...strip.children].forEach((b,j)=>b.setAttribute('aria-pressed',j===at));let b=strip.children[at];if(b)strip.scrollLeft+=b.getBoundingClientRect().left-strip.getBoundingClientRect().left-(strip.clientWidth-b.clientWidth)/2}
function redraw(){let strip=$('#thumbs');$('#concorde').hidden=!photos.some(v=>v.src.startsWith('/assets/swx-custom-261223/concorde-'));strip.replaceChildren();photos.forEach((v,i)=>{let b=el('button'),img=el('img');img.loading='lazy';img.src=v.src;img.alt=v.title;b.title=v.title;b.onclick=()=>show(i);b.append(img);strip.append(b)});show(at)}
$('#prev').onclick=()=>show(at-1);$('#next').onclick=()=>show(at+1);
$('.hero').onkeydown=e=>{if(['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();show(at+(e.key==='ArrowRight'?1:-1))}};
let start;$('.stage').onpointerdown=e=>{start=e.clientX};$('.stage').onpointerup=e=>{if(start!=null&&Math.abs(start-e.clientX)>38)show(at+(start>e.clientX?1:-1));start=null};$('#shot').draggable=false;
$('#expand').onclick=()=>{$('#light img').src=photos[at].src;$('#light img').alt=$('#light p').textContent=photos[at].title;$('#light').showModal()};
document.querySelectorAll('.close').forEach(b=>b.onclick=()=>b.closest('dialog').close());redraw();
$('#concorde').onclick=()=>show(photos.findIndex(v=>v.src.startsWith('/assets/swx-custom-261223/concorde-')));
$('#apache').onclick=()=>{const i=photos.findIndex(v=>v.src.startsWith('/assets/swx-custom-261223/apache-'));if(i>=0)show(i)};

const types=[
['Full aircraft simulator','Define the aircraft, crew positions and tasks. Integrate the cockpit, controls, visuals and simulation software.'],
['Cockpit or shell','Check the footprint, sightlines, entry clearance and mounting points before detailing the structure.'],
['Panels and controls','Map each switch, instrument and control to the simulator software. Test travel, feel and feedback.'],
['Seats, liners or enclosures','Confirm ergonomics, clearances, mounting interfaces, materials and finish.'],
['Convert an existing part','Inspect the donor part and identify the mechanical and electrical interfaces to retain.'],
['Design a new part','Agree the mating dimensions and loads. Produce a CAD model and check a prototype for fit.'],
['Software or 3D environment','Define the user workflow, target platform, data interfaces and scenarios. Test a representative scene or feature.'],
['Motion system','Establish payload, centre of gravity, travel, safety limits and motion cues before selecting the system.'],
['Props, rides or attractions','Map the guest experience, operator controls, reset time, safety review and maintenance access.'],
['Help me define the scope','Start with a feasibility discussion and identify the smallest useful prototype.']];
const uses=[['Training','List the procedures learners must practise and how instructors will assess them.'],['Defence','Agree training objectives and fidelity requirements. Keep sensitive details out of the brief.'],['Entertainment or personal use','Describe what the user should see, hear and feel, and how long each session lasts.'],['Museum, TV or film','Confirm the viewing distance, period detail, handling and which features need to work.'],['Simulator manufacturer','Confirm your interfaces, delivery quantities and whether SIMWORX or your brand appears on the equipment.'],['Research or education','Identify the experiments, data to capture and how the setup needs to change between sessions.']];
const services=[
['Research and project planning','We work through the operating environment, reference material, available space and budget with you. Together we define what the first prototype needs to prove.',0],
['CAD and prototyping','We model new parts and conversions in CAD, check clearances and build prototypes before committing to production.',4],
['3D printing and metalwork','Small and large volume 3D printing, sheet metal laser cutting and bending, CNC milling and laser engraving let us make everything from a switch legend to a cockpit shell.',7],
['Software and control systems','We develop simulator software, connect physical controls to the simulated aircraft and test how each input changes the instruments and displays.',6],
['Blender and environment design','We build 3D assets, scenery and interactive environments in Blender for training scenarios, themed attractions and immersive experiences.',3],
['Assembly and integration','We bring the structure, seats, liners, panels, controls, visuals and motion together, then test the assembled system against your brief.',1]];
let step=0,chosen=[new Set(),new Set(),new Set()],notes={},labels=['Build','Use','Services','Brief'];
function selected(i){return [...chosen[i]].sort((a,b)=>a-b).map(k=>[types,uses,services][i][k])}
function guide(){return [0,1,2].flatMap(i=>selected(i).map(x=>x[1]))}
function names(i){return selected(i).map(x=>x[0]).join(', ')||'Open for discussion'}
function brief(){return ['SIMWORX   /   PROJECT BRIEF','What to build — '+names(0),'Intended use — '+names(1),'Engineering support — '+names(2),...Object.entries(notes).filter(([k,v])=>v.trim()).map(([k,v])=>k+' — '+v),'Suggested work',...guide().map(t=>'• '+t),'Next step — Review feasibility, interfaces and quantities with SIMWORX before requesting a quotation.'].join('\n\n')}
function summary(){let s=$('#summary');s.replaceChildren();let g=guide();$('#scope').textContent=g.length?'What’s involved':'Where to start';if(!g.length)s.append(el('p','Pick a project type to see the design decisions and engineering tasks it brings with it.'));else{let ul=el('ul');for(let t of [...new Set(g)])ul.append(el('li',t));s.append(ul,el('p','Indicative scope only. Cost and lead time depend on the final specification.'))}$('#reset').hidden=!g.length&&!Object.values(notes).some(Boolean)}
function move(n){step=n;render();if($('.form').getBoundingClientRect().top<80)$('.form').scrollIntoView({block:'start'})}
function render(){
let steps=$('.steps');steps.replaceChildren();labels.forEach((v,i)=>{let b=el('button',(i+1)+' · '+v);if(step===i)b.setAttribute('aria-current','step');b.onclick=()=>move(i);steps.append(b)});
let q=$('#questions');q.replaceChildren(el('h3',['What would you like to build?','Who will use it?','Where do you need our help?','Tell us what matters most.','Your project brief'][step]));
if(step<3){let opts=el('div');opts.className='opts';[types,uses,services][step].forEach(([name],i)=>{let b=el('button',name);b.setAttribute('aria-pressed',chosen[step].has(i));b.onclick=()=>{let set=chosen[step];if(set.has(i))set.delete(i);else set.add(i);b.setAttribute('aria-pressed',set.has(i));summary()};opts.append(b)});q.append(opts);
if(step===2){let all=el('button','Select full design service');all.className='under';all.style.marginTop='16px';all.onclick=()=>{chosen[2]=new Set(services.keys());render()};q.append(all)}}
if(step===3){q.append(el('p','Any details help. Leave anything undecided blank.'));for(let [k,h] of [['Project','What should someone be able to do in your simulator?'],['Existing equipment','Aircraft type, drawings, hardware or software'],['Delivery','Location, quantity and target date'],['Budget','Optional budget range and currency']]){let l=el('label',k),i=el(k==='Project'?'textarea':'input');i.id='field'+q.children.length;l.htmlFor=i.id;i.value=notes[k]||'';i.placeholder=h;i.oninput=()=>{notes[k]=i.value;summary()};q.append(l,i)}}
if(step===4){const mail=el('a','Email your brief →'),contact=el('a','Contact form'),copy=el('button','Copy brief');mail.className='cta';mail.href='mailto:info@sim-worx.com?subject=Custom%20simulator%20project&body='+encodeURIComponent(brief());contact.href='/contact.html';contact.target='_blank';contact.rel='noopener';copy.onclick=async()=>{try{await navigator.clipboard.writeText(brief());copy.textContent='Copied ✓'}catch{copy.textContent='Select and copy the text above'}};let actions=el('div');actions.className='sendBrief';actions.append(mail,copy,contact);q.append(el('pre',brief()),el('p','Open your email app to review and send your brief to info@sim-worx.com, or copy it into our contact form.'),actions)}
$('#back').hidden=step===0;$('#forward').textContent=['Choose intended use →','Choose services →','Add project details →','Review brief →','Download brief ↓'][step];summary()}
$('#forward').onclick=()=>{if(step<4)return move(step+1);let a=el('a');a.href=URL.createObjectURL(new Blob([brief()],{type:'text/plain;charset=utf-8'}));a.download='SIMWORX-project-brief.txt';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)};
$('#back').onclick=()=>move(step-1);$('#reset').onclick=()=>{notes={};chosen.forEach(s=>s.clear());move(0)};$('#partner').onclick=()=>{chosen[1].add(4);step=0;render()};render();
services.forEach(([title,text,pic],i)=>{let b=el('button',title),p=el('p',text);b.className='svc';b.append(el('span','+'));p.id='service'+i;b.setAttribute('aria-controls',p.id);$('#serviceList').append(b,p);b.onclick=()=>{document.querySelectorAll('.svc').forEach(t=>{let on=t===b;t.setAttribute('aria-expanded',on);t.nextElementSibling.hidden=!on;t.lastChild.textContent=on?'−':'+'});let v=original[pic];$('#feature').src=v.src;$('#feature').alt=$('#serviceCaption').textContent=v.title}});$('.svc').click()

function jump(){const id=location.hash.slice(1);const links={projects:'.stage',capabilities:'#services',process:'#planner',hardware:'#services',structures:'#services',development:'#services',concorde:'#concorde'};if(Object.hasOwn(links,id)){if(id==='concorde')$('#concorde').click();$(id==='concorde'?'.stage':links[id]).scrollIntoView()}}window.addEventListener('hashchange',jump);jump()})();