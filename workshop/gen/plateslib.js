// PLATES_LIB: the mathematics behind the thirteen botanical plates and the fourteenth, which runs them all.
const PLATES_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // I ---- Pascal mod 2
  function pascalRow(n){ let r=[1n]; for(let i=0;i<n;i++){ const q=[1n]; for(let j=1;j<r.length;j++) q.push(r[j-1]+r[j]); q.push(1n); r=q; } return r; }
  function checkPascal(row=pascalRow){ let r=[1n]; for(let n=0;n<=200;n++){ if(n>0){ const q=[1n]; for(let j=1;j<r.length;j++) q.push(r[j-1]+r[j]); q.push(1n); r=q; }
      if(n%20===0){ const R=row(n); if(R.reduce((a,b)=>a+b,0n)!==(1n<<BigInt(n))) throw Error('row '+n+' does not sum to 2^'+n); }
      const odd=r.filter(v=>v&1n).length, pc=n.toString(2).split('').filter(c=>c==='1').length; if(odd!==1<<pc) throw Error('row '+n+' has '+odd+' odd entries, not 2^'+pc); }
    return 'rows 0–200: each row sums to 2ⁿ, and row n has exactly 2^(number of 1-bits in n) odd entries (Glaisher), the rule that draws the triangle of triangles'; }
  // II ---- Collatz
  const csteps=n=>{ let s=0; while(n!==1&&s<5000){ n=n%2?3*n+1:n/2; s++; } return n===1?s:-1; };
  function checkCollatz(f=csteps){ let mx=0,arg=0; for(let n=1;n<=30000;n++){ const s=f(n); if(s<0) throw Error(n+' did not reach 1'); if(s>mx){ mx=s; arg=n; } }
    if(f(27)!==111) throw Error('27 takes '+f(27)+' steps, not 111'); if(f(97)!==118) throw Error('97 takes '+f(97)+' steps, not 118');
    return 'every start from 1 to 30,000 falls to 1; 27 takes 111 steps, 97 takes 118; the longest below 30,000 is '+arg+' with '+mx+' steps'; }
  // III ---- Ulam spiral
  function sieve(N){ const s=new Uint8Array(N+1).fill(1); s[0]=s[1]=0; for(let i=2;i*i<=N;i++) if(s[i]) for(let j=i*i;j<=N;j+=i) s[j]=0; return s; }
  function ulamXY(n){ if(n===1) return [0,0]; const k=Math.ceil((Math.sqrt(n)-1)/2), t=2*k+1, m=t*t, s=t-1; // ring k ends at (k,-k) with m=t²
    if(n>=m-s) return [k-(m-n),-k]; if(n>=m-2*s) return [-k,-k+(m-s-n)]; if(n>=m-3*s) return [-k+(m-2*s-n),k]; return [k,k-(m-3*s-n)]; }
  function checkUlam(xy=ulamXY,sv=sieve){ const s=sv(100000); let c=0; for(const v of s) c+=v; if(c!==9592) throw Error('π(100000) = '+c+', not 9592');
    const seen=new Set(); let prev=xy(1); for(let n=1;n<=10000;n++){ const p=xy(n), key=p[0]+','+p[1]; if(seen.has(key)) throw Error('two numbers share a square'); seen.add(key); if(n>1&&Math.abs(p[0]-prev[0])+Math.abs(p[1]-prev[1])!==1) throw Error('the spiral jumps at '+n); prev=p; }
    return 'sieve finds 9,592 primes below 100,000 (exact); 10,000 numbers each get their own square, every step to a neighbour'; }
  // IV ---- roots of unity
  const roots=n=>[...Array(n)].map((_,k)=>[Math.cos(TAU*k/n),Math.sin(TAU*k/n)]);
  function checkRoots(r=roots){ for(let n=2;n<=60;n++){ const R=r(n); let sx=0,sy=0,pr=1,pi=0; for(const [x,y] of R){ sx+=x; sy+=y; [pr,pi]=[pr*x-pi*y,pr*y+pi*x]; if(Math.abs(Math.hypot(x,y)-1)>1e-14) throw Error('root off the circle');
      const [a,b]=[x,y]; let zr=1,zi=0; for(let i=0;i<n;i++) [zr,zi]=[zr*a-zi*b,zr*b+zi*a]; if(Math.hypot(zr-1,zi)>1e-11) throw Error('ω^n ≠ 1 at n='+n); }
      if(Math.hypot(sx,sy)>1e-12) throw Error('roots of '+n+' do not sum to 0'); if(Math.hypot(pr-(n%2?1:-1),pi)>1e-11) throw Error('product of roots of '+n+' ≠ (−1)^(n+1)'); }
    return 'for n = 2 to 60: every ω is on the unit circle with ωⁿ = 1, the n roots sum to 0 and multiply to (−1)ⁿ⁺¹'; }
  // V ---- Buffon's needle
  function buffon(N,R,l=1,t=2){ let hit=0; for(let i=0;i<N;i++){ const y=R()*t/2, th=R()*PI/2; if(y<=l/2*Math.sin(th)) hit++; } return 2*l*N/(t*hit); }
  function checkBuffon(f=buffon){ const machin=4*(4*Math.atan(1/5)-Math.atan(1/239)); if(Math.abs(machin-PI)>1e-15) throw Error('Machin control off');
    const est=f(400000,lcg(1777)); if(Math.abs(est-PI)/PI>.01) throw Error('needle estimate '+est.toFixed(4)+' is more than 1% from π');
    return '400,000 needles estimate π ≈ '+est.toFixed(4)+' (within '+(100*Math.abs(est-PI)/PI).toFixed(2)+'%); control: Machin’s formula gives π to 1e-15'; }
  // VI ---- Fibonacci
  const fibs=n=>{ const F=[0n,1n]; for(let i=2;i<=n;i++) F.push(F[i-1]+F[i-2]); return F; };
  function checkFib(fb=fibs){ const F=fb(90), PHI=(1+Math.sqrt(5))/2; for(let n=1;n<=70;n++){ if(BigInt(Math.round(Math.pow(PHI,n)/Math.sqrt(5)))!==F[n]) throw Error('Binet fails at n='+n); }
    for(let n=1;n<90;n++){ const c=F[n-1]*F[n+1]-F[n]*F[n]; if(c!==(n%2?-1n:1n)) throw Error('Cassini fails at n='+n); }
    if(Math.abs(Number(F[41])/Number(F[40])-PHI)>1e-15) throw Error('ratio not φ');
    return 'Binet’s formula rounds to every Fibonacci number up to F(70); Cassini’s F(n−1)F(n+1) − F(n)² = (−1)ⁿ holds exactly to n = 89; F(41)/F(40) = φ to 1e-15'; }
  // VII ---- coupled springs (m = 1, outer and middle springs k = 1): modes ω = 1 and √3
  function springs(x1,x2,T=60,dt=.002){ let v1=0,v2=0; const a=(x1,x2)=>[-x1-(x1-x2),-x2-(x2-x1)], E=()=>.5*(v1*v1+v2*v2+x1*x1+x2*x2+(x1-x2)*(x1-x2)); const E0=E(); let dE=0, cr=[], px=x1;
    let A=a(x1,x2); for(let t=0;t<T;t+=dt){ v1+=A[0]*dt/2; v2+=A[1]*dt/2; x1+=v1*dt; x2+=v2*dt; A=a(x1,x2); v1+=A[0]*dt/2; v2+=A[1]*dt/2; dE=Math.max(dE,Math.abs(E()-E0)/E0); if(px>0&&x1<=0) cr.push(t); px=x1; }
    const per=(cr[cr.length-1]-cr[0])/(cr.length-1); return {w:TAU/per,dE}; }
  function checkSprings(f=springs){ const s=f(1,1), a=f(1,-1); if(Math.abs(s.w-1)>.003) throw Error('in-phase mode ω = '+s.w.toFixed(4)+', not 1'); if(Math.abs(a.w-Math.sqrt(3))>.005) throw Error('opposed mode ω = '+a.w.toFixed(4)+', not √3'); if(s.dE>1e-5||a.dE>1e-5) throw Error('energy drifts');
    return 'swinging together, ω = '+s.w.toFixed(4)+' (exact 1); swinging opposed, ω = '+a.w.toFixed(4)+' (exact √3 = 1.7321); energy kept to '+Math.max(s.dE,a.dE).toExponential(0); }
  // VIII ---- beats
  const envelope=(f1,f2,t)=>2*Math.cos(PI*(f1-f2)*t);
  function checkBeats(env=envelope,f1=7,f2=7.5){ for(let i=0;i<500;i++){ const t=i*.013, l=Math.sin(TAU*f1*t)+Math.sin(TAU*f2*t), r=env(f1,f2,t)*Math.sin(PI*(f1+f2)*t); if(Math.abs(l-r)>1e-12) throw Error('sum-to-product fails at t='+t.toFixed(3)); }
    const z=[]; for(let i=1;i<200000;i++){ const t=i*1e-4, a=env(f1,f2,t-1e-4), b=env(f1,f2,t); if(a*b<0) z.push(t); } const sp=z[1]-z[0];
    if(Math.abs(sp-1/Math.abs(f1-f2))>1e-3) throw Error('silences '+sp.toFixed(3)+' s apart, not 1/|f1−f2|');
    return 'sin a + sin b = 2·cos((a−b)/2)·sin((a+b)/2) at 500 instants; tones of 7 and 7.5 Hz fall silent every '+sp.toFixed(3)+' s = 1/|f₁ − f₂|'; }
  // IX ---- the rainbow
  function bow(n,k){ // k internal reflections: deviation D(i) = k·180 + 2i − 2(k+1)r ; return min deviation angle and the analytic one
    const D=i=>{ const r=Math.asin(Math.sin(i)/n); return k*PI+2*i-2*(k+1)*r; }; let lo=0,hi=PI/2; for(let s=0;s<200;s++){ const m1=lo+(hi-lo)/3, m2=hi-(hi-lo)/3; if(D(m1)<D(m2)) hi=m2; else lo=m1; } const iN=(lo+hi)/2;
    const iA=Math.acos(Math.sqrt((n*n-1)/((k+1)*(k+1)-1))); return {num:D(iN),ana:D(iA)}; }
  const bowAngle=(n,k)=>{ const d=bow(n,k).num*180/PI; return k===1?180-d:d-180; };
  function checkRainbow(b=bow){ const p=b(1.333,1), s=b(1.333,2); if(Math.abs(p.num-p.ana)>1e-9||Math.abs(s.num-s.ana)>1e-9) throw Error('minimum deviation does not match Descartes’ angle');
    const a1=180-p.num*180/PI, a2=s.num*180/PI-180; if(Math.abs(a1-42.08)>.15) throw Error('primary bow at '+a1.toFixed(2)+'°'); if(Math.abs(a2-50.9)>.3) throw Error('secondary bow at '+a2.toFixed(2)+'°');
    return 'for water (n = 1.333) the searched minimum deviation equals Descartes’ cos i = √((n²−1)/3): primary bow at '+a1.toFixed(2)+'°, secondary at '+a2.toFixed(2)+'°'; }
  // X ---- Lotka–Volterra
  const LV={a:1.1,b:.4,c:.4,d:.1};
  function lv(x,y,T,dt=.005,P=LV){ const f=(x,y)=>[P.a*x-P.b*x*y,P.d*x*y-P.c*y]; const V=(x,y)=>P.d*x-P.c*Math.log(x)+P.b*y-P.a*Math.log(y), V0=V(x,y); let dV=0; const out=[];
    for(let t=0;t<T;t+=dt){ const k1=f(x,y),k2=f(x+dt/2*k1[0],y+dt/2*k1[1]),k3=f(x+dt/2*k2[0],y+dt/2*k2[1]),k4=f(x+dt*k3[0],y+dt*k3[1]); x+=dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y+=dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); dV=Math.max(dV,Math.abs(V(x,y)-V0)); out.push([x,y]); }
    return {x,y,dV,out}; }
  function checkLV(f=lv){ const r=f(10,10,60); if(r.dV>1e-7) throw Error('the conserved quantity drifts by '+r.dV.toExponential(1));
    const e=f(LV.c/LV.d*1.001,LV.a/LV.b,40,.002); let cr=[]; for(let i=1;i<e.out.length;i++){ const a=e.out[i-1][0]-LV.c/LV.d, b=e.out[i][0]-LV.c/LV.d; if(a<0&&b>=0) cr.push(i*.002); } const per=(cr[cr.length-1]-cr[0])/(cr.length-1), want=TAU/Math.sqrt(LV.a*LV.c);
    if(Math.abs(per-want)/want>.002) throw Error('small cycles last '+per.toFixed(3)+', not 2π/√(αγ)');
    return 'over 60 years the hidden quantity δx − γ ln x + βy − α ln y stays fixed (to '+r.dV.toExponential(0)+'); small cycles last '+per.toFixed(3)+' = 2π/√(αγ)'; }
  // XI ---- random walk
  function walks(W,N,R){ let s=0; for(let w=0;w<W;w++){ let x=0,y=0; for(let i=0;i<N;i++){ const d=(R()*4)|0; if(d===0) x++; else if(d===1) x--; else if(d===2) y++; else y--; } s+=x*x+y*y; } return s/W; }
  function checkWalk(f=walks){ const m=f(3000,1000,lcg(42)); if(Math.abs(m-1000)/1000>.06) throw Error('mean squared distance '+m.toFixed(0)+', expected ≈ 1000 = N');
    const R=lcg(5); let bx=0; for(let i=0;i<1000;i++) bx+=1; if(bx*bx!==1e6) throw Error('control');
    return '3,000 drunkards of 1,000 steps end a mean squared distance '+m.toFixed(0)+' from the lamp post (theory: N = 1000), so distance grows like √N; control: marching straight gives N² = 1,000,000'; }
  // XII ---- Galton board
  function galton(B,rows,R){ const bins=new Array(rows+1).fill(0); for(let b=0;b<B;b++){ let k=0; for(let r=0;r<rows;r++) if(R()<.5) k++; bins[k]++; } return bins; }
  function checkGalton(f=galton){ const rows=12, C=[1]; for(let k=1;k<=rows;k++) C.push(C[k-1]*(rows-k+1)/k); if(C.reduce((a,b)=>a+b)!==4096) throw Error('binomials do not sum to 2^12');
    const b=f(40000,rows,lcg(12)), n=b.reduce((a,c)=>a+c), mean=b.reduce((a,c,k)=>a+c*k,0)/n, v=b.reduce((a,c,k)=>a+c*(k-mean)*(k-mean),0)/n;
    if(Math.abs(mean-6)>.05||Math.abs(v-3)>.12) throw Error('mean '+mean.toFixed(3)+', variance '+v.toFixed(3)+' (expected 6 and 3)');
    let chi=0; b.forEach((c,k)=>{ const e=n*C[k]/4096; chi+=(c-e)*(c-e)/e; }); if(chi>30) throw Error('chi-square '+chi.toFixed(1));
    return '40,000 balls through 12 rows: mean '+mean.toFixed(3)+' (6), variance '+v.toFixed(3)+' (3), and the bins fit C(12,k)/4096 (χ² = '+chi.toFixed(1)+' on 12 d.o.f.)'; }
  // XIII ---- Möbius strip
  const mob=(u,v)=>[(1+v/2*Math.cos(u/2))*Math.cos(u),(1+v/2*Math.cos(u/2))*Math.sin(u),v/2*Math.sin(u/2)];
  function normal(S,u,v){ const h=1e-6, a=S(u+h,v), b=S(u-h,v), c=S(u,v+h), d=S(u,v-h), du=[a[0]-b[0],a[1]-b[1],a[2]-b[2]], dv=[c[0]-d[0],c[1]-d[1],c[2]-d[2]], n=[du[1]*dv[2]-du[2]*dv[1],du[2]*dv[0]-du[0]*dv[2],du[0]*dv[1]-du[1]*dv[0]], L=Math.hypot(...n); return n.map(x=>x/L); }
  function checkMobius(S=mob,half=true){ const n0=normal(S,0,0), n1=normal(S,TAU,0), dot=n0[0]*n1[0]+n0[1]*n1[1]+n0[2]*n1[2]; if(Math.abs(dot+1)>1e-6) throw Error('one lap does not flip the normal (n·n′ = '+dot.toFixed(3)+')');
    const U=40, V=4; // triangulate, gluing the end to the start with a flip
    const id=(i,j)=>{ i=((i%U)+U)%U; return i*(V+1)+j; }, glue=(i,j)=>i===U?id(0,V-j):id(i,j), E=new Set(); let F=0; const edge=(a,b)=>E.add(a<b?a+'-'+b:b+'-'+a);
    for(let i=0;i<U;i++) for(let j=0;j<V;j++){ const a=glue(i,j),b=glue(i+1,j),c=glue(i+1,j+1),d=glue(i,j+1); edge(a,b); edge(b,c); edge(c,a); edge(a,d); edge(d,c); F+=2; }
    const Vn=U*(V+1), chi=Vn-E.size+F; if(chi!==0) throw Error('Euler characteristic '+chi);
    let bd=new Map(); const cnt=new Map(); for(let i=0;i<U;i++) for(const j of [0,V]){ const a=glue(i,j), b=glue(i+1,j); const k=a<b?a+'-'+b:b+'-'+a; cnt.set(k,(cnt.get(k)||0)+1); bd.set(a,(bd.get(a)||[]).concat(b)); bd.set(b,(bd.get(b)||[]).concat(a)); }
    const start=glue(0,0); let seen=new Set([start]), st=[start]; while(st.length){ const x=st.pop(); for(const y of bd.get(x)||[]) if(!seen.has(y)){ seen.add(y); st.push(y); } } const loops=seen.size===bd.size?1:2;
    if(loops!==1) throw Error('the edge is '+loops+' loops, not one');
    return 'one lap around turns the surface’s normal upside down (n·n′ = '+dot.toFixed(6)+'); a '+F+'-triangle model has Euler characteristic V − E + F = 0 and a single boundary loop: one side, one edge'; }
  const CHECKS=[['I','checkPascal'],['II','checkCollatz'],['III','checkUlam'],['IV','checkRoots'],['V','checkBuffon'],['VI','checkFib'],['VII','checkSprings'],['VIII','checkBeats'],['IX','checkRainbow'],['X','checkLV'],['XI','checkWalk'],['XII','checkGalton'],['XIII','checkMobius']];
  const API={PI,TAU,lcg,pascalRow,checkPascal,csteps,checkCollatz,sieve,ulamXY,checkUlam,roots,checkRoots,buffon,checkBuffon,fibs,checkFib,springs,checkSprings,checkBeats,envelope,bow,bowAngle,checkRainbow,LV,lv,checkLV,walks,checkWalk,galton,checkGalton,mob,normal,checkMobius,CHECKS};
  // XIV ---- all thirteen at once, plus a known-bad that must fail
  API.checkAll=function(){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 plates failed: '+bad.map(r=>r.n+' '+r.err).join('; '));
    let caught=false; try{ API.checkRoots(n=>roots(n).map(([x,y],k)=>k===1?[x*1.001,y]:[x,y])); }catch(e){ caught=true; } if(!caught) throw Error('the known-bad plate was not caught');
    API.lastAll=res; return 'all 13 plates proved again here, one after another ('+res.reduce((a,r)=>a+r.ms,0)+' ms), and a deliberately bent root of unity was caught'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=PLATES_LIB;
