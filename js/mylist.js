// Deezi GTA Secret Mapz: "My list", the player's own checklist. Every pin, mission, vehicle, collectible and secret
// can be ticked off (done, found or got it). Ticks are saved on this device only (localStorage), one list per game,
// with a backup file to move them to another phone or computer.
// Used by app.js (GTA 6) and game.js (every other game):
//   MyList.word(cat)          -> {on:'Done', off:'Mark done', head:'Done'} wording for that kind of thing
//   MyList.tick(id,on,cat,nm) -> html for a round tick button (data-tick=id)
//   MyList.stamp(gid,id,on)   -> remembers when something was ticked (for "Recently ticked")
//   MyList.render(el,o)       -> the My list page
//   MyList.badge(n)           -> updates the count on the header button
(function(){
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ico=(n,s)=>window.LeonidaIcon?window.LeonidaIcon(n,s):'';
const key=gid=>gid==='gta6'?'la:found':'la:'+gid+':found';
const atKey=gid=>'la:'+gid+':foundAt';
const get=(k,d)=>{try{const v=localStorage.getItem(k);return v==null?d:JSON.parse(v)}catch(e){return d}};
const put=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};

const DONE=/^(missions|side|activities|robberies|heists|rampages|bounty|roles|business|cayo|hideouts|legendary|story)$/;
const GOT=/^(vehicles|weapons|models)$/;
function word(cat){
  if(GOT.test(cat))return {on:'Got it',off:'Mark got it',head:'Got it',verb:'got'};
  if(DONE.test(cat))return {on:'Done',off:'Mark done',head:'Done',verb:'done'};
  return {on:'Found',off:'Mark found',head:'Found',verb:'found'};
}
function tick(id,on,cat,name){
  const w=word(cat);
  return `<button class="ml-tick" type="button" data-tick="${esc(id)}" aria-pressed="${!!on}" aria-label="${esc(on?w.on+': '+name+'. Press to untick':w.off+': '+name)}" title="${esc(on?w.on+' (press to untick)':w.off)}">${ico('check',16)}</button>`;
}
function stamp(gid,id,on){const m=get(atKey(gid),{});if(on)m[id]=Date.now();else delete m[id];put(atKey(gid),m)}
function badge(n){
  const b=document.getElementById('mlbtn');if(!b)return;
  const s=b.querySelector('.ml-n');s.textContent=n>999?Math.round(n/100)/10+'k':n;s.hidden=!n;
  b.setAttribute('aria-label','My list'+(n?', '+n+' ticked':''));
}
// header button next to the theme switch
function headerButton(){
  if(document.getElementById('mlbtn'))return;
  const th=document.getElementById('theme');if(!th)return;
  const a=document.createElement('a');a.id='mlbtn';a.className='tbtn mlbtn';a.href='#mylist';a.title='My list: what you have done and what is left';
  a.innerHTML=`${ico('check',18)}<span class="ml-lbl">My list</span><span class="ml-n" hidden></span>`;
  th.before(a);
}
headerButton();

// ---------- backup file: every game's ticks in one JSON file
function backup(){
  const out={app:'Deezi GTA Secret Mapz',kind:'my-list',saved:new Date().toISOString(),lists:{}};
  for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k==='la:found'||/^la:[a-z0-9]+:found(At)?$/.test(k))out.lists[k]=get(k,null)}
  const blob=new Blob([JSON.stringify(out,null,1)],{type:'application/json'});
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='my-gta-list-'+new Date().toISOString().slice(0,10)+'.json';
  document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500);
}
function restore(file,done){
  const r=new FileReader();
  r.onload=()=>{let d;try{d=JSON.parse(r.result)}catch(e){return done('That file is not a My list backup.')}
    if(!d||d.kind!=='my-list'||typeof d.lists!=='object')return done('That file is not a My list backup.');
    let n=0;
    Object.entries(d.lists).forEach(([k,v])=>{
      if(k==='la:found'||/^la:[a-z0-9]+:found$/.test(k)){if(!Array.isArray(v))return;const cur=new Set(get(k,[]));v.forEach(id=>{if(typeof id==='string'&&!cur.has(id)){cur.add(id);n++}});put(k,[...cur])}
      else if(/^la:[a-z0-9]+:foundAt$/.test(k)&&v&&typeof v==='object'){const cur=get(k,{});Object.entries(v).forEach(([id,t])=>{if(typeof t==='number'&&!cur[id])cur[id]=t});put(k,cur)}
    });
    done(null,n)};
  r.onerror=()=>done('The file could not be read.');
  r.readAsText(file);
}

