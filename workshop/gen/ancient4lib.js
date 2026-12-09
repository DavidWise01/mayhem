// ANCIENTD_LIB: fourth thirteen: slots every 90 years from 810 to 1890 CE.
// 810 al-Khwarizmi (c. 820) · 900 Thabit ibn Qurra (d. 901) · 990 Abu'l-Wafa (c. 980) · 1080 Omar Khayyam (1079) · 1170 Bhaskara II (1150) · 1260 Nasir al-Din al-Tusi (1259) · 1350 Nicole Oresme (c. 1350) · 1440 al-Kashi (1424) · 1530 Tartaglia (1535) · 1620 John Napier (1614) · 1710 Jacob Bernoulli (1713) · 1800 Gauss (1801) · 1890 Poincaré (1890).
// The fourteenth: percolation, a path across appearing all at once at a threshold, against a board too sparse to connect; a blind colony rejected; the cumulative ledger.
const ANCIENTD_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const D2R=Math.PI/180;

  // 810 · al-Khwarizmi: a square and ten roots equal thirty-nine; complete the square
  function completeSquare(b,c,half=true){ const h=half?b/2:b; return Math.sqrt(c+h*h)-h; }
  function checkKhwarizmi(half=true){ const x=completeSquare(10,39,half); const r=lcg(3); let worst=0; for(let i=0;i<1000;i++){ const b=r()*50, c=r()*500, y=completeSquare(b,c,half); worst=Math.max(worst,Math.abs(y*y+b*y-c)/(c+1)); }
    if(!(x===3&&worst<1e-12)) throw Error('a square and ten roots equal to thirty-nine gives x = '+x.toFixed(3)+', and the rule misses by '+worst.toExponential(1));
    return 'al-Khwarizmi (al-Jabr, c. 820, Baghdad): “a square and ten roots equal thirty-nine”: draw the square x², add two strips of 5 × x, complete the corner with 5 × 5 = 25: (x + 5)² = 39 + 25 = 64, so x + 5 = 8 and x = '+x+'; the same steps solve 1,000 random x² + bx = c to '+worst.toExponential(0)+'; his name became “algorithm”, his title “algebra”'; }

  // 900 · Thabit ibn Qurra: a rule that makes amicable pairs
  const sigma=n=>{ let s=1; for(let d=2;d*d<=n;d++) if(n%d===0){ s+=d; if(d*d!==n) s+=n/d; } return n===1?0:s; };
  const isPrime=n=>{ if(n<2) return false; for(let d=2;d*d<=n;d++) if(n%d===0) return false; return true; };
  function checkThabit(k=3){ const out=[]; for(let n=2;n<=8;n++){ const p=k*2**(n-1)-1, q=k*2**n-1, r=9*2**(2*n-1)-1; if(isPrime(p)&&isPrime(q)&&isPrime(r)){ const a=2**n*p*q, b=2**n*r; out.push([n,a,b,sigma(a)===b&&sigma(b)===a]); } }
    if(!(out.length===3&&out.every(o=>o[3]))) throw Error('the rule gives '+out.length+' pairs, '+out.filter(o=>o[3]).length+' of them amicable');
    return 'Thabit ibn Qurra (d. 901, Baghdad): if p = 3·2ⁿ⁻¹ − 1, q = 3·2ⁿ − 1 and r = 9·2²ⁿ⁻¹ − 1 are all prime, then 2ⁿpq and 2ⁿr are amicable (each one’s proper divisors add up to the other); for n up to 8 the primes line up only at n = '+out.map(o=>o[0]).join(', ')+', giving '+out.map(o=>o[1].toLocaleString('en')+' and '+o[2].toLocaleString('en')).join('; ')+', every pair checked by summing divisors (the second found again by Fermat, the third by Descartes)'; }

  // 990 · Abu'l-Wafa: sin ½° by interpolating between sines reached by halving: sin(15/32°) and sin(18/32°)
  function checkAbulWafa(lo=15/32,hi=18/32){ const s1=Math.sin(lo*D2R), s2=Math.sin(hi*D2R), est=s1+(0.5-lo)/(hi-lo)*(s2-s1), tr=Math.sin(0.5*D2R), sx=[0,31,24,55,54,55], his=sx.reduce((a,v,i)=>a+v/Math.pow(60,i),0)/60;
    if(!(Math.abs(est-tr)<5e-9)) throw Error('interpolating between '+(lo*60).toFixed(1)+'′ and '+(hi*60).toFixed(1)+'′ misses sin ½° by '+Math.abs(est-tr).toExponential(1));
    return 'Abu’l-Wafa al-Buzjani (c. 980, Baghdad): sin ½° cannot be reached by halving from known angles, so he halved to 15/32° and 18/32° and interpolated a third of the way: '+est.toFixed(12)+' against the true '+tr.toFixed(12)+' (off by '+Math.abs(est-tr).toExponential(1)+', right to 8 decimal places); his sexagesimal value with R = 60, 0;31,24,55,54,55, gives '+his.toFixed(12)+' (off by '+Math.abs(his-tr).toExponential(1)+'), eight decimal places; he also stated the sine addition rule cleanly'; }

  // 1080 · Omar Khayyam: the Jalali calendar, 8 leap days in 33 years
  function checkKhayyam(leaps=8,cycle=33){ const yr=365+leaps/cycle, trop=365.24219, err=Math.abs(yr-trop), every=1/err, greg=1/Math.abs(365.2425-trop), jul=1/Math.abs(365.25-trop);
    if(!(every>3000)) throw Error('a year of '+yr.toFixed(5)+' days drifts a day every '+every.toFixed(0)+' years');
    return 'Omar Khayyam (Jalali calendar, 1079, Isfahan): 8 leap years in every 33 gives a year of 365 + 8/33 = '+yr.toFixed(6)+' days against the tropical '+trop+', a day’s drift every '+Math.round(every).toLocaleString('en')+' years; the Gregorian rule (1582) drifts a day every '+Math.round(greg).toLocaleString('en')+', the Julian every '+Math.round(jul)+'; he also solved cubics by intersecting a circle and a parabola'; }

  // 1170 · Bhaskara II: x² − 61y² = 1 by the chakravala, the cyclic method
  function chakravala(N){ N=BigInt(N); const abs=v=>v<0n?-v:v; let a=1n; while((a+1n)*(a+1n)<=N) a++; let b=1n, k=a*a-N, it=0; const rt=a;
    while(k!==1n&&it<200){ it++; const K=abs(k); let best=null; for(let m=1n;m<=2n*rt+K;m++){ if((a+b*m)%K!==0n) continue; if(best===null||abs(m*m-N)<abs(best*best-N)) best=m; } const m=best; const na=(a*m+N*b)/K, nb=(a+b*m)/K, nk=(m*m-N)/k; a=na; b=nb; k=nk; } return {x:a,y:b,it}; }
  function checkBhaskara(exact=true){ const {x,y,it}=chakravala(61); const ok=exact?(x*x-61n*y*y===1n):(Number(x)**2-61*Number(y)**2===1);
    if(!(ok&&x===1766319049n)) throw Error('x² − 61y² comes out '+(exact?'≠ 1':'not exactly 1 in floating point ('+(Number(x)**2-61*Number(y)**2)+')'));
    return 'Bhaskara II (Bijaganita, c. 1150): the chakravala (cyclic) method, choosing each multiplier m to make |m² − 61| smallest, reaches x² − 61y² = 1 in '+it+' steps with x = 1,766,319,049 and y = 226,153,980 (exact BigInt check: x² − 61y² = 1); the same pair Fermat set as a challenge in 1657; in ordinary floating point the check itself fails, the numbers are too big'; }

  // 1260 · al-Tusi: a circle rolling inside one twice its size carries a point along a straight line
  function checkTusi(ratio=2){ const R=1, r=R/ratio; let worst=0; for(let k=0;k<=2000;k++){ const t=k/2000*2*Math.PI, cx=(R-r)*Math.cos(t), cy=(R-r)*Math.sin(t), ph=-(R-r)/r*t, x=cx+r*Math.cos(ph), y=cy+r*Math.sin(ph); worst=Math.max(worst,Math.abs(y)); }
    if(!(worst<1e-12)) throw Error('the point strays '+worst.toFixed(3)+' from the line');
    return 'Nasir al-Din al-Tusi (Maragha observatory, founded 1259): a circle rolling without slipping inside a circle twice its size carries every point of its rim back and forth along a straight diameter (2,001 positions, largest stray '+worst.toExponential(0)+'): straight motion made from circular ones, the “Tusi couple”, used to repair Ptolemy’s planets and found again in Copernicus'; }

  // 1350 · Oresme: the harmonic series grows without end: group the terms 1/2, 1/3 + 1/4, 1/5 … 1/8, each group at least ½
  function checkOresme(pow=1){ const H=[]; let s=0, n=0; for(let k=0;k<=20;k++){ const N=2**k; while(n<N){ n++; s+=1/Math.pow(n,pow); } H.push(s); } let need=0, t=0; while(t<10&&need<1e6){ need++; t+=1/Math.pow(need,pow); }
    if(!H.every((h,k)=>h>=1+k/2-1e-12)) throw Error('the sum to 2^k falls below 1 + k/2: by 2^20 it is '+H[20].toFixed(3)+', converging');
    return 'Nicole Oresme (Paris, c. 1350): 1 + ½ + ⅓ + ¼ + … has no end, because grouped as ½, (⅓ + ¼), (⅕ … ⅛), each group is at least ½; summed exactly to 2ᵏ terms it is never below 1 + k/2 (k = 0 … 20; at 2²⁰ it is '+H[20].toFixed(4)+'), yet it creeps: '+need.toLocaleString('en')+' terms to pass 10; he also drew speed against time as a graph, three centuries before Galileo'; }

  // 1440 · al-Kashi: π to 16 decimals from a polygon of 3·2²⁸ sides (1424)
  function isqrt(n){ if(n<2n) return n; let x=1n<<BigInt(Math.ceil(n.toString(2).length/2)+1); while(true){ const y=(x+n/x)>>1n; if(y>=x) break; x=y; } while(x*x>n) x--; while((x+1n)*(x+1n)<=n) x++; return x; }
  function kashi(doublings=27){ const S=10n**60n; let d=isqrt(3n*S*S); let n=6n; for(let i=0;i<doublings;i++){ d=isqrt(2n*S*S+d*S); n*=2n; } const s=isqrt(4n*S*S-d*d); const pi=n*s/2n; return {pi,S,n}; }
  function checkKashi(doublings=27){ const {pi,S,n}=kashi(doublings); const str=(pi*10n**20n/S).toString(), dig=str[0]+'.'+str.slice(1,21), PI='3.14159265358979323846'; let ok=0; for(let i=0;i<PI.length;i++){ if(dig[i]===PI[i]) ok++; else break; } const dec=ok-2;
    if(!(dec>=16)) throw Error('a polygon of '+n.toLocaleString('en')+' sides gives π right to '+dec+' decimals, not 16');
    return 'Jamshid al-Kashi (Treatise on the Circumference, Samarkand, 1424): doubling a hexagon 27 times to 3·2²⁸ = '+n.toLocaleString('en')+' sides (each step d′ = √(2 + d) on the chord of the supplementary arc, here in 60-digit integer arithmetic) gives π = '+dig.slice(0,20)+'…, right to '+dec+' decimals here; al-Kashi stated 16, the record for 180 years; he chose the number of sides so the error would be smaller than a hair’s width on a circle as big as the heavens'; }

  // 1530 · Tartaglia (and Cardano): the cube and things equal to a number
  function cardano(p,q,sign=1){ const D=(q/2)**2+sign*(p/3)**3; if(D<0) return null; const u=Math.cbrt(q/2+Math.sqrt(D)), v=Math.cbrt(q/2-Math.sqrt(D)); return u+v; }
  function checkTartaglia(sign=1){ const r=lcg(5); let worst=0, irr=0; for(let i=0;i<2000;i++){ const p=r()*20, q=(r()-.5)*40, x=cardano(p,q,sign); if(x===null){ irr++; continue; } worst=Math.max(worst,Math.abs(x**3+p*x-q)/(1+Math.abs(q))); } const x0=cardano(6,20,sign);
    if(!(worst<1e-10&&irr===0)) throw Error('the formula misses x³ + px = q by up to '+worst.toExponential(1)+(irr?', and fails outright for '+irr+' cubics':''));
    const ex=[-15,4]; return 'Niccolò Tartaglia (won the cubic contest of 1535; Cardano published it in 1545): x³ + px = q has the root ∛(q/2 + √((q/2)² + (p/3)³)) + ∛(q/2 − √((q/2)² + (p/3)³)); 2,000 random cubics with p > 0, worst residual '+worst.toExponential(0)+'; x³ + 6x = 20 gives '+x0.toFixed(12)+' (that is, 2); but x³ − 15x = 4 has the real root 4 while the formula asks for √−121, the door through which complex numbers came in (Bombelli, 1572)'; }

  // 1620 · Napier: logarithms from two moving points (1614)
  function napier(geom=true,steps=200000){ const R=1e7, T=1.2, dt=T/steps; let x=R, y=0; const pts=[]; for(let i=0;i<=steps;i++){ if(i%20000===0) pts.push([x,y]); const v=geom?x:R; x-=v*dt; y+=R*dt; } return pts; }
  function checkNapier(geom=true){ const pts=napier(geom), NL=x=>1e7*Math.log(1e7/x); let worst=0; pts.forEach(([x,y])=>{ worst=Math.max(worst,Math.abs(y-NL(x))/1e7); }); const a=5e6, b=8e6, prodOK=Math.abs(NL(a*b/1e7)-(NL(a)+NL(b)))<1e-6;
    if(!(worst<1e-4&&prodOK)) throw Error(isNaN(worst)?'the first point, moving at a steady speed, runs off the end of the line: no logarithm':'the two points do not keep a logarithm: they part by '+(worst*100).toFixed(1)+'% of the radius');
    return 'John Napier (Mirifici logarithmorum canonis descriptio, 1614): one point runs down a line of 10⁷ with speed equal to the distance still to go; another runs at the steady starting speed; the second’s distance is the first one’s logarithm: integrating both in 200,000 steps matches NapLog(x) = 10⁷ ln(10⁷/x) to '+worst.toExponential(0)+' of the radius; it turns products into sums, NapLog(xy/10⁷) = NapLog(x) + NapLog(y) (checked for 5,000,000 × 8,000,000), and NapLog(sin 30°) = '+NL(5e6).toFixed(1)+' = 10⁷ ln 2'; }

  // 1710 · Jacob Bernoulli: the law of large numbers (Ars Conjectandi, 1713): how many draws to be morally certain?
  const lgam=x=>{ const c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,0.1208650973866179e-2,-0.5395239384953e-5]; let y=x, t=x+5.5; t-=(x+.5)*Math.log(t); let s=1.000000000190015; for(const v of c) s+=v/++y; return -t+Math.log(2.5066282746310005*s/x); };
  function within(n,p=0.6,eps=1/50){ const lo=Math.ceil(n*(p-eps)-1e-9), hi=Math.floor(n*(p+eps)+1e-9); let s=0; for(let k=lo;k<=hi;k++) s+=Math.exp(lgam(n+1)-lgam(k+1)-lgam(n-k+1)+k*Math.log(p)+(n-k)*Math.log(1-p)); return s; }
  function checkBernoulli(N=25550){ const P=within(N), target=1000/1001; let lo=1000, hi=N; while(hi-lo>50){ const m=Math.floor((lo+hi)/2); if(within(m)>=target) hi=m; else lo=m; } const e=Math.pow(1+1/1e6,1e6);
    if(!(P>=target)) throw Error('with '+N+' draws the chance of being within 1/50 of 3/5 is only '+P.toFixed(5));
    return 'Jacob Bernoulli (Ars Conjectandi, 1713): drawing from an urn of 3 white to 2 black, he showed that '+N.toLocaleString('en')+' draws make it more than 1,000 times likelier than not that the white fraction lies within 1/50 of 3/5: exact binomial sum '+P.toFixed(6)+' (≥ 1000/1001); his bound was safe but loose, about '+hi.toLocaleString('en')+' draws already suffice; and from compound interest he met e: (1 + 1/n)ⁿ at n = 10⁶ is '+e.toFixed(6)+''; }

  // 1800 · Gauss: quadratic reciprocity, and the 17-gon (Disquisitiones Arithmeticae, 1801)
  const powmod=(b,e,m)=>{ let r=1n; b=BigInt(b)%BigInt(m); let E=BigInt(e); const M=BigInt(m); while(E>0n){ if(E&1n) r=r*b%M; b=b*b%M; E>>=1n; } return r; };
  const leg=(a,p)=>{ const r=powmod(a,(p-1)/2,p); return r===1n?1:-1; };
  function checkGauss(withSign=true){ const P=[]; for(let n=3;n<300;n++) if(isPrime(n)) P.push(n); let bad=0, pairs=0; for(const p of P) for(const q of P){ if(p>=q) continue; pairs++; const s=withSign?((((p-1)/2)*((q-1)/2))%2?-1:1):1; if(leg(p,q)*leg(q,p)!==s) bad++; }
    const r17=Math.sqrt(17), c=(-1+r17+Math.sqrt(34-2*r17)+2*Math.sqrt(17+3*r17-Math.sqrt(34-2*r17)-2*Math.sqrt(34+2*r17)))/16;
    if(bad) throw Error('reciprocity fails for '+bad+' of '+pairs+' prime pairs');
    return 'Carl Friedrich Gauss (Disquisitiones Arithmeticae, 1801): for odd primes p ≠ q, (p|q)(q|p) = (−1)^((p−1)/2 · (q−1)/2), checked by Euler’s criterion for all '+pairs.toLocaleString('en')+' pairs below 300; and the regular 17-gon can be drawn with ruler and compass, because cos(2π/17) is built from square roots alone: '+c.toFixed(15)+' against '+Math.cos(2*Math.PI/17).toFixed(15)+''; }

  // 1890 · Poincaré: three bodies, and chaos: nearby orbits that part exponentially (here the Hénon–Heiles star)
  function hh(s,cubic=true){ const [x,y,px,py]=s; return [px,py,-x-(cubic?2*x*y:0),-y-(cubic?x*x-y*y:0)]; }
  function lyap(E,cubic=true,T=1500,dt=0.02){ const y0=0.05, px0=0; const py0=Math.sqrt(2*E-y0*y0-(cubic?-2*y0**3/3:0)-px0*px0); let a=[0,y0,px0,py0], b=a.slice(); b[0]+=1e-8; let sum=0; const step=(s)=>{ const k1=hh(s,cubic), k2=hh(s.map((v,i)=>v+dt/2*k1[i]),cubic), k3=hh(s.map((v,i)=>v+dt/2*k2[i]),cubic), k4=hh(s.map((v,i)=>v+dt*k3[i]),cubic); return s.map((v,i)=>v+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])); };
    const n=Math.round(T/dt); for(let i=1;i<=n;i++){ a=step(a); b=step(b); if(i%50===0){ const d=Math.hypot(...a.map((v,j)=>v-b[j])); sum+=Math.log(d/1e-8); b=a.map((v,j)=>v+(b[j]-v)*1e-8/d); } } return sum/T; }
  function checkPoincare(cubic=true){ const hi=lyap(1/6,cubic), lo=lyap(1/24,cubic);
    if(!(hi>0.02&&lo<hi/4)) throw Error('nearby orbits part at rate '+hi.toFixed(4)+' at E = 1/6: no chaos');
    return 'Henri Poincaré (prize memoir on the three-body problem, 1890): some orbits are so tangled that the tiniest difference in a start grows without bound; in the Hénon–Heiles model of a star in a galaxy (1964, his successors’ test case), two orbits started 10⁻⁸ apart part at an average exponential rate of '+hi.toFixed(3)+' per unit time at energy 1/6, but only '+lo.toFixed(4)+' at 1/24, where the motion stays regular: chaos, which he found while correcting the error in his prize-winning paper'; }

  // 14 · percolation: on a board where each square is open with probability p, a path across appears suddenly at p ≈ 0.5927
  function spans(L,p,r){ const open=new Uint8Array(L*L); for(let i=0;i<L*L;i++) open[i]=r()<p?1:0; const seen=new Uint8Array(L*L), st=[]; for(let x=0;x<L;x++) if(open[x]){ seen[x]=1; st.push(x); } while(st.length){ const i=st.pop(), x=i%L, y=(i/L)|0; if(y===L-1) return true; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx, Y=y+dy; if(X<0||Y<0||X>=L||Y>=L) continue; const j=Y*L+X; if(open[j]&&!seen[j]){ seen[j]=1; st.push(j); } } } return false; }
  function crossing(L,p,trials,seed){ const r=lcg(seed); let c=0; for(let t=0;t<trials;t++) if(spans(L,p,r)) c++; return c/trials; }
  function checkPercolation(blind=false){ const L=64, ps=[0.55,0.57,0.59,0.61,0.63], f=ps.map((p,i)=>crossing(L,blind?0.4:p,300,7+i)); let pc=null; for(let i=0;i<ps.length-1;i++) if(f[i]<0.5&&f[i+1]>=0.5) pc=ps[i]+(0.5-f[i])/(f[i+1]-f[i])*(ps[i+1]-ps[i]); const ctrl=crossing(L,0.45,200,99), full=crossing(L,0.7,200,98);
    if(!(pc!==null&&Math.abs(pc-0.5927)<0.02)) throw Error('no threshold: crossing chances '+f.map(v=>v.toFixed(2)).join(', ')); if(!(ctrl===0&&full===1)) throw Error('control');
    return 'percolation (Broadbent and Hammersley, 1957): on a 64 × 64 board, each square open with chance p; the chance that open squares join top to bottom is '+f.map(v=>v.toFixed(2)).join(', ')+' at p = '+ps.join(', ')+', passing ½ at p = '+pc.toFixed(4)+' (the accepted threshold for an endless board is 0.592746); at p = 0.45 (control) '+ctrl+' of 200 boards connect, at 0.70 all of them: connection appears all at once, with no square knowing it'; }

  const CHECKS=[['1','checkKhwarizmi'],['2','checkThabit'],['3','checkAbulWafa'],['4','checkKhayyam'],['5','checkBhaskara'],['6','checkTusi'],['7','checkOresme'],['8','checkKashi'],['9','checkTartaglia'],['10','checkNapier'],['11','checkBernoulli'],['12','checkGauss'],['13','checkPoincare']];
  const API={lcg,completeSquare,checkKhwarizmi,sigma,isPrime,checkThabit,checkAbulWafa,checkKhayyam,chakravala,checkBhaskara,checkTusi,checkOresme,isqrt,kashi,checkKashi,cardano,checkTartaglia,napier,checkNapier,within,checkBernoulli,leg,checkGauss,hh,lyap,checkPoincare,spans,crossing,checkPercolation,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkPercolation();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=ANCIENTD_LIB;
