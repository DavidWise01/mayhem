const {JSDOM,VirtualConsole}=require('/home/claude/jsd/node_modules/jsdom'); const fs=require('fs');
function load(file,url,after){ const html=fs.readFileSync(file,'utf8'); const errors=[]; const vc=new VirtualConsole(); vc.on('jsdomError',e=>errors.push(e.message)); vc.on('error',e=>errors.push(String(e)));
  const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url,virtualConsole:vc,
  beforeParse(w){ const ctx=()=>new Proxy({},{get(t,k){ if(k in t) return t[k]; if(/^create|^get/.test(k)) return ()=>({addColorStop(){},data:new Uint8ClampedArray(64*64*4)}); return ()=>{}; },set(t,k,v){t[k]=v;return true;}});
    w.HTMLCanvasElement.prototype.getContext=function(){ return this.__c||(this.__c=ctx()); };
    w.IntersectionObserver=class{ constructor(cb){} observe(){} unobserve(){} disconnect(){} };
    w.matchMedia=()=>({matches:false,addEventListener(){}}); w.Element.prototype.animate=function(){ return {}; }; w.Element.prototype.scrollIntoView=function(){};
    if(!w.crypto.subtle) w.crypto.subtle=globalThis.crypto.subtle; w.TextEncoder=TextEncoder; } });
  return new Promise(r=>setTimeout(()=>{ after(dom.window,dom.window.document,errors); r(); },1500)); }
(async()=>{
 await load('/home/claude/mayhem/repo/spheres/qcd/jacobi-sphere.html','https://davidwise01.github.io/mayhem/spheres/qcd/jacobi-sphere.html',(w,d,E)=>{
   console.log('SPHERE proof:', d.getElementById('proof').textContent.slice(0,140)); console.log('  matrix cells', d.querySelectorAll('#mat span').length, '| stat:', d.getElementById('stat').textContent.slice(0,80)); console.log('  ELI5 chars', d.querySelector('.eli5').textContent.length, '| errors', E.length, E.slice(0,2)); });
 await load('/home/claude/mayhem/repo/index.html','https://davidwise01.github.io/mayhem/',(w,d,E)=>{
   console.log('HUB v0 proof:', d.getElementById('proof').textContent.slice(0,100));
   console.log('  ocho:', (d.getElementById('erisProof')||{}).textContent?.slice(0,40), '| cards', d.querySelectorAll('li.card').length, '| family heads', d.querySelectorAll('li.famhead').length);
   const wing=d.getElementById('qcd-wing'); console.log('  wing present', !!wing, '| before atlas', wing&&wing.nextElementSibling&&wing.nextElementSibling.id);
   console.log('  qcd proof:', d.getElementById('qcd-proof').textContent.slice(0,90)); console.log('  read:', d.getElementById('qcd-read').textContent, '| spheres', d.querySelectorAll('#qcd-spheres a').length, d.querySelector('#qcd-spheres a').getAttribute('href'));
   console.log('  errors', E.length, E.slice(0,3)); });
 process.exit(0); })();
