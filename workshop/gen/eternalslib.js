// ETERNALS_LIB: thirteen things that never change, re-proved on every visit. (The word read literally; no comic-book characters.)
// π by the AGM · e^{iπ} = −1 · e from uniform draws · the Dottie number · ∫e^{−x²} = √π · Khinchin's constant · Conway's constant · Kaprekar's 6174
// the fine-structure constant · c = 1/√(μ0ε0) · the Rydberg constant · the spacetime interval · a reversible automaton that forgets nothing.
// The fourteenth: memories that persist (a Hopfield network) against random wiring; a blind colony rejected; the cumulative ledger.
const ETERNALS_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };

  // 1 · π by the arithmetic-geometric mean (Gauss-Legendre), against Machin's formula, in 210-digit integers
  const DIG=210n, SC=10n**DIG;
  function isqrt(n){ if(n<2n) return n; let x=1n<<BigInt((n.toString(2).length+1)>>1); while(true){ const y=(x+n/x)>>1n; if(y>=x) return x; x=y; } }
  function atanInv(x){ const X=BigInt(x), X2=X*X; let term=SC/X, s=term, k=1n, sign=-1n; while(term!==0n){ term/=X2; const t=term/(2n*k+1n); if(t===0n) break; s+=sign*t; sign=-sign; k++; } return s; }
  function machin(){ return 16n*atanInv(5)-4n*atanInv(239); }
  function agm(steps,keepT=true){ let a=SC, b=isqrt(SC*SC/2n), t=SC/4n, p=1n; const out=[];
    for(let i=0;i<steps;i++){ const an=(a+b)/2n; b=isqrt(a*b); if(keepT) t=t-p*(a-an)*(a-an)/SC; a=an; p*=2n; out.push((a+b)*(a+b)/(4n*t)); } return out; }
  const agree=(x,y)=>{ const s=x.toString(), r=y.toString(); let i=0; while(i<s.length&&s[i]===r[i]) i++; return Math.max(0,i-1); };
  function checkAGM(keepT=true){ const ref=machin(), seq=agm(6,keepT).map(v=>agree(v,ref));
    if(!(seq[5]>=170&&seq.every((d,i)=>i===0||d>=1.8*seq[i-1]))) throw Error('the AGM gives '+seq.join(', ')+' correct digits, not doubling');
    return 'π by the arithmetic-geometric mean (Gauss 1809; Salamin and Brent, 1976): average two numbers, take the square root of their product, repeat; after each of six steps the estimate agrees with Machin\'s formula (computed independently, in 210-digit whole numbers) to '+seq.join(', ')+' decimal places: the number of correct digits roughly doubles every step'; }

  // 2 · e^{iπ} = −1: compound interest at an imaginary rate
  function checkEuler(imag=true){ const k=20, n=2**k; let re=1, im=imag?Math.PI/n:0; if(!imag) re=1+Math.PI/n; for(let i=0;i<k;i++){ const r=re*re-im*im, j=2*re*im; re=r; im=j; } const dist=Math.hypot(re+1,im), pred=Math.PI*Math.PI/(2*n);
    if(!(dist<1e-5&&Math.abs(dist/pred-1)<0.01)) throw Error('(1 + iπ/n)^n lands at '+re.toFixed(4)+(im>=0?' + ':' − ')+Math.abs(im).toFixed(4)+'i, not at −1');
    return 'Euler\'s identity (1748): e^{iπ} = −1, seen as compound interest: multiply 1 by (1 + iπ/n) a million times (n = 2²⁰, by twenty squarings) and you arrive at '+re.toFixed(7)+(im>=0?' + ':' − ')+Math.abs(im).toExponential(2)+'i, '+dist.toExponential(2)+' from −1, exactly the π²/2n = '+pred.toExponential(2)+' the theory predicts; each tiny step turns the number a little, and π of turning is half a circle'; }

  // 3 · e: how many random numbers until the total passes 1?
  function checkDraws(limit=1){ const r=lcg(17), T=300000; let s=0; for(let k=0;k<T;k++){ let t=0,n=0; while(t<=limit){ t+=r(); n++; } s+=n; } const m=s/T; let ser=0, f=1; for(let n=0;n<25;n++){ if(n) f*=n; ser+=1/f; }
    if(!(Math.abs(m-Math.E)<0.01)) throw Error('on average '+m.toFixed(3)+' draws are needed, not e');
    return 'e from a game of chance: add random numbers between 0 and 1 until the total passes 1; over '+T.toLocaleString('en-US')+' games the average number of draws is '+m.toFixed(4)+' (e = '+Math.E.toFixed(4)+'), because the chance of still being under 1 after n draws is 1/n!, and 1 + 1 + 1/2 + 1/6 + … = '+ser.toFixed(15); }

  // 4 · the Dottie number: press cos on a calculator forever
  const DOTTIE=0.7390851332151607;
  function checkDottie(k=1){ const r=lcg(5); let worst=0; for(let i=0;i<60;i++){ let x=-10+20*r(); for(let j=0;j<400;j++) x=k*Math.cos(x); worst=Math.max(worst,Math.abs(x-(k===1?DOTTIE:x))); if(k!==1){ let y=x; for(let j=0;j<7;j++) y=k*Math.cos(y); worst=Math.max(worst,Math.abs(y-x)); } }
    if(!(worst<1e-12)) throw Error('the starting points do not settle on one number (spread '+worst.toExponential(2)+')');
    return 'the Dottie number: start anywhere from −10 to 10, press cos (in radians) again and again, and all 60 random starts end '+(worst===0?'exactly on':'within '+worst.toExponential(1)+' of')+' '+DOTTIE+', the one solution of cos x = x; cos pulls every point toward it (a contraction near the fixed point, slope −sin 0.739 = −0.674), so the number is the same for everyone, for ever'; }

  // 5 · ∫e^{−x²} dx = √π
  function checkGauss(half=false){ const f=x=>Math.exp(half?-x*x/2:-x*x), a=-9, b=9, n=4000, h=(b-a)/n; let s=f(a)+f(b); for(let i=1;i<n;i++) s+=(i%2?4:2)*f(a+i*h); const I=s*h/3;
    if(!(Math.abs(I-Math.sqrt(Math.PI))<1e-12)) throw Error('the area comes out at '+I.toFixed(12)+', not √π = '+Math.sqrt(Math.PI).toFixed(12));
    return 'the Gaussian integral (de Moivre 1733, Laplace 1774): the whole area under the bell curve e^{−x²} is '+I.toFixed(13)+' by Simpson\'s rule on 4,000 strips, against √π = '+Math.sqrt(Math.PI).toFixed(13)+': a curve with no π in it hides π in its area (square the integral, turn it into a circle, and π appears)'; }

  // 6 · Khinchin's constant: the geometric mean of continued-fraction terms of almost any number
  function bigRand(r,digits){ let s=String(1+Math.floor(r()*9)); while(s.length<digits) s+=String(Math.floor(r()*10)); return BigInt(s); }
  function cf(p,q){ const a=[]; while(q!==0n){ a.push(p/q); [p,q]=[q,p%q]; } return a; }
  function checkKhinchin(src='random'){ const r=lcg(23); let sl=0, n=0; for(let i=0;i<40;i++){ let a; if(src==='random'){ const q=bigRand(r,300); const p=bigRand(r,300)%q; a=cf(p,q).slice(1); } else { a=new Array(500).fill(1n); } for(const x of a.slice(0,-1)){ sl+=Math.log(Number(x)); n++; } } const K=Math.exp(sl/n);
    if(!(Math.abs(K-2.6854520)<0.08)) throw Error('the geometric mean of the terms is '+K.toFixed(3)+', not Khinchin\'s 2.685');
    return 'Khinchin\'s constant (1934): write almost any number as a continued fraction a₀ + 1/(a₁ + 1/(a₂ + …)) and the geometric mean of the terms tends to the same 2.68545…, whatever the number; for 40 random 300-digit fractions ('+n.toLocaleString('en-US')+' terms) it comes out at '+K.toFixed(3)+'; only rare special numbers escape (the golden ratio, all 1s, gives exactly 1)'; }

  // 7 · Conway's constant: look-and-say grows by λ = 1.303577…
  function say(s){ let o='', i=0; while(i<s.length){ let j=i; while(j<s.length&&s[j]===s[i]) j++; o+=(j-i)+s[i]; i=j; } return o; }
  function checkConway(seed='1'){ let s=seed; const L=[s.length]; for(let i=0;i<45;i++){ s=say(s); L.push(s.length); } const ratio=L[45]/L[44];
    if(!(Math.abs(ratio-1.303577269)<0.01)) throw Error('from "'+seed+'" the length grows by ×'+ratio.toFixed(4)+' a step, not 1.3036');
    let t='3'; const M=[1]; for(let i=0;i<45;i++){ t=say(t); M.push(t.length); }
    return 'Conway\'s constant (1986): read each look-and-say term aloud to get the next (1, 11, 21, 1211, 111221, …); the 45th term has '+L[45].toLocaleString('en-US')+' digits and the lengths grow by ×'+ratio.toFixed(5)+' a step (λ = 1.303577…, a root of a degree-71 polynomial); from 3 the ratio is ×'+(M[45]/M[44]).toFixed(5)+': every seed but 22 grows at the same rate'; }

  // 8 · Kaprekar's 6174: sort the digits, subtract, repeat
  function kap(n,D){ const s=String(n).padStart(D,'0').split('').sort(), lo=+s.join(''), hi=+s.reverse().join(''); return hi-lo; }
  function checkKaprekar(D=4){ const lo=10**(D-1), hi=10**D; const ends=new Map(); let most=0, hist={};
    for(let n=lo;n<hi;n++){ const s=String(n); if(new Set(s).size<2) continue; let x=n, k=0; const seen=new Set(); while(!seen.has(x)&&k<40){ seen.add(x); const y=kap(x,D); if(y===x) break; x=y; k++; } ends.set(x,(ends.get(x)||0)+1); most=Math.max(most,k); hist[k]=(hist[k]||0)+1; }
    if(!(ends.size===1&&ends.has(6174)&&most<=7)) throw Error('with '+D+' digits the numbers end at '+ends.size+' different places, not all at 6174');
    return 'Kaprekar\'s routine (1949): arrange a 4-digit number\'s digits largest-first and smallest-first and subtract; every one of the '+[...ends.values()][0].toLocaleString('en-US')+' four-digit numbers with at least two different digits reaches 6174 and stays there (7641 − 1467 = 6174), within '+most+' steps; how many take 0 to 7 steps: '+Object.keys(hist).sort((a,b)=>a-b).map(k=>hist[k]).join(', '); }

  // 9 · the fine-structure constant from the SI constants
  const E=1.602176634e-19, H=6.62607015e-34, C=299792458, EPS0=8.8541878128e-12, MU0=1.25663706212e-6, ME=9.1093837015e-31, MP=1.67262192369e-27;
  function checkAlpha(reduced=true){ const hb=reduced?H/(2*Math.PI):H, a=E*E/(4*Math.PI*EPS0*hb*C);
    if(!(Math.abs(1/a-137.036)<0.001)) throw Error('1/α comes out at '+(1/a).toFixed(3)+', not 137.036');
    return 'the fine-structure constant (Sommerfeld, 1916): α = e²/(4π ε₀ ħ c) from the electron\'s charge, Planck\'s constant, the speed of light and the vacuum permittivity gives 1/α = '+(1/a).toFixed(6)+': a pure number with no units, the same in every system of measurement, setting the strength of light\'s grip on matter'; }

  // 10 · c from electricity and magnetism
  function checkLight(mu0=MU0){ const c=1/Math.sqrt(mu0*EPS0);
    if(!(Math.abs(c-C)<1)) throw Error('1/√(μ₀ε₀) gives '+c.toFixed(0)+' m/s, not the speed of light');
    return 'Maxwell (1865): the speed of an electromagnetic wave is 1/√(μ₀ ε₀), built from two constants measured with coils and capacitors, and it comes out at '+c.toFixed(1)+' m/s, the speed of light ('+C.toLocaleString('en-US')+' m/s, exact by definition since 1983): light is electricity and magnetism chasing each other'; }

  // 11 · the Rydberg constant from α, and the red line of hydrogen
  function checkRydberg(reducedMass=true){ const a=E*E/(4*Math.PI*EPS0*(H/(2*Math.PI))*C), R=a*a*ME*C/(2*H), RH=reducedMass?R/(1+ME/MP):R, lam=1/(RH*(1/4-1/9))*1e9;
    if(!(Math.abs(lam-656.46)<0.05)) throw Error('the red hydrogen line comes out at '+lam.toFixed(3)+' nm');
    return 'the Rydberg constant (Rydberg 1888, explained by Bohr 1913): R∞ = α² mₑ c / 2h = '+R.toFixed(2)+' per metre; correcting for the proton\'s recoil and applying it to the jump from level 3 to 2 predicts hydrogen\'s red line at '+lam.toFixed(3)+' nm in vacuum (measured 656.46): the colour of every hydrogen glow in the universe, from the same few constants'; }

  // 12 · the spacetime interval: the same for every observer
  function checkInterval(galilean=false){ const r=lcg(29); let worst=0; for(let i=0;i<5000;i++){ const t=(r()-0.5)*10, x=(r()-0.5)*10, b=(r()-0.5)*1.98, g=1/Math.sqrt(1-b*b); const t2=galilean?t:g*(t-b*x), x2=galilean?x-b*t:g*(x-b*t); const s=t*t-x*x, s2=t2*t2-x2*x2; worst=Math.max(worst,Math.abs(s2-s)/(1+Math.abs(s))); }
    if(!(worst<1e-12)) throw Error('the interval changes between observers by up to '+worst.toExponential(2)+' (relative)');
    return 'the spacetime interval (Minkowski, 1908): for 5,000 random events seen from observers moving at up to 99% of light speed, times and distances change (clocks slow, rulers shrink) but c²t² − x² stays the same to '+worst.toExponential(1)+' (relative): the one length in spacetime everyone agrees on'; }

  // 13 · a reversible automaton: run it forward, run it back, nothing is lost
  function step(prev,cur,rule,xor){ const n=cur.length, nx=new Uint8Array(n); for(let i=0;i<n;i++){ const k=(cur[(i+n-1)%n]<<2)|(cur[i]<<1)|cur[(i+1)%n]; nx[i]=((rule>>k)&1)^(xor?prev[i]:0); } return nx; }
  function checkReversible(xor=true){ const r=lcg(31), N=128, T=600; const a0=new Uint8Array(N).map(()=>r()<0.5?1:0), b0=new Uint8Array(N).map(()=>r()<0.5?1:0); let p=a0, c=b0;
    for(let t=0;t<T;t++){ const n=step(p,c,30,xor); p=c; c=n; } let ones=0; for(const v of c) ones+=v;
    let P=c, Cc=p; for(let t=0;t<T;t++){ const n=step(P,Cc,30,xor); P=Cc; Cc=n; } const back=Cc, back2=P; let diff=0; for(let i=0;i<N;i++){ if(back[i]!==a0[i]) diff++; if(back2[i]!==b0[i]) diff++; }
    if(diff) throw Error('running backwards restores the start with '+diff+' cells wrong');
    return 'a reversible cellular automaton (Fredkin\'s second-order trick, 1980s): each new row is rule 30 of the last row XOR the row before it; 128 cells run forward 600 steps into apparent chaos ('+ones+' cells on), then, with the last two rows swapped, the same rule runs them back 600 steps to the exact starting rows, 0 cells wrong: no information is ever destroyed'; }

  // 14 · Hopfield memory: patterns stored in the wiring persist and are recalled from damaged cues
  function hopfield(N,P,seed,randomW){ const r=lcg(seed); const pats=[]; for(let p=0;p<P;p++) pats.push(Int8Array.from({length:N},()=>r()<0.5?1:-1)); const W=new Float32Array(N*N);
    if(randomW){ for(let i=0;i<N;i++) for(let j=i+1;j<N;j++){ const v=(r()*2-1)*Math.sqrt(3*P)/N; W[i*N+j]=v; W[j*N+i]=v; } } else { for(const x of pats) for(let i=0;i<N;i++) for(let j=0;j<N;j++) if(i!==j) W[i*N+j]+=x[i]*x[j]/N; }
    return {pats,W,r}; }
  function recall(N,W,s,sweeps=20){ s=Int8Array.from(s); for(let k=0;k<sweeps;k++){ let ch=0; for(let i=0;i<N;i++){ let h=0; for(let j=0;j<N;j++) h+=W[i*N+j]*s[j]; const v=h>=0?1:-1; if(v!==s[i]){ s[i]=v; ch++; } } if(!ch) break; } return s; }
  function checkHopfield(blind=false){ const N=120, P=6; const {pats,W,r}=hopfield(N,P,41,blind); const ov=pats.map(x=>{ const cue=Int8Array.from(x); for(let i=0;i<N;i++) if(r()<0.25) cue[i]=-cue[i]; const out=recall(N,W,cue); let m=0; for(let i=0;i<N;i++) m+=out[i]*x[i]; return m/N; });
    const C=hopfield(N,P,41,true), r2=C.r; const ovC=C.pats.map(x=>{ const cue=Int8Array.from(x); for(let i=0;i<N;i++) if(r2()<0.25) cue[i]=-cue[i]; const out=recall(N,C.W,cue); let m=0; for(let i=0;i<N;i++) m+=out[i]*x[i]; return m/N; });
    const mn=Math.min(...ov), mc=ovC.reduce((a,b)=>a+Math.abs(b),0)/P;
    if(!(mn>0.95)) throw Error('no memory: recall overlaps '+ov.map(v=>v.toFixed(2)).join(', '));
    if(!(mc<0.6)) throw Error('control');
    return 'a Hopfield network (1982): 120 on/off neurons whose wiring stores 6 random patterns by Hebb\'s rule (cells that fire together wire together); given each pattern with a quarter of its cells flipped, the network settles back onto the original, overlaps '+ov.map(v=>v.toFixed(2)).join(', ')+'; the same neurons with random wiring of the same strength (control) recall nothing (mean overlap '+mc.toFixed(2)+'): memory as a valley the state rolls back into'; }

  const CHECKS=[['1','checkAGM'],['2','checkEuler'],['3','checkDraws'],['4','checkDottie'],['5','checkGauss'],['6','checkKhinchin'],['7','checkConway'],['8','checkKaprekar'],['9','checkAlpha'],['10','checkLight'],['11','checkRydberg'],['12','checkInterval'],['13','checkReversible']];
  const API={lcg,isqrt,machin,agm,agree,checkAGM,checkEuler,checkDraws,DOTTIE,checkDottie,checkGauss,cf,checkKhinchin,say,checkConway,kap,checkKaprekar,checkAlpha,checkLight,checkRydberg,checkInterval,step,checkReversible,hopfield,recall,checkHopfield,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkHopfield();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=ETERNALS_LIB;
