// In-game photos of GTA 6 places from the GTADB community map (CC BY 4.0, gtadb.org and contributors; game imagery
// (c) Rockstar Games, shown under Rockstar's non-commercial fan policy). Resized to WebP by tools/photos_build.py.
// Shows a photo at the top of a place's card, a full-screen zoom viewer, and a camera layer on the 2D map.
(function(){
  const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const P={man:null,lm:{},byName:{}};const nm=it=>it.name||it.area||'this place';
  const CREDIT=`In-game photo from the <a href="https://map.gtadb.org" target="_blank" rel="noopener">GTADB community map</a> (<a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, resized). Game images © Rockstar Games.`;
  const norm=s=>String(s||'').toLowerCase().replace(/&/g,' and ').replace(/[^a-z0-9]+/g,' ').trim();
  async function load(landmarks){
    try{const r=await fetch('data/photos.json');if(!r.ok)return;P.man=await r.json()}catch(e){return}
    for(const it of landmarks){const lid=it.id.slice(3);if(!P.man[lid])continue;P.lm[it.id]=it;const k=norm(it.name);if(k)(P.byName[k]=P.byName[k]||[]).push(it)}
  }
  const has=()=>!!P.man;
  // photo for any item: its own (landmarks) or the named GTADB place it is pinned on, if close by
  function forItem(it){
    if(!P.man||!it)return null;
    if(it.cat==='landmarks'){const lid=it.id.slice(3);const s=P.man[lid];return s?{lid,w:s[0],h:s[1],name:nm(it),own:true}:null}
    for(const key of [it.anchor,it.snap,it.landmark,it.name]){const k=norm(key);if(!k||!P.byName[k])continue;
      let best=null,bd=1e9;for(const l of P.byName[k]){const d=Math.hypot(l.x-it.x,l.y-it.y);if(d<bd){bd=d;best=l}}
      if(best&&bd<450){const lid=best.id.slice(3),s=P.man[lid];return {lid,w:s[0],h:s[1],name:best.name,own:false,lmId:best.id}}}
    return null}
  const thumb=lid=>'photos/gta6/t/'+lid+'.webp', full=lid=>'photos/gta6/'+lid+'.webp';
  function figure(el,p,opts={}){
    if(!el||!p)return;
    el.innerHTML=`<figure class="ph-fig"><button class="ph-open" aria-label="Open the photo of ${esc(p.name)} full screen to zoom in">
      <img src="${thumb(p.lid)}" alt="In-game photo of ${esc(p.name)}" loading="lazy" decoding="async" width="${p.w}" height="${p.h}">
      <span class="ph-badge">📷 In-game photo · tap to zoom</span></button>
      ${opts.compact?'':`<figcaption>${p.own?'':`Photo of ${esc(p.name)}, the place this pin sits on. `}${CREDIT}</figcaption>`}</figure>`;
    el.querySelector('.ph-open').onclick=e=>{e.stopPropagation();view(p)};
  }
  // full-screen viewer: wheel, pinch and drag to zoom and pan; double-tap toggles 3x
  function view(p){
    const ov=document.createElement('div');ov.className='ph-view';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');ov.setAttribute('aria-label','Photo of '+p.name);
    ov.innerHTML=`<div class="ph-stage"><img alt="In-game photo of ${esc(p.name)}" src="${thumb(p.lid)}" draggable="false"></div>
      <div class="ph-bar"><b>${esc(p.name)}</b><span class="ph-z">
      <button data-z="-1" aria-label="Zoom out">−</button><button data-z="0" aria-label="Fit to screen">Fit</button><button data-z="1" aria-label="Zoom in">+</button></span>
      <button class="ph-x" aria-label="Close photo">✕</button></div><p class="ph-cr">${CREDIT}</p>`;
    document.body.appendChild(ov);
    const stage=ov.querySelector('.ph-stage'),img=stage.querySelector('img');
    const hi=new Image();hi.onload=()=>{img.src=hi.src};hi.src=full(p.lid);
    let s=1,tx=0,ty=0;const MAX=8;
    const apply=()=>{const r=stage.getBoundingClientRect(),iw=img.offsetWidth*s,ih=img.offsetHeight*s;
      const mx=Math.max(0,(iw-r.width)/2),my=Math.max(0,(ih-r.height)/2);tx=Math.min(mx,Math.max(-mx,tx));ty=Math.min(my,Math.max(-my,ty));
      img.style.transform=`translate(${tx}px,${ty}px) scale(${s})`};
    const zoomAt=(ns,cx,cy)=>{ns=Math.min(MAX,Math.max(1,ns));const r=stage.getBoundingClientRect();const ox=cx-r.left-r.width/2,oy=cy-r.top-r.height/2;
      tx=ox-(ox-tx)*ns/s;ty=oy-(oy-ty)*ns/s;s=ns;apply()};
    stage.addEventListener('wheel',e=>{e.preventDefault();zoomAt(s*Math.exp(-e.deltaY*.0018),e.clientX,e.clientY)},{passive:false});
    const pts=new Map();let last=null,lastTap=0;
    stage.addEventListener('pointerdown',e=>{stage.setPointerCapture(e.pointerId);pts.set(e.pointerId,{x:e.clientX,y:e.clientY});last=null;
      const now=Date.now();if(pts.size===1&&now-lastTap<300){zoomAt(s>1.5?1:3,e.clientX,e.clientY);lastTap=0}else lastTap=now});
    stage.addEventListener('pointermove',e=>{if(!pts.has(e.pointerId))return;const prev=pts.get(e.pointerId);pts.set(e.pointerId,{x:e.clientX,y:e.clientY});
      if(pts.size===1){tx+=e.clientX-prev.x;ty+=e.clientY-prev.y;apply()}
      else if(pts.size===2){const [a,b]=[...pts.values()];const d=Math.hypot(a.x-b.x,a.y-b.y),cx=(a.x+b.x)/2,cy=(a.y+b.y)/2;
        if(last){zoomAt(s*d/last.d,cx,cy);tx+=cx-last.cx;ty+=cy-last.cy;apply()}last={d,cx,cy}}});
    const up=e=>{pts.delete(e.pointerId);if(pts.size<2)last=null};stage.addEventListener('pointerup',up);stage.addEventListener('pointercancel',up);
    ov.querySelectorAll('[data-z]').forEach(b=>b.onclick=()=>{const r=stage.getBoundingClientRect(),z=+b.dataset.z;if(!z){s=1;tx=ty=0;apply()}else zoomAt(s*(z>0?1.6:1/1.6),r.left+r.width/2,r.top+r.height/2)});
    const close=()=>{ov.remove();removeEventListener('keydown',key);prevFocus&&prevFocus.focus&&prevFocus.focus()};
    const key=e=>{if(e.key==='Escape'){e.stopPropagation();close()}else if(e.key==='+'||e.key==='=')ov.querySelector('[data-z="1"]').click();else if(e.key==='-')ov.querySelector('[data-z="-1"]').click()};
    const prevFocus=document.activeElement;addEventListener('keydown',key,true);ov.querySelector('.ph-x').onclick=close;ov.querySelector('.ph-x').focus();
  }
  // camera markers for every photographed place (2D map)
  function layer(map,onPick){
    const g=L.layerGroup();if(!P.man)return g;
    const icon=L.divIcon({className:'ph-pin',iconSize:[22,22],iconAnchor:[11,11],html:'<i>📷</i>'});
    for(const id in P.lm){const it=P.lm[id];const m=L.marker(window.LeonidaTiles.ll(it.x,it.y),{icon,title:'Photo: '+(it.name||it.area||'place'),keyboard:false});m.on('click',()=>onPick(id));g.addLayer(m)}
    const sync=()=>{const on=g._want&&map.getZoom()>=2.5;if(on&&!map.hasLayer(g))g.addTo(map);else if(!on&&map.hasLayer(g))map.removeLayer(g)};
    map.on('zoomend',sync);g.show=v=>{g._want=v;sync()};return g}
  window.Photos={load,has,forItem,figure,view,layer,count:()=>Object.keys(P.lm).length,credit:CREDIT};
})();
