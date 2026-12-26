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
    let tris=[],spacing=Math.max(width,depth,height)/80;
    const group=new THREE.Group(),sourceGroup=new THREE.Group();
    sourceGroup.add(obj);sourceGroup.scale.set(width/dim.x,height/dim.y,-depth/dim.z);
    sourceGroup.position.set(-center.x*width/dim.x,-box.min.y*height/dim.y,center.z*depth/dim.z);group.add(sourceGroup);
    // The full supplied display mesh is retained in the GPU renderer, not re-quantised.
    obj.traverse(m=>{if(m.isMesh){for(const mat of (Array.isArray(m.material)?m.material:[m.material]))if(mat)mat.side=THREE.DoubleSide;}});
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
    function fallback(){
      if(tris.length)return tris;
      sourceGroup.remove(obj);obj.updateMatrixWorld(true);
      // Restore the mesh to its render group after creating the software fallback.
      for(let i=0;i<8;i++){tris=gather(spacing);if(tris.length<=9000)break;spacing*=1.25;}
      if(tris.length>12000)tris=tris.filter((_,i)=>i%Math.ceil(tris.length/12000)===0);
      sourceGroup.add(obj);if(!tris.length)throw Error('No renderable triangles');return tris;
    }
    const result={key,width,depth,height,group,fallback};cache.set(key,result);return result;
  };
  // Native GPU-backed viewport. The overlay canvas only paints handles and text.
  window.swCreateVisualRenderer=async overlay=>{
    const THREE=await import('projection:/assets/vendor/three/three.module.min.js');
    const canvas=document.createElement('canvas');canvas.className='sw-gpu-canvas';canvas.setAttribute('aria-hidden','true');
    let renderer;try{renderer=new THREE.WebGLRenderer({canvas,antialias:true,alpha:true,powerPreference:'high-performance'});}catch(e){return null;}
    overlay.before(canvas);overlay.classList.add('sw-overlay-canvas');
    const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera();camera.matrixAutoUpdate=false;camera.matrixWorldAutoUpdate=false;
    scene.add(new THREE.HemisphereLight(0xf1f6fc,0x444c55,2.1));const light=new THREE.DirectionalLight(0xffffff,2);light.position.set(-3,6,3);scene.add(light);
    let structure=new THREE.Group(),model=null,key=null,lastW=0,lastH=0,lastDpr=0;scene.add(structure);
    const parseColour=s=>{const m=String(s).match(/rgba\(([^)]+)\)/);return m?{color:new THREE.Color('rgb('+m[1].split(',').slice(0,3).join(',')+')'),opacity:+m[1].split(',')[3]}:{color:new THREE.Color(s),opacity:1};};
    function disposeGroup(group){group.traverse(m=>{if(m.geometry)m.geometry.dispose();if(m.material)m.material.dispose();});scene.remove(group);}
    function rebuild(faces,floor){
      disposeGroup(structure);structure=new THREE.Group();scene.add(structure);
      const opaque=new Map(),edges=new Map();
      for(const f of faces){
        const opt=parseColour(f.fill),v=f.verts,positions=[];
        for(let i=1;i<v.length-1;i++)positions.push(...v[0],...v[i],...v[i+1]);
        if(opt.opacity<1){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));structure.add(new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:opt.color,transparent:true,opacity:opt.opacity,depthWrite:false,side:THREE.DoubleSide})));}
        else{const id=f.fill,arr=opaque.get(id)||[];arr.push(...positions);opaque.set(id,arr);}
        if(f.stroke){const id=f.stroke,arr=edges.get(id)||[];for(let i=0;i<v.length;i++)arr.push(...v[i],...v[(i+1)%v.length]);edges.set(id,arr);}
      }
      for(const [color,pos] of opaque){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));structure.add(new THREE.Mesh(g,new THREE.MeshBasicMaterial({color,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:1,polygonOffsetUnits:1})));}
      const grid=[];for(let i=-Math.floor(floor);i<=Math.floor(floor);i++)grid.push(i,0,-floor,i,0,floor,-floor,0,i,floor,0,i);edges.set('#405365',grid);
      for(const [color,pos] of edges){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));structure.add(new THREE.LineSegments(g,new THREE.LineBasicMaterial({color,transparent:true,opacity:.85})));}
    }
    let lost=false;canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();lost=true;overlay.dispatchEvent(new Event('sw-renderer-lost'));});
    return {get key(){return key;},render(p){if(lost)return false;
      const {W,H,dpr,scale,yaw,pitch,h,cx,cz,realModel,closed,geometryKey,faces,floor}=p;
      if(W!==lastW||H!==lastH||dpr!==lastDpr){renderer.setPixelRatio(dpr);renderer.setSize(W,H,false);lastW=W;lastH=H;lastDpr=dpr;}
      if(key!==geometryKey){rebuild(faces,floor);key=geometryKey;}
      const selected=closed?null:realModel?.group||null;if(model!==selected){if(model)scene.remove(model);model=selected;if(model)scene.add(model);}if(model){model.position.set(cx,0,cz);}
      const sy=Math.sin(yaw),cy=Math.cos(yaw),sp=Math.sin(pitch),cp=Math.cos(pitch);
      // Match the existing projected screen coordinates, including its off-centre vertical origin.
      camera.matrixWorldInverse.set(-cy,0,sy,0,sp*sy,cp,sp*cy,-cp*h/2,-cp*sy,sp,-cp*cy,-12-sp*h/2,0,0,0,1);
      camera.matrixWorld.copy(camera.matrixWorldInverse).invert();camera.position.setFromMatrixPosition(camera.matrixWorld);
      camera.aspect=W/H;camera.fov=2*Math.atan(H/(24*scale))*180/Math.PI;camera.near=.1;camera.far=100;camera.updateProjectionMatrix();camera.projectionMatrix.elements[0]*=-1;camera.projectionMatrix.elements[9]=.02;camera.projectionMatrixInverse.copy(camera.projectionMatrix).invert();
      renderer.render(scene,camera);return true;
    },remove(){canvas.remove();overlay.classList.remove('sw-overlay-canvas');renderer.dispose();}};
  };
})();
