// Game switcher: a button in the header that opens a panel of every GTA and Red Dead game.
(function(){
  const cur=document.documentElement.dataset.game||'gta6';
  const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const hrefFor=g=>g.href||('game.html?g='+g.id);
  function build(list){
    const top=document.querySelector('.top');const logo=top&&top.querySelector('.logo');if(!logo)return;
    const me=list.find(g=>g.id===cur)||list[0];
    const btn=document.createElement('button');btn.className='gamebtn';btn.id='gamebtn';btn.setAttribute('aria-expanded','false');btn.setAttribute('aria-controls','gamepanel');
    btn.innerHTML=`<span class="gk">${me.series==='rdr'?'Red Dead':'GTA'}</span><b>${esc(me.title)}</b><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>`;
    btn.setAttribute('aria-label','Switch game, now '+me.full);
    logo.after(btn);
    const pan=document.createElement('div');pan.className='gamepanel';pan.id='gamepanel';pan.hidden=true;pan.setAttribute('role','dialog');pan.setAttribute('aria-label','Pick a game');
    const grp=(s,t)=>`<h3>${t}</h3><div class="ggrid">${list.filter(g=>g.series===s).map(g=>{const ready=g.status==='ready';
      return `<a class="gcard ${g.id===cur?'on':''} ${ready?'':'soon'}" ${ready?`href="${esc(hrefFor(g))}"`:'aria-disabled="true"'} data-g="${g.id}">
        <span class="gy">${g.year}</span><b>${esc(g.title)}</b><small>${esc(g.mode)} · ${esc(g.place)}</small><span class="gs">${g.id===cur?'You are here':ready?'Open map':'Coming next'}</span></a>`}).join('')}</div>`;
    pan.innerHTML=`<div class="gphead"><b>Pick a game</b><button class="exp" id="gpclose" aria-label="Close">✕</button></div>${grp('gta','Grand Theft Auto')}${grp('rdr','Red Dead')}
      <p class="note">Every map except GTA 6 is our own drawing of the game world, so shapes and pin spots are approximate. Games marked Coming next are being added one by one.</p>`;
    document.body.appendChild(pan);
    const open=on=>{pan.hidden=!on;btn.setAttribute('aria-expanded',on);if(on)(pan.querySelector('.gcard.on')||pan.querySelector('a[href]')).focus()};
    btn.onclick=()=>open(pan.hidden);pan.querySelector('#gpclose').onclick=()=>open(false);
    pan.addEventListener('click',e=>{const a=e.target.closest('.gcard.soon');if(a)e.preventDefault()});
    document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!pan.hidden){open(false);btn.focus()}});
    document.addEventListener('pointerdown',e=>{if(!pan.hidden&&!e.target.closest('#gamepanel,#gamebtn'))open(false)});
  }
  fetch('games/games.json').then(r=>r.json()).then(d=>build(d.games)).catch(e=>console.warn('switcher',e));
})();
