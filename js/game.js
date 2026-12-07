// Deezi GTA Secret Mapz, every game except GTA 6: loads games/<id>/ and the shared world
// drawing, then renders chips, filters, the 2D/3D map, search, list pages, guides and details.
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ico=(n,s)=>window.LeonidaIcon(n,s);
const root=document.documentElement;
const GID=root.dataset.game;
const K=k=>'la:'+GID+':'+k;
const store={get(k,d){try{const v=localStorage.getItem(k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const S={items:[],byId:{},cats:[],catById:{},enabled:new Set(),found:new Set(store.get(K('found'),[])),hideFound:store.get(K('hideFound'),false),
  labels:store.get('la:labels',true),mode:'2d',m2:null,m3:null,sel:null};
const PREC={spot:['exact','Named place'],area:['area','Approximate area'],estimate:['area','Estimated area']};
async function j(u){const r=await fetch(u);if(!r.ok)throw new Error(u+' '+r.status);return r.json()}
function setTheme(t){root.dataset.theme=t;store.set('la:theme',t);try{localStorage.setItem('la:theme',JSON.stringify(t))}catch(e){}const b=$('#theme');b.innerHTML=ico(t==='dark'?'sun':'moon',18);b.setAttribute('aria-label',t==='dark'?'Switch to light mode':'Switch to dark mode')}
function setStyle(s){root.dataset.mapstyle=s;store.set('la:mapstyle',s);$$('#mstyle button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===s));
  const P=window.VecMap.pal();root.style.setProperty('--ocean',P.ocean);S.m2&&S.m2.redraw()}
setTheme(store.get('la:theme','dark'));
$('#logomark').innerHTML=ico('pin',20);$('#qicon').innerHTML=ico('search',18);$('#menubtn').innerHTML=ico('menu',18);
async function boot(){
  const games=(await j('games/games.json')).games;const meta=games.find(g=>g.id===GID);
  if(!meta||meta.status!=='ready'){$('#loading').innerHTML=meta?`${esc(meta.full)} is coming next. <a href="game.html?g=gtav">Open GTA V</a>`:`Unknown game. <a href="index.html">Back to GTA 6</a>`;return}
  try{localStorage.setItem('la:lastGame',GID)}catch(e){}
  const [cfg,items]=await Promise.all([j('games/'+GID+'/game.json'),j('games/'+GID+'/items.json')]);
  const world=await j('games/worlds/'+cfg.world+'.json');
  S.cfg=cfg;S.world=world;S.meta=meta;
  document.title=`${meta.title} map · Deezi GTA Secret Mapz`;
  $('#q').placeholder=`Search ${meta.title} places, missions, cars…`;
  $('#attrib').innerHTML=esc(cfg.mapCredit||'Original map drawing, shapes and spots approximate')+' · fan-made, not Rockstar';
  $('#loading').textContent=`Loading ${cfg.place||meta.place}…`;
  S.items=items;S.cats=cfg.categories.map(c=>Object.assign({},c));
  S.cats.forEach(c=>{c.subs=c.subs.map(s=>Object.assign({},s,{count:items.filter(i=>i.cat===c.id&&i.sub===s.id).length}));c.count=items.filter(i=>i.cat===c.id).length;S.catById[c.id]=c});
  S.items.forEach(i=>S.byId[i.id]=i);
  const saved=store.get(K('enabled'),null),off=new Set(cfg.defaultOff||[]);
  S.cats.forEach(c=>c.subs.forEach(s=>{const k=c.id+':'+s.id;if(saved?saved.includes(k):!off.has(c.id))S.enabled.add(k)}));
  S.ksOn=window.KillSpare?(await window.KillSpare.games()).has(GID):false;
  renderNav();renderChips();renderDrawer();setStyle(store.get('la:mapstyle','neon'));
  S.m2=window.VecMap.create($('#map2d'),{world,items:S.items,cats:S.cats,onPick:id=>openDetail(id),isFound:id=>S.found.has(id)});
  S.m2.setLabels(S.labels);S.m2.map.on('moveend',near2d);
  $('#loading').hidden=true;applyFilters();ML.badge(S.found.size);
  addEventListener('hashchange',route);route();
}
const listCats=()=>S.cats.filter(c=>c.list!==false);
function renderNav(){
  const g=S.cfg.guides||[];
  $('#nav').innerHTML=`<a href="#map">Map</a><a href="#mylist">My list</a>`+listCats().map(c=>`<a href="#${c.id}">${esc(c.nav||c.label)}</a>`).join('')+(g.length||S.cfg.approach||S.ksOn?`<a href="#guides">Guides</a>`:'')+(({gtav:1,gtao:1,rdr2:1})[GID]?`<a href="index.html#inside?game=${GID}">Inside 3D</a>`:'');
}
function renderChips(){
  const el=$('#chips');
  el.innerHTML=S.cats.map(c=>`<button class="chip" data-cat="${c.id}" style="--c:${c.color}" aria-pressed="false"><span class="ic">${ico(c.glyph,14)}</span>${esc(c.label)}<span class="n">${c.count.toLocaleString()}</span></button>`).join('')+
   `<span class="vsep"></span><label class="switch"><input type="checkbox" id="sw-found">Hide ticked</label><label class="switch"><input type="checkbox" id="sw-labels">Area names</label>`;
  el.addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;const c=S.catById[b.dataset.cat];
    const ks=c.subs.map(s=>c.id+':'+s.id);const on=ks.some(k=>S.enabled.has(k));ks.forEach(k=>on?S.enabled.delete(k):S.enabled.add(k));applyFilters()});
  const hf=$('#sw-found'),lb=$('#sw-labels');hf.checked=S.hideFound;lb.checked=S.labels;
  hf.onchange=()=>{S.hideFound=hf.checked;store.set(K('hideFound'),S.hideFound);applyFilters()};
  lb.onchange=()=>{S.labels=lb.checked;store.set('la:labels',S.labels);S.m2&&S.m2.setLabels(S.labels);S.m3&&S.m3.setLabels(S.labels)};
}
function renderDrawer(){
  const el=$('#drawer');
  el.innerHTML=`<h2>Filters <button class="exp" id="dclose2" aria-label="Close filters">${ico('close',18)}</button></h2>
   <div class="rowbtns"><button class="btn" id="all">Show all</button><button class="btn" id="none">Hide all</button><button class="btn" id="reset">Default</button></div>
   ${S.cats.map(c=>{const open=store.get(K('open:'+c.id),false);return `<div class="cat" data-cat="${c.id}"><div class="cathead">
    <label class="chk"><input type="checkbox" data-master="${c.id}" id="m-${c.id}"><span class="ic" style="--c:${c.color}">${ico(c.glyph,14)}</span><span class="t">${esc(c.label)}</span></label>
    <span class="count">${c.count.toLocaleString()}</span><button class="exp" aria-expanded="${open}" aria-controls="subs-${c.id}" aria-label="Show ${esc(c.label)} types">${ico('chev',14)}</button></div>
    <div class="subs" id="subs-${c.id}" ${open?'':'hidden'}>${c.subs.filter(s=>s.count).map(s=>`<div class="sub"><label class="chk"><input type="checkbox" id="s-${c.id}-${s.id}" data-key="${c.id}:${s.id}"><span class="t">${esc(s.label)}</span></label><span class="count">${s.count}</span></div>`).join('')}</div></div>`}).join('')}
   <p class="note">${esc(S.cfg.disclaimer)} Data gathered ${esc(S.cfg.updated)}.</p>`;
  el.addEventListener('click',e=>{const b=e.target.closest('.exp[aria-controls]');if(!b)return;const open=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',open);
    $('#'+b.getAttribute('aria-controls')).hidden=!open;store.set(K('open:'+b.closest('.cat').dataset.cat),open)});
  el.addEventListener('change',e=>{const t=e.target;
    if(t.dataset.master){const c=S.catById[t.dataset.master];c.subs.forEach(s=>{const k=c.id+':'+s.id;t.checked?S.enabled.add(k):S.enabled.delete(k)})}
    else if(t.dataset.key){t.checked?S.enabled.add(t.dataset.key):S.enabled.delete(t.dataset.key)}
    applyFilters()});
  const off=new Set(S.cfg.defaultOff||[]);
  $('#all').onclick=()=>{S.cats.forEach(c=>c.subs.forEach(s=>S.enabled.add(c.id+':'+s.id)));applyFilters()};
  $('#none').onclick=()=>{S.enabled.clear();applyFilters()};
  $('#reset').onclick=()=>{S.enabled.clear();S.cats.forEach(c=>{if(!off.has(c.id))c.subs.forEach(s=>S.enabled.add(c.id+':'+s.id))});applyFilters()};
  $('#dclose2').onclick=()=>toggleDrawer(false);
}
function toggleDrawer(on){const d=$('#drawer');on=on==null?!d.classList.contains('open'):on;d.classList.toggle('open',on);$('#filterbtn').setAttribute('aria-expanded',on)}
function syncChecks(){
  S.cats.forEach(c=>{const ks=c.subs.filter(s=>s.count).map(s=>c.id+':'+s.id);const on=ks.filter(k=>S.enabled.has(k)).length;
    const m=$('#m-'+c.id);if(m){m.checked=on===ks.length&&on>0;m.indeterminate=on>0&&on<ks.length}
    const chip=$(`.chip[data-cat="${c.id}"]`);if(chip)chip.setAttribute('aria-pressed',on>0);
    c.subs.forEach(s=>{const b=$(`#s-${c.id}-${s.id}`);if(b)b.checked=S.enabled.has(c.id+':'+s.id)})});
}
const isVisible=i=>S.enabled.has(i.cat+':'+i.sub)&&!(S.hideFound&&S.found.has(i.id));
function applyFilters(){
  store.set(K('enabled'),[...S.enabled]);syncChecks();
  const vis=S.items.filter(isVisible),ids=vis.map(i=>i.id);S.vis=vis;
  S.m2&&S.m2.setVisible(ids);S.m3&&S.m3.setVisible(ids);
  const inScope=S.items.filter(i=>S.enabled.has(i.cat+':'+i.sub)),f=inScope.filter(i=>S.found.has(i.id)).length,n=inScope.length;
  $('#progress').innerHTML=`<b>${f.toLocaleString()}</b> / ${n.toLocaleString()} ticked off<div class="bar"><i style="width:${n?f/n*100:0}%"></i></div><small class="count">${ids.length.toLocaleString()} on the map · <a href="#mylist">My list</a></small>`;
}
// ---------- My list: tick something off (or untick it) from anywhere on the site
const ML=window.MyList;
function setDone(id,on){on?S.found.add(id):S.found.delete(id);store.set(K('found'),[...S.found]);ML.stamp(GID,id,on);
  S.m2&&S.m2.setFound(id,on);applyFilters();ML.badge(S.found.size);
  $$('#detail [data-done="'+CSS.escape(id)+'"], #peek [data-done="'+CSS.escape(id)+'"]').forEach(b=>doneBtn(b,id))}
function doneBtn(b,id){const it=S.byId[id]||{cat:''},w=ML.word(it.cat),on=S.found.has(id);b.setAttribute('aria-pressed',on);b.innerHTML=ico('check',15)+' '+(on?w.on:w.off)}
function syncTicks(id){const on=S.found.has(id),it=S.byId[id]||{cat:'',name:''};$$('#v-page [data-tick="'+CSS.escape(id)+'"]').forEach(b=>{const t=document.createElement('div');t.innerHTML=ML.tick(id,on,it.cat,it.name);b.replaceWith(t.firstElementChild)})}
const hay=i=>(i.name+' '+i.area+' '+(i.desc||'')+' '+(i.who||'')+' '+(i.giver||'')+' '+(i.strand||'')+' '+(i.set||'')).toLowerCase();
function search(q){
  const ul=$('#results');q=q.trim().toLowerCase();if(q.length<2){ul.innerHTML='';return}
  const words=q.split(/\s+/),score=i=>i.name.toLowerCase().startsWith(q)?0:i.name.toLowerCase().includes(q)?1:2;
  const hits=S.items.filter(i=>{const h=hay(i);return words.every(w=>h.includes(w))}).sort((a,b)=>score(a)-score(b)).slice(0,30);
  ul.innerHTML=hits.length?hits.map(i=>{const c=S.catById[i.cat];return `<li><button data-id="${i.id}" role="option"><span class="ic" style="--c:${c.color}">${ico(c.glyph,13)}</span><span><b>${esc(i.name)}</b><small>${esc(c.label)} · ${esc(i.area)}</small></span></button></li>`}).join('')
    :'<li class="disclaimer" style="padding:6px 8px">No matches. Try a town name or a shorter word.</li>';
  $$('button',ul).forEach(b=>b.onclick=()=>{ul.innerHTML='';$('#q').value='';goMap(b.dataset.id)});
}
async function setMode(m){
  S.mode=m;hidePeek();$$('#mode button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mode===m));
  $('#map2d').hidden=m!=='2d';$('#map3d').hidden=m!=='3d';
  if(m==='3d'&&!S.m3){const L0=$('#loading');L0.hidden=false;L0.textContent='Building the 3D map…';
    try{const mod=await import('./map3dvec.js');S.m3=await mod.create($('#map3d'),{world:S.world,items:S.items,cats:S.cats,onPick:id=>openDetail(id),onView:near3d});
      S.m3.setVisible(S.items.filter(isVisible).map(i=>i.id));S.m3.setLabels(S.labels);const c=S.m2.center();if(c.z>=2.5)S.m3.lookAt(c.x,c.y)}
    catch(e){console.error(e);L0.textContent='The 3D view could not start on this device (it needs WebGL).';setTimeout(()=>{L0.hidden=true},3500);setMode('2d');return}
    L0.hidden=true}
  if(m==='2d'){S.m2.invalidate();near2d()}else S.m3.invalidate();
  if(S.sel){(m==='2d'?S.m2:S.m3).select(S.byId[S.sel])}
}
function goMap(id){if(location.hash&&location.hash!=='#map')location.hash='map';setTimeout(()=>{const it=S.byId[id];if(!isVisible(it)){S.enabled.add(it.cat+':'+it.sub);applyFilters()}
  (S.mode==='2d'?S.m2:S.m3).focus(it,it.prec==='spot'?5:4);openDetail(id)},60)}
const FIELDS=[["chapter","Chapter"],["who","Played as"],["giver","Given by"],["strand","Strand"],["set","Set"],["unlock","Unlock"],["how","How to get"],["reward","Reward"],["payout","Payout"],["players","Players"],["setup","Setup"],["value","Value"],["price","Price"],["needs","Needs"],["missable","Missable"],["pct","100% completion"],["realWorld","Real-world inspiration"]];
function openDetail(id){
  const it=S.byId[id];if(!it)return;S.sel=id;const c=S.catById[it.cat];const sub=c.subs.find(s=>s.id===it.sub);
  const d=$('#detail');d.hidden=false;d.style.setProperty('--c',c.color);
  const found=S.found.has(id);const [pc,pl]=PREC[it.prec]||PREC.area;
  const precNote=it.prec==='spot'?`Pinned on ${esc(it.anchor||it.area)} in our drawing of the map.`:`Placed in ${esc(it.area)}${it.areaNote?' ('+esc(it.areaNote)+')':''}. Our map is a drawing, so the in-game spot may differ.`;
  d.innerHTML=`<header style="--c:${c.color}"><span class="ic">${ico(c.glyph,20)}</span><div><h3 id="dt">${esc(it.name)}</h3><div class="kicker">${esc(c.label)}${sub?' · '+esc(sub.label):''}</div></div>
     <button class="exp" id="dclose" aria-label="Close details">${ico('close',18)}</button>
     <div class="tags"><span class="tag ${pc}">${pl}</span>${(it.tags||[]).map(t=>`<span class="tag">${esc(t)}</span>`).join('')}</div></header>
   <div class="scroll"><div class="dpic" id="dpic"></div><dl class="kv"><dt>Area</dt><dd>${esc(it.area)}</dd>${FIELDS.filter(([k])=>it[k]!=null&&it[k]!=='').map(([k,l])=>`<dt>${l}</dt><dd>${esc(it[k])}</dd>`).join('')}</dl>
   ${it.desc?`<p>${esc(it.desc)}</p>`:''}
   ${it.approach?`<div class="box"><h4>Best approach (our tips)</h4><p>${esc(it.approach)}</p></div>`:''}
   ${it.choices?`<div class="box"><h4>Choices</h4><p>${esc(it.choices)}</p></div>`:''}
   <p class="prec">${precNote}</p>
   <div class="actions"><button class="btn primary" id="dmap">${ico('pin',15)} Show on map</button><button class="btn" id="dfound" data-done="${esc(id)}" aria-pressed="${found}"></button></div>
   <ul class="srcs">${(it.src||[]).map(k=>S.cfg.sources[k]).filter(Boolean).map(s=>`<li>Source: <a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a></li>`).join('')}</ul></div>`;
  hidePeek();window.Closeup.figure($('#dpic'),picOpts(it,c,{approx:it.prec!=='spot'}));
  $('#dclose').onclick=closeDetail;$('#dmap').onclick=()=>goMap(id);
  doneBtn($('#dfound'),id);$('#dfound').onclick=()=>{setDone(id,!S.found.has(id));if(S.view!=='map')syncTicks(id)};
  if(S.view==='map'){S.m2.select(it);S.m3&&S.m3.select(it)}
}
function closeDetail(){$('#detail').hidden=true;S.sel=null;S.m2&&S.m2.select(null);S.m3&&S.m3.select(null)}
addEventListener('keydown',e=>{if(e.key==='Escape'){closeDetail();toggleDrawer(false);$('#results').innerHTML=''}});
// ---------- close-up picture: pops up when you zoom in on a pin, and heads the detail sheet
function picOpts(it,c,extra){return Object.assign({it,color:c.color,kind:'vec',world:S.world},extra||{})}
function showPeek(it){
  const p=$('#peek');if(S.peekId===it.id&&!p.hidden)return;S.peekId=it.id;const c=S.catById[it.cat];const sub=c.subs.find(s=>s.id===it.sub);
  const facts=FIELDS.filter(([k])=>it[k]!=null&&it[k]!==''&&k!=='realWorld').slice(0,2);
  p.style.setProperty('--c',c.color);p.hidden=false;
  p.innerHTML=`<div class="pk-pic"></div><div class="pk-body"><div class="pk-head"><span class="ic">${ico(c.glyph,16)}</span><div><h4>${esc(it.name)}</h4><div class="kicker">${esc(c.label)}${sub?' · '+esc(sub.label):''}</div></div><button class="exp" id="pkclose" aria-label="Close picture">${ico('close',16)}</button></div>
   <dl class="kv"><dt>Area</dt><dd>${esc(it.area)}</dd>${facts.map(([k,l])=>`<dt>${l}</dt><dd>${esc(it[k])}</dd>`).join('')}</dl>${it.desc?`<p class="pk-desc">${esc(it.desc)}</p>`:''}
   <div class="pk-acts"><button class="btn primary" id="pkmore">Full details</button><button class="btn" id="pkdone" data-done="${esc(it.id)}"></button></div></div>`;
  window.Closeup.figure($('.pk-pic',p),picOpts(it,c,{compact:true}));doneBtn($('#pkdone'),it.id);$('#pkdone').onclick=()=>setDone(it.id,!S.found.has(it.id));
  $('#pkclose').onclick=()=>{S.peekDismiss=it.id;hidePeek()};$('#pkmore').onclick=()=>openDetail(it.id);
}
function hidePeek(){const p=$('#peek');if(!p)return;p.hidden=true;p.innerHTML='';S.peekId=null}
function nearCheck(it){if(S.view!=='map'||!$('#detail').hidden)return;if(!it){S.peekDismiss=null;hidePeek();return}if(it.id===S.peekDismiss)return;showPeek(it)}
function near2d(){if(S.mode!=='2d'||!S.m2)return;const m=S.m2.map;nearCheck(m.getZoom()>=5?window.Closeup.near2d(m,S.vis||[],80):null)}
function near3d(x,y,d){if(S.mode!=='3d')return;const B=S.world.bounds,span=Math.max(B.maxX-B.minX,B.maxY-B.minY);nearCheck(d<span/10?window.Closeup.nearWorld(S.vis||[],x,y,Math.max(span/400,d*.1)):null)}
const guideIds=()=>(S.cfg.guides||[]).map(g=>'g-'+g.id).concat(S.ksOn?['killspare']:[],S.cfg.approach?['approach']:[]);
function route(){
  let v=location.hash.slice(1)||'map';if(v==='guides')v=guideIds()[0]||'map';
  const lists=listCats().map(c=>c.id);if(!['map','mylist',...lists,...guideIds()].includes(v))v='map';
  S.view=v;if(v!=='map')hidePeek();const top=guideIds().includes(v)?'guides':v;
  $$('#nav a, #mlbtn').forEach(a=>{if(a.getAttribute('href')==='#'+top)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
  $('#v-map').hidden=v!=='map';$('#v-page').hidden=v==='map';$('#chips').hidden=v!=='map';root.classList.remove('menu-open');
  if(v==='map'){S.m2.invalidate();S.m3&&S.m3.invalidate()}else{closeDetail();renderView();$('#v-page').scrollTop=0}
}
const subLabel=it=>{const s=S.catById[it.cat].subs.find(x=>x.id===it.sub);return s?s.label:it.sub};
const tbl=b=>`<div class="tablewrap"><table><thead><tr>${b.head.map(h=>`<th>${esc(h)}</th>`).join('')}</tr></thead><tbody>${b.rows.map(r=>`<tr style="cursor:default">${r.map((x,i)=>`<td>${i?esc(x):'<b>'+esc(x)+'</b>'}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
function renderView(){
  const v=S.view,el=$('#v-page');if(!v||v==='map')return;
  if(v==='mylist')return ML.render(el,{gid:GID,title:S.meta.title,cats:S.cats,items:S.items,found:S.found,toggle:setDone,open:openDetail,goMap,
    reload:()=>{S.found=new Set(store.get(K('found'),[]));ML.badge(S.found.size);S.items.forEach(i=>S.m2.setFound(i.id,S.found.has(i.id)));applyFilters()},
    clear:()=>{[...S.found].forEach(id=>{S.found.delete(id);S.m2.setFound(id,false)});store.set(K('found'),[]);store.set('la:'+GID+':foundAt',{});ML.badge(0);applyFilters()}});
  if(guideIds().includes(v))return renderGuide(v,el);
  const c=S.catById[v],cols=c.cols||[["name","Name"],["sub","Type"],["area","Area"]];const all=S.items.filter(i=>i.cat===v).sort((a,b)=>(a.order??1e9)-(b.order??1e9));
  const fq=(S.listQ&&S.listQ[v])||'',fs=(S.listS&&S.listS[v])||'',fd=(S.listD&&S.listD[v])||'';
  const extra=(c.tables||[]).map(t=>`<h2 style="font:700 18px var(--font-display);margin:18px 0 8px">${esc(t.h)}</h2>${t.p?`<p class="lede">${esc(t.p)}</p>`:''}${tbl(t)}`).join('')+((c.tables||[]).length?`<h2 style="font:700 18px var(--font-display);margin:22px 0 8px">On the map</h2>`:'');
  el.innerHTML=`<div class="page"><span class="gsub">${esc(S.meta.full)}</span><h1>${esc(c.label)}</h1><p class="lede">${esc(c.lede||'')}</p>
   <div class="stats">${c.subs.filter(s=>s.count).map(s=>`<div class="stat"><b>${s.count}</b><span>${esc(s.label)}</span></div>`).join('')}</div>${extra}
   <div class="toolbar"><input id="lq" type="search" placeholder="Filter by name or area" value="${esc(fq)}" aria-label="Filter list"><select id="ls" aria-label="Type"><option value="">All types</option>${c.subs.filter(s=>s.count).map(s=>`<option value="${s.id}" ${fs===s.id?'selected':''}>${esc(s.label)}</option>`).join('')}</select><select id="ld" aria-label="Show ticked or not"><option value="">Ticked and not</option><option value="left" ${fd==='left'?'selected':''}>Left to do</option><option value="done" ${fd==='done'?'selected':''}>${ML.word(v).on}</option></select><span class="disclaimer" id="lc"></span></div>
   <div class="tablewrap"><table class="ml-table"><thead><tr><th class="ml-th">${ML.word(v).head}</th>${cols.map(([,l])=>`<th>${l}</th>`).join('')}</tr></thead><tbody id="lb"></tbody></table></div>
   <p class="disclaimer" style="margin-top:14px">${esc(S.cfg.disclaimer)}</p></div>`;
  const draw=()=>{const q=$('#lq').value.toLowerCase(),s=$('#ls').value,dd=$('#ld').value;(S.listQ=S.listQ||{})[v]=q;(S.listS=S.listS||{})[v]=s;(S.listD=S.listD||{})[v]=dd;
    const rows=all.filter(i=>(!s||i.sub===s)&&(!dd||(dd==='done')===S.found.has(i.id))&&(!q||hay(i).includes(q)));$('#lc').textContent=rows.length+' shown';
    $('#lb').innerHTML=rows.map(i=>`<tr data-id="${i.id}" tabindex="0"><td class="ml-td">${ML.tick(i.id,S.found.has(i.id),i.cat,i.name)}</td>${cols.map(([k])=>`<td>${k==='sub'?esc(subLabel(i)):k==='name'?`<b>${esc(i.name)}</b>`:esc(i[k]??'')}</td>`).join('')}</tr>`).join('')};
  draw();$('#lq').oninput=draw;$('#ls').onchange=draw;$('#ld').onchange=draw;
  $('#lb').onclick=e=>{const t=e.target.closest('[data-tick]');if(t){setDone(t.dataset.tick,!S.found.has(t.dataset.tick));syncTicks(t.dataset.tick);return}const tr=e.target.closest('tr');tr&&openDetail(tr.dataset.id)};
  $('#lb').onkeydown=e=>{if(e.target.closest('[data-tick]'))return;if(e.key==='Enter'){const tr=e.target.closest('tr');tr&&openDetail(tr.dataset.id)}};
}
function renderGuide(v,el){
  const gs=S.cfg.guides||[];
  const tabs=`<nav class="tabs" aria-label="Guides">${gs.map(g=>`<a href="#g-${g.id}" ${'g-'+g.id===v?'aria-current="page"':''}>${esc(g.tab||g.title)}</a>`).join('')}${S.ksOn?`<a href="#killspare" ${v==='killspare'?'aria-current="page"':''}>Kill or spare</a>`:''}${S.cfg.approach?`<a href="#approach" ${v==='approach'?'aria-current="page"':''}>${esc(S.cfg.approach.tab||'Best way per mission')}</a>`:''}</nav>`;
  const srcs=keys=>(keys||[]).map(k=>S.cfg.sources[k]).filter(Boolean).map(s=>`<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>`).join(', ');
  if(v==='killspare')return window.KillSpare.render(el,{game:GID,tabs,sub:S.meta.full,byId:S.byId,goMap});
  if(v==='approach'){const A=S.cfg.approach;const ms=S.items.filter(i=>i.cat===A.cat&&i.approach).sort((a,b)=>a.order-b.order);let ch='';
    el.innerHTML=`<div class="page guide">${tabs}<span class="gsub">${esc(S.meta.full)}</span><h1>${esc(A.title)}</h1><p class="lede">${esc(A.lede)}</p>
     ${ms.map(m=>{const h=m.chapter&&m.chapter!==ch?`<h2 style="margin-top:26px">${esc(m.chapter)}</h2>`:'';ch=m.chapter;return h+`<article class="mission-card ml-card"><div class="ml-cardtick">${ML.tick(m.id,S.found.has(m.id),m.cat,m.name)}</div><h3>${m.order!=null?esc(m.num||m.order)+'. ':''}${esc(m.name)}</h3><div class="meta">${esc([m.who,m.area,m.giver&&'from '+m.giver].filter(Boolean).join(' · '))}</div>${m.desc?`<p style="margin:0">${esc(m.desc)}</p>`:''}<p style="margin:6px 0 0"><b>Approach:</b> ${esc(m.approach)}</p>${m.choices?`<div class="choice"><b>Choice:</b> ${esc(m.choices)}</div>`:''}</article>`}).join('')}
     <p class="disclaimer">Tips are ours. Mission facts from: ${srcs(A.src)}.</p></div>`;
    el.querySelector('.guide').onclick=e=>{const t=e.target.closest('[data-tick]');if(t){setDone(t.dataset.tick,!S.found.has(t.dataset.tick));syncTicks(t.dataset.tick)}};return}
  const g=gs.find(x=>'g-'+x.id===v);
  const blk=b=>`<section><h2>${esc(b.h)}</h2>${b.p?`<p>${esc(b.p)}</p>`:''}${b.list?`<ul>${b.list.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:''}${b.steps?`<ol>${b.steps.map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`:''}${b.table?tbl(b.table):''}</section>`;
  el.innerHTML=`<div class="page guide">${tabs}<span class="gsub">${esc(S.meta.full)}</span><h1>${esc(g.title)}</h1><p class="lede">${esc(g.intro)}</p>${g.blocks.map(blk).join('')}
   <p class="disclaimer">Written in our own words${g.src&&g.src.length?' from: '+srcs(g.src):''}.</p></div>`;
}
$('#filterbtn').onclick=()=>toggleDrawer();
$('#centerbtn').onclick=()=>{closeDetail();S.mode==='2d'?S.m2.whole():S.m3.whole()};
$$('#mode button').forEach(b=>b.onclick=()=>setMode(b.dataset.mode));
$$('#mstyle button').forEach(b=>b.onclick=()=>setStyle(b.dataset.s));
$('#theme').onclick=()=>setTheme(root.dataset.theme==='dark'?'light':'dark');
$('#menubtn').onclick=()=>root.classList.toggle('menu-open');
{const q=$('#q');let t;q.addEventListener('input',()=>{clearTimeout(t);t=setTimeout(()=>search(q.value),90)});
 q.addEventListener('keydown',e=>{if(e.key==='Enter'){const b=$('#results button');b&&b.click()}});
 document.addEventListener('pointerdown',e=>{if(!e.target.closest('.search'))$('#results').innerHTML=''});}
boot().catch(e=>{console.error(e);$('#loading').textContent='Could not load the map data. If you opened game.html straight from disk, run a local server (see README).'});
// hook for the Ask chat (js/chat.js): fly to a pin or open its card
window.DeeziMap={go:goMap,open:openDetail,has:id=>!!S.byId[id]};
