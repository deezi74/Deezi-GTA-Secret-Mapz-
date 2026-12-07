// Deezi GTA Secret Mapz: "Story chapters" guide for GTA 6. Renders data/chapters.json: each chapter, what it covers,
// who you play, every main mission in order (linked to its map pin), and the last mission of each chapter highlighted.
// Used by app.js: window.Story.render(el, {tabs, byId, found, open(id), goMap(id), focus, toggle(id,on), tick}).
// Each mission has a My list tick (o.tick from js/mylist.js); ticking calls o.toggle.
(function(){
  const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  let DATA=null,LOADING=null;
  function load(){
    if(DATA)return Promise.resolve(DATA);
    if(!LOADING)LOADING=fetch('data/chapters.json').then(r=>{if(!r.ok)throw new Error('chapters '+r.status);return r.json()}).then(d=>(DATA=d)).catch(e=>{LOADING=null;throw e});
    return LOADING;
  }
  const KEY='la:storySpoilers';
  const getSp=()=>{try{return localStorage.getItem(KEY)==='1'}catch(e){return false}};
  const setSp=v=>{try{localStorage.setItem(KEY,v?'1':'0')}catch(e){}};
  const KIND_SHORT={story:'Story step',objective:'Objective',optional:'Optional',unclear:'Disputed'};
  const srcLinks=(ids,d)=>(ids||[]).map(k=>d.sources[k]).filter(Boolean).map(s=>`<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>`).join(', ');

  function mission(it,c,o,next){
    if(!it)return '';
    const done=o.found&&o.found.has(it.id);
    const meta=[it.who&&('Played as '+(it.who==='both'?'Jason and Lucia':it.who)),it.area].filter(Boolean).join(' · ');
    const fin=!!it.final;
    return `<li class="st-m${fin?' st-final':''}${done?' st-done':''}" id="st-${esc(it.id)}">
      <span class="st-n" aria-hidden="true">${it.chn}</span>
      <div class="st-body">
        ${fin?`<div class="st-flag">${next?'Last mission of Chapter '+c.n+' · leads to Chapter '+next.n:'Final mission of the story'}</div>`:''}
        <div class="st-row">${o.tick?o.tick(it.id,done,'missions',it.name):''}<button class="st-name" data-open="${esc(it.id)}">${esc(it.name)}</button>
          <span class="st-num">#${it.order} of 91</span></div>
        <div class="st-meta">${esc(meta)}${it.aka?` · also called ${esc(it.aka)}`:''}</div>
        ${it.pnr?`<div class="st-pnr"><b>Point of no return.</b> ${esc((t=>t.charAt(0).toUpperCase()+t.slice(1))(it.pnr.replace(/^[^:]*point of no return:\s*/i,'')))}</div>`:''}
        ${fin?`<div class="st-leads">${esc(it.leads||'')}</div>`:''}
        <p class="st-desc spoil">${esc(it.desc)}</p>
      </div>
      <button class="st-pin" data-pin="${esc(it.id)}" aria-label="Show ${esc(it.name)} on the map" title="Show on map">Map</button>
    </li>`;
  }
  function chapter(c,d,o,next){
    const ms=c.missions.map(id=>o.byId[id]);
    const done=ms.filter(m=>m&&o.found&&o.found.has(m.id)).length;
    const fin=o.byId[c.final];
    const ex=c.extras||[];
    return `<section class="st-ch" id="ch-${c.n}">
      <header class="st-head"><div class="st-k">Chapter ${c.n}</div><h2>${esc(c.title)}</h2>
        <div class="st-chips"><span>${ms.length} missions</span><span class="st-donec">${done} of ${ms.length} done</span><span>Ends with ${esc(fin?fin.name:'')}</span></div></header>
      <dl class="st-facts"><dt>Where</dt><dd>${esc(c.hub)}</dd><dt>Played as</dt><dd>${esc(c.who)}</dd></dl>
      <details class="st-sum"${o.sp?' open':''}><summary>What happens in this chapter <em>(spoilers)</em></summary><p>${esc(c.summary)}</p></details>
      <ol class="st-list">${ms.map(m=>mission(m,c,o,next)).join('')}</ol>
      <div class="st-note st-pnrbox"><b>Point of no return:</b> ${esc(c.pnr)}</div>
      ${c.missable?`<div class="st-note"><b>Missable:</b> ${esc(c.missable)}</div>`:''}
      ${ex.length?`<details class="st-more"><summary>Also on some guides' lists (${ex.length})</summary><p class="st-small">Not counted in the 91. Some guides number these story steps, objectives and optional jobs alongside the missions.</p>
        <ul class="st-ex">${ex.map(e=>`<li><span class="st-kind st-k-${esc(e.kind)}">${esc(KIND_SHORT[e.kind]||e.kind)}</span><div><b>${esc(e.name)}</b>${e.after?` <span class="st-small">after ${esc(e.after)}</span>`:''}<div class="st-small">${esc(e.when)}</div></div>${e.id&&o.byId[e.id]?`<button class="st-pin" data-pin="${esc(e.id)}" aria-label="Show ${esc(e.name)} on the map">Map</button>`:''}</li>`).join('')}</ul></details>`:''}
      ${(c.disagree||[]).length?`<details class="st-more"><summary>Where guides disagree</summary><ul>${c.disagree.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></details>`:''}
      <p class="st-src">From: ${srcLinks(c.src,d)}</p>
    </section>`;
  }
  function render(el,o){
    el.innerHTML=`<div class="page guide">${o.tabs}<p class="lede">Loading the story chapters…</p></div>`;
    load().then(d=>{
      o.sp=getSp();
      const chs=d.chapters;
      el.innerHTML=`<div class="page guide story${o.sp?' sp-on':''}">${o.tabs}<h1>Story chapters</h1><p class="lede">${esc(d.intro)}</p>
        <nav class="st-jump" aria-label="Chapters">${chs.map(c=>`<a href="#story" data-ch="${c.n}"><b>${c.n}</b><span>${esc(c.title)}</span><i>${c.missions.length}</i></a>`).join('')}</nav>
        <label class="st-toggle"><input type="checkbox" id="stsp" ${o.sp?'checked':''}> Show what happens in each chapter and mission (spoilers)</label>
        <p class="st-key"><span class="st-swatch"></span> Highlighted = the last mission of the chapter. Finishing it starts the next chapter straight away, so save before it.</p>
        ${chs.map((c,i)=>chapter(c,d,o,chs[i+1])).join('')}
        <p class="disclaimer">${esc(d.countNote)}</p>
        <p class="disclaimer">Written in our own words from the guides linked under each chapter, checked ${esc(d.updated)}. Mission start spots on the map are approximate unless the mission's card says Exact spot.</p></div>`;
      const page=el.querySelector('.story');
      el.querySelector('#stsp').onchange=e=>{const on=e.target.checked;setSp(on);page.classList.toggle('sp-on',on);el.querySelectorAll('.st-sum').forEach(x=>x.open=on)};
      page.onclick=ev=>{
        const j=ev.target.closest('[data-ch]');if(j){ev.preventDefault();const t=el.querySelector('#ch-'+j.dataset.ch);t&&t.scrollIntoView({block:'start',behavior:'smooth'});return}
        const t=ev.target.closest('[data-tick]');if(t&&o.toggle){const id=t.dataset.tick,on=!o.found.has(id);o.toggle(id,on);
          const it=o.byId[id];const w=document.createElement('div');w.innerHTML=o.tick(id,on,'missions',it?it.name:'');t.replaceWith(w.firstElementChild);
          const li=el.querySelector('#st-'+CSS.escape(id));if(li)li.classList.toggle('st-done',on);
          const ch=li&&li.closest('.st-ch');if(ch){const n=ch.querySelectorAll('.st-m').length,d=ch.querySelectorAll('.st-m.st-done').length;const c=ch.querySelector('.st-donec');if(c)c.textContent=d+' of '+n+' done'}return}
        const p=ev.target.closest('[data-pin]');if(p){o.goMap(p.dataset.pin);return}
        const b=ev.target.closest('[data-open]');if(b)o.open(b.dataset.open);
      };
      if(o.focus){const t=el.querySelector('#'+CSS.escape(o.focus));t&&t.scrollIntoView({block:'center'})}
    }).catch(()=>{el.innerHTML=`<div class="page guide">${o.tabs}<h1>Story chapters</h1><p class="lede">Could not load the story chapters.</p></div>`});
  }
  window.Story={render,load};
})();
