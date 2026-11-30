// 3D view: the whole map as a ground plane, a sharp detail patch around where you look,
// and buildings raised from the map's roof shapes. Building heights are illustrative.
let THREE, MapControls;
export async function create(el, ctx){
  if(!THREE){THREE=await import('three');({MapControls}=await import('three/addons/controls/MapControls.js'))}
  const {geo, atlas, man, items, cats, onPick, base} = ctx;
  const renderer=new THREE.WebGLRenderer({antialias:true});renderer.setPixelRatio(Math.min(2,devicePixelRatio));
  el.appendChild(renderer.domElement);
  const scene=new THREE.Scene();const sky=new THREE.Color('#1a0b2e');scene.background=sky;scene.fog=new THREE.Fog(sky,9000,26000);
  const cam=new THREE.PerspectiveCamera(50,1,5,60000);
  const controls=new MapControls(cam,renderer.domElement);controls.maxPolarAngle=1.38;controls.minDistance=60;controls.maxDistance=24000;controls.enableDamping=true;controls.screenSpacePanning=false;
  controls.target.set(-1000,0,-300);cam.position.set(-1000,9000,6500);
  scene.add(new THREE.HemisphereLight('#ffe9ff','#2b1d4a',1.15));const sun=new THREE.DirectionalLight('#ffffff',1.6);sun.position.set(-3000,6000,2500);scene.add(sun);
  const P=(x,y,h=0)=>new THREE.Vector3(x,h,-y);
  // ground from overview image (zoom-4 extent)
  const ov=man.overview, r=ov.range, s4=16/32; // px per metre at z4 = 2^4/32
  const gx0=r[0][0]*256/s4-16384, gx1=(r[1][0]+1)*256/s4-16384, gy0=16384-r[0][1]*256/s4, gy1=16384-(r[1][1]+1)*256/s4;
  const tex=await new THREE.TextureLoader().loadAsync(base+'tiles/overview.jpg');tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=8;
  const ground=new THREE.Mesh(new THREE.PlaneGeometry(gx1-gx0,gy0-gy1),new THREE.MeshLambertMaterial({map:tex}));
  ground.rotation.x=-Math.PI/2;ground.position.set((gx0+gx1)/2,0,-(gy0+gy1)/2);scene.add(ground);
  const sea=new THREE.Mesh(new THREE.PlaneGeometry(200000,200000),new THREE.MeshBasicMaterial({color:man.ocean||'#2f90b0'}));sea.rotation.x=-Math.PI/2;sea.position.y=-2;scene.add(sea);
  // detail patch + buildings around the target
  const PATCH=1280, Z=6, PPM=2; // metres, zoom, px per metre
  const patch={mesh:null,bld:null,cx:null,cy:null,busy:false};
  const isRoof=(r,g,b)=>r>=105&&r<=215&&b-r>=24&&b-r<=62&&g-r>=7&&g-r<=32;
  async function buildPatch(cx,cy){
    patch.busy=true;
    const px0=Math.floor(((cx-PATCH/2)+16384)*PPM), py0=Math.floor((16384-(cy+PATCH/2))*PPM), W=PATCH*PPM;
    const cv=document.createElement('canvas');cv.width=cv.height=W;const c2=cv.getContext('2d');
    const t0x=Math.floor(px0/256),t0y=Math.floor(py0/256),t1x=Math.floor((px0+W)/256),t1y=Math.floor((py0+W)/256);
    const jobs=[];for(let ty=t0y;ty<=t1y;ty++)for(let tx=t0x;tx<=t1x;tx++)jobs.push(atlas.draw(c2,Z,tx,ty,tx*256-px0,ty*256-py0,256));
    await Promise.all(jobs);
    const t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;
    const m=new THREE.Mesh(new THREE.PlaneGeometry(PATCH,PATCH),new THREE.MeshLambertMaterial({map:t}));m.rotation.x=-Math.PI/2;m.position.set(cx,.6,-cy);
    // building detection on a 2 m grid, then row runs per connected roof patch
    const G=2, N=Math.floor(PATCH/G), data=c2.getImageData(0,0,W,W).data, mask=new Uint8Array(N*N), col=new Float32Array(N*N*3);
    for(let j=0;j<N;j++)for(let i=0;i<N;i++){const o=((j*G*PPM+1)*W+(i*G*PPM+1))*4,rr=data[o],gg=data[o+1],bb=data[o+2];
      if(isRoof(rr,gg,bb)){const k=j*N+i;mask[k]=1;col[k*3]=rr/255;col[k*3+1]=gg/255;col[k*3+2]=bb/255}}
    // label components (4-neighbour) to share one height per building
    const lab=new Int32Array(N*N).fill(-1),sizes=[];const stack=[];
    for(let k=0;k<N*N;k++){if(!mask[k]||lab[k]>=0)continue;const id=sizes.length;let n=0;stack.push(k);lab[k]=id;
      while(stack.length){const q=stack.pop();n++;const qi=q%N,qj=(q/N)|0;
        for(const nb of [qi>0?q-1:-1,qi<N-1?q+1:-1,qj>0?q-N:-1,qj<N-1?q+N:-1])if(nb>=0&&mask[nb]&&lab[nb]<0){lab[nb]=id;stack.push(nb)}}
      sizes.push(n)}
    const hubs=[[-660,-147,1.9],[1730,763,1.1],[1858,2029,1.0],[-1182,102,.5]];
    const heights=sizes.map((n,id)=>{if(n<5)return 0;const h1=((id*2654435761)>>>0)/4294967296;return n});
    const runs=[];
    for(let j=0;j<N;j++){let i=0;while(i<N){const k=j*N+i;if(lab[k]<0||sizes[lab[k]]<5){i++;continue}const id=lab[k];let e=i;while(e+1<N&&lab[j*N+e+1]===id)e++;runs.push([i,e,j,id]);i=e+1}}
    const geoB=new THREE.BoxGeometry(1,1,1);geoB.translate(0,.5,0);
    const mat=new THREE.MeshLambertMaterial({color:'#ffffff'});const inst=new THREE.InstancedMesh(geoB,mat,runs.length||1);
    const mtx=new THREE.Matrix4(),q=new THREE.Quaternion(),sc=new THREE.Vector3(),ps=new THREE.Vector3(),cl=new THREE.Color();
    const hOf={};
    runs.forEach(([i0,i1,j,id],n)=>{
      if(hOf[id]==null){const n2=sizes[id];const rnd=((id*2654435761+Math.round(cx))>>>0)/4294967296;
        let x=0,y=0;// approx centre of first run for hub boost
        const wx=cx-PATCH/2+(i0+.5)*G, wy=cy+PATCH/2-(j+.5)*G;let boost=0;for(const [hx,hy,b] of hubs){boost+=b*Math.exp(-Math.hypot(wx-hx,wy-hy)/1400)}
        let h=4+Math.sqrt(n2)*G*.35*(1+rnd)*(1+boost*2.6)+rnd*6;if(boost<.3)h=Math.min(h,n2>800?20:34);hOf[id]=Math.min(190,h)}
      const len=(i1-i0+1)*G;ps.set(cx-PATCH/2+(i0*G)+len/2,0,-(cy+PATCH/2-(j+.5)*G));sc.set(len,hOf[id],G);mtx.compose(ps,q,sc);inst.setMatrixAt(n,mtx);
      const k=j*N+i0;cl.setRGB(col[k*3]*1.05,col[k*3+1]*1.05,col[k*3+2]*1.1);inst.setColorAt(n,cl)});
    inst.count=runs.length;inst.instanceMatrix.needsUpdate=true;if(inst.instanceColor)inst.instanceColor.needsUpdate=true;
    if(patch.mesh){scene.remove(patch.mesh);patch.mesh.material.map.dispose();patch.mesh.geometry.dispose()}
    if(patch.bld){scene.remove(patch.bld);patch.bld.geometry.dispose()}
    scene.add(m);scene.add(inst);patch.mesh=m;patch.bld=inst;patch.cx=cx;patch.cy=cy;patch.busy=false;
  }
  // markers as points
  const sprite=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d');x.beginPath();x.arc(32,32,27,0,7);x.fillStyle='#fff';x.fill();return new THREE.CanvasTexture(c)})();
  const colorOf={};cats.forEach(c=>colorOf[c.id]=new THREE.Color(c.color));
  let pts=null,vis=[];
  function setVisible(ids){if(pts){scene.remove(pts);pts.geometry.dispose()}const want=new Set(ids);vis=items.filter(it=>want.has(it.id));
    const p=new Float32Array(vis.length*3),c=new Float32Array(vis.length*3);
    vis.forEach((it,i)=>{p[i*3]=it.x;p[i*3+1]=it.cat==='landmarks'?14:24;p[i*3+2]=-it.y;const k=colorOf[it.cat];c[i*3]=k.r;c[i*3+1]=k.g;c[i*3+2]=k.b});
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('color',new THREE.BufferAttribute(c,3));
    pts=new THREE.Points(g,new THREE.PointsMaterial({size:11,sizeAttenuation:false,vertexColors:true,map:sprite,alphaTest:.5}));pts.renderOrder=3;scene.add(pts)}
  // labels
  function label(text,x,y,size,color){const c=document.createElement('canvas'),k=c.getContext('2d');const f=`700 ${size*2}px Teko, Outfit, sans-serif`;k.font=f;
    c.width=Math.ceil(k.measureText(text).width)+24;c.height=size*2+18;const k2=c.getContext('2d');k2.font=f;k2.textBaseline='middle';k2.lineWidth=7;k2.strokeStyle='rgba(13,7,23,.85)';k2.strokeText(text,12,c.height/2);k2.fillStyle=color;k2.fillText(text,12,c.height/2);
    const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c),depthTest:false,transparent:true,sizeAttenuation:false}));
    sp.scale.set(c.width/c.height*.05,.05,1).multiplyScalar(size>20?1.25:.8);sp.position.copy(P(x,y,60));sp.renderOrder=9;scene.add(sp);sp.userData.kind=size>20?'region':'city';return sp}
  const labels=geo.labels.filter(l=>l.kind!=='district').map(l=>label(l.kind==='region'?l.name.toUpperCase():l.name,l.x,l.y,l.kind==='region'?26:16,l.kind==='region'?'#ff6fb5':'#ffffff'));
  const ring=new THREE.Mesh(new THREE.RingGeometry(18,28,40),new THREE.MeshBasicMaterial({color:'#ff2e88',side:THREE.DoubleSide,depthTest:false}));ring.rotation.x=-Math.PI/2;ring.visible=false;ring.renderOrder=10;scene.add(ring);
  // picking
  const ray=new THREE.Raycaster(),v2=new THREE.Vector2();let down=null;
  renderer.domElement.addEventListener('pointerdown',e=>{down=[e.clientX,e.clientY]});
  renderer.domElement.addEventListener('pointerup',e=>{if(!down||Math.hypot(e.clientX-down[0],e.clientY-down[1])>6||!pts)return;
    const rc=renderer.domElement.getBoundingClientRect();v2.set((e.clientX-rc.left)/rc.width*2-1,-(e.clientY-rc.top)/rc.height*2+1);ray.setFromCamera(v2,cam);
    ray.params.Points.threshold=Math.max(4,cam.position.distanceTo(controls.target)/90);const hit=ray.intersectObject(pts)[0];if(hit)onPick(vis[hit.index].id)});
  function resize(){const w=el.clientWidth,h=el.clientHeight;if(!w||!h)return;renderer.setSize(w,h,false);renderer.domElement.style.width='100%';renderer.domElement.style.height='100%';cam.aspect=w/h;cam.updateProjectionMatrix()}
  new ResizeObserver(resize).observe(el);resize();
  let running=true,last=0,lastV=0,lastKey='';
  (function loop(ts){if(!running)return;requestAnimationFrame(loop);if(el.offsetParent===null)return;controls.update();
    const d=cam.position.distanceTo(controls.target),tx=controls.target.x,ty=-controls.target.z;
    if(d<4200&&!patch.busy&&ts-last>350&&(patch.cx==null||Math.hypot(tx-patch.cx,ty-patch.cy)>PATCH*.3)){last=ts;buildPatch(Math.round(tx/50)*50,Math.round(ty/50)*50)}
    if(patch.mesh){const on=d<5200;patch.mesh.visible=on;patch.bld.visible=on}
    labels.forEach(s=>{s.visible=s.userData.kind==='region'?d>2500:d<9000});
    ring.scale.setScalar(Math.max(1,d/1600));renderer.render(scene,cam);
    if(ctx.onView&&ts-lastV>300){const key=Math.round(tx/4)+','+Math.round(ty/4)+','+Math.round(d/20);if(key!==lastKey){lastV=ts;lastKey=key;ctx.onView(tx,ty,d)}}})(0);
  function focus(it){const off=cam.position.clone().sub(controls.target).setLength(900);controls.target.copy(P(it.x,it.y));cam.position.copy(controls.target).add(off);select(it)}
  function select(it){if(!it){ring.visible=false;return}ring.visible=true;ring.position.copy(P(it.x,it.y,3))}
  return {setVisible,focus,select,setLabels:on=>labels.forEach(s=>s.material.opacity=on?1:0),invalidate:resize,stop(){running=false},
    lookAt(x,y){controls.target.copy(P(x,y));cam.position.copy(P(x,y,1300)).add(new THREE.Vector3(0,0,1100))}};
}
