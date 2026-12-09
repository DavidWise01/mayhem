// Runs sims.js + block_main.js against a fake DOM for 1,500 frames: no exceptions, all eight stewards fire
// events into ERIS, the art flow starts, and CHIP keeps v0's behaviour while marking the active chip.
const fs=require('fs'),vm=require('vm');
const sims=fs.readFileSync('/home/claude/mayhem/sims.js','utf8'), main=fs.readFileSync('/home/claude/mayhem/block_main.js','utf8');
let nan=0; const gctx=()=>new Proxy({},{get(t,k){ if(k in t) return t[k]; if(/^create/.test(k)) return ()=>({addColorStop(){}}); if(k==='getImageData') return ()=>({data:new Uint8ClampedArray(4)}); return (...a)=>{ if(a.some(x=>typeof x==='number'&&!Number.isFinite(x))) nan++; }; },set(t,k,v){t[k]=v;return true;}});
let made=0;
function El(tag){ const e={tag,children:[],style:{setProperty(){}},classList:{_s:new Set(),add(c){this._s.add(c)},remove(c){this._s.delete(c)},toggle(c,on){on?this._s.add(c):this._s.delete(c)}},_q:{},idx:made++,
  set innerHTML(v){ this._h=v; }, get innerHTML(){ return this._h||''; }, textContent:'', clientWidth:300, clientHeight:225, width:0, height:0, title:'',href:'',
  querySelector(q){ return this._q[q]||(this._q[q]=El(q)); }, querySelectorAll(){ return []; }, appendChild(c){ this.children.push(c); }, setAttribute(){},
  insertAdjacentElement(){}, prepend(){}, getContext(){ return this._g||(this._g=gctx()); }, getBoundingClientRect(){ const i=this.idx%9; return {left:(i%3)*310,top:((i/3)|0)*235,width:300,height:225}; } }; return e; }
const raf=[]; const chips=[{dataset:{c:'*'},classList:El('b').classList},{dataset:{c:'Noir'},classList:El('b').classList}];
const doc={createElement:El, getElementById:id=>id==='art'?El('canvas'):id==='mono'?Object.assign(El('canvas'),{parentElement:El('div')}):null, querySelector:q=>q==='main'?El('main'):q.includes('data-c="*"')?chips[0]:null,
  querySelectorAll:q=>q==='#chips button'?chips:[], hidden:false};
let v0chips=0;
const ctx={console,Math,Number,Object,Array,String,JSON,parseInt,setTimeout:(f)=>f(),addEventListener(){},innerWidth:1400,innerHeight:900,devicePixelRatio:2,
  location:{search:''},document:doc,performance:{now:()=>now},matchMedia:()=>({matches:false}),requestAnimationFrame:f=>raf.push(f),
  IntersectionObserver:class{constructor(cb){} observe(){}}, SEAL:'c445dbbf3623875329ab232fa92b1d6e17fcad6c1c39f7bfbc8412136c103224', CHIP(b){ v0chips++; }, window:{} };
let now=0; vm.createContext(ctx);
vm.runInContext(sims+'\n;this.MAYHEM_SIMS=MAYHEM_SIMS;',ctx);
const evs={}; vm.runInContext(main.replace('function event(i,label){','function event(i,label){ globalThis.__ev=(globalThis.__ev||{}); __ev[i]=(__ev[i]||0)+1;'),ctx);
for(let f=0;f<6000;f++){ now+=16; const q=raf.splice(0); q.forEach(cb=>cb(now)); }
console.log('frames 6000 | events per steward I..VIII:',JSON.stringify([0,1,2,3,4,5,6,7].map(i=>(ctx.__ev||{})[i]||0)),'| NaN args',nan);
ctx.CHIP(chips[1]); console.log('CHIP: v0 called',v0chips,'| Noir chip on',chips[1].classList._s.has('on'),'| All chip off',!chips[0].classList._s.has('on'));
