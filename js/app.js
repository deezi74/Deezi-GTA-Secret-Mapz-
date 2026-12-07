// Deezi GTA Secret Mapz app: loads data/, renders the chip row, filter drawer, 2D/3D map, search, list pages, guides and the detail sheet.
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ico=(n,s)=>window.LeonidaIcon(n,s);
const store={get(k,d){try{const v=localStorage.getItem('la:'+k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem('la:'+k,JSON.stringify(v))}catch(e){}}};
const S={items:[],byId:{},cats:[],catById:{},enabled:new Set(),found:new Set(store.get('found',[])),hideFound:store.get('hideFound',false),
  exactOnly:store.get('exactOnly',false),labels:store.get('labels',true),photos:store.get('photos',false),mode:'2d',m2:null,m3:null,sel:null};
const PAGE_VIEWS=['inside'];
const LIST_VIEWS=['missions','side','vehicles','weapons','collectibles','robberies','secrets','places','activities','landmarks'];
const GUIDE_VIEWS=['story','endings','levels','choices','killspare','profile','stealth','approach'];
const LM_SUBS={shops:'Shops',nightlife:'Bars and clubs',transport:'Transport and fuel',hotels:'Hotels',public:'Public buildings',leisure:'Leisure and sport',landmark:'Famous landmarks',nature:'Parks and nature',industry:'Industry and docks',homes:'Homes and estates',other:'Other buildings'};
const PREC={spot:['exact','Exact spot'],area:['area','Approximate area'],estimate:['area','Estimated area']};
async function j(u){const r=await fetch(u);if(!r.ok)throw new Error(u+' '+r.status);return r.json()}
// ---------- theme and map colors (set before anything draws)
const root=document.documentElement;
function setTheme(t){root.dataset.theme=t;store.set('theme',t);const b=$('#theme');b.innerHTML=ico(t==='dark'?'sun':'moon',18);b.setAttribute('aria-label',t==='dark'?'Switch to light mode':'Switch to dark mode')}
function setStyle(s){root.dataset.mapstyle=s;store.set('mapstyle',s);$$('#mstyle button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===s))}
setTheme(store.get('theme','dark'));setStyle(store.get('mapstyle','neon'));
$('#logomark').innerHTML=ico('pin',20);$('#qicon').innerHTML=ico('search',18);$('#menubtn').innerHTML=ico('menu',18);
async function boot(){
  const [idx,geo,guides,lm,man]=await Promise.all([j('data/index.json'),j('data/geo.json'),j('data/guides.json'),j('data/landmarks.json'),j('tiles/manifest.json')]);
  S.idx=idx;S.geo=geo;S.guides=guides;S.man=man;S.cats=idx.categories.slice();
  const lists=await Promise.all(S.cats.map(c=>j('data/'+c.id+'.json')));
  S.items=lists.flat();
  S.items.forEach(i=>{if(i.cat==='vehicles'&&i.kind)i.vkind=i.kind});
  // GTADB landmarks become their own category
  const F=lm.fields,col=k=>F.indexOf(k);const lmItems=lm.rows.map(r=>{const fl=(r[col('flags')]||'').split(',').filter(Boolean);
    return {id:'lm-'+r[col('id')],cat:'landmarks',sub:r[col('sub')],name:r[col('name')],district:r[col('district')],city:r[col('city')],
      area:[r[col('district')],r[col('city')]].filter((v,i,a)=>v&&a.indexOf(v)===i).join(', ')||'Leonida',x:r[col('x')],y:r[col('y')],prec:'spot',realWorld:r[col('realWorld')],flags:fl,src:['gtadb']}});
  const lc={id:'landmarks',label:'Landmarks and buildings',color:'#5eead4',glyph:'building',count:lmItems.length,
    subs:lm.subs.map(s=>({id:s,label:LM_SUBS[s]||s,count:lmItems.filter(i=>i.sub===s).length})).filter(s=>s.count)};
  S.cats.push(lc);S.items=S.items.concat(lmItems);
  S.cats.forEach(c=>S.catById[c.id]=c);S.items.forEach(i=>S.byId[i.id]=i);
  await Promise.all([window.Photos?window.Photos.load(lmItems):0,window.Inside?window.Inside.load():0]);
  const saved=store.get('enabled2',null);
  S.cats.forEach(c=>c.subs.forEach(s=>{const k=c.id+':'+s.id;if(saved?saved.includes(k):c.id!=='landmarks'||s.id==='landmark')S.enabled.add(k)}));
  S.atlas=new window.LeonidaTiles.Atlas(man,'');
  renderChips();renderDrawer();
  S.m2=window.LeonidaMap2D.create($('#map2d'),{geo,atlas:S.atlas,items:S.items,cats:S.cats,onPick:id=>openDetail(id),isFound:id=>S.found.has(id)});
  S.m2.setLabels(S.labels);S.m2.map.on('moveend',near2d);
  if(window.Photos&&window.Photos.has()){S.phl=window.Photos.layer(S.m2.map,id=>openDetail(id));S.phl.show(S.photos)}
  $('#loading').hidden=true;applyFilters();ML.badge(S.found.size);
  addEventListener('hashchange',route);route();
}
// ---------- chip row (one chip per category) and quick switches
function renderChips(){
  const el=$('#chips');
  el.innerHTML=S.cats.map(c=>`<button class="chip" data-cat="${c.id}" style="--c:${c.color}" aria-pressed="false"><span class="ic">${ico(c.glyph,14)}</span>${esc(c.label)}<span class="n">${c.count.toLocaleString()}</span></button>`).join('')+
   `<span class="vsep"></span>
    <label class="switch"><input type="checkbox" id="sw-found">Hide ticked</label>
    <label class="switch"><input type="checkbox" id="sw-exact">Exact spots only</label>
    <label class="switch"><input type="checkbox" id="sw-labels">Area names</label>
    <label class="switch" title="Show a camera on every place with an in-game photo"><input type="checkbox" id="sw-photos">📷 Photos</label>`;
  el.addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=S.catById[b.dataset.cat];
    const ks=c.subs.map(s=>c.id+':'+s.id);const on=ks.some(k=>S.enabled.has(k));ks.forEach(k=>on?S.enabled.delete(k):S.enabled.add(k));applyFilters()});
  const hf=$('#sw-found'),ex=$('#sw-exact'),lb=$('#sw-labels');hf.checked=S.hideFound;ex.checked=S.exactOnly;lb.checked=S.labels;
  hf.onchange=()=>{S.hideFound=hf.checked;store.set('hideFound',S.hideFound);applyFilters()};
  ex.onchange=()=>{S.exactOnly=ex.checked;store.set('exactOnly',S.exactOnly);applyFilters()};
  const ph=$('#sw-photos');ph.checked=S.photos;ph.onchange=()=>{S.photos=ph.checked;store.set('photos',S.photos);S.phl&&S.phl.show(S.photos);if(S.photos&&S.m2&&S.m2.map.getZoom()<2.5)S.m2.map.setZoom(2.5)};
  lb.onchange=()=>{S.labels=lb.checked;store.set('labels',S.labels);S.m2&&S.m2.setLabels(S.labels);S.m3&&S.m3.setLabels(S.labels)};
}
// ---------- filter drawer (every sub-type on or off)
function renderDrawer(){
  const el=$('#drawer');
  el.innerHTML=`<h2>Filters <button class="exp" id="dclose2" aria-label="Close filters">${ico('close',18)}</button></h2>
   <div class="rowbtns"><button class="btn" id="all">Show all</button><button class="btn" id="none">Hide all</button><button class="btn" id="reset">Default</button></div>
   ${S.cats.map(c=>{const open=store.get('open:'+c.id,false);return `<div class="cat" data-cat="${c.id}"><div class="cathead">
    <label class="chk"><input type="checkbox" data-master="${c.id}" id="m-${c.id}"><span class="ic" style="--c:${c.color}">${ico(c.glyph,14)}</span><span class="t">${esc(c.label)}</span></label>
    <span class="count">${c.count.toLocaleString()}</span><button class="exp" aria-expanded="${open}" aria-controls="subs-${c.id}" aria-label="Show ${esc(c.label)} types">${ico('chev',14)}</button></div>
    <div class="subs" id="subs-${c.id}" ${open?'':'hidden'}>${c.subs.filter(s=>s.count).map(s=>`<div class="sub"><label class="chk"><input type="checkbox" id="s-${c.id}-${s.id}" data-key="${c.id}:${s.id}"><span class="t">${esc(s.label)}</span></label><span class="count">${s.count}</span></div>`).join('')}</div></div>`}).join('')}
   <p class="note">${esc(S.idx.disclaimer)} Data gathered ${esc(S.idx.updated)}. GTA 6 came out on November 19, 2026, so counts are still growing.</p>`;
  el.addEventListener('click',e=>{const b=e.target.closest('.exp[aria-controls]');if(!b)return;const open=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',open);
    $('#'+b.getAttribute('aria-controls')).hidden=!open;store.set('open:'+b.closest('.cat').dataset.cat,open)});
  el.addEventListener('change',e=>{const t=e.target;
    if(t.dataset.master){const c=S.catById[t.dataset.master];c.subs.forEach(s=>{const k=c.id+':'+s.id;t.checked?S.enabled.add(k):S.enabled.delete(k)})}
    else if(t.dataset.key){t.checked?S.enabled.add(t.dataset.key):S.enabled.delete(t.dataset.key)}
    applyFilters()});
  $('#all').onclick=()=>{S.cats.forEach(c=>c.subs.forEach(s=>S.enabled.add(c.id+':'+s.id)));applyFilters()};
  $('#none').onclick=()=>{S.enabled.clear();applyFilters()};
  $('#reset').onclick=()=>{S.enabled.clear();S.cats.forEach(c=>c.subs.forEach(s=>{if(c.id!=='landmarks'||s.id==='landmark')S.enabled.add(c.id+':'+s.id)}));applyFilters()};
  $('#dclose2').onclick=()=>toggleDrawer(false);
}
function toggleDrawer(on){const d=$('#drawer');on=on==null?!d.classList.contains('open'):on;d.classList.toggle('open',on);$('#filterbtn').setAttribute('aria-expanded',on)}
function syncChecks(){
  S.cats.forEach(c=>{const ks=c.subs.filter(s=>s.count).map(s=>c.id+':'+s.id);const on=ks.filter(k=>S.enabled.has(k)).length;
    const m=$('#m-'+c.id);if(m){m.checked=on===ks.length&&on>0;m.indeterminate=on>0&&on<ks.length}
    const chip=$(`.chip[data-cat="${c.id}"]`);if(chip)chip.setAttribute('aria-pressed',on>0);
    c.subs.forEach(s=>{const b=$(`#s-${c.id}-${s.id}`);if(b)b.checked=S.enabled.has(c.id+':'+s.id)})});
}
const isVisible=i=>S.enabled.has(i.cat+':'+i.sub)&&!(S.kindOnly&&i.cat==='vehicles'&&i.kind!==S.kindOnly)&&!(S.hideFound&&S.found.has(i.id))&&!(S.exactOnly&&i.prec!=='spot');
function applyFilters(){
  store.set('enabled2',[...S.enabled]);syncChecks();
  const vis=S.items.filter(isVisible),ids=vis.map(i=>i.id);S.vis=vis;
  S.m2&&S.m2.setVisible(ids);S.m3&&S.m3.setVisible(ids);
  // progress: found out of what is switched on
  const inScope=S.items.filter(i=>S.enabled.has(i.cat+':'+i.sub)),f=inScope.filter(i=>S.found.has(i.id)).length,n=inScope.length;
  $('#progress').innerHTML=`<b>${f.toLocaleString()}</b> / ${n.toLocaleString()} ticked off<div class="bar"><i style="width:${n?f/n*100:0}%"></i></div><small class="count">${vis.length.toLocaleString()} on the map · <a href="#mylist">My list</a></small>`;
}
// ---------- My list: tick something off (or untick it) from anywhere on the site
const ML=window.MyList;
function setDone(id,on){on?S.found.add(id):S.found.delete(id);store.set('found',[...S.found]);ML.stamp('gta6',id,on);
  if(S.byId[id]){S.m2&&S.m2.setFound(id,on);applyFilters()}ML.badge(S.found.size);
  $$('#detail [data-done="'+CSS.escape(id)+'"], #peek [data-done="'+CSS.escape(id)+'"]').forEach(b=>doneBtn(b,id))}
function doneBtn(b,id){const it=S.byId[id]||{cat:''},w=ML.word(it.cat),on=S.found.has(id);b.setAttribute('aria-pressed',on);b.innerHTML=on?ico('check',15)+' '+w.on:ico('check',15)+' '+w.off}
let MODELS=null;
const slug=s=>String(s).toLowerCase().normalize('NFKD').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const MG={car:'Cars',bike:'Bikes',boat:'Boats',air:'Aircraft',tow:'Tow',work:'Work',service:'Service',emergency:'Emergency',military:'Military',other:'Other'};
function loadModels(){return MODELS||(MODELS=fetch('data/vehicle_models.json').then(r=>r.json()).then(d=>[{id:'models',label:'Vehicle models (garage)',color:'#b6f23b',glyph:'car',subs:Object.entries(MG).map(([id,label])=>({id,label}))},
  d.models.map(m=>({id:'model:'+slug(m.name),cat:'models',sub:m.group,name:m.name,area:m.class}))]).catch(e=>{MODELS=null;throw e}))}
function search(q){
  const ul=$('#results');q=q.trim().toLowerCase();if(q.length<2){ul.innerHTML='';return}
  const words=q.split(/\s+/);
  const score=i=>i.name.toLowerCase().startsWith(q)?0:i.name.toLowerCase().includes(q)?1:2;
  const hits=S.items.filter(i=>{const h=(i.name+' '+i.area+' '+(i.desc||'')+' '+(i.questline||'')+' '+(i.base||'')+' '+(i.realWorld||'')+(i.cat==='vehicles'?' '+(i.kind||''):'')).toLowerCase();return words.every(w=>h.includes(w))})
    .sort((a,b)=>score(a)-score(b)||(a.cat==='landmarks')-(b.cat==='landmarks')).slice(0,30);
  ul.innerHTML=hits.length?hits.map(i=>{const c=S.catById[i.cat];return `<li><button data-id="${i.id}" role="option"><span class="ic" style="--c:${c.color}">${ico(c.glyph,13)}</span><span><b>${esc(i.name)}</b><small>${esc(c.label)} · ${esc(i.area)}</small></span></button></li>`}).join('')
    :'<li class="disclaimer" style="padding:6px 8px">No matches. Try a town name or a shorter word.</li>';
  $$('button',ul).forEach(b=>b.onclick=()=>{ul.innerHTML='';$('#q').value='';goMap(b.dataset.id)});
}
// ---------- map modes
async function setMode(m){
  S.mode=m;hidePeek();$$('#mode button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mode===m));
  $('#map2d').hidden=m!=='2d';$('#map3d').hidden=m!=='3d';
  if(m==='3d'&&!S.m3){const L0=$('#loading');L0.hidden=false;L0.textContent='Building 3D Leonida…';
    try{const mod=await import('./map3d.js');S.m3=await mod.create($('#map3d'),{geo:S.geo,atlas:S.atlas,man:S.man,items:S.items,cats:S.cats,onPick:id=>openDetail(id),onView:near3d,base:''});
      S.m3.setVisible(S.items.filter(isVisible).map(i=>i.id));S.m3.setLabels(S.labels);
      const c=S.m2.center();if(c.z>=3)S.m3.lookAt(c.x,c.y)}
    catch(e){console.error(e);L0.textContent='The 3D view could not start on this device (it needs WebGL).';setTimeout(()=>{L0.hidden=true},3500);setMode('2d');return}
    L0.hidden=true}
  if(m==='2d'){S.m2.invalidate();near2d()}else S.m3.invalidate();
  if(S.sel){const it=S.byId[S.sel];(m==='2d'?S.m2:S.m3).select(it)}
}
function goMap(id){if(location.hash&&location.hash!=='#map')location.hash='map';setTimeout(()=>{const it=S.byId[id];if(!isVisible(it)){S.enabled.add(it.cat+':'+it.sub);if(S.exactOnly&&it.prec!=='spot'){S.exactOnly=false;$('#sw-exact').checked=false}applyFilters()}
  (S.mode==='2d'?S.m2:S.m3).focus(it,it.prec==='spot'?6:4);openDetail(id)},60)}
// ---------- detail sheet
const FIELDS=[["vkind","Vehicle type"],["chapter","Chapter"],["leads","Ends the chapter"],["pnr","Point of no return"],["aka","Also called"],["who","Played as"],["questline","Strand"],["part","Part"],["set","Set"],["cardSet","Card set"],["base","Base weapon"],["landmark","Place"],["spot","Spot"],["alt","Other sources say"],["model","Model"],["how","How to get"],["unlock","Unlock"],["reward","Reward"],["value","Value"],["gang","Gang"],["loot","Key loot"],["missable","Missable"],["sfNote","Completion"],["realWorld","Real-world inspiration"]];
function openDetail(id){
  const it=S.byId[id];if(!it)return;S.sel=id;const c=S.catById[it.cat];const sub=c.subs.find(s=>s.id===it.sub);
  const d=$('#detail');d.hidden=false;d.style.setProperty('--c',c.color);
  const found=S.found.has(id);const [pc,pl]=PREC[it.prec]||PREC.area;
  const flags=(it.final?'<span class="tag fin">Last mission of the chapter</span>':'')+(it.cat==='missions'&&it.kind&&it.kind!=='main'?`<span class="tag">${esc({story:'Story step',objective:'Objective',optional:'Optional',unclear:'Disputed'}[it.kind])}</span>`:'')+(it.flags||[]).map(f=>`<span class="tag">${esc({enterable:'Enterable',demolished:'Demolished in the game',unconfirmed:'Name unconfirmed'}[f]||f)}</span>`).join('');
  const precNote=it.cat==='landmarks'?'Position from the GTADB community map.':it.prec==='spot'?'Pinned on the named spot '+esc(it.anchor||it.area)+' from the GTADB community map.':
    it.areaUnknown?'Sources don\'t name an area yet, so this marker is a placeholder.':'Approximate. Guides only name '+esc(it.area)+(it.areaNote?' ('+esc(it.areaNote.toLowerCase())+')':'')+(it.snap?', so the pin sits on a nearby building there to make it easy to find. It is not the confirmed spot.':'. The exact spot in the game may differ.');
  d.innerHTML=`<header style="--c:${c.color}"><span class="ic">${ico(c.glyph,20)}</span><div><h3 id="dt">${esc(it.name)}</h3><div class="kicker">${esc(c.label)}${sub?' · '+esc(sub.label):''}</div></div>
     <button class="exp" id="dclose" aria-label="Close details">${ico('close',18)}</button>
     <div class="tags"><span class="tag ${pc}">${pl}</span>${flags}</div></header>
   <div class="scroll"><div class="dphoto" id="dphoto"></div><div class="dpic" id="dpic"></div><dl class="kv"><dt>Area</dt><dd>${esc(it.area)}</dd>${FIELDS.filter(([k])=>it[k]!=null&&it[k]!==''&&!(k==='spot'&&it.spot===it.desc)).map(([k,l])=>`<dt>${l}</dt><dd>${esc(it[k])}</dd>`).join('')}
     <dt>Map position</dt><dd class="mono">${Math.round(it.x)}, ${Math.round(it.y)}</dd></dl>
   ${it.desc?`<p>${esc(it.desc)}</p>`:''}
   ${it.approach?`<div class="box"><h4>Best approach (our tips)</h4><p>${esc(it.approach)}</p></div>`:''}
   ${it.choices?`<div class="box"><h4>Choices and ending impact</h4><p>${esc(it.choices)}</p></div>`:''}
   <p class="prec">${precNote}</p>
   ${insideFor(it)}
   <div class="actions"><button class="btn primary" id="dmap">${ico('pin',15)} Show on map</button><button class="btn" id="dfound" data-done="${esc(id)}" aria-pressed="${found}"></button></div>
   <ul class="srcs">${(it.src||[]).map(k=>S.idx.sources[k]).filter(Boolean).map(s=>`<li>Source: <a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a></li>`).join('')}</ul></div>`;
  hidePeek();window.Closeup.figure($('#dpic'),picOpts(it,c,{approx:it.cat!=='landmarks'&&it.prec!=='spot'}));
  const ph=window.Photos&&window.Photos.forItem(it);if(ph)window.Photos.figure($('#dphoto'),ph);
  $('#dclose').onclick=closeDetail;
  $('#dmap').onclick=()=>goMap(id);
  doneBtn($('#dfound'),id);
  $('#dfound').onclick=()=>{setDone(id,!S.found.has(id));if(S.view!=='map')syncTicks(id)};
  if(S.view==='map'){S.m2.select(it);S.m3&&S.m3.select(it)}
}
// redraw every tick button for one id on the open page (lists, story, guides)
function syncTicks(id){const on=S.found.has(id);$$('#v-page [data-tick="'+CSS.escape(id)+'"]').forEach(b=>{const it=S.byId[id]||{cat:id.startsWith('model:')?'models':'',name:b.dataset.name||''};
  const t=document.createElement('div');t.innerHTML=ML.tick(id,on,it.cat,it.name||'');b.replaceWith(t.firstElementChild)});
  const li=document.getElementById('st-'+id);if(li)li.classList.toggle('st-done',on)}
// approximate 3D layouts (js/inside.js) that fit a robbery pin or a named place
function insideFor(it){if(!window.Inside||(it.cat!=='robberies'&&it.cat!=='landmarks'))return '';const m=window.Inside.match(it,'gta6');return window.Inside.linkBox(m,it.cat==='landmarks'?'Can be robbed: see inside (approximate 3D layout)':null)}
function placesFor(L){if(L.game!=='gta6')return [];const out=[];for(const it of S.items){if(it.cat!=='robberies'&&it.cat!=='landmarks')continue;if(window.Inside.match(it,'gta6').some(l=>l.id===L.id))out.push(it);if(out.length>=12)break}return out}
function closeDetail(){$('#detail').hidden=true;S.sel=null;S.m2&&S.m2.select(null);S.m3&&S.m3.select(null)}
addEventListener('keydown',e=>{if(e.key==='Escape'){closeDetail();toggleDrawer(false);$('#results').innerHTML=''}});

// ---------- close-up picture: pops up when you zoom in on a pin, and heads the detail sheet
function picOpts(it,c,extra){return Object.assign({it,color:c.color,kind:'tiles',atlas:S.atlas},extra||{})}
function showPeek(it){
  const p=$('#peek');if(S.peekId===it.id&&!p.hidden)return;S.peekId=it.id;const c=S.catById[it.cat];const sub=c.subs.find(s=>s.id===it.sub);
  const facts=FIELDS.filter(([k])=>it[k]!=null&&it[k]!==''&&k!=='realWorld').slice(0,2);
  p.style.setProperty('--c',c.color);p.hidden=false;
  p.innerHTML=`<div class="pk-pic"></div><div class="pk-body"><div class="pk-head"><span class="ic">${ico(c.glyph,16)}</span><div><h4>${esc(it.name)}</h4><div class="kicker">${esc(c.label)}${sub?' · '+esc(sub.label):''}</div></div><button class="exp" id="pkclose" aria-label="Close picture">${ico('close',16)}</button></div>
   <dl class="kv"><dt>Area</dt><dd>${esc(it.area)}</dd>${facts.map(([k,l])=>`<dt>${l}</dt><dd>${esc(it[k])}</dd>`).join('')}</dl>${it.desc?`<p class="pk-desc">${esc(it.desc)}</p>`:''}
   <div class="pk-acts"><button class="btn primary" id="pkmore">Full details</button><button class="btn" id="pkdone" data-done="${esc(it.id)}"></button></div></div>`;
  const ph=window.Photos&&window.Photos.forItem(it);if(ph)window.Photos.figure($('.pk-pic',p),ph,{compact:true});else window.Closeup.figure($('.pk-pic',p),picOpts(it,c,{compact:true}));doneBtn($('#pkdone'),it.id);$('#pkdone').onclick=()=>setDone(it.id,!S.found.has(it.id));
  $('#pkclose').onclick=()=>{S.peekDismiss=it.id;hidePeek()};$('#pkmore').onclick=()=>openDetail(it.id);
}
function hidePeek(){const p=$('#peek');if(!p)return;p.hidden=true;p.innerHTML='';S.peekId=null}
function nearCheck(it){if(S.view!=='map'||!$('#detail').hidden)return;if(!it){S.peekDismiss=null;hidePeek();return}if(it.id===S.peekDismiss)return;showPeek(it)}
function near2d(){if(S.mode!=='2d'||!S.m2)return;const m=S.m2.map;nearCheck(m.getZoom()>=6?window.Closeup.near2d(m,S.vis||[],80):null)}
function near3d(x,y,d){if(S.mode!=='3d')return;nearCheck(d<1300?window.Closeup.nearWorld(S.vis||[],x,y,Math.max(30,d*.1)):null)}
// ---------- routing
function route(){
  let v=location.hash.slice(1)||'map';if(v==='guides')v='endings';let arg='';
  const sl=v.search(/[\/?]/);if(sl>0){arg=v.slice(sl+(v[sl]==='/'?1:0));if(v[sl]==='?')arg='?'+v.slice(sl+1);v=v.slice(0,sl)}S.arg=arg;
  if(v!=='inside'&&window.Inside)window.Inside.leave();
  if(!['map','mylist',...PAGE_VIEWS,...LIST_VIEWS,...GUIDE_VIEWS].includes(v))v='map';
  S.view=v;if(v!=='map')hidePeek();const top=v==='story'?'story':v==='levels'?'levels':GUIDE_VIEWS.includes(v)?'guides':v;
  $$('#nav a, #mlbtn').forEach(a=>{if(a.getAttribute('href')==='#'+top)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
  $('#v-map').hidden=v!=='map';$('#v-page').hidden=v==='map';$('#chips').hidden=v!=='map';
  root.classList.remove('menu-open');
  if(v==='map'){S.m2.invalidate();S.m3&&S.m3.invalidate()}else{closeDetail();renderView();$('#v-page').scrollTop=0}
}
const COLS={
 missions:[["order","#"],["name","Mission"],["chapter","Chapter"],["who","Played as"],["area","Area"]],
 side:[["questline","Strand"],["name","Mission"],["area","Starts in"],["sfNote","Completion"]],
 vehicles:[["name","Vehicle"],["sub","Type"],["area","Area"],["value","Value"]],
 weapons:[["name","Weapon"],["base","Base"],["area","Area"],["how","How to get"]],
 collectibles:[["name","Item"],["set","Set"],["area","Area"],["spot","Spot"]],
 robberies:[["name","Target"],["sub","Type"],["area","Area"],["loot","Key loot"]],
 secrets:[["name","Secret"],["sub","Type"],["area","Area"],["desc","What it is"]],
 places:[["name","Place"],["sub","Type"],["area","Area"],["desc","About"]],
 activities:[["name","Activity"],["area","Area"],["desc","About"],["reward","Reward"]],
 landmarks:[["name","Place"],["sub","Type"],["district","District"],["city","City"],["realWorld","Real-world inspiration"]],
};
const LEDE={missions:"All 91 story missions in order across five chapters, with where each one starts, who you play, and our best-approach tips. Rows marked Last mission end their chapter. Rows with no number are story steps, objectives or optional jobs that only some guides list.",
 side:"Strangers & Freaks and the other side strands, with where they start and how they unlock.",
 vehicles:"Every kind of vehicle in Leonida and where to find one: tow trucks, work trucks, buses, taxis, police, fire trucks, ambulances, military, boats and aircraft, plus the standout cars parked in fixed spots with their conditions and sell values.",
 weapons:"Unique weapon variants and where to get them, plus the gun stores and the full base weapon list.",
 collectibles:"Every collectible set with the count needed for 100%, and the specific spots guides have pinned so far.",
 robberies:"Gang illegal operations, banks, vaults, jewelry and payday loan stores, pawn shops and fences.",
 secrets:"Easter eggs, hidden quests and secrets players have found so far.",places:"Safehouses, landmarks and shops.",activities:"Hobbies and activities around Leonida.",
 landmarks:"Every named place on the GTADB community map: shops, bars, hotels, homes, docks and landmarks, with the real-world spot that inspired many of them."};
const subLabel=(it)=>{if(it.cat==='vehicles'&&it.kind)return it.kind;const s=S.catById[it.cat].subs.find(x=>x.id===it.sub);return s?s.label:it.sub};
function renderView(){
  const v=S.view,el=$('#v-page');if(!v||v==='map')return;
  if(v==='inside')return window.Inside.render(el,S.arg,{goMap,places:placesFor});
  if(v==='mylist')return ML.render(el,{gid:'gta6',title:'GTA 6',cats:S.cats.filter(c=>c.id!=='landmarks'),items:S.items.filter(i=>i.cat!=='landmarks'),found:S.found,
    toggle:setDone,open:openDetail,goMap,models:loadModels(),
    reload:()=>{S.found=new Set(store.get('found',[]));ML.badge(S.found.size);S.items.forEach(i=>S.m2.setFound(i.id,S.found.has(i.id)));applyFilters()},
    clear:()=>{[...S.found].forEach(id=>{S.found.delete(id);S.m2.setFound(id,false)});store.set('found',[]);try{localStorage.removeItem('la:gta6:foundAt')}catch(e){}ML.badge(0);applyFilters()}});
  if(GUIDE_VIEWS.includes(v))return renderGuide(v,el);
  const c=S.catById[v],cols=COLS[v];const all=S.items.filter(i=>i.cat===v);if(v==='missions')all.sort((a,b)=>(a.seq??0)-(b.seq??0));
  const fq=(S.listQ&&S.listQ[v])||'',fs=(S.listS&&S.listS[v])||'',fd=(S.listD&&S.listD[v])||'';
  let extra='';
  if(v==='collectibles')extra=`<h2 style="font:700 18px var(--font-display);margin:18px 0 8px">Sets and what 100% needs</h2><div class="tablewrap"><table><thead><tr><th>Set</th><th>Total</th><th>On the map</th><th>For 100%</th><th>Where to look</th></tr></thead><tbody>${S.idx.collectibleSets.filter(s=>s.count||s.reward).map(s=>`<tr style="cursor:default"><td><b>${esc(s.name)}</b><div class="sub-t">${esc(s.what||'')}</div></td><td class="mono">${s.count??'?'}</td><td class="mono">${s.pinned==null?'':s.pinned}${s.unlocated?`<div class="sub-t">${s.unlocated} not located yet</div>`:''}</td><td>${esc(s.reward||'')}</td><td>${esc(s.howToFind||'')}</td></tr>`).join('')}</tbody></table></div><h2 style="font:700 18px var(--font-display);margin:22px 0 8px">Pinned spots</h2>`;
  if(v==='vehicles'&&window.Vehicles)extra=window.Vehicles.extra(S);
  if(v==='robberies')extra=`<p style="margin:-6px 0 16px"><a class="btn primary" href="#inside">🏗️ Inside: 3D layouts of every bank, vault, store and heist building, with safes, vaults, cameras and exits</a></p>`;
  if(v==='missions')extra=`<p style="margin:-6px 0 16px"><a class="btn primary" href="#story">Story chapters: what each chapter covers and the mission that ends it</a></p>`;
  if(v==='weapons')extra=`<h2 style="font:700 18px var(--font-display);margin:18px 0 8px">Base weapons</h2><div class="stats">${Object.entries(S.idx.baseWeapons).map(([k,a])=>`<div class="stat" style="max-width:340px"><span>${esc(k)}</span><div style="font-size:13px">${a.map(esc).join(', ')}</div></div>`).join('')}</div><p class="disclaimer">* sold only at Expanded Ammu-Nation stores.</p><h2 style="font:700 18px var(--font-display);margin:22px 0 8px">Unique weapons and stores</h2>`;
  el.innerHTML=`<div class="page"><h1>${esc(c.label)}</h1><p class="lede">${LEDE[v]}</p>
   <div class="stats">${c.subs.filter(s=>s.count).map(s=>`<div class="stat"><b>${s.count}</b><span>${esc(s.label)}</span></div>`).join('')}</div>${extra}
   <div class="toolbar"><input id="lq" type="search" placeholder="Filter by name or area" value="${esc(fq)}" aria-label="Filter list"><select id="ls" aria-label="Type"><option value="">All types</option>${c.subs.filter(s=>s.count).map(s=>`<option value="${s.id}" ${fs===s.id?'selected':''}>${esc(s.label)}</option>`).join('')}</select><select id="ld" aria-label="Show ticked or not"><option value="">Ticked and not</option><option value="left" ${fd==='left'?'selected':''}>Left to do</option><option value="done" ${fd==='done'?'selected':''}>${ML.word(v).on}</option></select><span class="disclaimer" id="lc"></span></div>
   <div class="tablewrap"><table class="ml-table"><thead><tr><th class="ml-th">${ML.word(v).head}</th>${cols.map(([,l])=>`<th>${l}</th>`).join('')}</tr></thead><tbody id="lb"></tbody></table></div>
   <p class="disclaimer" style="margin-top:14px">${esc(S.idx.disclaimer)}</p></div>`;
  const draw=()=>{const q=$('#lq').value.toLowerCase(),s=$('#ls').value,dd=$('#ld').value;(S.listQ=S.listQ||{})[v]=q;(S.listS=S.listS||{})[v]=s;(S.listD=S.listD||{})[v]=dd;
    const rows=all.filter(i=>(!s||i.sub===s)&&(!dd||(dd==='done')===S.found.has(i.id))&&(!q||(i.name+' '+i.area+' '+(i.questline||'')+' '+(i.set||'')).toLowerCase().includes(q)));
    $('#lc').textContent=rows.length+' shown'+(rows.length>600?' (first 600 listed, filter to narrow)':'');
    $('#lb').innerHTML=rows.slice(0,600).map(i=>`<tr data-id="${i.id}" tabindex="0"${i.final?' class="fin"':''}><td class="ml-td">${ML.tick(i.id,S.found.has(i.id),i.cat,i.name)}</td>${cols.map(([k])=>`<td>${k==='sub'?esc(subLabel(i)):k==='name'?`<b>${esc(i.name)}</b>${i.final?'<span class="fin-badge">Last mission</span>':''}${i.cat==='missions'&&i.kind&&i.kind!=='main'?`<span class="x-badge">${esc({story:'Story step',objective:'Objective',optional:'Optional',unclear:'Disputed'}[i.kind])}</span>`:''}`:esc(i[k]??'')}</td>`).join('')}</tr>`).join('')};
  draw();$('#lq').oninput=draw;$('#ls').onchange=draw;$('#ld').onchange=draw;
  if(v==='vehicles'&&window.Vehicles)window.Vehicles.wire(el,S,{applyFilters,goMap,openDetail,setDone,slug});
  $('#lb').onclick=e=>{const t=e.target.closest('[data-tick]');if(t){e.stopPropagation();setDone(t.dataset.tick,!S.found.has(t.dataset.tick));syncTicks(t.dataset.tick);return}const tr=e.target.closest('tr');tr&&openDetail(tr.dataset.id)};
  $('#lb').onkeydown=e=>{if(e.target.closest('[data-tick]'))return;if(e.key==='Enter'){const tr=e.target.closest('tr');tr&&openDetail(tr.dataset.id)}};
}
function renderGuide(v,el){
  const tabs=`<nav class="tabs" aria-label="Guides">${[["story","Story chapters"],["endings","Endings"],["levels","❤️ Hearts & profile"],["choices","Choices"],["killspare","Kill or spare"],["profile","Criminal profile"],["stealth","Stealth and heists"],["approach","Best way per mission"]].map(([k,l])=>`<a href="#${k}" ${k===v?'aria-current="page"':''}>${l}</a>`).join('')}</nav>`;
  if(v==='story')return window.Story.render(el,{tabs,byId:S.byId,found:S.found,open:openDetail,goMap,toggle:setDone,tick:ML.tick});
  if(v==='levels')return window.Levels.render(el,{tabs,guide:S.guides.find(x=>x.id==='levels'),sources:S.idx.sources,byId:S.byId,goMap});
  if(v==='killspare')return window.KillSpare.render(el,{game:'gta6',tabs,sub:'',byId:S.byId,goMap});
  if(v==='approach'){const ms=S.items.filter(i=>i.cat==='missions'&&i.order!=null).sort((a,b)=>a.order-b.order);let ch='';
    el.innerHTML=`<div class="page guide">${tabs}<h1>Best way to play each mission</h1><p class="lede">Our tips for each story mission, written for a Professional profile and the best ending. Choice notes come from the ending guides. Step-by-step walkthroughs for every mission aren't published yet, so the tips go by mission type.</p>
     ${ms.map(m=>{const h=m.chapter!==ch?`<h2 style="margin-top:26px">${esc(m.chapter)}</h2>`:'';ch=m.chapter;return h+`<article class="mission-card ml-card"><div class="ml-cardtick">${ML.tick(m.id,S.found.has(m.id),'missions',m.name)}</div><h3>${m.order}. ${esc(m.name)}</h3><div class="meta">${esc(m.who||'')} · ${esc(m.area)} · ${esc(m.type)} mission</div><p style="margin:0">${esc(m.desc)}</p><p style="margin:6px 0 0"><b>Approach:</b> ${esc(m.approach)}</p>${m.choices?`<div class="choice"><b>Choice:</b> ${esc(m.choices)}</div>`:''}</article>`}).join('')}</div>`;
    el.querySelector('.guide').onclick=e=>{const t=e.target.closest('[data-tick]');if(t){setDone(t.dataset.tick,!S.found.has(t.dataset.tick));syncTicks(t.dataset.tick)}};return}
  const g=S.guides.find(x=>x.id===v);
  const blk=b=>`<section><h2>${esc(b.h)}</h2>${b.p?`<p>${esc(b.p)}</p>`:''}${b.list?`<ul${b.hearts&&window.Hearts?' class="heart-list"':''}>${b.list.map((x,i)=>`<li>${b.hearts&&window.Hearts?window.Hearts.svg(b.hearts[i],x.split(' (')[0]):''}<span>${esc(x)}</span></li>`).join('')}</ul>`:''}${b.more==='levels'?`<p><a href="#levels">How to raise each level fastest</a></p>`:''}${b.steps?`<ol>${b.steps.map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`:''}${b.table?`<div class="tablewrap"><table><thead><tr>${b.table.head.map(h=>`<th>${esc(h)}</th>`).join('')}</tr></thead><tbody>${b.table.rows.map(r=>`<tr style="cursor:default">${r.map((x,i)=>`<td>${i?esc(x):'<b>'+esc(x)+'</b>'}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`:''}</section>`;
  el.innerHTML=`<div class="page guide">${tabs}<h1>${esc(g.title)}</h1><p class="lede">${esc(g.intro)}</p>${['endings','profile','choices'].includes(v)?`<p class="lv-link"><a class="btn primary" href="#levels">❤️ Heart levels and 🟨 profile tiers, with the fastest ways to raise hearts and get back to Professional</a></p>`:''}${g.blocks.map(blk).join('')}
   <p class="disclaimer">Written in our own words from: ${g.src.map(k=>S.idx.sources[k]).map(s=>`<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>`).join(', ')}. The game came out on November 19, 2026, so details may change as players find more.</p></div>`;
}
// ---------- chrome
$('#filterbtn').onclick=()=>toggleDrawer();
$('#centerbtn').onclick=()=>{closeDetail();if(S.mode==='2d'){const B=S.geo.bounds,ll=window.LeonidaTiles.ll;S.m2.map.flyToBounds(L.latLngBounds(ll(B.minX,B.minY),ll(B.maxX,B.maxY)),{duration:.6})}else S.m3.lookAt(-1000,300)};
$$('#mode button').forEach(b=>b.onclick=()=>setMode(b.dataset.mode));
$$('#mstyle button').forEach(b=>b.onclick=()=>setStyle(b.dataset.s));
$('#theme').onclick=()=>setTheme(root.dataset.theme==='dark'?'light':'dark');
$('#menubtn').onclick=()=>root.classList.toggle('menu-open');
{const q=$('#q');let t;q.addEventListener('input',()=>{clearTimeout(t);t=setTimeout(()=>search(q.value),90)});
 q.addEventListener('keydown',e=>{if(e.key==='Enter'){const b=$('#results button');b&&b.click()}});
 document.addEventListener('pointerdown',e=>{if(!e.target.closest('.search'))$('#results').innerHTML=''});}
boot().catch(e=>{console.error(e);$('#loading').textContent='Could not load the map data. If you opened index.html straight from disk, run a local server (see README).'});
// hook for the Ask chat (js/chat.js): fly to a pin or open its card
window.DeeziMap={go:goMap,open:openDetail,has:id=>!!S.byId[id]};
