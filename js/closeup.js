// Close-up pictures for map pins. Every picture is drawn by this site from map data it already
// ships (GTADB community tiles for GTA 6, our own vector drawings for the other games): a top view
// and a 3D-style view with the pin's building raised and outlined. No game screenshots are used.
// A real-world inspiration photo is added only when Wikimedia Commons has one under a free licence.
(function(){
  const VW=360, VH=225;            // visible window in source pixels (16:10)
  const SW=520, SH=620, PCX=260, PCY=250; // source size and the pin's pixel inside it
  const SQ=.78, LX=.30, LY=.92;    // oblique view: ground squash, lean per px of height
  const cache=new Map();
  const remember=(k,v)=>{cache.set(k,v);while(cache.size>16)cache.delete(cache.keys().next().value);return v};
  const style=()=>document.documentElement.dataset.mapstyle||'neon';
  const STYLE_FILTER={neon:'saturate(1.85) contrast(1.12) hue-rotate(28deg) brightness(.93)',night:'invert(1) hue-rotate(180deg) saturate(1.5) brightness(.82) contrast(1.05)'};
  const isRoof=(r,g,b)=>r>=105&&r<=215&&b-r>=24&&b-r<=62&&g-r>=7&&g-r<=32;
  const HUBS=[[-660,-147,1.9],[1730,763,1.1],[1858,2029,1.0],[-1182,102,.5]];
  const hash=(a,b)=>(((a*73856093)^(b*19349663))>>>0)/4294967296;
  const canvas=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};

  // connected components (4-neighbour) over a mask; returns labels, sizes, centroids, first pixels
  function components(mask,W,H,minSize){
    const lab=new Int32Array(W*H).fill(-1),sizes=[],sx=[],sy=[];const st=[];
    for(let k=0;k<W*H;k++){if(!mask[k]||lab[k]>=0)continue;const id=sizes.length;let n=0,ax=0,ay=0;st.push(k);lab[k]=id;
      while(st.length){const q=st.pop();n++;const qi=q%W,qj=(q/W)|0;ax+=qi;ay+=qj;
        if(qi>0&&mask[q-1]&&lab[q-1]<0){lab[q-1]=id;st.push(q-1)}
        if(qi<W-1&&mask[q+1]&&lab[q+1]<0){lab[q+1]=id;st.push(q+1)}
        if(qj>0&&mask[q-W]&&lab[q-W]<0){lab[q-W]=id;st.push(q-W)}
        if(qj<H-1&&mask[q+W]&&lab[q+W]<0){lab[q+W]=id;st.push(q+W)}}
      sizes.push(n);sx.push(ax/n);sy.push(ay/n)}
    if(minSize)for(let k=0;k<W*H;k++){const l=lab[k];if(l>=0&&sizes[l]<minSize)lab[k]=-1}
    return {lab,sizes,sx,sy};
  }
  function styled(raw){const c=canvas(SW,SH),x=c.getContext('2d');const f=STYLE_FILTER[style()];if(f&&'filter' in x)x.filter=f;x.drawImage(raw,0,0);return c}

  // GTA 6: GTADB zoom-6 tiles (2 px per metre)
  async function srcTiles(atlas,it){
    const Z=6,PPM=2,raw=canvas(SW,SH),c=raw.getContext('2d');
    const px0=Math.round((it.x+16384)*PPM)-PCX,py0=Math.round((16384-it.y)*PPM)-PCY;
    const t0x=Math.floor(px0/256),t0y=Math.floor(py0/256),t1x=Math.floor((px0+SW)/256),t1y=Math.floor((py0+SH)/256);
    const jobs=[];for(let ty=t0y;ty<=t1y;ty++)for(let tx=t0x;tx<=t1x;tx++)jobs.push(atlas.draw(c,Z,tx,ty,tx*256-px0,ty*256-py0,256));
    await Promise.all(jobs);
    const d=c.getImageData(0,0,SW,SH).data,mask=new Uint8Array(SW*SH);
    for(let k=0,o=0;k<SW*SH;k++,o+=4)if(isRoof(d[o],d[o+1],d[o+2]))mask[k]=1;
    const C=components(mask,SW,SH,80);
    const hpx=C.sizes.map((n,id)=>{const wx=it.x+(C.sx[id]-PCX)/PPM,wy=it.y-(C.sy[id]-PCY)/PPM,n2=n/16,rnd=hash(Math.round(wx),Math.round(wy));
      let boost=0;for(const [hx,hy,b] of HUBS)boost+=b*Math.exp(-Math.hypot(wx-hx,wy-hy)/1400);
      let h=4+Math.sqrt(n2)*2*.35*(1+rnd)*(1+boost*2.6)+rnd*6;if(boost<.3)h=Math.min(h,n2>800?20:34);
      return Math.min(180,Math.min(190,h)*PPM*.6)});
    return {raw,color:styled(raw),lab:C.lab,hpx,kind:'tiles'};
  }
  // other games: our vector drawing painted at street level, buildings from its block list
  function srcVec(world,it){
    const B=world.bounds,span=Math.max(B.maxX-B.minX,B.maxY-B.minY),upp=span/17000,k=1/upp;
    const P=window.VecMap.pal(),raw=canvas(SW,SH),c=raw.getContext('2d');
    c.fillStyle=P.ocean;c.fillRect(0,0,SW,SH);
    const T=[k,0,0,-k,PCX-it.x*k,PCY+it.y*k];c.setTransform(...T);
    const box=[it.x-PCX*upp,it.y-(SH-PCY)*upp,it.x+(SW-PCX)*upp,it.y+PCY*upp];
    window.VecMap.paint(c,world,upp,box,P);c.setTransform(1,0,0,1,0,0);
    const ids=canvas(SW,SH),q=ids.getContext('2d');q.fillStyle='#000';q.fillRect(0,0,SW,SH);q.setTransform(...T);
    const list=[];
    world.blocks.forEach(b=>{const [x,y,bw,bh,ang]=b;const r=Math.max(bw,bh);if(x+r<box[0]||x-r>box[2]||y+r<box[1]||y-r>box[3])return;
      const n=list.length+1;list.push(b);q.save();q.translate(x,y);if(ang)q.rotate(ang*Math.PI/180);q.fillStyle=`rgb(${n&255},${(n>>8)&255},200)`;q.fillRect(-bw/2,-bh/2,bw,bh);q.restore()});
    const d=q.getImageData(0,0,SW,SH).data,lab=new Int32Array(SW*SH).fill(-1);
    for(let i=0,o=0;i<SW*SH;i++,o+=4)if(d[o+2]===200){const n=d[o]|(d[o+1]<<8);if(n>0&&n<=list.length)lab[i]=n-1}
    const hpx=list.map(b=>Math.min(210,Math.max(3,b[5]||4)*span/6000*k*1.4));
    return {raw,color:raw,lab,hpx,kind:'vec'};
  }
  function targetOf(lab){
    let best=-1,bd=1e9;const R=40;
    for(let j=PCY-R;j<=PCY+R;j++)for(let i=PCX-R;i<=PCX+R;i++){const l=lab[j*SW+i];if(l<0)continue;const dd=(i-PCX)**2+(j-PCY)**2;if(dd<bd){bd=dd;best=l}}
    return best;
  }
  const hexRGB=h=>{const n=parseInt(h.slice(1),16);return [n>>16,(n>>8)&255,n&255]};
  const NEON=[[34,211,238],[255,46,136],[255,210,63],[167,139,250],[94,234,212]];

  function drawPin(o,x,y,col,s){
    o.save();o.translate(x,y);o.shadowColor=col;o.shadowBlur=18*s;o.fillStyle=col;
    o.beginPath();o.arc(0,-26*s,13*s,Math.PI*.82,Math.PI*2.18);o.lineTo(0,0);o.closePath();o.fill();
    o.shadowBlur=0;o.fillStyle='#fff';o.beginPath();o.arc(0,-26*s,5*s,0,7);o.fill();
    o.strokeStyle=col;o.lineWidth=2.5*s;o.globalAlpha=.55;o.beginPath();o.ellipse(0,0,15*s,5*s,0,0,7);o.stroke();o.restore();
  }

  function renderTop(S,color,W,H){
    const out=canvas(W,H),o=out.getContext('2d'),sc=W/VW,x0=PCX-(VW>>1),y0=PCY-(VH>>1);
    o.imageSmoothingQuality='high';o.drawImage(S.color,x0,y0,VW,VH,0,0,W,H);
    const t=S.target;
    if(t>=0){const ov=canvas(VW,VH),g=ov.getContext('2d'),img=g.createImageData(VW,VH),b=new Uint32Array(img.data.buffer,img.data.byteOffset,VW*VH);
      const [r,gg,bb]=hexRGB(color);const edge=(255<<24)|(bb<<16)|(gg<<8)|r,fill=(70<<24)|(bb<<16)|(gg<<8)|r;
      for(let j=0;j<VH;j++)for(let i=0;i<VW;i++){const k=(j+y0)*SW+i+x0;if(S.lab[k]!==t)continue;
        const e=S.lab[k-1]!==t||S.lab[k+1]!==t||S.lab[k-SW]!==t||S.lab[k+SW]!==t;b[j*VW+i]=e?edge:fill}
      g.putImageData(img,0,0);const big=canvas(W,H);big.getContext('2d').drawImage(ov,0,0,W,H);o.save();o.shadowColor=color;o.shadowBlur=10;o.drawImage(big,0,0);o.restore()}
    drawPin(o,W/2,H/2,color,sc*.75);
    return out;
  }
  function renderOblique(S,color,W,H){
    const {lab,hpx}=S,t=S.target,Ht=t>=0?hpx[t]:0,sty=style();
    const src=S.color.getContext('2d').getImageData(0,0,SW,SH).data;
    const ox=Math.round(PCX+Ht*LX*.5-VW/2),oy=Math.round(PCY*SQ-Ht*LY*.55-VH/2);
    const img=new ImageData(VW,VH),buf=new Uint32Array(img.data.buffer,img.data.byteOffset,VW*VH);
    const sky=sty==='natural'?[150,196,230]:sty==='night'?[10,10,26]:[26,11,46];
    for(let j=0;j<VH;j++){const a=j/VH;const c=(255<<24)|((sky[2]*(1-a*.3))<<16)|((sky[1]*(1-a*.3))<<8)|(sky[0]*(1-a*.3));buf.fill(c,j*VW,(j+1)*VW)}
    const [cr,cg,cb]=hexRGB(color);
    const put=(x,y,r,g,b)=>{x=x|0;y=y|0;if(x<0||y<0||x>=VW||y>=VH)return;buf[y*VW+x]=(255<<24)|((b<0?0:b>255?255:b)<<16)|((g<0?0:g>255?255:g)<<8)|(r<0?0:r>255?255:r)};
    for(let j=0;j<SH;j++){const sy0=j*SQ-oy;if(sy0<-1)continue;
      for(let i=0;i<SW;i++){const sx=i-ox;if(sx<-90||sx>VW+5)continue;const k=j*SW+i,o=k*4,l=lab[k];
        let r=src[o],g=src[o+1],b=src[o+2];
        if(l<0){if(sy0<VH+1)put(sx,sy0,r,g,b);continue}
        const h=hpx[l];if(sy0-h*LY>VH)continue;
        const tgt=l===t,south=j+1>=SH||lab[k+SW]!==l,west=i===0||lab[k-1]!==l,face=south?0:west?1:2;
        if(face<2){const seed=hash(l*31+7,face?j:i),lit=sty==='natural'?.0:sty==='night'?.5:.55;
          const nc=NEON[(l*7+(face?j:i))%NEON.length];
          const tall=h>12,win=face?((j%6)>1&&(j%6)<5):((i%6)>1&&(i%6)<5);
          for(let s=0;s<h;s+=.6){const sh=(face?.8:.6)*(.72+.28*s/h);let R=r*sh,G=g*sh,B=b*sh;
            if(tall&&win&&s>4&&s<h-4&&((s|0)%9)>=3&&((s|0)%9)<=6){
              const on=hash(((s/9)|0)+l*13,((face?j:i)/6)|0)<lit;
              if(sty==='natural'){R=150;G=188;B=212}else if(on){if(sty==='night'){R=255;G=214;B=130}else{R=nc[0];G=nc[1];B=nc[2]}}else{R*=.55;G*=.55;B*=.6}}
            if(tgt){R=R*.7+cr*.3;G=G*.7+cg*.3;B=B*.7+cb*.3}
            put(sx+s*LX,sy0-s*LY,R,G,B)}}
        let R=r*1.06,G=g*1.06,B=b*1.08;
        if(tgt){const e=south||west||lab[k+1]!==l||lab[k-SW]!==l;if(e){R=cr;G=cg;B=cb}else{R=R*.8+cr*.2;G=G*.8+cg*.2;B=B*.8+cb*.2}}
        put(sx+h*LX,sy0-h*LY,R,G,B)}}
    const mid=canvas(VW,VH);mid.getContext('2d').putImageData(img,0,0);
    const out=canvas(W,H),o=out.getContext('2d');o.imageSmoothingQuality='high';o.drawImage(mid,0,0,W,H);
    const sc=W/VW;drawPin(o,(PCX+Ht*LX-ox)*sc,(PCY*SQ-Ht*LY-oy)*sc,color,sc*.75);
    return out;
  }
  // opts: {kind:'tiles'|'vec', atlas|world, it, color, view:'3d'|'top'}
  async function shot(opts){
    const {it,color,view}=opts;const W=640,H=400;
    const key=it.id+'|'+view+'|'+style()+'|'+document.documentElement.dataset.theme;
    if(cache.has(key))return cache.get(key);
    const sk='src|'+it.id+'|'+style();
    let S=cache.get(sk);
    if(!S){S=opts.kind==='tiles'?await srcTiles(opts.atlas,it):srcVec(opts.world,it);S.target=targetOf(S.lab);remember(sk,S)}

    const c=view==='top'?renderTop(S,color,W,H):renderOblique(S,color,W,H);
    c.dataset.building=S.target>=0?'1':'0';
    return remember(key,c);
  }

  // Real-world inspiration photo: only a Wikipedia article whose title is the place's name and
  // whose description names its city or state, and only if the lead image is a free file on Commons.
  const STATES={FL:'Florida',GA:'Georgia',SC:'South Carolina',AL:'Alabama',NC:'North Carolina',LA:'Louisiana',MS:'Mississippi',TN:'Tennessee'};
  const photos=new Map();
  function photo(realWorld){
    if(!realWorld)return Promise.resolve(null);
    if(photos.has(realWorld))return photos.get(realWorld);
    const p=(async()=>{
      try{const ss=sessionStorage.getItem('cu:'+realWorld);if(ss)return JSON.parse(ss)}catch(e){}
      const parts=realWorld.split(',').map(s=>s.trim()).filter(Boolean);const title=parts[0];
      if(!title||/^\d/.test(title)||parts.length<2)return null;
      const st=(parts.find(s=>/^[A-Z]{2}\b/.test(s))||'').slice(0,2),city=parts.length>2?parts[parts.length-3]:parts[1];
      const want=[city,STATES[st]].filter(Boolean).map(s=>s.toLowerCase());
      const api='https://en.wikipedia.org/w/api.php?action=query&format=json&origin=*&redirects=1&prop=pageimages|description|info&inprop=url&piprop=name&titles='+encodeURIComponent(title);
      const r=await (await fetch(api)).json();const pg=Object.values((r.query||{}).pages||{})[0];
      if(!pg||pg.missing!==undefined||!pg.pageimage||!pg.description)return null;
      if(!want.some(w=>pg.description.toLowerCase().includes(w)))return null;
      const c=await (await fetch('https://commons.wikimedia.org/w/api.php?action=query&format=json&origin=*&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=640&titles='+encodeURIComponent('File:'+pg.pageimage))).json();
      const f=Object.values((c.query||{}).pages||{})[0];const ii=f&&f.imageinfo&&f.imageinfo[0];
      if(!ii||f.missing!==undefined)return null;
      const md=ii.extmetadata||{},lic=(md.LicenseShortName&&md.LicenseShortName.value)||'';
      if(!lic||/fair|non-free|copyrighted/i.test(lic)||!/cc|public domain|pd|gfdl|no restrictions/i.test(lic))return null;
      const strip=s=>{const d=document.createElement('div');d.innerHTML=s||'';return (d.textContent||'').replace(/\s+/g,' ').trim()};
      const out={src:ii.thumburl||ii.url,page:ii.descriptionurl,article:pg.fullurl,title:pg.title,artist:strip(md.Artist&&md.Artist.value).slice(0,80)||'Unknown author',license:lic,licenseUrl:(md.LicenseUrl&&md.LicenseUrl.value)||''};
      if(!/^https:\/\/upload\.wikimedia\.org\//.test(out.src))return null;
      try{sessionStorage.setItem('cu:'+realWorld,JSON.stringify(out))}catch(e){}
      return out;
    })().catch(()=>null);
    photos.set(realWorld,p);return p;
  }

  const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  // mounts the picture block: opts {it,color,kind,atlas,world,view,approx,compact}
  // Items may include referenceImage plus referenceSource, referenceCredit, and referenceLicense.
  let pref=null;try{pref=localStorage.getItem('la:cuview')}catch(e){}
  function reference(it){
    if(!it||typeof it.referenceImage!=='string'||!it.referenceImage.trim())return null;
    try{const u=new URL(it.referenceImage,location.href);if(u.protocol!=='https:'&&u.origin!==location.origin)return null;
      return {src:u.href,source:it.referenceSource||'',credit:it.referenceCredit||'',license:it.referenceLicense||''}}
    catch(e){return null}
  }
  function figure(el,opts){
    const tok={};el._cu=tok;const ref=reference(opts.it);let view=opts.view||pref||'3d';
    if(view==='reference'&&!ref)view='3d';
    const credit=opts.kind==='tiles'?'Illustrative close-up drawn from the GTADB community map (CC BY 4.0).':'Illustrative close-up drawn from this site’s map data.';
    el.innerHTML=`<div class="cu-fig"><div class="cu-img" role="img" aria-label="Close-up picture of ${esc(opts.it.name)}"><span class="cu-load">Drawing close-up…</span></div>
      <div class="cu-tabs" role="group" aria-label="Picture view"><button data-v="3d">3D</button><button data-v="top">Top</button>${ref?'<button data-v="reference">In-game</button>':''}</div></div>
      <p class="cu-note"></p><div class="cu-photo" hidden></div>`;
    const box=el.querySelector('.cu-img'),note=el.querySelector('.cu-note');
    const draw=async()=>{el.querySelectorAll('.cu-tabs button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===view));
      if(view==='reference'&&ref){
        box.innerHTML=`<a class="cu-reference-link" href="${esc(ref.src)}" target="_blank" rel="noopener" aria-label="Open full-size in-game reference for ${esc(opts.it.name)}"><img src="${esc(ref.src)}" alt="In-game reference image for ${esc(opts.it.name)}" loading="lazy"></a>`;
        const by=[ref.credit,ref.license].filter(Boolean).join(' · '),source=ref.source?` Source: ${ref.source}.`:'';
        note.textContent=`In-game reference image.${by?' '+by+'.':''}${source}`;return;
      }
      note.textContent=credit+(opts.approx?' The pin is approximate, so this may not be the exact building.':'');
      try{const c=await shot(Object.assign({},opts,{view}));if(el._cu!==tok)return;box.innerHTML='';const im=c.cloneNode();im.getContext('2d').drawImage(c,0,0);box.appendChild(im)}
      catch(e){console.error(e);if(el._cu===tok)box.innerHTML='<span class="cu-load">The close-up could not be drawn.</span>'}};
    el.querySelectorAll('.cu-tabs button').forEach(b=>b.onclick=e=>{e.stopPropagation();view=b.dataset.v;pref=view;try{localStorage.setItem('la:cuview',view)}catch(e){}draw()});
    draw();
    if(!opts.compact&&opts.it.realWorld)photo(opts.it.realWorld).then(p=>{if(!p||el._cu!==tok)return;const ph=el.querySelector('.cu-photo');ph.hidden=false;
      ph.innerHTML=`<figure><img src="${esc(p.src)}" alt="${esc(p.title)}, the real-world place this spot is based on" loading="lazy" referrerpolicy="no-referrer"><figcaption>Real-world inspiration: <a href="${esc(p.article)}" target="_blank" rel="noopener">${esc(p.title)}</a>. Photo <a href="${esc(p.page)}" target="_blank" rel="noopener">${esc(p.artist)}</a>, ${p.licenseUrl?`<a href="${esc(p.licenseUrl)}" target="_blank" rel="noopener">${esc(p.license)}</a>`:esc(p.license)}, via Wikimedia Commons. Not the in-game building.</figcaption></figure>`});
  }
  // nearest visible pin to the map centre in 2D (screen px), or to a world point in 3D
  function near2d(map,items,maxPx){const c=map.getSize().divideBy(2);let best=null,bd=1e9;
    for(const it of items){const p=map.latLngToContainerPoint([it.y,it.x]);const d=p.distanceTo(c)+(it.cat==='landmarks'?25:0);if(d<bd){bd=d;best=it}}
    return bd<=maxPx?best:null}
  function nearWorld(items,x,y,r){let best=null,bd=1e18;for(const it of items){const d=Math.hypot(it.x-x,it.y-y)+(it.cat==='landmarks'?r*.3:0);if(d<bd){bd=d;best=it}}return bd<=r?best:null}
  window.Closeup={shot,figure,photo,near2d,nearWorld,clear:()=>cache.clear()};
})();
