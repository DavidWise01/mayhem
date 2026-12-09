// BLUEPRINT_LIB: fourteen paradoxes drawn as blueprints, and the fifteenth (the voter model: opinion domains growing with no leader, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const BLUEPRINT_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gauss=R=>{ let u=0; while(!u) u=R(); return Math.sqrt(-2*Math.log(u))*Math.cos(TAU*R()); };
  const H=n=>{ let s=0; for(let k=1;k<=n;k++) s+=1/k; return s; };
  // 1 the book stack (harmonic overhang)
  function stack(n){ // books of length 1, top book first; book k (from the top) sticks out 1/(2k) beyond the one below; returns left edges from the bottom up
    const off=[]; let x=0; for(let k=n;k>=1;k--){ off.push(x); if(k>1) x+=1/(2*(k-1)); } return off; } // the table edge sits at 1 − 1/(2n)
  function stable(off){ const n=off.length, edge=1-1/(2*n); let all=0; for(const o of off) all+=o+.5; if(all/n>edge+1e-12) return false; for(let i=0;i<n-1;i++){ let c=0; for(let j=i+1;j<n;j++) c+=off[j]+.5; c/=n-1-i; if(c>off[i]+1+1e-12||c<off[i]-1e-12) return false; } return true; }
  function checkBooks(f=stack){ for(const n of [1,2,4,10,31]){ const o=f(n); if(!stable(o)) throw Error(n+' books topple'); const over=o[n-1]+1-(1-1/(2*n)); if(Math.abs(over-H(n)/2)>1e-12) throw Error(n+' books overhang '+over+', expected H(n)/2 = '+H(n)/2); }
    const push=f(4).map((v,i)=>i===3?v+.01:v); /* nudge the top book outward */ if(stable(push)) throw Error('control: pushing the top book further should topple');
    let n=1; while(H(n)/2<=1) n++; let m=1; while(H(m)/2<=3) m++;
    return 'stacking identical books off a table edge, each one balanced exactly over the pile below: n books reach out H(n)/2 book-lengths, so the top book clears the table entirely with '+n+' books, and three book-lengths need '+m+'; nudge the top book 1% further and it falls (the harmonic overhang; with no limit at all, just slowly)'; }
  // 2 the St Petersburg game
  function petersburgTrunc(k){ let e=0; for(let j=0;j<=k;j++) e+=Math.pow(2,j)*Math.pow(2,-(j+1)); return e+Math.pow(2,k)*Math.pow(2,-(k+1)); } // pays 2^j if the first head comes after j tails, capped at 2^k
  function playPetersburg(R){ let j=0; while(R()<.5) j++; return Math.pow(2,j); }
  function checkPetersburg(f=petersburgTrunc){ for(const k of [5,10,20,40]){ const e=f(k), want=(k+2)/2; if(Math.abs(e-want)>1e-9) throw Error('capped at 2^'+k+': expected value '+e+', theory (k + 2)/2 = '+want); }
    const R=lcg(2), ratios=[]; for(const N of [1e3,1e5]){ let med=[]; for(let r=0;r<21;r++){ let s=0; for(let i=0;i<N;i++) s+=playPetersburg(R); med.push(s/N); } med.sort((a,b)=>a-b); ratios.push(med[10]/(Math.log2(N)/2)); } if(!(ratios.every(r=>r>.6&&r<2))) throw Error('typical averages do not track log₂ N: '+ratios);
    return 'a coin game paying 2, 4, 8 … dollars has an infinite average value, yet capping the prize at 2^k makes it worth only (k + 2)/2 dollars; and real averages over 1,000 or 100,000 plays sit near ½·log₂ N (median ratio '+ratios.map(r=>r.toFixed(2)).join(', ')+'), growing without bound but painfully slowly'; }
  // 3 Bertrand's box
  function boxExact(){ // three boxes: GG, GS, SS; pick a box, then a coin; given gold, chance the other coin is gold
    const outcomes=[]; for(const box of [['G','G'],['G','S'],['S','S']]) for(let i=0;i<2;i++) outcomes.push([box[i],box[1-i]]); const gold=outcomes.filter(o=>o[0]==='G'); return gold.filter(o=>o[1]==='G').length/gold.length; }
  function checkBox(f=boxExact){ const p=f(); if(Math.abs(p-2/3)>1e-12) throw Error('exact answer '+p);
    const R=lcg(3), boxes=[['G','G'],['G','S'],['S','S']]; let g=0, gg=0; for(let t=0;t<200000;t++){ const b=boxes[(R()*3)|0], i=R()<.5?0:1; if(b[i]==='G'){ g++; if(b[1-i]==='G') gg++; } } if(Math.abs(gg/g-2/3)>.006) throw Error('simulated '+gg/g);
    return 'three boxes: gold–gold, gold–silver, silver–silver; draw a gold coin from a random box, and the other coin in that box is gold 2/3 of the time, not 1/2: there are 3 gold coins you could be holding and 2 of them sit with gold (exact count; 200,000 draws give '+(gg/g).toFixed(4)+') (Bertrand, 1889)'; }
  // 4 Sleeping Beauty (two ways of counting, both exact)
  function beautyCount(T,R){ let wakes=0, headsWakes=0, heads=0; for(let t=0;t<T;t++){ const h=R()<.5; if(h){ heads++; wakes++; headsWakes++; } else wakes+=2; } return {perAwakening:headsWakes/wakes,perRun:heads/T}; }
  function checkBeauty(f=beautyCount){ const r=f(200000,lcg(4)); if(Math.abs(r.perAwakening-1/3)>.004) throw Error('per awakening '+r.perAwakening); if(Math.abs(r.perRun-.5)>.004) throw Error('per experiment '+r.perRun);
    return 'Sleeping Beauty is woken once if a coin lands heads, twice (forgetting the first) if tails: over 200,000 experiments heads came up '+(r.perRun*100).toFixed(1)+'% of the time, but only '+(r.perAwakening*100).toFixed(1)+'% of awakenings were heads awakenings; "thirders" and "halfers" are answering these two different counts, and which one her credence should be is still argued (Elga, 2000; Lewis, 2001)'; }
  // 5 Gabriel's horn
  function horn(L,n=20000){ const U=Math.log(L), h=U/n; let V=0, A=0; for(let i=0;i<=n;i++){ const u=i*h, x=Math.exp(u), w=(i===0||i===n)?1:(i%2?4:2); V+=w*PI/(x*x)*x; A+=w*TAU/x*Math.sqrt(1+1/x**4)*x; } return {V:V*h/3,A:A*h/3}; } // x = e^u, Simpson's rule
  function checkHorn(f=horn){ for(const L of [10,1000,100000]){ const r=f(L), vT=PI*(1-1/L); if(Math.abs(r.V-vT)>1e-6*PI) throw Error('volume to '+L+': '+r.V+', exact '+vT); if(!(r.A>TAU*Math.log(L))) throw Error('surface fell below 2π ln L'); }
    const a=f(1e5);
    return 'the horn made by spinning y = 1/x from x = 1 outwards: its volume never exceeds π (to x = 100,000 it holds '+a.V.toFixed(6)+', exactly π(1 − 1/L)), yet its surface area to the same point is already '+a.A.toFixed(1)+' and grows like 2π ln L without end; you could fill it with paint but never paint it (Torricelli, 1643)'; }
  // 6 the Takagi (blancmange) curve
  function takagi(x,terms=52){ let s=0, p=1; for(let n=0;n<terms;n++){ const y=p*x; s+=Math.abs(y-Math.round(y))/p; p*=2; } return s; }
  function checkTakagi(f=takagi){ if(Math.abs(f(1/3)-2/3)>1e-12) throw Error('T(1/3) = '+f(1/3)); let mx=0; for(let i=0;i<=3000;i++) mx=Math.max(mx,f(i/3000)); if(mx>2/3+1e-12) throw Error('maximum '+mx+' above 2/3');
    for(const x of [.1,.27,.4]){ if(Math.abs(f(x/2)-(f(x)/2+x/2))>1e-12) throw Error('self-similarity fails at '+x); }
    let I=0; const n=4000; for(let i=0;i<n;i++) I+=f((i+.5)/n)/n; if(Math.abs(I-.5)>1e-4) throw Error('area '+I);
    const x0=.3, d=[]; for(let k=10;k<=36;k++){ const h=Math.pow(2,-k); d.push((f(x0+h)-f(x0))/h); } const tail=d.slice(-12); if(Math.max(...tail)-Math.min(...tail)<.5) throw Error('slopes settled: the curve looks differentiable at 0.3');
    return 'the blancmange curve (Takagi, 1901), a sum of ever-smaller zigzags: continuous everywhere, its highest point is exactly 2/3 (at x = 1/3), its area exactly 1/2, it obeys T(x/2) = T(x)/2 + x/2, and zooming in at x = 0.3 the measured slope keeps cycling '+d.slice(0,6).map(v=>v.toFixed(1)).join(', ')+' … however small the step, never settling: no tangent there (or anywhere)'; }
  // 7 the devil's staircase (Cantor function)
  function cantorF(x,depth=40){ let y=0, scale=.5; for(let i=0;i<depth;i++){ x*=3; const d=Math.floor(x); x-=d; if(d===1){ return y+scale; } y+=scale*(d/2); scale/=2; } return y; }
  function cantorGrid(i,k){ let y=0, scale=.5; const dg=[]; for(let j=0;j<k;j++){ dg.unshift(i%3); i=Math.floor(i/3); } for(const d of dg){ if(d===1) return y+scale; y+=scale*(d/2); scale/=2; } return y; }
  function checkCantor(f=cantorF){ if(Math.abs(f(1/4)-1/3)>1e-9) throw Error('C(1/4) = '+f(1/4)); if(Math.abs(f(1/3)-.5)>1e-9||Math.abs(f(2/3)-.5)>1e-9) throw Error('the middle step is not flat at 1/2');
    for(const x of [.1,.25,.7]){ if(Math.abs(f(x/3)-f(x)/2)>1e-9) throw Error('self-similarity fails at '+x); }
    let prev=-1, flat=0; const n=3**12; let len=0, px=0, py=0; for(let i=0;i<=n;i++){ const x=i/n, y=i===n?1:cantorGrid(i,12); if(y<prev-1e-12) throw Error('the staircase went down'); if(i&&Math.abs(y-prev)<1e-15) flat++; if(i){ len+=Math.hypot(x-px,y-py); } prev=y; px=x; py=y; } if(flat/n<.9) throw Error('it is not flat almost everywhere: '+flat/n); if(Math.abs(len-2)>.01) throw Error('length '+len); const L12=len;
    return 'the devil’s staircase climbs from 0 to 1 continuously, yet is perfectly flat on '+(flat/n*100).toFixed(1)+'% of a fine grid (in the limit, everywhere but a set of length zero); C(1/4) = 1/3, C(x/3) = C(x)/2, and its graph’s length is '+L12.toFixed(4)+' on a 531,441-point grid, tending to exactly 2, the most a rising curve to (1, 1) can have without a vertical piece (Cantor, 1884)'; }
  // 8 Thomae's popcorn function
  const gcd=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; };
  function thomae(p,q){ const g=gcd(p,q); return 1/(q/g); }
  function checkThomae(f=thomae){ if(f(1,2)!==.5||f(2,4)!==.5||f(3,7)!==1/7) throw Error('values wrong');
    const N=2000; let maxNear=0; for(let q=1;q<=N;q++){ const p=Math.round(q*Math.SQRT1_2); for(const pp of [p-1,p,p+1]){ if(Math.abs(pp/q-Math.SQRT1_2)<1e-5) maxNear=Math.max(maxNear,f(pp,q)); } } if(maxNear>.005) throw Error('values near 1/√2 should be tiny, found '+maxNear);
    let sum=0; const n=3000; for(let i=1;i<=n;i++) sum+=f(i,n)/n; if(!(sum<.02)) throw Error('Riemann sum '+sum);
    return 'Thomae’s popcorn: f(p/q) = 1/q for a fraction in lowest terms, 0 for irrationals; within 0.00001 of 1/√2 no fraction with denominator up to 2,000 rises above '+maxNear.toFixed(4)+' (so f is continuous there), while it jumps at every fraction; its Riemann sums shrink to 0 (here '+sum.toFixed(4)+')'; }
  // 9 the Riemann rearrangement
  function rearrange(target,terms){ let s=0, p=1, q=2; for(let k=0;k<terms;k++){ if(s<=target){ s+=1/p; p+=2; } else { s-=1/q; q+=2; } } return s; }
  function checkRearrange(f=rearrange){ for(const t of [PI,Math.E,-1,0]){ const s=f(t,2000000); if(Math.abs(s-t)>1e-4) throw Error('aimed at '+t+', reached '+s); }
    let a=0; for(let k=1;k<=2000000;k++) a+=(k%2?1:-1)/k; if(Math.abs(a-Math.LN2)>1e-6) throw Error('natural order');
    return '1 − 1/2 + 1/3 − 1/4 + … adds to ln 2 = 0.693147 in its natural order, but using exactly the same terms, reordered (take positives until past the target, then negatives until below), it adds to π, to e, to −1 or to 0: two million terms land within 10⁻⁴ of each (Riemann, 1854)'; }
  // 10 Hilbert's hotel
  const cantorPair=(a,b)=>(a+b)*(a+b+1)/2+b;
  function unpair(z){ const w=Math.floor((Math.sqrt(8*z+1)-1)/2), t=w*(w+1)/2, b=z-t; return [w-b,b]; }
  function checkHotel(f=cantorPair){ const seen=new Set(); for(let a=0;a<150;a++) for(let b=0;b+a<150;b++){ const z=f(a,b); if(seen.has(z)) throw Error('two guests in room '+z); seen.add(z); const [x,y]=unpair(z); if(x!==a||y!==b) throw Error('room '+z+' does not lead back'); } const top=150*151/2; for(let z=0;z<top;z++) if(!seen.has(z)) throw Error('room '+z+' left empty');
    const shift=new Set(); for(let n=0;n<10000;n++) shift.add(n+1); if(shift.has(0)||shift.size!==10000) throw Error('shift failed');
    return 'Hilbert’s hotel, full: move every guest from room n to n + 1 and room 0 is free; move each to 2n and infinitely many rooms are free; and infinitely many coaches of infinitely many guests fit by Cantor’s pairing (a + b)(a + b + 1)/2 + b, checked to put the first '+top.toLocaleString('en')+' guests in different rooms with none empty'; }
  // 11 regression to the mean
  function regress(n,rho,R){ let sx=0,sy=0,sxx=0,sxy=0, top=0, topY=0; const pairs=[]; for(let i=0;i<n;i++){ const x=gauss(R), y=rho*x+Math.sqrt(1-rho*rho)*gauss(R); sx+=x; sy+=y; sxx+=x*x; sxy+=x*y; if(x>1.5){ top++; topY+=y; } pairs.push([x,y]); } const b=(sxy-sx*sy/n)/(sxx-sx*sx/n); return {b,topX:1.5,topMeanY:topY/top,pairs}; }
  function checkRegress(f=regress){ const r=f(100000,.5,lcg(11)); if(Math.abs(r.b-.5)>.01) throw Error('slope '+r.b+', expected ρ = 0.5'); if(!(r.topMeanY<1.25&&r.topMeanY>.85)) throw Error('children of the tallest averaged '+r.topMeanY);
    const z=f(100000,0,lcg(12)); if(Math.abs(z.b)>.01) throw Error('control: no link should give slope 0');
    return '100,000 parent–child pairs with correlation 0.5: children of parents more than 1.5 standard deviations tall average only '+r.topMeanY.toFixed(2)+' above the mean, and the best-fit slope is '+r.b.toFixed(3)+' = ρ; nothing pulls them back, it is just that extreme results are partly luck (Galton, 1886)'; }
  // 12 the birthday attack
  function firstCollision(N,R){ const seen=new Set(); for(let k=1;;k++){ const v=(R()*N)|0; if(seen.has(v)) return k; seen.add(v); } }
  function checkBirthday(f=firstCollision){ const N=2**24, R=lcg(13); let s=0; const T=1500; for(let i=0;i<T;i++) s+=f(N,R); const m=s/T, th=Math.sqrt(PI*N/2)+2/3; if(Math.abs(m/th-1)>.04) throw Error('mean first collision '+m.toFixed(0)+', theory '+th.toFixed(0));
    return 'a 24-bit fingerprint has 16.8 million values, yet two random messages share one after only '+m.toFixed(0)+' tries on average (theory √(πN/2) ≈ '+th.toFixed(0)+'): why a 128-bit hash gives only 64 bits of collision resistance'; }
  // 13 Sylvester–Gallai
  function ordinaryLines(P){ const n=P.length, seen=new Set(); let ord=0; for(let i=0;i<n;i++) for(let j=i+1;j<n;j++){ const on=[]; for(let k=0;k<n;k++){ const [ax,ay]=P[i],[bx,by]=P[j],[cx,cy]=P[k]; if((bx-ax)*(cy-ay)-(by-ay)*(cx-ax)===0) on.push(k); } const key=on.join(','); if(seen.has(key)) continue; seen.add(key); if(on.length===2) ord++; } return ord; }
  function checkSG(f=ordinaryLines){ const R=lcg(14); let worst=Infinity; for(let t=0;t<300;t++){ const n=4+((R()*9)|0), P=[]; const S=new Set(); while(P.length<n){ const p=[(R()*5)|0,(R()*5)|0]; if(S.has(p.join())) continue; S.add(p.join()); P.push(p); } const col=P.every(p=>(P[1][0]-P[0][0])*(p[1]-P[0][1])-(P[1][1]-P[0][1])*(p[0]-P[0][0])===0); if(col) continue; const o=f(P); if(o<1) throw Error('a configuration with no ordinary line'); worst=Math.min(worst,o/n); if(o<Math.ceil(3*n/7)) throw Error('only '+o+' ordinary lines for '+n+' points (Csima–Sawyer: at least 6n/13, Kelly–Moser 3n/7)'); }
    const g=[]; for(let x=0;x<3;x++) for(let y=0;y<3;y++) g.push([x,y]);
    return 'scatter points on a pin-board, not all in a line: there is always a line through exactly two of them; 300 random boards of 4–12 points all have at least 3n/7 such lines (Kelly–Moser), and the 3 × 3 grid has '+f(g)+' (Sylvester 1893, Gallai 1944)'; }
  // 14 Erdős–Szekeres
  function longestMono(a){ const n=a.length, up=new Array(n).fill(1), dn=new Array(n).fill(1); for(let i=0;i<n;i++) for(let j=0;j<i;j++){ if(a[j]<a[i]) up[i]=Math.max(up[i],up[j]+1); if(a[j]>a[i]) dn[i]=Math.max(dn[i],dn[j]+1); } return Math.max(...up,...dn); }
  function checkES(f=longestMono){ const R=lcg(15); for(const n of [3,4,6]){ for(let t=0;t<300;t++){ const a=[...Array(n*n+1).keys()].sort(()=>R()-.5); if(f(a)<n+1) throw Error(n*n+1+' numbers without a monotone run of '+(n+1)); }
      const bad=[]; for(let b=n-1;b>=0;b--) for(let i=0;i<n;i++) bad.push(b*n+i); if(f(bad)>n) throw Error('the n² counterexample has a run of '+f(bad)); }
    return 'any 17 different numbers contain 5 that are rising or 5 that are falling (900 random shuffles checked for n = 3, 4, 6), and 16 numbers can dodge it: blocks 12–15, 8–11, 4–7, 0–3 have no run of 5 either way (Erdős and Szekeres, 1935)'; }
  // ============ the fifteenth: the voter model ============
  function voter({L=60,steps=300000,R,copy=true}){ const s=Uint8Array.from({length:L*L},()=>R()<.5?1:0); const at=(x,y)=>((y+L)%L)*L+((x+L)%L);
    const disagree=()=>{ let d=0; for(let y=0;y<L;y++) for(let x=0;x<L;x++){ if(s[at(x,y)]!==s[at(x+1,y)]) d++; if(s[at(x,y)]!==s[at(x,y+1)]) d++; } return d/(2*L*L); };
    const before=disagree(); const step=()=>{ const i=(R()*L*L)|0, x=i%L, y=(i/L)|0; if(copy){ const r=(R()*4)|0, nb=r===0?at(x+1,y):r===1?at(x-1,y):r===2?at(x,y+1):at(x,y-1); s[i]=s[nb]; } else s[i]=R()<.5?1:0; };
    for(let t=0;t<steps;t++) step(); return {s,step,disagree,before,after:disagree(),L}; }
  function checkVoter(f=voter){ const on=f({R:lcg(61),steps:400000}), off=f({R:lcg(61),steps:400000,copy:false});
    if(!(on.after<on.before*.5)) throw Error('copying a neighbour should grow domains: border density '+on.before.toFixed(2)+' → '+on.after.toFixed(2)); if(!(off.after>.45)) throw Error('control: coin-flipping voters formed domains ('+off.after.toFixed(2)+')');
    return 'the voter model: 3,600 voters on a grid, each now and then copying the opinion of one random neighbour; nobody persuades anyone, yet same-minded patches grow and the share of disagreeing neighbours falls from '+on.before.toFixed(2)+' to '+on.after.toFixed(2)+'; voters who flip a coin instead (control) stay at '+off.after.toFixed(2)+' (Clifford and Sudbury 1973; Holley and Liggett 1975)'; }
  const CHECKS=[['1','checkBooks'],['2','checkPetersburg'],['3','checkBox'],['4','checkBeauty'],['5','checkHorn'],['6','checkTakagi'],['7','checkCantor'],['8','checkThomae'],['9','checkRearrange'],['10','checkHotel'],['11','checkRegress'],['12','checkBirthday'],['13','checkSG'],['14','checkES']];
  const API={PI,TAU,lcg,gauss,H,stack,stable,checkBooks,petersburgTrunc,playPetersburg,checkPetersburg,boxExact,checkBox,beautyCount,checkBeauty,horn,checkHorn,takagi,checkTakagi,cantorF,cantorGrid,checkCantor,gcd,thomae,checkThomae,rearrange,checkRearrange,cantorPair,unpair,checkHotel,regress,checkRegress,firstCollision,checkBirthday,ordinaryLines,checkSG,longestMono,checkES,voter,checkVoter,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const vt=checkVoter();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+vt+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=BLUEPRINT_LIB;