// ---------- the page
// o: {gid, title, cats, items, found:Set, toggle(id,on), open(id), goMap(id), models:Promise<[cat,items]>|null}
const UI={};
function render(el,o){
  const st=UI[o.gid]||(UI[o.gid]={cat:'',sub:'',show:'left',q:'',limit:200});
  const cats=o.cats.filter(c=>o.items.some(i=>i.cat===c.id));
  const items=o.items;
  const byCat={};items.forEach(i=>(byCat[i.cat]=byCat[i.cat]||[]).push(i));
  if(st.models)byCat.models=st.models[1];
  const isOn=id=>o.found.has(id);
  const catOf=i=>o.cats.find(x=>x.id===i.cat)||(i.cat==='models'&&st.models?st.models[0]:{});
  const pct=(a,b)=>b?Math.round(a/b*1000)/10:0;
  const subName=(c,i)=>{if(i.cat==='collectibles'&&i.set)return i.set;const s=(c.subs||[]).find(x=>x.id===i.sub);return s?s.label:(i.sub||'')};
  const card=c=>{const L=byCat[c.id]||[],d=L.filter(i=>isOn(i.id)).length,w=word(c.id);
    return `<button class="ml-cat${st.cat===c.id?' on':''}" data-cat="${esc(c.id)}" style="--c:${esc(c.color||'#ff2e88')}" aria-pressed="${st.cat===c.id}">
      <span class="ml-ch"><span class="ic">${ico(c.glyph||'pin',16)}</span><b>${esc(c.label)}</b></span>
      <span class="ml-cn"><b>${d.toLocaleString()}</b> / ${L.length.toLocaleString()} ${w.verb}</span>
      <span class="ml-bar"><i style="width:${pct(d,L.length)}%"></i></span>
      <span class="ml-left">${d===L.length&&L.length?'All '+w.verb+'!':(L.length-d).toLocaleString()+' left'}</span></button>`};
  const summary=()=>{
    const tot=items.length,dn=items.filter(i=>isOn(i.id)).length;
    const at=get(atKey(o.gid),{});
    const pool=items.concat(st.models?st.models[1]:[]);
    const recent=pool.filter(i=>isOn(i.id)&&at[i.id]).sort((a,b)=>at[b.id]-at[a.id]).slice(0,8);
    const ms=(byCat.missions||[]).filter(i=>i.order!=null).sort((a,b)=>(a.seq??a.order)-(b.seq??b.order));
    // next = first unticked mission after the furthest one ticked (players go in order), else the first unticked
    let last=-1;ms.forEach((m,k)=>{if(isOn(m.id))last=k});
    const next=ms.slice(last+1).find(i=>!isOn(i.id))||ms.find(i=>!isOn(i.id));
    const catLabel=i=>i.cat==='models'&&st.models?st.models[0].label:(o.cats.find(c=>c.id===i.cat)||{}).label||'';
    return `<div class="ml-top">
      <div class="ml-big"><b>${dn.toLocaleString()}</b><span>of ${tot.toLocaleString()} map items ticked off · ${pct(dn,tot)}%</span><div class="ml-bar big"><i style="width:${pct(dn,tot)}%"></i></div></div>
      ${next?`<div class="ml-next"><span class="ml-k">Next story mission</span><button class="ml-link" data-open="${esc(next.id)}">${esc(next.order!=null?'#'+next.order+' ':'')}${esc(next.name)}</button><small>${esc(next.area||'')}${next.chapter?' · '+esc(next.chapter):''}</small>
        <div class="ml-row">${tick(next.id,false,'missions',next.name)}<span class="sub-t">Tick it when it's done</span><button class="btn" data-pin="${esc(next.id)}">${ico('pin',14)} Map</button></div></div>`:ms.length?`<div class="ml-next"><span class="ml-k">Story</span><b>Every story mission ticked off</b></div>`:''}
    </div>
    ${recent.length?`<h2>Recently ticked</h2><ul class="ml-recent">${recent.map(i=>`<li>${tick(i.id,true,i.cat,i.name)}${i.cat==='models'?`<b>${esc(i.name)}</b>`:`<button class="ml-link" data-open="${esc(i.id)}">${esc(i.name)}</button>`}<small>${esc(catLabel(i))}</small></li>`).join('')}</ul>`:''}
    <h2>Progress by category</h2><p class="sub-t" style="margin:-4px 0 10px">Press a category to list just that one below.</p>
    <div class="ml-grid">${cats.map(card).join('')}${st.models?card(st.models[0]):''}</div>`;
  };
  el.innerHTML=`<div class="page mylist">
    <span class="gsub">${esc(o.title)}</span><h1>My list</h1>
    <p class="lede">Tick things off as you finish or find them, here, on any list page, or on a pin's card on the map. Your list is saved on this device only, nobody else sees it. Use the backup below to move it to another phone or computer.</p>
    <div id="mlsum">${summary()}</div>
    <h2 id="ml-listh">Checklist</h2>
    <div class="toolbar ml-tools">
      <div class="seg ml-show" role="group" aria-label="Show">${[['left','Left to do'],['done','Ticked'],['all','Everything']].map(([k,l])=>`<button data-show="${k}" aria-pressed="${st.show===k}">${l}</button>`).join('')}</div>
      <select id="mlc" aria-label="Category"><option value="">All categories</option>${cats.map(c=>`<option value="${esc(c.id)}" ${st.cat===c.id?'selected':''}>${esc(c.label)}</option>`).join('')}<option value="models" ${st.cat==='models'?'selected':''} hidden>Vehicle models</option></select>
      <select id="mls" aria-label="Type"></select>
      <input id="mlq" type="search" placeholder="Find by name or area" value="${esc(st.q)}" aria-label="Find in my list">
      <span class="disclaimer" id="mlcount"></span>
    </div>
    <ul class="ml-list" id="mll"></ul>
    <p id="mlmore"></p>
    <h2>Other games</h2><div class="ml-games" id="mlg"><p class="sub-t">Loading…</p></div>
    <h2>Backup</h2>
    <p class="sub-t" style="margin:-4px 0 10px">Your ticks live in this browser. Clearing site data or switching phones loses them, so save a backup now and then. Loading a backup adds its ticks to what you already have.</p>
    <div class="actions ml-back"><button class="btn primary" id="mlsave">Save backup file</button><label class="btn" for="mlload">Load backup file</label><input type="file" id="mlload" accept=".json,application/json" hidden>
      <button class="btn danger" id="mlclear">Clear ${esc(o.title)} list</button></div>
    <p class="disclaimer" id="mlmsg" role="status"></p>
  </div>`;
  let all=st.models?items.concat(st.models[1]):items;
  const listOf=()=>st.cat?(byCat[st.cat]||[]):all;
  const fillSubs=()=>{const sel=el.querySelector('#mls');if(!st.cat){sel.hidden=true;sel.innerHTML='';return}
    const c=o.cats.find(x=>x.id===st.cat)||(st.models&&st.models[0])||{};const L=byCat[st.cat]||[];
    const names=[...new Set(L.map(i=>subName(c,i)).filter(Boolean))];
    sel.hidden=names.length<2;sel.innerHTML=`<option value="">All types</option>`+names.map(n=>`<option ${st.sub===n?'selected':''}>${esc(n)}</option>`).join('')};
  const draw=()=>{
    const q=st.q.toLowerCase();
    const rows=listOf().filter(i=>{const on=isOn(i.id);if(st.show==='left'&&on)return false;if(st.show==='done'&&!on)return false;
      const c=catOf(i);if(st.sub&&subName(c,i)!==st.sub)return false;
      return !q||(i.name+' '+(i.area||'')+' '+subName(c,i)).toLowerCase().includes(q)});
    el.querySelector('#mlcount').textContent=rows.length.toLocaleString()+' shown';
    const ul=el.querySelector('#mll');
    if(!rows.length){ul.innerHTML=`<li class="ml-empty">${st.show==='done'?'Nothing ticked here yet. Press the tick next to anything you finish or find.':st.show==='left'?'Nothing left here. Nice work!':'Nothing matches.'}</li>`;el.querySelector('#mlmore').innerHTML='';return}
    ul.innerHTML=rows.slice(0,st.limit).map(i=>{const c=catOf(i);const on=isOn(i.id);
      return `<li class="${on?'on':''}" style="--c:${esc(c.color||'#ff2e88')}">${tick(i.id,on,i.cat,i.name)}
        <div class="ml-txt">${i.cat==='models'?`<b>${esc(i.name)}</b>`:`<button class="ml-link" data-open="${esc(i.id)}">${i.order!=null&&i.cat==='missions'?'#'+esc(i.order)+' ':''}${esc(i.name)}</button>`}
        <small>${esc(st.cat?subName(c,i):c.label||'')}${i.area?' · '+esc(i.area):''}</small></div>
        ${i.cat!=='models'&&i.x!=null?`<button class="ml-pin" data-pin="${esc(i.id)}" aria-label="Show ${esc(i.name)} on the map">${ico('pin',15)}</button>`:''}</li>`}).join('');
    el.querySelector('#mlmore').innerHTML=rows.length>st.limit?`<button class="btn" id="mlmorebtn">Show ${Math.min(200,rows.length-st.limit)} more (${(rows.length-st.limit).toLocaleString()} not shown)</button>`:'';
  };
  const page=el.querySelector('.mylist');
  fillSubs();draw();
  // vehicle models (GTA 6): a separate "car collection" checklist
  const optModels=()=>{if(!st.models)return;const opt=el.querySelector('#mlc option[value="models"]');opt.hidden=false;opt.textContent=st.models[0].label};
  optModels();
  if(o.models&&!st.models)o.models.then(([mc,mi])=>{if(!mi.length||!page.isConnected)return;st.models=[mc,mi];byCat.models=mi;all=items.concat(mi);
    el.querySelector('#mlsum').innerHTML=summary();
    const opt=el.querySelector('#mlc option[value="models"]');opt.hidden=false;opt.textContent=mc.label;if(st.cat==='models'){fillSubs();draw()}}).catch(()=>{});
  // other games
  fetch('games/games.json').then(r=>r.json()).then(d=>{
    const box=el.querySelector('#mlg');if(!box)return;
    const gs=d.games.filter(g=>g.status==='ready');
    box.innerHTML=`<div class="ml-ggrid">${gs.map(g=>{const n=get(key(g.id),[]).length;const href=g.href||('game.html?g='+g.id);
      return `<a class="ml-g${g.id===o.gid?' here':''}" href="${esc(href)}#mylist"><b>${esc(g.title)}</b><span>${n?n.toLocaleString()+' ticked':'Not started'}</span>${g.id===o.gid?'<i>You are here</i>':''}</a>`}).join('')}</div>`;
  }).catch(()=>{const box=el.querySelector('#mlg');if(box)box.innerHTML=''});
  // events
  page.addEventListener('click',e=>{
    const t=e.target.closest('[data-tick]');if(t){const id=t.dataset.tick,on=!isOn(id);o.toggle(id,on);
      const it=all.find(i=>i.id===id)||{cat:'',name:''};
      page.querySelectorAll('[data-tick="'+CSS.escape(id)+'"]').forEach(b=>{const tmp=document.createElement('div');tmp.innerHTML=tick(id,on,it.cat,it.name);const nb=tmp.firstElementChild;b.replaceWith(nb);const li=nb.closest('#mll li');li&&li.classList.toggle('on',on)});
      el.querySelector('#mlsum').innerHTML=summary();return}
    const c=e.target.closest('.ml-cat');if(c){st.cat=st.cat===c.dataset.cat?'':c.dataset.cat;st.sub='';st.limit=200;
      el.querySelectorAll('.ml-cat').forEach(b=>{const on=b.dataset.cat===st.cat;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
      el.querySelector('#mlc').value=st.cat;fillSubs();draw();if(st.cat)el.querySelector('#ml-listh').scrollIntoView({behavior:'smooth',block:'start'});return}
    const s=e.target.closest('[data-show]');if(s){st.show=s.dataset.show;st.limit=200;el.querySelectorAll('[data-show]').forEach(b=>b.setAttribute('aria-pressed',b===s));draw();return}
    const p=e.target.closest('[data-pin]');if(p){o.goMap(p.dataset.pin);return}
    const op=e.target.closest('[data-open]');if(op){o.open(op.dataset.open);return}
    if(e.target.id==='mlmorebtn'){st.limit+=200;draw();return}
  });
  el.querySelector('#mlc').onchange=e=>{st.cat=e.target.value;st.sub='';st.limit=200;el.querySelectorAll('.ml-cat').forEach(b=>{const on=b.dataset.cat===st.cat;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});fillSubs();draw()};
  el.querySelector('#mls').onchange=e=>{st.sub=e.target.value;st.limit=200;draw()};
  el.querySelector('#mlq').oninput=e=>{st.q=e.target.value;st.limit=200;draw()};
  el.querySelector('#mlsave').onclick=backup;
  const msg=t=>{const m=el.querySelector('#mlmsg');if(m)m.textContent=t};
  el.querySelector('#mlload').onchange=e=>{const f=e.target.files[0];if(!f)return;restore(f,(err,n)=>{if(err)return msg(err);
    o.reload&&o.reload();render(el,o);msg(n?n.toLocaleString()+' ticks added from the backup.':'The backup had nothing new to add.')})};
  el.querySelector('#mlclear').onclick=()=>{if(!confirm('Untick everything on your '+o.title+' list? Save a backup first if you might want it back.'))return;
    o.clear&&o.clear();render(el,o);msg('Your '+o.title+' list is cleared.')};
}
window.MyList={word,tick,stamp,badge,render,key,headerButton};
})();
