// Vehicles page extras: "where to find each kind of vehicle" (tow trucks, work trucks, buses, police, fire, military...),
// the full model list, and a map filter that shows one vehicle type only (e.g. just tow trucks).
(function(){
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const GROUPS=[['tow','Tow trucks, flatbeds and trailers'],['work','Work, construction and farm vehicles'],['service','Buses, taxis, vans and service vehicles'],
  ['emergency','Police, fire, ambulance and coast guard'],['military','Military'],['other','Airboats, buggies and oddities']];
const MGROUP={car:'Cars',bike:'Bikes',boat:'Boats',air:'Aircraft',tow:'Tow',work:'Work',service:'Service',emergency:'Emergency',military:'Military',other:'Other'};
let models=null,saved=null;
const srcLinks=(S,ids)=>(ids||[]).map(k=>S.idx.sources[k]).filter(Boolean).map(s=>`<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title.split(':')[0])}</a>`).join(', ');
function extra(S){
  const T=S.idx.vehicleTypes||[];if(!T.length)return'';
  const withPins=T.filter(t=>t.pinned).length;
  return `<h2 class="vh-h">Where to find each kind of vehicle</h2>
  <p class="sub-t" style="margin:0 0 10px">${T.length} vehicle types. ${withPins} have spots on the map; press <b>Show on map</b> to see only that type. The rest list how to get one, and say so when no guide has published a spot yet.</p>
  <div class="vh-jump">${GROUPS.filter(([g])=>T.some(t=>t.group===g)).map(([g,l])=>`<a href="#vehicles" data-g="${g}">${esc(l)}</a>`).join('')}</div>
  ${GROUPS.map(([g,l])=>{const rows=T.filter(t=>t.group===g);if(!rows.length)return'';
    return `<h3 class="vh-g" id="vg-${g}">${esc(l)}</h3><div class="tablewrap"><table class="vh-t"><thead><tr><th>Type</th><th>On the map</th><th>Where and how to get one</th></tr></thead><tbody>${rows.map(t=>`<tr style="cursor:default"><td><b>${esc(t.kind)}</b>${t.models.length?`<div class="sub-t">${esc(t.models.slice(0,6).join(', '))}</div>`:''}</td>
      <td>${t.pinned?`<button class="btn vh-show" data-kind="${esc(t.kind)}" data-sub="${esc(t.sub)}">Show ${t.pinned} on map</button>`:'<span class="vh-none">No spot published yet</span>'}</td>
      <td>${esc(t.how)}${t.tips.length?`<ul class="vh-tips">${t.tips.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:''}${t.src.length?`<div class="sub-t">Sources: ${srcLinks(S,t.src)}</div>`:''}</td></tr>`).join('')}</tbody></table></div>`}).join('')}
  <h2 class="vh-h">Every vehicle model</h2><div id="vh-models"><p class="sub-t">Loading the model list…</p></div>
  <h2 class="vh-h">Pinned vehicles</h2>`;
}
async function drawModels(S,h){
  const box=document.getElementById('vh-models');if(!box)return;
  try{models=models||await (await fetch('data/vehicle_models.json')).json()}catch(e){box.innerHTML='<p class="sub-t">The model list could not load.</p>';return}
  const M=models.models,groups=[...new Set(M.map(m=>m.group))];
  box.innerHTML=`<p class="sub-t" style="margin:0 0 10px">${M.length} models. ${esc(models.note)}</p>
   <div class="toolbar"><input id="vmq" type="search" placeholder="Find a model, class or place" aria-label="Find a vehicle model">${h&&h.setDone?'<select id="vmd" aria-label="Show got or not"><option value="">Got and not</option><option value="left">Not got yet</option><option value="done">Got it</option></select>':''}<select id="vmg" aria-label="Vehicle group"><option value="">All groups</option>${groups.map(g=>`<option value="${g}">${esc(MGROUP[g]||g)}</option>`).join('')}</select><span class="disclaimer" id="vmc"></span></div>
   <div class="tablewrap vh-mwrap"><table class="ml-table"><thead><tr>${h&&h.setDone?'<th class="ml-th">Got it</th>':''}<th>Model</th><th>Class</th><th>Where to get it</th><th>Price or value</th></tr></thead><tbody id="vmb"></tbody></table></div>`;
  const mid=m=>'model:'+(h&&h.slug?h.slug(m.name):m.name);
  const draw=()=>{const q=document.getElementById('vmq').value.trim().toLowerCase(),g=document.getElementById('vmg').value,dd=(document.getElementById('vmd')||{}).value||'';
    const rows=M.filter(m=>(!g||m.group===g)&&(!dd||(dd==='done')===S.found.has(mid(m)))&&(!q||(m.name+' '+m.class+' '+m.where+' '+m.area).toLowerCase().includes(q)));
    document.getElementById('vmc').textContent=rows.length+' shown';
    document.getElementById('vmb').innerHTML=rows.map(m=>`<tr style="cursor:default">${h&&h.setDone?`<td class="ml-td">${window.MyList.tick(mid(m),S.found.has(mid(m)),'models',m.name)}</td>`:''}<td><b>${esc(m.name)}</b></td><td>${esc(m.class)}</td><td>${m.where?esc(m.where):'<span class="vh-none">No spot published yet</span>'}</td><td>${esc(m.price)}</td></tr>`).join('')};
  draw();document.getElementById('vmq').oninput=draw;document.getElementById('vmg').onchange=draw;
  const vd=document.getElementById('vmd');if(vd)vd.onchange=draw;
  document.getElementById('vmb').onclick=e=>{const t=e.target.closest('[data-tick]');if(!t||!h||!h.setDone)return;const id=t.dataset.tick,on=!S.found.has(id);h.setDone(id,on);
    const m=M.find(x=>mid(x)===id);const w=document.createElement('div');w.innerHTML=window.MyList.tick(id,on,'models',m?m.name:'');t.replaceWith(w.firstElementChild)};
}
function pill(S,h){
  let p=document.getElementById('vh-pill');
  if(!S.kindOnly){if(p)p.remove();return}
  if(!p){p=document.createElement('div');p.id='vh-pill';p.className='vh-pill';document.getElementById('v-map').appendChild(p)}
  p.innerHTML=`<span>Showing only: <b>${esc(S.kindOnly)}</b></span><button class="btn" aria-label="Show everything again">Show all</button>`;
  p.querySelector('button').onclick=()=>clear(S,h);
}
function showKind(S,h,kind,sub){
  if(!S.kindOnly)saved=[...S.enabled];
  S.kindOnly=kind;S.enabled=new Set(['vehicles:'+sub,...S.items.filter(i=>i.kind===kind).map(i=>'vehicles:'+i.sub)]);h.applyFilters();pill(S,h);
  const pins=S.items.filter(i=>i.kind===kind);location.hash='map';
  setTimeout(()=>{if(pins.length===1)h.goMap(pins[0].id);else if(pins.length&&S.mode==='2d'&&S.m2&&window.LeonidaTiles){const ll=window.LeonidaTiles.ll,b=L.latLngBounds(pins.map(i=>ll(i.x,i.y)));S.m2.invalidate();S.m2.map.fitBounds(b.pad(.25),{maxZoom:5})}},120);
}
function clear(S,h){S.kindOnly=null;if(saved){S.enabled=new Set(saved);saved=null}h.applyFilters();pill(S,h)}
function wire(el,S,h){
  el.querySelectorAll('.vh-show').forEach(b=>b.onclick=()=>showKind(S,h,b.dataset.kind,b.dataset.sub));
  el.querySelectorAll('.vh-jump a').forEach(a=>a.onclick=e=>{e.preventDefault();const t=document.getElementById('vg-'+a.dataset.g);t&&t.scrollIntoView({behavior:'smooth',block:'start'})});
  drawModels(S,h);
}
window.Vehicles={extra,wire,showKind,clear};
})();
