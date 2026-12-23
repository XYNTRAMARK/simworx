(()=>{
 const nav=document.querySelector('.global-nav');if(!nav)return;
 const groups=[...nav.querySelectorAll('.swx-group')],wide=matchMedia('(min-width:1101px)');
 function open(group){
  for(const g of groups){
   g.classList.toggle('is-open',group===g);
   g.querySelector('button').setAttribute('aria-expanded',String(group===g));
  }
 }
 for(const g of groups){
  const b=g.querySelector('button');
  let hover=false;
  g.addEventListener('pointerenter',e=>{if(wide.matches&&e.pointerType==='mouse'){hover=true;open(g)}});
  g.addEventListener('pointerleave',()=>{hover=false;if(g.classList.contains('is-open')&&!g.contains(document.activeElement))open(null)});
  b.addEventListener('click',()=>{open(hover||!g.classList.contains('is-open')?g:null);hover=false});
  g.addEventListener('keydown',e=>{
   if(e.key==='Escape'&&g.classList.contains('is-open')){e.stopPropagation();open(null);b.focus()}
   if(e.key==='ArrowDown'&&e.target===b){e.preventDefault();open(g);g.querySelector('a').focus()}
  });
 }
 for(const type of ['click','focusin','pointerover'])document.addEventListener(type,e=>{
  if(type==='pointerover'&&(!wide.matches||e.pointerType!=='mouse'||!nav.contains(e.target)))return;
  if(!e.target.closest('.swx-group')||(type==='click'&&e.target.closest('a')))open(null);
 });
 wide.addEventListener('change',()=>open(null));
 window.addEventListener('pageshow',()=>open(null));
})();
