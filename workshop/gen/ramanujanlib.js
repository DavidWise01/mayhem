// RAMANUJAN_LIB: thirteen pages on Srinivasa Ramanujan's mathematics, and the fourteenth (the termite partition: termites gathering scattered chips into piles with no plan, all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const RAMANUJAN_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // 1 taxicab numbers: sums of two cubes in two ways
  function taxicab(lim=100){ const M=new Map(); for(let a=1;a<=lim;a++) for(let b=a;b<=lim;b++){ const n=a**3+b**3; if(n>lim**3) break; if(!M.has(n)) M.set(n,[]); M.get(n).push([a,b]); }
    return [...M].filter(([n,r])=>r.length>=2).map(([n,r])=>({n,r})).sort((x,y)=>x.n-y.n); }
  function checkTaxi(f=taxicab){ const L=f(100); if(L[0].n!==1729) throw Error('smallest two-way cube sum '+L[0].n+', not 1729'); if(L[1].n!==4104) throw Error('second '+L[1].n);
    for(const {n,r} of L.slice(0,20)) for(const [a,b] of r) if(a**3+b**3!==n) throw Error(n+' ≠ '+a+'³+'+b+'³');
    return '1729 = 1³ + 12³ = 9³ + 10³ is the smallest number that is a sum of two cubes in two ways (searched every sum up to 1,000,000; '+L.length+' such numbers there, the next 4104 = 2³ + 16³ = 9³ + 15³), the taxi number Ramanujan recognised at once'; }
  // 2 Ramanujan's 1/π series (1914)
  function piSeries(K){ let t=1, s=0; for(let k=0;k<K;k++){ if(k>0){ const a=4*k; t*=(a-3)*(a-2)*(a-1)*a/(k**4)/396**4; } s+=t*(1103+26390*k); } return 9801/(2*Math.SQRT2*s); }
  function leibniz(n){ let s=0; for(let k=0;k<n;k++) s+=(k%2?-4:4)/(2*k+1); return s; }
  function checkPi(f=piSeries){ const e1=Math.abs(f(1)-PI), e2=Math.abs(f(2)-PI); if(!(e1<1e-7&&e1>1e-9)) throw Error('one term error '+e1); if(!(e2<2e-15)) throw Error('two terms error '+e2);
    const el=Math.abs(leibniz(1e6)-PI); if(!(el>1e-7)) throw Error('control: Leibniz too good');
    return 'Ramanujan’s series 1/π = (2√2/9801) Σ (4k)!(1103 + 26390k)/((k!)⁴ 396⁴ᵏ): one term gives π to '+e1.toExponential(1)+', two terms to '+e2.toExponential(0)+' (the limit of a double); the Leibniz series needs a million terms to get within '+el.toExponential(1)+' (control)'; }
  // 3 partitions and Ramanujan's congruences
  function partitions(N){ const p=[1n]; for(let n=1;n<=N;n++){ let s=0n; for(let k=1;;k++){ const g1=k*(3*k-1)/2, g2=k*(3*k+1)/2; if(g1>n) break; const sg=(k%2)?1n:-1n; s+=sg*p[n-g1]; if(g2<=n) s+=sg*p[n-g2]; } p.push(s); } return p; }
  function checkCongruence(f=partitions){ const P=f(600); if(P[100]!==190569292n||P[200]!==3972999029388n) throw Error('p(100), p(200) wrong');
    for(const [m,r] of [[5,4],[7,5],[11,6]]) for(let n=r;n<=600;n+=m) if(P[n]%BigInt(m)!==0n) throw Error('p('+n+') not divisible by '+m);
    let ctrl=0; for(let n=3;n<=600;n+=5) if(P[n]%5n!==0n) ctrl++; if(ctrl<50) throw Error('control: p(5k+3) divisible too often');
    return 'p(5k + 4) is divisible by 5, p(7k + 5) by 7 and p(11k + 6) by 11 for every n up to 600 (p(100) = 190,569,292, computed exactly by Euler’s pentagonal recurrence); the control row p(5k + 3) misses '+ctrl+' times in 120'; }
  // 4 Hardy–Ramanujan asymptotic
  const hr=n=>Math.exp(PI*Math.sqrt(2*n/3))/(4*n*Math.sqrt(3));
  function checkHR(f=hr){ const P=partitions(1000), r=[10,100,1000].map(n=>Number(P[n])/f(n)); if(!(r[0]<r[1]&&r[1]<r[2]&&r[2]<1&&r[2]>.95)) throw Error('ratios '+r.map(x=>x.toFixed(4)));
    return 'Hardy and Ramanujan (1918): p(n) ≈ e^(π√(2n/3))/(4n√3); the true count over the formula is '+r.map(x=>x.toFixed(4)).join(', ')+' at n = 10, 100, 1000, climbing toward 1 (p(1000) has 32 digits)'; }
  // 5 the nested radical
  function radical(x,depth){ let v=1; for(let d=depth;d>=0;d--) v=Math.sqrt(1+(x+d)*v); return v; }
  function checkRadical(f=radical){ for(const x of [2,5,10]){ const v=f(x,60); if(Math.abs(v-(x+1))>1e-12) throw Error('x = '+x+': '+v); } const e5=Math.abs(f(2,5)-3);
    return '√(1 + 2√(1 + 3√(1 + 4√(1 + …)))) = 3, Ramanujan’s 1911 puzzle: 60 levels give 3 to 10⁻¹² (5 levels miss by '+e5.toExponential(1)+'), and the same pattern starting at 5 or 10 gives 6 or 11'; }
  // 6 highly composite numbers
  function hcn(N){ const d=new Uint16Array(N+1); for(let i=1;i<=N;i++) for(let j=i;j<=N;j+=i) d[j]++; const R=[]; let best=0; for(let n=1;n<=N;n++) if(d[n]>best){ best=d[n]; R.push(n); } return R; }
  function expo(n){ const E=[]; for(const p of [2,3,5,7,11,13,17,19,23,29,31]){ let e=0; while(n%p===0){ n/=p; e++; } E.push(e); } return n===1?E:null; }
  function checkHCN(f=hcn){ const R=f(100000); const head=[1,2,4,6,12,24,36,48,60,120,180,240,360,720,840,1260,1680,2520,5040]; head.forEach((v,i)=>{ if(R[i]!==v) throw Error('record '+i+' is '+R[i]); });
    for(const n of R.slice(1)){ const E=expo(n); if(!E) throw Error(n+' has a big prime'); let last=0; for(let i=0;i<E.length;i++){ if(i&&E[i]>E[i-1]) throw Error(n+' exponents rise'); if(E[i]) last=E[i]; } if(last!==1&&n!==4&&n!==36) throw Error(n+' ends in exponent '+last); }
    return 'Ramanujan’s highly composite numbers (1915), the record-setters for number of divisors: '+R.length+' up to 100,000 (1, 2, 4, 6, 12, 24, 36, …, '+R[R.length-1]+'); each is built from the first primes with exponents that never rise, and the last exponent is 1 except for 4 and 36, as he proved'; }
  // 7 sums of two squares, Landau–Ramanujan
  const KLR=0.7642236535892206;
  function twoSquares(N){ const m=new Uint8Array(N+1); for(let a=0;a*a<=N;a++) for(let b=a;a*a+b*b<=N;b++) m[a*a+b*b]=1; m[0]=0; return m; }
  function criterion(n){ for(let p=2;p*p<=n;p++){ let e=0; while(n%p===0){ n/=p; e++; } if(p%4===3&&e%2) return false; } return !(n>1&&n%4===3); }
  function checkLR(f=twoSquares){ const N=1e6, m=f(N); for(let n=1;n<=20000;n++) if(!!m[n]!==criterion(n)) throw Error(n+' disagrees with the prime test');
    const at=x=>{ let c=0; for(let n=1;n<=x;n++) c+=m[n]; return c; }, r=[1e4,1e5,1e6].map(x=>at(x)/(KLR*x/Math.sqrt(Math.log(x)))); if(!(r[0]>r[1]&&r[1]>r[2]&&r[2]>1)) throw Error('ratios '+r);
    return 'whole numbers up to x that are sums of two squares: '+at(1e6).toLocaleString('en')+' of the first million; every one passes Fermat’s prime test (no prime 3 mod 4 to an odd power) up to 20,000; and against Landau–Ramanujan’s K·x/√(ln x), K = 0.7642, the ratio falls '+r.map(v=>v.toFixed(3)).join(' → ')+', slowly toward 1'; }
  // 8 Ramanujan's tau
  function tau(N,pow=24){ let c=new Array(N+1).fill(0n); c[0]=1n; for(let n=1;n<=N;n++) for(let r=0;r<pow;r++) for(let k=N;k>=n;k--) c[k]-=c[k-n]; const t=[0n]; for(let n=1;n<=N;n++) t.push(c[n-1]); return t; }
  function checkTau(f=tau){ const T=f(60); const want={1:1n,2:-24n,3:252n,4:-1472n,5:4830n,7:-16744n}; for(const k in want) if(T[k]!==want[k]) throw Error('τ('+k+') = '+T[k]);
    const g=(a,b)=>b?g(b,a%b):a; for(let m=2;m<=7;m++) for(let n=2;n*m<=60;n++) if(g(m,n)===1&&T[m*n]!==T[m]*T[n]) throw Error('τ not multiplicative at '+m+','+n);
    for(const p of [2,3,5,7]) if(T[p*p]!==T[p]**2n-BigInt(p)**11n) throw Error('Hecke relation fails at '+p);
    for(let n=1;n<=60;n++){ let s=0n; for(let d=1;d<=n;d++) if(n%d===0) s+=BigInt(d)**11n; if((T[n]-s)%691n!==0n) throw Error('691 congruence fails at '+n); }
    for(const p of [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59]) if(Math.abs(Number(T[p]))>2*p**5.5) throw Error('Deligne bound broken at '+p);
    return 'Ramanujan’s τ(n), the coefficients of q∏(1 − qⁿ)²⁴, computed exactly to n = 60: τ(2) = −24, τ(3) = 252; multiplicative, τ(p²) = τ(p)² − p¹¹, τ(n) ≡ σ₁₁(n) mod 691, and |τ(p)| ≤ 2p^5.5 (all three Ramanujan conjectured in 1916; Mordell proved the first two, Deligne the bound)'; }
  // 9 the perimeter of an ellipse
  function perimeter(a,b){ const k2=1-(b*b)/(a*a); let A=1, B=Math.sqrt(1-k2), S=k2/2, p=.5; for(let i=0;i<30;i++){ const c=(A-B)/2; [A,B]=[(A+B)/2,Math.sqrt(A*B)]; p*=2; S+=p*c*c; } return 4*a*(PI/(2*A))*(1-S); }
  const ram1=(a,b)=>PI*(3*(a+b)-Math.sqrt((3*a+b)*(a+3*b))), ram2=(a,b)=>{ const h=((a-b)/(a+b))**2; return PI*(a+b)*(1+3*h/(10+Math.sqrt(4-3*h))); };
  function checkEllipse(f=ram2){ if(Math.abs(perimeter(1,1)-TAU)>1e-12) throw Error('circle'); if(Math.abs(perimeter(1,1e-6)-4)>1e-5) throw Error('flat ellipse');
    let m1=0,m2=0,mh=0; for(let i=1;i<=1000;i++){ const b=i/1000, P=perimeter(1,b), e2=Math.abs(f(1,b)-P)/P; m2=Math.max(m2,e2); m1=Math.max(m1,Math.abs(ram1(1,b)-P)/P); if(b>=.5) mh=Math.max(mh,e2); }
    if(!(m2<4e-4&&mh<1e-9)) throw Error('approximation off by '+m2); return 'the exact perimeter (by Gauss’s arithmetic–geometric mean) against Ramanujan’s two formulas of 1914: his second, π(a + b)(1 + 3h/(10 + √(4 − 3h))), is off by at most '+m2.toExponential(1)+' even for a nearly flat ellipse and by under '+mh.toExponential(0)+' once b ≥ a/2; his first, by '+m1.toExponential(1); }
  // 10 Rogers–Ramanujan identities
  function rrCounts(N,mod=5){ const resid=(n,S)=>{ const p=new Array(N+1).fill(0); p[0]=1; for(let k=1;k<=N;k++) if(S.includes(k%mod)) for(let n=k;n<=N;n++) p[n]+=p[n-k]; return p; };
    const gap=(lo)=>{ const D=[...Array(N+2)].map(()=>new Array(N+1).fill(0)); for(let m=N;m>=lo;m--) for(let n=0;n<=N;n++){ D[m][n]=(m+1<=N+1?D[m+1][n]:0)+(n===m?1:0)+(n>m&&m+2<=N+1?D[Math.min(m+2,N+1)][n-m]:0); } return D[lo].map((v,n)=>n===0?1:v); };
    return {a:resid(N,[1,4]),b:gap(1),c:resid(N,[2,3]),d:gap(2)}; }
  function checkRR(f=rrCounts){ const R=f(60); for(let n=0;n<=60;n++){ if(R.a[n]!==R.b[n]) throw Error('first identity fails at '+n+': '+R.a[n]+' vs '+R.b[n]); if(R.c[n]!==R.d[n]) throw Error('second fails at '+n); }
    return 'Rogers–Ramanujan identities, counted both ways for every n up to 60: partitions into parts ending in 1, 4, 6 or 9 (≡ ±1 mod 5) equal partitions whose parts differ by at least 2 ('+R.a[60]+' each at n = 60), and parts ≡ ±2 mod 5 equal those with the extra rule that 1 is not a part ('+R.c[60]+')'; }
  // 11 Ramanujan primes
  function ramPrimes(L=3000,div=2){ const s=new Uint8Array(L+1).fill(1); s[0]=s[1]=0; for(let i=2;i*i<=L;i++) if(s[i]) for(let j=i*i;j<=L;j+=i) s[j]=0; const pi=new Int32Array(L+1); for(let i=1;i<=L;i++) pi[i]=pi[i-1]+s[i];
    const c=x=>pi[x]-pi[Math.floor(x/div)], R=[]; for(let n=1;n<=10;n++){ let last=0; for(let x=1;x<=L;x++) if(c(x)<n) last=x; R.push(last+1); } return {R,isP:x=>!!s[x]}; }
  function checkRamPrimes(f=ramPrimes){ const {R,isP}=f(); const want=[2,11,17,29,41,47,59,67,71,97]; want.forEach((v,i)=>{ if(R[i]!==v) throw Error('R'+(i+1)+' = '+R[i]); }); if(!R.every(isP)) throw Error('not prime');
    return 'Ramanujan primes (1919, from his short proof of Bertrand’s postulate): Rₙ is the point after which there are always at least n primes between x/2 and x; computed to 3,000: '+R.join(', ')+', all prime, and R₁ = 2 is Bertrand’s postulate itself'; }
  // 12 1 + 2 + 3 + … = −1/12, smoothed
  const smooth=N=>{ const q=Math.exp(-1/N); return q/(1-q)**2-N*N; };
  function checkTwelfth(f=smooth){ const e=[10,100].map(N=>Math.abs(f(N)+1/12)); if(!(e[0]<1e-3&&e[1]<1e-5)) throw Error('constant term not −1/12: '+e); let s=0; for(let n=1;n<=100;n++) s+=n; if(s!==5050) throw Error('control');
    return 'Σ n·e^(−n/N), the counting numbers gently faded out, equals N² − 1/12 + (tiny): the leftover after removing N² is −1/12 to '+e[0].toExponential(1)+' at N = 10 and '+e[1].toExponential(1)+' at N = 100, the value Ramanujan wrote to Hardy in 1913 (ζ(−1)); the plain sum is still 5,050 at 100 and diverges (control)'; }
  // 13 Rogers–Ramanujan continued fraction
  function cfrac(q,depth=40){ let v=1; for(let k=depth;k>=1;k--) v=1+q**k/v; return Math.pow(q,.2)/v; }
  function cprod(q){ let r=Math.pow(q,.2); for(let n=1;n<400;n++) r*=(1-q**(5*n-1))*(1-q**(5*n-4))/((1-q**(5*n-2))*(1-q**(5*n-3))); return r; }
  function checkCF(f=cfrac){ const q=Math.exp(-TAU), want=Math.sqrt((5+Math.sqrt(5))/2)-(1+Math.sqrt(5))/2; if(Math.abs(f(q)-want)>1e-12) throw Error('R(e^−2π) = '+f(q));
    const R=lcg(3); for(let i=0;i<20;i++){ const x=.05+.8*R(); if(Math.abs(f(x,400)-cprod(x))>1e-9) throw Error('fraction ≠ product at q = '+x); }
    return 'the Rogers–Ramanujan continued fraction q^(1/5)/(1 + q/(1 + q²/(1 + …))) at q = e^(−2π) is exactly √((5 + √5)/2) − φ = '+want.toFixed(10)+', one of the formulas that convinced Hardy (“they must be true, because… no one would have had the imagination to invent them”); and it equals its infinite product at 20 random q'; }
  // 14 the termite partition: Resnick's termites gather scattered chips into piles
  function termites({n=60,chips=600,ants=80,steps=3000,R,sense=true}){ const g=new Uint8Array(n*n); let placed=0; while(placed<chips){ const i=(R()*n*n)|0; if(!g[i]){ g[i]=1; placed++; } }
    const T=[...Array(ants)].map(()=>({x:(R()*n)|0,y:(R()*n)|0,c:0}));
    const nb=()=>{ let s=0; for(let y=0;y<n;y++) for(let x=0;x<n;x++) if(g[y*n+x]){ for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++) if(dx||dy) s+=g[((y+dy+n)%n)*n+(x+dx+n)%n]; } return s/chips; };
    const before=nb();
    for(let s=0;s<steps;s++) for(const t of T){ for(let k=0;k<5;k++){ t.x=(t.x+((R()*3)|0)-1+n)%n; t.y=(t.y+((R()*3)|0)-1+n)%n; const i=t.y*n+t.x;
        if(!t.c&&g[i]){ g[i]=0; t.c=1; break; }
        if(t.c&&(sense?g[i]:R()<.2)){ // carrying: on meeting a chip, drop yours in a free cell beside it (blind termites drop at random)
          for(let tr=0;tr<8;tr++){ const x=(t.x+((R()*3)|0)-1+n)%n, y=(t.y+((R()*3)|0)-1+n)%n, j=y*n+x; if(!g[j]){ g[j]=1; t.c=0; break; } } if(!t.c) break; } } }
    let held=0; for(const t of T) held+=t.c; return {before,after:nb(),held,grid:g}; }
  function checkTermites(f=termites){ let on=0, off=0, b=0; for(let s=0;s<3;s++){ const a=f({R:lcg(90+s)}), c=f({R:lcg(90+s),sense:false}); on+=a.after; off+=c.after; b+=a.before; } on/=3; off/=3; b/=3;
    if(!(on>1.4*b)) throw Error('piles did not form: neighbours '+b.toFixed(2)+' → '+on.toFixed(2)); if(!(off<1.15*b)) throw Error('control: random droppers made piles ('+off.toFixed(2)+')');
    return 'the termite partition: 80 termites wander a 60 × 60 floor of 600 scattered chips; each picks up a chip it bumps into and drops it beside the next chip it meets, and nothing else; across 3 colonies a chip’s neighbours rise from '+b.toFixed(2)+' to '+on.toFixed(2)+' (piles, unplanned), while termites that drop at random (control) leave '+off.toFixed(2)+' (Resnick, 1994)'; }
  const CHECKS=[['1','checkTaxi'],['2','checkPi'],['3','checkCongruence'],['4','checkHR'],['5','checkRadical'],['6','checkHCN'],['7','checkLR'],['8','checkTau'],['9','checkEllipse'],['10','checkRR'],['11','checkRamPrimes'],['12','checkTwelfth'],['13','checkCF']];
  const API={PI,TAU,lcg,taxicab,checkTaxi,piSeries,leibniz,checkPi,partitions,checkCongruence,hr,checkHR,radical,checkRadical,hcn,expo,checkHCN,KLR,twoSquares,criterion,checkLR,tau,checkTau,perimeter,ram1,ram2,checkEllipse,rrCounts,checkRR,ramPrimes,checkRamPrimes,smooth,checkTwelfth,cfrac,cprod,checkCF,termites,checkTermites,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const tm=checkTermites();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+tm+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=RAMANUJAN_LIB;
