// "Inside" pages: approximate 3D and top-down layouts of robbable stores, banks, vaults and heist buildings.
// Layouts are drawn by this site from guide descriptions (data/layouts/*.json); no real floor plans are published,
// so sizes and positions are estimates. 3D uses three.js (OrbitControls + CSS2D labels); the Plan view is SVG.
(function(){
  const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const norm=s=>String(s||'').toLowerCase().replace(/&/g,' and ').replace(/[^a-z0-9]+/g,' ').trim();
  const KIND={bank:'Bank',vault:'Vault bank',jewelry:'Jewelry store',pawn:'Pawn shop',payday:'Payday loan store',store:'Store hold-up',gas:'Gas station',fastfood:'Fast food',heist:'Heist',gang:'Gang operation',armored:'Armored truck'};
  const GAME={gta6:'GTA 6',gtav:'GTA V',gtao:'GTA Online',rdr2:'Red Dead 2'};
  const CONF={high:['Guides agree','pos'],medium:['One detailed guide','mid'],low:['Mostly typical for the type','low']};
  const MARK={safe:['🔐','#ffd166','Safe'],vault:['🏦','#ffd166','Vault'],camera:['📹','#ff5d73','Camera'],alarm:['🚨','#ff5d73','Alarm'],guard:['💂','#ff8a3d','Guard'],
    staff:['🧑‍💼','#a5b4fc','Staff'],cash:['💵','#b6f23b','Cash'],cases:['💎','#22d3ee','Display cases'],keycard:['🪪','#b07bff','Keycard'],tapes:['📼','#ff5d73','Camera tapes'],
    exit:['🚪','#34d399','Exit'],loot:['💰','#b6f23b','Loot'],drill:['🛠️','#ffd166','Drill point'],stairs:['🪜','#94a3b8','Stairs'],elevator:['🛗','#94a3b8','Elevator'],
    vent:['🌀','#94a3b8','Vent'],panel:['🎛️','#ff5d73','Security panel'],van:['🚐','#ff8a3d','Van'],getaway:['🏁','#34d399','Getaway']};
  const ROOM={public:['#38bdf8','Public area'],staff:['#a78bfa','Staff only'],office:['#818cf8','Office'],secure:['#f472b6','Secure room'],vault:['#fbbf24','Vault'],
    storage:['#94a3b8','Storage'],hall:['#64748b','Hall'],security:['#fb7185','Security room'],outside:['#4ade80','Outside'],stairs:['#cbd5e1','Stairs']};
  const DOOR={main:['#34d399','Main door'],back:['#ff8a3d','Back door'],staff:['#60a5fa','Staff door'],locked:['#ff5d73','Locked door'],keycard:['#b07bff','Keycard door'],
    vault:['#fbbf24','Vault door'],fire:['#f97316','Fire exit'],roof:['#22d3ee','Roof access']};
  const NOTE='Approximate layout. No real floor plans of these buildings are published, so this site drew it from what guides describe. Room sizes and positions are estimates; the order of rooms, doors and what is in them follows the guides.';
  const I={index:null,cache:{},cur:null};
  async function load(){if(I.index)return I.index;try{const r=await fetch('data/layouts/index.json');I.index=r.ok?await r.json():[]}catch(e){I.index=[]}return I.index}
  async function get(id){if(!I.cache[id]){const r=await fetch('data/layouts/'+encodeURIComponent(id)+'.json');if(!r.ok)throw new Error('layout '+id);I.cache[id]=await r.json()}return I.cache[id]}
  // ---------- which layouts fit a map item (robbery pin or GTADB landmark)
  const STOP=new Set(['the','and','of','a','store','stores','shop','shops','small','bank','banks','vault','vaults','second','branch','branches','co','inc','llc','jewelry','jewelers','jewellers','pawn','payday','loan','loans','other','big','job','jobs','main']);
  const toks=s=>norm(s).split(' ').filter(w=>w&&!STOP.has(w)&&!/^\d+$/.test(w));
  const SUBKIND={bank:['bank'],vault:['vault'],payday:['payday'],jewelry:['jewelry'],pawn:['pawn'],gangop:['gang']};
  const LSTOP=new Set(['the','and','of','a','co','inc','llc','s']);
  const ltoks=s=>norm(s).split(' ').filter(w=>w&&!LSTOP.has(w));
  const same=(a,b)=>a.length===b.length&&a.every(w=>b.includes(w));
  function match(it,game){
    const ix=I.index||[];const pool=ix.filter(l=>l.game===(game||'gta6'));
    if(it.cat==='landmarks'){ // a named place: its name must equal a listed store or bank name, and the listed area must fit
      const n=ltoks(it.name);if(!n.length)return [];const where=ltoks([it.district,it.city,it.area].join(' '));const out=[];
      for(const l of pool)for(const a of l.applies_to){const [main,...rest]=a.split(/\s+-\s+|\s*\(|,/);if(!same(n,ltoks(main)))continue;
        const ar=ltoks(rest.join(' ').replace(/\)/g,'')).filter(w=>!['second','vault','branch','small','bank','big','main','stop','third','credit','check','branches'].includes(w));
        if(ar.length&&!ar.every(w=>where.includes(w)))continue;out.push(l);break}
      return out.slice(0,4)}
    const kinds=it.cat==='robberies'?SUBKIND[it.sub]:null;if(!kinds)return [];
    const t=toks(it.name);const scored=[];
    for(const l of pool){if(!kinds.includes(l.kind))continue;let best=0;
      for(const a of l.applies_to){const ta=toks(a);if(!ta.length||!t.length)continue;
        if(ta.every(w=>t.includes(w))||t.every(w=>ta.includes(w)))best=Math.max(best,ta.filter(w=>t.includes(w)).length+(l.applies_to.length===1?.5:0))}
      if(best)scored.push([best,l])}
    if(scored.length){scored.sort((a,b)=>b[0]-a[0]);const top=scored[0][0];return scored.filter(s=>s[0]>=top-.5).slice(0,4).map(s=>s[1])}
    const ofKind=pool.filter(l=>kinds.includes(l.kind));
    if(it.sub==='gangop')return [];
    if(/\b(stores|shops|banks|vaults)\b/i.test(it.name))return ofKind.slice(0,6);
    const generic=ofKind.filter(l=>/-(type|standard)-|-standard$|-typical|large-vault/.test(l.id));
    return (generic.length?generic:ofKind.slice().sort((a,b)=>b.applies_to.length-a.applies_to.length)).slice(0,2)}
  function linkBox(list,heading){if(!list||!list.length)return '';
    return `<div class="box in-links"><h4>${esc(heading||'See inside (approximate 3D layout)')}</h4>${list.map(l=>`<a class="btn" href="#inside/${esc(l.id)}">🏗️ ${esc(l.name)}<small>${esc(KIND[l.kind]||l.kind)} · ${l.floors} floor${l.floors>1?'s':''}</small></a>`).join('')}<p class="prec">Drawn from guide descriptions, not a real floor plan.</p></div>`}
  // ---------- geometry helpers: merged wall lines with door gaps cut out
  function wallSegs(fl){
    const H=new Map(),V=new Map();const k=v=>Math.round(v*100)/100;
    const add=(m,key,a,b)=>{key=k(key);if(!m.has(key))m.set(key,[]);m.get(key).push([a,b])};
    for(const r of fl.rooms){if(r.type==='outside')continue;add(H,r.y,r.x,r.x+r.w);add(H,r.y+r.d,r.x,r.x+r.w);add(V,r.x,r.y,r.y+r.d);add(V,r.x+r.w,r.y,r.y+r.d)}
    const merge=a=>{a.sort((p,q)=>p[0]-q[0]);const o=[];for(const s of a){const l=o[o.length-1];if(l&&s[0]<=l[1]+.01)l[1]=Math.max(l[1],s[1]);else o.push([s[0],s[1]])}return o};
    const cut=(segs,g0,g1)=>{const o=[];for(const [a,b] of segs){if(g1<=a||g0>=b){o.push([a,b]);continue}if(g0>a+.05)o.push([a,g0]);if(g1<b-.05)o.push([g1,b])}return o};
    const out={h:[],v:[]};
    for(const [m,axis,list] of [[H,'x',out.h],[V,'y',out.v]]){
      for(const [pos,raw] of m){let segs=merge(raw);
        for(const d of fl.doors||[]){if(d.axis!==axis)continue;const dp=axis==='x'?d.y:d.x,da=axis==='x'?d.x:d.y;if(Math.abs(dp-pos)<.3)segs=cut(segs,da,da+(d.len||1))}
        for(const s of segs)list.push([pos,s[0],s[1]])}}
    return out}
  const cssv=(n,f)=>getComputedStyle(document.documentElement).getPropertyValue(n).trim()||f;
  // ---------- top-down plan (SVG)
  function planSVG(fl,opts={}){
    const W=fl.w,D=fl.d,p=1.2,fs=Math.max(.55,Math.min(1.05,Math.max(W,D)/34)),ws=walls=>walls;
    const segs=wallSegs(fl);const sel=opts.sel;
    let s=`<svg class="in-plan" viewBox="${-p} ${-p} ${W+2*p} ${D+2*p}" role="img" aria-label="Top-down plan of the ${esc(fl.name)}">`;
    s+=`<rect x="0" y="0" width="${W}" height="${D}" class="in-foot" rx=".3"/>`;
    for(const r of fl.rooms){const c=(ROOM[r.type]||ROOM.storage)[0];s+=`<rect x="${r.x}" y="${r.y}" width="${r.w}" height="${r.d}" fill="${c}" fill-opacity="${r.type==='outside'?.16:.3}"${r.type==='outside'?' class="in-out"':''}><title>${esc(r.name)}</title></rect>`}
    for(const [y,a,b] of segs.h)s+=`<line x1="${a}" y1="${y}" x2="${b}" y2="${y}" class="in-wall"/>`;
    for(const [x,a,b] of segs.v)s+=`<line x1="${x}" y1="${a}" x2="${x}" y2="${b}" class="in-wall"/>`;
    for(const d of fl.doors||[]){const c=(DOOR[d.kind]||DOOR.staff)[0],L=d.len||1;s+=d.axis==='x'?`<line x1="${d.x}" y1="${d.y}" x2="${d.x+L}" y2="${d.y}" stroke="${c}" class="in-door"><title>${esc((DOOR[d.kind]||DOOR.staff)[1])}</title></line>`:`<line x1="${d.x}" y1="${d.y}" x2="${d.x}" y2="${d.y+L}" stroke="${c}" class="in-door"><title>${esc((DOOR[d.kind]||DOOR.staff)[1])}</title></line>`}
    if(opts.labels!==false)for(const r of fl.rooms){if(r.w<2.2||r.d<1.6)continue;const words=r.name.split(' ');const lines=[];let cur='';const max=Math.max(5,Math.floor(r.w/(fs*.55)));
      for(const w of words){if((cur+' '+w).trim().length>max&&cur){lines.push(cur);cur=w}else cur=(cur+' '+w).trim()}if(cur)lines.push(cur);
      const shown=lines.slice(0,Math.max(1,Math.floor(r.d/(fs*1.25))));const y0=r.y+r.d/2-(shown.length-1)*fs*.6;
      s+=`<text x="${r.x+r.w/2}" y="${y0}" font-size="${fs}" class="in-rl">${shown.map((l,i)=>`<tspan x="${r.x+r.w/2}" dy="${i?fs*1.2:0}">${esc(l)}</tspan>`).join('')}</text>`}
    (fl.marks||[]).forEach((m,i)=>{const [e,c]=MARK[m.kind]||['•','#fff'];const on=sel===i;
      s+=`<g class="in-mk${on?' on':''}" data-mk="${i}" tabindex="0" role="button" aria-label="${esc(m.label||(MARK[m.kind]||[,,m.kind])[2])}"><circle cx="${m.x}" cy="${m.y}" r="${fs*.95}" fill="${c}" class="in-mkc"/><text x="${m.x}" y="${m.y}" font-size="${fs*1.15}" class="in-mke">${e}</text><title>${esc(m.label||'')}</title></g>`});
    return s+'</svg>'}
  // ---------- 3D view
  let T=null;
  async function libs(){if(!T){const THREE=await import('three');const {OrbitControls}=await import('three/addons/controls/OrbitControls.js');const {CSS2DRenderer,CSS2DObject}=await import('three/addons/renderers/CSS2DRenderer.js');T={THREE,OrbitControls,CSS2DRenderer,CSS2DObject}}return T}
  const emojiTex=(THREE,e,col)=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.beginPath();x.arc(64,64,58,0,Math.PI*2);x.fillStyle=col;x.globalAlpha=.92;x.fill();x.globalAlpha=1;x.lineWidth=6;x.strokeStyle='#12081f';x.stroke();
    x.font='72px "Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(e,64,70);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t};
  async function view3d(stage,L,st){
    const {THREE,OrbitControls,CSS2DRenderer,CSS2DObject}=await libs();
    const dark=document.documentElement.dataset.theme==='dark';
    const renderer=new THREE.WebGLRenderer({antialias:true,alpha:false});renderer.setPixelRatio(Math.min(2,devicePixelRatio));
    stage.appendChild(renderer.domElement);const lab=new CSS2DRenderer();lab.domElement.className='in-labels';stage.appendChild(lab.domElement);
    const scene=new THREE.Scene();scene.background=new THREE.Color(dark?'#120a20':'#efe7fb');
    scene.add(new THREE.HemisphereLight(dark?'#e9d8ff':'#ffffff',dark?'#1c1230':'#c9bde0',dark?1.1:1.25));const sun=new THREE.DirectionalLight('#ffffff',dark?1.1:1.3);sun.position.set(-20,40,25);scene.add(sun);
    const cam=new THREE.PerspectiveCamera(45,1,.1,2000);const ctl=new OrbitControls(cam,renderer.domElement);ctl.enableDamping=true;ctl.maxPolarAngle=1.45;
    const floors=L.floors.map((f,i)=>({f,i})).filter(o=>st.floor==='all'||o.i===st.floor).sort((a,b)=>a.f.level-b.f.level);
    const minL=Math.min(...floors.map(o=>o.f.level));const multi=st.floor==='all'&&floors.length>1,FH=multi?7:0,WH=2.4,TH=.18;
    const wallMat=new THREE.MeshLambertMaterial({color:dark?'#4a3670':'#d8cdea',transparent:true,opacity:.92});
    const sprites=[],labels=[];let maxW=0,maxD=0;
    for(const {f,i} of floors){const g=new THREE.Group();g.position.y=(f.level-minL)*FH;scene.add(g);maxW=Math.max(maxW,f.w);maxD=Math.max(maxD,f.d);
      const ox=-f.w/2,oz=-f.d/2;const P=(x,y)=>[ox+x,oz+y];
      const slab=new THREE.Mesh(new THREE.BoxGeometry(f.w+.6,.2,f.d+.6),new THREE.MeshLambertMaterial({color:dark?'#24173b':'#fbf8ff',transparent:multi,opacity:multi?.3:1,depthWrite:!multi}));slab.position.y=-.1;g.add(slab);
      if(multi){const d=document.createElement('div');d.className='in-lbl in-flbl';d.textContent=f.name;const o=new CSS2DObject(d);o.position.set(ox-.6,.4,oz+f.d/2);g.add(o)}
      for(const r of f.rooms){const c=(ROOM[r.type]||ROOM.storage)[0];const m=new THREE.Mesh(new THREE.BoxGeometry(Math.max(.1,r.w-.1),.05,Math.max(.1,r.d-.1)),new THREE.MeshLambertMaterial({color:c,transparent:true,opacity:r.type==='outside'?(multi?.18:.35):(multi?.5:.62),depthWrite:!multi}));
        const [x,z]=P(r.x+r.w/2,r.y+r.d/2);m.position.set(x,.03,z);g.add(m);
        if(r.w>=2&&r.d>=1.5){const d=document.createElement('div');d.className='in-lbl';d.textContent=r.name;const o=new CSS2DObject(d);o.position.set(x,WH+.35,z);g.add(o);labels.push(o)}}
      const segs=wallSegs(f);
      for(const [y,a,b] of segs.h){const len=b-a;if(len<.05)continue;const m=new THREE.Mesh(new THREE.BoxGeometry(len+TH,WH,TH),wallMat);const [x,z]=P((a+b)/2,y);m.position.set(x,WH/2,z);g.add(m)}
      for(const [xx,a,b] of segs.v){const len=b-a;if(len<.05)continue;const m=new THREE.Mesh(new THREE.BoxGeometry(TH,WH,len+TH),wallMat);const [x,z]=P(xx,(a+b)/2);m.position.set(x,WH/2,z);g.add(m)}
      for(const d of f.doors||[]){const c=(DOOR[d.kind]||DOOR.staff)[0],Ln=d.len||1;const geo=d.axis==='x'?new THREE.BoxGeometry(Ln,.08,.55):new THREE.BoxGeometry(.55,.08,Ln);
        const m=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({color:c}));const [x,z]=d.axis==='x'?P(d.x+Ln/2,d.y):P(d.x,d.y+Ln/2);m.position.set(x,.08,z);g.add(m);
        if(d.kind==='vault'||d.kind==='keycard'||d.kind==='locked'){const fr=new THREE.Mesh(d.axis==='x'?new THREE.BoxGeometry(Ln,.12,TH*1.4):new THREE.BoxGeometry(TH*1.4,.12,Ln),new THREE.MeshBasicMaterial({color:c}));fr.position.set(x,WH,z);g.add(fr)}}
      (f.marks||[]).forEach((mk,j)=>{const [e,c]=MARK[mk.kind]||['•','#ffffff'];const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:emojiTex(THREE,e,c),depthTest:false,transparent:true}));
        const [x,z]=P(mk.x,mk.y);sp.position.set(x,1.5,z);sp.scale.setScalar(1.25);sp.renderOrder=5;sp.userData={fi:i,mi:j,base:1.25};g.add(sp);sprites.push(sp);
        const pole=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,1.2,6),new THREE.MeshBasicMaterial({color:c}));pole.position.set(x,.6,z);g.add(pole)})}
    const span=Math.max(maxW,maxD,(floors.length-1)*FH*1.4,10),topY=(floors.length-1)*FH;
    const home=()=>{ctl.target.set(0,topY/2,0);if(multi)cam.position.set(span*.55,topY/2+span*.75,span*1.15);else cam.position.set(span*.15,span*.95,span*.95);ctl.update()};home();
    const setLabels=v=>labels.forEach(o=>o.visible=v);setLabels(st.labels);
    const size=()=>{const w=stage.clientWidth,h=stage.clientHeight;renderer.setSize(w,h);lab.setSize(w,h);cam.aspect=w/h;cam.updateProjectionMatrix()};size();
    const ro=new ResizeObserver(size);ro.observe(stage);
    let hi=null,raf=0,alive=true;
    const loop=t=>{if(!alive)return;raf=requestAnimationFrame(loop);ctl.update();if(hi){const k=1+.35*Math.abs(Math.sin(t/220));hi.scale.setScalar(hi.userData.base*1.5*k)}renderer.render(scene,cam);lab.render(scene,cam)};raf=requestAnimationFrame(loop);
    const ray=new THREE.Raycaster(),v2=new THREE.Vector2();let down=null;
    renderer.domElement.addEventListener('pointerdown',e=>{down=[e.clientX,e.clientY]});
    renderer.domElement.addEventListener('pointerup',e=>{if(!down||Math.hypot(e.clientX-down[0],e.clientY-down[1])>6)return;const r=renderer.domElement.getBoundingClientRect();
      v2.set((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1);ray.setFromCamera(v2,cam);const h=ray.intersectObjects(sprites,false)[0];
      if(h)st.onPick(h.object.userData.fi,h.object.userData.mi);else st.onPick(null)});
    return {dispose(){alive=false;cancelAnimationFrame(raf);ro.disconnect();ctl.dispose();renderer.dispose();scene.traverse(o=>{o.geometry&&o.geometry.dispose();if(o.material){o.material.map&&o.material.map.dispose();o.material.dispose&&o.material.dispose()}});stage.innerHTML=''},
      home,setLabels,highlight(fi,mi){if(hi)hi.scale.setScalar(hi.userData.base);hi=sprites.find(s=>s.userData.fi===fi&&s.userData.mi===mi)||null}}
  }
  // ---------- list page
  const thumbSVG=t=>{if(!t)return '';const p=.6;return `<svg viewBox="${-p} ${-p} ${t.w+2*p} ${t.d+2*p}" aria-hidden="true"><rect x="0" y="0" width="${t.w}" height="${t.d}" class="in-foot"/>${t.rooms.map(r=>`<rect x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}" fill="${(ROOM[r[4]]||ROOM.storage)[0]}" fill-opacity="${r[4]==='outside'?.18:.45}" stroke="currentColor" stroke-opacity=".55" stroke-width="${Math.max(t.w,t.d)/90}"/>`).join('')}</svg>`};
  async function renderList(el,q){
    const ix=await load();const st=I.list=I.list||{game:q.get('game')||'',kind:'',q:''};if(q.get('game'))st.game=q.get('game');
    const games=[...new Set(ix.map(l=>l.game))],kinds=[...new Set(ix.filter(l=>!st.game||l.game===st.game).map(l=>l.kind))];
    el.innerHTML=`<div class="page inside"><h1>Inside: 3D layouts</h1>
     <p class="lede">Walk around ${ix.length} robbery and heist buildings in 3D or see them from above: rooms, hallways, doors, safes, vaults, cameras, alarm panels, guards and the way out. Pick one to open it.</p>
     <div class="in-warn" role="note"><b>Drawn by us, not real floor plans.</b> ${esc(NOTE)}</div>
     <div class="toolbar"><input id="inq" type="search" placeholder="Filter by name, store or area" value="${esc(st.q)}" aria-label="Filter layouts">
      <select id="ing" aria-label="Game"><option value="">All games</option>${games.map(g=>`<option value="${g}" ${st.game===g?'selected':''}>${esc(GAME[g]||g)}</option>`).join('')}</select>
      <select id="ink" aria-label="Type"><option value="">All types</option>${kinds.map(k=>`<option value="${k}" ${st.kind===k?'selected':''}>${esc(KIND[k]||k)}</option>`).join('')}</select><span class="disclaimer" id="inc"></span></div>
     <div class="in-grid" id="ingrid"></div>
     <p class="disclaimer" style="margin-top:16px">Layouts written in our own words from public guides (each layout lists its sources). Game names and places © Rockstar Games; fan-made site, not affiliated.</p></div>`;
    const draw=()=>{st.q=el.querySelector('#inq').value;st.game=el.querySelector('#ing').value;st.kind=el.querySelector('#ink').value;const qq=norm(st.q);
      const rows=ix.filter(l=>(!st.game||l.game===st.game)&&(!st.kind||l.kind===st.kind)&&(!qq||norm(l.name+' '+l.applies_to.join(' ')+' '+l.summary).includes(qq)));
      el.querySelector('#inc').textContent=rows.length+' shown';
      el.querySelector('#ingrid').innerHTML=rows.map(l=>{const [cl,cc]=CONF[l.confidence]||CONF.low;return `<a class="in-card card" href="#inside/${esc(l.id)}"><div class="in-thumb">${thumbSVG(l.thumb)}</div><div class="in-cb">
        <div class="in-kick">${esc(GAME[l.game]||l.game)} · ${esc(KIND[l.kind]||l.kind)} · ${l.floors} floor${l.floors>1?'s':''}</div><h3>${esc(l.name)}</h3>
        <p>${esc(l.applies_to.slice(0,4).join(', '))}${l.applies_to.length>4?` and ${l.applies_to.length-4} more`:''}</p><span class="in-conf ${cc}">${esc(cl)}</span></div></a>`}).join('')||'<p>No layouts match.</p>'};
    draw();el.querySelector('#inq').oninput=draw;el.querySelector('#ing').onchange=()=>{st.kind='';renderList(el,new URLSearchParams('game='+el.querySelector('#ing').value))};el.querySelector('#ink').onchange=draw;
  }
  // ---------- one building
  async function renderOne(el,id,ctx){
    let L;try{await load();L=await get(id)}catch(e){el.innerHTML=`<div class="page inside"><p><a href="#inside">← All layouts</a></p><p>That layout could not be loaded.</p></div>`;return}
    const pref=(()=>{try{return localStorage.getItem('la:inview')||'3d'}catch(e){return '3d'}})();
    const st={mode:pref,floor:L.floors.length>1?'all':0,labels:true,sel:null,v:null};
    const [cl,cc]=CONF[L.confidence]||CONF.low;
    const usedKinds=[...new Set(L.floors.flatMap(f=>(f.marks||[]).map(m=>m.kind)))],usedRooms=[...new Set(L.floors.flatMap(f=>f.rooms.map(r=>r.type)))],usedDoors=[...new Set(L.floors.flatMap(f=>(f.doors||[]).map(d=>d.kind)))];
    const places=(ctx&&ctx.places)?ctx.places(L):[];
    el.innerHTML=`<div class="page inside"><p class="in-back"><a href="#inside${L.game!=='gta6'?'?game='+L.game:''}">← All 3D layouts</a>${L.game==='gta6'?' · <a href="#robberies">Heists list</a>':''}</p>
     <h1>${esc(L.name)}</h1><div class="in-tags"><span class="tag">${esc(GAME[L.game]||L.game)}</span><span class="tag">${esc(KIND[L.kind]||L.kind)}</span><span class="tag">${L.floors.length} floor${L.floors.length>1?'s':''}</span><span class="in-conf ${cc}">${esc(cl)}</span></div>
     <p class="lede">${esc(L.summary)}</p>
     <div class="in-warn" role="note"><b>Approximate, drawn from guides.</b> ${esc(NOTE)}</div>
     <div class="in-viewer card">
      <div class="in-bar"><div class="seg" role="group" aria-label="View"><button data-m="3d">3D</button><button data-m="plan">Plan</button></div>
       ${L.floors.length>1?`<div class="seg in-fl" role="group" aria-label="Floor"><button data-f="all">All</button>${L.floors.map((f,i)=>`<button data-f="${i}">${esc(f.name)}</button>`).join('')}</div>`:''}
       <label class="switch"><input type="checkbox" id="inlab" checked>Room names</label><button class="pill" id="inhome">Reset view</button></div>
      <div class="in-stage" id="instage"></div><div class="in-tip" id="intip" hidden aria-live="polite"></div>
      <p class="in-help">Drag to turn, scroll or pinch to zoom, right-drag or two fingers to slide. Tap an icon to see what it is.</p></div>
     <div class="in-cols">
      <section class="card in-sec"><h2>What's inside</h2>${L.floors.map((f,fi)=>`<h3>${esc(f.name)}</h3><ul class="in-mlist">${(f.marks||[]).map((m,mi)=>`<li><button data-fi="${fi}" data-mi="${mi}"><span class="in-me" style="--c:${(MARK[m.kind]||[,'#888'])[1]}">${(MARK[m.kind]||['•'])[0]}</span><span><b>${esc((MARK[m.kind]||[,,m.kind])[2])}</b>${m.label?' · '+esc(m.label):''}</span></button></li>`).join('')||'<li class="sub-t">Nothing marked on this floor.</li>'}</ul>`).join('')}</section>
      <section class="card in-sec"><h2>How to rob it</h2>${L.steps&&L.steps.length?`<ol>${L.steps.map(s=>`<li>${esc(s)}</li>`).join('')}</ol>`:'<p>No step-by-step published.</p>'}
       <dl class="kv">${L.payout?`<dt>Payout</dt><dd>${esc(L.payout)}</dd>`:''}${L.unlock?`<dt>Unlock</dt><dd>${esc(L.unlock)}</dd>`:''}<dt>Uses this layout</dt><dd>${esc(L.applies_to.join(', '))}</dd></dl>
       ${places.length?`<div class="in-places"><h3>On the map</h3>${places.map(p=>`<button class="btn" data-go="${esc(p.id)}">📍 ${esc(p.name)}<small>${esc(p.area||'')}</small></button>`).join('')}</div>`:''}</section>
      <section class="card in-sec"><h2>Key</h2><div class="in-key">${usedRooms.map(t=>`<span><i style="background:${(ROOM[t]||ROOM.storage)[0]}"></i>${esc((ROOM[t]||[,t])[1])}</span>`).join('')}${usedDoors.map(t=>`<span><i class="dr" style="background:${(DOOR[t]||DOOR.staff)[0]}"></i>${esc((DOOR[t]||[,t])[1])}</span>`).join('')}${usedKinds.map(k=>`<span><b class="in-me" style="--c:${(MARK[k]||[,'#888'])[1]}">${(MARK[k]||['•'])[0]}</b>${esc((MARK[k]||[,,k])[2])}</span>`).join('')}</div>
       ${L.uncertain?`<h3>What guides don't settle</h3><p>${esc(L.uncertain)}</p>`:''}
       <h3>Sources</h3><ul class="srcs">${(L.sources||[]).map(s=>`<li><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a></li>`).join('')}</ul>
       <p class="disclaimer">Written in our own words; no images copied from these guides.</p></section></div></div>`;
    const stage=el.querySelector('#instage'),tip=el.querySelector('#intip');
    const showTip=(fi,mi)=>{if(fi==null){tip.hidden=true;st.sel=null;st.v&&st.v.highlight&&st.v.highlight(null,null);if(st.mode==='plan')drawPlan();return}
      const f=L.floors[fi],m=f.marks[mi],[e,,n]=MARK[m.kind]||['•','',m.kind];tip.hidden=false;tip.innerHTML=`<span class="in-me" style="--c:${(MARK[m.kind]||[,'#888'])[1]}">${e}</span><div><b>${esc(n)}</b>${L.floors.length>1?` · ${esc(f.name)}`:''}<div>${esc(m.label||'')}</div></div><button aria-label="Close">✕</button>`;
      tip.querySelector('button').onclick=()=>showTip(null);st.sel=[fi,mi];if(st.v&&st.v.highlight)st.v.highlight(fi,mi);if(st.mode==='plan')drawPlan()};
    const drawPlan=()=>{const fl=L.floors.map((f,i)=>({f,i})).filter(o=>st.floor==='all'||o.i===st.floor).sort((a,b)=>b.f.level-a.f.level);
      stage.innerHTML=`<div class="in-plans${fl.length>1?' multi':''}">${fl.map(({f,i})=>`<figure>${fl.length>1?`<figcaption>${esc(f.name)}</figcaption>`:''}${planSVG(f,{labels:st.labels,sel:st.sel&&st.sel[0]===i?st.sel[1]:null}).replace('<svg ',`<svg data-fi="${i}" `)}</figure>`).join('')}</div>`;
      stage.querySelectorAll('.in-mk').forEach(g=>{const go=()=>showTip(+g.closest('svg').dataset.fi,+g.dataset.mk);g.onclick=go;g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}}})};
    const draw=async()=>{st.v&&st.v.dispose&&st.v.dispose();st.v=null;stage.innerHTML='';stage.dataset.mode=st.mode;
      el.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===st.mode));el.querySelectorAll('[data-f]').forEach(b=>b.setAttribute('aria-pressed',String(st.floor)===b.dataset.f));
      if(st.mode==='plan'){drawPlan();st.v={dispose(){},home(){},setLabels(){drawPlan()}};return}
      stage.innerHTML='<p class="in-loading">Building the 3D layout…</p>';
      try{const v=await view3d((stage.innerHTML='',stage),L,{floor:st.floor,labels:st.labels,onPick:showTip});if(I.cur!==st){v.dispose();return}st.v=v;if(st.sel)v.highlight(st.sel[0],st.sel[1])}
      catch(e){console.error(e);st.mode='plan';draw();tip.hidden=false;tip.textContent='3D could not start on this device, so here is the plan view.'}};
    I.cur&&I.cur.v&&I.cur.v.dispose&&I.cur.v.dispose();I.cur=st;
    el.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{st.mode=b.dataset.m;try{localStorage.setItem('la:inview',st.mode)}catch(e){}draw()});
    el.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>{st.floor=b.dataset.f==='all'?'all':+b.dataset.f;draw()});
    el.querySelector('#inlab').onchange=e=>{st.labels=e.target.checked;st.v&&st.v.setLabels(st.labels)};
    el.querySelector('#inhome').onclick=()=>{st.v&&st.v.home();if(st.mode==='plan')drawPlan()};
    el.querySelectorAll('.in-mlist button').forEach(b=>b.onclick=()=>{const fi=+b.dataset.fi;if(st.floor!=='all'&&st.floor!==fi){st.floor=fi;st.sel=[fi,+b.dataset.mi];draw().then(()=>showTip(fi,+b.dataset.mi))}else showTip(fi,+b.dataset.mi);stage.scrollIntoView({block:'nearest',behavior:'smooth'})});
    el.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>ctx&&ctx.goMap&&ctx.goMap(b.dataset.go));
    draw();
  }
  function render(el,arg,ctx){const [id,qs]=(arg||'').split('?');const q=new URLSearchParams(qs||'');
    if(!id){I.cur&&I.cur.v&&I.cur.v.dispose&&I.cur.v.dispose();I.cur=null;return renderList(el,q)}return renderOne(el,decodeURIComponent(id),ctx)}
  function leave(){if(I.cur&&I.cur.v&&I.cur.v.dispose)I.cur.v.dispose();I.cur=null}
  window.Inside={load,match,linkBox,render,leave,KIND,GAME};
})();
