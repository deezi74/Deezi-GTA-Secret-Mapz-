// Vector world maps for every game except GTA 6: paints our original world drawings
// (games/worlds/*.json) into Leaflet tiles, with the same neon pins, clusters and labels.
(function(){
  const PAL={
    natural:{ocean:'#2b7ea3',land:'#d8cfa9',coast:'#f3ecd2',park:'#8db27a',desert:'#e6cf98',farm:'#c3cf86',snow:'#f4f6f8',hill:'#6f6247',water:'#3b8fb8',
      hwy:'#f39a3a',main:'#fffdf5',rail:'#5b5b66',river:'#3b8fb8',runway:'#6b6b73',road:'#efe2c0',street:'#f6f1e1',landmark:'#d99a6c',block:'#b8b1a1',blockEdge:'#8f8878',urban:'#cbc3ab',tarmac:'#a9a7a0',glow:0},
    neon:{ocean:'#061527',land:'#121a2c',coast:'#22d3ee',park:'#0f2f2b',desert:'#2b2416',farm:'#1c2a18',snow:'#2a3550',hill:'#5b6bd6',water:'#0a2a47',
      hwy:'#ff2e88',main:'#3fb9d6',rail:'#8b5cf6',river:'#1b6aa0',runway:'#4b5575',road:'#c9a227',street:'#2b3866',landmark:'#7a2e8f',block:'#232c4a',blockEdge:'#4d7cff',urban:'#1a2140',tarmac:'#202538',glow:1},
    night:{ocean:'#02070f',land:'#0b0f18',coast:'#1d3b5c',park:'#0c1712',desert:'#17130c',farm:'#10160c',snow:'#1a2030',hill:'#3a3220',water:'#06182a',
      hwy:'#ffb347',main:'#c98f3c',rail:'#3a3a48',river:'#0b2a45',runway:'#2a2a33',road:'#9a7b45',street:'#2c2a33',landmark:'#5a4320',block:'#161b28',blockEdge:'#ffd23f',urban:'#121624',tarmac:'#151821',glow:1},
  };
  const ROADW={hwy:26,main:14,rail:8,river:42,runway:46,street:7,road:8};
  const pal=()=>{const r=document.documentElement;const s=r.dataset.mapstyle||'neon';let p=PAL[s]||PAL.neon;
    if(s==='natural'&&r.dataset.theme==='dark')p=Object.assign({},p,{ocean:'#1f5f7d'});return p};
  function path(ctx,pts){ctx.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)ctx.lineTo(pts[i][0],pts[i][1]);ctx.closePath()}
  function poly(ctx,list,fill){if(!list||!list.length)return;ctx.beginPath();list.forEach(p=>path(ctx,p));ctx.fillStyle=fill;ctx.fill('nonzero')}
  function hexA(h,a){const n=parseInt(h.slice(1),16);return `rgba(${n>>16},${(n>>8)&255},${n&255},${a})`}
  // paints the world in world units; px = world units per screen pixel; box = [minX,minY,maxX,maxY] visible
  function paint(ctx,w,px,box,P){
    P=P||pal();
    const lw=k=>Math.max(k*px*.9,(k/14)*px*1.2, k>40?k:0);
    poly(ctx,w.land,P.land);
    ctx.save();ctx.beginPath();w.land.forEach(p=>path(ctx,p));ctx.clip('nonzero');
    poly(ctx,w.urban,P.urban);poly(ctx,w.tarmac,P.tarmac);
    ['desert','farms','parks'].forEach(k=>poly(ctx,w[k],P[{desert:'desert',farms:'farm',parks:'park'}[k]]));
    // hills: soft shade plus contour rings
    for(const [x,y,r,h] of w.mountains){
      if(x+r<box[0]||x-r>box[2]||y+r<box[1]||y-r>box[3])continue;
      const g=ctx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,hexA(P.hill,.32*h+.06));g.addColorStop(1,hexA(P.hill,0));
      ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill();
      ctx.strokeStyle=hexA(P.hill,.35);ctx.lineWidth=Math.max(px*.8,3);
      const rings=Math.round(3+h*5);for(let i=1;i<=rings;i++){const rr=r*(1-i/(rings+1));ctx.beginPath();
        for(let a=0;a<=40;a++){const t=a/40*6.283;const wob=1+.08*Math.sin(t*3+i+x*.001)+.05*Math.cos(t*5+y*.001);const X=x+Math.cos(t)*rr*wob,Y=y+Math.sin(t)*rr*wob;a?ctx.lineTo(X,Y):ctx.moveTo(X,Y)}ctx.stroke()}
      if(h>.8){ctx.fillStyle=hexA(P.snow,.55);ctx.beginPath();ctx.arc(x,y,r*.12,0,7);ctx.fill()}
    }
    ctx.restore();
    poly(ctx,w.water,P.water);
    // coastline
    ctx.lineJoin='round';ctx.lineCap='round';
    ctx.strokeStyle=P.coast;ctx.lineWidth=Math.max(px*(P.glow?1.6:1.2),2);ctx.globalAlpha=P.glow?.9:.7;
    ctx.beginPath();w.land.forEach(p=>path(ctx,p));ctx.stroke();ctx.beginPath();w.water.forEach(p=>path(ctx,p));ctx.stroke();ctx.globalAlpha=1;
    // rivers and roads
    const order=px<9?['river','runway','street','road','rail','main','hwy']:['river','runway','road','rail','main','hwy'];
    const all=(w.rivers||[]).concat(w.roads);
    for(const k of order)for(const r of all){if(r.k!==k)continue;const p=r.p;
      ctx.beginPath();ctx.moveTo(p[0][0],p[0][1]);for(let i=1;i<p.length;i++)ctx.lineTo(p[i][0],p[i][1]);
      const base=ROADW[k];const width=Math.max(base,px*(k==='hwy'?2.6:k==='main'?1.6:k==='river'?2.2:k==='street'?.9:k==='road'?1.1:1.2));
      if(P.glow&&(k==='hwy'||k==='main')){ctx.strokeStyle=hexA(P[k],.25);ctx.lineWidth=width*3;ctx.stroke()}
      ctx.strokeStyle=P[k];ctx.lineWidth=width;if(k==='rail')ctx.setLineDash([width*2.5,width*1.5]);ctx.stroke();ctx.setLineDash([])}
    if(w.offlimits){poly(ctx,w.offlimits,'rgba(0,0,0,.32)')}
    // blocks
    if(px<40){ctx.fillStyle=P.block;ctx.strokeStyle=P.blockEdge;ctx.lineWidth=Math.max(px*.7,1.5);
      for(const b of w.blocks){const [x,y,bw,bh,ang,,lm]=b;if(x<box[0]-bw||x>box[2]+bw||y<box[1]-bh||y>box[3]+bh)continue;
        ctx.save();ctx.translate(x,y);if(ang)ctx.rotate(ang*Math.PI/180);ctx.fillStyle=lm===1?P.landmark:P.block;ctx.fillRect(-bw/2,-bh/2,bw,bh);if(px<14||lm===1)ctx.strokeRect(-bw/2,-bh/2,bw,bh);ctx.restore()}
    } else {ctx.fillStyle=hexA(P.blockEdge,.18);for(const b of w.blocks){const [x,y,bw]=b;if(x<box[0]||x>box[2]||y<box[1]||y>box[3])continue;ctx.fillRect(x-bw/2,y-bw/2,bw,bw)}}
  }
  function crsFor(w){const B=w.bounds;const s=400/Math.max(B.maxX-B.minX,B.maxY-B.minY);
    return {s,crs:L.extend({},L.CRS.Simple,{transformation:new L.Transformation(s,-s*B.minX,-s,s*B.maxY)})}}
  const ll=(x,y)=>L.latLng(y,x);
  const VecLayer=L.GridLayer.extend({
    initialize(w,s,opts){this.w=w;this.s=s;L.GridLayer.prototype.initialize.call(this,opts)},
    createTile(c){const t=document.createElement('canvas');const dpr=Math.min(2,window.devicePixelRatio||1);t.width=t.height=256*dpr;
      const ctx=t.getContext('2d');const k=Math.pow(2,c.z)*this.s*dpr,B=this.w.bounds;
      const P=pal();ctx.fillStyle=P.ocean;ctx.fillRect(0,0,t.width,t.height);
      ctx.setTransform(k,0,0,-k,k*(-B.minX)-c.x*256*dpr,k*B.maxY-c.y*256*dpr);
      const x0=B.minX+c.x*256*dpr/k,x1=B.minX+(c.x+1)*256*dpr/k,y1=B.maxY-c.y*256*dpr/k,y0=B.maxY-(c.y+1)*256*dpr/k;
      paint(ctx,this.w,1/k*dpr,[x0,y0,x1,y1],P);return t}
  });
  function pinIcon(color,glyph){return L.divIcon({className:'pin',iconSize:[30,38],iconAnchor:[15,36],html:`<div class="pin-b" style="--c:${color}">${window.LeonidaIcon(glyph,15)}</div>`})}
  function create(el,ctx){
    const {world:w,items,cats,onPick}=ctx;const B=w.bounds;const {s,crs}=crsFor(w);
    const map=L.map(el,{crs,minZoom:-1,maxZoom:7,zoomSnap:.25,zoomDelta:.5,wheelPxPerZoomLevel:90,attributionControl:false,zoomControl:false,maxBoundsViscosity:.6});
    const bounds=L.latLngBounds(ll(B.minX,B.minY),ll(B.maxX,B.maxY));map.setMaxBounds(bounds.pad(.1));
    const base=new VecLayer(w,s,{tileSize:256,noWrap:true,className:'vbase',keepBuffer:2}).addTo(map);
    L.control.zoom({position:'topleft'}).addTo(map);map.fitBounds(bounds,{padding:[8,8]});
    const catBy={};cats.forEach(c=>catBy[c.id]=c);const icons={};
    const iconFor=it=>icons[it.cat]||(icons[it.cat]=pinIcon(catBy[it.cat].color,catBy[it.cat].glyph));
    const markers={};
    for(const it of items){const m=L.marker(ll(it.x,it.y),{icon:iconFor(it),title:it.name,keyboard:false,riseOnHover:true});m._it=it;m.on('click',()=>onPick(it.id));markers[it.id]=m}
    const cluster=!L.markerClusterGroup?Object.assign(L.layerGroup(),{addLayers(a){a.forEach(m=>this.addLayer(m))},removeLayers(a){a.forEach(m=>this.removeLayer(m))}}):L.markerClusterGroup({chunkedLoading:true,showCoverageOnHover:false,spiderfyOnMaxZoom:true,maxClusterRadius:z=>z>=4?26:z>=2?40:56,disableClusteringAtZoom:5,
      iconCreateFunction(cl){const ch=cl.getAllChildMarkers(),n=ch.length,by={};ch.forEach(m=>{by[m._it.cat]=(by[m._it.cat]||0)+1});let a=0;
        const stops=Object.entries(by).sort((p,q)=>q[1]-p[1]).map(([c,k])=>{const st=a;a+=k/n*360;return `${catBy[c].color} ${st}deg ${a}deg`}).join(',');
        const size=n<10?34:n<100?40:46;return L.divIcon({className:'cluster',iconSize:[size,size],html:`<div style="background:conic-gradient(${stops})"><span>${n}</span></div>`})}});
    map.addLayer(cluster);
    const lbl=L.layerGroup().addTo(map);
    for(const l of w.labels)L.marker(ll(l.x,l.y),{interactive:false,keyboard:false,icon:L.divIcon({className:'lbl '+(l.kind==='water'?'region water':l.kind),html:'<span>'+l.name+'</span>',iconSize:null})}).addTo(lbl);
    const setZ=()=>{const z=map.getZoom();el.dataset.z=z<.5?'0':z<2?'1':z<3.5?'2':z<5?'3':'4'};map.on('zoomend',setZ);setZ();
    let ring=null,current=new Set();
    function setVisible(ids){const want=new Set(ids),add=[],rem=[];for(const id of current)if(!want.has(id))rem.push(markers[id]);for(const id of want)if(!current.has(id))add.push(markers[id]);
      if(rem.length)cluster.removeLayers(rem);if(add.length)cluster.addLayers(add);current=want}
    function select(it){if(ring){map.removeLayer(ring);ring=null}if(!it)return;ring=L.marker(ll(it.x,it.y),{interactive:false,keyboard:false,zIndexOffset:2000,icon:L.divIcon({className:'sel-ring',iconSize:[46,46],iconAnchor:[23,23],html:'<i></i>'})}).addTo(map)}
    function focus(it,z){map.flyTo(ll(it.x,it.y),Math.max(map.getZoom(),z==null?4:z),{duration:.7});select(it)}
    function setFound(id,on){const m=markers[id];if(m&&m._icon)m._icon.classList.toggle('found',on)}
    map.on('layeradd',e=>{const m=e.layer;if(m&&m._it&&m._icon&&ctx.isFound(m._it.id))m._icon.classList.add('found')});
    return {map,setVisible,select,focus,setFound,setLabels:on=>el.classList.toggle('hide-labels',!on),invalidate:()=>map.invalidateSize(),
      redraw:()=>base.redraw(),whole:()=>map.flyToBounds(bounds,{duration:.6}),center:()=>{const c=map.getCenter();return {x:c.lng,y:c.lat,z:map.getZoom()}}};
  }
  window.VecMap={create,paint,pal};
})();
