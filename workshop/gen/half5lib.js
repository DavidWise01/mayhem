// HALFE_LIB: half-step slots, 45 years off the main walk, where the record is rich: 945 … 1935, plus 1980 closing the main walk.
// 945 al-Uqlidisi (952) · 1035 al-Biruni (c. 1025) · 1125 al-Khazini (1121) · 1215 Sharaf al-Din al-Tusi (d. 1213) · 1305 Zhu Shijie (1303) · 1395 Madhava (c. 1400) · 1485 Chuquet (1484) · 1575 Bombelli (1572) · 1665 Huygens (1657) · 1755 Euler (1763) · 1845 Hamilton (1843) · 1935 Fisher (1935) · 1980 Appel and Haken (1976).
// The fourteenth: an excitable medium that organises itself into rotating spiral waves, against one with no recovery time; a blind colony rejected; the cumulative ledger.
const HALFE_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const D2R=Math.PI/180;

  // 945 · al-Uqlidisi: decimal fractions, halving 19 five times to 0'59375
  function halveDigits(k,n,base=10){ let num=BigInt(k), den=2n**BigInt(n); const B=BigInt(base); const ip=num/den; let r=num%den; const d=[]; for(let i=0;i<60&&r>0n;i++){ r*=B; d.push(Number(r/den)); r%=den; } return {ip,d,ends:r===0n}; }
  function checkUqlidisi(base=10){ const h=halveDigits(19,5,base); let ok=true; for(let n=1;n<=20;n++) for(const k of [1,3,7,19,99]){ const x=halveDigits(k,n,base); if(!(x.ends&&x.d.length<=n)) ok=false; }
    if(!(ok&&h.d.join('')==='59375')) throw Error('19 halved five times comes out '+h.d.join('').slice(0,12)+(h.ends?'':'… without end')+' in base '+base);
    return 'al-Uqlidisi (Kitab al-fusul fi al-hisab al-Hindi, Damascus, 952): the first known decimal fractions, written with a mark after the units; halving 19 five times gives 0′59375, as he does it (19/32); and every odd number halved n times ends after at most n decimal places (checked n = 1 … 20), because 10 contains the factor 2: one division by 2 costs one more decimal'; }

  // 1035 · al-Biruni: the Earth's radius from one mountain: R = h cos α / (1 − cos α)
  function checkBiruni(formula='dip'){ const h=652.055, a=34/60*D2R, cub=0.4933; const R=formula==='dip'?h*Math.cos(a)/(1-Math.cos(a)):h/a, km=R*cub/1000, sens=(h*Math.cos(a+D2R/60)/(1-Math.cos(a+D2R/60)))*cub/1000;
    if(!(km>6000&&km<7200)) throw Error('a dip of 34′ from 652 cubits puts the Earth’s radius at '+km.toFixed(0)+' km');
    return 'Abu Rayhan al-Biruni (near Nandana, c. 1025): from a mountain 652.055 cubits high he saw the horizon dip 34′ below level; the line of sight grazing the Earth makes cos α = R/(R + h), so R = h cos α/(1 − cos α) = '+Math.round(R).toLocaleString('en')+' cubits, about '+km.toFixed(0)+' km at 0.4933 m to the cubit (true mean 6,371); one minute more of dip would make it '+sens.toFixed(0)+' km: one observer, one day, an Earth within a few percent'; }

  // 1125 · al-Khazini: the balance of wisdom: how much gold in an alloy, from its weight in air and in water
  function alloy(mg,ms,rg=19.3,rs=10.5){ const W=mg+ms, V=mg/rg+ms/rs; return {W,Wwater:W-V}; }
  function goldFrom(W,Ww,rg=19.3,rs=10.5,mode='volume'){ const V=W-Ww; if(mode==='volume') return (V-W/rs)/(1/rg-1/rs); const rho=W/V; return W*(rho-rs)/(rg-rs); }
  function checkKhazini(mode='volume'){ const r=lcg(9); let worst=0; for(let i=0;i<1000;i++){ const mg=r()*1000, ms=r()*1000, {W,Wwater}=alloy(mg,ms); worst=Math.max(worst,Math.abs(goldFrom(W,Wwater,19.3,10.5,mode)-mg)/W); }
    if(!(worst<1e-12)) throw Error('the gold recovered from weighing is off by up to '+(worst*100).toFixed(2)+'% of the alloy');
    return 'al-Khazini (Kitab mizan al-hikma, Merv, 1121): weigh an alloy in air (W) and in water (W′); the loss W − W′ is its volume in water-weight, and since volumes add, gold = (V − W/ρs)/(1/ρg − 1/ρs) recovers the gold in 1,000 random gold–silver alloys to '+worst.toExponential(0)+' of the weight (gold 19.3, silver 10.5 times water); his tables of specific gravities were good to about 1%; Archimedes’ crown, done properly'; }

  // 1215 · Sharaf al-Din al-Tusi: x³ + d = bx² has a positive root only if d ≤ 4b³/27, the largest value of bx² − x³
  function hasRoot(b,d){ const f=x=>x*x*x-b*x*x+d; let mn=Infinity; for(let i=0;i<=4000;i++){ const x=i/4000*b*1.2; mn=Math.min(mn,f(x)); } return mn<=1e-9*(1+d); }
  function checkSharaf(k=4/27){ const r=lcg(13); let bad=0; for(let i=0;i<3000;i++){ const b=.5+r()*5, d=r()*1.2*4*b**3/27; if(hasRoot(b,d)!==(d<=k*b**3*(1+1e-6))) bad++; }
    if(bad) throw Error('the threshold '+k.toFixed(4)+'·b³ misjudges '+bad+' of 3,000 cubics');
    return 'Sharaf al-Din al-Tusi (Treatise on Equations, before 1213): x³ + d = bx² has a positive solution exactly when d does not exceed the greatest value of bx² − x³, reached at x = 2b/3, namely 4b³/27; tested on 3,000 random cubics by searching for a root: no disagreement: he found the maximum without calculus, five centuries before the derivative'; }

  // 1305 · Zhu Shijie: the triangle of coefficients to the eighth power, and digit-by-digit root extraction (Jade Mirror of the Four Unknowns, 1303)
  function cubeRootDigits(N,shift=true){ const s=N.toString(); const groups=[]; let i=s.length%3||3; groups.push(+s.slice(0,i)); for(;i<s.length;i+=3) groups.push(+s.slice(i,i+3)); let root=0, rem=0; for(const gp of groups){ rem=rem*1000+gp; let d=0; const base=shift?root*10:root; while(Math.pow(base+d+1,3)-Math.pow(base,3)<=rem+0*1&&Math.pow(base+d+1,3)<=Math.pow(base,3)+rem) d++; rem=rem-(Math.pow(base+d,3)-Math.pow(base,3)); root=base+d; } return {root,rem}; }
  function checkZhu(shift=true){ const T=[[1]]; for(let n=1;n<=8;n++){ const p=T[n-1], row=[1]; for(let k=1;k<n;k++) row.push(p[k-1]+p[k]); row.push(1); T.push(row); } const okT=T[8].join(',')==='1,8,28,56,70,56,28,8,1'; const c=cubeRootDigits(1860867,shift);
    if(!(okT&&c.root===123&&c.rem===0)) throw Error('the cube root of 1,860,867 comes out '+c.root+' with '+c.rem+' left over');
    return 'Zhu Shijie (Siyuan yujian, Jade Mirror of the Four Unknowns, 1303): the “ancient method” triangle down to the eighth row, '+T[8].join(', ')+' (each number the sum of the two above, 350 years before Pascal), and the extraction of roots digit by digit by shifting and subtracting: ∛1,860,867 = '+c.root+' exactly, three steps, one per group of three digits'; }

  // 1395 · Madhava: π/4 = 1 − 1/3 + 1/5 − …, and a correction term that turns a slow series into a fast one
  function madhava(n,corr=3){ let s=0; for(let k=0;k<n;k++) s+=(k%2?-1:1)/(2*k+1); const m=2*n, sg=n%2?-1:1; const f=corr===0?0:corr===1?1/(2*m):corr===2?(m/2)/(m*m+1):(m*m+4)/(2*m*(m*m+5)); return 4*(s+sg*f); }
  function checkMadhava(corr=3){ const n=30, plain=madhava(n,0), c=madhava(n,corr);
    if(!(Math.abs(c-Math.PI)<1e-9)) throw Error('thirty terms give π as '+c.toFixed(10)+', off by '+Math.abs(c-Math.PI).toExponential(1));
    return 'Madhava of Sangamagrama (Kerala, c. 1400; known through his school): π/4 = 1 − 1/3 + 1/5 − … creeps (30 terms: '+plain.toFixed(8)+', off by '+Math.abs(plain-Math.PI).toExponential(1)+'), but stopping after n terms and adding the correction ±(m² + 4)/(2m(m² + 5)) with m = 2n gives '+c.toFixed(12)+', off by '+Math.abs(c-Math.PI).toExponential(1)+'; his value 2,827,433,388,233/900,000,000,000 = '+(2827433388233/9e11).toFixed(12)+' is right to 11 decimals, centuries before Gregory and Leibniz found the series'; }

  // 1485 · Nicolas Chuquet: the rule of mean numbers: between two fractions take (a + c)/(b + d)
  function meanRule(N,steps=40,mode='mediant'){ let a=Math.floor(Math.sqrt(N)), b=1, c=a+1, d=1; const out=[]; for(let i=0;i<steps;i++){ let p,q; if(mode==='mediant'){ p=a+c; q=b+d; } else { p=a*d+c*b; q=2*b*d; } out.push([p,q]); if(p*p<N*q*q){ a=p; b=q; } else { c=p; d=q; } } return {out,a,b,c,d}; }
  const gcdN=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; };
  function checkChuquet(mode='mediant'){ const R=meanRule(6,40,mode); const unimod=R.c*R.b-R.a*R.d===1, lowest=R.out.every(([p,q])=>gcdN(p,q)===1), v=R.a/R.b;
    if(!(unimod&&lowest&&Math.abs(v-Math.sqrt(6))<1e-6)) { const det=R.c*R.b-R.a*R.d; throw Error('the bracketing fractions stop being neighbours ('+(isFinite(det)?'cb − ad = '+det:'their denominators double each step and overflow')+')'); }
    return 'Nicolas Chuquet (Triparty en la science des nombres, Lyon, 1484; also the names byllion and tryllion and exponents written as numbers): to approach √6, trap it between two fractions and take their “mean number” (a + c)/(b + d), keeping whichever side holds the root; after 40 steps the bounds '+R.a+'/'+R.b+' and '+R.c+'/'+R.d+' squeeze √6 to '+Math.abs(v-Math.sqrt(6)).toExponential(1)+', every new fraction already in lowest terms and the two bounds always neighbours (cb − ad = 1): the tree of fractions found again by Stern and Brocot in the 1850s'; }

  // 1575 · Bombelli: (2 + √−1)³ = 2 + 11√−1, so the cubic x³ = 15x + 4 gets its real root 4 through impossible numbers
  const cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
  function ccbrt(z){ const r=Math.hypot(z[0],z[1]), t=Math.atan2(z[1],z[0]); return [Math.cbrt(r)*Math.cos(t/3),Math.cbrt(r)*Math.sin(t/3)]; }
  function checkBombelli(complex=true){ const c=cm(cm([2,1],[2,1]),[2,1]); const r=lcg(17); let worst=0; for(let i=0;i<2000;i++){ const r1=r()*4-2, r2=r()*4-2, r3=-(r1+r2), p=r1*r2+r2*r3+r3*r1, q=-r1*r2*r3; const D=(q/2)**2+(p/3)**3; let x; if(complex){ const u=ccbrt([-q/2,Math.sqrt(Math.max(0,-D))]); x=2*u[0]; } else { x=Math.cbrt(-q/2)*2; } worst=Math.max(worst,Math.min(...[r1,r2,r3].map(v=>Math.abs(v-x)))); }
    if(!(c[0]===2&&c[1]===11&&worst<1e-9)) throw Error('Cardano’s rule misses a real root by up to '+worst.toFixed(3)+' when the square root is negative');
    return 'Rafael Bombelli (L’Algebra, 1572): for x³ = 15x + 4 Cardano’s rule asks for ∛(2 + √−121) + ∛(2 − √−121); Bombelli guessed (2 + √−1)³ = '+c[0]+' + '+c[1]+'√−1 = 2 + √−121, so the sum is (2 + √−1) + (2 − √−1) = 4, a real root reached through “impossible” numbers; with complex cube roots the rule finds a true root of 2,000 random cubics with three real roots, worst error '+worst.toExponential(0)+': the first rules of arithmetic for complex numbers'; }

  // 1665 · Huygens: De ratiociniis in ludo aleae (1657), problem 5: twelve counters each, 11 against 14 with three dice: the odds are 5¹² to 9¹²
  function checkHuygens(power=12){ let c11=0,c14=0; for(let a=1;a<=6;a++) for(let b=1;b<=6;b++) for(let c=1;c<=6;c++){ const s=a+b+c; if(s===11) c11++; if(s===14) c14++; } const p=c11, q=c14, ratio=Math.pow(q/p,power), r=lcg(23); let winsB=0; const T=20000; for(let t=0;t<T;t++){ let A=12; while(A>0&&A<24){ const s=Math.floor(r()*6)+Math.floor(r()*6)+Math.floor(r()*6)+3; if(s===11) A++; else if(s===14) A--; } if(A===0) winsB++; } const sim=winsB/(T-winsB);
    if(!(c11===27&&c14===15&&Math.abs(sim/ratio-1)<0.15&&power===12)) throw Error('the odds come out '+ratio.toExponential(3)+', and simulation gives '+sim.toExponential(3));
    return 'Christiaan Huygens (De ratiociniis in ludo aleae, 1657), problem 5: A and B have 12 counters each; three dice are thrown, A takes one from B on 11, B takes one from A on 14; three dice make 11 in 27 ways and 14 in 15, so by gambler’s ruin the odds of B winning all to A winning all are (15/27)¹² = 5¹² : 9¹² = 244,140,625 : 282,429,536,481 (Huygens’ answer); 20,000 simulated games give '+sim.toExponential(3)+' against '+ratio.toExponential(3)+': the first printed treatise on expected value'; }

  // 1755 · Euler: a^φ(n) ≡ 1 (mod n) for a coprime to n (1763), Fermat's little theorem made general
  const phi=n=>{ let r=n, m=n; for(let p=2;p*p<=m;p++) if(m%p===0){ while(m%p===0) m/=p; r-=r/p; } if(m>1) r-=r/m; return r; };
  const pm=(b,e,m)=>{ let r=1n, B=BigInt(b)%BigInt(m), E=BigInt(e); const M=BigInt(m); while(E>0n){ if(E&1n) r=r*B%M; B=B*B%M; E>>=1n; } return r; };
  function checkEuler(exp='phi'){ let tested=0, bad=0; for(let n=2;n<=400;n++){ const e=exp==='phi'?phi(n):n-1; for(let a=1;a<n;a+=Math.max(1,Math.floor(n/9))){ if(gcdN(a,n)!==1) continue; tested++; if(pm(a,e,n)!==1n) bad++; } }
    if(bad) throw Error(bad+' of '+tested+' cases fail: a^('+(exp==='phi'?'φ(n)':'n − 1')+') is not 1 mod n');
    return 'Leonhard Euler (Theoremata arithmetica nova methodo demonstrata, 1763): for a coprime to n, a^φ(n) ≡ 1 (mod n), φ(n) counting the numbers below n coprime to it; '+tested.toLocaleString('en')+' pairs with n ≤ 400 all hold; with n − 1 in place of φ(n) (Fermat’s form, true only for primes) it fails for composite n, the planted fault; this is the rule that makes RSA encryption work'; }

  // 1845 · Hamilton: quaternions (1843): i² = j² = k² = ijk = −1, and rotations in three dimensions
  function qm(a,b,commute=false){ if(commute) return [a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[2]*b[0],a[0]*b[3]+a[3]*b[0]]; return [a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]]; }
  function checkHamilton(commute=false){ const i=[0,1,0,0], j=[0,0,1,0], k=[0,0,0,1], ijk=qm(qm(i,j,commute),k,commute); const r=lcg(31); let worst=0; for(let t=0;t<500;t++){ const ax=[r()-.5,r()-.5,r()-.5], n=Math.hypot(...ax), u=ax.map(v=>v/n), th=r()*6.28, q=[Math.cos(th/2),...u.map(v=>v*Math.sin(th/2))], qc=[q[0],-q[1],-q[2],-q[3]], v=[0,r()-.5,r()-.5,r()-.5]; const w=qm(qm(q,v,commute),qc,commute); const dot=u[0]*v[1]+u[1]*v[2]+u[2]*v[3], cr=[u[1]*v[3]-u[2]*v[2],u[2]*v[1]-u[0]*v[3],u[0]*v[2]-u[1]*v[1]], rod=[1,2,3].map(m=>v[m]*Math.cos(th)+cr[m-1]*Math.sin(th)+u[m-1]*dot*(1-Math.cos(th))); worst=Math.max(worst,...rod.map((x,m)=>Math.abs(x-w[m+1]))); }
    if(!(ijk[0]===-1&&worst<1e-12)) throw Error('ijk = '+ijk.join(',')+' and q v q* misses the rotation by up to '+worst.toFixed(3));
    return 'William Rowan Hamilton (Brougham Bridge, Dublin, 16 October 1843, where he carved i² = j² = k² = ijk = −1): with that one rule, products of quaternions don’t commute (ij = k but ji = −k), and q v q* turns any vector v about the axis of q by twice its angle: 500 random rotations match Rodrigues’ formula to '+worst.toExponential(0)+'; how spacecraft and video games turn things today'; }

  // 1935 · Fisher: the lady tasting tea (The Design of Experiments, 1935): 8 cups, 4 milk first; guessing all right by luck is 1 in 70
  const C=(n,k)=>{ let r=1; for(let i=1;i<=k;i++) r=r*(n-k+i)/i; return r; };
  function checkFisher(model='hyper'){ const pAll=model==='hyper'?1/C(8,4):Math.pow(.5,8), p3=model==='hyper'?(C(4,3)*C(4,1)+1)/C(8,4):0; const r=lcg(37); let hit=0; const T=200000; for(let t=0;t<T;t++){ const cups=[0,1,2,3,4,5,6,7]; for(let i=7;i>0;i--){ const j=Math.floor(r()*(i+1)); [cups[i],cups[j]]=[cups[j],cups[i]]; } if(cups.slice(0,4).every(c=>c<4)) hit++; } const sim=hit/T;
    if(!(Math.abs(sim-pAll)<0.002)) throw Error('chance of a perfect score by luck comes out '+pAll.toFixed(5)+' but a shuffle gives '+sim.toFixed(5));
    return 'Ronald Fisher (The Design of Experiments, 1935): a lady says she can taste whether the milk went in first; eight cups, four of each, in random order; if she cannot tell, she picks the right four by luck with chance 1/C(8,4) = 1/70 = '+pAll.toFixed(5)+' (200,000 shuffles: '+sim.toFixed(5)+'), and gets at least three right with chance 17/70 = '+p3.toFixed(4)+', too common to prove anything: the exact test, randomisation and the null hypothesis in one teacup (treating each cup as a coin toss, 1/256, is the planted fault)'; }

  // 1980 · Appel and Haken (1976): four colours suffice for every map; here random maps, coloured by search, never need a fifth
  function triangulation(n,r){ const E=new Set(), adj=Array.from({length:n},()=>new Set()); const add=(a,b)=>{ adj[a].add(b); adj[b].add(a); }; add(0,1); add(1,2); add(2,0); let T=[[0,1,2],[0,1,2]]; for(let v=3;v<n;v++){ const ti=Math.floor(r()*T.length), [a,b,c]=T[ti]; add(v,a); add(v,b); add(v,c); T.splice(ti,1,[a,b,v],[b,c,v],[c,a,v]); } return adj; }
  function colour(adj,k){ const n=adj.length, col=new Int8Array(n).fill(-1), order=[...Array(n).keys()].sort((a,b)=>adj[b].size-adj[a].size); let nodes=0; const go=i=>{ if(i===n) return true; if(++nodes>2e6) return false; const v=order[i]; for(let c=0;c<k;c++){ let ok=true; for(const w of adj[v]) if(col[w]===c){ ok=false; break; } if(ok){ col[v]=c; if(go(i+1)) return true; col[v]=-1; } } return false; }; return go(0); }
  function checkAppelHaken(k=4){ const r=lcg(41); let ok=0, need4=0; const T=150; for(let t=0;t<T;t++){ const adj=triangulation(40+Math.floor(r()*40),r); if(colour(adj,k)) ok++; if(!colour(adj,3)) need4++; }
    if(ok!==T) throw Error(k+' colours manage only '+ok+' of '+T+' random maps');
    return 'Kenneth Appel and Wolfgang Haken (Illinois, 1976): every map can be coloured with four colours so that no two neighbours match, proved by reducing it to 1,936 configurations checked by computer, the first major proof that needed one; here 150 random maps (planar triangulations of 40–80 regions) all take four colours by search, and '+need4+' of them cannot be done with three'; }

  // 14 · an excitable medium (Greenberg and Hastings, 1978): cells rest, fire, then recover; random sparks organise into rotating spiral waves
  function gh({L=96,n=8,steps=600,seed=1,refr=true}={}){ const r=lcg(seed); let s=new Uint8Array(L*L); for(let i=0;i<L*L;i++) s[i]=Math.floor(r()*n); const N=n; let act=[]; for(let t=0;t<steps;t++){ const ns=new Uint8Array(L*L); for(let y=0;y<L;y++) for(let x=0;x<L;x++){ const i=y*L+x, v=s[i]; if(v===0){ const nb=[s[y*L+(x+1)%L],s[y*L+(x+L-1)%L],s[((y+1)%L)*L+x],s[((y+L-1)%L)*L+x]]; ns[i]=nb.some(w=>w===1)?1:0; } else ns[i]=refr?(v+1)%N:0; } s=ns; let a=0; for(let i=0;i<L*L;i++) if(s[i]===1) a++; act.push(a/(L*L)); }
    let cores=0; const ph=v=>v/N*2*Math.PI, wrap=d=>{ while(d>Math.PI) d-=2*Math.PI; while(d<-Math.PI) d+=2*Math.PI; return d; }; for(let y=0;y<L;y++) for(let x=0;x<L;x++){ const a=s[y*L+x], b=s[y*L+(x+1)%L], c=s[((y+1)%L)*L+(x+1)%L], d=s[((y+1)%L)*L+x]; const w=wrap(ph(b)-ph(a))+wrap(ph(c)-ph(b))+wrap(ph(d)-ph(c))+wrap(ph(a)-ph(d)); if(Math.abs(w)>3) cores++; } return {act,cores,s}; }
  function checkSpirals(blind=false){ const runs=[1,2,3].map(sd=>gh({seed:sd,refr:!blind})), ctrl=gh({seed:9,refr:false}); const late=runs.map(R=>R.act.slice(-100)), alive=late.every(a=>Math.min(...a)>0.01), period=runs.map(R=>{ const a=R.act.slice(-200), m=a.reduce((p,q)=>p+q)/a.length; return m; });
    const cores0=gh({seed:1,refr:!blind,steps:1}).cores; if(!(alive&&runs.every(R=>R.cores>0&&R.cores<cores0/4))) throw Error('no self-sustaining spirals: activity '+late.map(a=>Math.min(...a).toFixed(3)).join(', ')+', cores '+runs.map(R=>R.cores).join(', '));
    if(!(ctrl.cores===0)) throw Error('control');
    return 'an excitable medium (Greenberg and Hastings, 1978): 96 × 96 cells, each resting, firing, or recovering through 6 refractory steps, a resting cell firing when a neighbour fires; started from random states, the '+cores0.toLocaleString('en')+' random phase defects anneal to '+runs.map(R=>R.cores).join(', ')+' spiral cores that keep the medium firing for good (about 1 cell in '+Math.round(1/(period.reduce((a,b)=>a+b)/3))+' firing at any moment, never dying out in 600 steps), the shape of heart arrhythmias and the Belousov–Zhabotinsky reaction; with no recovery time (control) the medium just flickers on and off like a checkerboard, with '+ctrl.cores+' spiral cores'; }

  const CHECKS=[['1','checkUqlidisi'],['2','checkBiruni'],['3','checkKhazini'],['4','checkSharaf'],['5','checkZhu'],['6','checkMadhava'],['7','checkChuquet'],['8','checkBombelli'],['9','checkHuygens'],['10','checkEuler'],['11','checkHamilton'],['12','checkFisher'],['13','checkAppelHaken']];
  const API={lcg,halveDigits,checkUqlidisi,checkBiruni,alloy,goldFrom,checkKhazini,hasRoot,checkSharaf,cubeRootDigits,checkZhu,madhava,checkMadhava,meanRule,checkChuquet,cm,ccbrt,checkBombelli,checkHuygens,phi,checkEuler,qm,checkHamilton,C,checkFisher,triangulation,colour,checkAppelHaken,gh,checkSpirals,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkSpirals();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HALFE_LIB;
