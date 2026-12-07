// Relationship heart icons for GTA 6, drawn as our own SVGs to match how guides describe the in-game icons:
// 1 Running on Empty = broken purple heart, 2 Not So Hot = half-broken purple-to-pink heart,
// 3 Crazy in Love = whole pink heart, 4 Hot Together = pink heart in flames.
// Pop-ups: 'up' pink heart with a plus, 'down' broken purple heart with a minus, 'big' flaming heart with a plus.
(function(){
let n=0;
const H='M16 28.5c-.4 0-.8-.2-1.1-.4C9.6 23.9 3.5 18.9 3.5 12.6 3.5 8.7 6.5 5.7 10.2 5.7c2.4 0 4.5 1.3 5.8 3.2 1.3-1.9 3.4-3.2 5.8-3.2 3.7 0 6.7 3 6.7 6.9 0 6.3-6.1 11.3-11.4 15.5-.3.2-.7.5-1.1.5z';
const LEFT='M0 0H16V8.9l-2.2 4.3 3.4 3.1-2.8 4 2.2 3.6L16 28.5V32H0z';
const PURPLE=['#c9a6ff','#8f5fe0'],PINK=['#ff8cc6','#ff2e88'];
function grad(id,a,b,x2='0',y2='1'){return `<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`}
const shine=`<path d="M8.6 10.2c.6-1.6 2-2.5 3.4-2.3" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.6" stroke-linecap="round"/>`;
const outline=`<path d="${H}" fill="none" stroke="#2a1840" stroke-opacity=".35" stroke-width=".8"/>`;
function badge(sign){const c=sign==='+'?'#22c55e':'#ef4444';return `<g><circle cx="26.5" cy="25.5" r="5.2" fill="${c}" stroke="#fff" stroke-width="1.2"/><path d="M23.9 25.5h5.2${sign==='+'?'M26.5 22.9v5.2':''}" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></g>`}
function svg(kind,label){
  const id='hx'+(++n);let body='',vb='-1 -1 34 34';
  if(kind===1||kind==='down'){
    // broken: two halves pulled apart along a zigzag crack
    body=`<defs>${grad(id+'g',...PURPLE)}<clipPath id="${id}l"><path d="${LEFT}"/></clipPath><clipPath id="${id}r"><path d="M16 0H32V32H16V28.5L13.8 24.9 16.6 20.9 13.2 17.8 15.4 13.5 16 8.9z"/></clipPath></defs>
     <g transform="translate(-1.7 .5) rotate(-8 9 18)"><g clip-path="url(#${id}l)"><path d="${H}" fill="url(#${id}g)"/>${outline}</g></g>
     <g transform="translate(1.7 .5) rotate(8 23 18)"><g clip-path="url(#${id}r)"><path d="${H}" fill="url(#${id}g)"/>${outline}</g></g>`;
    if(kind==='down')body+=badge('-');
  }else if(kind===2){
    // half broken: purple-to-pink, crack runs from the top dip about halfway down
    body=`<defs>${grad(id+'g',PURPLE[0],PINK[1],'1','1')}</defs><path d="${H}" fill="url(#${id}g)"/>${outline}${shine}
     <path d="M16 8.9l-2.2 4.3 3.4 3.1-2.1 3" fill="none" stroke="#2a1840" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>`;
  }else if(kind===3||kind==='up'){
    body=`<defs>${grad(id+'g',...PINK)}</defs><path d="${H}" fill="url(#${id}g)"/>${outline}${shine}`;
    if(kind==='up')body+=badge('+');
  }else if(kind===4||kind==='big'){
    // flaming: flames rise around the top of a pink heart and burn inside it
    vb='-2 -5 36 37';
    body=`<defs>${grad(id+'g',...PINK)}${grad(id+'f','#fff176','#ff6a00')}${grad(id+'i','#ffe082','#ff7a1a')}</defs>
     <path d="M4.2 13.5C2.6 9.4 4.4 5.2 6.9 2.9c-.2 2 .6 3.4 1.8 4.2.2-3.4 2-6.2 4.6-7.4-.6 2.3.2 4.3 1.6 5.6C15.4 3 17 1.1 18.9-.6c-.1 2.6 1 4.4 2.4 5.6.6-1.9 1.8-3.2 3.3-3.9-.3 1.9.3 3.3 1.5 4.3 1.6-1.1 2.6-2.6 3-4.1 1.8 3 2.3 7.4.6 12.2z" fill="url(#${id}f)"/>
     <path d="${H}" fill="url(#${id}g)"/>${outline}
     <path d="M16 25.2c-3 0-5.2-2.2-5.2-5 0-2.3 1.4-3.8 2.6-5.2.1 1.4.8 2.3 1.6 2.7-.2-2.3.9-4.2 2.6-5.5-.3 1.8.4 3.1 1.5 4 .4-.9 1-1.5 1.7-1.9.4 1.1 1.2 2.6 1.2 4.6 0 3.3-2.6 6.3-6 6.3z" fill="url(#${id}i)" opacity=".95"/>`;
    if(kind==='big')body+=badge('+');
  }
  return `<svg class="heart-ic" viewBox="${vb}" width="1em" height="1em" role="img" aria-label="${(label||'').replace(/"/g,'&quot;')}">${body}</svg>`;
}
const NAMES={1:'Running on Empty',2:'Not So Hot',3:'Crazy in Love',4:'Hot Together'};
window.Hearts={svg,NAMES};
})();
