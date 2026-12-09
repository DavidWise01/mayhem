// The real Mayhem index.html (all v0 scripts + both appended blocks) in jsdom: self-check stamps, ocho built,
// families grouped, filters and search work, new cards present, no uncaught errors.
const {JSDOM,VirtualConsole}=require('/home/claude/jsd/node_modules/jsdom');
const fs=require('fs'); const html=fs.readFileSync('/home/claude/mayhem/repo/index.html','utf8');
const errors=[]; const vc=new VirtualConsole(); vc.on('jsdomError',e=>errors.push(e.message)); vc.on('error',e=>errors.push(String(e)));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'https://davidwise01.github.io/mayhem/',virtualConsole:vc,
  beforeParse(w){ const ctx=()=>new Proxy({},{get(t,k){ if(k in t) return t[k]; if(/^create|^get/.test(k)) return ()=>({addColorStop(){},data:new Uint8ClampedArray(64*64*4)}); return ()=>{}; },set(t,k,v){t[k]=v;return true;}});
    w.HTMLCanvasElement.prototype.getContext=function(){ return this.__c||(this.__c=ctx()); };
    w.IntersectionObserver=class{ constructor(cb){} observe(){} unobserve(){} disconnect(){} };
    w.matchMedia=()=>({matches:false,addEventListener(){}}); w.Element.prototype.animate=function(){ return {}; }; w.Element.prototype.scrollIntoView=function(){};
    if(!w.crypto.subtle) w.crypto.subtle=globalThis.crypto.subtle; w.TextEncoder=TextEncoder; } });
const w=dom.window, d=w.document;
setTimeout(()=>{
  const proof=d.getElementById('proof'), ep=d.getElementById('erisProof');
  console.log('v0 proof   :', proof&&proof.textContent.slice(0,110));
  console.log('ocho proof :', ep&&ep.textContent.slice(0,70), '| ocho cells', d.querySelectorAll('#eris .oc').length);
  const A=w.ERIS_ATLAS; console.log('cards', d.querySelectorAll('li.card').length, '| new', d.querySelectorAll('li.card.new').length, '| family heads', d.querySelectorAll('li.famhead').length, '| v0 chips hidden but present', !!d.getElementById('chips'));
  console.log('heads:', [...d.querySelectorAll('li.famhead')].map(h=>h.textContent).join(' | '));
  const vis=()=>[...d.querySelectorAll('li.card')].filter(li=>li.style.display!=='none').length;
  const click=sel=>d.querySelector(sel).dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  click('#atlas button[data-fam="art"]'); console.log('family Art series ->', vis());
  click('#atlas button[data-cat="Noir"]'); console.log('category Noir ->', vis());
  click('#atlas button[data-act="all"]'); const q=d.querySelector('#atlas input'); q.value='pendulum'; q.dispatchEvent(new w.Event('input')); console.log('search "pendulum" ->', vis(), [...d.querySelectorAll('li.card')].filter(li=>li.style.display!=='none').map(li=>li.querySelector('b').textContent).slice(0,6).join(' / '));
  q.value=''; q.dispatchEvent(new w.Event('input')); console.log('cleared ->', vis());
  const firstCards=[...d.querySelectorAll('ul.grid > li')].slice(0,4).map(li=>li.className+':'+(li.dataset.cat||li.textContent.slice(0,20))); console.log('top of grid:', firstCards.join(' | '));
  console.log('uncaught errors:', errors.length, errors.slice(0,3));
  process.exit(0); },1500);
