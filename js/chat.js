// Ask chat: a small question box that answers from the site's own data (pins, missions, guides, sets).
// Free and private: everything runs in the visitor's browser, no account or key.
// Optional: a small AI model (WebLLM) that downloads to the visitor's device only after they switch it on.
(function(){
'use strict';
const D=document,root=D.documentElement;
const CUR=root.dataset.game||'gta6';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const LS={get(k,d){try{const v=localStorage.getItem('la:'+k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem('la:'+k,JSON.stringify(v))}catch(e){}}};
const SS={get(k,d){try{const v=sessionStorage.getItem('deezi:'+k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{sessionStorage.setItem('deezi:'+k,JSON.stringify(v))}catch(e){}},del(k){try{sessionStorage.removeItem('deezi:'+k)}catch(e){}}};
const WEBLLM_URL='https://cdn.jsdelivr.net/npm/@mlc-ai/web-llm@0.2.87/+esm';
const MODELS={f16:'Qwen2.5-0.5B-Instruct-q4f16_1-MLC',f32:'Qwen2.5-0.5B-Instruct-q4f32_1-MLC'};
const phone=()=>matchMedia('(max-width:860px)').matches,narrow=()=>matchMedia('(max-width:1099px)').matches;

// ---------- text helpers
const STOP=new Set('a an the of in on at to for from by with and or is are was were be been it its this that these those i me my we you your do does did can could would should will how what where which who whom whose why when there here get got find found show tell give list all any some about into near around inside game gta please pls thanks thank hey hi hello whats wheres hows im ive one ones need want know is s'.split(' '));
const SYN={cars:'car',vehicles:'car',vehicle:'car',bikes:'bike',motorcycle:'bike',motorbike:'bike',guns:'gun',weapons:'gun',weapon:'gun',heists:'heist',robbery:'heist',robberies:'heist',rob:'heist',quests:'quest',missions:'mission',sidequest:'side',sidequests:'side',collectables:'collectible',collectable:'collectible',collectibles:'collectible',secrets:'secret',eggs:'egg',easter:'egg',endings:'ending',choices:'choice',decisions:'choice',decision:'choice',landmarks:'landmark',buildings:'building',places:'place',safehouses:'safehouse',stores:'store',shops:'shop',cards:'card',packages:'package',strangers:'stranger',freaks:'freak',spaceship:'spaceship',rpg:'rocket',bazooka:'rocket',nade:'grenade',nades:'grenade',minigun:'minigun',ufos:'ufo',animals:'animal',legendaries:'legendary',boats:'boat',planes:'plane',helicopters:'helicopter',heli:'helicopter',chopper:'helicopter'};
function norm(s){return String(s||'').toLowerCase().normalize('NFKD').replace(/[̀-ͯ]/g,'').replace(/[’'`]/g,'').replace(/[^a-z0-9]+/g,' ').trim()}
function stem(w){if(SYN[w])return SYN[w];if(w.length>4&&w.endsWith('ies'))return w.slice(0,-3)+'y';if(w.length>4&&w.endsWith('es')&&/(ch|sh|x|ss)es$/.test(w))return w.slice(0,-2);if(w.length>3&&w.endsWith('s')&&!w.endsWith('ss')&&!w.endsWith('us'))return w.slice(0,-1);return w}
const toks=s=>norm(s).split(' ').filter(Boolean).map(stem);
const qtoks=s=>toks(s).filter(w=>!STOP.has(w));
function lev(a,b,max){if(Math.abs(a.length-b.length)>max)return max+1;let p=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const c=[i];let m=i;for(let j=1;j<=b.length;j++){c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));if(c[j]<m)m=c[j]}if(m>max)return max+1;p=c}return p[b.length]}
const cut=(s,n)=>{s=String(s||'');return s.length>n?s.slice(0,n).replace(/\s+\S*$/,'')+'…':s};

// ---------- game list and title detection
const GAME_ALIASES=[
 ['gta6',['gta 6','gta vi','gta six','gta6','grand theft auto 6','grand theft auto vi','leonida']],
 ['gtao',['gta online','gtao','gta 5 online','gta v online','online heist']],
 ['gtav',['gta 5','gta v','gta five','gta5','grand theft auto 5','grand theft auto v','los santos']],
 ['rdo',['red dead online','rdo','rdr online','rdr2 online','rdr 2 online']],
 ['rdr2',['rdr 2','rdr2','red dead 2','red dead redemption 2','red dead redemption ii']],
 ['rdrev',['red dead revolver','revolver']],
 ['rdr',['red dead redemption 1','rdr 1','rdr1','red dead 1','undead nightmare','red dead redemption']],
 ['gta4',['gta 4','gta iv','gta four','gta4','lost and damned','ballad of gay tony','tbogt','tlad']],
 ['gtasa',['san andreas','gta sa','gtasa','grove street']],
 ['gtavcs',['vice city stories','vcs']],
 ['gtalcs',['liberty city stories','lcs']],
 ['gtavc',['gta vice city','vice city game','gta vc','gtavc','tommy vercetti']],
 ['gtactw',['chinatown wars','ctw']],
 ['gta3',['gta 3','gta iii','gta three','gta3']],
 ['gtaa',['gta advance']],
 ['gta2',['gta 2','gta ii','gta2']],
 ['gta1',['gta 1','gta london','london 1969','london 1961','original gta','gta1']],
];
function detectGame(q){const n=' '+norm(q)+' ';for(const [id,al] of GAME_ALIASES)for(const a of al)if(n.includes(' '+a+' '))return {id,alias:a};return null}
const hrefFor=g=>g==='gta6'?'index.html':'game.html?g='+g;

// ---------- category words
const CAT_WORDS={
 missions:['mission','story','main','chapter','quest'],
 side:['side','stranger','freak','odd','job','sidequest'],
 collectibles:['collectible','card','package','hidden','scrap','part','set','token','egg','plant','dinosaur','bone','cigarette','dreamcatcher'],
 vehicles:['car','vehicle','bike','boat','plane','helicopter','ride','truck','jet'],
 weapons:['gun','rifle','pistol','shotgun','knife','smg','sniper','melee','bow','revolver','ammo','ammunation'],
 robberies:['heist','bank','vault','jewelry','score','loot','gang'],
 secrets:['secret','egg','ufo','ghost','mystery','alien','bigfoot','sasquatch','monster'],
 places:['safehouse','place','shop','store','hideout','camp','home','house'],
 activities:['activity','hobby','minigame','race','sport','fishing','hunting'],
 landmarks:['landmark','building','hotel','bar','club','restaurant','gas','station'],
};
function catFromTokens(ts,cats){
  const scores={};
  for(const c of cats){let s=0;const own=new Set([...toks(c.label),...toks(c.nav||''),...toks(c.id),...(CAT_WORDS[c.id]||[])]);
    for(const t of ts)if(own.has(t))s+=1;if(s)scores[c.id]=s}
  const best=Object.entries(scores).sort((a,b)=>b[1]-a[1])[0];return best?best[0]:null;
}

// ---------- knowledge base per game
const KB={};
async function j(u){const r=await fetch(u);if(!r.ok)throw new Error(u+' '+r.status);return r.json()}
function loadKB(g){return KB[g]||(KB[g]=buildKB(g).catch(e=>{delete KB[g];throw e}))}
async function buildKB(g){
  const kb={game:g,docs:[],cats:[],guides:[],tables:[],sets:[]};
  const games=(await j('games/games.json')).games;kb.meta=games.find(x=>x.id===g)||{id:g,title:g.toUpperCase(),full:g};kb.games=games;
  if(g==='gta6'){
    const [idx,guides,lm]=await Promise.all([j('data/index.json'),j('data/guides.json'),j('data/landmarks.json').catch(()=>null)]);
    kb.cats=idx.categories.map(c=>Object.assign({},c));kb.disclaimer=idx.disclaimer;
    const lists=await Promise.all(kb.cats.map(c=>j('data/'+c.id+'.json').catch(()=>[])));
    kb.items=lists.flat();
    if(lm){const F=lm.fields,col=k=>F.indexOf(k);
      const LMS={shops:'Shops',nightlife:'Bars and clubs',transport:'Transport and fuel',hotels:'Hotels',public:'Public buildings',leisure:'Leisure and sport',landmark:'Famous landmarks',nature:'Parks and nature',industry:'Industry and docks',homes:'Homes and estates',other:'Other buildings'};
      const rows=lm.rows.map(r=>({id:'lm-'+r[col('id')],cat:'landmarks',sub:r[col('sub')],name:r[col('name')],district:r[col('district')],city:r[col('city')],
        area:[r[col('district')],r[col('city')]].filter((v,i,a)=>v&&a.indexOf(v)===i).join(', ')||'Leonida',x:r[col('x')],y:r[col('y')],prec:'spot',realWorld:r[col('realWorld')]}));
      kb.cats.push({id:'landmarks',label:'Landmarks and buildings',color:'#5eead4',subs:lm.subs.map(s=>({id:s,label:LMS[s]||s}))});kb.items=kb.items.concat(rows)}
    kb.guides=guides.map(x=>Object.assign({href:'#'+x.id},x));
    kb.sets=(idx.collectibleSets||[]).map(s=>({name:s.name,count:s.count,what:s.what,reward:s.reward,how:s.howToFind,unlock:s.unlock}));
    if(idx.baseWeapons)kb.tables.push({h:'Base weapons',cat:'weapons',head:['Type','Weapons'],rows:Object.entries(idx.baseWeapons).map(([k,a])=>[k,a.join(', ')])});
    kb.approach={href:'#approach',cat:'missions'};
  }else{
    const [cfg,items]=await Promise.all([j('games/'+g+'/game.json'),j('games/'+g+'/items.json')]);
    kb.cats=cfg.categories.map(c=>Object.assign({},c));kb.items=items;kb.disclaimer=cfg.disclaimer;
    kb.guides=(cfg.guides||[]).map(x=>Object.assign({href:'#g-'+x.id},x));
    cfg.categories.forEach(c=>(c.tables||[]).forEach(t=>{const H=(t.head||[]).map(x=>String(x).toLowerCase()),ti=H.indexOf('total');
      if(ti>0){const col=re=>H.findIndex(x=>re.test(x));const ri=col(/reward/),wi=col(/where/),who=col(/^who/);
        t.rows.forEach(r=>{const n=parseInt(String(r[ti]).replace(/[^0-9]/g,''),10);kb.sets.push({name:r[0],count:isNaN(n)?null:n,what:who>0&&r[who]?'Who: '+r[who]:'',reward:ri>0?r[ri]:'',how:wi>0?r[wi]:'',cat:c.id})})}
      else kb.tables.push(Object.assign({cat:c.id},t))}));
    if(cfg.approach)kb.approach={href:'#approach',cat:cfg.approach.cat};
  }
  kb.catById={};kb.cats.forEach(c=>{kb.catById[c.id]=c;c.subById={};(c.subs||[]).forEach(s=>c.subById[s.id]=s);c.count=kb.items.filter(i=>i.cat===c.id).length});
  // documents
  const W=[['name',4],['anchor',2],['area',2],['district',1],['city',1],['questline',2],['set',2],['cardSet',1],['chapter',1],['who',1],['giver',2],['base',1],['realWorld',1],['spot',1],['how',1],['unlock',1],['reward',1],['desc',1],['gang',1],['loot',1],['choices',1],['kind',2]];
  for(const it of kb.items){const c=kb.catById[it.cat];if(!c||!it.name)continue;const sub=c.subById[it.sub];
    const bag=[];W.forEach(([k,w])=>{if(it[k]){const t=toks(it[k]);for(let i=0;i<w;i++)bag.push(...t)}});
    toks(c.label).forEach(t=>bag.push(t));if(sub)toks(sub.label).forEach(t=>bag.push(t,t));
    kb.docs.push({kind:'item',it,cat:it.cat,name:it.name,nn:norm(it.name),bag})}
  for(const gd of kb.guides)(gd.blocks||[]).forEach((b,bi)=>{const txt=blockText(b);const bag=[...toks(gd.title),...toks(gd.title),...toks(b.h),...toks(b.h),...toks(b.h),...toks(txt)];
    kb.docs.push({kind:'guide',g:gd,b,bi,name:b.h,nn:norm(b.h),bag})});
  for(const s of kb.sets){const bag=[...toks(s.name),...toks(s.name),...toks(s.name),...toks(s.what),...toks(s.how),'collectible','set'];kb.docs.push({kind:'set',s,cat:s.cat||'collectibles',name:s.name,nn:norm(s.name),bag})}
  for(const t of kb.tables){const bag=[...toks(t.h),...toks(t.h),...toks(t.p||''),...t.rows.flat().flatMap(x=>toks(x))];kb.docs.push({kind:'table',t,cat:t.cat,name:t.h,nn:norm(t.h),bag})}
  // BM25 stats and vocabulary
  kb.df={};let tot=0;for(const d of kb.docs){d.tf={};for(const t of d.bag)d.tf[t]=(d.tf[t]||0)+1;d.len=d.bag.length;tot+=d.len;for(const t in d.tf)kb.df[t]=(kb.df[t]||0)+1;delete d.bag}
  kb.avg=tot/Math.max(1,kb.docs.length);kb.N=kb.docs.length;kb.vocab=Object.keys(kb.df);
  // place names for "in <area>" filters
  const areas=new Map();for(const it of kb.items)[it.area,it.district,it.city,it.anchor].forEach(a=>{if(!a)return;String(a).split(/[,(]/).forEach(p=>{const n=norm(p);if(n.length>=4&&!STOP.has(n))areas.set(n,(areas.get(n)||0)+1)})});
  kb.areas=[...areas.keys()].sort((a,b)=>b.length-a.length);
  kb.cityOf={};for(const it of kb.items)if(it.district&&it.city)kb.cityOf[norm(it.district)]=norm(it.city);
  return kb;
}
function blockText(b){return [b.p,...(b.list||[]),...(b.steps||[]),...(b.table?b.table.rows.map(r=>r.join(' ')):[])].filter(Boolean).join(' ')}

// ---------- search
function fixTokens(kb,ts){return ts.map(t=>{if(kb.df[t]||t.length<4||/^\d+$/.test(t))return t;const max=t.length>=7?2:1;let best=null,bd=max+1;
  for(const v of kb.vocab){if(v[0]!==t[0]&&max<2)continue;const d=lev(t,v,max);if(d<bd||(d===bd&&best&&kb.df[v]>kb.df[best])){bd=d;best=v}}return bd<=max?best:t})}
function rank(kb,q,opt={}){
  const ts=fixTokens(kb,qtoks(q)),nq=' '+norm(q)+' ';if(!ts.length&&!opt.cat)return [];
  const k1=1.2,b=.75,out=[];
  for(const d of kb.docs){if(opt.kinds&&!opt.kinds.includes(d.kind))continue;if(opt.cat&&d.cat!==opt.cat)continue;
    let s=0;for(const t of ts){const f=d.tf[t];if(!f)continue;const idf=Math.log(1+(kb.N-kb.df[t]+.5)/(kb.df[t]+.5));s+=idf*f*(k1+1)/(f+k1*(1-b+b*d.len/kb.avg))}
    if(d.kind==='guide'){const hs=new Set(toks(d.name)),gt=new Set(toks(d.g.title));let m=0,k=0;for(const t of ts){if(hs.has(t))m++;if(gt.has(t))k++}s+=m*3+k+(d.bi===0&&k?1.5:0)}
    if(d.nn.length>=3&&nq.includes(' '+d.nn+' '))s+=6+Math.min(8,d.nn.length/3);
    else if(d.nn.length>=4){const nt=toks(d.name).filter(t=>!STOP.has(t));if(nt.length&&nt.every(t=>ts.includes(t)))s+=3+nt.length}
    if(!s)continue;
    if(opt.prefCat&&d.cat===opt.prefCat)s*=1.6;
    if(d.cat==='landmarks'&&opt.prefCat!=='landmarks')s*=.72;
    if(d.kind==='guide'&&opt.guideBoost)s*=1.8;
    out.push({d,s})}
  return out.sort((a,b)=>b.s-a.s);
}
function areaIn(kb,q){const n=' '+norm(q)+' ';for(const a of kb.areas)if(n.includes(' '+a+' '))return a;return null}
const hasArea=(it,a,kb)=>[it.area,it.district,it.city,it.anchor].some(v=>{if(!v)return false;const n=norm(v);return n.includes(a)||(kb&&kb.cityOf&&kb.cityOf[n]===a)});

// ---------- answers
const PREC_TXT=it=>it.cat==='landmarks'||it.prec==='spot'?'The pin is on the named spot.':'The pin marks the area, not the exact spot.';
function itemRow(kb,it){const c=kb.catById[it.cat];return {id:it.id,game:kb.game,name:it.name,sub:[c&&c.label,it.area].filter(Boolean).join(' · '),color:c&&c.color}}
function factsLine(kb,it,qn){
  const c=kb.catById[it.cat],sub=c&&c.subById[it.sub];const parts=[];
  const wantHow=/\bhow|get|unlock|obtain|buy|start\b/.test(qn),wantReward=/\breward|money|worth|value|pay\b/.test(qn);
  const L=(k,l)=>it[k]!=null&&it[k]!==''?`<li><b>${l}:</b> ${esc(cut(it[k],260))}</li>`:'';
  parts.push(`<li><b>Where:</b> ${esc(it.area||'Unknown')}${it.spot&&it.spot!==it.desc?' ('+esc(cut(it.spot,140))+')':''}</li>`);
  if(it.chapter)parts.push(L('chapter','Chapter'));else if(sub&&it.cat==='missions')parts.push(`<li><b>Part:</b> ${esc(sub.label)}</li>`);
  parts.push(L('who','Played as'),L('giver','Given by'),L('questline','Strand'),L('set','Set'),L('base','Base weapon'));
  if(wantHow||it.how)parts.push(L('how','How to get'));parts.push(L('unlock','Unlock'));
  if(wantReward||it.reward)parts.push(L('reward','Reward'));parts.push(L('value','Value'),L('loot','Key loot'),L('missable','Missable'),L('realWorld','Real-world inspiration'));
  return `<ul class="ck-facts">${parts.filter(Boolean).join('')}</ul>`;
}
function answerItem(kb,it,q,others){
  const c=kb.catById[it.cat],sub=c&&c.subById[it.sub];const qn=norm(q);
  let html=`<p class="ck-lead"><b>${esc(it.name)}</b> <span class="ck-kick">${esc(c?c.label:'')}${sub&&sub.label!==it.chapter?' · '+esc(sub.label):''}${kb.game!==CUR?' · '+esc(kb.meta.title):''}</span></p>`;
  html+=factsLine(kb,it,qn);
  if(it.desc)html+=`<p>${esc(cut(it.desc,320))}</p>`;
  if(/\bhow|beat|tip|best|approach|stealth|easy\b/.test(qn)&&it.approach)html+=`<p><b>Tip:</b> ${esc(cut(it.approach,320))}</p>`;
  if(it.choices)html+=`<p><b>Choice:</b> ${esc(cut(it.choices,260))}</p>`;
  html+=`<p class="ck-note">${PREC_TXT(it)}</p>`;
  return {html,go:itemRow(kb,it),rows:others.map(o=>itemRow(kb,o))};
}
function guideHtml(b){let h=`<p class="ck-lead"><b>${esc(b.h)}</b></p>`;if(b.p)h+=`<p>${esc(cut(b.p,420))}</p>`;
  const li=a=>`<ul class="ck-facts">${a.slice(0,7).map(x=>`<li>${esc(cut(x,200))}</li>`).join('')}</ul>`+(a.length>7?`<p class="ck-note">and ${a.length-7} more on the guide page.</p>`:'');
  if(b.list)h+=li(b.list);if(b.steps)h+=li(b.steps);
  if(b.table)h+=li(b.table.rows.map(r=>r.map((x,i)=>i?x:x).join(' · ')));return h}
function answerGuide(kb,d){const g=d.g;return {html:guideHtml(d.b)+`<p class="ck-note">From the ${esc(g.title)} guide${kb.game!==CUR?' for '+esc(kb.meta.title):''}.</p>`,link:{label:'Open the '+(g.tab||g.title.split(':')[0])+' guide',href:linkTo(kb.game,g.href)}}}
function answerSet(kb,s){return {html:`<p class="ck-lead"><b>${esc(s.name)}</b>${s.count!=null?`: <b class="ck-num">${s.count}</b> in all`:''}</p><ul class="ck-facts">${s.what?`<li>${esc(s.what)}</li>`:''}${s.reward?`<li><b>Reward:</b> ${esc(s.reward)}</li>`:''}${s.how?`<li><b>Where to look:</b> ${esc(cut(s.how,260))}</li>`:''}${s.unlock?`<li><b>Unlock:</b> ${esc(s.unlock)}</li>`:''}</ul>`,
  rows:kb.items.filter(i=>(i.cat==='collectibles'||i.cat===s.cat)&&i.set&&(norm(i.set)===norm(s.name)||norm(i.set).includes(norm(s.name).split(' ')[0]))).slice(0,5).map(i=>itemRow(kb,i)),link:{label:'Open the collectibles list',href:linkTo(kb.game,'#collectibles')}}}
function answerTable(kb,t){return {html:`<p class="ck-lead"><b>${esc(t.h)}</b></p>${t.p?`<p>${esc(cut(t.p,260))}</p>`:''}<ul class="ck-facts">${t.rows.slice(0,8).map(r=>`<li><b>${esc(r[0])}</b>${r.length>1?': '+esc(cut(r.slice(1).filter(Boolean).join(' · '),200)):''}</li>`).join('')}</ul>${t.rows.length>8?`<p class="ck-note">${t.rows.length-8} more rows on the page.</p>`:''}`,
  link:t.cat?{label:'Open '+(kb.catById[t.cat]?kb.catById[t.cat].label:'the list'),href:linkTo(kb.game,'#'+t.cat)}:null}}
const linkTo=(g,h)=>g===CUR?h:hrefFor(g)+h;

function chapterFilter(kb,c,qn){const m=qn.match(/\b(chapter|ch|part|act|episode)\s*(\d+|one|two|three|four|five|six|seven|eight)\b/);if(!m)return null;
  const n={one:1,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8}[m[2]]||+m[2];
  const subs=(c.subs||[]).filter(s=>new RegExp('\\b(ch|chapter|part|act|episode)\\s*'+n+'\\b','i').test(s.label)||s.id==='ch'+n||s.id==='a'+n||s.id==='p'+n);return subs.length?{n,ids:new Set(subs.map(s=>s.id)),label:subs.map(s=>s.label).join(', ')}:null}

async function answer(q){
  const det=detectGame(q);const g=det&&det.id!==CUR?det.id:CUR;
  const kb=await loadKB(g);let qq=q;if(det)qq=norm(q).replace(det.alias,' ');
  const qn=norm(qq),ts=qtoks(qq),allTs=toks(qq);
  // greetings and help
  if(!ts.length||/^(hi|hey|hello|yo|sup|help|what can you do|how does this work)\b/.test(norm(q))&&ts.length<3)return help(kb);
  const cat=catFromTokens(kb.cats.length?allTs:[],kb.cats);
  const isCount=/\bhow many\b|\bnumber of\b|\bcount\b|\btotal\b/.test(qn);
  const isList=/^(list|show|all|which|what are|name)\b|\ball the\b|\bevery\b|\blist\b/.test(qn);
  const area=areaIn(kb,qq);
  const isGuide=/\bending|endings|choice|choose|kill or spare|spare|decision|profile|stealth|best way|walkthrough|100 percent|100%|completion|honor|relationship|heart|hearts|romance|hot together|professional|psycho|irredeemable|wanted level|wanted stars|lose the cops|buckme|savings\b/.test(norm(q));
  // counts
  if(isCount){
    const GEN=new Set(['collectible','set','and','all','the','spot','part']);let bs=null,bn=0;
    for(const st of kb.sets){const nt=toks(st.name).filter(t=>!GEN.has(t)&&!STOP.has(t));const n=nt.filter(t=>ts.includes(t)).length;if(n>bn){bn=n;bs=st}}
    if(bs)return answerSet(kb,bs);
    if(cat==='collectibles'&&kb.sets.length){const ss=kb.sets.filter(x=>x.count!=null);
      return {html:`<p class="ck-lead">${esc(kb.meta.title)} has <b class="ck-num">${ss.length}</b> collectible and completion sets. The big ones:</p><ul class="ck-facts">${ss.slice().sort((a,b)=>b.count-a.count).slice(0,10).map(x=>`<li><b>${esc(x.name)}:</b> ${x.count}</li>`).join('')}</ul><p class="ck-note">Ask about a set by name, like "how many flamingos", for where to look and the reward.</p>`,link:{label:'Open the collectibles list',href:linkTo(g,'#collectibles')}}}
    {const hits=[];for(const t of kb.tables)for(const r of t.rows){const rt=toks(r[0]).filter(x=>!STOP.has(x)&&!GEN.has(x));const n=rt.filter(x=>ts.includes(x)).length;if(n)hits.push({t,r,n,all:n===rt.length})}
     const mx=Math.max(0,...hits.map(h=>h.n)),best=hits.filter(h=>h.n===mx);
     if(best.length===1&&best[0].all&&best[0].t.head&&best[0].t.head.length<=2){const {t,r}=best[0];const list=String(r.slice(1).join(', ')).split(/,\s*/).filter(Boolean);
       return {html:`<p class="ck-lead"><b>${esc(r[0])}</b> (${esc(t.h)}): <b class="ck-num">${list.length}</b></p><p>${esc(cut(list.join(', '),500))}</p>`,link:t.cat?{label:'Open '+(kb.catById[t.cat]?kb.catById[t.cat].label:'the list'),href:linkTo(g,'#'+t.cat)}:null}}
     if(best.length&&best.length<=6){const t=best[0].t;
       return {html:`<p class="ck-lead">From <b>${esc(t.h)}</b>:</p><ul class="ck-facts">${best.map(({r})=>`<li><b>${esc(r[0])}</b>: ${esc(cut(r.slice(1).filter(Boolean).join(' · '),220))}</li>`).join('')}</ul>`,link:t.cat?{label:'Open '+(kb.catById[t.cat]?kb.catById[t.cat].label:'the list'),href:linkTo(g,'#'+t.cat)}:null}}}
    const tb=rank(kb,qq,{kinds:['table']});if(tb.length&&tb[0].s>5)return answerTable(kb,tb[0].d.t);
    if(cat){const c=kb.catById[cat];let its=kb.items.filter(i=>i.cat===cat);const ch=chapterFilter(kb,c,qn);if(ch)its=its.filter(i=>ch.ids.has(i.sub));if(area)its=its.filter(i=>hasArea(i,area,kb));
      const subs=(c.subs||[]).map(s=>[s.label,its.filter(i=>i.sub===s.id).length]).filter(x=>x[1]);
      let html=`<p class="ck-lead"><b class="ck-num">${its.length}</b> ${esc(c.label.toLowerCase())}${ch?' in '+esc(ch.label):''}${area?' in or near '+esc(titleCase(area)):''} on the ${esc(kb.meta.title)} map.</p>`;
      if(subs.length>1&&!ch)html+=`<ul class="ck-facts">${subs.slice(0,10).map(([l,n])=>`<li><b>${esc(l)}:</b> ${n}</li>`).join('')}</ul>`;
      if(cat==='collectibles'&&kb.sets.length)html+=`<p class="ck-note">Collectible sets in the game hold more than the pinned spots. Ask about a set by name for its full count.</p>`;
      return {html,link:{label:'Open the '+c.label+' list',href:linkTo(g,'#'+cat)}}}
  }
  // first / last / numbered story mission
  {const mc=kb.catById.missions;const om=qn.match(/\b(first|1st|opening|last|final|second|2nd|third|3rd)\b.*\bmission|\bmission (?:number |no |#)?(\d{1,3})\b/);
   if(mc&&om){const ms=kb.items.filter(i=>i.cat==='missions'&&i.order!=null).sort((a,b)=>a.order-b.order);
     const w=om[1],n=om[2]?+om[2]:null;const it=n?ms.find(i=>i.order===n):/last|final/.test(w)?ms[ms.length-1]:ms[{second:1,'2nd':1,third:2,'3rd':2}[w]||0];
     if(it)return answerItem(kb,it,q,ms.filter(i=>Math.abs(i.order-it.order)===1))}}
  // "what's in <area>" or "where is <area>"
  if(area&&!cat){const rest=qtoks(qq).filter(t=>!toks(area).includes(t)&&!['where','whats','what','in','at','there','stuff','thing','do'].includes(t));
    if(!rest.length){const its=kb.items.filter(i=>hasArea(i,area,kb)&&i.name);const main=its.filter(i=>i.cat!=='landmarks');
      const byCat=kb.cats.map(c=>[c.label,its.filter(i=>i.cat===c.id).length]).filter(x=>x[1]);
      return {html:`<p class="ck-lead"><b>${esc(titleCase(area))}</b> has <b class="ck-num">${its.length}</b> pins on the ${esc(kb.meta.title)} map.</p><ul class="ck-facts">${byCat.map(([l,n])=>`<li><b>${esc(l)}:</b> ${n}</li>`).join('')}</ul>`,
        rows:(main.length?main:its).sort((a,b)=>(a.order??1e9)-(b.order??1e9)).slice(0,6).map(i=>itemRow(kb,i))}}}
  // lists: category plus optional area or chapter
  if(cat&&(isList||area||/\b(chapter|ch|part)\s*\d/.test(qn))&&!isGuide){
    const c=kb.catById[cat];let its=kb.items.filter(i=>i.cat===cat);const ch=chapterFilter(kb,c,qn);if(ch)its=its.filter(i=>ch.ids.has(i.sub));if(area)its=its.filter(i=>hasArea(i,area,kb));
    const rest=qtoks(qq).filter(t=>!(CAT_WORDS[cat]||[]).includes(t)&&!toks(c.label).includes(t)&&!(area&&toks(area).includes(t))&&!/^\d+$/.test(t)&&!['chapter','ch','part','list','every','name'].includes(t));
    if(rest.length){const r=rank(kb,rest.join(' '),{cat,kinds:['item']});const ok=new Set(r.filter(x=>x.s>1.5).map(x=>x.d.it.id));const f=its.filter(i=>ok.has(i.id));if(f.length)its=f.sort((a,b)=>[...ok].indexOf(a.id)-[...ok].indexOf(b.id))}
    if(its.length){its=its.slice().sort((a,b)=>(a.order??1e9)-(b.order??1e9));
      return {html:`<p class="ck-lead">${its.length} ${esc(c.label.toLowerCase())}${ch?' in '+esc(ch.label):''}${area?' in or near '+esc(titleCase(area)):''}${kb.game!==CUR?' in '+esc(kb.meta.title):''}${its.length>8?'. Here are the first 8':''}:</p>`,
        rows:its.slice(0,8).map(i=>itemRow(kb,i)),link:{label:'See them all in '+c.label,href:linkTo(g,'#'+cat)}}}
  }
  // ranked lookup
  const r=rank(kb,qq,{prefCat:cat,guideBoost:isGuide});
  if(!r.length||r[0].s<1.2){const sug=suggest(kb,qq);
    return {html:`<p>I couldn't find that in the ${esc(kb.meta.title)} map data.${sug.length?' Did you mean one of these?':' Try a mission, place, car, weapon or collectible name.'}</p>`,rows:sug.map(i=>itemRow(kb,i)),chips:sug.length?null:examples(kb).slice(0,3)}}
  const top=r[0].d;
  if(top.kind==='guide')return answerGuide(kb,top);
  if(top.kind==='set')return answerSet(kb,top.s);
  if(top.kind==='table')return answerTable(kb,top.t);
  const others=r.slice(1).filter(x=>x.d.kind==='item'&&x.s>r[0].s*.35&&x.d.it.id!==top.it.id).slice(0,4).map(x=>x.d.it);
  const a=answerItem(kb,top.it,q,others);
  // also point to a guide block when the question is about choices or endings
  if(isGuide){const gb=r.find(x=>x.d.kind==='guide');if(gb){const ga=answerGuide(kb,gb.d);a.html+=`<hr class="ck-hr">`+ga.html;a.link=ga.link}}
  return a;
}
const titleCase=s=>s.replace(/\b\w/g,c=>c.toUpperCase());
function suggest(kb,q){const n=norm(q);if(n.length<3)return [];const sc=[];for(const d of kb.docs){if(d.kind!=='item')continue;const dd=lev(n.slice(0,24),d.nn.slice(0,24),Math.max(2,Math.floor(n.length/3)));if(dd<=Math.max(2,Math.floor(n.length/3)))sc.push([dd,d.it])}
  return sc.sort((a,b)=>a[0]-b[0]).slice(0,4).map(x=>x[1])}
function examples(kb){
  const pick=(cat,f)=>{const it=kb.items.find(i=>i.cat===cat&&(!f||f(i)));return it?it.name:null};
  const ex=[];const m=pick('missions',i=>i.order===3||i.order===2);if(m)ex.push('Where does '+m+' start?');
  if(kb.catById.vehicles){const v=pick('vehicles');if(v)ex.push('How do I get the '+v+'?')}
  if(kb.catById.collectibles)ex.push('How many collectibles are there?');
  if(kb.guides.some(g=>/ending/i.test(g.title)))ex.push('How do I get the best ending?');
  if(kb.catById.secrets)ex.push('List the secrets');
  if(kb.catById.weapons&&ex.length<5){const w=pick('weapons');if(w)ex.push('Where is the '+w+'?')}
  return ex.slice(0,5);
}
function help(kb){return {html:`<p>Ask me anything about the <b>${esc(kb.meta.title)}</b> map: where a mission starts, how to get a car or weapon, how many collectibles there are, heists, secrets and endings. I answer from this site's pins and guides and can fly the map to the spot.</p><p class="ck-note">Add a game's name to ask about another one, like "GTA 5" or "RDR 2".</p>`,chips:examples(kb)}}

// ---------- optional on-device AI (WebLLM)
const AI={engine:null,loading:null,state:LS.get('chatAI','off')};
async function aiStart(onProg){
  if(AI.engine)return AI.engine;if(AI.loading)return AI.loading;
  AI.loading=(async()=>{
    if(!('gpu' in navigator))throw new Error('nogpu');
    const ad=await navigator.gpu.requestAdapter();if(!ad)throw new Error('nogpu');
    const model=ad.features&&ad.features.has('shader-f16')?MODELS.f16:MODELS.f32;
    const webllm=await import(WEBLLM_URL);
    AI.engine=await webllm.CreateMLCEngine(model,{initProgressCallback:p=>onProg&&onProg(p)});return AI.engine})();
  try{return await AI.loading}catch(e){AI.loading=null;throw e}
}
function contextFor(kb,q){
  const lines=[];const add=it=>{const c=kb.catById[it.cat];lines.push('- '+[it.name,c&&c.label,'area: '+it.area,it.chapter&&'chapter: '+it.chapter,it.who&&'played as: '+it.who,it.giver&&'given by: '+it.giver,it.how&&'how to get: '+cut(it.how,160),it.unlock&&'unlock: '+it.unlock,it.reward&&'reward: '+it.reward,it.desc&&cut(it.desc,220),it.approach&&'tip: '+cut(it.approach,160)].filter(Boolean).join('; '))};
  const r=rank(kb,q,{});r.slice(0,7).forEach(({d})=>{if(d.kind==='item')add(d.it);else if(d.kind==='guide')lines.push('- Guide "'+d.g.title+'", '+d.b.h+': '+cut(blockText(d.b),500));else if(d.kind==='set')lines.push('- Collectible set '+d.s.name+': '+(d.s.count??'?')+' in all. '+(d.s.reward||'')+' '+cut(d.s.how||'',160));else lines.push('- Table '+d.t.h+': '+cut(d.t.rows.map(x=>x.join(' ')).join('; '),400))});
  return lines.join('\n');
}
async function aiAnswer(q,bubble){
  const det=detectGame(q);const g=det&&det.id!==CUR?det.id:CUR;const kb=await loadKB(g);
  const eng=await aiStart(p=>{bubble.textContent='Loading the AI model… '+Math.round((p.progress||0)*100)+'%'});const ctx=contextFor(kb,q);
  const sys=`You answer questions about the video game ${kb.meta.full} for a fan map website. Use only the facts given. If the facts don't answer the question, say you're not sure and suggest searching the map. Keep answers under 90 words. Plain text, no lists unless asked.`;
  const it=await eng.chat.completions.create({messages:[{role:'system',content:sys},{role:'user',content:`Facts from the site:\n${ctx}\n\nQuestion: ${q}`}],temperature:.2,max_tokens:220,stream:true});
  let out='';for await(const ch of it){out+=ch.choices[0]?.delta?.content||'';bubble.textContent=out}
  return out;
}

// ---------- UI
let panel,log,input,btn,aiRow;
const ICON=`<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/></svg>`;
function build(){
  if(D.getElementById('askbtn'))return;
  const top=D.querySelector('.top'),theme=D.getElementById('theme');if(!top)return;
  btn=D.createElement('button');btn.className='tbtn askbtn';btn.id='askbtn';btn.setAttribute('aria-expanded','false');btn.setAttribute('aria-controls','askpanel');
  btn.innerHTML=ICON+'<span>Ask</span>';btn.setAttribute('aria-label','Ask a question about the game');
  theme?top.insertBefore(btn,theme):top.appendChild(btn);
  panel=D.createElement('section');panel.className='askpanel';panel.id='askpanel';panel.hidden=true;panel.setAttribute('role','dialog');panel.setAttribute('aria-label','Ask about the game');
  panel.innerHTML=`<header class="ck-head"><span class="ck-mark">${ICON}</span><div><b>Ask Deezi</b><small id="ck-sub">Answers from this site's maps and guides</small></div>
    <button class="ck-x" id="ck-clear" aria-label="Clear the chat" title="Clear the chat"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/></svg></button>
    <button class="ck-x" id="ck-close" aria-label="Close the chat"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></header>
   <div class="ck-log" id="ck-log" aria-live="polite"></div>
   <div class="ck-ai" id="ck-ai"></div>
   <form class="ck-form" id="ck-form" autocomplete="off"><input id="ck-in" type="text" enterkeyhint="send" maxlength="300" placeholder="Where is…, how do I get…, how many…" aria-label="Your question"><button class="ck-send" aria-label="Send"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg></button></form>`;
  D.body.appendChild(panel);
  log=panel.querySelector('#ck-log');input=panel.querySelector('#ck-in');aiRow=panel.querySelector('#ck-ai');
  btn.onclick=()=>open(panel.hidden);
  panel.querySelector('#ck-close').onclick=()=>{open(false);btn.focus()};
  panel.querySelector('#ck-clear').onclick=()=>{SS.set('chat',[]);log.innerHTML='';greet()};
  panel.querySelector('#ck-form').onsubmit=e=>{e.preventDefault();const q=input.value.trim();if(!q)return;input.value='';ask(q)};
  panel.addEventListener('keydown',e=>{if(e.key==='Escape'){e.stopPropagation();open(false);btn.focus()}});
  log.addEventListener('click',onLogClick);
  renderAiRow();
  // restore this tab's conversation
  const hist=SS.get('chat',[]);hist.forEach(m=>addMsg(m.who,m.html,false));
  // after moving to another game's page: fix old button labels and say which map this is
  GTP.then(()=>log.querySelectorAll('.ck-go').forEach(b=>{b.textContent=b.dataset.game===CUR?'Show on map':'Open on the '+gameTitle(b.dataset.game)+' map'}));
  const prev=SS.get('chatGame',null);SS.set('chatGame',CUR);
  if(hist.length&&prev&&prev!==CUR)loadKB(CUR).then(kb=>addMsg('bot',render({html:`<p>You're on the <b>${esc(kb.meta.title)}</b> map now. Questions without a game name are about this one.</p>`}))).catch(()=>{});
  if(SS.get('open',false))open(true,true);
  const go=SS.get('go',null);if(go&&go.game===CUR){SS.del('go');flyWhenReady(go.id)}
}
function open(on,quiet){panel.hidden=!on;btn.setAttribute('aria-expanded',on);SS.set('open',on);root.classList.toggle('ask-open',on);
  if(on){if(!log.children.length)greet();if(!quiet&&!phone())input.focus();log.scrollTop=log.scrollHeight}}
async function greet(){try{const kb=await loadKB(CUR);const a=help(kb);addMsg('bot',render(a))}catch(e){addMsg('bot','<p>The chat could not load the map data. Reload the page and try again.</p>')}}
function save(){SS.set('chatGame',CUR);const all=[...log.querySelectorAll('.ck-msg:not(.ck-tmp)')].slice(-40).map(m=>({who:m.dataset.who,html:m.innerHTML}));SS.set('chat',all)}
function addMsg(who,html,store=true){const m=D.createElement('div');m.className='ck-msg ck-'+who;m.dataset.who=who;m.innerHTML=html;log.appendChild(m);log.scrollTop=log.scrollHeight;if(store)save();return m}
function render(a){
  let h=a.html||'';
  if(a.go)h+=`<div class="ck-acts"><button class="ck-go" data-id="${esc(a.go.id)}" data-game="${esc(a.go.game)}">${a.go.game===CUR?'Show on map':'Open on the '+esc(gameTitle(a.go.game))+' map'}</button></div>`;
  if(a.rows&&a.rows.length)h+=`<div class="ck-rows">${a.go?'<small>Also matching</small>':''}${a.rows.map(r=>`<button class="ck-row" data-id="${esc(r.id)}" data-game="${esc(r.game)}" style="--c:${esc(r.color||'#ff2e88')}"><i></i><span><b>${esc(r.name)}</b><small>${esc(r.sub)}</small></span></button>`).join('')}</div>`;
  if(a.link&&a.link.href)h+=`<a class="ck-link" href="${esc(a.link.href)}">${esc(a.link.label)} →</a>`;
  if(a.chips&&a.chips.length)h+=`<div class="ck-chips">${a.chips.map(c=>`<button class="ck-chip" data-q="${esc(c)}">${esc(c)}</button>`).join('')}</div>`;
  return h;
}
const GT={};function gameTitle(g){return GT[g]||g.toUpperCase()}
const GTP=fetch('games/games.json').then(r=>r.json()).then(d=>d.games.forEach(g=>GT[g.id]=g.title)).catch(()=>{});
function onLogClick(e){
  const chip=e.target.closest('.ck-chip');if(chip){ask(chip.dataset.q);return}
  const b=e.target.closest('.ck-go,.ck-row');if(b){const id=b.dataset.id,g=b.dataset.game;
    if(g===CUR){if(narrow())open(false);fly(id)}else{SS.set('go',{game:g,id});SS.set('open',!phone());location.href=hrefFor(g)}return}
  const a=e.target.closest('a.ck-link');if(a){const h=a.getAttribute('href');if(h.startsWith('#')){if(narrow())open(false)}else{SS.set('open',!phone())}}
}
function fly(id){
  if(location.hash&&location.hash!=='#map')location.hash='map';
  const M=window.DeeziMap;if(M&&M.go){M.go(id);return}
  // fallback for older page scripts: use the page's own search box
  const kb=KB[CUR];Promise.resolve(kb).then(k=>{const it=k&&k.items.find(i=>i.id===id);const qi=D.getElementById('q');if(!it||!qi)return;
    qi.value=it.name;qi.dispatchEvent(new Event('input',{bubbles:true}));
    let n=0;const t=setInterval(()=>{const r=D.querySelector('#results button[data-id="'+(window.CSS&&CSS.escape?CSS.escape(id):id)+'"]')||D.querySelector('#results button');if(r||++n>20){clearInterval(t);r&&r.click()}},80)});
}
function flyWhenReady(id){let n=0;const t=setInterval(()=>{const L=D.getElementById('loading');const ready=window.DeeziMap&&window.DeeziMap.has?window.DeeziMap.has(id):(L&&L.hidden);if(ready||++n>100){clearInterval(t);if(ready)fly(id)}},150)}
let busy=false;
async function ask(q){
  if(busy)return;busy=true;
  addMsg('me',`<p>${esc(q)}</p>`);const wait=addMsg('bot','<p class="ck-dots"><i></i><i></i><i></i></p>',false);wait.classList.add('ck-tmp');
  try{
    const a=await answer(q);
    if(AI.state==='on'){
      wait.innerHTML='<p class="ck-ai-txt"></p>';const p=wait.querySelector('.ck-ai-txt');
      try{const txt=await aiAnswer(q,p);wait.classList.remove('ck-tmp');wait.innerHTML=`<p class="ck-ai-txt">${esc(txt)}</p><p class="ck-note">AI answer, it can be wrong. The pins below come from the map data.</p>`+render(Object.assign({},a,{html:''}))}
      catch(e){wait.classList.remove('ck-tmp');wait.innerHTML=render(a);aiFail(e)}
    }else{wait.classList.remove('ck-tmp');wait.innerHTML=render(a)}
  }catch(e){console.error(e);wait.classList.remove('ck-tmp');wait.innerHTML='<p>Something went wrong reading the map data. Try again.</p>'}
  save();log.scrollTop=log.scrollHeight;busy=false;
}
function aiFail(e){AI.state='off';LS.set('chatAI','off');renderAiRow(e&&e.message==='nogpu'?'This browser can\'t run the AI model (it needs WebGPU, in recent Chrome or Edge). Plain answers still work.':'The AI model could not start on this device. Plain answers still work.')}
function renderAiRow(msg){
  if(!aiRow)return;const on=AI.state==='on';
  aiRow.innerHTML=`<label class="ck-sw"><input type="checkbox" id="ck-aion" ${on?'checked':''}><span></span>Smarter answers with on-device AI</label><small id="ck-aimsg">${esc(msg||(on?(AI.engine?'AI ready. It runs on your device, nothing is sent anywhere.':'The model loads when you ask your next question.'):'Off. Turning it on downloads a small AI model (about 300 MB, once) that runs in your browser.'))}</small>`;
  aiRow.querySelector('#ck-aion').onchange=async e=>{
    if(e.target.checked){AI.state='on';LS.set('chatAI','on');const m=aiRow.querySelector('#ck-aimsg');m.textContent='Downloading the AI model…';
      try{await aiStart(p=>{m.textContent=(p.text||'Loading').replace(/\s+/g,' ').slice(0,120)});renderAiRow()}catch(err){console.warn(err);aiFail(err)}}
    else{AI.state='off';LS.set('chatAI','off');renderAiRow()}};
}
// preload this game's data when the browser is idle so the first answer is quick
function idle(){try{loadKB(CUR)}catch(e){}}
if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',()=>{build();(window.requestIdleCallback||setTimeout)(idle,1500)});else{build();(window.requestIdleCallback||setTimeout)(idle,1500)}
window.DeeziChat={answer,loadKB,detectGame,open:on=>open(on)};
})();
