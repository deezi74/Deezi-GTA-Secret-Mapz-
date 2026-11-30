// 3D view for the vector worlds: our drawing as the ground, hills raised from the drawing's
// hill list, city blocks raised as buildings, neon pins you can click. Heights are illustrative.
let THREE, MapControls;
export async function create(el, ctx){
  if(!THREE){THREE=await import('three');({MapControls}=await import('three/addons/controls/MapControls.js'))}
  const {world:w,items,cats,onPick}=ctx;const B=w.bounds,W=B.maxX-B.minX,H=B.maxY-B.minY,cx=(B.minX+B.maxX)/2,cy=(B.minY+B.maxY)/2;
  const span=Math.max(W,H),hs=span/16; // hill height scale
  const renderer=new THREE.WebGLRenderer({antialias:true});renderer.setPixelRatio(Math.min(2,devicePixelRatio));el.appendChild(renderer.domElement);
  const P=window.VecMap.pal();
  const scene=new THREE.Scene();const sky=new THREE.Color(document.documentElement.dataset.mapstyle==='natural'?'#9cc9e6':'#14092a');scene.background=sky;scene.fog=new THREE.Fog(sky,span*.9,span*2.6);
  const cam=new THREE.PerspectiveCamera(50,1,span/2000,span*4);
  const controls=new MapControls(cam,renderer.domElement);controls.maxPolarAngle=1.36;controls.minDistance=span/120;controls.maxDistance=span*1.8;controls.enableDamping=true;controls.screenSpacePanning=false;
  const V=(x,y,h=0)=>new THREE.Vector3(x,h,-y);
  controls.target.copy(V(cx,cy));cam.position.copy(V(cx,cy-span*.55,span*.75));
  scene.add(new THREE.HemisphereLight('#fff4ff','#2b1d4a',1.2));const sun=new THREE.DirectionalLight('#ffffff',1.5);sun.position.set(-span*.4,span*.8,span*.3);scene.add(sun);
  // ground texture from the drawing
  const TS=2048,cv=document.createElement('canvas');cv.width=cv.height=TS;const c2=cv.getContext('2d');
  c2.fillStyle=P.ocean;c2.fillRect(0,0,TS,TS);const k=TS/span;
  c2.setTransform(k,0,0,-k,-(cx-span/2)*k,(cy+span/2)*k);
  window.VecMap.paint(c2,w,1/k,[cx-span/2,cy-span/2,cx+span/2,cy+span/2],P);
  const tex=new THREE.CanvasTexture(cv);tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=8;
  // terrain heights from hills, only on land
  const onLand=(x,y)=>w.land.some(p=>inside(x,y,p))&&!w.water.some(p=>inside(x,y,p));
  const height=(x,y)=>{let h=0;for(const [mx,my,r,a] of w.mountains){const d2=((x-mx)**2+(y-my)**2)/(r*r);if(d2<4)h+=a*hs*Math.exp(-d2*1.6)}return h};
  const N=160,geo=new THREE.PlaneGeometry(span,span,N,N);geo.rotateX(-Math.PI/2);geo.translate(cx,0,-cy);
  const pos=geo.attributes.position;for(let i=0;i<pos.count;i++){const x=pos.getX(i),y=-pos.getZ(i);pos.setY(i,onLand(x,y)?height(x,y)+2:-span/400)}
  geo.computeVertexNormals();
  scene.add(new THREE.Mesh(geo,new THREE.MeshLambertMaterial({map:tex})));
  // buildings
  const bl=w.blocks,box=new THREE.BoxGeometry(1,1,1);box.translate(0,.5,0);
  const bm=new THREE.MeshLambertMaterial({color:P.block,emissive:new THREE.Color(P.blockEdge),emissiveIntensity:P.glow?.22:.02});
  const inst=new THREE.InstancedMesh(box,bm,bl.length);const m4=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler();
  bl.forEach((b,i)=>{const [x,y,bw,bh,ang,hh]=b;const g=height(x,y);e.set(0,(ang||0)*Math.PI/180,0);q.setFromEuler(e);
    m4.compose(V(x,y,g),q,new THREE.Vector3(bw,Math.max(3,hh)*span/6000,bh));inst.setMatrixAt(i,m4)});
  scene.add(inst);
  // pins
  const catBy={};cats.forEach(c=>catBy[c.id]=c);const texFor={};
  const pinTex=col=>texFor[col]||(texFor[col]=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');
    g.shadowColor=col;g.shadowBlur=14;g.fillStyle=col;g.beginPath();g.arc(32,28,17,0,7);g.fill();g.shadowBlur=0;g.fillStyle='#fff';g.beginPath();g.arc(32,28,6,0,7);g.fill();
    g.fillStyle=col;g.beginPath();g.moveTo(22,40);g.lineTo(42,40);g.lineTo(32,60);g.fill();const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t})());
  const pinS=span/110,sprites={},group=new THREE.Group();scene.add(group);
  for(const it of items){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:pinTex(catBy[it.cat].color),depthTest:false}));
    s.position.copy(V(it.x,it.y,height(it.x,it.y)+pinS*.6));s.scale.set(pinS,pinS,1);s.center.set(.5,0);s.userData.id=it.id;s.visible=false;sprites[it.id]=s;group.add(s)}
  // labels
  const labels=[];
  for(const l of w.labels){if(!['region','city','water'].includes(l.kind))continue;const c=document.createElement('canvas');const fs=44;const g=c.getContext('2d');g.font=`700 ${fs}px Outfit, sans-serif`;
    c.width=Math.ceil(g.measureText(l.name).width)+24;c.height=fs+20;g.font=`700 ${fs}px Outfit, sans-serif`;g.textBaseline='middle';g.lineWidth=8;g.strokeStyle='rgba(0,0,0,.75)';g.strokeText(l.name,12,c.height/2);g.fillStyle=l.kind==='water'?'#7fd8ff':'#ffffff';g.fillText(l.name,12,c.height/2);
    const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:t,depthTest:false,transparent:true}));
    const sc=(l.kind==='region'?span/26:span/48);s.scale.set(sc*c.width/c.height,sc,1);s.position.copy(V(l.x,l.y,height(l.x,l.y)+span/60));labels.push(s);scene.add(s)}
  let ring=null;
  function select(it){if(ring){scene.remove(ring);ring=null}if(!it)return;ring=new THREE.Mesh(new THREE.RingGeometry(pinS*.5,pinS*.7,40),new THREE.MeshBasicMaterial({color:'#ffffff',side:THREE.DoubleSide,depthTest:false}));
    ring.rotation.x=-Math.PI/2;ring.position.copy(V(it.x,it.y,height(it.x,it.y)+3));scene.add(ring)}
  function lookAt(x,y,d){const t=V(x,y,height(x,y));const off=cam.position.clone().sub(controls.target);if(d)off.setLength(d);controls.target.copy(t);cam.position.copy(t.clone().add(off))}
  function focus(it){lookAt(it.x,it.y,span/12);select(it)}
  function setVisible(ids){const on=new Set(ids);for(const id in sprites)sprites[id].visible=on.has(id)}
  const ray=new THREE.Raycaster(),mv=new THREE.Vector2();let down=null;
  renderer.domElement.addEventListener('pointerdown',e=>{down=[e.clientX,e.clientY]});
  renderer.domElement.addEventListener('pointerup',e=>{if(!down||Math.hypot(e.clientX-down[0],e.clientY-down[1])>6)return;const r=renderer.domElement.getBoundingClientRect();
    mv.set((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1);ray.setFromCamera(mv,cam);const hit=ray.intersectObjects(group.children.filter(s=>s.visible))[0];if(hit)onPick(hit.object.userData.id)});
  function resize(){const r=el.getBoundingClientRect();if(!r.width)return;renderer.setSize(r.width,r.height,false);renderer.domElement.style.width='100%';renderer.domElement.style.height='100%';cam.aspect=r.width/r.height;cam.updateProjectionMatrix()}
  addEventListener('resize',resize);resize();
  let running=true,lastV=0,lastKey='';(function loop(ts){if(!running)return;requestAnimationFrame(loop);if(el.hidden)return;controls.update();renderer.render(scene,cam);
    if(ctx.onView&&ts-lastV>300){const tx=controls.target.x,ty=-controls.target.z,d=cam.position.distanceTo(controls.target),key=Math.round(tx/span*2000)+','+Math.round(ty/span*2000)+','+Math.round(d/span*400);if(key!==lastKey){lastV=ts;lastKey=key;ctx.onView(tx,ty,d)}}})(0);
  return {setVisible,focus,select,lookAt:(x,y)=>lookAt(x,y),setLabels:on=>labels.forEach(s=>s.visible=on),invalidate:resize,stop(){running=false;renderer.dispose()},whole(){controls.target.copy(V(cx,cy));cam.position.copy(V(cx,cy-span*.55,span*.75))}};
}
function inside(x,y,poly){let ins=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){const [xi,yi]=poly[i],[xj,yj]=poly[j];if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi+1e-9)+xi)ins=!ins}return ins}
