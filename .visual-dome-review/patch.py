from pathlib import Path
import re,sys
def patch(s):
 def sub(a,b):
  nonlocal s
  if s.count(a)!=1:raise ValueError(f'Expected one: {a[:100]}, found {s.count(a)}')
  s=s.replace(a,b,1)
 sub('<link rel="canonical" href="https://www.sim-worx.com/led-screen-configurator.html">','<meta name="robots" content="noindex,nofollow,noarchive">')
 sub('Configure your curved LED visual system','Configure your curved or hemispherical LED visual system')
 sub('<span>3D CONFIGURATOR</span>','<span>3D CONFIGURATOR · REVIEW</span>')
 sub('<small>LED screen — P2.5 reference</small>','<small id="sw-top-screen-label">LED screen — P2.5 reference</small>')
 sub('<span>LED screen — P2.5 reference</span>','<span id="sw-line-screen-label">LED screen — P2.5 reference</span>')
 sub('<div class="desktop-preview"><div class="model-picker">','''<div class="desktop-preview"><div class="geometry-picker"><div class="choice-label" id="sw-geometry-label">Screen type</div><div class="choices two" role="group" aria-labelledby="sw-geometry-label">
 <button type="button" class="choice" data-geometry="curved" aria-pressed="true"><span class="choice-name">Curved LED</span><span class="choice-price">Instant pricing</span><span class="choice-check" aria-hidden="true"></span></button>
 <button type="button" class="choice" data-geometry="hemispherical" aria-pressed="false"><span class="choice-name">Hemispherical LED</span><span class="choice-price">Custom quotation</span><span class="choice-check" aria-hidden="true"></span></button></div></div><div class="model-picker">''')
 sub('Interactive schematic curved LED screen.','Interactive schematic LED screen.')
 sub('<div class="toolrow"><button id="sw-orbit"','''<div class="dome-tools" id="sw-dome-tools" hidden>
 <label for="sw-clearance">Lowest edge above floor (m)</label><input id="sw-clearance" data-field="clearance" type="number" step="0.05" min="0" max="2" value="0.2">
 <button type="button" id="sw-full-dome">Full Dome</button><button type="button" id="sw-dome-xray" aria-pressed="false">See through screen</button>
 <p class="note">Coverage is measured from the horizon: 100% reaches 90°. A full upper hemisphere is 360° wrap, 100% upper and 0% lower coverage.</p></div>
 <div class="toolrow"><button id="sw-orbit"''')
 sub('<label>Top (m)<input data-field="h"','<label><span id="sw-precision-h">Top (m)</span><input data-field="h"')
 sub('<label>Bottom (m)<input data-field="b"','<label><span id="sw-precision-b">Bottom (m)</span><input data-field="b"')
 sub('<p class="note">Screen price uses whole LED modules.','<p class="note" id="sw-curved-note">Screen price uses whole LED modules.')
 sub('<form class="quote-section" id="sw-quote-form">','''<section class="quote-section" id="sw-dome-enquiry" hidden><h2>REQUEST A CUSTOM QUOTATION</h2><p class="note">A hemispherical screen needs custom LED panels and a purpose-built support frame. Final pitch, resolution, installation and price are confirmed by Sim-Worx.</p><a id="sw-dome-mail" class="dome-email" href="mailto:info@sim-worx.com">Email my dome specification</a></section>
 <form class="quote-section" id="sw-quote-form">''')
 sub('    #sw-tactile-select .screen-design-instruction{','''    #sw-tactile-select [hidden]{display:none!important}
    #sw-tactile-select .geometry-picker{margin:12px}
    #sw-tactile-select .dome-tools{margin:12px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
    #sw-tactile-select .dome-tools label{font-size:12px;flex:1}
    #sw-tactile-select .dome-tools input{width:75px;background:#172630;color:white;border:1px solid #71808c;padding:8px;border-radius:5px}
    #sw-tactile-select .dome-tools p{flex-basis:100%;margin:0}
    #sw-tactile-select .dome-email{display:block;background:#ffbf00;color:#111820;text-align:center;text-decoration:none;padding:12px;border-radius:5px;font-weight:bold}
    @media(min-width:900px){#sw-tactile-select .geometry-picker,#sw-tactile-select .dome-tools{margin:12px 0}}
    #sw-tactile-select .screen-design-instruction{''')
 sub("view:'3d'};","view:'3d',geometry:'curved',clearance:.2,xray:false};")
 sub('    let priceActivated=false','''    const dome=()=>state.geometry==='hemispherical';
    const spherical=()=>{const r=state.d/2,upper=state.h*Math.PI/200,lower=state.b*Math.PI/200,centre=state.clearance+r*Math.sin(lower);return {r,upper,lower,centre,top:centre+r*Math.sin(upper),area:r*r*state.a*Math.PI/180*(Math.sin(upper)+Math.sin(lower))};};
    const curvedDefaults={d:3.5,a:180,h:2.4,b:0,clearance:.2,xray:false},domeDefaults={d:5,a:220,h:85,b:25,clearance:.2,xray:false};
    let stored={curved:{...curvedDefaults,activated:false},hemispherical:{...domeDefaults,activated:false}};
    let priceActivated=false''')
 sub("disabled=!priceActivated||!quoteReady||quoteSending;","disabled=dome()||!priceActivated||!quoteReady||quoteSending;")
 sub("    const bounds={d:[2.5,6,.1],a:[90,240,5],h:[1,4,.1],b:[0,1.8,.1],cx:[-1.2,1.2,.1],cz:[-1.2,1.2,.1]};","""    const bounds={d:[2.5,6,.1],a:[90,240,5],h:[1,4,.1],b:[0,1.8,.1],clearance:[0,2,.05],cx:[-1.2,1.2,.1],cz:[-1.2,1.2,.1]};
    function updateGeometry(){
      const isDome=dome();bounds.a=isDome?[90,360,5]:[90,240,5];bounds.h=isDome?[10,100,5]:[1,4,.1];bounds.b=isDome?[0,100,5]:[0,1.8,.1];
      for(const key of ['a','h','b'])for(const i of root.querySelectorAll('[data-field="'+key+'"]')){i.min=bounds[key][0];i.max=bounds[key][1];i.step=key==='a'||isDome?'1':'.01';}
      for(const [key,label] of [['h',isDome?'Upper coverage':'Screen top'],['b',isDome?'Lower coverage':'Screen bottom']]){const card=root.querySelector('[data-dim="'+key+'"]');card.querySelector('label').textContent=label;card.setAttribute('aria-label',label);card.querySelector('input').setAttribute('aria-label',label+(isDome?' (%)':' (m)'));card.querySelector('.dim-unit').textContent=isDome?'%':'m';$('#sw-precision-'+key).textContent=label+(isDome?' (%)':' (m)');}
      root.querySelectorAll('[data-geometry]').forEach(e=>e.setAttribute('aria-pressed',String(e.dataset.geometry===state.geometry)));
      $('#sw-dome-tools').hidden=!isDome;$('#sw-dome-enquiry').hidden=!isDome;$('#sw-quote-form').hidden=isDome;$('#sw-curved-note').hidden=isDome;$('#sw-dome-xray').setAttribute('aria-pressed',String(state.xray));
      $('#sw-top-screen-label').textContent=$('#sw-line-screen-label').textContent=isDome?'Hemispherical LED screen':'LED screen — P2.5 reference';
      $('#sw-size-price-hint').textContent=isDome?'Custom spherical panels and support frame — price on application.':'Adjust a screen dimension to calculate your estimate.';
    }""")
 sub("k==='a'?String(Math.round(v))","(k==='a'||(dome()&&(k==='h'||k==='b')))?String(Math.round(v))")
 sub("if(k==='h')lo=Math.max(lo,state.b+.8);if(k==='b')hi=Math.min(hi,state.h-.8);","if(!dome()){if(k==='h')lo=Math.max(lo,state.b+.8);if(k==='b')hi=Math.min(hi,state.h-.8);}")
 sub("if(precise)step=k==='a'?1:.01;","if(precise)step=k==='a'||(dome()&&(k==='h'||k==='b'))?1:.01;")
 sub('["d","a","h","b"].includes(k)','["d","a","h","b","clearance"].includes(k)')
 sub('      // Card inputs and alternate precision fields are synchronized below.','      updateGeometry();\n      // Card inputs and alternate precision fields are synchronized below.')
 sub('      applyPriceGate();\n      root.querySelectorAll','''      applyPriceGate();
      if(dome()){
        const m=spherical();$('#sw-area').textContent=m.area.toFixed(1)+' m² · '+tariff.pitches[selected].label;
        $('#sw-top-total-label').textContent='Custom quotation';$('#sw-size-price-hint').hidden=false;
        $('#sw-structure').textContent=$('#sw-price').textContent='POA';
        root.querySelectorAll('[id^="sw-item-"]').forEach(e=>e.textContent='POA');
        $('#sw-modules').textContent='Spherical surface '+m.area.toFixed(1)+' m² · overall height '+m.top.toFixed(2)+' m';
        $('#sw-estimate-note').textContent='Custom LED panels, engineered frame and all selected equipment require a bespoke quotation; curved-screen pricing does not apply.';
        $('#sw-spares-note').textContent='Matching spare modules to be specified with the custom system.';
        for(const b of root.querySelectorAll('[data-choice] .choice-price'))b.textContent='With quotation';
        const spec=['Hemispherical LED visual system','Simulator: '+$('#sw-model-type').selectedOptions[0].textContent,'Diameter: '+state.d+' m','Wrap: '+state.a+'°','Upper coverage: '+state.h+'%','Lower coverage: '+state.b+'%','Lowest edge: '+state.clearance+' m above floor','Surface: '+m.area.toFixed(1)+' m²','Requested pitch: '+tariff.pitches[selected].label,'Controller: '+controller.label,'Spares: '+percent+'%','Warranty: '+warranty.label,'Installation: '+service.label].join('\\n');
        $('#sw-dome-mail').href='mailto:info@sim-worx.com?subject='+encodeURIComponent('Hemispherical LED quotation request')+'&body='+encodeURIComponent(spec);
      }else{
        // Restore fixed-price option captions after switching back from a custom dome.
        for(const b of root.querySelectorAll('[data-choice="controller"],[data-choice="warranty"],[data-choice="service"]')){
          const k=b.dataset.choice,v=b.dataset.value,t=(k==='controller'?tariff.controller:k==='warranty'?tariff.warranty:tariff.services)[v];
          b.querySelector('.choice-price').textContent=t.price===0?(k==='warranty'?'Included':'€0'):money(t.price)+(t.provisional?' est.':'');
        }
        for(const b of root.querySelectorAll('[data-choice="spares"][data-value="0"],[data-choice="spares"][data-value="custom"]'))b.querySelector('.choice-price').textContent=b.dataset.value==='0'?'€0':'POA';
      }
      root.querySelectorAll''')
 # Physical vertical coordinates for the spherical surface.
 sub('const rad=state.d/2, half=state.a*Math.PI/360,scale=', 'const rad=state.d/2, half=state.a*Math.PI/360,dm=dome()?spherical():null,physicalTop=dm?dm.top:state.h,scale=')
 sub('Math.max(state.h,realModel?.height||0)','Math.max(physicalTop,realModel?.height||0)')
 sub('yy=y-state.h/2','yy=y-physicalTop/2')
 sub('function at(t,y){return p(rad*Math.sin(t),y,rad*Math.cos(t));}', '''function at(t,y,upper=false){if(dm){const phi=upper?dm.upper:-dm.lower;return p(rad*Math.cos(phi)*Math.sin(t),dm.centre+rad*Math.sin(phi),rad*Math.cos(phi)*Math.cos(t));}return p(rad*Math.sin(t),y,rad*Math.cos(t));}''')
 sub('const panelLayout=layout($(\'#sw-pitch\').value),n=Math.min(72,panelLayout.cols),','const panelLayout=layout($(\'#sw-pitch\').value),n=dm?Math.max(12,Math.round(state.a/7.5)):Math.min(72,panelLayout.cols),')
 sub("JSON.stringify([state.d,state.a,state.h,state.b,state.cx,state.cz,realModel?.key,$('#sw-pitch').value])","JSON.stringify([state.geometry,state.clearance,state.xray,state.d,state.a,state.h,state.b,state.cx,state.cz,realModel?.key,$('#sw-pitch').value])")
 sub('      for(let i=0;i<n;i++){const t=ts[i],u=ts[i+1],m=(t+u)/2;','''      if(dm){
        const rows=Math.max(6,Math.ceil((dm.upper+dm.lower)*18/Math.PI));
        const sphere=(t,phi)=>[rad*Math.cos(phi)*Math.sin(t),dm.centre+rad*Math.sin(phi),rad*Math.cos(phi)*Math.cos(t)];
        for(let i=0;i<n;i++){const t=ts[i],u=ts[i+1];for(let j=0;j<rows;j++){const lo=-dm.lower+(dm.upper+dm.lower)*j/rows,hi=-dm.lower+(dm.upper+dm.lower)*(j+1)/rows;const v=[sphere(t,lo),sphere(u,lo),sphere(u,hi),sphere(t,hi)];face(v,state.xray?'rgba(65,108,137,0.12)':'#425e72','#7893a6',.55);}}
        for(const t of [-half,0,half]){const [x,y,z]=sphere(t,-dm.lower);if(y>.05)box(x-.035,0,z-.035,x+.035,y,z+.035,[85,105,117]);}
      }else{
      for(let i=0;i<n;i++){const t=ts[i],u=ts[i+1],m=(t+u)/2;''')
 sub('      if(!gpu&&realModel){','      }\n      if(!gpu&&realModel){')
 sub('h:state.h,cx:state.cx','h:physicalTop,cx:state.cx')
 sub("gripLabel[k]+' '+fmt(k,state[k])+' m'","(dm?(k==='h'?'UPPER':'LOWER'):gripLabel[k])+' '+fmt(k,state[k])+(dm?'%':' m')")
 sub("a=p(-rad,state.b,-.48);b=p(rad,state.b,-.48);","a=p(-rad,dm?dm.centre:state.b,-.48);b=p(rad,dm?dm.centre:state.b,-.48);")
 sub("point:at(t,state.h)","point:at(t,state.h,true)")
 sub("line(ts.map(t=>at(t,y)),","line(ts.map(t=>at(t,y,k==='h')),")
 sub("grip=at(0,y);","grip=at(0,y,k==='h');")
 sub('at(t,state.b+.035)','at(t,dm?state.b:state.b+.035)')
 sub("k==='h'||k==='b'?-dy/(projectScale*Math.max(.35,Math.abs(Math.cos(state.pitch))))","k==='h'||k==='b'?(dome()?(k==='h'?-dy:dy)*100/(projectScale*Math.max(state.d/2,1)):-dy/(projectScale*Math.max(.35,Math.abs(Math.cos(state.pitch)))))")
 sub("    $('#sw-reset').onclick=()=>{priceActivated=false;","""    function geometryChange(g){
      if(g===state.geometry)return;
      stored[state.geometry]={d:state.d,a:state.a,h:state.h,b:state.b,clearance:state.clearance,xray:state.xray,activated:priceActivated};
      const prev=stored[g];Object.assign(state,prev,{geometry:g,mode:'orbit'});priceActivated=prev.activated;$('#sw-pitch-change').textContent='';sync();
    }
    root.querySelectorAll('[data-geometry]').forEach(b=>b.onclick=()=>geometryChange(b.dataset.geometry));
    $('#sw-full-dome').onclick=()=>{Object.assign(state,{a:360,h:100,b:0,xray:true,mode:'orbit'});priceActivated=true;sync();};
    $('#sw-dome-xray').onclick=()=>{state.xray=!state.xray;sync();};
    $('#sw-reset').onclick=()=>{priceActivated=false;""")
 sub("Object.assign(state,{d:3.5,a:180,h:2.4,b:0,cx:0,cz:0,mode:'orbit',yaw:-.48,pitch:.44,zoom:1,view:'3d'});sync();","Object.assign(state,dome()?domeDefaults:curvedDefaults,{cx:0,cz:0,mode:'orbit',yaw:-.48,pitch:.44,zoom:1,view:'3d'});sync();")
 # No accidental curved quote for a dome, even on programmatic submit.
 sub('if(btn.disabled||!priceActivated||!quoteReady)return;','if(dome()||btn.disabled||!priceActivated||!quoteReady)return;')
 return s
if __name__=='__main__':Path(sys.argv[2]).write_text(patch(Path(sys.argv[1]).read_text()))
