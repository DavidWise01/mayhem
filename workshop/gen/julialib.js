// JULIA_LIB: thirteen pages on Julia sets, and the fourteenth (the preimage swarm: agents each running the map backwards with a coin flip, whose crowd traces the Julia set; all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const JULIA_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  function esc(x,y,cx,cy,maxit=300){ for(let n=0;n<maxit;n++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(x*x+y*y>4) return n+1; } return 0; }
  function csqrt(x,y){ const r=Math.hypot(x,y), a=Math.sqrt((r+x)/2), b=Math.sign(y||1)*Math.sqrt(Math.max(0,(r-x)/2)); return [a,b]; }
  function grid(cx,cy,N=150,maxit=200,L=1.8){ const g=new Uint16Array(N*N); for(let j=0;j<N;j++) for(let i=0;i<N;i++) g[j*N+i]=esc(-L+2*L*(i+.5)/N,-L+2*L*(j+.5)/N,cx,cy,maxit); return g; }
  // 1 c = 0: the unit circle
  function checkCircle(c=[0,0]){ const R=lcg(1); for(let i=0;i<3000;i++){ const r=2*R(), a=TAU*R(), x=r*Math.cos(a), y=r*Math.sin(a), e=esc(x,y,c[0],c[1],2000); if(r<.999&&e!==0) throw Error('a point inside the circle escaped (r = '+r.toFixed(3)+')'); if(r>1.001&&e===0) throw Error('a point outside stayed (r = '+r.toFixed(3)+')'); }
    return 'with c = 0 the map is plain squaring, and the Julia set is exactly the unit circle: of 3,000 random points, every one inside (|z| < 0.999) shrinks to 0 and every one outside (|z| > 1.001) runs off within 2,000 steps; the circle is the knife edge between'; }
  // 2 the basilica, c = −1
  function checkBasilica(f=esc){ const R=lcg(2); let n=0; for(let i=0;i<3000;i++){ let x=-1.6+3.2*R(), y=-1+2*R(); if(f(x,y,-1,0,400)!==0) continue; for(let k=0;k<4000;k++){ const nx=x*x-y*y-1; y=2*x*y; x=nx; } const d=Math.min(Math.hypot(x,y),Math.hypot(x+1,y)); if(!(d<=1e-9)) throw Error('a bounded point did not fall into 0 ↔ −1'); n++; }
    const a=(1-Math.sqrt(5))/2; if(!(Math.abs(2*a)>1)) throw Error('α should repel'); if(n<300) throw Error('too few bounded points');
    return 'the basilica, c = −1: 0 ↦ −1 ↦ 0 is a loop that pulls in everything (multiplier 0); all '+n+' bounded points of 3,000 random starts fall into it, while the fixed point α = (1 − √5)/2, where the bulbs pinch together, pushes away (multiplier |2α| = '+Math.abs(2*a).toFixed(3)+')'; }
  // 3 the dendrite, c = i: no inside at all
  function checkDendrite(f=grid){ const cnt=(cx,cy,m)=>{ const g=f(cx,cy,200,m); let s=0; for(const v of g) if(v===0) s++; return s; }; const d=[8,12,20,50].map(m=>cnt(0,1,m)), b=[12,50].map(m=>cnt(-1,0,m));
    if(!(d[0]>500&&d[1]<d[0]&&d[2]<d[1]&&d[3]<.01*d[0])) throw Error('dendrite cells '+d); if(!(b[1]>.9*b[0])) throw Error('control: basilica lost its inside '+b);
    return 'the dendrite, c = i: allow more steps and the “filled” cells keep vanishing ('+d.join(' → ')+' of 40,000 at 8, 12, 20, 50 steps), because the set has no inside, only branches of zero width; the basilica (control) keeps '+b.join(' → ')+'; and 0 ↦ i ↦ −1 + i ↦ −i ↦ −1 + i … never settles'; }
  // 4 Cantor dust: c outside the Mandelbrot set
  function checkDust(f=grid){ const c=[-.8,.25]; if(esc(0,0,...c,2000)===0) throw Error('picked c inside'); const n=m=>{ let s=0; for(const v of f(...c,200,m)) if(v===0) s++; return s; }; const a=n(20), b=n(200);
    if(!(b<a/20&&b<80)) throw Error('dust not thinning: '+a+' → '+b); return 'c = −0.8 + 0.25i lies just outside the Mandelbrot set (0 escapes after '+esc(0,0,...c,2000)+' steps), so its Julia set is Cantor dust: points scattered with nothing in between; cells still standing fall from '+a+' at 20 steps to '+b+' at 200 (of 40,000), heading to zero area'; }
  // 5 the airplane: the real slice
  function checkAirplane(c=-1.7548776662466927){ if(Math.abs(c**3+2*c*c+c+1)>1e-12) throw Error('not the airplane parameter'); const b=(1+Math.sqrt(1-4*c))/2;
    let x=0; const O=[]; for(let i=0;i<3;i++){ x=x*x+c; O.push(x); } if(Math.abs(O[2])>1e-10) throw Error('0 does not return in 3 steps');
    for(const s of [-1,1]){ if(esc(s*(b-1e-6),0,c,0,5000)!==0) throw Error('just inside ±β escaped'); if(esc(s*(b+1e-3),0,c,0,5000)===0) throw Error('just outside ±β stayed'); }
    return 'the airplane, c = '+c.toFixed(6)+' (the real root of c³ + 2c² + c + 1): 0 ↦ c ↦ c² + c ↦ 0, a loop of three that pulls in every inside point; on the real line the filled set is exactly the interval [−β, β], β = (1 + √(1 − 4c))/2 = '+b.toFixed(6)+': in a hair inside, out a hair outside'; }
  // 6 the Green's function: G(z² + c) = 2G(z)
  function green(x,y,cx,cy){ let n=0; while(x*x+y*y<1e16&&n<400){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; n++; } return n>=400?0:Math.log(Math.hypot(x,y))/2**n; }
  function checkGreen(f=green){ const R=lcg(6); let worst=0; for(const [cx,cy] of [[-1,0],[0,1],[.3,0],[-.12,.75]]) for(let i=0;i<300;i++){ const r=1.5+2*R(), a=TAU*R(), x=r*Math.cos(a), y=r*Math.sin(a); const g1=f(x*x-y*y+cx,2*x*y+cy,cx,cy), g0=f(x,y,cx,cy); if(!g0) continue; worst=Math.max(worst,Math.abs(g1-2*g0)/g0); }
    if(worst>1e-6) throw Error('G(f(z)) ≠ 2G(z): '+worst); for(const r of [1.3,2,5]) if(Math.abs(f(r,0,0,0)-Math.log(r))>1e-12) throw Error('c = 0 should give log|z|');
    return 'the “height” G(z) = lim log|zₙ|/2ⁿ measures how fast a point escapes; one step of the map exactly doubles it, G(z² + c) = 2G(z), to '+worst.toExponential(1)+' at 1,200 points for four c, and for c = 0 it is just log|z|; the level lines of G are the glowing rings drawn around every Julia set (Böttcher, 1904)'; }
  // 7 one critical point, at most one attracting cycle
  function cycleOf(cx,cy){ let x=0,y=0; for(let i=0;i<6000;i++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; } const C=[[x,y]]; for(let p=1;p<=64;p++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(Math.hypot(x-C[0][0],y-C[0][1])<1e-9) return C; C.push([x,y]); } return null; }
  function checkOneCycle(cyc=cycleOf){ const R=lcg(7), out=[]; for(const [cx,cy] of [[-.2,.3],[-1,0],[-.122,.745],[-1.31,0],[.15,.35]]){ const C=cyc(cx,cy); if(!C) throw Error('no cycle at '+cx); let n=0;
      for(let i=0;i<400;i++){ let x=-1.8+3.6*R(), y=-1.8+3.6*R(); if(esc(x,y,cx,cy,500)!==0) continue; for(let k=0;k<8000;k++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; } if(Math.min(...C.map(p=>Math.hypot(p[0]-x,p[1]-y)))>1e-6) throw Error('a second attractor at c = '+cx); n++; } out.push(C.length+'-loop ('+n+' starts)'); }
    return 'z² + c has only one critical point, 0, so it can have at most one attracting loop, and that loop is the one 0 falls into (Fatou): for five c every random starting point that stays bounded ends up in the critical loop: '+out.join(', '); }
  // 8 the Siegel disc
  function checkSiegel(th=(Math.sqrt(5)-1)/2){ const cx=Math.cos(TAU*th)/2-Math.cos(2*TAU*th)/4, cy=Math.sin(TAU*th)/2-Math.sin(2*TAU*th)/4, zx=Math.cos(TAU*th)/2, zy=Math.sin(TAU*th)/2;
    let x=zx+.08, y=zy, turn=0, a0=Math.atan2(y-zy,x-zx), mx=0; const N=20000; for(let i=0;i<N;i++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; const a=Math.atan2(y-zy,x-zx); let d=a-a0; while(d<=-PI) d+=TAU; while(d>PI) d-=TAU; turn+=d; a0=a; mx=Math.max(mx,Math.hypot(x-zx,y-zy)); }
    const rot=((turn/TAU/N)%1+1)%1; if(Math.abs(rot-(Math.sqrt(5)-1)/2)>2e-3) throw Error('rotation '+rot); if(mx>.5) throw Error('orbit wandered '+mx); if(esc(zx+1.2,zy,cx,cy,3000)===0) throw Error('control: far point stayed');
    return 'the Siegel disc: at c = e^{2πiθ}/2 − e^{4πiθ}/4 with θ the golden ratio’s fraction 0.6180…, the fixed point neither pulls nor pushes; a point 0.08 away circles it for 20,000 steps on a closed curve (never further than '+mx.toFixed(3)+'), turning on average '+rot.toFixed(5)+' of a revolution per step, the golden fraction itself (Siegel, 1942)'; }
  // 9 the cauliflower: c = ¼, parabolic
  function checkCauli(c=.25){ let z=0; const N=1e6; for(let n=1;n<=N;n++) z=z*z+c; const v=N*(.5-z); if(Math.abs(v-1)>.02) throw Error('n(½ − zₙ) = '+v); if(esc(.5+1e-3,0,c,0,1e6)===0) throw Error('right of ½ should escape');
    return 'the cauliflower, c = ¼: the fixed point ½ has multiplier exactly 1, so orbits creep into it like 1/n instead of racing: after a million steps from 0, n·(½ − zₙ) = '+v.toFixed(4)+' → 1, while ½ + 0.001 escapes; at this c the inside is one big cauliflower with a cusp at ½'; }
  // 10 symmetry
  function checkSymmetry(f=(x,y,cx,cy)=>esc(-x,-y,cx,cy,200)){ const R=lcg(10); let wrong=0; for(let i=0;i<4000;i++){ const x=-1.8+3.6*R(), y=-1.8+3.6*R(), cx=-1.5+1.8*R(), cy=-1+2*R(), e=esc(x,y,cx,cy,200);
      if(e!==f(x,y,cx,cy)) throw Error('z ↦ −z changes the picture'); if(e!==esc(x,-y,cx,-cy,200)) throw Error('mirror broken'); if(e!==esc(-y,x,cx,cy,200)) wrong++; }
    if(wrong<400) throw Error('control: quarter turn should not be a symmetry');
    return 'every Julia set of z² + c looks the same turned half a circle (z and −z square to the same thing): escape counts agree at all 4,000 random (z, c); flipping both z and c upside down mirrors it exactly too; a quarter turn is not a symmetry (control: '+wrong+' of 4,000 differ)'; }
  // 11 box-counting dimension
  function boxDim(cx,cy){ const pts=[]; for(const N of [128,256,512]){ const L=1.8, g=grid(cx,cy,N,300,L); let b=0; for(let j=1;j<N-1;j++) for(let i=1;i<N-1;i++){ const k=j*N+i; if(g[k]!==0) continue; if(g[k-1]||g[k+1]||g[k-N]||g[k+N]) b++; } pts.push([Math.log(N),Math.log(b)]); }
    const [p,q,r]=pts; return ((q[1]-p[1])/(q[0]-p[0])+(r[1]-q[1])/(r[0]-q[0]))/2; }
  function checkDimension(f=boxDim){ const d0=f(0,0), d1=f(-1,0); if(!(d0>.95&&d0<1.08)) throw Error('circle dimension '+d0); if(!(d1>1.15&&d1<1.4&&d1>d0+.12)) throw Error('basilica dimension '+d1);
    return 'how crinkly is the edge? Count the boundary boxes at three grid sizes: the circle (c = 0) gives dimension '+d0.toFixed(3)+', a smooth curve’s 1, while the basilica’s edge gives '+d1.toFixed(3)+' (published estimates 1.27): more than a line, less than a sheet, a fractal'; }
  // 12 Brolin: preimages spread by the equilibrium measure (c = −2, arcsine law)
  function preimagesReal(w,depth){ let P=[w]; for(let d=0;d<depth;d++){ const Q=[]; for(const p of P){ const s=Math.sqrt(p+2); Q.push(s,-s); } P=Q; } return P; }
  function checkBrolin(f=preimagesReal){ const P=f(.3,14).sort((a,b)=>a-b), n=P.length; let ks=0, ku=0; P.forEach((x,i)=>{ const F=.5+Math.asin(Math.max(-1,Math.min(1,x/2)))/PI, U=(x+2)/4; ks=Math.max(ks,Math.abs(F-(i+.5)/n)); ku=Math.max(ku,Math.abs(U-(i+.5)/n)); });
    if(!(ks<.01)) throw Error('distance from arcsine '+ks); if(!(ku>.1)) throw Error('control: uniform fits too well');
    return 'run z ↦ z² − 2 backwards 14 times from 0.3: the 16,384 preimages pile up exactly as the arcsine law 1/(π√(4 − x²)) predicts, thick at the ends of [−2, 2] (largest gap '+ks.toFixed(4)+'), not evenly (gap from even '+ku.toFixed(3)+'): Brolin’s theorem (1965), preimages find the Julia set’s natural measure'; }
  // 13 the escape-radius lemma
  function checkRadius(Rr=(c)=>Math.max(2,Math.hypot(...c))){ const R=lcg(13); for(let i=0;i<20000;i++){ const c=[-3+6*R(),-3+6*R()], rad=Rr(c)*(1+1e-6+R()*.5), a=TAU*R(); let x=rad*Math.cos(a), y=rad*Math.sin(a), m=Math.hypot(x,y);
      for(let k=0;k<40;k++){ const nx=x*x-y*y+c[0]; y=2*x*y+c[1]; x=nx; const mm=Math.hypot(x,y); if(!(mm>m)) throw Error('|z| did not grow from radius '+rad.toFixed(3)); m=mm; if(m>1e100) break; } if(m<1e10) throw Error('did not escape'); }
    let z=1.6; for(let k=0;k<1000;k++) z=z*z-2; if(Math.abs(z)>2) throw Error('control broke');
    return 'the rule every Julia picture relies on: once |z| > max(2, |c|), each step makes |z| strictly bigger and it never comes back; tested at 20,000 random (z, c) for 40 steps each; and the rule is tight: at |z| = 1.6 < 2 with c = −2 the point stays in [−2, 2] for ever (control)'; }
  // 14 the preimage swarm
  function swarm({c=[-1,0],agents=3000,steps=60,R,coin=true,N=160}){ const L=1.8, g=grid(c[0],c[1],N,300,L), bd=new Uint8Array(N*N); let nb=0;
    for(let j=1;j<N-1;j++) for(let i=1;i<N-1;i++){ const k=j*N+i; if(g[k]===0&&(g[k-1]||g[k+1]||g[k-N]||g[k+N])){ bd[k]=1; nb++; } }
    const hit=new Uint8Array(N*N), A=[...Array(agents)].map(()=>[-1.6+3.2*R(),-1.6+3.2*R()]);
    for(let s=0;s<steps;s++) for(const a of A){ const [u,v]=csqrt(a[0]-c[0],a[1]-c[1]), sg=coin?(R()<.5?1:-1):1; a[0]=sg*u; a[1]=sg*v; if(s>=20){ const i=Math.floor((a[0]+L)/(2*L)*N), j=Math.floor((a[1]+L)/(2*L)*N); for(let dj=-1;dj<=1;dj++) for(let di=-1;di<=1;di++){ const k=(j+dj)*N+i+di; if(k>=0&&k<N*N) hit[k]=1; } } }
    let cov=0; for(let k=0;k<N*N;k++) if(bd[k]&&hit[k]) cov++; return {cov:cov/nb,nb,A}; }
  function checkSwarm(f=swarm){ let on=0, off=0; for(let s=0;s<2;s++){ on+=f({R:lcg(80+s)}).cov; off+=f({R:lcg(80+s),coin:false}).cov; } on/=2; off/=2;
    if(!(on>.85)) throw Error('swarm covered only '+(on*100).toFixed(0)+'% of the edge'); if(!(off<.1)) throw Error('control: coinless agents covered '+(off*100).toFixed(0)+'%');
    return 'the preimage swarm: 3,000 agents each run the basilica map backwards, z ↦ ±√(z + 1), tossing a coin for the sign; none knows the shape, yet together they light up '+(on*100).toFixed(0)+'% of the Julia set’s edge; agents that always take the same sign (control) all crowd onto one point and light '+(off*100).toFixed(1)+'%'; }
  const CHECKS=[['1','checkCircle'],['2','checkBasilica'],['3','checkDendrite'],['4','checkDust'],['5','checkAirplane'],['6','checkGreen'],['7','checkOneCycle'],['8','checkSiegel'],['9','checkCauli'],['10','checkSymmetry'],['11','checkDimension'],['12','checkBrolin'],['13','checkRadius']];
  const API={PI,TAU,lcg,esc,csqrt,grid,checkCircle,checkBasilica,checkDendrite,checkDust,checkAirplane,green,checkGreen,cycleOf,checkOneCycle,checkSiegel,checkCauli,checkSymmetry,boxDim,checkDimension,preimagesReal,checkBrolin,checkRadius,swarm,checkSwarm,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const sw=checkSwarm();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+sw+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=JULIA_LIB;
