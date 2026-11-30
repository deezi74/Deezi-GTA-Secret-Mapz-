// Deezi GTA Secret Mapz: "Kill or spare" guide. Renders every life-or-death story choice for one game
// from data/killspare.json, with what each option leads to and a link to the mission pin.
// Used by app.js (GTA 6) and game.js (every other game): window.KillSpare.render(el, opts).
(function(){
  const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  let DATA=null,LOADING=null;
  function load(){
    if(DATA)return Promise.resolve(DATA);
    if(!LOADING)LOADING=fetch('data/killspare.json').then(r=>{if(!r.ok)throw new Error('killspare '+r.status);return r.json()}).then(d=>(DATA=d)).catch(e=>{LOADING=null;throw e});
    return LOADING;
  }
  const kind=p=>{const s=p.toLowerCase();
    if(/^(kill|shoot|execute|let .* die|leave .* to die|hang|drown|feed)/.test(s))return 'kill';
    if(/^(spare|let .* (go|live)|save|free|release|help|forgive|pay|cover)/.test(s))return 'spare';return 'other'};
  function card(e,byId,game){
    const pin=e.pin&&byId[e.pin]?e.pin:null;
    const meta=[e.mission&&('Mission: '+e.mission),e.chapter,e.as&&('as '+e.as),e.where].filter(Boolean).join(' · ');
    const opts=(e.options||[]).map(o=>`<div class="ks-opt ks-${kind(o.pick)}"><div class="ks-pick">${esc(o.pick)}</div>
      ${o.now?`<p><b>Right away:</b> ${esc(o.now)}</p>`:''}${o.later?`<p><b>Later on:</b> ${esc(o.later)}</p>`:''}</div>`).join('');
    const srcs=(e.src||[]).map(k=>DATA.sources[k]).filter(Boolean).map(s=>`<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>`).join(', ');
    return `<article class="ks-card" id="ks-${esc(e.id)}" data-q="${esc((e.who+' '+(e.mission||'')+' '+(e.where||'')+' '+(e.tags||[]).join(' ')).toLowerCase())}">
      <div class="ks-head"><h3>${esc(e.who)}</h3>${e.scope?`<span class="ks-scope">${esc(e.scope)}</span>`:''}</div>
      ${meta?`<div class="meta">${esc(meta)}</div>`:''}
      ${e.setup?`<p class="ks-setup">${esc(e.setup)}</p>`:''}
      <div class="ks-opts">${opts}</div>
      ${e.tip?`<div class="ks-tip"><b>Our pick:</b> ${esc(e.tip)}</div>`:''}
      ${e.disagree?`<div class="ks-dis"><b>Guides disagree:</b> ${esc(e.disagree)}</div>`:''}
      <div class="ks-foot">${pin?`<button class="btn" data-pin="${esc(pin)}">Show mission on map</button>`:(e.pinNote?`<span class="disclaimer">${esc(e.pinNote)}</span>`:'')}${srcs?`<span class="ks-src">From: ${srcs}</span>`:''}</div>
    </article>`;
  }
  // opts: {game, tabs, sub (game full name or ''), byId, goMap(id)}
  function render(el,o){
    el.innerHTML=`<div class="page guide">${o.tabs}<p class="lede">Loading kill or spare choices…</p></div>`;
    load().then(d=>{
      const g=d.games[o.game];
      if(!g){el.innerHTML=`<div class="page guide">${o.tabs}<h1>Kill or spare</h1><p class="lede">No kill or spare choices listed for this game yet.</p></div>`;return}
      const items=g.items||[];
      el.innerHTML=`<div class="page guide ks">${o.tabs}${o.sub?`<span class="gsub">${esc(o.sub)}</span>`:''}<h1>Kill or spare</h1><p class="lede">${esc(g.intro)}</p>
        ${items.length>3?`<div class="toolbar"><input id="ksq" type="search" placeholder="Filter by name, mission or place" aria-label="Filter choices"><span class="disclaimer" id="ksn">${items.length} choices</span></div>`:''}
        <div id="kslist">${items.map(e=>card(e,o.byId,o.game)).join('')}</div>
        ${g.none?`<p class="disclaimer">${esc(g.none)}</p>`:''}
        <p class="disclaimer">Written in our own words from the guides linked on each card, checked ${esc(d.updated)}. Outcomes are listed only where a guide reports them.</p></div>`;
      const q=el.querySelector('#ksq');
      if(q)q.oninput=()=>{const s=q.value.trim().toLowerCase();let n=0;el.querySelectorAll('.ks-card').forEach(c=>{const on=!s||c.dataset.q.includes(s);c.hidden=!on;if(on)n++});el.querySelector('#ksn').textContent=n+' of '+items.length+' choices'};
      el.querySelector('#kslist').onclick=ev=>{const b=ev.target.closest('[data-pin]');if(b)o.goMap(b.dataset.pin)};
      if(o.focus){const t=el.querySelector('#ks-'+CSS.escape(o.focus));t&&t.scrollIntoView({block:'start'})}
    }).catch(()=>{el.innerHTML=`<div class="page guide">${o.tabs}<h1>Kill or spare</h1><p class="lede">Could not load the kill or spare list.</p></div>`});
  }
  // Which games have entries (for showing the tab); resolves to a Set of game ids.
  function games(){return load().then(d=>new Set(Object.keys(d.games).filter(k=>(d.games[k].items||[]).length))).catch(()=>new Set())}
  window.KillSpare={render,games,load};
})();
