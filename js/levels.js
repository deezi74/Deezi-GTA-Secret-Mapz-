// Hearts, criminal profile and fastest-way guide (data/guides.json entry "levels").
// Draws each block by its "kind": part (section banner), ladder (one card per level), fast (numbered speed steps),
// split (two columns), icons (icon rows), warn (callout), table; anything else as a plain guide block.
(function(){
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function render(el,o){
  // o: {tabs, guide, sources, byId, goMap(id)}
  const g=o.guide,src=o.sources||{};
  const cite=b=>b.src&&b.src.length?`<p class="lv-src">From ${b.src.filter(k=>src[k]).map(k=>`<a href="${esc(src[k].url)}" target="_blank" rel="noopener">${esc(src[k].title.split(':')[0])}</a>`).join(', ')}</p>`:'';
  const pins=b=>(b.pins||[]).filter(([id])=>o.byId[id]).map(([id,l])=>`<button class="btn lv-pin" data-pin="${esc(id)}" type="button">📍 ${esc(l)} on the map</button>`).join('');
  const parts=g.blocks.filter(b=>b.kind==='part'&&b.anchor);
  const jump=`<nav class="lv-jump" aria-label="On this page">${parts.map(b=>`<a href="#levels" data-to="${esc(b.anchor)}">${esc(b.h)}</a>`).join('')}</nav>`;
  const draw={
    part:b=>`<header class="lv-part" id="lv-${esc(b.anchor||'x')}"><h2>${esc(b.h)}</h2>${b.p?`<p>${esc(b.p)}</p>`:''}</header>`,
    ladder:b=>{const h=b.table.head;return `<section class="lv-block"><h3>${esc(b.h)}</h3><div class="lv-ladder">${b.table.rows.map((r,i)=>`<article class="lv-step lv-${esc((b.tones||[])[i]||'')}">${b.hearts&&window.Hearts?`<div class="lv-icon lv-heart">${window.Hearts.svg(b.hearts[i],r[1])}</div>`:`<div class="lv-icon" aria-hidden="true">${esc(r[0])}</div>`}<div class="lv-body"><h4>${esc(r[1])}</h4>${b.hearts?`<p class="lv-iccap">${esc(r[0])}</p>`:''}${r.slice(2).map((x,j)=>`<p><b>${esc(h[j+2])}:</b> ${esc(x)}</p>`).join('')}</div></article>`).join('')}</div>${cite(b)}</section>`},
    fast:b=>`<section class="lv-block lv-fast"><h3>${esc(b.h)}</h3><ol>${b.steps.map((s,i)=>`<li>${b.time&&b.time[i]?`<span class="lv-time">${esc(b.time[i])}</span>`:''}${esc(s)}</li>`).join('')}</ol>${pins(b)?`<div class="lv-pins">${pins(b)}</div>`:''}${cite(b)}</section>`,
    split:b=>`<section class="lv-block"><h3>${esc(b.h)}</h3><div class="lv-split">${b.cols.map((c,i)=>`<div class="lv-col ${i?'lv-bad':'lv-good'}"><h4>${esc(c.h)}</h4><ul>${c.list.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`).join('')}</div>${cite(b)}</section>`,
    icons:b=>`<section class="lv-block"><h3>${esc(b.h)}</h3><div class="lv-icons">${b.table.rows.map(r=>{const k=String(r[0]),sp=k.indexOf(' '),ic=sp<0?k:k.slice(0,sp),lb=sp<0?'':k.slice(sp+1);return `<div class="lv-irow"><span class="lv-ic">${ic.startsWith('heart:')&&window.Hearts?window.Hearts.svg(ic.slice(6),lb):`<span aria-hidden="true">${esc(ic)}</span>`}</span><span>${lb?`<b>${esc(lb)}:</b> `:''}${esc(r[1])}</span></div>`}).join('')}</div>${b.note?`<p class="lv-note">${esc(b.note)}</p>`:''}${cite(b)}</section>`,
    warn:b=>`<section class="lv-warn"><h3>${esc(b.h)}</h3><p>${esc(b.p)}</p>${cite(b)}</section>`,
    table:b=>`<section class="lv-block"><h3>${esc(b.h)}</h3><div class="tablewrap"><table><thead><tr>${b.table.head.map(x=>`<th>${esc(x)}</th>`).join('')}</tr></thead><tbody>${b.table.rows.map(r=>`<tr style="cursor:default">${r.map((x,i)=>`<td>${i?esc(x):'<b>'+esc(x)+'</b>'}</td>`).join('')}</tr>`).join('')}</tbody></table></div>${pins(b)?`<div class="lv-pins">${pins(b)}</div>`:''}${cite(b)}</section>`,
    plain:b=>`<section class="lv-block"><h3>${esc(b.h)}</h3>${b.p?`<p>${esc(b.p)}</p>`:''}${b.list?`<ul>${b.list.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:''}${b.steps?`<ol>${b.steps.map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`:''}${cite(b)}</section>`
  };
  el.innerHTML=`<div class="page guide lv">${o.tabs}<h1>${esc(g.title)}</h1><p class="lede">${esc(g.intro)}</p>${jump}
   ${g.blocks.map(b=>(draw[b.kind]||draw.plain)(b)).join('')}
   <p class="disclaimer">Written in our own words from: ${g.src.filter(k=>src[k]).map(k=>`<a href="${esc(src[k].url)}" target="_blank" rel="noopener">${esc(src[k].title)}</a>`).join(', ')}. The hearts and badges on this page are our own stand-ins for the in-game icons. The game came out on November 19, 2026, so details may change as players find more.</p></div>`;
  el.querySelector('.lv-jump').onclick=e=>{const a=e.target.closest('[data-to]');if(!a)return;e.preventDefault();const t=el.querySelector('#lv-'+a.dataset.to);t&&t.scrollIntoView({behavior:'smooth',block:'start'})};
  el.querySelectorAll('.lv-pin').forEach(b=>b.onclick=()=>o.goMap(b.dataset.pin));
}
window.Levels={render};
})();
