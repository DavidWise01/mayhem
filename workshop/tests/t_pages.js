// Each new sphere page, run against a stand-in DOM: seal + LIT check pass, and 900 frames draw with no errors or NaN.
const fs=require('fs'),vm=require('vm'),path='/home/claude/mayhem/repo/spheres/stewards/';
(async()=>{ for(const f of fs.readdirSync(path)){ const s=fs.readFileSync(path+f,'utf8'), js=s.match(/<script>([\s\S]*?)<\/script>/)[1];
  let nan=0, raf=[]; const gctx=new Proxy({},{get(t,k){ if(k in t) return t[k]; if(/^create/.test(k)) return ()=>({addColorStop(){}}); return (...a)=>{ if(a.some(x=>typeof x==='number'&&!Number.isFinite(x))) nan++; }; },set(t,k,v){t[k]=v;return true;}});
  const els={proof:{innerHTML:''},stat:{textContent:''},sim:{clientWidth:900,clientHeight:560,width:0,height:0,getContext:()=>gctx}};
  const ctx={console,Math,JSON,Number,Object,Array,String,Set,Uint8Array,TextEncoder,crypto:globalThis.crypto,devicePixelRatio:2,location:{search:''},addEventListener(){},
    matchMedia:()=>({matches:false}),requestAnimationFrame:cb=>raf.push(cb),document:{hidden:false,getElementById:id=>els[id],body:{classList:{add(){}}}}};
  vm.createContext(ctx); let err=''; try{ vm.runInContext(js,ctx); await new Promise(r=>setTimeout(r,50)); for(let i=0;i<900;i++){ const q=raf.splice(0); q.forEach(cb=>cb()); } }catch(e){ err=e.message; }
  console.log(f.padEnd(24), (els.proof.innerHTML.match(/class="t (\w+)"/)||[])[1]||'?', '| frames ok:', !err, err, '| NaN', nan, '|', els.stat.textContent.slice(0,70)); } })();
