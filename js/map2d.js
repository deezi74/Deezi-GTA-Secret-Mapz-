// 2D map: Leaflet on GTADB tiles, neon icon pins, clustering, place labels.
(function(){
  const T = window.LeonidaTiles, ll = T.ll;
  function pinIcon(color, glyph, cls){
    return L.divIcon({className:'pin '+(cls||''),iconSize:[30,38],iconAnchor:[15,36],
      html:`<div class="pin-b" style="--c:${color}">${window.LeonidaIcon(glyph,15)}</div>`});
  }
  function dotIcon(color){return L.divIcon({className:'dot',iconSize:[12,12],iconAnchor:[6,6],html:`<i style="--c:${color}"></i>`})}
  function create(el, ctx){
    const {geo, atlas, items, cats, onPick} = ctx;
    const B = geo.bounds;
    const map = L.map(el, {crs:T.CRS, minZoom:-2, maxZoom:9, zoomSnap:.25, zoomDelta:.5, wheelPxPerZoomLevel:90, attributionControl:false, zoomControl:false, maxBoundsViscosity:.6});
    const bounds = L.latLngBounds(ll(B.minX,B.minY), ll(B.maxX,B.maxY));
    map.setMaxBounds(bounds.pad(.08));
    T.layer(atlas).addTo(map);
    L.control.zoom({position:'topleft'}).addTo(map);
    map.fitBounds(bounds, {padding:[8,8]});
    const catBy = {}; cats.forEach(c=>catBy[c.id]=c);
    const icons = {};
    const iconFor = it => {const ap=it.cat!=='landmarks'&&it.prec!=='spot';const k=it.cat+(ap?':a':'');if(!icons[k]){const c=catBy[it.cat];icons[k]=it.cat==='landmarks'?dotIcon(c.color):pinIcon(c.color,c.glyph,ap?'approx':'')}return icons[k]};
    const markers = {};
    for (const it of items){
      const m = L.marker(ll(it.x,it.y), {icon:iconFor(it), title:it.name, keyboard:false, riseOnHover:true});
      m._it = it; m.on('click', ()=>onPick(it.id)); markers[it.id] = m;
    }
    const cluster = !L.markerClusterGroup ? Object.assign(L.layerGroup(),{addLayers(a){a.forEach(m=>this.addLayer(m))},removeLayers(a){a.forEach(m=>this.removeLayer(m))}}) : L.markerClusterGroup({chunkedLoading:true, showCoverageOnHover:false, spiderfyOnMaxZoom:true, maxClusterRadius:z=>z>=5?28:z>=3?44:60,
      disableClusteringAtZoom:6, animate:!matchMedia('(prefers-reduced-motion: reduce)').matches,
      iconCreateFunction(cl){
        const ch = cl.getAllChildMarkers(); const n = ch.length; const by = {};
        ch.forEach(m=>{by[m._it.cat]=(by[m._it.cat]||0)+1});
        let a=0; const stops=Object.entries(by).sort((p,q)=>q[1]-p[1]).map(([c,k])=>{const s=a;a+=k/n*360;return `${catBy[c].color} ${s}deg ${a}deg`}).join(',');
        const size = n<10?34:n<100?40:n<1000?46:52;
        return L.divIcon({className:'cluster',iconSize:[size,size],html:`<div style="background:conic-gradient(${stops})"><span>${n}</span></div>`});
      }});
    map.addLayer(cluster);
    // labels
    const lbl = L.layerGroup().addTo(map);
    for (const l of geo.labels) L.marker(ll(l.x,l.y), {interactive:false, keyboard:false, icon:L.divIcon({className:'lbl '+l.kind, html:'<span>'+l.name+'</span>', iconSize:null})}).addTo(lbl);
    const setZ = ()=>{const z=map.getZoom();el.dataset.z = z<0?'0':z<1.5?'1':z<3?'2':'3'};
    map.on('zoomend', setZ); setZ();
    let ring = null, current = new Set();
    function setVisible(ids){
      const want = new Set(ids); const add=[], rem=[];
      for (const id of current) if(!want.has(id)) rem.push(markers[id]);
      for (const id of want) if(!current.has(id)) add.push(markers[id]);
      if (rem.length) cluster.removeLayers(rem); if (add.length) cluster.addLayers(add); current = want;
    }
    function select(it){ if(ring){map.removeLayer(ring);ring=null} if(!it)return;
      ring = L.marker(ll(it.x,it.y), {interactive:false, keyboard:false, zIndexOffset:2000, icon:L.divIcon({className:'sel-ring',iconSize:[46,46],iconAnchor:[23,23],html:'<i></i>'})}).addTo(map); }
    function focus(it, z){ map.flyTo(ll(it.x,it.y), Math.max(map.getZoom(), z==null?5:z), {duration:.7}); select(it); }
    function setFound(id, on){ const m=markers[id]; if(m&&m._icon) m._icon.classList.toggle('found', on); if(m) m.options.found=on; }
    cluster.on('animationend spiderfied', ()=>{});
    map.on('layeradd', e=>{const m=e.layer; if(m&&m._it&&m._icon&&ctx.isFound(m._it.id)) m._icon.classList.add('found')});
    return {map, setVisible, select, focus, setFound, setLabels:on=>el.classList.toggle('hide-labels',!on), invalidate:()=>map.invalidateSize(),
      center:()=>{const c=map.getCenter();return {x:c.lng,y:c.lat,z:map.getZoom()}}};
  }
  window.LeonidaMap2D = {create};
})();
