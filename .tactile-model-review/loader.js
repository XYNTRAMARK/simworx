(() => {
  const payload=JSON.parse(document.getElementById('sw-mesh-data').textContent);
  const imports={};
  for(const [key,source] of Object.entries(payload.modules))imports['projection:'+key]=URL.createObjectURL(new Blob([source],{type:'text/javascript'}));
  const map=document.createElement('script');map.type='importmap';map.textContent=JSON.stringify({imports});document.head.appendChild(map);
  const cache=new Map();
  window.swLoadModel=async key=>{
    if(cache.has(key))return cache.get(key);
    const names={car:'racing',fighter:'fighter',airliner:'airliner',helicopter:'helicopter','light-twin':'light-twin'};
    const THREE=await import('projection:/assets/vendor/three/three.module.min.js');
    const mod=await import('projection:/assets/js/led/'+names[key]+'-model.js');
    const factory=Object.entries(mod).find(([name,v])=>name.startsWith('create')&&typeof v==='function');
    if(!factory)throw Error('CAD factory missing');
    const obj=await factory[1]();obj.updateMatrixWorld(true);
    const box=new THREE.Box3().setFromObject(obj),dim=box.getSize(new THREE.Vector3()),center=box.getCenter(new THREE.Vector3());
    if(!dim.x||!dim.y||!dim.z)throw Error('Empty CAD geometry');
    const ref=payload.references.find(r=>r.id===key).exampleDimensions;
    const width=ref.simulatorWidth,depth=ref.simulatorDepth,height=ref.simulatorHeight;
    let tris=[],spacing=Math.max(width,depth,height)/36;
    // Keep actual CAD shape; cluster nearby vertices for responsive mobile painting.
    function gather(step){
      const out=[],seen=new Set();
      obj.traverse(mesh=>{
        if(!mesh.isMesh||!mesh.geometry?.attributes?.position)return;
        const pos=mesh.geometry.attributes.position,idx=mesh.geometry.index;
        const mat=Array.isArray(mesh.material)?mesh.material[0]:mesh.material,col=mat?.color||{r:.55,g:.57,b:.59};
        const points=new Array(pos.count),vec=new THREE.Vector3();
        for(let i=0;i<pos.count;i++){
          vec.fromBufferAttribute(pos,i).applyMatrix4(mesh.matrixWorld);
          let x=(vec.x-center.x)*width/dim.x,y=(vec.y-box.min.y)*height/dim.y,z=-(vec.z-center.z)*depth/dim.z;
          points[i]=[Math.round(x/step)*step,Math.round(y/step)*step,Math.round(z/step)*step];
        }
        const count=idx?idx.count:pos.count;
        for(let i=0;i+2<count;i+=3){
          const v=[points[idx?idx.getX(i):i],points[idx?idx.getX(i+1):i+1],points[idx?idx.getX(i+2):i+2]];
          if(v.some(x=>!x))continue;
          const keys=v.map(x=>x.join(','));if(new Set(keys).size<3)continue;
          const id=keys.slice().sort().join(';');if(seen.has(id))continue;seen.add(id);
          let u=v[1].map((x,j)=>x-v[0][j]),w=v[2].map((x,j)=>x-v[0][j]),n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];
          let len=Math.hypot(...n);if(len<1e-8)continue;
          let shade=.62+.38*Math.abs((n[0]*.35+n[1]*.83+n[2]*.43)/len);
          const rgb=[col.r,col.g,col.b].map(x=>Math.max(45,Math.min(240,Math.round((.25+.75*x)*255*shade))));
          out.push({v,color:'rgb('+rgb.join(',')+')'});
        }
      });
      return out;
    }
    for(let i=0;i<6;i++){tris=gather(spacing);if(tris.length<=4600)break;spacing*=1.24;}
    if(tris.length>6000)tris=tris.filter((_,i)=>i%Math.ceil(tris.length/6000)===0);
    if(!tris.length)throw Error('No renderable triangles');
    const fastTris=gather(spacing*1.65);
    const result={width,depth,height,tris,fastTris:fastTris.length?fastTris:tris};cache.set(key,result);return result;
  };
})();
