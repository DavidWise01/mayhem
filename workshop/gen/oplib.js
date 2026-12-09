// OP_LIB: fourteen op-art subjects and the fifteenth (the gallery: all fourteen, Schelling's segregation, a blind colony).
// The agent colony and its emergence check come from UKIYO_LIB, loaded alongside.
const OP_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, hyp=Math.hypot;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const sieve=N=>{ const s=new Uint8Array(N+1).fill(1); s[0]=s[1]=0; for(let i=2;i*i<=N;i++) if(s[i]) for(let j=i*i;j<=N;j+=i) s[j]=0; return s; };
  // 1 Goldbach
  const G=(n,s)=>{ let c=0; for(let p=2;p<=n/2;p++) if(s[p]&&s[n-p]) c++; return c; };
  function checkGoldbach(g=G){ const N=20000, s=sieve(N); for(let n=4;n<=N;n+=2) if(g(n,s)<1) throw Error(n+' is not a sum of two primes'); if(g(100,s)!==6) throw Error('G(100) = '+g(100,s)+', not 6'); if(g(10000,s)!==127) throw Error('G(10000) = '+g(10000,s)+', not 127');
    return 'every even number from 4 to 20,000 is a sum of two primes; 100 can be made 6 ways and 10,000 exactly 127 ways (Goldbach’s comet, counted, not proved for all numbers)'; }
  // 2 digits of π, two independent ways
  function spigot(n){ const len=Math.floor(10*n/3)+1, a=new Array(len).fill(2); let out='', nines=0, pre=-1; for(let j=0;j<n;j++){ let q=0; for(let i=len;i>0;i--){ const x=10*a[i-1]+q*i; a[i-1]=x%(2*i-1); q=Math.floor(x/(2*i-1)); } a[0]=q%10; q=Math.floor(q/10);
      if(q===9) nines++; else if(q===10){ out+=(pre+1)+'0'.repeat(nines); pre=0; nines=0; } else { if(pre>=0) out+=pre; if(nines){ out+='9'.repeat(nines); nines=0; } pre=q; } } return (out+pre).slice(0,n); }
  function machin(n){ const S=10n**BigInt(n+10), at=x=>{ let s=0n, t=S/x, k=1n, sg=1n, x2=x*x; while(t){ s+=sg*t/k; t/=x2; k+=2n; sg=-sg; } return s; }; const p=4n*(4n*at(5n)-at(239n)); return p.toString().slice(0,n); }
  function checkPi(sp=spigot){ const a=sp(410).slice(0,400), b=machin(410).slice(0,400); if(a!==b){ let i=0; while(a[i]===b[i]) i++; throw Error('the two methods disagree at digit '+i); } if(!a.startsWith('31415926535897932384626433832795')) throw Error('π starts wrong');
    return '400 digits of π from a spigot that uses only whole numbers agree exactly with 400 digits from Machin’s arctangent formula in big integers: '+a.slice(0,1)+'.'+a.slice(1,21)+'…'; }
  // 3 rule 184 traffic
  function traffic(L,rho,steps,R){ let c=new Uint8Array(L); let n=Math.round(rho*L); const idx=[...Array(L).keys()]; for(let i=L-1;i>0;i--){ const j=(R()*(i+1))|0; [idx[i],idx[j]]=[idx[j],idx[i]]; } for(let i=0;i<n;i++) c[idx[i]]=1; let moved=0;
    for(let t=0;t<steps;t++){ const d=new Uint8Array(L); let m=0; for(let i=0;i<L;i++){ if(c[i]&&!c[(i+1)%L]){ d[(i+1)%L]=1; m++; } else if(c[i]) d[i]=1; } if(t>=steps-200) moved+=m; c=d; } return {flow:moved/200/L,cars:c.reduce((a,b)=>a+b,0),n}; }
  function checkTraffic(f=traffic){ for(const rho of [.2,.35,.5,.65,.8]){ const r=f(1000,rho,1500,lcg(rho*100)); if(r.cars!==r.n) throw Error('cars appeared or vanished'); if(Math.abs(r.flow-Math.min(rho,1-rho))>1e-9) throw Error('flow at density '+rho+' is '+r.flow+', expected '+Math.min(rho,1-rho)); }
    return 'rule-184 traffic on a 1,000-cell ring: no car is ever created or lost, and once jams sort themselves out the flow is exactly min(ρ, 1 − ρ): free flow below half full, jam waves above'; }
  // 4 circle packing
  function packDensity(type,M=1000){ let hit=0; if(type==='hex'){ const w=2, h=2*Math.sqrt(3); for(let i=0;i<M;i++) for(let j=0;j<M;j++){ const x=(i+.5)/M*w, y=(j+.5)/M*h; const ds=[[0,0],[2,0],[0,h],[2,h],[1,h/2]].map(([a,b])=>hyp(x-a,y-b)); if(Math.min(...ds)<=1) hit++; } }
    else for(let i=0;i<M;i++) for(let j=0;j<M;j++){ const x=(i+.5)/M*2, y=(j+.5)/M*2; if(hyp(x-1,y-1)<=1) hit++; } return hit/(M*M); }
  function checkPacking(f=packDensity){ const hx=f('hex'), sq=f('square'), wh=PI/Math.sqrt(12), ws=PI/4; if(Math.abs(hx-wh)>2e-4) throw Error('hexagonal density '+hx.toFixed(5)+' vs π/√12 = '+wh.toFixed(5)); if(Math.abs(sq-ws)>2e-4) throw Error('square density off'); if(!(hx>sq)) throw Error('hexagons should pack tighter');
    return 'counting a million sample points: coins in a honeycomb cover '+(hx*100).toFixed(2)+'% of the table (π/√12 = 90.69%, the best possible, Thue/Tóth), in a square grid only '+(sq*100).toFixed(2)+'% (π/4)'; }
  // 5 Monty Hall
  function monty(){ let stay=0, sw=0; for(let car=0;car<3;car++) for(let pick=0;pick<3;pick++){ const opens=[0,1,2].filter(d=>d!==car&&d!==pick); for(const o of opens){ const p=1/9/opens.length, other=[0,1,2].find(d=>d!==pick&&d!==o); if(pick===car) stay+=p; if(other===car) sw+=p; } } return {stay,sw}; }
  function checkMonty(f=monty){ const r=f(); if(Math.abs(r.sw-2/3)>1e-12||Math.abs(r.stay-1/3)>1e-12) throw Error('switch wins '+r.sw+', stay '+r.stay);
    const R=lcg(3); let w=0; for(let i=0;i<200000;i++){ const car=(R()*3)|0, pick=(R()*3)|0; let o; do{ o=(R()*3)|0; }while(o===car||o===pick); const other=3-pick-o; if(other===car) w++; } if(Math.abs(w/200000-2/3)>.005) throw Error('simulation disagrees');
    return 'enumerating every car position, first pick and host choice: switching wins exactly 2/3, staying 1/3; 200,000 simulated games agree ('+(w/2000).toFixed(2)+'% for switching)'; }
  // 6 birthday paradox
  const pShare=n=>{ let q=1; for(let i=0;i<n;i++) q*=(365-i)/365; return 1-q; };
  function checkBirthday(p=pShare){ let n=1; while(p(n)<=.5) n++; if(n!==23) throw Error('first crowd with an even chance is '+n+', not 23'); if(Math.abs(p(23)-.5072972343)>1e-9) throw Error('P(23) wrong');
    const R=lcg(23); let hits=0; for(let t=0;t<100000;t++){ const seen=new Uint8Array(365); for(let i=0;i<23;i++){ const d=(R()*365)|0; if(seen[d]){ hits++; break; } seen[d]=1; } } if(Math.abs(hits/1e5-p(23))>.006) throw Error('simulation disagrees');
    return 'with 23 people the chance two share a birthday is '+(p(23)*100).toFixed(4)+'%, the first crowd past even odds; 100,000 simulated parties give '+(hits/1000).toFixed(2)+'%; with 70 people it is '+(p(70)*100).toFixed(3)+'%'; }
  // 7 Wigner semicircle (Jacobi eigen-solver, n = 60)
  function eig(A){ const n=A.length, a=A.map(r=>r.slice()); for(let sw=0;sw<30;sw++){ let off=0; for(let p=0;p<n;p++) for(let q=p+1;q<n;q++) off+=a[p][q]*a[p][q]; if(off<1e-20) break;
      for(let p=0;p<n;p++) for(let q=p+1;q<n;q++){ if(Math.abs(a[p][q])<1e-300) continue; const th=(a[q][q]-a[p][p])/(2*a[p][q]), t=(th>=0?1:-1)/(Math.abs(th)+Math.sqrt(th*th+1)), c=1/Math.sqrt(t*t+1), s=t*c;
        for(let k=0;k<n;k++){ const x=a[k][p], y=a[k][q]; a[k][p]=c*x-s*y; a[k][q]=s*x+c*y; } for(let k=0;k<n;k++){ const x=a[p][k], y=a[q][k]; a[p][k]=c*x-s*y; a[q][k]=s*x+c*y; } } } return a.map((r,i)=>r[i]); }
  function goe(n,R){ const g=()=>{ let u=0; while(!u) u=R(); return Math.sqrt(-2*Math.log(u))*Math.cos(TAU*R()); }; const A=[...Array(n)].map(()=>new Array(n).fill(0)); for(let i=0;i<n;i++) for(let j=i;j<n;j++){ const v=g()/Math.sqrt(n)*(i===j?Math.SQRT2:1); A[i][j]=A[j][i]=v; } return A; }
  function checkWigner(e=eig){ const R=lcg(61), L=[]; for(let k=0;k<10;k++) L.push(...e(goe(60,R))); const m=p=>L.reduce((a,x)=>a+Math.pow(x,p),0)/L.length;
    if(Math.abs(m(2)-1)>.06||Math.abs(m(4)-2)>.2||Math.abs(m(6)-5)>.8) throw Error('moments '+[2,4,6].map(p=>m(p).toFixed(3)).join(', ')+' vs Catalan 1, 2, 5'); if(Math.max(...L.map(Math.abs))>2.4) throw Error('an eigenvalue strayed past the semicircle edge');
    return '600 eigenvalues of ten random symmetric 60×60 matrices pile into Wigner’s semicircle on [−2, 2]: their moments are '+[2,4,6].map(p=>m(p).toFixed(2)).join(', ')+' (exact limit: the Catalan numbers 1, 2, 5)'; }
  // 8 Euler spiral (Fresnel integrals)
  function fresnel(t,N=4000){ let C=0,S=0; const h=t/N; for(let i=0;i<=N;i++){ const s=i*h, w=(i===0||i===N)?1:(i%2?4:2); C+=w*Math.cos(PI*s*s/2); S+=w*Math.sin(PI*s*s/2); } return [C*h/3,S*h/3]; }
  function checkEuler(f=fresnel){ const [c1,s1]=f(1); if(Math.abs(c1-.7798934004)>1e-8||Math.abs(s1-.4382591473)>1e-8) throw Error('C(1), S(1) = '+c1+', '+s1);
    const [c8,s8]=f(8,40000); if(Math.abs(c8-.5)>.045||Math.abs(s8-.5)>.045) throw Error('the spiral does not wind toward (½, ½)');
    let worst=0; for(let s=.2;s<3;s+=.2){ const h=1e-3, p=[f(s-h,400),f(s,400),f(s+h,400)], d1=[(p[2][0]-p[0][0])/(2*h),(p[2][1]-p[0][1])/(2*h)], d2=[(p[2][0]-2*p[1][0]+p[0][0])/(h*h),(p[2][1]-2*p[1][1]+p[0][1])/(h*h)], k=(d1[0]*d2[1]-d1[1]*d2[0])/Math.pow(hyp(...d1),3); worst=Math.max(worst,Math.abs(k-PI*s)); }
    if(worst>1e-3) throw Error('curvature not proportional to length'); return 'the Euler spiral’s curvature grows exactly in step with its length (κ = πs, to '+worst.toExponential(0)+'); C(1) = 0.7798934, S(1) = 0.4382591, and it winds in toward (½, ½): the curve railway engineers use to ease into bends'; }
  // 9 plucked string, exact at Courant number 1
  function string(N=200,steps){ const u0=new Float64Array(N+1).map((_,i)=>{ const x=i/N; return x<.3?x/.3:(1-x)/.7; }); u0[0]=u0[N]=0; let prev=u0.slice(), cur=new Float64Array(N+1); for(let i=1;i<N;i++) cur[i]=(u0[i-1]+u0[i+1])/2;
    for(let s=1;s<steps;s++){ const nx=new Float64Array(N+1); for(let i=1;i<N;i++) nx[i]=cur[i-1]+cur[i+1]-prev[i]; prev=cur; cur=nx; } return {u0,cur}; }
  function checkString(f=string){ const N=200, r=f(N,2*N); let worst=0; for(let i=0;i<=N;i++) worst=Math.max(worst,Math.abs(r.cur[i]-r.u0[i])); if(worst>1e-9) throw Error('after one period (2L/c) the string is off by '+worst);
    const h=f(N,N); let w2=0; for(let i=0;i<=N;i++) w2=Math.max(w2,Math.abs(h.cur[i]+h.u0[N-i])); if(w2>1e-9) throw Error('half a period should mirror and invert the pluck');
    return 'a plucked string stepped at exactly the wave speed (Courant number 1): after one period 2L/c every point is back to its starting height (to '+worst.toExponential(0)+'), and at half a period the shape is flipped end-for-end and upside down (d’Alembert)'; }
  // 10 ζ(2), ζ(4) and the Euler product
  function checkZeta(){ let s=0; const N=100000; for(let n=N;n>=1;n--) s+=1/(n*n); s+=1/N-1/(2*N*N)+1/(6*N*N*N); if(Math.abs(s-PI*PI/6)>1e-12) throw Error('Σ 1/n² = '+s);
    let s4=0; for(let n=2000;n>=1;n--) s4+=1/Math.pow(n,4); if(Math.abs(s4-Math.pow(PI,4)/90)>1e-9) throw Error('ζ(4) off'); const pr=sieve(200000); let prod=1; for(let p=2;p<=200000;p++) if(pr[p]) prod/=(1-1/(p*p)); if(Math.abs(prod-PI*PI/6)>2e-6) throw Error('Euler product off by '+(prod-PI*PI/6));
    return '1 + 1/4 + 1/9 + 1/16 + … = π²/6 to 1e-12; 1 + 1/16 + 1/81 + … = π⁴/90; and multiplying 1/(1 − 1/p²) over the 17,984 primes below 200,000 lands on π²/6 too (Euler, 1735 and 1737): the primes know about circles'; }
  // 11 Josephus
  function josephus(n,k){ const a=[...Array(n).keys()]; let i=0; while(a.length>1){ i=(i+k-1)%a.length; a.splice(i,1); } return a[0]; }
  function checkJosephus(f=josephus){ for(let n=1;n<=600;n++){ const want=2*(n-Math.pow(2,Math.floor(Math.log2(n)))); if(f(n,2)!==want) throw Error('n = '+n+': survivor '+f(n,2)+', formula '+want); }
    let J=0; for(let n=1;n<=400;n++){ J=(J+3)%n; if(f(n,3)!==J) throw Error('k = 3 recursion disagrees at n = '+n); }
    return 'counting out every 2nd person round a circle of n, the survivor sits at 2(n − 2^⌊log₂n⌋) for every n to 600 (in binary: move the top bit to the bottom); every 3rd follows J(n) = (J(n−1) + 3) mod n to 400'; }
  // 12 Pythagoras tree
  function ptree(levels,ang){ let sq=[{s:1}], sums=[1]; for(let l=1;l<=levels;l++){ const nx=[]; for(const q of sq){ nx.push({s:q.s*Math.cos(ang)}); nx.push({s:q.s*Math.sin(ang)}); } sq=nx; sums.push(sq.reduce((a,q)=>a+q.s*q.s,0)); } return sums; }
  function checkPtree(f=ptree){ const R=lcg(5); let worst=0; for(let t=0;t<20;t++){ const ang=.2+R()*1.17, S=f(12,ang); for(const v of S) worst=Math.max(worst,Math.abs(v-1)); } if(worst>1e-12) throw Error('a level’s total area drifted by '+worst);
    return 'a tree of squares where each square sprouts two on the legs of a right triangle: whatever the angle (20 tried), every one of 12 levels has total area exactly 1, the Pythagorean theorem 4,096 times over'; }
  // 13 Torricelli
  function drain(h0,k,dt=1e-3){ let h=h0,t=0; const f=h=>-k*Math.sqrt(Math.max(0,h)); while(h>1e-9&&t<1e3){ const k1=f(h),k2=f(h+dt/2*k1),k3=f(h+dt/2*k2),k4=f(h+dt*k3); h+=dt/6*(k1+2*k2+2*k3+k4); t+=dt; } return t; }
  function checkTorricelli(f=drain){ for(const [h0,k] of [[1,.5],[4,1],[2.25,.3]]){ const T=f(h0,k), want=2*Math.sqrt(h0)/k; if(Math.abs(T-want)>2e-3) throw Error('tank drained in '+T.toFixed(4)+' s, theory 2√h₀/k = '+want.toFixed(4)); }
    return 'water leaving a hole at Torricelli’s speed √(2gh): the level falls as (√h₀ − kt/2)², and three tanks empty at exactly 2√h₀/k; a tank four times as deep takes only twice as long'; }
  // 14 Simpson's paradox
  const STONES={A:{small:[81,87],large:[192,263]},B:{small:[234,270],large:[55,80]}};
  function checkSimpson(D=STONES){ const r=([s,n])=>s/n, tot=t=>[D[t].small[0]+D[t].large[0],D[t].small[1]+D[t].large[1]];
    if(!(r(D.A.small)>r(D.B.small)&&r(D.A.large)>r(D.B.large))) throw Error('A should win in both groups'); if(!(r(tot('A'))<r(tot('B')))) throw Error('B should win overall');
    const eq=t=>(r(D[t].small)+r(D[t].large))/2; if(!(eq('A')>eq('B'))) throw Error('with equal group sizes A should win');
    return 'treatment A beats B for small stones ('+(r(D.A.small)*100).toFixed(1)+'% vs '+(r(D.B.small)*100).toFixed(1)+'%) and for large ones ('+(r(D.A.large)*100).toFixed(1)+'% vs '+(r(D.B.large)*100).toFixed(1)+'%), yet loses overall ('+(r(tot('A'))*100).toFixed(1)+'% vs '+(r(tot('B'))*100).toFixed(1)+'%) because A got the hard cases; weight the groups equally and A wins again'; }
  // 15 Schelling segregation (emergence) + all
  function schelling(L,thr,R,steps=40){ const g=new Int8Array(L*L).map(()=>{ const r=R(); return r<.45?1:r<.9?2:0; }), nb=(i,f)=>{ const x=i%L,y=(i/L)|0; let s=0,o=0; for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++){ if(!dx&&!dy) continue; const v=g[((y+dy+L)%L)*L+(x+dx+L)%L]; if(v){ o++; if(v===f) s++; } } return [s,o]; };
    const seg=()=>{ let s=0,o=0; for(let i=0;i<L*L;i++) if(g[i]){ const [a,b]=nb(i,g[i]); s+=a; o+=b; } return s/o; }; const before=seg();
    for(let t=0;t<steps;t++){ const empty=[]; for(let i=0;i<L*L;i++) if(!g[i]) empty.push(i); for(let i=0;i<L*L;i++){ if(!g[i]) continue; const [a,b]=nb(i,g[i]); if(b&&a/b<thr){ const k=(R()*empty.length)|0, j=empty[k]; g[j]=g[i]; g[i]=0; empty[k]=i; } } } return {before,after:seg(),g}; }
  function checkSchelling(f=schelling){ const on=f(50,.34,lcg(7)), off=f(50,0,lcg(7)); if(on.after<.7) throw Error('mild preferences only reached '+(on.after*100).toFixed(0)+'% like neighbours'); if(Math.abs(off.after-off.before)>.03) throw Error('with no preference the town sorted itself anyway');
    return 'Schelling’s town: residents who only want a third of their neighbours to be like them move house until '+(on.after*100).toFixed(0)+'% of neighbours are alike (from '+(on.before*100).toFixed(0)+'%), a segregation nobody chose; with no preference (control) it stays at '+(off.after*100).toFixed(0)+'%'; }
  const CHECKS=[['1','checkGoldbach'],['2','checkPi'],['3','checkTraffic'],['4','checkPacking'],['5','checkMonty'],['6','checkBirthday'],['7','checkWigner'],['8','checkEuler'],['9','checkString'],['10','checkZeta'],['11','checkJosephus'],['12','checkPtree'],['13','checkTorricelli'],['14','checkSimpson']];
  const API={PI,TAU,lcg,sieve,G,checkGoldbach,spigot,machin,checkPi,traffic,checkTraffic,packDensity,checkPacking,monty,checkMonty,pShare,checkBirthday,eig,goe,checkWigner,fresnel,checkEuler,string,checkString,checkZeta,josephus,checkJosephus,ptree,checkPtree,drain,checkTorricelli,STONES,checkSimpson,schelling,checkSchelling,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const sc=checkSchelling();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+sc+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=OP_LIB;
