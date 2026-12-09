// ---- the cumulative ledger: every earlier library and every planted fault list, carried forward (n = n_before + this turn) ----
// ART_LIB: the mathematics behind the ten garden spheres (Jacobi, Mandelbrot, Julia, Josephson).
// Pure functions, no DOM. Every sphere page proves its own check on load; the same text runs in Node.
const ART_LIB=(function(){
  'use strict';
  const PI=Math.PI;
  // ================= JACOBI: elliptic functions, theta functions =================
  function agm(a,b){ for(let i=0;i<60&&Math.abs(a-b)>1e-16*a;i++){ const t=(a+b)/2; b=Math.sqrt(a*b); a=t; } return a; }
  const K=m=>PI/(2*agm(1,Math.sqrt(1-m)));                         // complete elliptic integral, parameter m = k²
  function ellipj(u,m){ if(m<1e-12) return [Math.sin(u),Math.cos(u),1];
    const a=[1], c=[Math.sqrt(m)]; let b=Math.sqrt(1-m), n=0;
    while(Math.abs(c[n])>1e-15&&n<30){ a.push((a[n]+b)/2); c.push((a[n]-b)/2); b=Math.sqrt(a[n]*b); n++; }
    let phi=Math.pow(2,n)*a[n]*u, phi1=phi;
    for(let j=n;j>0;j--){ phi1=phi; phi=(phi+Math.asin(c[j]*Math.sin(phi)/a[j]))/2; }
    return [Math.sin(phi),Math.cos(phi),Math.cos(phi)/Math.cos(phi1-phi)]; }
  function checkEllip(f=ellipj){ let s=12345; const R=()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; let worst=0;
    for(let i=0;i<400;i++){ const m=R()*.98, u=(R()*2-1)*6, [sn,cn,dn]=f(u,m);
      const e1=Math.abs(sn*sn+cn*cn-1), e2=Math.abs(m*sn*sn+dn*dn-1); worst=Math.max(worst,e1,e2); if(e1>1e-10||e2>1e-10) throw Error('identity broken at u='+u.toFixed(3));
      const h=1e-5, d=(f(u+h,m)[0]-f(u-h,m)[0])/(2*h); if(Math.abs(d-cn*dn)>1e-7) throw Error('d sn/du ≠ cn·dn at u='+u.toFixed(3)); }
    for(const m of [.1,.5,.9]){ const k=K(m); if(Math.abs(f(k,m)[0]-1)>1e-12) throw Error('sn(K) ≠ 1'); if(Math.abs(f(2*k,m)[1]+1)>1e-12) throw Error('cn(2K) ≠ −1'); }
    return '400 random (u,m): sn²+cn²=1 and m·sn²+dn²=1 to '+worst.toExponential(0)+', d sn/du = cn·dn; sn(K)=1 and cn(2K)=−1 at m = 0.1, 0.5, 0.9'; }
  // theta functions with nome q (0<q<1)
  function th3(x,y,q){ let re=1,im=0; for(let n=1;n<40;n++){ const w=Math.pow(q,n*n); if(w<1e-17) break; re+=2*w*Math.cos(2*n*x)*Math.cosh(2*n*y); im-=2*w*Math.sin(2*n*x)*Math.sinh(2*n*y); } return [re,im]; }
  const th2=q=>{ let s=0; for(let n=0;n<40;n++) s+=2*Math.pow(q,(n+.5)*(n+.5)); return s; };
  const th4=q=>{ let s=1; for(let n=1;n<40;n++) s+=2*(n%2?-1:1)*Math.pow(q,n*n); return s; };
  const nome=m=>Math.exp(-PI*K(1-m)/K(m));
  function checkTheta(t3=th3){ let worst=0;
    for(const q of [.05,.2,.4,.6,.8]){ const a=t3(0,0,q)[0]; const e=Math.abs(Math.pow(a,4)-Math.pow(th2(q),4)-Math.pow(th4(q),4))/Math.pow(a,4); worst=Math.max(worst,e); if(e>1e-12) throw Error("Jacobi's identity fails at q="+q); }
    for(const m of [.2,.5,.8]){ const q=nome(m), lhs=K(m), rhs=PI/2*Math.pow(t3(0,0,q)[0],2); if(Math.abs(lhs-rhs)>1e-12) throw Error('K ≠ π/2·θ3² at m='+m); }
    for(const [x,y] of [[.3,.1],[1.1,-.4],[2,.25]]){ const q=.3; let pr=1,pi=0; for(let k=1;k<60;k++){ const q2=Math.pow(q,2*k), a=Math.pow(q,2*k-1), b=Math.pow(q,4*k-2); // (1-q^2k)(1+2q^(2k-1)cos2z+q^(4k-2))
        const cr=Math.cos(2*x)*Math.cosh(2*y), ci=-Math.sin(2*x)*Math.sinh(2*y), fr=(1-q2)*(1+2*a*cr+b), fi=(1-q2)*2*a*ci; [pr,pi]=[pr*fr-pi*fi,pr*fi+pi*fr]; }
      const [r,i]=t3(x,y,q); if(Math.hypot(r-pr,i-pi)>1e-11) throw Error('triple product fails at z='+x+'+'+y+'i'); }
    return "θ3⁴ = θ2⁴ + θ4⁴ at five nomes (to "+worst.toExponential(0)+"); K(m) = π/2·θ3(q)² at m = 0.2, 0.5, 0.8; Jacobi's triple product matches θ3 at three complex points"; }

  // ================= MANDELBROT =================
  function esc(cr,ci,max){ let x=0,y=0,i=0; for(;i<max;i++){ const x2=x*x,y2=y*y; if(x2+y2>256) break; y=2*x*y+ci; x=x2-y2+cr; } if(i>=max) return -1; return i+1-Math.log2(Math.log2(x*x+y*y)/2); }
  function period(cr,ci){ let x=0,y=0; for(let i=0;i<6000;i++){ const t=x*x-y*y+cr; y=2*x*y+ci; x=t; if(x*x+y*y>4) return 0; }
    const x0=x,y0=y; for(let p=1;p<=64;p++){ const t=x*x-y*y+cr; y=2*x*y+ci; x=t; if(Math.hypot(x-x0,y-y0)<1e-8) return p; } return -1; }
  function checkMandel(e=esc){ const IN=[[0,0],[-1,0],[-2,0],[0,1],[-.75,.0001*0],[.25,0]], OUT=[[.26,0],[1,0],[-2.01,0],[1,1],[0,1.01]];
    for(const [a,b] of IN.slice(0,4)) if(e(a,b,3000)!==-1) throw Error('c='+a+'+'+b+'i should stay bounded');
    for(const [a,b] of OUT) if(e(a,b,3000)===-1) throw Error('c='+a+'+'+b+'i should escape');
    let s=7; const R=()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296;
    for(let n=0;n<300;n++){ const t=R()*2*PI, r=R()*.97, wr=r*Math.cos(t)/2, wi=r*Math.sin(t)/2, cr=wr-(wr*wr-wi*wi), ci=wi-2*wr*wi; // c = w − w², |w| < 1/2: the main cardioid
      if(e(cr,ci,4000)!==-1) throw Error('cardioid point escaped'); const a=-1+.24*R()*Math.cos(t), b=.24*R()*Math.sin(t); if(e(a,b,4000)!==-1) throw Error('period-2 disc point escaped'); }
    for(let n=0;n<300;n++){ const a=R()*3-2, b=R()*2.4-1.2; if(e(a,b,500)!==e(a,-b,500)) throw Error('not mirror-symmetric'); }
    return '0, −1, −2, i bounded; 0.26, 1, −2.01, 1+i, 1.01i escape; 300 main-cardioid and 300 period-2-disc points bounded; 300 points mirror-symmetric'; }
  function checkPeriods(p=period){ const W=[[0,0,1],[-.1,0,1],[-1,0,2],[-1.3107,0,4],[-1.754877666,0,3],[-.122561,.744862,3],[-.122561,-.744862,3],[-.5043,.5627,5],[.3795,.3349,5]];
    for(const [a,b,want] of W){ const got=p(a,b); if(got!==want) throw Error('period at '+a+(b?'+'+b+'i':'')+' is '+got+', expected '+want); }
    return 'attracting-cycle periods: 0→1, −1→2, −1.3107→4, −1.7549 (airplane)→3, rabbit and its mirror→3, −0.5043+0.5627i and 0.3795+0.3349i→5'; }

  // ================= JULIA =================
  function jesc(zr,zi,cr,ci,max){ let x=zr,y=zi,i=0; for(;i<max;i++){ const x2=x*x,y2=y*y; if(x2+y2>256) break; y=2*x*y+ci; x=x2-y2+cr; } if(i>=max) return -1; return i+1-Math.log2(Math.log2(x*x+y*y)/2); }
  const cardioid=t=>[Math.cos(t)/2-Math.cos(2*t)/4, Math.sin(t)/2-Math.sin(2*t)/4];
  function checkJulia(cf=cardioid){ let worst=0; for(let i=0;i<360;i++){ const t=2*PI*i/360, [cr,ci]=cf(t), zr=Math.cos(t)/2, zi=Math.sin(t)/2;
      const fr=zr*zr-zi*zi+cr-zr, fi=2*zr*zi+ci-zi; worst=Math.max(worst,Math.hypot(fr,fi)); if(Math.hypot(fr,fi)>1e-12) throw Error('z* is not fixed at t='+t.toFixed(3));
      if(Math.abs(Math.hypot(2*zr,2*zi)-1)>1e-12) throw Error('multiplier off the unit circle'); }
    for(const [a,b] of [[0,0],[-.12,.75]]) if(jesc(0,0,a,b,3000)!==-1) throw Error('critical orbit escaped inside M');
    return 'along 360 points of the cardioid c(t) = e^{it}/2 − e^{2it}/4: z* = e^{it}/2 is fixed (to '+worst.toExponential(0)+') with multiplier |2z*| = 1 exactly; critical orbits of c = 0 and c = −0.12+0.75i stay bounded (connected Julia sets)'; }
  const DUST=[-.84,.32];
  function checkDust(c=DUST){ if(jesc(0,0,c[0],c[1],2000)===-1) throw Error('critical orbit bounded: this Julia set is connected, not dust');
    for(let i=0;i<=200;i++){ let x=-2+4*i/200; for(let k=0;k<200;k++){ x=x*x-2; if(Math.abs(x)>2+1e-9) throw Error('[−2,2] not invariant under z²−2'); } }
    if(jesc(2.001,0,-2,0,400)===-1) throw Error('2.001 should escape for c = −2');
    return 'c = '+c[0]+(c[1]>=0?'+':'')+c[1]+'i: the critical orbit escapes, so its Julia set is Cantor dust; control: for c = −2 the interval [−2, 2] maps onto itself (Julia set = the segment) and 2.001 escapes'; }

  // ================= JOSEPHSON: overdamped and RCSJ junctions (normalised units) =================
  function avgV(i,{iac=0,w=1,T=400,dt=.01,beta=0}={}){ // returns time-averaged dφ/dt after a transient
    let ph=Math.asin(Math.max(-1,Math.min(1,i))), v=0, t=0; const f=(t,ph,v)=>beta>0?[v,(i+iac*Math.sin(w*t)-Math.sin(ph)-v)/beta]:[i+iac*Math.sin(w*t)-Math.sin(ph),0];
    const step=()=>{ if(beta>0){ const k1=f(t,ph,v),k2=f(t+dt/2,ph+dt/2*k1[0],v+dt/2*k1[1]),k3=f(t+dt/2,ph+dt/2*k2[0],v+dt/2*k2[1]),k4=f(t+dt,ph+dt*k3[0],v+dt*k3[1]);
        ph+=dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); v+=dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); }
      else { const g=(t,p)=>i+iac*Math.sin(w*t)-Math.sin(p), k1=g(t,ph),k2=g(t+dt/2,ph+dt/2*k1),k3=g(t+dt/2,ph+dt/2*k2),k4=g(t+dt,ph+dt*k3); ph+=dt/6*(k1+2*k2+2*k3+k4); } t+=dt; };
    const n0=Math.round(T*.3/dt), n1=Math.round(T/dt); for(let k=0;k<n0;k++) step(); const p0=ph, t0=t; for(let k=n0;k<n1;k++) step(); return (ph-p0)/(t-t0); }
  function checkDC(av=avgV){ let worst=0;
    for(const i of [1.2,1.5,2,3]){ const want=Math.sqrt(i*i-1), got=av(i,{T:600}); const e=Math.abs(got-want)/want; worst=Math.max(worst,e); if(e>.01) throw Error('⟨v⟩ at i='+i+' is '+got.toFixed(4)+', expected √(i²−1) = '+want.toFixed(4)); }
    for(const i of [0,.5,.9]) if(Math.abs(av(i,{T:200}))>1e-6) throw Error('supercurrent below Ic should carry no voltage (i='+i+')');
    return 'zero voltage below the critical current (i = 0, 0.5, 0.9); above it ⟨v⟩ = √(i² − 1) at i = 1.2, 1.5, 2, 3, worst error '+(worst*100).toFixed(2)+'%'; }
  const SHAP={iac:1.2,w:1};
  function checkShapiro(av=avgV){ const steps={}; for(let k=0;k<=150;k++){ const i=k*.02, v=av(i,{iac:SHAP.iac,w:SHAP.w,T:500,dt:.02})/SHAP.w, n=Math.round(v); if(Math.abs(v-n)<.005&&n>=1) steps[n]=(steps[n]||0)+1; }
    for(const n of [1,2]) if(!(steps[n]>=3)) throw Error('no Shapiro step at n='+n+' (found '+(steps[n]||0)+' locked points)');
    return 'with an AC drive at ω = 1, the voltage locks to exact multiples n·ω: '+Object.entries(steps).map(([n,c])=>c+' bias points on step '+n).join(', '); }
  return {PI,agm,K,ellipj,checkEllip,th3,th2,th4,nome,checkTheta,esc,period,checkMandel,checkPeriods,jesc,cardioid,checkJulia,DUST,checkDust,avgV,checkDC,SHAP,checkShapiro};
})();


// BAUHAUS_LIB: fourteen Bauhaus subjects and the fifteenth (the naming game: a population agreeing on a word with no one in charge, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const BAUHAUS_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const rk4=(f,y,h)=>{ const k1=f(y), k2=f(y.map((v,i)=>v+h/2*k1[i])), k3=f(y.map((v,i)=>v+h/2*k2[i])), k4=f(y.map((v,i)=>v+h*k3[i])); return y.map((v,i)=>v+h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])); };
  // 1 van der Pol
  function vdpAmp(mu,x0,T=200,h=.01){ const f=([x,v])=>[v,mu*(1-x*x)*v-x]; let y=[x0,0], amp=0; for(let t=0;t<T;t+=h){ y=rk4(f,y,h); if(t>T-30) amp=Math.max(amp,Math.abs(y[0])); } return amp; }
  function checkVdp(f=vdpAmp){ const a=f(.1,.5), b=f(.1,3); if(Math.abs(a-2)>.02||Math.abs(b-2)>.02) throw Error('limit-cycle amplitude '+a.toFixed(4)+' and '+b.toFixed(4)+', expected 2');
    const c=f(0,.5); if(Math.abs(c-.5)>.01) throw Error('control: with μ = 0 the swing changed to '+c);
    return 'van der Pol’s oscillator (μ = 0.1): started small (0.5) or large (3.0), both settle onto the same loop of amplitude '+a.toFixed(3)+' and '+b.toFixed(3)+' (theory 2 for small μ); with μ = 0 (control, no pumping) a swing of 0.5 stays '+c.toFixed(3); }
  // 2 the Hénon map
  function henonLyap(a=1.4,b=.3,n=100000){ let x=.1,y=.1, v1=[1,0], v2=[0,1], s1=0, s2=0;
    for(let i=0;i<n+100;i++){ const J=[[-2*a*x,1],[b,0]]; [x,y]=[1-a*x*x+y,b*x]; let u1=[J[0][0]*v1[0]+J[0][1]*v1[1],J[1][0]*v1[0]+J[1][1]*v1[1]], u2=[J[0][0]*v2[0]+J[0][1]*v2[1],J[1][0]*v2[0]+J[1][1]*v2[1]];
      const n1=Math.hypot(...u1); u1=u1.map(v=>v/n1); const d=u2[0]*u1[0]+u2[1]*u1[1]; u2=[u2[0]-d*u1[0],u2[1]-d*u1[1]]; const n2=Math.hypot(...u2); u2=u2.map(v=>v/n2); if(i>=100){ s1+=Math.log(n1); s2+=Math.log(n2); } v1=u1; v2=u2; } return [s1/n,s2/n]; }
  function checkHenon(f=henonLyap){ const [l1,l2]=f(); if(Math.abs(l1-.419)>.01) throw Error('largest Lyapunov exponent '+l1.toFixed(4)+', expected 0.419'); if(Math.abs(l1+l2-Math.log(.3))>1e-6) throw Error('exponents sum to '+(l1+l2)+', not ln 0.3');
    const [p1]=f(.2,.3,20000); if(!(p1<0)) throw Error('control: a = 0.2 should settle to a fixed point, got λ = '+p1);
    return 'Hénon’s map (a = 1.4, b = 0.3): nearby starts drift apart at λ₁ = '+l1.toFixed(4)+' per step (chaos), while the area shrinks exactly as λ₁ + λ₂ = ln 0.3 = −1.2040; at a = 0.2 (control) it settles, λ₁ = '+p1.toFixed(3); }
  // 3 Arnold's cat map
  function catPeriod(N){ const P=new Int32Array(N*N); for(let y=0;y<N;y++) for(let x=0;x<N;x++) P[y*N+x]=((x+2*y)%N)*N+((x+y)%N); // (x, y) → (x + y, x + 2y): the matrix [[1,1],[1,2]], determinant 1
    let cur=Int32Array.from({length:N*N},(_,i)=>i), k=0; do{ const nx=new Int32Array(N*N); for(let i=0;i<N*N;i++) nx[i]=P[cur[i]]; cur=nx; k++; }while(cur.some((v,i)=>v!==i)&&k<10000); return k; }
  function matOrder(N){ let M=[[1,0],[0,1]], k=0; const A=[[1,1],[1,2]]; do{ M=[[(M[0][0]*A[0][0]+M[0][1]*A[1][0])%N,(M[0][0]*A[0][1]+M[0][1]*A[1][1])%N],[(M[1][0]*A[0][0]+M[1][1]*A[1][0])%N,(M[1][0]*A[0][1]+M[1][1]*A[1][1])%N]]; k++; }while(!(M[0][0]%N===1%N&&M[0][1]===0&&M[1][0]===0&&M[1][1]%N===1%N)&&k<10000); return k; }
  function checkCat(f=catPeriod){ for(const N of [5,10,32,64,101]){ const a=f(N), b=matOrder(N); if(a!==b) throw Error('N = '+N+': picture returns after '+a+' steps, the matrix has order '+b); }
    if(f(32)!==24||f(64)!==48) throw Error('powers of two: '+f(32)+', '+f(64)+' (expected half the Pisano period, 3·2^(k−2))');
    return 'Arnold’s cat map stretches a picture and wraps it round, scrambling it beyond recognition, yet a 101 × 101 picture comes back exactly after '+f(101)+' steps and a 64 × 64 one after 48 (half the Fibonacci Pisano period), the order of [[1,1],[1,2]] mod N, computed both ways'; }
  // 4 the Boltzmann exchange
  function exchange(N,steps,R,split=true){ const E=new Float64Array(N).fill(1); for(let s=0;s<steps;s++){ const i=(R()*N)|0; let j=(R()*N)|0; if(j===i) j=(j+1)%N; const tot=E[i]+E[j], u=split?R():.5; E[i]=u*tot; E[j]=tot-E[i]; } return E; }
  function checkBoltzmann(f=exchange){ const E=f(5000,400000,lcg(4)), tot=E.reduce((a,b)=>a+b,0); if(Math.abs(tot-5000)>1e-6) throw Error('energy created or lost: '+tot);
    const p1=E.filter(e=>e>1).length/5000, p2=E.filter(e=>e>2).length/5000, v=E.reduce((a,e)=>a+(e-1)**2,0)/5000; if(Math.abs(p1-Math.exp(-1))>.02||Math.abs(p2-Math.exp(-2))>.015) throw Error('not exponential: P(E > 1) = '+p1+', P(E > 2) = '+p2); if(Math.abs(v-1)>.08) throw Error('variance '+v);
    const C=f(5000,400000,lcg(4),false); const sd=Math.sqrt(C.reduce((a,e)=>a+(e-1)**2,0)/5000); if(sd>.01) throw Error('control: equal sharing spread the energy anyway');
    return '5,000 particles each start with 1 unit of energy; random pairs pool theirs and split it at random: energy is kept exactly, and the shares settle into Boltzmann’s exponential law, '+(p1*100).toFixed(1)+'% above average (e⁻¹ = 36.8%), '+(p2*100).toFixed(1)+'% above twice (e⁻² = 13.5%); splitting fifty-fifty (control) keeps everyone equal'; }
  // 5 Foucault's pendulum
  function foucault(Oz,T=120,h=.01){ const f=([x,y,vx,vy])=>[vx,vy,-x+2*Oz*vy,-y-2*Oz*vx]; let st=[1,0,0,0]; let sxx=0,syy=0,sxy=0;
    for(let t=0;t<T;t+=h){ st=rk4(f,st,h); if(t>T-TAU){ sxx+=st[0]*st[0]; syy+=st[1]*st[1]; sxy+=st[0]*st[1]; } } // the swing plane is the long axis of the last swing
    return .5*Math.atan2(2*sxy,sxx-syy); }
  function checkFoucault(f=foucault){ const Oz=.01, T=120, ang=f(Oz,T), want=-Oz*(T-PI); /* the swing plane is read over the last swing, centred π before the end */ if(Math.abs(ang-want)>.02) throw Error('swing plane turned '+ang.toFixed(4)+' rad, expected −Ω sin φ · t = '+want.toFixed(4));
    const z=f(0,T); if(Math.abs(z)>1e-6) throw Error('control: on a non-turning Earth the plane still turned');
    const phi=48.846*PI/180, sid=23.9345, per=sid/Math.sin(phi);
    return 'a pendulum on a turning floor: its swing plane turns at −Ω sin φ, '+(-ang).toFixed(3)+' rad over the run (theory '+(-want).toFixed(3)+'); on a still floor (control) it does not turn; in Paris (48.85° N) one full turn takes '+per.toFixed(1)+' hours'; }
  // 6 three polarizers
  const malus=N=>N<2?.5:.5*Math.cos(PI/(2*(N-1)))**(2*(N-1)); // N filters stepping from 0° to 90° in equal turns
  function polarizers(N,photons,R){ let through=0; for(let p=0;p<photons;p++){ let ang=R()*PI, alive=true; for(let k=0;k<N&&alive;k++){ const a=N<2?0:k*PI/(2*(N-1)); if(R()<Math.cos(a-ang)**2) ang=a; else alive=false; } if(alive) through++; } return through/photons; }
  function checkPolarizers(f=polarizers){ const c=f(2,100000,lcg(2)); if(c>0) throw Error('two crossed filters let '+c+' through');
    const o=f(1,100000,lcg(1)); if(Math.abs(o-.5)>.005) throw Error('one filter passed '+o+' of unpolarised light');
    for(const N of [3,4,11]){ const m=f(N,200000,lcg(N)), th=malus(N); if(Math.abs(m-th)>.005) throw Error(N+' filters: '+m+', Malus gives '+th); }
    return 'one polarizer passes half of ordinary light; two crossed at 90° pass none; slip a third between them at 45° and '+(malus(3)*100).toFixed(1)+'% gets through (200,000 photons, each kept with chance cos²: '+(f(3,200000,lcg(3))*100).toFixed(1)+'%); eleven filters stepping round to 90° pass '+(malus(11)*100).toFixed(1)+'%, and a hundred pass '+(malus(100)*100).toFixed(1)+'%'; }
  // 7 Rutherford scattering
  function scatter(b,k=1,E=1){ let st=[-2000,b,Math.sqrt(2*E),0]; const f=([x,y,vx,vy])=>{ const r=Math.hypot(x,y), a=k/r**3; return [vx,vy,a*x,a*y]; };
    while(Math.hypot(st[0],st[1])<4000&&!(st[0]>0&&Math.hypot(st[0],st[1])>2000)){ const r=Math.hypot(st[0],st[1]); st=rk4(f,st,Math.min(5,2e-3*Math.max(1,r))); } return Math.atan2(st[3],st[2]); }
  function checkRutherford(f=scatter){ const out=[]; for(const b of [.2,.5,1,2]){ const th=f(b), want=2*Math.atan(1/(2*b)); if(Math.abs(th-want)>2e-3) throw Error('aim '+b+': bent '+th.toFixed(5)+' rad, Rutherford says '+want.toFixed(5)); out.push((th*180/PI).toFixed(1)+'°'); }
    return 'α particles fired past a nucleus, traced step by step: aimed 0.2, 0.5, 1 and 2 units off-centre they bend '+out.join(', ')+', matching Rutherford’s tan(θ/2) = k/(2Eb) to a thousandth of a radian (Geiger and Marsden, 1909)'; }
  // 8 Grover's search
  function grover(n,k,target){ const N=1<<n; let a=new Float64Array(N).fill(1/Math.sqrt(N)); for(let it=0;it<k;it++){ a[target]=-a[target]; const m=a.reduce((s,v)=>s+v,0)/N; for(let i=0;i<N;i++) a[i]=2*m-a[i]; } return a[target]**2; }
  function checkGrover(f=grover){ const n=6, N=64, th=Math.asin(1/8); for(let k=0;k<=12;k++){ const p=f(n,k,37), w=Math.sin((2*k+1)*th)**2; if(Math.abs(p-w)>1e-12) throw Error('after '+k+' rounds '+p+' vs sin²((2k+1)θ) = '+w); }
    const best=Math.floor(PI/4*Math.sqrt(N)); if(best!==6) throw Error('best count '+best); if(!(f(n,12,37)<f(n,6,37))) throw Error('overcooking should hurt');
    return 'a quantum search through 64 drawers: after the best 6 rounds the right drawer is read out '+(f(n,6,37)*100).toFixed(2)+'% of the time (a blind guess: 1.56%, and 6 rounds is about π/4·√64); the simulated amplitudes match sin²((2k + 1)θ) to 10⁻¹² for 0–12 rounds, and 12 rounds overshoots to '+(f(n,12,37)*100).toFixed(1)+'%'; }
  // 9 the 100 prisoners
  function prisoners(R,cycle=true){ const n=100, box=[...Array(n).keys()]; for(let i=n-1;i>0;i--){ const j=(R()*(i+1))|0; [box[i],box[j]]=[box[j],box[i]]; }
    for(let p=0;p<n;p++){ let found=false; if(cycle){ let b=p; for(let t=0;t<50;t++){ if(box[b]===p){ found=true; break; } b=box[b]; } } else { const seen=new Set(); while(seen.size<50) seen.add((R()*n)|0); for(const b of seen) if(box[b]===p){ found=true; break; } } if(!found) return false; } return true; }
  function checkPrisoners(f=prisoners){ let th=1; for(let k=51;k<=100;k++) th-=1/k; const R=lcg(100), T=20000; let w=0; for(let i=0;i<T;i++) if(f(R)) w++; if(Math.abs(w/T-th)>.01) throw Error('loop strategy freed them '+w/T+', theory '+th);
    let r=0; for(let i=0;i<2000;i++) if(f(R,false)) r++; if(r>0) throw Error('control: random guessing freed them');
    return '100 prisoners, 100 boxes, 50 looks each, all must find their own number: following the loop that starts at your own box frees everyone '+(w/T*100).toFixed(1)+'% of the time (theory 1 − Σ 1/k for k = 51…100 = '+(th*100).toFixed(2)+'%); random looking (control) never did in 2,000 tries (chance 2⁻¹⁰⁰)'; }
  // 10 Golomb rulers
  function golomb(n){ if(n===1) return 0; for(let L=n-1;;L++){ const marks=[0], used=new Uint8Array(L+1); const go=()=>{ if(marks.length===n) return marks[n-1]===L; const last=marks[marks.length-1]; for(let m=last+1;m<=L-(n-marks.length-1);m++){ let ok=true; const ds=[]; for(const x of marks){ const d=m-x; if(used[d]||ds.includes(d)){ ok=false; break; } ds.push(d); } if(!ok) continue; for(const d of ds) used[d]=1; marks.push(m); if(go()) return true; marks.pop(); for(const d of ds) used[d]=0; } return false; }; if(go()) return L; } }
  function checkGolomb(f=golomb){ const want=[0,1,3,6,11,17,25]; for(let n=1;n<=7;n++){ const L=f(n); if(L!==want[n-1]) throw Error(n+' marks: shortest ruler '+L+', known '+want[n-1]); }
    return 'rulers with marks where no two pairs are the same distance apart: the shortest for 2 to 7 marks are 1, 3, 6, 11, 17, 25 long (found by exhaustive search; 0 1 4 6 is the 4-mark one, measuring every length 1–6 exactly once)'; }
  // 11 the ISBN check digit
  const isbnOK=d=>d.reduce((s,v,i)=>s+(10-i)*v,0)%11===0;
  function isbnMake(R){ const d=[...Array(9)].map(()=>(R()*10)|0); let s=0; for(let i=0;i<9;i++) s+=(10-i)*d[i]; d.push((11-s%11)%11); return d; }
  function checkISBN(ok=isbnOK){ const R=lcg(11); let books=0, subs=0, swaps=0; while(books<2000){ const d=isbnMake(R); if(d[9]===10&&books%2) continue; books++; if(!ok(d)) throw Error('a valid number was rejected');
      for(let i=0;i<10;i++) for(let v=0;v<=10;v++){ if(v===d[i]||(v===10&&i<9)) continue; const e=d.slice(); e[i]=v; if(ok(e)) throw Error('a single wrong digit slipped through'); subs++; }
      for(let i=0;i<9;i++){ if(d[i]===d[i+1]) continue; const e=d.slice(); [e[i],e[i+1]]=[e[i+1],e[i]]; if(ok(e)) throw Error('a swap slipped through'); swaps++; } }
    const plain=d=>d.reduce((s,v)=>s+v,0)%10===0; let miss=0, tot=0; for(let t=0;t<500;t++){ const d=[...Array(10)].map(()=>(R()*10)|0); for(let i=0;i<9;i++){ if(d[i]===d[i+1]) continue; const e=d.slice(); [e[i],e[i+1]]=[e[i+1],e[i]]; tot++; if(plain(d)===plain(e)) miss++; } } if(miss!==tot) throw Error('control check behaved oddly');
    return 'ISBN-10 weights its digits 10, 9 … 1 and asks for a multiple of 11: across 2,000 books it caught all '+subs.toLocaleString('en')+' single wrong digits and all '+swaps.toLocaleString('en')+' swaps of neighbouring digits; a plain digit sum (control) misses every swap'; }
  // 12 the fast Fourier transform
  function fft(re,im){ const n=re.length; if(n===1) return [re.slice(),im.slice()]; const er=[],ei=[],or=[],oi=[]; for(let i=0;i<n;i+=2){ er.push(re[i]); ei.push(im[i]); or.push(re[i+1]); oi.push(im[i+1]); } const [Er,Ei]=fft(er,ei), [Or,Oi]=fft(or,oi), Rr=new Array(n), Ri=new Array(n);
    for(let k=0;k<n/2;k++){ const a=-TAU*k/n, c=Math.cos(a), s=Math.sin(a), tr=c*Or[k]-s*Oi[k], ti=c*Oi[k]+s*Or[k]; Rr[k]=Er[k]+tr; Ri[k]=Ei[k]+ti; Rr[k+n/2]=Er[k]-tr; Ri[k+n/2]=Ei[k]-ti; } return [Rr,Ri]; }
  function dft(re,im){ const n=re.length, Rr=new Array(n).fill(0), Ri=new Array(n).fill(0); for(let k=0;k<n;k++) for(let j=0;j<n;j++){ const a=-TAU*k*j/n; Rr[k]+=re[j]*Math.cos(a)-im[j]*Math.sin(a); Ri[k]+=re[j]*Math.sin(a)+im[j]*Math.cos(a); } return [Rr,Ri]; }
  function checkFFT(f=fft){ const n=1024, R=lcg(12), re=[...Array(n)].map(()=>R()-.5), im=[...Array(n)].map(()=>R()-.5); const [a,b]=f(re,im), [c,d]=dft(re,im); let err=0; for(let k=0;k<n;k++) err=Math.max(err,Math.abs(a[k]-c[k]),Math.abs(b[k]-d[k])); if(err>1e-9) throw Error('FFT and slow DFT differ by '+err);
    const E1=re.reduce((s,v,i)=>s+v*v+im[i]*im[i],0), E2=a.reduce((s,v,i)=>s+v*v+b[i]*b[i],0)/n; if(Math.abs(E1-E2)>1e-9) throw Error('Parseval fails');
    const [x,y]=f(a,b.map(v=>-v)); let back=0; for(let i=0;i<n;i++) back=Math.max(back,Math.abs(x[i]/n-re[i]),Math.abs(-y[i]/n-im[i])); if(back>1e-12) throw Error('inverse does not return the signal');
    return 'the fast Fourier transform of 1,024 random samples agrees with the slow textbook sum to '+err.toExponential(1)+' while doing about 10,000 multiplications instead of 1,000,000; energy is the same in both domains (Parseval), and transforming back returns the signal to 10⁻¹²'; }
  // 13 Stern–Gerlach in sequence
  function sgChain(angles,R){ // spin starts up along the first axis; each magnet measures along its angle; returns the fraction ending "up" along the last
    let dir=angles[0]; for(let k=1;k<angles.length;k++){ const p=Math.cos((angles[k]-dir)/2)**2; dir=R()<p?angles[k]:angles[k]+PI; } return Math.abs(Math.cos((dir-angles[angles.length-1])/2))>.5; }
  function checkSG(f=sgChain){ const run=(A,T=100000)=>{ const R=lcg(A.length*7+1); let u=0; for(let i=0;i<T;i++) if(f(A,R)) u++; return u/T; };
    const zz=run([0,0,0]); if(zz!==1) throw Error('measuring z twice should repeat the answer'); const zxz=run([0,PI/2,0]); if(Math.abs(zxz-.5)>.006) throw Error('z, x, z: '+zxz); const th=run([0,PI/3]); if(Math.abs(th-Math.cos(PI/6)**2)>.006) throw Error('60° magnet: '+th);
    return 'silver atoms through Stern–Gerlach magnets: measure up along z twice and it is up again 100% of the time; slip an x magnet between and the final z is a coin toss ('+(zxz*100).toFixed(1)+'%); tilt the second magnet 60° and '+(th*100).toFixed(1)+'% stay up (cos² 30° = 75%)'; }
  // 14 Fermat's two squares
  function twoSq(p){ for(let a=1;2*a*a<=p;a++){ const b=Math.round(Math.sqrt(p-a*a)); if(b*b+a*a===p) return [a,b]; } return null; }
  function checkTwoSq(f=twoSq){ let c=0; for(let p=2;p<10000;p++){ let pr=true; for(let d=2;d*d<=p;d++) if(p%d===0){ pr=false; break; } if(!pr) continue; const r=f(p), want=p===2||p%4===1; if(!!r!==want) throw Error(p+': '+(r?'is':'is not')+' a sum of two squares'); if(r){ c++; let n=0; for(let a=1;2*a*a<=p;a++){ const b=Math.round(Math.sqrt(p-a*a)); if(a*a+b*b===p) n++; } if(n!==1) throw Error(p+' has '+n+' ways'); } }
    return 'every prime below 10,000 that leaves 1 on division by 4 is a sum of two squares in exactly one way ('+c+' of them, e.g. 9,973 = '+f(9973).map(v=>v+'²').join(' + ')+'), and no prime that leaves 3 is (Fermat, 1640; Euler’s proof, 1749)'; }
  // ============ the fifteenth: the naming game (Steels 1995; Baronchelli et al. 2006) ============
  function naming({N=200,steps=60000,R,collapse=true}){ const inv=[...Array(N)].map(()=>[]); let next=0, wins=0, recent=[];
    const step=()=>{ const s=(R()*N)|0; let h=(R()*N)|0; if(h===s) h=(h+1)%N; if(!inv[s].length) inv[s].push(next++); const w=inv[s][(R()*inv[s].length)|0];
      const ok=inv[h].includes(w); if(ok&&collapse){ inv[s]=[w]; inv[h]=[w]; } else if(!ok) inv[h].push(w); recent.push(ok?1:0); if(recent.length>1000) recent.shift(); return ok; };
    for(let t=0;t<steps;t++) step(); const words=()=>{ const S=new Set(); for(const a of inv) for(const w of a) S.add(w); return S.size; };
    return {inv,step,words,rate:()=>recent.reduce((a,b)=>a+b,0)/Math.max(1,recent.length),N,invented:()=>next}; }
  function checkNaming(f=naming){ const on=f({R:lcg(31)}), off=f({R:lcg(31),collapse:false});
    if(on.words()!==1) throw Error('after 60,000 conversations the group still uses '+on.words()+' words'); if(on.rate()<.99) throw Error('success rate only '+on.rate());
    if(off.words()<10) throw Error('control: agents who never drop words agreed on one anyway');
    return 'the naming game: 200 agents, no dictionary and no leader; a speaker says a word, and if the listener knows it both forget every other word; after 60,000 chats '+on.invented()+' invented words have collapsed to 1 and '+(on.rate()*100).toFixed(0)+'% of chats succeed; agents who never let go of words (control) still carry '+off.words(); }
  const CHECKS=[['1','checkVdp'],['2','checkHenon'],['3','checkCat'],['4','checkBoltzmann'],['5','checkFoucault'],['6','checkPolarizers'],['7','checkRutherford'],['8','checkGrover'],['9','checkPrisoners'],['10','checkGolomb'],['11','checkISBN'],['12','checkFFT'],['13','checkSG'],['14','checkTwoSq']];
  const API={PI,TAU,lcg,rk4,vdpAmp,checkVdp,henonLyap,checkHenon,catPeriod,matOrder,checkCat,exchange,checkBoltzmann,foucault,checkFoucault,malus,polarizers,checkPolarizers,scatter,checkRutherford,grover,checkGrover,prisoners,checkPrisoners,golomb,checkGolomb,isbnOK,isbnMake,checkISBN,fft,dft,checkFFT,sgChain,checkSG,twoSq,checkTwoSq,naming,checkNaming,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const ng=checkNaming();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+ng+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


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


// BONE_LIB: the mathematics behind the ten bone-wing spheres. Pure functions; each page proves its check on load.
const BONE_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // 1 ---- Lissajous knot (3,4,7) ----
  const LIS={a:3,b:4,c:7,px:.7,py:.2};
  const lis=(t,L=LIS)=>[Math.cos(L.a*t+L.px),Math.cos(L.b*t+L.py),Math.cos(L.c*t)];
  function checkLissajous(f=lis){ const N=3000, P=[...Array(N)].map((_,i)=>f(TAU*i/N));
    const e=f(TAU), s=f(0); if(Math.hypot(e[0]-s[0],e[1]-s[1],e[2]-s[2])>1e-12) throw Error('curve does not close at 2π');
    for(const d of [2,3,4,7]){ const h=f(TAU/d); if(Math.hypot(h[0]-s[0],h[1]-s[1],h[2]-s[2])<1e-6) throw Error('closes early at 2π/'+d); }
    let mn=9; for(let i=0;i<N;i+=3) for(let j=i+60;j<N-(i<60?60-i:0);j+=3){ const d=Math.hypot(P[i][0]-P[j][0],P[i][1]-P[j][1],P[i][2]-P[j][2]); if(d<mn) mn=d; }
    if(mn<.004) throw Error('curve touches itself (gap '+mn.toFixed(4)+')');
    return 'frequencies 3, 4, 7 (pairwise coprime): closes exactly at 2π and not before; never touches itself (closest pass '+mn.toFixed(3)+'), so it is a true knot'; }
  // 2 ---- Hopf fibration ----
  function fiber(th,ph,n=120){ const out=[]; const a=Math.cos(th/2), b=Math.sin(th/2); // point on S² ↦ circle in S³
    for(let i=0;i<=n;i++){ const t=TAU*i/n, q=[a*Math.cos(t),a*Math.sin(t),b*Math.cos(t+ph),b*Math.sin(t+ph)]; out.push(q); } return out; }
  const hopf=q=>{ const [x0,y0,x1,y1]=q; return [2*(x0*x1+y0*y1),2*(x0*y1-y0*x1),x0*x0+y0*y0-x1*x1-y1*y1]; };
  const stereo=q=>{ const d=1-q[3]; return [q[0]/d,q[1]/d,q[2]/d]; };
  function link(A,B){ let s=0; for(let i=0;i<A.length-1;i++) for(let j=0;j<B.length-1;j++){ const a=[(A[i][0]+A[i+1][0])/2,(A[i][1]+A[i+1][1])/2,(A[i][2]+A[i+1][2])/2], b=[(B[j][0]+B[j+1][0])/2,(B[j][1]+B[j+1][1])/2,(B[j][2]+B[j+1][2])/2];
      const da=[A[i+1][0]-A[i][0],A[i+1][1]-A[i][1],A[i+1][2]-A[i][2]], db=[B[j+1][0]-B[j][0],B[j+1][1]-B[j][1],B[j+1][2]-B[j][2]], r=[a[0]-b[0],a[1]-b[1],a[2]-b[2]], R=Math.hypot(...r);
      s+=(r[0]*(da[1]*db[2]-da[2]*db[1])+r[1]*(da[2]*db[0]-da[0]*db[2])+r[2]*(da[0]*db[1]-da[1]*db[0]))/(R*R*R); } return s/(4*PI); }
  function checkHopf(fib=fiber){ const pts=[[1.1,.3],[2.0,2.4],[.6,4.4],[2.6,1.2]];
    for(const [th,ph] of pts){ const want=[Math.sin(th)*Math.cos(ph),Math.sin(th)*Math.sin(ph),Math.cos(th)]; for(const q of fib(th,ph,60)){ if(Math.abs(Math.hypot(...q)-1)>1e-12) throw Error('fiber leaves S³'); const h=hopf(q); if(Math.hypot(h[0]-want[0],h[1]-want[1],h[2]-want[2])>1e-12) throw Error('fiber does not map to its point'); } }
    let worst=0; for(let i=0;i<pts.length;i++) for(let j=i+1;j<pts.length;j++){ const L=link(fib(...pts[i],160).map(stereo),fib(...pts[j],160).map(stereo)); worst=Math.max(worst,Math.abs(Math.abs(L)-1)); if(Math.abs(Math.abs(L)-1)>.02) throw Error('fibers '+i+','+j+' link '+L.toFixed(3)+' times'); }
    return 'every fiber stays on the 3-sphere and maps back to its own point (to 1e-12); every pair of fibers links exactly once (Gauss linking integral within '+worst.toFixed(3)+' of 1)'; }
  // 3 ---- Chladni figure on a square plate (n,m antisymmetric mode) ----
  const chl=(x,y,n,m)=>Math.cos(n*PI*x)*Math.cos(m*PI*y)-Math.cos(m*PI*x)*Math.cos(n*PI*y);
  function checkChladni(f=chl){ const R=lcg(3); let worst=0;
    for(const [n,m] of [[1,4],[2,5],[3,7]]) for(let k=0;k<80;k++){ const x=R()*.9+.05, y=R()*.9+.05, u=f(x,y,n,m);
      if(Math.abs(f(x,x,n,m))>1e-12) throw Error('diagonal is not a nodal line'); if(Math.abs(u+f(y,x,n,m))>1e-12) throw Error('not antisymmetric');
      const h=1e-3, lap=(f(x+h,y,n,m)+f(x-h,y,n,m)+f(x,y+h,n,m)+f(x,y-h,n,m)-4*u)/(h*h), want=-PI*PI*(n*n+m*m)*u; const e=Math.abs(lap-want)/(PI*PI*(n*n+m*m)); worst=Math.max(worst,e); if(e>1e-4) throw Error('not a standing wave: ∇²u ≠ −k²u');
      const d=1e-6; if(Math.abs((f(d,y,n,m)-f(-d,y,n,m))/(2*d))>1e-6) throw Error('edge not free (slope at x=0)'); }
    return 'modes (1,4), (2,5), (3,7): ∇²u = −π²(n²+m²)u at 240 points (to '+worst.toExponential(0)+'), zero slope at the free edges, and the diagonal is always a nodal line'; }
  // 4 ---- Fourier epicycles ----
  function heart(N){ return [...Array(N)].map((_,i)=>{ const t=TAU*i/N; return [16*Math.pow(Math.sin(t),3)/17, -(13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t))/17]; }); }
  function dft(P){ const N=P.length, X=[]; for(let k=0;k<N;k++){ let re=0,im=0; for(let n=0;n<N;n++){ const a=-TAU*k*n/N, c=Math.cos(a), s=Math.sin(a); re+=P[n][0]*c-P[n][1]*s; im+=P[n][0]*s+P[n][1]*c; } X.push({k:k<=N/2?k:k-N,re:re/N,im:im/N,amp:Math.hypot(re,im)/N,ph:Math.atan2(im,re)}); } return X; }
  const synth=(X,t)=>{ let x=0,y=0; for(const c of X){ const a=c.k*t+c.ph; x+=c.amp*Math.cos(a); y+=c.amp*Math.sin(a); } return [x,y]; };
  function checkFourier(tr=dft){ const N=128, P=heart(N), X=tr(P); let worst=0, e1=0, e2=0;
    P.forEach((p,n)=>{ const q=synth(X,TAU*n/N); worst=Math.max(worst,Math.hypot(q[0]-p[0],q[1]-p[1])); e1+=p[0]*p[0]+p[1]*p[1]; });
    X.forEach(c=>e2+=c.amp*c.amp); if(worst>1e-9) throw Error('circles do not redraw the curve (off by '+worst.toExponential(1)+')'); if(Math.abs(e1/N-e2)>1e-10) throw Error("Parseval fails");
    return N+' circles redraw the heart exactly (worst '+worst.toExponential(0)+'), and the energy in the circles equals the energy in the curve (Parseval)'; }
  // 5 ---- Kepler ----
  function kepE(M,e){ let E=e<.8?M:PI; for(let i=0;i<50;i++){ const d=(E-e*Math.sin(E)-M)/(1-e*Math.cos(E)); E-=d; if(Math.abs(d)<1e-15) break; } return E; }
  function orbit(e,steps=20000,a=1){ // leapfrog, GM = 1, start at perihelion
    let x=a*(1-e), y=0, vx=0, vy=Math.sqrt((1+e)/(a*(1-e))); const T=TAU*Math.pow(a,1.5), dt=T/steps, acc=(x,y)=>{ const r3=Math.pow(x*x+y*y,1.5); return [-x/r3,-y/r3]; };
    const E0=(vx*vx+vy*vy)/2-1/Math.hypot(x,y), L0=x*vy-y*vx; let dE=0, dL=0, cross=0, py=0;
    let g=acc(x,y); for(let i=0;i<steps;i++){ vx+=g[0]*dt/2; vy+=g[1]*dt/2; x+=vx*dt; y+=vy*dt; g=acc(x,y); vx+=g[0]*dt/2; vy+=g[1]*dt/2;
      dE=Math.max(dE,Math.abs((vx*vx+vy*vy)/2-1/Math.hypot(x,y)-E0)/Math.abs(E0)); dL=Math.max(dL,Math.abs(x*vy-y*vx-L0)/L0); if(py<0&&y>=0&&x>0) cross=i; py=y; }
    return {x,y,dE,dL,back:Math.hypot(x-a*(1-e),y)}; }
  function checkKepler(solve=kepE){ let worst=0; const R=lcg(9);
    for(let k=0;k<300;k++){ const e=R()*.95, M=R()*TAU, E=solve(M,e), r=Math.abs(E-e*Math.sin(E)-M); worst=Math.max(worst,r); if(r>1e-13) throw Error("Kepler's equation unsolved at e="+e.toFixed(3)); }
    const o=orbit(.6); if(o.back>2e-3) throw Error('after one period 2π·a^1.5 the planet is '+o.back.toFixed(4)+' from perihelion'); if(o.dE>1e-3) throw Error('energy drifts '+o.dE); if(o.dL>1e-12) throw Error('equal areas fail (angular momentum drifts)');
    return "Kepler's equation solved for 300 orbits up to e = 0.95 (residual "+worst.toExponential(0)+"); an e = 0.6 orbit returns to perihelion after exactly 2π·a^1.5 (third law, miss "+o.back.toExponential(1)+"), sweeps equal areas (angular momentum to "+o.dL.toExponential(0)+"), energy to "+o.dE.toExponential(0); }
  // 6 ---- Phyllotaxis ----
  const PHI=(1+Math.sqrt(5))/2, GOLD=TAU*(2-PHI);
  const seeds=(N,ang=GOLD)=>[...Array(N)].map((_,n)=>[Math.sqrt(n)*Math.cos(n*ang),Math.sqrt(n)*Math.sin(n*ang)]);
  function checkPhyllo(ang=GOLD){ if(Math.abs(ang*180/PI-137.50776405)>1e-6) throw Error('golden angle is '+(ang*180/PI).toFixed(6)+'°');
    const N=1200, S=seeds(N,ang), cnt={}; for(let i=N-300;i<N;i++){ const d=[]; for(let j=Math.max(1,i-200);j<Math.min(N,i+200);j++) if(j!==i) d.push([Math.hypot(S[i][0]-S[j][0],S[i][1]-S[j][1]),Math.abs(i-j)]); d.sort((a,b)=>a[0]-b[0]); for(const [,g] of d.slice(0,4)) cnt[g]=(cnt[g]||0)+1; }
    const top=Object.entries(cnt).sort((a,b)=>b[1]-a[1]).slice(0,3).map(e=>+e[0]), F=[1,2,3,5,8,13,21,34,55,89,144]; for(const g of top) if(!F.includes(g)) throw Error('neighbour gap '+g+' is not a Fibonacci number');
    return 'divergence 137.50776° = 360°·(2 − φ); the outer seeds’ nearest neighbours sit '+top.sort((a,b)=>a-b).join(', ')+' seeds away: Fibonacci numbers, the spiral counts you see'; }
  // 7 ---- Brachistochrone ----
  function slide(curve,g=9.81,N=40000){ let t=0; for(let i=0;i<N;i++){ const s0=i/N, s1=(i+1)/N, a=curve(s0), b=curve(s1), sm=curve((s0+s1)/2), v=Math.sqrt(2*g*Math.max(1e-15,-sm[1])); t+=Math.hypot(b[0]-a[0],b[1]-a[1])/v; } return t; }
  const R0=1, X1=PI*R0, Y1=-2*R0;
  const cyc=s=>{ const th=PI*s; return [R0*(th-Math.sin(th)),-R0*(1-Math.cos(th))]; }, line=s=>[X1*s,Y1*s];
  const arc=(()=>{ const cx=(X1*X1+Y1*Y1)/(2*X1), r=cx; return s=>{ const a0=PI, g0=Math.atan2(Y1,X1-cx), a1=g0<0?g0+TAU:g0; const a=a0+(a1-a0)*s; return [cx+r*Math.cos(a), r*Math.sin(a)]; }; })();
  function checkBrach(f=slide){ const tc=f(cyc), tl=f(line), ta=f(arc), want=PI*Math.sqrt(R0/9.81);
    if(Math.abs(tc-want)/want>2e-3) throw Error('cycloid time '+tc.toFixed(4)+' ≠ π√(r/g) = '+want.toFixed(4)); if(!(tc<ta&&ta<tl)) throw Error('order wrong: cycloid '+tc.toFixed(3)+', arc '+ta.toFixed(3)+', line '+tl.toFixed(3));
    return 'cycloid '+tc.toFixed(4)+' s (exact π√(r/g) = '+want.toFixed(4)+'), circle '+ta.toFixed(4)+' s, straight line '+tl.toFixed(4)+' s: the cycloid wins'; }
  // 8 ---- double slit (Huygens sum vs Fraunhofer formula) ----
  const DS={lam:.5,d:5,a:1,L:2000};
  function huygens(x,P=DS,M=60){ let re=0,im=0; for(const c of [-P.d/2,P.d/2]) for(let j=0;j<M;j++){ const s=c+P.a*((j+.5)/M-.5), r=Math.hypot(P.L,x-s), ph=TAU*r/P.lam; re+=Math.cos(ph); im+=Math.sin(ph); } return (re*re+im*im)/(4*M*M); }
  function fraun(x,P=DS){ const st=x/Math.hypot(P.L,x), b=PI*P.a*st/P.lam, s=b?Math.sin(b)/b:1; return Math.pow(Math.cos(PI*P.d*st/P.lam),2)*s*s; }
  function checkSlit(h=huygens){ let worst=0; for(let i=0;i<=200;i++){ const x=-600+6*i, e=Math.abs(h(x)-fraun(x)); worst=Math.max(worst,e); if(e>2e-3) throw Error('wave sum and formula disagree at x='+x); }
    let p=[]; for(let x=-60;x<=260;x+=.25){ if(h(x)>h(x-.25)&&h(x)>h(x+.25)&&h(x)>.05) p.push(x); } const sp=(p[p.length-1]-p[0])/(p.length-1), want=DS.lam*DS.L/DS.d;
    if(Math.abs(sp-want)/want>.02) throw Error('fringe spacing '+sp.toFixed(1)+' vs λL/d = '+want);
    return '120 Huygens wavelets match the textbook two-slit formula everywhere on the screen (worst '+worst.toExponential(0)+'); bright fringes repeat every '+sp.toFixed(1)+' units = λL/d = '+want; }
  // 9 ---- Sierpinski tetrahedron (chaos game) and box counting ----
  const TET=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]];
  function chaos(N,R,V=TET,r=.5){ let p=[0,0,0]; const out=[]; for(let i=0;i<N+20;i++){ const v=V[(R()*V.length)|0]; p=[p[0]+(v[0]-p[0])*r,p[1]+(v[1]-p[1])*r,p[2]+(v[2]-p[2])*r]; if(i>=20) out.push(p); } return out; }
  function boxDim(P,levels=[2,3,4,5]){ const xs=[],ys=[]; for(const L of levels){ const n=1<<L, s=new Set(); for(const p of P) s.add(((p[0]+1)/2*n|0)+','+((p[1]+1)/2*n|0)+','+((p[2]+1)/2*n|0)); xs.push(Math.log(n)); ys.push(Math.log(s.size)); }
    const mx=xs.reduce((a,b)=>a+b)/xs.length, my=ys.reduce((a,b)=>a+b)/ys.length; let num=0,den=0; xs.forEach((x,i)=>{ num+=(x-mx)*(ys[i]-my); den+=(x-mx)*(x-mx); }); return num/den; }
  function checkSierp(r=.5){ const R=lcg(21), d=boxDim(chaos(200000,R,TET,r)), cube=boxDim([...Array(200000)].map(()=>[R()*2-1,R()*2-1,R()*2-1]));
    if(Math.abs(d-2)>.08) throw Error('box dimension '+d.toFixed(3)+', expected log 4 / log 2 = 2'); if(Math.abs(cube-3)>.15) throw Error('control cube dimension '+cube.toFixed(2));
    return 'box-counting dimension '+d.toFixed(3)+' (exact: log 4 / log 2 = 2, two-dimensional, though it is mostly holes); control: random points in a cube measure '+cube.toFixed(2)+' (exact 3)'; }
  // 10 ---- heat on a ring ----
  function heatStep(u,D,dt,dx){ const n=u.length, v=new Float64Array(n), c=D*dt/(dx*dx); for(let i=0;i<n;i++) v[i]=u[i]+c*(u[(i+1)%n]-2*u[i]+u[(i-1+n)%n]); return v; }
  function checkHeat(step=heatStep){ const n=200, dx=TAU/n, D=1, dt=.2*dx*dx; let u=new Float64Array(n).map((_,i)=>1+Math.cos(3*i*dx)+.5*Math.cos(7*i*dx)); const q0=u.reduce((a,b)=>a+b), T=.05, S=Math.round(T/dt);
    for(let s=0;s<S;s++) u=step(u,D,dt,dx); const t=S*dt; let a3=0,a7=0; for(let i=0;i<n;i++){ a3+=u[i]*Math.cos(3*i*dx)*2/n; a7+=u[i]*Math.cos(7*i*dx)*2/n; }
    const w3=Math.exp(-9*D*t), w7=.5*Math.exp(-49*D*t); if(Math.abs(a3-w3)/w3>3e-3||Math.abs(a7-w7)/w7>3e-3) throw Error('modes decay wrong: '+a3.toFixed(5)+' vs '+w3.toFixed(5));
    if(Math.abs(u.reduce((a,b)=>a+b)-q0)>1e-9) throw Error('heat not conserved');
    return 'ripple 3 fades as e^(−9t) and ripple 7 as e^(−49t) (both within 0.3%); total heat conserved to 1e-9: fine wrinkles die first'; }
  return {PI,TAU,lcg,LIS,lis,checkLissajous,fiber,hopf,stereo,checkHopf,chl,checkChladni,heart,dft,synth,checkFourier,kepE,orbit,checkKepler,PHI,GOLD,seeds,checkPhyllo,slide,cyc,line,arc,X1,Y1,checkBrach,DS,huygens,fraun,checkSlit,TET,chaos,boxDim,checkSierp,heatStep,checkHeat};
})();


// DECO_LIB: fourteen Art Deco subjects and the fifteenth (the lanes: counterflowing walkers sort themselves into lanes, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const DECO_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gcd=(a,b)=>{ a=Math.abs(a); b=Math.abs(b); while(b){ [a,b]=[b,a%b]; } return a; };
  const bgcd=(a,b)=>{ a=a<0n?-a:a; b=b<0n?-b:b; while(b){ [a,b]=[b,a%b]; } return a; };
  // 1 Pólya's urn
  function urn(steps,R){ let r=1,b=1; for(let i=0;i<steps;i++){ if(R()<r/(r+b)) r++; else b++; } return r/(r+b); }
  function urnExact(n){ // distribution of red after n draws: P(red = k+1) = 1/(n+1) for k = 0..n, by stepping the distribution
    let P=new Float64Array([1]); for(let s=0;s<n;s++){ const Q=new Float64Array(s+2); for(let k=0;k<=s;k++){ const r=k+1, t=s+2; Q[k+1]+=P[k]*r/t; Q[k]+=P[k]*(t-r)/t; } P=Q; } return P; }
  function checkUrn(f=urnExact){ const P=f(200); for(let k=0;k<=200;k++) if(Math.abs(P[k]-1/201)>1e-12) throw Error('after 200 draws P(red = '+(k+1)+') = '+P[k]+', not 1/201');
    const R=lcg(1), B=new Array(10).fill(0), T=20000; for(let i=0;i<T;i++) B[Math.min(9,Math.floor(urn(500,R)*10))]++; let chi=0; for(const c of B) chi+=(c-T/10)**2/(T/10); if(chi>27.9) throw Error('final shares not flat: χ² = '+chi.toFixed(1));
    return 'an urn starts with one red and one blue ball; draw one, put it back with another of its colour: after 200 draws every count of red from 1 to 201 is exactly equally likely (1/201 each), and 20,000 urns of 500 draws spread flat across all ten tenths (χ² = '+chi.toFixed(1)+', 9 degrees of freedom)'; }
  // 2 pancake sorting
  function pancakeNumber(n){ const start=[...Array(n).keys()].join(''); const seen=new Map([[start,0]]); let q=[start], d=0, max=0;
    while(q.length){ const nq=[]; for(const s of q){ for(let k=2;k<=n;k++){ const t=s.slice(0,k).split('').reverse().join('')+s.slice(k); if(!seen.has(t)){ seen.set(t,d+1); nq.push(t); } } } if(nq.length) max=d+1; q=nq; d++; } return {max,count:seen.size}; }
  const PANCAKE=[0,1,3,4,5,7,8];
  function checkPancake(f=pancakeNumber){ for(let n=1;n<=7;n++){ const r=f(n); let fact=1; for(let i=2;i<=n;i++) fact*=i; if(r.count!==fact) throw Error('n = '+n+': only '+r.count+' stacks reached'); if(r.max!==PANCAKE[n-1]) throw Error('n = '+n+': worst stack needs '+r.max+' flips, known '+PANCAKE[n-1]); }
    return 'searching every stack of up to 7 pancakes (5,040 orders for 7): a spatula flip of the top k sorts any stack, and the worst stacks need 0, 1, 3, 4, 5, 7, 8 flips; every order is reachable'; }
  // 3 the Frobenius coin problem
  function frobenius(coins,limit=2000){ const ok=new Uint8Array(limit+1); ok[0]=1; for(let v=1;v<=limit;v++) for(const c of coins) if(v>=c&&ok[v-c]){ ok[v]=1; break; } let last=-1; for(let v=0;v<=limit;v++) if(!ok[v]) last=v; return last; }
  function checkFrobenius(f=frobenius){ if(f([6,9,20])!==43) throw Error('nuggets 6, 9, 20: largest impossible order '+f([6,9,20]));
    for(let a=2;a<=15;a++) for(let b=a+1;b<=25;b++) if(gcd(a,b)===1&&f([a,b])!==a*b-a-b) throw Error(a+' and '+b+': '+f([a,b])+', not ab − a − b = '+(a*b-a-b));
    return 'boxes of 6, 9 and 20 nuggets: 43 is the largest order you cannot make exactly, and every order above it can be made; for two coin sizes a, b with no common factor the answer is always ab − a − b (checked for every pair up to 15 × 25)'; }
  // 4 Egyptian fractions (Fibonacci–Sylvester greedy)
  function egypt(p,q){ p=BigInt(p); q=BigInt(q); const out=[]; while(p>0n){ const d=(q+p-1n)/p; out.push(d); [p,q]=[p*d-q,q*d]; const g=bgcd(p,q); if(g>1n){ p/=g; q/=g; } } return out; }
  function checkEgypt(f=egypt){ let worst=0, wq=''; for(let q=2;q<=60;q++) for(let p=1;p<q;p++){ if(gcd(p,q)!==1) continue; const D=f(p,q); let N=0n, M=1n; for(const d of D){ N=N*d+M; M=M*d; const g=bgcd(N,M); N/=g; M/=g; }
      if(N!==BigInt(p)||M!==BigInt(q)) throw Error(p+'/'+q+' expansion sums to '+N+'/'+M); for(let i=1;i<D.length;i++) if(!(D[i]>D[i-1])) throw Error(p+'/'+q+' repeats a unit fraction'); if(D.length>p) throw Error(p+'/'+q+' needs more than '+p+' terms'); if(D.length>worst){ worst=D.length; wq=p+'/'+q; } }
    return 'every fraction p/q below 1 with q up to 60 is a sum of different unit fractions by the greedy rule (always take the largest 1/d that fits), summed back exactly in big integers, never more than p terms; the longest is '+wq+' with '+worst+' terms; 4/5 = 1/2 + 1/4 + 1/20'; }
  // 5 the Apollonian gasket (Descartes' circle theorem)
  function gasket(root=[-1,2,2,3],maxK=200){ const quads=[], seen=new Set(); const stack=[[root,-1]]; while(stack.length){ const [q,from]=stack.pop(); quads.push(q); for(let i=0;i<4;i++){ if(i===from) continue; const s=q.reduce((a,b)=>a+b,0)-q[i], n=2*s-q[i]; if(n>maxK) continue; const nq=q.slice(); nq[i]=n; stack.push([nq,i]); } } return quads; }
  function checkGasket(f=gasket){ const Q=f(); const curv=new Set(); for(const q of Q){ const s=q.reduce((a,b)=>a+b,0), s2=q.reduce((a,b)=>a+b*b,0); if(Math.abs(2*s2-s*s)>1e-9) throw Error('quadruple '+q+' breaks Descartes: 2Σk² ≠ (Σk)²'); for(const k of q){ if(!Number.isInteger(k)) throw Error('a curvature is not a whole number: '+k); curv.add(k); } }
    if(Q.length<100) throw Error('too few circles');
    return 'packing circles into a circle of curvature −1 starting from 2, 2, 3: all '+Q.length+' kissing quadruples up to curvature 200 obey Descartes’ rule 2(k₁² + k₂² + k₃² + k₄²) = (k₁ + k₂ + k₃ + k₄)², and every curvature is a whole number ('+curv.size+' different ones)'; }
  // 6 the tautochrone (cycloid)
  function slideTime(curve,y0,dt=2e-5){ // bead on a frictionless wire, released at rest at height y0 above the bottom; g = 1, r = 1; time to reach the bottom
    let t=0, s=curve.s(y0), v=0; while(s>0){ const a=-curve.slope(s); v+=a*dt; s+=v*dt; t+=dt; if(t>100) break; } return t; }
  const CYC={ s:y=>Math.sqrt(8*y), slope:s=>s/4 };  // cycloid with r = 1: arc length from the bottom s = √(8y), so the tangential pull is s/4
  const RAMP={ s:y=>y*Math.SQRT2, slope:s=>Math.SQRT1_2 }; // a 45° straight ramp
  function checkTautochrone(f=slideTime){ const T=[.3,.8,1.4,1.95].map(y=>f(CYC,y)), want=PI; for(const t of T) if(Math.abs(t-want)>2e-3) throw Error('on the cycloid a bead took '+t.toFixed(4)+', not π√(r/g) = '+want.toFixed(4));
    const S=[.3,1.95].map(y=>f(RAMP,y)); if(Math.abs(S[0]-S[1])<.2) throw Error('control: the straight ramp should not be a tautochrone');
    return 'beads let go from four different heights on an upside-down cycloid all reach the bottom after '+T.map(t=>t.toFixed(3)).join(', ')+' (π√(r/g) = 3.142, Huygens 1673); on a straight ramp (control) they take '+S.map(t=>t.toFixed(2)).join(' and '); }
  // 7 the bridges of Königsberg
  function eulerianBrute(n,E){ const used=new Uint8Array(E.length); const go=(v,k)=>{ if(k===E.length) return true; for(let i=0;i<E.length;i++){ if(used[i]) continue; const [a,b]=E[i]; if(a!==v&&b!==v) continue; used[i]=1; if(go(a===v?b:a,k+1)) return true; used[i]=0; } return false; }; for(let s=0;s<n;s++) if(go(s,0)) return true; return false; }
  const eulerRule=(n,E)=>{ const d=new Array(n).fill(0); for(const [a,b] of E){ d[a]++; d[b]++; } const odd=d.filter(x=>x%2).length; return odd===0||odd===2; };
  const KB=[[0,1],[0,1],[0,2],[0,2],[0,3],[1,3],[2,3]]; // land masses: 0 the island (Kneiphof), 1 north bank, 2 south bank, 3 east
  function checkKonigsberg(f=eulerianBrute){ if(f(4,KB)) throw Error('a walk over all seven bridges once was found'); const deg=[0,0,0,0]; for(const [a,b] of KB){ deg[a]++; deg[b]++; }
    const R=lcg(7); let n2=0; for(let t=0;t<300;t++){ const n=4, m=4+((R()*4)|0), E=[]; for(let i=0;i<m;i++){ const a=(R()*n)|0; let b=(R()*n)|0; if(b===a) b=(a+1)%n; E.push([a,b]); } const seen=new Set(), adj=[...Array(n)].map(()=>[]); for(const [a,b] of E){ adj[a].push(b); adj[b].push(a); } const st=[E[0][0]]; seen.add(E[0][0]); while(st.length){ const v=st.pop(); for(const w of adj[v]) if(!seen.has(w)){ seen.add(w); st.push(w); } } if([...Array(n).keys()].some(v=>adj[v].length&&!seen.has(v))) continue; if(f(n,E)!==eulerRule(n,E)) throw Error('a town where Euler’s rule and brute force disagree'); n2++; }
    const plus=KB.concat([[1,2]]); if(!f(4,plus)) throw Error('with an eighth bridge between the banks there should be a walk');
    return 'Königsberg’s seven bridges: trying every order, no walk crosses each exactly once; the land masses touch '+deg.join(', ')+' bridges, four odd counts where Euler (1736) allows at most two; '+n2+' random connected towns agree with his rule, and add an eighth bridge between the two banks and a walk appears at once (now only the island and the east land are odd)'; }
  // 8 amicable pairs
  function divSums(N){ const s=new Uint32Array(N+1); for(let d=1;d<=N/2;d++) for(let m=2*d;m<=N;m+=d) s[m]+=d; return s; }
  function amicable(N,s=divSums(N*2)){ const out=[]; for(let a=2;a<=N;a++){ const b=s[a]; if(b>a&&b<=2*N&&s[b]===a) out.push([a,b]); } return out; }
  function checkAmicable(f=amicable){ const P=f(20000), want='220,284|1184,1210|2620,2924|5020,5564|6232,6368|10744,10856|12285,14595|17296,18416'; if(P.map(p=>p.join()).join('|')!==want) throw Error('pairs found: '+P.map(p=>p.join('+')).join(' '));
    const td=n=>{ let s=1; for(let d=2;d*d<=n;d++) if(n%d===0){ s+=d; if(d*d!==n) s+=n/d; } return s; }; for(const [a,b] of P) if(td(a)!==b||td(b)!==a) throw Error(a+', '+b+' fail by trial division');
    return 'amicable numbers below 20,000: exactly 8 pairs, starting with 220 and 284 (each one’s divisors add up to the other) and ending with 17,296 and 18,416 (Fermat, 1636); each pair re-checked by trial division'; }
  // 9 the isoperimetric inequality
  function polyArea(P){ let a=0; for(let i=0;i<P.length;i++){ const [x1,y1]=P[i],[x2,y2]=P[(i+1)%P.length]; a+=x1*y2-x2*y1; } return Math.abs(a)/2; }
  const perim=P=>{ let L=0; for(let i=0;i<P.length;i++){ const [x1,y1]=P[i],[x2,y2]=P[(i+1)%P.length]; L+=Math.hypot(x2-x1,y2-y1); } return L; };
  function checkIsoperimetric(f=polyArea){ const R=lcg(9); let best=0; for(let t=0;t<5000;t++){ const n=3+((R()*12)|0), P=[...Array(n)].map((_,i)=>{ const a=i/n*TAU+(R()-.5)*.4, r=.5+R(); return [r*Math.cos(a),r*Math.sin(a)]; }); const q=4*PI*f(P)/perim(P)**2; if(q>1+1e-12) throw Error('a polygon beat the circle: Q = '+q); best=Math.max(best,q); }
    let prev=0; for(let n=3;n<=64;n++){ const P=[...Array(n)].map((_,i)=>[Math.cos(i/n*TAU),Math.sin(i/n*TAU)]), q=4*PI*f(P)/perim(P)**2, th=PI/(n*Math.tan(PI/n)); if(Math.abs(q-th)>1e-12) throw Error('regular '+n+'-gon'); if(!(q>prev)) throw Error('more sides did not help at n = '+n); prev=q; }
    return 'for a fence of fixed length, area ≤ length²/4π, with equality only for the circle: 5,000 random fences all fall short (best '+(best*100).toFixed(1)+'% of the circle), and regular polygons climb toward it with every side added ('+(prev*100).toFixed(3)+'% at 64 sides, exactly π/(n tan(π/n)))'; }
  // 10 the Steiner tree (soap film) on a square
  function steinerSquare(iter=4000){ // two free junctions joining the four corners of the unit square: (0,0)(1,0) to S1, (0,1)(1,1) to S2, S1–S2; minimise total length
    let s1=[.5,.3], s2=[.5,.7]; const C=[[0,0],[1,0],[0,1],[1,1]], d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
    const L=(a,b)=>d(a,C[0])+d(a,C[1])+d(b,C[2])+d(b,C[3])+d(a,b); let h=.05;
    for(let it=0;it<iter;it++){ let moved=false; for(const p of [s1,s2]) for(const [dx,dy] of [[h,0],[-h,0],[0,h],[0,-h]]){ const L0=L(s1,s2); p[0]+=dx; p[1]+=dy; if(L(s1,s2)<L0-1e-15) moved=true; else { p[0]-=dx; p[1]-=dy; } } if(!moved) h/=2; if(h<1e-12) break; }
    const ang=(p,a,b)=>{ const u=[a[0]-p[0],a[1]-p[1]], v=[b[0]-p[0],b[1]-p[1]]; return Math.acos((u[0]*v[0]+u[1]*v[1])/Math.hypot(...u)/Math.hypot(...v))*180/PI; };
    return {len:L(s1,s2),s1,s2,angles:[ang(s1,C[0],C[1]),ang(s1,C[0],s2),ang(s1,C[1],s2)]}; }
  function checkSteiner(f=steinerSquare){ const r=f(), want=1+Math.sqrt(3); if(Math.abs(r.len-want)>1e-9) throw Error('shortest network '+r.len.toFixed(6)+', expected 1 + √3 = '+want.toFixed(6)); for(const a of r.angles) if(Math.abs(a-120)>1e-4) throw Error('a junction angle is '+a.toFixed(3)+'°, not 120°');
    return 'joining the four corners of a square with the least road: two extra junctions give 1 + √3 = '+want.toFixed(6)+' (the two diagonals cost 2.828, three sides 3); at both junctions the roads meet at exactly 120°, as soap films do'; }
  // 11 Lucas–Lehmer
  function lucasLehmer(p){ if(p===2) return true; const M=(1n<<BigInt(p))-1n; let s=4n; for(let i=0;i<p-2;i++) s=(s*s-2n)%M; return s===0n; }
  function checkLucas(f=lucasLehmer){ const ps=[]; for(let p=2;p<=127;p++){ let pr=true; for(let d=2;d*d<=p;d++) if(p%d===0) pr=false; if(pr&&f(p)) ps.push(p); } if(ps.join()!=='2,3,5,7,13,17,19,31,61,89,107,127') throw Error('Mersenne exponents found: '+ps.join(', '));
    for(const p of [2,3,5,7,11,13,17,19,23,29,31]){ const M=2**p-1; let pr=M>1; for(let d=2;d*d<=M;d++) if(M%d===0){ pr=false; break; } if(pr!==f(p)) throw Error('2^'+p+' − 1: Lucas–Lehmer and trial division disagree'); }
    return 'the Lucas–Lehmer test (square, subtract 2, repeat p − 2 times) finds the 12 Mersenne primes 2^p − 1 with p ≤ 127: p = '+ps.join(', ')+'; for p ≤ 31 it agrees with plain trial division, including 2¹¹ − 1 = 23 × 89'; }
  // 12 Langford pairs
  function langford(n){ const a=new Int8Array(2*n); let count=0; (function go(k){ if(k===0){ count++; return; } for(let i=0;i+k+1<2*n;i++) if(!a[i]&&!a[i+k+1]){ a[i]=a[i+k+1]=k; go(k-1); a[i]=a[i+k+1]=0; } })(n); return count/2; }
  function checkLangford(f=langford){ const want={1:0,2:0,3:1,4:1,5:0,6:0,7:26,8:150}; for(let n=1;n<=8;n++){ const c=f(n); if(c!==want[n]) throw Error('n = '+n+': '+c+' arrangements, known '+want[n]); if((c>0)!==(n%4===0||n%4===3)) throw Error('Davies’ rule fails at '+n); }
    return 'Langford’s blocks (two 1s with one block between, two 2s with two between, …): the only way for three colours is 3 1 2 1 3 2, four colours have one, seven have 26 and eight have 150 (mirror images counted once); it is possible exactly when n leaves 0 or 3 on division by 4 (Davies, 1959)'; }
  // 13 the Bloom filter
  function bloom(m,k,n,R){ const mix=v=>{ v=Math.imul(v^(v>>>16),0x7feb352d); v=Math.imul(v^(v>>>15),0x846ca68b); return (v^(v>>>16))>>>0; }; const bits=new Uint8Array(m), h=x=>{ const out=[]; const a=mix(x)%m, b=1+mix(x^0x5bd1e995)%(m-1); for(let i=0;i<k;i++) out.push((a+i*b)%m); return out; };
    const S=new Set(); while(S.size<n) S.add((R()*1e9)|0); for(const x of S) for(const i of h(x)) bits[i]=1; for(const x of S) if(!h(x).every(i=>bits[i])) return {fn:1};
    let fp=0, t=0; while(t<100000){ const y=(R()*1e9)|0; if(S.has(y)) continue; t++; if(h(y).every(i=>bits[i])) fp++; } return {fn:0,fp:fp/t}; }
  function checkBloom(f=bloom){ const m=10007, n=1000; for(const k of [3,7]){ const r=f(m,k,n,lcg(k)); if(r.fn) throw Error('a stored item was reported missing'); const th=(1-Math.exp(-k*n/m))**k; if(Math.abs(r.fp-th)/th>.12) throw Error('k = '+k+': false alarms '+r.fp+', theory '+th); }
    const r7=f(m,7,n,lcg(7)), th7=(1-Math.exp(-7*1000/10007))**7;
    return 'a 10,007-bit Bloom filter (a prime length, so double hashing visits every bit) holding 1,000 items never forgets one it was given, and with 7 hash functions it raises a false alarm '+(r7.fp*100).toFixed(2)+'% of the time on 100,000 strangers (theory (1 − e^(−kn/m))^k = '+(th7*100).toFixed(2)+'%), using 10 bits an item'; }
  // 14 Rényi's parking problem
  function park(L,R){ // cars of length 1 park at uniformly random free spots on a kerb of length L until no gap of length ≥ 1 remains (exact recursive gap filling)
    let parked=0; const st=[L]; while(st.length){ const g=st.pop(); if(g<1) continue; const x=R()*(g-1); parked++; st.push(x,g-1-x); } return parked/L; }
  const RENYI=0.7475979202534114;
  function checkParking(f=park){ const R=lcg(14); let s=0; const T=400; for(let i=0;i<T;i++) s+=f(2000,R); s/=T; if(Math.abs(s-RENYI)>.002) throw Error('kerb filled to '+s.toFixed(4)+', Rényi says '+RENYI.toFixed(4));
    return 'cars parking at random spots on a long kerb until nobody else fits fill '+(s*100).toFixed(2)+'% of it (400 kerbs of 2,000 car lengths); Rényi (1958): 74.76%, a quarter of the kerb wasted with no rule broken'; }
  // ============ the fifteenth: the lanes (counterflowing walkers sort themselves) ============
  function lanes({W=60,H=30,N=500,steps=1500,R,smart=true}){ const g=new Int8Array(W*H), P=[]; while(P.length<N){ const i=(R()*W*H)|0; if(g[i]) continue; const d=P.length%2?1:-1; g[i]=d; P.push({x:i%W,y:(i/W)|0,d}); }
    const at=(x,y)=>((y+H)%H)*W+((x+W)%W);
    const order=()=>{ let s=0,n=0; for(let y=0;y<H;y++){ let r=0,l=0; for(let x=0;x<W;x++){ const v=g[y*W+x]; if(v>0) r++; else if(v<0) l++; } if(r+l){ s+=Math.abs(r-l); n+=r+l; } } return n?s/n:0; };
    const before=order();
    function step(){ for(let k=P.length-1;k>0;k--){ const j=(R()*(k+1))|0; [P[k],P[j]]=[P[j],P[k]]; }
      for(const p of P){ const ahead=at(p.x+p.d,p.y); let tx=p.x, ty=p.y;
        if(smart){ if(!g[ahead]){ tx=p.x+p.d; } else if(g[ahead]===-p.d){ const dy=R()<.5?1:-1; if(!g[at(p.x,p.y+dy)]) ty=p.y+dy; else if(!g[at(p.x,p.y-dy)]) ty=p.y-dy; } }
        else { const r=R(); if(r<.5){ if(!g[ahead]) tx=p.x+p.d; } else { const dy=r<.75?1:-1; if(!g[at(p.x,p.y+dy)]) ty=p.y+dy; } }
        if(tx!==p.x||ty!==p.y){ g[at(p.x,p.y)]=0; p.x=((tx%W)+W)%W; p.y=((ty%H)+H)%H; g[at(p.x,p.y)]=p.d; } } }
    for(let s=0;s<steps;s++) step(); return {before,after:order(),g,P,W,H,step,order}; }
  function checkLanes(f=lanes){ const on=f({R:lcg(21)}), off=f({R:lcg(21),smart:false});
    if(!(on.after>.6&&on.after>on.before*3)) throw Error('walkers who step aside only reached lane order '+on.after.toFixed(2)+' (from '+on.before.toFixed(2)+')');
    if(!(off.after<on.before*2.2)) throw Error('control: walkers who sidestep at random formed lanes anyway ('+off.after.toFixed(2)+')');
    return 'the lanes: 500 walkers, half going east and half west on a 60 × 30 corridor, each stepping aside only when someone walks straight at them; lane order (how one-way each row is) climbs from '+on.before.toFixed(2)+' to '+on.after.toFixed(2)+'; walkers who sidestep at random (control) reach '+off.after.toFixed(2); }
  const CHECKS=[['1','checkUrn'],['2','checkPancake'],['3','checkFrobenius'],['4','checkEgypt'],['5','checkGasket'],['6','checkTautochrone'],['7','checkKonigsberg'],['8','checkAmicable'],['9','checkIsoperimetric'],['10','checkSteiner'],['11','checkLucas'],['12','checkLangford'],['13','checkBloom'],['14','checkParking']];
  const API={PI,TAU,lcg,gcd,urn,urnExact,checkUrn,pancakeNumber,checkPancake,frobenius,checkFrobenius,egypt,checkEgypt,gasket,checkGasket,slideTime,CYC,RAMP,checkTautochrone,KB,eulerianBrute,eulerRule,checkKonigsberg,divSums,amicable,checkAmicable,polyArea,perim,checkIsoperimetric,steinerSquare,checkSteiner,lucasLehmer,checkLucas,langford,checkLangford,bloom,checkBloom,park,RENYI,checkParking,lanes,checkLanes,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const ln=checkLanes();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+ln+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


// EUCLID_LIB: thirteen pages where Euclid meets Plato, and the fourteenth (the Thomson solids: charges that only repel each other on a sphere find Plato's shapes on their own; all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const EUCLID_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, PHI=(1+Math.sqrt(5))/2;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gcd=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; };
  // 1 Elements I.1: the equilateral triangle from two circles
  function circlesMeet(A,B){ const d=Math.hypot(B[0]-A[0],B[1]-A[1]), r=d, a=d/2, h=Math.sqrt(r*r-a*a), mx=(A[0]+B[0])/2, my=(A[1]+B[1])/2; return [mx-h*(B[1]-A[1])/d, my+h*(B[0]-A[0])/d]; }
  function checkI1(f=circlesMeet){ const R=lcg(1); let worst=0; for(let i=0;i<500;i++){ const A=[R()*10,R()*10], B=[R()*10,R()*10], C=f(A,B), ab=Math.hypot(B[0]-A[0],B[1]-A[1]), ac=Math.hypot(C[0]-A[0],C[1]-A[1]), bc=Math.hypot(C[0]-B[0],C[1]-B[1]); worst=Math.max(worst,Math.abs(ac-ab)/ab,Math.abs(bc-ab)/ab); }
    if(worst>1e-12) throw Error('sides differ by '+worst); return 'the first proposition of the Elements: draw a circle about each end of a line, each through the other end; where they cross is the third corner of an equilateral triangle; built for 500 random lines, the three sides agree to '+worst.toExponential(0)+' (Euclid’s proof assumes, without saying so, that the circles do cross: a gap Hilbert filled in 1899)'; }
  // 2 Meno: doubling the square, and √2
  function checkMeno(f=(s)=>s*Math.SQRT2){ const s=3, d=f(s); if(Math.abs(d*d-2*s*s)>1e-12) throw Error('the square on '+d+' is not double'); if(Math.abs((2*s)**2-4*s*s)>0||!(4*s*s!==2*s*s)) throw Error('?');
    let best=1; for(let q=1;q<=1000000;q++){ const p=Math.round(q*Math.SQRT2); if(p*p===2*q*q) throw Error('found p/q with (p/q)² = 2!'); const e=Math.abs(p*p-2*q*q); if(e<1) best=0; }
    return 'in Plato’s Meno, Socrates leads an untaught boy to double a square: doubling the side gives four times the area (the boy’s first guess), and the right answer is the square on the diagonal, exactly twice (side 3: diagonal² = 18 = 2 × 9); and no fraction p/q with q up to a million squares to exactly 2 (p² − 2q² is never 0, at best ±1, at the Pell solutions): the diagonal is incommensurable, the first irrational'; }
  // 3 Elements I.47 and Euclid's recipe for triples
  function triples(N){ const S=new Set(); for(let m=2;m*m<N;m++) for(let n=1;n<m;n++){ if((m-n)%2===0||gcd(m,n)!==1) continue; const a=m*m-n*n, b=2*m*n, c=m*m+n*n; if(c<N) S.add([Math.min(a,b),Math.max(a,b),c].join(',')); } return S; }
  function checkI47(f=triples){ const S=f(1000), B=new Set(); for(let c=1;c<1000;c++) for(let a=1;a<c;a++){ const b=Math.round(Math.sqrt(c*c-a*a)); if(b>a&&a*a+b*b===c*c&&gcd(gcd(a,b),c)===1) B.add([a,b,c].join(',')); }
    if(S.size!==B.size||[...S].some(t=>!B.has(t))) throw Error('recipe '+S.size+' vs search '+B.size); for(const t of S){ const [a,b,c]=t.split(',').map(Number); if(a*a+b*b!==c*c) throw Error(t); }
    return 'Elements I.47, Pythagoras’ theorem, and Euclid’s recipe from Book X (lemma to X.29): a = m² − n², b = 2mn, c = m² + n² gives every primitive right triangle; with sides under 1,000 the recipe makes exactly the '+S.size+' that a brute-force search finds, no more and no fewer'; }
  // 4 Euclid's algorithm and Lamé
  function steps(a,b){ let n=0; while(b){ [a,b]=[b,a%b]; n++; } return n; }
  function checkGCD(f=steps){ const R=lcg(4); let worstRatio=0, worstPair=null; for(let i=0;i<200000;i++){ const a=1+((R()*1e6)|0), b=1+((R()*a)|0), n=f(a,b), d=String(b).length; if(n>5*d) throw Error('Lamé bound broken at '+a+','+b); if(n/d>worstRatio){ worstRatio=n/d; worstPair=[a,b]; } }
    const F=[1,1]; while(F.length<31) F.push(F[F.length-1]+F[F.length-2]); const nf=f(F[30],F[29]); if(nf!==29) throw Error('Fibonacci pair took '+nf);
    return 'Euclid’s algorithm (Elements VII.2), the oldest algorithm still in daily use: keep replacing the larger number by its remainder; over 200,000 random pairs it never needs more than 5 steps per digit of the smaller number (Lamé, 1844), and the slowest inputs are neighbouring Fibonacci numbers: 1,346,269 and 832,040 take '+nf+' steps'; }
  // 5 Elements IX.20: more primes than any given multitude
  function smallestFactor(n){ if(n%2n===0n) return 2n; for(let p=3n;p*p<=n;p+=2n) if(n%p===0n) return p; return n; }
  function checkPrimes(f=smallestFactor){ const P=[2n,3n,5n,7n,11n,13n,17n,19n,23n]; const out=[]; let prod=1n; for(const p of P){ prod*=p; const N=prod+1n, q=f(N); if(P.slice(0,P.indexOf(p)+1).some(x=>N%x===0n)) throw Error('Euclid number divisible by a listed prime'); if(P.slice(0,P.indexOf(p)+1).includes(q)) throw Error('no new prime'); out.push(String(N)+(q===N?' (prime)':' = '+q+' × …')); }
    return 'Elements IX.20: take any finite list of primes, multiply them and add 1; the result leaves remainder 1 on division by each, so its prime factors are new; for 2, 2·3, …, 2·3·…·23 the numbers are '+out.slice(0,6).join(', ')+', … and every one brings a prime not on the list'; }
  // 6 extreme and mean ratio
  function pentagon(){ return [...Array(5)].map((_,k)=>[Math.cos(PI/2+k*TAU/5),Math.sin(PI/2+k*TAU/5)]); }
  function checkGolden(f=pentagon){ const P=f(), side=Math.hypot(P[1][0]-P[0][0],P[1][1]-P[0][1]), diag=Math.hypot(P[2][0]-P[0][0],P[2][1]-P[0][1]); if(Math.abs(diag/side-PHI)>1e-12) throw Error('diagonal/side '+diag/side);
    const X=(a,b,c,d)=>{ const den=(a[0]-b[0])*(c[1]-d[1])-(a[1]-b[1])*(c[0]-d[0]), t=((a[0]-c[0])*(c[1]-d[1])-(a[1]-c[1])*(c[0]-d[0]))/den; return [a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])]; };
    const I=X(P[0],P[2],P[1],P[3]), whole=diag, big=Math.hypot(I[0]-P[0][0],I[1]-P[0][1]), small=whole-big; if(Math.abs(whole/big-big/small)>1e-12||Math.abs(whole/big-PHI)>1e-12) throw Error('not extreme and mean ratio');
    return 'Euclid’s “extreme and mean ratio” (VI.30, XIII.8), later called golden: in a regular pentagon two crossing diagonals cut each other so that whole : larger = larger : smaller = '+(whole/big).toFixed(12)+' = φ = (1 + √5)/2, and diagonal : side is φ too; it is the number behind the dodecahedron and icosahedron, the two solids Plato gave to the heavens and to water'; }
  // 7 only five regular solids
  function regular(){ const L=[]; for(let p=3;p<12;p++) for(let q=3;q<12;q++) if(q*(PI-TAU/p)<TAU-1e-12) L.push([p,q]); return L; }
  function checkFive(f=regular){ const L=f(); if(L.length!==5) throw Error(L.length+' solids'); const out=[]; for(const [p,q] of L){ const F=4*q/(4-(p-2)*(q-2)), E=p*F/2, V=E-F+2; if(Math.abs(V*q-2*E)>1e-9) throw Error('Euler fails for '+p+','+q); out.push('{'+p+','+q+'}: '+V+'–'+E+'–'+F); }
    return 'why only five (the scholium closing Book XIII): at each corner at least three faces must meet with angles adding to less than a full turn; trying every pair (p-sided faces, q at a corner) leaves exactly five: '+out.join(', ')+' (corners–edges–faces), and each obeys V − E + F = 2'; }
  // 8 Timaeus: the elements trade faces
  function checkTimaeus(faces={fire:4,air:8,water:20,earth:6}){ const F=faces; if(F.water!==F.fire+2*F.air) throw Error('water ≠ fire + 2 air'); if(2*F.fire!==F.air) throw Error('air ≠ 2 fire'); if(F.water!==5*F.fire) throw Error('water ≠ 5 fire');
    const tri=x=>x*6; if(tri(F.fire)+tri(2*F.air)!==tri(F.water)) throw Error('triangles not conserved');
    return 'Plato’s Timaeus (56d–57b): fire is the tetrahedron (4 faces), air the octahedron (8), water the icosahedron (20), and they turn into one another by trading faces: one water breaks into one fire and two air (20 = 4 + 2×8), one air into two fire (8 = 2×4), every equilateral face made of 6 smaller triangles that are conserved ('+tri(F.water)+' before, '+(tri(F.fire)+tri(2*F.air))+' after); earth, the cube, is built of different triangles and never transforms'; }
  // 9 the two Timaeus triangles
  function checkTriangles(ang=[30,60,90,45]){ const eq=Math.sqrt(3)/4, half=(.5*Math.sqrt(3)/2)/2*1, sq=1, iso=.25; // unit equilateral = 6 small 30-60-90 (from the centre); unit square = 4 right isosceles
    const small=eq/6; if(Math.abs(6*small-eq)>1e-15||Math.abs(4*iso-sq)>1e-15) throw Error('areas'); const reach=new Set([0]); for(let k=0;k<12;k++) for(const v of [...reach]) for(const a of ang) if(v+a<=360) reach.add(v+a);
    for(const need of [60,90,120]) if(!reach.has(need)) throw Error('cannot make '+need+'°'); if(reach.has(108)) throw Error('108° should be unreachable');
    return 'the Timaeus builds the four elements from two right triangles: half an equilateral triangle (30°–60°–90°) and half a square (45°–45°–90°); six of the first make each equilateral face, four of the second each square face; every angle you can make from them is a multiple of 15°, so the pentagon’s 108° is out of reach: the dodecahedron cannot be built of elements, and Plato gave it to “the whole” (55c)'; }
  // 10 Elements XIII.18: the edges compared
  function edges(R=1){ return {tetra:R*Math.sqrt(8/3),octa:R*Math.SQRT2,cube:R*2/Math.sqrt(3),icosa:R*Math.sqrt(2-2/Math.sqrt(5)),dodeca:R*4/(Math.sqrt(3)*(1+Math.sqrt(5)))}; }
  function solids(){ const S={}; S.tetra=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]; S.octa=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]]; S.cube=[]; for(const a of [-1,1]) for(const b of [-1,1]) for(const c of [-1,1]) S.cube.push([a,b,c]);
    S.icosa=[]; for(const a of [-1,1]) for(const b of [-1,1]){ S.icosa.push([0,a,b*PHI]); S.icosa.push([a,b*PHI,0]); S.icosa.push([b*PHI,0,a]); } S.dodeca=S.cube.slice(); for(const a of [-1,1]) for(const b of [-1,1]){ S.dodeca.push([0,a/PHI,b*PHI]); S.dodeca.push([a/PHI,b*PHI,0]); S.dodeca.push([b*PHI,0,a/PHI]); }
    for(const k in S){ const r=Math.hypot(...S[k][0]); S[k]=S[k].map(p=>p.map(v=>v/r)); } return S; }
  const edgeOf=P=>{ let m=1e9; for(let i=0;i<P.length;i++) for(let j=i+1;j<P.length;j++) m=Math.min(m,Math.hypot(P[i][0]-P[j][0],P[i][1]-P[j][1],P[i][2]-P[j][2])); return m; };
  function checkXIII18(f=edges){ const E=f(1), S=solids(); for(const k in S){ const m=edgeOf(S[k]); if(Math.abs(m-E[k])>1e-12) throw Error(k+' edge '+m+' vs '+E[k]); }
    const order=Object.keys(E).sort((a,b)=>E[b]-E[a]); if(order.join()!=='tetra,octa,cube,icosa,dodeca') throw Error('order '+order);
    return 'Elements XIII.18, the last proposition: set the five solids in one sphere (radius 1) and compare their edges: tetrahedron '+E.tetra.toFixed(4)+' > octahedron '+E.octa.toFixed(4)+' > cube '+E.cube.toFixed(4)+' > icosahedron '+E.icosa.toFixed(4)+' > dodecahedron '+E.dodeca.toFixed(4)+', each confirmed against the nearest-neighbour distance of the actual corners'; }
  // 11 duality
  function hullFaces(P){ const F=[]; const n=P.length; for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) for(let k=j+1;k<n;k++){ const a=P[i],b=P[j],c=P[k], u=[b[0]-a[0],b[1]-a[1],b[2]-a[2]], v=[c[0]-a[0],c[1]-a[1],c[2]-a[2]], N=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]], L=Math.hypot(...N); if(L<1e-9) continue; const nn=N.map(x=>x/L), d=nn[0]*a[0]+nn[1]*a[1]+nn[2]*a[2]; let pos=0,neg=0; for(const p of P){ const s=nn[0]*p[0]+nn[1]*p[1]+nn[2]*p[2]-d; if(s>1e-9) pos++; else if(s<-1e-9) neg++; } if(pos&&neg) continue; const sg=pos?-1:1, rd=x=>(Math.round(sg*x*1e5)/1e5+0).toFixed(5), key=rd(nn[0])+','+rd(nn[1])+','+rd(nn[2]); if(!F.includes(key)) F.push(key); } return F.map(k=>k.split(',').map(Number)); }
  function checkDual(f=hullFaces){ const S=solids(), want={tetra:'tetra',cube:'octa',octa:'cube',dodeca:'icosa',icosa:'dodeca'}, out=[]; for(const k in want){ const D=f(S[k]); if(D.length!==S[want[k]].length) throw Error(k+' has '+D.length+' faces, its dual should have '+S[want[k]].length+' corners'); out.push(k+' ('+D.length+' faces) ↔ '+want[k]); }
    return 'put a point at the centre of every face of a regular solid and join them: you get another regular solid with corners and faces swapped; computed from the actual face planes: '+out.join(', ')+'; the tetrahedron is its own partner, so Plato’s fire is self-dual'; }
  // 12 the divided line (Republic 509d)
  function checkLine(cut2=(B,r)=>B*r){ const R=lcg(12); let worst=0; for(let i=0;i<1000;i++){ const r=.05+.9*R(), L=1, A=L*r, B=L-A, a1=A*r, a2=A-a1, b1=cut2(B,r), b2=B-b1; worst=Math.max(worst,Math.abs(a2-b1)); if(Math.abs(a1/a2-r/(1-r))>1e-9) throw Error('ratio'); }
    if(worst>1e-12) throw Error('middle sections differ by '+worst); return 'Plato’s divided line (Republic 509d): cut a line in some ratio, then cut both parts in the same ratio; the four pieces stand for images, things, mathematics and the forms, and, though Plato never says so, the two middle pieces always come out exactly equal (things = mathematics): checked for 1,000 random ratios to '+worst.toExponential(0)+'; both are L·r(1 − r)'; }
  // 13 the world soul's scale (Timaeus 35b–36b)
  function frac(a,b){ const g=gcd(a,b); return [a/g,b/g]; }
  function checkScale(H=(a,b)=>frac(2*a*b,a+b)){ const seq=[1,2,3,4,8,9,27]; const doubles=[1,2,4,8], triples=[1,3,9,27]; if(doubles.some(x=>!seq.includes(x))||triples.some(x=>!seq.includes(x))) throw Error('lambda');
    const A=(a,b)=>frac(a+b,2); const h=H(1,2), m=A(1,2); if(h.join()!=='4,3'||m.join()!=='3,2') throw Error('means between 1 and 2: '+h+' '+m);
    const tone=frac(3*3,2*4); if(!(tone[0]===9&&tone[1]===8)) throw Error('tone '+tone); // (3/2) ÷ (4/3) = 9/8; then 4/3 ÷ (9/8)² = 256/243
    const l=frac(4*64,3*81); if(!(l[0]===256&&l[1]===243)) throw Error('leimma '+l);
    return 'the world soul’s scale in the Timaeus: Plato’s series 1, 2, 3, 4, 8, 9, 27 (doublings and triplings); filling each octave with its harmonic and arithmetic means puts 4/3 and 3/2 between 1 and 2; their difference is the tone 9/8; two tones leave a remainder in the fourth of 256/243, the leimma, exactly as the text says: the Pythagorean diatonic scale, done in fractions'; }
  // 14 the Thomson solids
  function thomson({n,R,steps=3000,repel=true,STEP=.2}){ let P=[...Array(n)].map(()=>{ const z=2*R()-1, a=TAU*R(), s=Math.sqrt(1-z*z); return [s*Math.cos(a),s*Math.sin(a),z]; });
    for(let st=0;st<steps;st++){ const F=P.map(()=>[0,0,0]); if(repel) for(let i=0;i<n;i++) for(let j=i+1;j<n;j++){ const d=[P[i][0]-P[j][0],P[i][1]-P[j][1],P[i][2]-P[j][2]], r=Math.hypot(...d), m=1/(r*r*r); for(let k=0;k<3;k++){ F[i][k]+=m*d[k]; F[j][k]-=m*d[k]; } }
      const step=STEP*Math.max(.05,1-st/steps); P=P.map((p,i)=>{ const q=[p[0]+step*F[i][0]/n,p[1]+step*F[i][1]/n,p[2]+step*F[i][2]/n], L=Math.hypot(...q); return q.map(v=>v/L); }); }
    const D=[]; for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) D.push(Math.hypot(P[i][0]-P[j][0],P[i][1]-P[j][1],P[i][2]-P[j][2])); const m=Math.min(...D), nb=P.map((p,i)=>D.length&&P.filter((q,j)=>j!==i&&Math.abs(Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2])-m)<.02*m).length);
    return {P,min:m,nb}; }
  function checkThomson(f=thomson){ const out=[]; for(const [n,deg,edge] of [[4,3,Math.sqrt(8/3)],[6,4,Math.SQRT2],[12,5,Math.sqrt(2-2/Math.sqrt(5))]]){ const r=f({n,R:lcg(n)}); if(!r.nb.every(k=>k===deg)||Math.abs(r.min-edge)>.01) throw Error(n+' charges did not form the solid: edge '+r.min.toFixed(4)); out.push(n+' → '+(n===4?'tetrahedron':n===6?'octahedron':'icosahedron')); }
    const c8=f({n:8,R:lcg(8)}); if(Math.abs(c8.min-2/Math.sqrt(3))<.01&&c8.nb.every(k=>k===3)) throw Error('8 charges made a cube');
    const ctrl=f({n:12,R:lcg(12),repel:false}); if(ctrl.nb.every(k=>k===5)) throw Error('control: still points formed an icosahedron');
    return 'the Thomson solids: charges scattered on a sphere, each only pushing the others away, settle by themselves into '+out.join(', ')+' (every charge with the right number of nearest neighbours, edges matching Euclid’s XIII.18 to 1%); 8 charges do not make a cube but a twisted square antiprism (min distance '+c8.min.toFixed(3)+', the cube’s is 1.155), and the same 12 points with the pushing off stay shapeless (control)'; }
  const CHECKS=[['1','checkI1'],['2','checkMeno'],['3','checkI47'],['4','checkGCD'],['5','checkPrimes'],['6','checkGolden'],['7','checkFive'],['8','checkTimaeus'],['9','checkTriangles'],['10','checkXIII18'],['11','checkDual'],['12','checkLine'],['13','checkScale']];
  const API={PI,TAU,PHI,lcg,gcd,circlesMeet,checkI1,checkMeno,triples,checkI47,steps,checkGCD,smallestFactor,checkPrimes,pentagon,checkGolden,regular,checkFive,checkTimaeus,checkTriangles,edges,solids,edgeOf,checkXIII18,hullFaces,checkDual,checkLine,checkScale,thomson,checkThomson,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const th=checkThomson();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+th+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


// GLASS_LIB: fourteen stained-glass subjects and the fifteenth (the Vicsek flock: alignment out of noise, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const GLASS_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gauss=R=>{ let u=0; while(!u) u=R(); return Math.sqrt(-2*Math.log(u))*Math.cos(TAU*R()); };
  // 1 the Kalman filter
  function kalman(T,R,q=.01,r=1){ // constant-velocity target, position measured with noise variance r; returns empirical mean square position error after settling, and the filter's own steady prediction
    let x=[0,1], P=[[10,0],[0,10]], truth=[0,1], se=0, n=0, raw=0;
    for(let t=0;t<T;t++){ truth=[truth[0]+truth[1],truth[1]+Math.sqrt(q)*gauss(R)]; const z=truth[0]+Math.sqrt(r)*gauss(R);
      x=[x[0]+x[1],x[1]]; P=[[P[0][0]+P[0][1]+P[1][0]+P[1][1],P[0][1]+P[1][1]],[P[1][0]+P[1][1],P[1][1]+q]];
      const S=P[0][0]+r, K=[P[0][0]/S,P[1][0]/S], y=z-x[0]; x=[x[0]+K[0]*y,x[1]+K[1]*y]; P=[[(1-K[0])*P[0][0],(1-K[0])*P[0][1]],[P[1][0]-K[1]*P[0][0],P[1][1]-K[1]*P[0][1]]];
      if(t>200){ se+=(x[0]-truth[0])**2; raw+=(z-truth[0])**2; n++; } } return {mse:se/n,pred:P[0][0],raw:raw/n}; }
  function checkKalman(f=kalman){ const r=f(40000,lcg(1)); if(Math.abs(r.mse/r.pred-1)>.08) throw Error('measured error '+r.mse.toFixed(4)+' vs the filter’s own estimate '+r.pred.toFixed(4)); if(!(r.mse<r.raw*.6)) throw Error('the filter is no better than the raw readings');
    return 'tracking a drifting target from noisy readings (noise variance 1): the Kalman filter’s actual squared error '+r.mse.toFixed(3)+' matches its own prediction '+r.pred.toFixed(3)+' within 8%, against '+r.raw.toFixed(3)+' for the raw readings (Kalman, 1960)'; }
  // 2 the perceptron
  function perceptron(X,Y,maxEpochs=1000){ let w=[0,0,0], updates=0; for(let ep=0;ep<maxEpochs;ep++){ let errs=0; for(let i=0;i<X.length;i++){ const [a,b]=X[i], s=w[0]*a+w[1]*b+w[2]; if(Y[i]*s<=0){ w=[w[0]+Y[i]*a,w[1]+Y[i]*b,w[2]+Y[i]]; updates++; errs++; } } if(!errs) return {w,updates,converged:true}; } return {w,updates,converged:false}; }
  function checkPerceptron(f=perceptron){ const R=lcg(2), X=[], Y=[], u=[.6,-.8], c=.5; while(X.length<200){ const p=[R()*2-1,R()*2-1], m=(u[0]*p[0]+u[1]*p[1]+c); if(Math.abs(m)<.1) continue; X.push(p); Y.push(m>0?1:-1); }
    const Rr=Math.max(...X.map(([a,b])=>Math.hypot(a,b,1))), gamma=Math.min(...X.map(([a,b],i)=>Y[i]*(u[0]*a+u[1]*b+c)))/Math.hypot(u[0],u[1],c), bound=(Rr/gamma)**2; const r=f(X,Y);
    if(!r.converged) throw Error('did not converge on separable points'); if(r.updates>bound) throw Error('took '+r.updates+' updates, Novikoff allows '+bound.toFixed(0)); for(let i=0;i<X.length;i++) if(Y[i]*(r.w[0]*X[i][0]+r.w[1]*X[i][1]+r.w[2])<=0) throw Error('a point is still on the wrong side');
    const xor=f([[0,0],[1,1],[0,1],[1,0]],[-1,-1,1,1],500); if(xor.converged) throw Error('control: the perceptron learned XOR');
    return 'the perceptron learns a straight line through 200 separable points in '+r.updates+' corrections, inside Novikoff’s bound of '+bound.toFixed(0)+'; on XOR (control), which no straight line separates, it never settles (Rosenblatt 1958; Minsky and Papert 1969)'; }
  // 3 k-means
  function kmeans(P,k,R,iters=50){ let C=[...Array(k)].map(()=>P[(R()*P.length)|0].slice()), lab=new Int32Array(P.length), hist=[];
    for(let it=0;it<iters;it++){ let J=0; P.forEach((p,i)=>{ let b=0,bd=Infinity; C.forEach((c,j)=>{ const d=(p[0]-c[0])**2+(p[1]-c[1])**2; if(d<bd){ bd=d; b=j; } }); lab[i]=b; J+=bd; }); hist.push(J);
      C=C.map((c,j)=>{ const m=P.filter((_,i)=>lab[i]===j); return m.length?[m.reduce((s,p)=>s+p[0],0)/m.length,m.reduce((s,p)=>s+p[1],0)/m.length]:c; }); } return {C,lab,hist}; }
  function checkKmeans(f=kmeans){ const R=lcg(3), centres=[[-2,-2],[2,-2],[-2,2],[2,2]], P=[], T=[]; centres.forEach((c,j)=>{ for(let i=0;i<100;i++){ P.push([c[0]+gauss(R)*.4,c[1]+gauss(R)*.4]); T.push(j); } });
    let best=null; for(let s=0;s<5;s++){ const r=f(P,4,lcg(30+s)); for(let i=1;i<r.hist.length;i++) if(r.hist[i]>r.hist[i-1]+1e-9) throw Error('the spread went up between rounds'); if(!best||r.hist.at(-1)<best.hist.at(-1)) best=r; }
    const map=new Map(); let agree=0; for(let i=0;i<P.length;i++){ const key=best.lab[i]; if(!map.has(key)) map.set(key,new Array(4).fill(0)); map.get(key)[T[i]]++; } for(const v of map.values()) agree+=Math.max(...v);
    if(agree<396) throw Error('only '+agree+' of 400 points in the right group');
    return 'k-means on 400 points from 4 hidden groups: every round the total spread can only fall (it did, '+best.hist[0].toFixed(0)+' → '+best.hist.at(-1).toFixed(0)+'), and the best of 5 starts puts '+agree+' of 400 points with their true group (Lloyd 1957)'; }
  // 4 PageRank
  function pagerank(adj,d=.85,iters=200){ const n=adj.length; let r=new Float64Array(n).fill(1/n); for(let it=0;it<iters;it++){ const nr=new Float64Array(n).fill((1-d)/n); for(let i=0;i<n;i++){ const out=adj[i]; if(!out.length){ for(let j=0;j<n;j++) nr[j]+=d*r[i]/n; } else for(const j of out) nr[j]+=d*r[i]/out.length; } r=nr; } return r; }
  function solve(A,b){ const n=b.length, M=A.map((r,i)=>[...r,b[i]]); for(let c=0;c<n;c++){ let p=c; for(let r=c+1;r<n;r++) if(Math.abs(M[r][c])>Math.abs(M[p][c])) p=r; [M[c],M[p]]=[M[p],M[c]]; for(let r=0;r<n;r++){ if(r===c) continue; const f=M[r][c]/M[c][c]; for(let k=c;k<=n;k++) M[r][k]-=f*M[c][k]; } } return M.map((r,i)=>r[n]/r[i]); }
  function checkPagerank(f=pagerank){ const R=lcg(4), n=40, adj=[...Array(n)].map((_,i)=>{ const o=new Set(); const k=i%9===0?0:1+((R()*4)|0); while(o.size<k){ const j=(R()*n)|0; if(j!==i) o.add(j); } return [...o]; });
    const r=f(adj), s=r.reduce((a,b)=>a+b,0); if(Math.abs(s-1)>1e-12) throw Error('ranks sum to '+s);
    const d=.85, A=[...Array(n)].map((_,i)=>new Array(n).fill(0)); for(let i=0;i<n;i++){ for(let j=0;j<n;j++) A[j][i]+=adj[i].length?0:-d/n; for(const j of adj[i]) A[j][i]-=d/adj[i].length; } for(let i=0;i<n;i++) A[i][i]+=1; const x=solve(A,new Array(n).fill((1-d)/n));
    let err=0; for(let i=0;i<n;i++) err=Math.max(err,Math.abs(x[i]-r[i])); if(err>1e-10) throw Error('power iteration and the linear solve differ by '+err);
    const top=[...r.keys()].sort((a,b)=>r[b]-r[a])[0];
    return 'PageRank on a 40-page web (some pages linking nowhere): a random surfer who follows links 85% of the time ends up spread so that the ranks add to exactly 1, and 200 rounds of following agree with solving the linear equations directly to '+err.toExponential(0)+'; page '+top+' wins with '+(r[top]*100).toFixed(1)+'% (Brin and Page, 1998)'; }
  // 5 the Wallis product
  function wallis(n){ let p=1; for(let k=1;k<=n;k++){ const a=4*k*k; p*=a/(a-1); } return p; }
  function checkWallis(f=wallis){ for(const n of [10,1000,100000]){ const p=f(n), err=PI/2-p, pred=PI/(8*n); if(!(err>0)) throw Error('product overshot π/2'); if(Math.abs(err/pred-1)>.1) throw Error('n = '+n+': gap '+err+', expected about π/(8n) = '+pred); }
    return 'Wallis (1656): (2·2)/(1·3) · (4·4)/(3·5) · (6·6)/(5·7) · … creeps up to π/2: after 100,000 factors it gives '+(2*f(100000)).toFixed(9)+' for π, short by about π/(8n) each time, as predicted'; }
  // 6 Bell numbers
  function bellTriangle(n){ const B=[1]; let row=[1]; for(let i=1;i<=n;i++){ const nr=[row[row.length-1]]; for(const v of row) nr.push(nr[nr.length-1]+v); B.push(nr[0]); row=nr; } return B; }
  function setPartitions(n){ let c=0; const a=new Int32Array(n); (function go(i,m){ if(i===n){ c++; return; } for(let b=0;b<=m;b++){ a[i]=b; go(i+1,Math.max(m,b+1)); } })(0,0); return c; }
  function checkBell(f=bellTriangle){ const B=f(12); for(let n=0;n<=10;n++){ const b=n?setPartitions(n):1; if(B[n]!==b) throw Error('B('+n+') = '+B[n]+' by the triangle, '+b+' by listing every split'); }
    if(B[12]!==4213597) throw Error('B(12) = '+B[12]);
    return 'the ways to split n people into groups: 1, 1, 2, 5, 15, 52, 203, 877, 4,140, 21,147, 115,975 for n = 0…10, the same from Peirce’s triangle and from listing every split; 12 people can be grouped '+B[12].toLocaleString('en')+' ways'; }
  // 7 de Bruijn sequences
  function deBruijn(n){ const a=new Array(2*n).fill(0), out=[]; (function db(t,p){ if(t>n){ if(n%p===0) for(let j=1;j<=p;j++) out.push(a[j]); } else { a[t]=a[t-p]; db(t+1,p); for(let j=a[t-p]+1;j<2;j++){ a[t]=j; db(t+1,t); } } })(1,1); return out; }
  const isDB=(s,n)=>{ const L=s.length; if(L!==1<<n) return false; const seen=new Uint8Array(L); for(let i=0;i<L;i++){ let v=0; for(let k=0;k<n;k++) v=v*2+s[(i+k)%L]; if(seen[v]) return false; seen[v]=1; } return true; };
  function checkDeBruijn(f=deBruijn){ for(let n=1;n<=14;n++) if(!isDB(f(n),n)) throw Error('n = '+n+': not every '+n+'-bit word appears exactly once');
    for(const n of [3,4]){ const L=1<<n; let c=0; for(let m=0;m<(1<<L);m++){ const s=[...Array(L)].map((_,i)=>(m>>i)&1); if(isDB(s,n)) c++; } const want=(2**(2**(n-1)-n))*L; if(c!==want) throw Error('n = '+n+': '+c+' strings, theory '+want); }
    return 'a ring of 2ⁿ bits in which every n-bit word appears exactly once, built from Lyndon words, checked for n = 1…14 (16,384 bits holding every 14-bit word); counting by brute force there are exactly 2^(2^(n−1)−n) different rings for n = 3 and 4, as de Bruijn (1946) proved'; }
  // 8 Stirling's formula
  function logFact(n){ let s=0; for(let k=2;k<=n;k++) s+=Math.log(k); return s; }
  function checkStirling(f=logFact){ for(const n of [10,50,170]){ const st=.5*Math.log(TAU*n)+n*Math.log(n)-n, rel=Math.exp(f(n)-st)-1, pred=1/(12*n); if(Math.abs(rel/pred-1)>.02) throw Error('n = '+n+': n!/Stirling − 1 = '+rel+', expected ≈ 1/(12n)'); }
    const r10=Math.exp(logFact(10)-(.5*Math.log(TAU*10)+10*Math.log(10)-10));
    return 'n! ≈ √(2πn)(n/e)ⁿ: for 10! the formula is off by '+((r10-1)*100).toFixed(2)+'%, and at n = 10, 50 and 170 the shortfall is 1/(12n) to within 2% (de Moivre and Stirling, 1730)'; }
  // 9 integer partitions
  function partitionsEuler(N){ const p=new Array(N+1).fill(0); p[0]=1; for(let n=1;n<=N;n++){ let s=0; for(let k=1;;k++){ const g1=k*(3*k-1)/2, g2=k*(3*k+1)/2; if(g1>n) break; const sg=k%2?1:-1; s+=sg*p[n-g1]; if(g2<=n) s+=sg*p[n-g2]; } p[n]=s; } return p; }
  function checkPartitions(f=partitionsEuler){ const p=f(100), q=new Array(101).fill(0); q[0]=1; for(let part=1;part<=100;part++) for(let n=part;n<=100;n++) q[n]+=q[n-part];
    for(let n=0;n<=100;n++) if(p[n]!==q[n]) throw Error('p('+n+'): pentagonal '+p[n]+', direct '+q[n]); if(p[100]!==190569292) throw Error('p(100) = '+p[100]);
    for(let k=0;5*k+4<=100;k++) if(p[5*k+4]%5) throw Error('Ramanujan fails at '+(5*k+4));
    return 'the ways to write n as a sum of whole numbers: p(100) = 190,569,292, the same from Euler’s pentagonal recurrence and from direct counting for every n ≤ 100; and p(4), p(9), p(14) … p(99) are all multiples of 5, as Ramanujan noticed (1919)'; }
  // 10 the travelling salesman
  const tourLen=(P,t)=>{ let s=0; for(let i=0;i<t.length;i++){ const a=P[t[i]], b=P[t[(i+1)%t.length]]; s+=Math.hypot(a[0]-b[0],a[1]-b[1]); } return s; };
  function bruteTSP(P){ const n=P.length, rest=[...Array(n-1).keys()].map(i=>i+1); let best=Infinity, bt=null; (function go(arr,k){ if(k===arr.length){ if(arr[0]>arr[arr.length-1]) return; const t=[0,...arr], L=tourLen(P,t); if(L<best){ best=L; bt=t; } return; } for(let i=k;i<arr.length;i++){ [arr[k],arr[i]]=[arr[i],arr[k]]; go(arr,k+1); [arr[k],arr[i]]=[arr[i],arr[k]]; } })(rest,0); return {len:best,tour:bt}; }
  function twoOpt(P,t){ t=t.slice(); let improved=true; while(improved){ improved=false; for(let i=1;i<t.length-1;i++) for(let j=i+1;j<t.length;j++){ const a=P[t[i-1]], b=P[t[i]], c=P[t[j]], d=P[t[(j+1)%t.length]]; const dd=Math.hypot(a[0]-c[0],a[1]-c[1])+Math.hypot(b[0]-d[0],b[1]-d[1])-Math.hypot(a[0]-b[0],a[1]-b[1])-Math.hypot(c[0]-d[0],c[1]-d[1]); if(dd<-1e-12){ t.splice(i,j-i+1,...t.slice(i,j+1).reverse()); improved=true; } } } return t; }
  function checkTSP(f=bruteTSP){ const R=lcg(10); let hit=0, worst=1; for(let k=0;k<6;k++){ const P=[...Array(9)].map(()=>[R(),R()]), opt=f(P); let best=Infinity; for(let s=0;s<20;s++){ const t=[0,...[...Array(8).keys()].map(i=>i+1).sort(()=>R()-.5)]; best=Math.min(best,tourLen(P,twoOpt(P,t))); } if(best<opt.len-1e-9) throw Error('2-opt beat the brute-force optimum'); worst=Math.max(worst,best/opt.len); if(best<opt.len+1e-9) hit++; }
    return 'nine cities, all 20,160 round trips tried: 2-opt (keep uncrossing any two roads that cross) with 20 random starts found the true best tour in '+hit+' of 6 maps'+(worst>1+1e-9?' and was never more than '+((worst-1)*100).toFixed(1)+'% longer':'')+'; no shortcut ever beat the brute-force best'; }
  // 11 gradient descent in Jacobi space
  function gd(l1,l2,steps,eta){ let x=[1,1], hist=[]; for(let s=0;s<steps;s++){ x=[x[0]-eta*l1*x[0],x[1]-eta*l2*x[1]]; hist.push(Math.hypot(x[0],x[1])); } return hist; }
  function checkGD(f=gd){ const th=PI/6, A=[[3*Math.cos(th)**2+.3*Math.sin(th)**2,(3-.3)*Math.cos(th)*Math.sin(th)],[(3-.3)*Math.cos(th)*Math.sin(th),3*Math.sin(th)**2+.3*Math.cos(th)**2]];
    const tr=A[0][0]+A[1][1], det=A[0][0]*A[1][1]-A[0][1]**2, l1=(tr+Math.sqrt(tr*tr-4*det))/2, l2=(tr-Math.sqrt(tr*tr-4*det))/2; if(Math.abs(l1-3)>1e-12||Math.abs(l2-.3)>1e-12) throw Error('Jacobi axes wrong: '+l1+', '+l2);
    const kappa=l1/l2, eta=2/(l1+l2), h=f(l1,l2,60,eta), rate=Math.pow(h[59]/h[19],1/40), want=(kappa-1)/(kappa+1); if(Math.abs(rate-want)>1e-6) throw Error('shrinks by '+rate+' per step, theory (κ − 1)/(κ + 1) = '+want);
    const bad=f(l1,l2,40,2.2/l1); if(!(bad[39]>bad[0])) throw Error('control: a step past 2/λ_max should blow up');
    return 'rolling downhill on a tilted bowl: in its own principal axes (Jacobi space) the bowl has curvatures 3 and 0.3, and with the best step 2/(λ₁ + λ₂) the distance to the bottom shrinks by exactly (κ − 1)/(κ + 1) = '+want.toFixed(6)+' per step; a step past 2/λ_max (control) blows up'; }
  // 12 the Kelly criterion
  const kellyGrowth=(f,p,b)=>p*Math.log(1+b*f)+(1-p)*Math.log(1-f);
  function checkKelly(g=kellyGrowth){ const p=.6, b=1, fstar=p-(1-p)/b; let best=0, bf=0; for(let f=0;f<.99;f+=.0005){ const v=g(f,p,b); if(v>best){ best=v; bf=f; } } if(Math.abs(bf-fstar)>.001) throw Error('best fraction '+bf+', Kelly says '+fstar);
    const R=lcg(12), run=f=>{ let w=0; for(let i=0;i<20000;i++) w+=R()<p?Math.log(1+b*f):Math.log(1-f); return w/20000; }; const k=run(fstar), half=run(fstar/2), dbl=g(2*fstar,p,b);
    if(!(k>half&&half>0)) throw Error('simulation: Kelly '+k+', half '+half); if(!(dbl<0)) throw Error('double-Kelly should shrink the pot on average: '+dbl);
    return 'a 60% coin at even money: betting the fraction p − q/b = 20% of your pot each time grows it fastest ('+(Math.exp(best)*100-100).toFixed(2)+'% a bet on average); 20,000 simulated bets agree that half-Kelly grows slower, and betting double (40%) shrinks the pot on average ('+(dbl*100).toFixed(2)+'% a bet in the log) even though every bet is in your favour (Kelly, 1956)'; }
  // 13 the 3-SAT phase transition
  function dpll(cl,n){ const asg=new Int8Array(n+1); const go=()=>{ let changed=true; const trail=[]; while(changed){ changed=false; for(const c of cl){ let sat=false, un=0, last=0; for(const l of c){ const v=asg[Math.abs(l)]; if(!v){ un++; last=l; } else if((v>0)===(l>0)){ sat=true; break; } } if(sat) continue; if(!un){ for(const v of trail) asg[v]=0; return false; } if(un===1){ asg[Math.abs(last)]=last>0?1:-1; trail.push(Math.abs(last)); changed=true; } } }
      let v=0; for(let i=1;i<=n;i++) if(!asg[i]){ v=i; break; } if(!v) return true; for(const s of [1,-1]){ asg[v]=s; if(go()) return true; asg[v]=0; } for(const u of trail) asg[u]=0; return false; };
    return go()?Array.from(asg):null; }
  function rand3(n,m,R){ return [...Array(m)].map(()=>{ const vs=new Set(); while(vs.size<3) vs.add(1+((R()*n)|0)); return [...vs].map(v=>R()<.5?v:-v); }); }
  function checkSAT(f=dpll){ const R=lcg(13), n=20, frac=[]; for(const ratio of [3,4.26,6]){ let s=0; for(let t=0;t<40;t++){ const cl=rand3(n,Math.round(ratio*n),R), a=f(cl,n); if(a){ for(const c of cl) if(!c.some(l=>(a[Math.abs(l)]>0)===(l>0))) throw Error('the solver’s answer breaks a clause'); s++; } } frac.push(s/40); }
    if(!(frac[0]>.9&&frac[2]<.1)) throw Error('no transition: '+frac.join(', '));
    return 'random puzzles of 20 yes/no switches and 3-switch rules: with 3 rules per switch '+(frac[0]*100).toFixed(0)+'% can be satisfied, at 4.26 '+(frac[1]*100).toFixed(0)+'%, at 6 only '+(frac[2]*100).toFixed(0)+'%; every answer the solver gives is re-checked rule by rule (the satisfiability threshold, Mitchell, Selman and Levesque 1992)'; }
  // 14 the magic hexagon
  function magicHexagon(){ // 19 cells in rows of 3,4,5,4,3; every straight line (15 of them) sums to 38
    const rows=[[0,1,2],[3,4,5,6],[7,8,9,10,11],[12,13,14,15],[16,17,18]]; const cube=[]; rows.forEach((r,ri)=>r.forEach((c,ci)=>{ const q=ri<=2?ci-ri:ci-2, rr=ri-2; cube[c]=[q,rr]; }));
    const lines=[]; for(const dir of [[1,0],[0,1],[-1,1]]){ const groups=new Map(); cube.forEach(([q,r],c)=>{ const key=dir[0]===1&&dir[1]===0?r:dir[0]===0?q:q+r; if(!groups.has(key)) groups.set(key,[]); groups.get(key).push(c); }); for(const g of groups.values()) lines.push(g); }
    const order=[0,1,2,6,11,15,18,17,16,12,7,3,4,5,10,14,13,8,9]; const val=new Int32Array(19).fill(0), used=new Uint8Array(20); const sols=[];
    const lineOf=lines.map(l=>l.slice()); const ok=()=>{ for(const l of lineOf){ let s=0, full=true; for(const c of l){ if(!val[c]) full=false; s+=val[c]; } if(full?s!==38:s>=38+(l.some(c=>!val[c])?0:1)) return false; } return true; };
    (function go(k){ if(k===19){ sols.push(Array.from(val)); return; } const c=order[k]; for(let v=1;v<=19;v++){ if(used[v]) continue; val[c]=v; used[v]=1; if(ok()) go(k+1); val[c]=0; used[v]=0; } })(0);
    return {sols,lines}; }
  function checkHexagon(f=magicHexagon){ const {sols,lines}=f(); if(lines.length!==15) throw Error(lines.length+' lines'); if(sols.length!==12) throw Error(sols.length+' solutions, expected 12 (one hexagon, its 6 turns and 6 mirror images)');
    for(const s of sols) for(const l of lines) if(l.reduce((a,c)=>a+s[c],0)!==38) throw Error('a line does not sum to 38');
    return 'place 1 to 19 in a hexagon of 19 cells so every one of the 15 straight lines adds to 38: a complete search finds 12 arrangements, which are one single hexagon turned and flipped (Clifford Adams, 1957 after 47 years); no other size of magic hexagon exists'; }
  // ============ the fifteenth: the Vicsek flock (Vicsek et al. 1995) ============
  function vicsek({N=300,L=10,r=1,v=.05,eta=.3,steps=600,R}){ const B=[...Array(N)].map(()=>({x:R()*L,y:R()*L,a:R()*TAU})); const order=()=>{ let sx=0,sy=0; for(const b of B){ sx+=Math.cos(b.a); sy+=Math.sin(b.a); } return Math.hypot(sx,sy)/N; };
    const before=order(), cell=Math.ceil(L/r);
    function step(){ const grid=new Map(); B.forEach((b,i)=>{ const k=((b.x/r)|0)+','+((b.y/r)|0); if(!grid.has(k)) grid.set(k,[]); grid.get(k).push(i); }); const na=B.map(b=>{ let sx=0,sy=0; const cx=(b.x/r)|0, cy=(b.y/r)|0; for(let dx=-1;dx<=1;dx++) for(let dy=-1;dy<=1;dy++){ const k=(((cx+dx)%cell+cell)%cell)+','+(((cy+dy)%cell+cell)%cell); const list=grid.get(k); if(!list) continue; for(const j of list){ const o=B[j]; let ddx=Math.abs(o.x-b.x), ddy=Math.abs(o.y-b.y); ddx=Math.min(ddx,L-ddx); ddy=Math.min(ddy,L-ddy); if(ddx*ddx+ddy*ddy<=r*r){ sx+=Math.cos(o.a); sy+=Math.sin(o.a); } } } return Math.atan2(sy,sx)+eta*(R()-.5)*TAU; });
      B.forEach((b,i)=>{ b.a=na[i]; b.x=((b.x+v*Math.cos(b.a))%L+L)%L; b.y=((b.y+v*Math.sin(b.a))%L+L)%L; }); }
    for(let s=0;s<steps;s++) step(); return {B,step,order,before,after:order(),L}; }
  function checkVicsek(f=vicsek){ const on=f({R:lcg(41)}), off=f({R:lcg(41),eta:1});
    if(!(on.after>.8)) throw Error('birds that copy their neighbours reached only order '+on.after.toFixed(2)); if(!(off.after<.25)) throw Error('control: birds that ignore their neighbours (pure noise) lined up anyway ('+off.after.toFixed(2)+')');
    return 'the Vicsek flock: 300 birds, each flying at the average heading of birds within one length plus a random wobble; alignment climbs from '+on.before.toFixed(2)+' to '+on.after.toFixed(2)+' (1 = all one way); with the wobble turned to full (control) it stays at '+off.after.toFixed(2); }
  const CHECKS=[['1','checkKalman'],['2','checkPerceptron'],['3','checkKmeans'],['4','checkPagerank'],['5','checkWallis'],['6','checkBell'],['7','checkDeBruijn'],['8','checkStirling'],['9','checkPartitions'],['10','checkTSP'],['11','checkGD'],['12','checkKelly'],['13','checkSAT'],['14','checkHexagon']];
  const API={PI,TAU,lcg,gauss,kalman,checkKalman,perceptron,checkPerceptron,kmeans,checkKmeans,pagerank,solve,checkPagerank,wallis,checkWallis,bellTriangle,setPartitions,checkBell,deBruijn,isDB,checkDeBruijn,logFact,checkStirling,partitionsEuler,checkPartitions,tourLen,bruteTSP,twoOpt,checkTSP,gd,checkGD,kellyGrowth,checkKelly,dpll,rand3,checkSAT,magicHexagon,checkHexagon,vicsek,checkVicsek,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const vk=checkVicsek();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+vk+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


// HILBERT_LIB: thirteen pages on David Hilbert's mathematics and problems, and the fourteenth (the Entscheidung swarm: ants deciding between two bridges, all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const HILBERT_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // 1 the Hilbert curve: index → cell
  function d2xy(order,d){ let x=0,y=0; for(let s=1;s<(1<<order);s*=2){ const rx=1&(d>>1), ry=1&(d^rx); if(ry===0){ if(rx===1){ x=s-1-x; y=s-1-y; } [x,y]=[y,x]; } x+=s*rx; y+=s*ry; d>>=2; } return [x,y]; }
  function checkCurve(f=d2xy){ const o=7, n=1<<o, N=n*n, seen=new Uint8Array(N); let prev=null; for(let d=0;d<N;d++){ const [x,y]=f(o,d); if(x<0||y<0||x>=n||y>=n) throw Error('index '+d+' left the square'); const k=y*n+x; if(seen[k]) throw Error('cell visited twice'); seen[k]=1; if(prev&&Math.abs(prev[0]-x)+Math.abs(prev[1]-y)!==1) throw Error('step '+d+' jumps'); prev=[x,y]; }
    const W=256; let hw=0, sw=0; for(let s=0;s+W<=N;s+=W){ let a=1e9,b=-1e9,c=1e9,e=-1e9, A=1e9,B=-1e9,C=1e9,E=-1e9; for(let d=s;d<s+W;d++){ const [x,y]=f(o,d); a=Math.min(a,x); b=Math.max(b,x); c=Math.min(c,y); e=Math.max(e,y); const ry=(d/n)|0, rx=ry%2?n-1-d%n:d%n; A=Math.min(A,rx); B=Math.max(B,rx); C=Math.min(C,ry); E=Math.max(E,ry); } hw=Math.max(hw,Math.hypot(b-a,e-c)); sw=Math.max(sw,Math.hypot(B-A,E-C)); }
    if(!(hw<sw/2)) throw Error('Hilbert windows not tighter than the snake');
    return 'Hilbert’s curve (1891) on a 128 × 128 grid visits all 16,384 cells once, every step to a touching cell; any 256 consecutive steps stay within a patch '+hw.toFixed(1)+' cells across, while a back-and-forth snake spreads '+sw.toFixed(1)+' across: why databases and image formats use it to keep neighbours near'; }
  // 2 the Hilbert matrix
  const bc=(n,k)=>{ if(k<0||k>n) return 0n; let r=1n; for(let i=1;i<=k;i++) r=r*BigInt(n-k+i)/BigInt(i); return r; };
  function hilbertInverse(n){ const M=[]; for(let i=1;i<=n;i++){ const row=[]; for(let j=1;j<=n;j++){ const s=((i+j)%2?-1n:1n)*BigInt(i+j-1)*bc(n+i-1,n-j)*bc(n+j-1,n-i)*bc(i+j-2,i-1)**2n; row.push(s); } M.push(row); } return M; }
  function checkMatrix(f=hilbertInverse){ const n=8, Inv=f(n); let L=1n; const g=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; }; for(let k=1;k<=2*n;k++) L=L/g(L,BigInt(k))*BigInt(k);
    for(let i=1;i<=n;i++) for(let j=1;j<=n;j++){ let num=0n; for(let k=1;k<=n;k++) num+=Inv[k-1][j-1]*(L/BigInt(i+k-1)); if(num!==(i===j?L:0n)) throw Error('H · H⁻¹ is not the identity at '+i+','+j); }
    const m=12, H=[...Array(m)].map((_,i)=>[...Array(m)].map((_,j)=>1/(i+j+1))), x=new Array(m).fill(1), b=H.map(r=>r.reduce((s,v,j)=>s+v*x[j],0)); const A=H.map((r,i)=>[...r,b[i]]); for(let c=0;c<m;c++){ let p=c; for(let r=c+1;r<m;r++) if(Math.abs(A[r][c])>Math.abs(A[p][c])) p=r; [A[c],A[p]]=[A[p],A[c]]; for(let r=0;r<m;r++){ if(r===c) continue; const k=A[r][c]/A[c][c]; for(let q=c;q<=m;q++) A[r][q]-=k*A[c][q]; } } const sol=A.map((r,i)=>r[m]/r[i]); const err=Math.max(...sol.map(v=>Math.abs(v-1)));
    if(err<1e-4) throw Error('expected floating point to struggle on the 12 × 12 Hilbert matrix, error only '+err);
    return 'the Hilbert matrix 1/(i + j − 1) (1894): its 8 × 8 inverse has whole-number entries (the largest is '+Inv.flat().reduce((a,v)=>v<0n?(-v>a?-v:a):(v>a?v:a),0n).toLocaleString('en')+') and multiplying back gives the identity exactly in big integers; yet solving a 12 × 12 system in ordinary floating point misses the true answer by '+err.toExponential(1)+', because the matrix is nearly singular'; }
  // 3 Hilbert space: Legendre polynomials by Gram–Schmidt
  function gaussLegendre(n){ const x=[], w=[]; for(let i=1;i<=n;i++){ let z=Math.cos(PI*(i-.25)/(n+.5)), pp=0; for(let it=0;it<100;it++){ let p1=1,p2=0; for(let j=1;j<=n;j++){ const p3=p2; p2=p1; p1=((2*j-1)*z*p2-(j-1)*p3)/j; } pp=n*(z*p1-p2)/(z*z-1); const z1=z; z=z1-p1/pp; if(Math.abs(z-z1)<1e-15) break; } x.push(z); w.push(2/((1-z*z)*pp*pp)); } return {x,w}; }
  function gramSchmidt(deg){ const Q=gaussLegendre(40), ip=(a,b)=>Q.x.reduce((s,x,i)=>s+Q.w[i]*a(x)*b(x),0); const basis=[]; for(let k=0;k<=deg;k++){ let coef=new Array(deg+1).fill(0); coef[k]=1; const ev=c=>x=>c.reduce((s,v,i)=>s+v*x**i,0);
      for(const e of basis){ const p=ip(ev(coef),ev(e)); coef=coef.map((v,i)=>v-p*e[i]); } const nr=Math.sqrt(ip(ev(coef),ev(coef))); coef=coef.map(v=>v/nr); basis.push(coef); } return {basis,ip,ev:c=>x=>c.reduce((s,v,i)=>s+v*x**i,0)}; }
  function checkLegendre(f=gramSchmidt){ const G=f(6); for(let i=0;i<=6;i++) for(let j=0;j<=6;j++){ const v=G.ip(G.ev(G.basis[i]),G.ev(G.basis[j])); if(Math.abs(v-(i===j?1:0))>1e-10) throw Error('not orthonormal at '+i+','+j); }
    const p3=G.basis[3], want=[0,-1.5,0,2.5].map(v=>v*Math.sqrt(3.5)); for(let i=0;i<4;i++) if(Math.abs(Math.abs(p3[i])-Math.abs(want[i]))>1e-10) throw Error('degree 3 is not Legendre’s (5x³ − 3x)/2');
    const fx=x=>Math.abs(x), norm2=G.ip(fx,fx); let s=0; const out=[]; for(const e of G.basis){ const c=G.ip(fx,G.ev(e)); s+=c*c; out.push(norm2-s); } if(!(out.every((v,i)=>v>-1e-12&&(i===0||v<=out[i-1]+1e-15)))) throw Error('Bessel’s inequality failed');
    return 'in the Hilbert space of functions on [−1, 1], straightening 1, x, x², … by Gram–Schmidt gives exactly Legendre’s polynomials (degree 3: (5x³ − 3x)/2, scaled), orthonormal to 10⁻¹⁰; and |x| projected onto them loses less and less: the missing energy falls '+out.map(v=>v.toFixed(4)).slice(0,5).join(', ')+' … toward 0'; }
  // 4 the Hilbert transform
  function fft(re,im,inv=false){ const n=re.length; if(n===1) return [re.slice(),im.slice()]; const er=[],ei=[],or=[],oi=[]; for(let i=0;i<n;i+=2){ er.push(re[i]); ei.push(im[i]); or.push(re[i+1]); oi.push(im[i+1]); } const [Er,Ei]=fft(er,ei,inv), [Or,Oi]=fft(or,oi,inv), Rr=new Array(n), Ri=new Array(n); for(let k=0;k<n/2;k++){ const a=(inv?1:-1)*TAU*k/n, c=Math.cos(a), s=Math.sin(a), tr=c*Or[k]-s*Oi[k], ti=c*Oi[k]+s*Or[k]; Rr[k]=Er[k]+tr; Ri[k]=Ei[k]+ti; Rr[k+n/2]=Er[k]-tr; Ri[k+n/2]=Ei[k]-ti; } return [Rr,Ri]; }
  function hilbertT(x){ const n=x.length, [R,I]=fft(x,new Array(n).fill(0)); for(let k=0;k<n;k++){ const s=k===0||k===n/2?0:k<n/2?-1:1; const r=R[k], i=I[k]; R[k]=-s*i; I[k]=s*r; } // multiply by −i·sign(ω)
    const [a]=fft(R,I,true); return a.map(v=>v/n); }
  function checkTransform(f=hilbertT){ const n=256; for(const k of [1,5,17]){ const c=[...Array(n)].map((_,j)=>Math.cos(TAU*k*j/n)), h=f(c); const err=Math.max(...h.map((v,j)=>Math.abs(v-Math.sin(TAU*k*j/n)))); if(err>1e-10) throw Error('H[cos '+k+'t] is not sin: error '+err); }
    const x=[...Array(n)].map((_,j)=>Math.cos(TAU*3*j/n)*(1+.5*Math.cos(TAU*j/n))), hx=f(x), env=x.map((v,j)=>Math.hypot(v,hx[j])), want=[...Array(n)].map((_,j)=>1+.5*Math.cos(TAU*j/n)); const e2=Math.max(...env.map((v,j)=>Math.abs(v-want[j]))); if(e2>1e-10) throw Error('envelope wrong by '+e2);
    const hh=f(f(x)); if(Math.max(...hh.map((v,j)=>Math.abs(v+x[j])))>1e-10) throw Error('applying it twice should give −x');
    return 'the Hilbert transform shifts every tone by a quarter turn: cos becomes sin to 10⁻¹⁰ at 1, 5 and 17 cycles, doing it twice gives back −x, and pairing a signal with its transform recovers the envelope of an amplitude-modulated tone exactly (the analytic signal used in radio and seismology)'; }
  // 5 Hilbert's tenth problem: Fibonacci pairs are Diophantine
  function fibPairs(N){ const out=[]; for(let x=1;x<=N;x++) for(let y=1;y<=x;y++){ const v=x*x-x*y-y*y; if(v===1||v===-1) out.push([x,y]); } return out; }
  function checkTenth(f=fibPairs){ const P=f(2000), F=[1,1]; while(F[F.length-1]<=2000) F.push(F[F.length-1]+F[F.length-2]); const want=new Set(); for(let i=1;i<F.length;i++) if(F[i]<=2000&&F[i-1]>=1) want.add(F[i]+','+F[i-1]);
    const got=new Set(P.map(p=>p.join())); if(got.size!==want.size||[...want].some(w=>!got.has(w))) throw Error('solutions '+[...got].join(' ')+' are not the Fibonacci pairs');
    return 'Hilbert asked (problem 10, 1900) for a method to decide whether any whole-number equation has a solution; there is none (Matiyasevich, 1970), and the key step used this: x² − xy − y² = ±1 has a positive solution exactly when (x, y) are neighbouring Fibonacci numbers; searching every pair up to 2,000 finds just those '+P.length+': '+P.slice(0,6).map(p=>'('+p.join(',')+')').join(' ')+' …'; }
  // 6 Hilbert's third problem: Dehn's invariant
  function dehnRational(theta,qMax){ // is theta/π within 1e-12 of a fraction with denominator ≤ qMax?
    const r=theta/PI; for(let q=1;q<=qMax;q++){ const p=Math.round(r*q); if(Math.abs(r-p/q)<1e-12) return [p,q]; } return null; }
  function checkDehn(f=dehnRational){ if(!f(PI/2,10)) throw Error('the cube’s right angle should be a rational multiple of π'); const tet=Math.acos(1/3); if(f(tet,100000)) throw Error('arccos(1/3)/π looked rational');
    for(const th of [PI/3,2*PI/5,PI/7]) if(!f(th,100)) throw Error('a known rational angle was missed');
    return 'Hilbert’s third problem (1900): can a regular tetrahedron be cut into pieces that reassemble into a cube of equal volume? Dehn (1900) said no: the cube’s edges meet at π/2, a rational part of π, so its Dehn invariant is 0, while the tetrahedron’s dihedral angle arccos(1/3) = '+(tet*180/PI).toFixed(4)+'° is no fraction of π with denominator up to 100,000 (in fact irrational), so its invariant is not 0, and no cutting can change it'; }
  // 7 Hilbert–Pólya: the zeros of the zeta function
  function theta(t){ return t/2*Math.log(t/TAU)-t/2-PI/8+1/(48*t)+7/(5760*t**3); }
  // ζ(½ + it) by Euler–Maclaurin summation in complex arithmetic, then Z(t) = e^{iθ(t)} ζ(½ + it), which is real
  function zetaHalf(t,N=Math.max(40,Math.ceil(t/3))){ const s=[.5,t]; const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], div=(a,b)=>{ const d=b[0]*b[0]+b[1]*b[1]; return [(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d]; };
    const npow=(n,z)=>{ const l=Math.log(n), m=Math.exp(-z[0]*l), ph=-z[1]*l; return [m*Math.cos(ph),m*Math.sin(ph)]; }; // n^{-z}
    let S=[0,0]; for(let n=1;n<N;n++){ const v=npow(n,s); S[0]+=v[0]; S[1]+=v[1]; }
    const Ns=npow(N,s); const a=div(mul(Ns,[N,0]),[s[0]-1,s[1]]); S[0]+=a[0]+Ns[0]/2; S[1]+=a[1]+Ns[1]/2;
    const B=[1/6,-1/30,1/42,-1/30,5/66,-691/2730,7/6,-3617/510]; let fact=1, poly=[1,0], Npow=div(Ns,[N,0]); // N^{-s-1}
    for(let k=1;k<=B.length;k++){ fact*=(2*k-1)*(2*k); poly=mul(poly,[s[0]+2*k-2,s[1]]); const term=mul(poly,Npow); S[0]+=B[k-1]/fact*term[0]; S[1]+=B[k-1]/fact*term[1]; if(k<B.length){ poly=mul(poly,[s[0]+2*k-1,s[1]]); Npow=div(Npow,[N*N,0]); } }
    return S; }
  function Z(t){ const z=zetaHalf(t), th=theta(t); return Math.cos(th)*z[0]-Math.sin(th)*z[1]; }
  function zetaZeros(T){ const zs=[]; let a=10, fa=Z(a); for(let t=10.02;t<=T;t+=.02){ const fb=Z(t); if(fa*fb<0){ let lo=t-.02, hi=t; for(let i=0;i<60;i++){ const m=(lo+hi)/2; if(Z(lo)*Z(m)<=0) hi=m; else lo=m; } zs.push((lo+hi)/2); } fa=fb; } return zs; }
  function checkPolya(f=zetaZeros){ const z=f(400); if(Math.abs(z[0]-14.134725142)>2e-5) throw Error('first zero at '+z[0]); if(Math.abs(z[1]-21.022039639)>2e-5) throw Error('second zero at '+z[1]);
    const N=T=>theta(T)/PI+1; if(Math.abs(z.filter(v=>v<=400).length-Math.round(N(400)))>2) throw Error('counted '+z.length+' zeros below 400, the formula expects '+N(400).toFixed(1));
    const sp=[]; for(let i=1;i<z.length;i++){ const m=z[i]+z[i-1], dens=Math.log(m/2/TAU)/TAU; sp.push((z[i]-z[i-1])*dens); } const small=sp.filter(s=>s<.25).length/sp.length; if(small>.06) throw Error('spacings too often small ('+small+'): no level repulsion');
    return 'the Riemann zeta function’s zeros on the critical line, found by Euler–Maclaurin summation of ζ(½ + it): the first two at 14.13473 and 21.02204, '+z.length+' below height 400 (as the counting formula predicts), and neighbouring zeros repel: only '+(small*100).toFixed(1)+'% of normalised gaps are under 0.25 (random points: 22%), the pattern of a quantum system’s energy levels; Hilbert and Pólya guessed they are the eigenvalues of a self-adjoint operator'; }
  // 8 Hilbert's eighteenth problem: sphere packing
  function fccNeighbours(){ const P=[]; for(let x=-2;x<=2;x++) for(let y=-2;y<=2;y++) for(let z=-2;z<=2;z++) if((x+y+z)%2===0&&(x||y||z)) P.push([x,y,z]); const d=P.map(p=>Math.hypot(...p)), m=Math.min(...d); return {kiss:d.filter(v=>Math.abs(v-m)<1e-9).length, dmin:m}; }
  function checkPacking(f=fccNeighbours){ const r=f(); if(r.kiss!==12) throw Error('FCC kissing number '+r.kiss);
    const a=2, rad=r.dmin/2, fcc=4*(4/3)*PI*rad**3/a**3, sc=PI/6, bcc=PI*Math.sqrt(3)/8, hex=PI/Math.sqrt(12), sq=PI/4; if(Math.abs(fcc-PI/Math.sqrt(18))>1e-12) throw Error('FCC density '+fcc);
    const R=lcg(8); let inside=0; const T=60000; for(let i=0;i<T;i++){ const p=[R()*2,R()*2,R()*2]; let hit=false; for(const c of [[0,0,0],[1,1,0],[1,0,1],[0,1,1]]) for(let dx=-1;dx<=2&&!hit;dx++) for(let dy=-1;dy<=2&&!hit;dy++) for(let dz=-1;dz<=2&&!hit;dz++){ const q=[c[0]+2*dx,c[1]+2*dy,c[2]+2*dz]; if(Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2])<rad) hit=true; } if(hit) inside++; } if(Math.abs(inside/T-fcc)>.006) throw Error('Monte Carlo filled '+inside/T);
    return 'Hilbert’s eighteenth problem asked for the densest packing of equal spheres: the greengrocer’s stack (face-centred cubic) fills π/√18 = '+fcc.toFixed(5)+' of space (60,000 random points agree: '+(inside/T).toFixed(4)+'), beating body-centred '+bcc.toFixed(4)+' and simple cubic '+sc.toFixed(4)+', each ball touching 12 others; Kepler guessed it in 1611 and Hales proved it by computer in 1998 (formally checked 2014)'; }
  // 9 Hilbert's seventh problem: 2^√2
  function algebraicSearch(v,deg,C){ // smallest |P(v)| over integer polynomials of degree ≤ deg with |coefficients| ≤ C, not all zero
    let best=Infinity, bestP=null; const c=new Array(deg+1).fill(-C); for(;;){ if(c.some(x=>x)){ let s=0; for(let i=deg;i>=0;i--) s=s*v+c[i]; if(Math.abs(s)<best){ best=Math.abs(s); bestP=c.slice(); } } let i=0; while(i<=deg&&c[i]===C){ c[i]=-C; i++; } if(i>deg) break; c[i]++; } return {best,bestP}; }
  function checkSeventh(f=algebraicSearch){ const g=Math.pow(2,Math.SQRT2), r=f(g,4,8); if(r.best<1e-6) throw Error('2^√2 nearly solves '+r.bestP);
    const s=f(Math.SQRT2+1,2,4); if(s.best>1e-12) throw Error('control: 1 + √2 is algebraic (x² − 2x − 1) but was not found');
    return 'Hilbert’s seventh problem: is 2^√2 = '+g.toFixed(9)+' transcendental? Gelfond and Schneider proved yes (1934); as a numerical shadow, no polynomial of degree ≤ 4 with integer coefficients up to 8 (1.4 million of them) comes within 10⁻⁶ of zero at it (closest '+r.best.toExponential(2)+'), while the same search finds 1 + √2 instantly as a root of x² − 2x − 1'; }
  // 10 Hilbert's first problem: Cantor's diagonal
  function diagonal(list){ return list.map((s,i)=>s[i]==='0'?'1':'0').join(''); }
  function checkDiagonal(f=diagonal){ const R=lcg(10), n=500, L=[...Array(n)].map(()=>[...Array(n)].map(()=>R()<.5?'0':'1').join('')); const d=f(L); for(let i=0;i<n;i++) if(d===L[i]||d[i]===L[i][i]) throw Error('the diagonal string matches row '+i);
    const pairs=new Set(); for(let a=0;a<60;a++) for(let b=0;b<60;b++) pairs.add((a+b)*(a+b+1)/2+b); if(pairs.size!==3600) throw Error('pairs collided');
    return 'Hilbert’s first problem was Cantor’s continuum hypothesis; behind it, the diagonal argument: list 500 endless binary strings, flip the i-th digit of the i-th string, and the result differs from every string on the list, so the real numbers cannot be listed, unlike the fractions (pairs fit, 3,600 of 3,600 distinct); Gödel (1940) and Cohen (1963) showed the hypothesis itself can be neither proved nor refuted'; }
  // 11 the Entscheidungsproblem: busy beaver BB(2)
  function busyBeaver2(cap=100){ let best={ones:0,steps:0}; const trans=[]; for(let w=0;w<2;w++) for(const mv of [-1,1]) for(let nx=0;nx<3;nx++) trans.push([w,mv,nx]); // next 2 = halt
    let halting=0; for(let a=0;a<12;a++) for(let b=0;b<12;b++) for(let c=0;c<12;c++) for(let d=0;d<12;d++){ const T=[[trans[a],trans[b]],[trans[c],trans[d]]]; const tape=new Map(); let st=0, pos=0, steps=0;
      while(st!==2&&steps<cap){ const sym=tape.get(pos)||0, [w,mv,nx]=T[st][sym]; tape.set(pos,w); pos+=mv; st=nx; steps++; } if(st===2){ halting++; let ones=0; for(const v of tape.values()) ones+=v; if(ones>best.ones||(ones===best.ones&&steps>best.steps)) best={ones,steps}; if(steps>best.maxSteps||best.maxSteps===undefined) best.maxSteps=steps; } }
    return {...best,halting}; }
  function checkBeaver(f=busyBeaver2){ const r=f(); if(r.ones!==4) throw Error('most 1s by a halting 2-state machine '+r.ones+', known 4'); if(r.maxSteps!==6) throw Error('longest halting run '+r.maxSteps+', known 6');
    return 'Hilbert’s Entscheidungsproblem asked for a mechanical way to decide every mathematical statement; Turing (1936) showed none exists, and the busy beaver shows why: of all 20,736 two-state machines, '+r.halting.toLocaleString('en')+' halt, the champion writing 4 ones in 6 steps (Radó, 1962); the numbers then explode (BB(5) = 47,176,870 steps, settled only in 2024) and soon outrun any proof'; }
  // 12 Hilbert's inequality
  function hilbertNorm(N,iters=200){ let v=new Float64Array(N).fill(1/Math.sqrt(N)), lam=0; for(let it=0;it<iters;it++){ const w=new Float64Array(N); for(let m=0;m<N;m++){ let s=0; for(let n=0;n<N;n++) s+=v[n]/(m+n+2); w[m]=s; } lam=Math.hypot(...w); v=w.map(x=>x/lam); } return lam; }
  function checkInequality(f=hilbertNorm){ const L=[25,100,400].map(N=>f(N)); for(const l of L) if(!(l<PI)) throw Error('Σ aₘaₙ/(m + n) exceeded π Σ aₙ²: '+l); if(!(L[0]<L[1]&&L[1]<L[2])) throw Error('should climb toward π');
    return 'Hilbert’s inequality: for any numbers aₙ, Σ aₘaₙ/(m + n) ≤ π Σ aₙ², and π cannot be improved; the largest stretch of the matrix 1/(m + n) creeps up '+L.map(v=>v.toFixed(4)).join(', ')+' for sizes 25, 100, 400, always below π = 3.1416 (Hilbert’s lectures, 1906; Schur found the sharp constant)'; }
  // 13 the Hilbert cube
  function cubeDiameter(n){ let s=0; for(let k=n;k>=1;k--) s+=1/(k*k); return Math.sqrt(s); }
  function checkCube(f=cubeDiameter){ const want=PI/Math.sqrt(6); const d=f(1e6); if(Math.abs(d-want)>1e-6) throw Error('diameter '+d+' vs π/√6');
    const R=lcg(13); let worst=0; for(let t=0;t<2000;t++){ const p=[...Array(200)].map((_,k)=>R()/(k+1)), q=[...Array(200)].map((_,k)=>R()/(k+1)); worst=Math.max(worst,Math.hypot(...p.map((v,k)=>v-q[k]))); } if(worst>want) throw Error('two points further apart than the diameter');
    return 'the Hilbert cube is the box [0, 1] × [0, ½] × [0, ⅓] × … with infinitely many sides, each shorter than the last: its longest diagonal is √(1 + ¼ + ⅑ + …) = π/√6 = '+want.toFixed(6)+' (summed a million terms deep: '+d.toFixed(6)+'), so infinitely many directions fit in a finite, compact room; 2,000 random pairs of points never exceed it'; }
  // ============ the fourteenth: the Entscheidung swarm (Deneubourg double bridge, 1990) ============
  function doubleBridge({ants=4000,R,pher=true,k=20,shortLen=1,longLen=2}){ let ts=0, tl=0; const choices=[], inFlight=[]; let tick=0, i=0;
    const step=()=>{ tick++; for(let j=inFlight.length-1;j>=0;j--){ if(inFlight[j].done<=tick){ if(inFlight[j].short) ts++; else tl++; inFlight.splice(j,1); } } // pheromone laid on return
      if(i<ants){ const ps=pher?(k+ts)**2/((k+ts)**2+(k+tl)**2):.5, s=R()<ps; choices.push(s?1:0); if(s) ts+=.5; else tl+=.5; inFlight.push({short:s,done:tick+(s?shortLen:longLen)*20}); i++; } };
    for(let t=0;t<ants;t++) step(); const tail=choices.slice(-1000); return {shortShare:tail.reduce((a,b)=>a+b,0)/tail.length,choices,step,get ts(){return ts;},get tl(){return tl;}}; }
  function checkSwarm(f=doubleBridge){ let on=0, off=0; for(let s=0;s<5;s++){ on+=f({R:lcg(70+s)}).shortShare; off+=f({R:lcg(70+s),pher:false}).shortShare; } on/=5; off/=5;
    if(!(on>.8)) throw Error('scent-following ants chose the short bridge only '+(on*100).toFixed(0)+'%'); if(Math.abs(off-.5)>.04) throw Error('control: scentless ants preferred a bridge ('+(off*100).toFixed(0)+'%)');
    return 'the Entscheidung swarm: ants crossing to food by two bridges, one twice as long, each choosing by the scent left so far ((k + scent)² rule); no ant measures the bridges, yet across 5 colonies '+(on*100).toFixed(0)+'% of the last 1,000 crossings take the short one, while ants with no scent (control) split '+(off*100).toFixed(0)+'%: the decision Hilbert wanted from a machine, made by a crowd (Deneubourg et al., 1990)'; }
  const CHECKS=[['1','checkCurve'],['2','checkMatrix'],['3','checkLegendre'],['4','checkTransform'],['5','checkTenth'],['6','checkDehn'],['7','checkPolya'],['8','checkPacking'],['9','checkSeventh'],['10','checkDiagonal'],['11','checkBeaver'],['12','checkInequality'],['13','checkCube']];
  const API={PI,TAU,lcg,d2xy,checkCurve,bc,hilbertInverse,checkMatrix,gaussLegendre,gramSchmidt,checkLegendre,fft,hilbertT,checkTransform,fibPairs,checkTenth,dehnRational,checkDehn,theta,zetaHalf,Z,zetaZeros,checkPolya,fccNeighbours,checkPacking,algebraicSearch,checkSeventh,diagonal,checkDiagonal,busyBeaver2,checkBeaver,hilbertNorm,checkInequality,cubeDiameter,checkCube,doubleBridge,checkSwarm,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const sw=checkSwarm();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+sw+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


// JOSEPHSON_LIB: thirteen pages on the Josephson effect and its machinery, and the fourteenth (the vortex lattice: superconducting vortices that only push each other apart settling into a triangular crystal; all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside. Units: SI constants exact since 2019; junction dynamics in the usual dimensionless form.
const JOSEPHSON_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, e=1.602176634e-19, h=6.62607015e-34, hbar=h/TAU, kB=1.380649e-23;
  const KJ=2*e/h, PHI0=h/(2*e);
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // overdamped RSJ: dφ/dt = i(t) − sin φ  (time in units of ħ/2eIcR, voltage in IcR); RK4
  function rsj(iFn,T,dt=.01,phi=0){ let t=0, s=phi; const f=(t,p)=>iFn(t)-Math.sin(p); while(t<T){ const k1=f(t,s), k2=f(t+dt/2,s+dt/2*k1), k3=f(t+dt/2,s+dt/2*k2), k4=f(t+dt,s+dt*k3); s+=dt/6*(k1+2*k2+2*k3+k4); t+=dt; } return s; }
  function meanV(iFn,T0=200,T=600,dt=.02){ const p0=rsj(iFn,T0,dt), p1=rsj(t=>iFn(t+T0),T,dt,p0); return (p1-p0)/T; }
  // 1 the dc effect: I = Ic sin φ, energy −EJ cos φ
  function checkDC(cpr=Math.sin){ let best=-1, at=0; for(let k=0;k<=3600;k++){ const p=k/3600*TAU, I=cpr(p); if(I>best){ best=I; at=p; } } if(Math.abs(at-PI/2)>1e-3||Math.abs(best-1)>1e-9) throw Error('maximum '+best+' at '+at);
    for(let k=1;k<100;k++){ const p=k/100*TAU, d=(-(Math.cos(p+1e-6))+Math.cos(p-1e-6))/2e-6; if(Math.abs(d-cpr(p))>1e-6) throw Error('current is not the slope of the energy'); }
    const EJ=hbar*1e-6/(2*e); return 'the dc Josephson effect (1962): a supercurrent I = I_c sin φ flows with no voltage at all, set only by the phase difference φ across the barrier; it peaks at φ = π/2 and is exactly the slope of the junction energy −E_J cos φ (checked at 100 points); for I_c = 1 µA, E_J = ħI_c/2e = '+(EJ/kB).toFixed(1)+' K × k_B'; }
  // 2 the ac effect: f = 2eV/h
  function checkAC(K=KJ){ if(Math.abs(K/1e9-483597.8484169836)>1e-6) throw Error('K_J = '+K); const v=1.7, p=rsj(()=>0,0); // voltage-biased: dφ/dt = 2eV/ħ, so φ winds at v
    let ph=0, n=0, last=0; const dt=.001; for(let t=0;t<200;t+=dt){ ph+=v*dt; if(Math.floor(ph/TAU)>last){ last=Math.floor(ph/TAU); n++; } } const f=n/200, want=v/TAU; if(Math.abs(f-want)>.01) throw Error('winding rate '+f);
    const N=10/(1*70e9/K); return 'the ac Josephson effect: hold a voltage V across the junction and the supercurrent oscillates at exactly f = 2eV/h = '+(K/1e9).toFixed(4)+' GHz per volt (483.6 MHz per microvolt), using the exact 2019 values of e and h; the phase winds at the matching rate ('+f.toFixed(4)+' vs '+want.toFixed(4)+' turns per unit time); so 10 V from a 70 GHz drive needs about '+Math.round(N).toLocaleString('en')+' junctions in series, which is how the world’s volt is defined'; }
  // 3 the resistively shunted junction: V = R√(I² − Ic²)
  function checkIV(f=meanV){ let worst=0; for(const i of [1.05,1.2,1.5,2,3]){ const v=f(()=>i), want=Math.sqrt(i*i-1); worst=Math.max(worst,Math.abs(v-want)); } const v0=f(()=>.9); if(Math.abs(v0)>1e-6) throw Error('voltage below I_c: '+v0); if(worst>.01) throw Error('I–V off by '+worst);
    return 'the shunted junction: below I_c there is no voltage at all ('+Math.abs(v0).toExponential(0)+' at 0.9 I_c); above it the phase slips round and round and the average voltage follows V = R√(I² − I_c²) exactly (largest gap '+worst.toExponential(1)+' in units of I_cR, five currents from 1.05 to 3 I_c, by simulation)'; }
  // 4 Shapiro steps
  function shapiro(idc,iac=.9,W=.6){ return meanV(t=>idc+iac*Math.sin(W*t),200,700,.03); }
  function checkShapiro(f=shapiro){ const W=.6, out=[], ctr=[]; for(const n of [1,2]){ const c0=Math.sqrt((n*W)**2+1); let lo=null, hi=null; for(let i=0;i<=60;i++){ const idc=c0-.3+i*.01, v=f(idc); if(Math.abs(v-n*W)<1e-3){ if(lo===null) lo=idc; hi=idc; } } if(lo===null||hi-lo<.02) throw Error('no step at n = '+n); out.push(n+': '+(hi-lo).toFixed(3)); ctr.push((lo+hi)/2); }
    const mid=f((ctr[0]+ctr[1])/2), off=Math.abs(mid-Math.round(mid/W)*W); if(off<1e-3) throw Error('control: flat between the steps');
    return 'shine microwaves of frequency f on the junction and its voltage locks onto exact steps V = n·hf/2e (Shapiro, 1963): in simulation the average voltage sits flat at 1× and 2× the drive over current ranges '+out.join(', ')+' wide (in I_c), while halfway between the steps it slides freely (control); that flatness is why a Josephson array is the primary voltage standard'; }
  // 5 plasma oscillations in the washboard
  function plasma(i){ let p=Math.asin(i)+.02, w=0, t=0; const dt=.002, cross=[]; let prev=p-Math.asin(i); while(t<200){ const a=i-Math.sin(p); w+=a*dt; p+=w*dt; t+=dt; const d=p-Math.asin(i); if(prev<0&&d>=0) cross.push(t); prev=d; } return TAU/((cross[cross.length-1]-cross[0])/(cross.length-1)); }
  function checkPlasma(f=plasma){ const out=[]; for(const i of [0,.5,.9]){ const w=f(i), want=Math.pow(1-i*i,.25); if(Math.abs(w-want)>.01*want) throw Error('i = '+i+': ω = '+w+' vs '+want); out.push(w.toFixed(4)); }
    const C=1e-12, Ic=1e-6, wp=Math.sqrt(2*e*Ic/(hbar*C)); return 'the phase rocks in its washboard well at the plasma frequency ω_p = √(2eI_c/ħC), slowing as the bias tilts the board: ω/ω_p = (1 − (I/I_c)²)^¼, measured in simulation as '+out.join(', ')+' at I = 0, 0.5, 0.9 I_c; for I_c = 1 µA and C = 1 pF, ω_p/2π = '+(wp/TAU/1e9).toFixed(2)+' GHz'; }
  // 6 hysteresis: the underdamped junction
  function retrap(bc){ let p=0, w=0; const dt=.01, step=(i,T)=>{ for(let t=0;t<T;t+=dt){ const a=(i-Math.sin(p)-w)/bc; w+=a*dt; p+=w*dt; } };
    for(let i=0;i<=1.4;i+=.02) step(i,60); let ir=0; for(let i=1.4;i>=0;i-=.01){ let s=0; const T=bc>1?80:40; for(let t=0;t<T;t+=dt){ const a=(i-Math.sin(p)-w)/bc; w+=a*dt; p+=w*dt; s+=Math.abs(w)*dt; } if(s/T<.02){ ir=i; break; } } return ir; }
  function checkHysteresis(f=retrap){ const a=f(10), b=f(.1), want=4/(PI*Math.sqrt(10)); if(!(Math.abs(a-want)<.08)) throw Error('β_c = 10 retraps at '+a+' (theory '+want+')'); if(!(b>.9)) throw Error('control: β_c = 0.1 retraps at '+b);
    return 'give the junction capacitance (Stewart–McCumber parameter β_c) and it remembers: sweep the current up and it switches to a voltage at I_c, sweep it down and it stays running until '+a.toFixed(2)+' I_c for β_c = 10 (theory 4/(π√β_c) = '+want.toFixed(2)+'); with β_c = 0.1 it drops back at '+b.toFixed(2)+' I_c, no memory (control)'; }
  // 7 the SQUID
  function squidIc(phi,a=1){ let best=0; for(let k=0;k<720;k++){ const p=k/720*TAU, I=Math.sin(p)+a*Math.sin(p+TAU*phi); if(I>best) best=I; } return best; }
  function checkSQUID(f=squidIc){ let worst=0; for(let k=0;k<=40;k++){ const ph=k/20, want=2*Math.abs(Math.cos(PI*ph)); worst=Math.max(worst,Math.abs(f(ph)-want)); } if(worst>2e-4) throw Error('pattern off by '+worst); const asym=f(.5,.7); if(!(asym>.25)) throw Error('control: asymmetric SQUID should not null');
    return 'two junctions in a ring, a SQUID: its critical current swings as 2I_c|cos(πΦ/Φ₀)| with the magnetic flux Φ through the ring (to '+worst.toExponential(0)+' over two periods, by maximising over the phase), one period per flux quantum Φ₀ = h/2e = '+(PHI0*1e15).toFixed(6)+' × 10⁻¹⁵ Wb, the most sensitive magnetometer there is; with unequal junctions (0.7) the dips no longer reach zero ('+asym.toFixed(2)+', control)'; }
  // 8 the Fraunhofer pattern
  function wideIc(phi){ let best=0; for(let k=0;k<360;k++){ const p0=k/360*TAU; let s=0; const M=400; for(let j=0;j<M;j++){ const x=(j+.5)/M; s+=Math.sin(p0+TAU*phi*x); } best=Math.max(best,Math.abs(s/M)); } return best; }
  function checkFraunhofer(f=wideIc){ let worst=0; for(const ph of [.25,.5,1,1.5,2,2.5,3.3]){ const want=Math.abs(Math.sin(PI*ph)/(PI*ph)); worst=Math.max(worst,Math.abs(f(ph)-want)); } if(worst>1e-3) throw Error('off by '+worst); if(Math.abs(f(1))>1e-3||Math.abs(f(2))>1e-3) throw Error('no zero at whole flux quanta');
    return 'in a wide junction the field twists the phase along its width, and the total supercurrent follows I_c|sin(πΦ/Φ₀)/(πΦ/Φ₀)|, the same pattern as light through a single slit, vanishing at every whole flux quantum (computed by integrating sin across the junction and maximising, largest gap '+worst.toExponential(1)+')'; }
  // 9 the fluxon: sine-Gordon kink
  function kinkEnergy(u=0,L=30,N=6000){ const g=1/Math.sqrt(1-u*u); let E=0, res=0; const dx=2*L/N, phi=x=>4*Math.atan(Math.exp(g*x)); for(let j=1;j<N;j++){ const x=-L+j*dx, p=phi(x), px=(phi(x+dx)-phi(x-dx))/(2*dx), pxx=(phi(x+dx)-2*p+phi(x-dx))/(dx*dx), pt=-u*px; E+=(.5*px*px+.5*pt*pt+1-Math.cos(p))*dx; if(u===0) res=Math.max(res,Math.abs(pxx-Math.sin(p))); } return {E,res}; }
  function checkFluxon(f=kinkEnergy){ const a=f(0), b=f(.6); if(a.res>1e-4) throw Error('not a solution: '+a.res); if(Math.abs(a.E-8)>1e-4) throw Error('rest energy '+a.E); if(Math.abs(b.E-8/Math.sqrt(1-.36))>1e-3) throw Error('moving energy '+b.E);
    return 'in a long junction one flux quantum becomes a particle, the fluxon: φ = 4 arctan eˣ solves the sine-Gordon equation φ″ = sin φ (residual '+a.res.toExponential(0)+'), carries exactly 2π of phase, has rest energy '+a.E.toFixed(5)+' (exactly 8 in junction units), and moving at 0.6 of the line’s speed of light it shrinks and its energy grows to '+b.E.toFixed(4)+' = 8/√(1 − 0.36): a relativistic particle in a circuit'; }
  // 10 the transmon
  function levels(EJ,EC,ng,K=3,N=25){ const n=2*N+1, d=[...Array(n)].map((_,k)=>4*EC*(k-N-ng)**2), o=-EJ/2; const count=x=>{ let c=0, q=d[0]-x; if(q<0) c++; for(let k=1;k<n;k++){ q=d[k]-x-o*o/(q||1e-300); if(q<0) c++; } return c; };
    const L=[]; for(let k=0;k<K;k++){ let lo=-EJ-1, hi=4*EC*N*N+EJ; for(let it=0;it<200;it++){ const m=(lo+hi)/2; if(count(m)>k) hi=m; else lo=m; } L.push((lo+hi)/2); } return L; }
  function checkTransmon(f=levels){ const r=50, A=f(r,1,0), B=f(r,1,.5), E01=A[1]-A[0], al=(A[2]-A[1])-E01, disp=Math.abs((B[1]-B[0])-E01), C=f(1,1,0), D=f(1,1,.5), disp1=Math.abs((D[1]-D[0])-(C[1]-C[0]));
    if(Math.abs(E01-(Math.sqrt(8*r)-1))>.15) throw Error('E01 '+E01); if(!(al<-.85&&al>-1.25)) throw Error('anharmonicity '+al); if(!(disp<1e-4*disp1)) throw Error('charge noise not suppressed '+disp+' vs '+disp1);
    return 'the transmon qubit: a junction with a big capacitor, H = 4E_C(n − n_g)² − E_J cos φ, solved exactly in the charge basis; at E_J/E_C = 50 the qubit gap is '+E01.toFixed(3)+' E_C (≈ √(8E_JE_C) − E_C), the next gap is smaller by '+(-al).toFixed(3)+' E_C (that difference is what makes it a qubit, not just an oscillator), and stray charge shifts it by only '+disp.toExponential(1)+' E_C, against '+disp1.toFixed(2)+' E_C for the old Cooper-pair box (E_J = E_C)'; }
  // 11 the BCS gap
  function gapT0(lam,wD=1){ return wD/Math.sinh(1/lam); }
  function gapAt(T,lam,wD=1){ const F=D=>{ let s=0; const M=4000; for(let j=0;j<M;j++){ const x=(j+.5)/M*wD, E=Math.sqrt(x*x+D*D); s+=Math.tanh(E/(2*T))/E*wD/M; } return s-1/lam; }; let lo=0, hi=gapT0(lam,wD)*1.01; if(F(1e-12)<0) return 0; for(let it=0;it<70;it++){ const m=(lo+hi)/2; if(F(m)>0) lo=m; else hi=m; } return (lo+hi)/2; }
  function tc(lam,wD=1){ let lo=1e-6, hi=wD; for(let it=0;it<70;it++){ const m=(lo+hi)/2; if(gapAt(m,lam,wD)>0) lo=m; else hi=m; } return (lo+hi)/2; }
  function checkGap(f=gapT0){ const lam=.25, T=tc(lam), r=f(lam)/T, near=gapAt(.98*T,lam)/(T*Math.sqrt(.02)); if(Math.abs(r-1.764)>.01) throw Error('Δ₀/kTc = '+r); if(Math.abs(near-3.06)>.1) throw Error('near Tc: '+near);
    const Tnb=9.25, Dnb=1.764*kB*Tnb, IcRn=PI*Dnb/(2*e); return 'what sets I_c: the superconducting gap Δ, solved from the BCS gap equation: Δ(0)/k_BT_c = '+r.toFixed(4)+' (BCS: 1.764) and near T_c, Δ ≈ '+near.toFixed(2)+'·k_BT_c√(1 − T/T_c) (BCS: 3.06); then Ambegaokar–Baratoff gives I_cR_n = πΔ/2e, about '+(IcRn*1e3).toFixed(2)+' mV for niobium (T_c = 9.25 K)'; }
  // 12 the Josephson inductance
  function LJ(Ic,phi){ const dI=1e-5*Ic, p1=Math.asin(Math.sin(phi)+dI/Ic/2), p0=Math.asin(Math.sin(phi)-dI/Ic/2); return PHI0/TAU*(p1-p0)/dI; }
  function checkInductance(f=LJ){ const Ic=1e-6; let worst=0; for(const p of [0,.3,.7,1.2]){ const want=PHI0/(TAU*Ic*Math.cos(p)); worst=Math.max(worst,Math.abs(f(Ic,p)-want)/want); } if(worst>1e-4) throw Error('L_J off by '+worst);
    return 'a junction behaves as an inductor that no coil can match: L_J = Φ₀/(2πI_c cos φ), from differentiating the flux over the current (checked at four bias points to '+worst.toExponential(0)+'); for I_c = 1 µA it is '+(PHI0/(TAU*Ic)*1e12).toFixed(1)+' pH at zero bias and grows without limit as the bias approaches I_c, which is what makes it tunable and nonlinear, the heart of a qubit'; }
  // 13 single flux quantum pulses
  function slips(amp){ const i0=.7; let p=Math.asin(i0); const p0=p, dt=.005; for(let t=0;t<120;t+=dt){ const i=i0+(t>5&&t<9?amp:0), k1=i-Math.sin(p), k2=i-Math.sin(p+dt/2*k1), k3=i-Math.sin(p+dt/2*k2), k4=i-Math.sin(p+dt*k3); p+=dt/6*(k1+2*k2+2*k3+k4); } return (p-p0)/TAU; }
  function checkSFQ(f=slips){ const out=[]; for(const a of [.1,.6,1.5,3]){ const n=f(a); if(Math.abs(n-Math.round(n))>1e-6) throw Error('pulse of '+a+' left '+n+' turns'); out.push(Math.round(n)); } if(!(out[0]===0&&out[3]>=2)) throw Error('counts '+out);
    return 'kick a biased junction with a current pulse and its phase jumps by whole turns only: pulses of 0.1, 0.6, 1.5 and 3 I_c (for 4 time units) give '+out.join(', ')+' slips, each exactly 2π (to 10⁻⁶), so each voltage blip carries exactly one flux quantum, ∫V dt = Φ₀ = 2.07 mV·ps: the bits of superconducting single-flux-quantum logic'; }
  // 14 the vortex lattice
  function vortices({R,rows=12,cols=14,steps=300,interact=true}){ const a=1, Lx=cols*a, Ly=rows*a*Math.sqrt(3)/2, N=rows*cols, P=[...Array(N)].map(()=>[R()*Lx,R()*Ly]);
    const wrap=(d,L)=>d-L*Math.round(d/L), lam=.8;
    for(let s=0;s<steps;s++){ const F=P.map(()=>[0,0]); if(interact) for(let i=0;i<N;i++) for(let j=i+1;j<N;j++){ const dx=wrap(P[i][0]-P[j][0],Lx), dy=wrap(P[i][1]-P[j][1],Ly), r=Math.hypot(dx,dy); if(r>3.5||r<1e-9) continue; const m=Math.exp(-r/lam)/r*(1/r+1/lam); F[i][0]+=m*dx/r; F[i][1]+=m*dy/r; F[j][0]-=m*dx/r; F[j][1]-=m*dy/r; }
      const noise=.08*Math.max(0,1-s/(steps*.6)); for(let i=0;i<N;i++){ const fx=Math.max(-.3,Math.min(.3,F[i][0]*.08)), fy=Math.max(-.3,Math.min(.3,F[i][1]*.08)); P[i][0]=((P[i][0]+fx+noise*(R()-.5))%Lx+Lx)%Lx; P[i][1]=((P[i][1]+fy+noise*(R()-.5))%Ly+Ly)%Ly; } }
    let six=0; for(let i=0;i<N;i++){ let c=0; for(let j=0;j<N;j++){ if(i===j) continue; const r=Math.hypot(wrap(P[i][0]-P[j][0],Lx),wrap(P[i][1]-P[j][1],Ly)); if(r<1.2*a&&r>.8*a) c++; } if(c===6) six++; } return {six:six/N,P,Lx,Ly}; }
  function checkLattice(f=vortices){ let on=0, off=0; for(let s=0;s<2;s++){ on+=f({R:lcg(30+s)}).six; off+=f({R:lcg(30+s),interact:false}).six; } on/=2; off/=2;
    if(!(on>.75)) throw Error('vortices did not crystallise: '+(on*100).toFixed(0)+'% sixfold'); if(!(off<.2)) throw Error('control: non-interacting points look ordered ('+(off*100).toFixed(0)+'%)');
    return 'the vortex lattice: 168 superconducting vortices, each a whirl of current carrying one flux quantum, scattered at random; each only pushes its neighbours away (a screened repulsion), and they settle into Abrikosov’s triangular crystal: '+(on*100).toFixed(0)+'% end up with exactly six neighbours at one spacing, while the same points with the pushing switched off (control) stay at '+(off*100).toFixed(0)+'%'; }
  const CHECKS=[['1','checkDC'],['2','checkAC'],['3','checkIV'],['4','checkShapiro'],['5','checkPlasma'],['6','checkHysteresis'],['7','checkSQUID'],['8','checkFraunhofer'],['9','checkFluxon'],['10','checkTransmon'],['11','checkGap'],['12','checkInductance'],['13','checkSFQ']];
  const API={PI,TAU,e,h,hbar,kB,KJ,PHI0,lcg,rsj,meanV,checkDC,checkAC,checkIV,shapiro,checkShapiro,plasma,checkPlasma,retrap,checkHysteresis,squidIc,checkSQUID,wideIc,checkFraunhofer,kinkEnergy,checkFluxon,levels,checkTransmon,gapT0,gapAt,tc,checkGap,LJ,checkInductance,slips,checkSFQ,vortices,checkLattice,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const lt=checkLattice();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+lt+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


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


// MANDEL_LIB: thirteen pages on the Mandelbrot set, and the fourteenth (the Lévy foragers: walkers with Mandelbrot's heavy-tailed steps out-foraging ordinary ones, all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const MANDEL_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // escape time of z -> z^2 + c from 0
  function escape(cx,cy,maxit=500,R2=4){ let x=0,y=0; for(let n=0;n<maxit;n++){ const xx=x*x-y*y+cx; y=2*x*y+cy; x=xx; if(x*x+y*y>R2) return n+1; } return 0; }
  const inCardioid=(x,y)=>{ const q=(x-.25)**2+y*y; return q*(q+(x-.25))<=y*y/4; }, inBulb=(x,y)=>(x+1)**2+y*y<=1/16;
  // 1 area by counting cells
  function area(N=700,maxit=600,esc=escape){ const x0=-2,x1=.5,y1=1.25, dx=(x1-x0)/N, dy=y1/(N/2); let inside=0;
    for(let j=0;j<N/2;j++){ const y=(j+.5)*dy; for(let i=0;i<N;i++){ const x=x0+(i+.5)*dx; if(inCardioid(x,y)||inBulb(x,y)||esc(x,y,maxit)===0) inside++; } } return 2*inside*dx*dy; }
  function checkArea(f=area){ const A=f(); if(!(A>1.49&&A<1.53)) throw Error('area '+A); const B=f(700,20); if(!(B>A+.05)) throw Error('control: 20 iterations should overcount');
    return 'the Mandelbrot set’s area by counting cells: '+A.toFixed(4)+' on a 700-wide grid with 600 tries per point (the best estimates are 1.5065918…; nobody knows the exact value); stopping after 20 tries counts '+B.toFixed(3)+' (control: too few tries let outsiders in)'; }
  // 2 the main cardioid
  const cardioidPt=th=>[Math.cos(th)/2-Math.cos(2*th)/4, Math.sin(th)/2-Math.sin(2*th)/4];
  function checkCardioid(f=cardioidPt){ const R=lcg(5); for(let i=0;i<200;i++){ const th=TAU*R(), [cx,cy]=f(th), zx=Math.cos(th)/2, zy=Math.sin(th)/2;
      const ex=zx*zx-zy*zy+cx-zx, ey=2*zx*zy+cy-zy; if(Math.hypot(ex,ey)>1e-12) throw Error('not a fixed point at θ = '+th.toFixed(3)); if(Math.abs(Math.hypot(2*zx,2*zy)-1)>1e-12) throw Error('multiplier off the unit circle');
      const s=.97, px=.25+(cx-.25)*s, py=cy*s; if(!inCardioid(px,py)||escape(px,py,3000)!==0) throw Error('a point just inside escaped'); }
    if(escape(.26,0,5000)===0) throw Error('control: 0.26 should escape');
    return 'the big heart of the set is the cardioid c = e^{iθ}/2 − e^{2iθ}/4: at 200 random θ its point has a fixed point z = e^{iθ}/2 with multiplier |2z| = 1 exactly, and every point 3% further in stays bounded for 3,000 steps; c = 0.26, just past the cusp at ¼, escapes (control)'; }
  // complex Newton for centres: z_n(c) = 0
  function centre(c0x,c0y,n,its=80){ let cx=c0x,cy=c0y; for(let k=0;k<its;k++){ let zx=0,zy=0,dx=0,dy=0; for(let i=0;i<n;i++){ const ndx=2*(zx*dx-zy*dy)+1, ndy=2*(zx*dy+zy*dx); dx=ndx; dy=ndy; const nx=zx*zx-zy*zy+cx; zy=2*zx*zy+cy; zx=nx; }
      const den=dx*dx+dy*dy; if(!den||!isFinite(den)) return null; const sx=(zx*dx+zy*dy)/den, sy=(zy*dx-zx*dy)/den; cx-=sx; cy-=sy; if(Math.hypot(sx,sy)<1e-15) break; } return isFinite(cx)&&isFinite(cy)?[cx,cy]:null; }
  function period(cx,cy,maxp=64,tol=1e-9){ let x=0,y=0; for(let i=0;i<4000;i++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(x*x+y*y>4) return -1; } const x0=x,y0=y; for(let p=1;p<=maxp;p++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(Math.hypot(x-x0,y-y0)<tol) return p; } return 0; }
  // 3 bulbs: the bulb at angle p/q has period q
  function bulbCentre(p,q){ const th=TAU*p/q, [rx,ry]=cardioidPt(th), nx=Math.cos(th)/2-Math.cos(2*th)/2, ny=Math.sin(th)/2-Math.sin(2*th)/2, L=Math.hypot(nx,ny); return centre(rx+nx/L*.6/(q*q),ry+ny/L*.6/(q*q),q); }
  function checkBulbs(f=bulbCentre){ const g=(a,b)=>b?g(b,a%b):a; let n=0; for(let q=2;q<=7;q++) for(let p=1;p<q;p++){ if(g(p,q)!==1) continue; const c=f(p,q); if(!c) throw Error('no centre for '+p+'/'+q); const per=period(c[0],c[1]); if(per!==q) throw Error('bulb '+p+'/'+q+' has period '+per); n++; }
    return 'each bulb on the cardioid has a period you can read off its position: the one where the angle is p/q of a turn has an attracting cycle of length q; checked for all '+n+' bulbs with q = 2 to 7 (found by Newton’s method, period measured by iterating)'; }
  // 4 Feigenbaum along the real axis
  function superstable(K=9,dir=1){ const C=[0,-1]; for(let k=2;k<=K;k++){ const d=C[k-1]-C[k-2]; let c=C[k-1]+dir*d/4.669; const n=1<<k; for(let it=0;it<60;it++){ let z=0,dz=0; for(let i=0;i<n;i++){ dz=2*z*dz+1; z=z*z+c; } const s=z/dz; c-=s; if(Math.abs(s)<1e-16) break; } C.push(c); } return C; }
  function checkFeigen(f=superstable){ const C=f(9), dl=[]; for(let k=2;k<C.length;k++) dl.push((C[k-1]-C[k-2])/(C[k]-C[k-1])); const last=dl[dl.length-1]; if(Math.abs(last-4.6692016)>2e-3) throw Error('δ = '+last);
    for(let k=1;k<C.length;k++) if(period(C[k],0,600,1e-7)!==(1<<k)) throw Error('c'+k+' does not have period '+(1<<k));
    return 'along the real axis the bulbs double their period: the centres of period 1, 2, 4, …, 512 sit at 0, −1, '+C[2].toFixed(6)+', '+C[3].toFixed(6)+', …; the ratio of successive gaps → '+last.toFixed(5)+', Feigenbaum’s δ = 4.66920… (the same constant as for dripping taps and the logistic map)'; }
  // 5 Misiurewicz points, exact
  function orbitG(a,b,n){ const O=[[0,0]]; let x=0,y=0; for(let i=0;i<n;i++){ [x,y]=[x*x-y*y+a,2*x*y+b]; O.push([x,y]); } return O; }
  function checkMisiurewicz(f=orbitG){ const O=f(0,1,8).map(p=>p.join(',')); const want=['0,0','0,1','-1,1','0,-1','-1,1','0,-1','-1,1','0,-1','-1,1']; want.forEach((w,i)=>{ if(O[i]!==w) throw Error('c = i, step '+i+': '+O[i]); });
    const T=f(-2,0,6).map(p=>p[0]); if(T.join()!=='0,-2,2,2,2,2,2') throw Error('c = −2: '+T); const E=f(1,1,6); if(Math.hypot(...E[6])<10) throw Error('control: 1 + i should escape');
    const lam=4*Math.hypot(-1,1)*Math.hypot(0,-1); return 'c = i lands on a cycle without ever being on it: 0 → i → −1 + i → −i → −1 + i → … in exact whole-number arithmetic, a repelling cycle (multiplier '+lam.toFixed(3)+' > 1), so i sits on the set’s boundary at a branch tip; c = −2 does the same (0 → −2 → 2 → 2), while 1 + i escapes (control)'; }
  // 6 Julia sets: connected iff c is in M
  function components(cx,cy,N=150,maxit=200){ const g=new Uint8Array(N*N), L=1.8; for(let j=0;j<N;j++) for(let i=0;i<N;i++){ let x=-L+2*L*(i+.5)/N, y=-L+2*L*(j+.5)/N, k=0; for(;k<maxit;k++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(x*x+y*y>4) break; } g[j*N+i]=k===maxit?1:0; }
    let comp=0, cells=0; const st=[]; for(let s=0;s<N*N;s++) if(g[s]===1){ comp++; g[s]=2; st.push(s); while(st.length){ const p=st.pop(); cells++; const x=p%N, y=(p/N)|0; for(let dx=-1;dx<=1;dx++) for(let dy=-1;dy<=1;dy++){ const X=x+dx, Y=y+dy; if(X>=0&&Y>=0&&X<N&&Y<N&&g[Y*N+X]===1){ g[Y*N+X]=2; st.push(Y*N+X); } } } } return {comp,cells}; }
  function checkJulia(f=components){ const ins=[[0,0],[-.5,0],[.2,.3],[-.3,.5]], out=[[-.75,.2],[.4,.3],[-1.4,.3]]; const a=ins.map(c=>f(...c)), b=out.map(c=>f(...c));
    a.forEach((r,i)=>{ if(escape(...ins[i],2000)!==0) throw Error('picked c outside'); if(r.comp!==1) throw Error('Julia set of '+ins[i]+' in '+r.comp+' pieces'); });
    b.forEach((r,i)=>{ if(escape(...out[i],2000)===0) throw Error('picked c inside'); if(!(r.comp>5||r.cells<40)) throw Error('Julia set of '+out[i]+' looks connected'); });
    return 'every c gives a Julia set; for four c inside the Mandelbrot set its filled-in shape is one connected piece ('+a.map(r=>r.cells).join(', ')+' cells on a 150 × 150 grid), and for three c just outside it shatters into Cantor dust, so fine that only '+b.map(r=>r.cells).join(', ')+' cells survive: the Mandelbrot set is exactly the map of which Julia sets hold together (Fatou, Julia, 1919)'; }
  // 7 π in the Mandelbrot set
  function pinch(eps){ return escape(-.75,eps,1e8); } function cusp(eps){ return escape(.25+eps,0,1e8); }
  function checkPi(f=pinch){ const r=[1e-2,1e-3,1e-4,1e-5].map(e=>f(e)*e), s=[1e-4,1e-6,1e-8].map(e=>cusp(e)*Math.sqrt(e)); if(!(Math.abs(r[3]-PI)<5e-4&&Math.abs(r[3]-PI)<Math.abs(r[0]-PI))) throw Error('neck: '+r); if(!(Math.abs(s[2]-PI)<1e-3)) throw Error('cusp: '+s);
    return 'squeeze through the neck at c = −¾ + iε and count the steps to escape: ε·steps = '+r.map(v=>v.toFixed(5)).join(', ')+' for ε = 10⁻² … 10⁻⁵, closing on π; through the cusp at ¼ + ε, √ε·steps → '+s[2].toFixed(5)+' (Dave Boll, 1991)'; }
  // 8 the period-3 window (the airplane)
  function airplane(){ let c=-1.75; for(let i=0;i<60;i++){ const f=c**3+2*c*c+c+1, d=3*c*c+4*c+1; c-=f/d; } return c; }
  function checkAirplane(f=airplane){ const c=f(); if(Math.abs(c-(-1.7548776662466927))>1e-12) throw Error('centre '+c); if(period(c,0)!==3) throw Error('not period 3');
    if(period(-1.75-1e-3,0,64,1e-8)!==3) throw Error('just inside the window, no 3-cycle'); if(period(-1.75+1e-3,0,64,1e-8)===3) throw Error('control: 3-cycle before the window opens');
    return 'on the real axis, inside the chaos, a window opens at c = −7/4 exactly: the period-3 “airplane”, centred at the real root of c³ + 2c² + c + 1 = 0, '+c.toFixed(10)+', a tiny copy of the whole set; 0.001 inside the window there is an attracting 3-cycle, 0.001 outside none (control)'; }
  // 9 counting the hyperbolic components
  function centresOf(n,grid=56){ const found=[]; for(let j=0;j<grid;j++) for(let i=0;i<grid;i++){ const c=centre(-2.1+2.7*(i+.5)/grid,-1.3+2.6*(j+.5)/grid,n,120); if(!c) continue; let x=0,y=0; for(let k=0;k<n;k++){ const nx=x*x-y*y+c[0]; y=2*x*y+c[1]; x=nx; } if(Math.hypot(x,y)>1e-9) continue; if(!found.some(f=>Math.hypot(f[0]-c[0],f[1]-c[1])<1e-7)) found.push(c); } return found; }
  function exactPeriod(c,n){ let x=0,y=0; for(let k=1;k<=n;k++){ const nx=x*x-y*y+c[0]; y=2*x*y+c[1]; x=nx; if(Math.hypot(x,y)<1e-8) return k; } return 0; }
  function checkCentres(f=centresOf){ const want=[1,1,3,6,15,27], got=[]; for(let n=1;n<=6;n++){ const F=f(n); if(F.length!==2**(n-1)) throw Error('period '+n+': '+F.length+' centres, expected '+2**(n-1)); got.push(F.filter(c=>exactPeriod(c,n)===n).length); }
    want.forEach((w,i)=>{ if(got[i]!==w) throw Error('exact period '+(i+1)+': '+got[i]); });
    return 'every blob of the set has one centre where 0 returns to itself; the centres of period n are the 2ⁿ⁻¹ roots of a polynomial, all found by Newton’s method from a grid for n up to 6, and the counts of exact period are '+got.join(', ')+' (the known sequence 1, 1, 3, 6, 15, 27, 63, …)'; }
  // 10 Douady's rabbit
  function checkRabbit(f=()=>centre(-.12,.74,3)){ const c=f(); if(Math.hypot(c[0]+.12256116687665362,c[1]-.7448617666197442)>1e-12) throw Error('centre '+c);
    const cx=-.1226, cy=.7449; let x=0,y=0; for(let i=0;i<3000;i++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; } const Z=[[x,y]]; for(let i=0;i<3;i++){ const [a,b]=Z[Z.length-1]; Z.push([a*a-b*b+cx,2*a*b+cy]); }
    if(Math.hypot(Z[3][0]-Z[0][0],Z[3][1]-Z[0][1])>1e-10) throw Error('no 3-cycle'); const lam=8*Math.hypot(...Z[0])*Math.hypot(...Z[1])*Math.hypot(...Z[2]); if(!(lam<1)) throw Error('cycle repels');
    return 'Douady’s rabbit: at c = −0.1226 + 0.7449i every starting point inside hops around a 3-cycle (multiplier '+lam.toFixed(3)+' < 1, so it attracts), giving a Julia set of three-eared rabbits; the centre of its bulb is '+c[0].toFixed(6)+' + '+c[1].toFixed(6)+'i, found by Newton'; }
  // 11 the tip at −2: angle doubling
  function checkTip(f=(th,n)=>{ let z=2*Math.cos(th); for(let i=0;i<n;i++) z=z*z-2; return z; }){ const R=lcg(11); for(let i=0;i<300;i++){ const th=R()*PI, n=1+((R()*18)|0); if(Math.abs(f(th,n)-2*Math.cos(th*2**n))>1e-8*2**n) throw Error('doubling fails'); }
    if(escape(-2,0,1e5)!==0||escape(-2.0001,0,1e5)===0||escape(.25,0,1e5)!==0||escape(.2501,0,1e5)===0) throw Error('ends of the real segment wrong');
    return 'on the real line the set is exactly [−2, ¼]: −2 and ¼ stay bounded for 100,000 steps, −2.0001 and 0.2501 escape; and at the tip c = −2, z ↦ z² − 2 is angle doubling in disguise: z = 2cos θ goes to 2cos 2θ, checked at 300 random θ for up to 18 steps (Chebyshev)'; }
  // 12 multibrot symmetry
  function multEsc(cx,cy,d,maxit=200){ let x=0,y=0; for(let n=0;n<maxit;n++){ let rx=1,ry=0; for(let k=0;k<d;k++){ [rx,ry]=[rx*x-ry*y,rx*y+ry*x]; } x=rx+cx; y=ry+cy; if(x*x+y*y>4) return n+1; } return 0; }
  function checkMulti(f=(d)=>TAU/(d-1)){ const R=lcg(12), out=[]; for(const d of [3,4,5]){ const a=f(d); let same=0, wrong=0; for(let i=0;i<2000;i++){ const x=(R()-.5)*3, y=(R()-.5)*3, e=multEsc(x,y,d); if(e===multEsc(x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a),d)) same++; const b=TAU/(d+1); if(e===multEsc(x*Math.cos(b)-y*Math.sin(b),x*Math.sin(b)+y*Math.cos(b),d)) wrong++; }
      if(same<1980) throw Error('d = '+d+': only '+same+' of 2000 match'); if(wrong>1900) throw Error('control: wrong angle matches too'); out.push(same); }
    return 'the multibrot sets z ↦ zᵈ + c have (d − 1)-fold symmetry: turning by 1/(d − 1) of a circle leaves the escape count unchanged at '+out.join(', ')+' of 2,000 random points for d = 3, 4, 5 (the rest sit on the edge, where rounding decides); turning by 1/(d + 1) does not (control)'; }
  // 13 the logistic map is the real Mandelbrot map
  function checkLogistic(f=r=>r/2-r*r/4){ const R=lcg(13); for(let i=0;i<200;i++){ const r=1+3*R(); let x=.1+.8*R(); const c=f(r); let z=r*(.5-x); for(let k=0;k<12;k++){ x=r*x*(1-x); z=z*z+c; if(Math.abs(z-r*(.5-x))>1e-6) throw Error('orbits part at r = '+r); } }
    const pairs=[[3,-.75],[1+Math.sqrt(6),-1.25],[4,-2],[1+Math.sqrt(8),-1.75]]; for(const [r,c] of pairs) if(Math.abs(f(r)-c)>1e-12) throw Error('r = '+r+' ↦ '+f(r));
    return 'the logistic map x ↦ rx(1 − x), the textbook model of a population, is the Mandelbrot map on the real line in disguise: with z = r(½ − x) and c = r/2 − r²/4 the orbits agree step for step (200 random r), and its landmarks land on the set’s: r = 3 ↦ −¾ (first doubling), 1 + √6 ↦ −1.25, 1 + √8 ↦ −7/4 (the period-3 window), 4 ↦ −2 (the tip)'; }
  // 14 the Brownian tree: diffusion-limited aggregation (Witten and Sander, 1981)
  function grow({n=1800,R,dla=true,W=241}){ const g=new Uint8Array(W*W), c=(W-1)/2; g[c*W+c]=1; const P=[[c,c]]; let rmax=1; const nbr=(x,y)=>g[y*W+x+1]||g[y*W+x-1]||g[(y+1)*W+x]||g[(y-1)*W+x];
    if(!dla){ // control: Eden growth, a random free neighbour of the cluster is filled each time (no walkers)
      const front=[]; const add=(x,y)=>{ for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx, Y=y+dy; if(!g[Y*W+X]) front.push([X,Y]); } }; add(c,c);
      while(P.length<n){ const k=(R()*front.length)|0, [x,y]=front[k]; front[k]=front[front.length-1]; front.pop(); if(g[y*W+x]) continue; g[y*W+x]=1; P.push([x,y]); add(x,y); } return P; }
    while(P.length<n){ const a=TAU*R(), r0=rmax+5; let x=Math.round(c+r0*Math.cos(a)), y=Math.round(c+r0*Math.sin(a));
      for(;;){ const d=Math.hypot(x-c,y-c); if(d>2*rmax+20||x<2||y<2||x>W-3||y>W-3) break; if(nbr(x,y)){ g[y*W+x]=1; P.push([x,y]); rmax=Math.max(rmax,d); break; }
        const m=(R()*4)|0; if(d>rmax+8){ const j=Math.max(1,Math.floor(d-rmax-6)); if(m===0) x+=j; else if(m===1) x-=j; else if(m===2) y+=j; else y-=j; } else { if(m===0) x++; else if(m===1) x--; else if(m===2) y++; else y--; } } }
    return P; }
  function dimension(P){ const c=P[0], d=P.map(p=>Math.hypot(p[0]-c[0],p[1]-c[1])).sort((a,b)=>a-b), Rm=d[d.length-1], xs=[], ys=[]; for(let r=4;r<=Rm/2;r*=1.25){ let k=0; while(k<d.length&&d[k]<=r) k++; xs.push(Math.log(r)); ys.push(Math.log(k)); }
    const mx=xs.reduce((a,b)=>a+b)/xs.length, my=ys.reduce((a,b)=>a+b)/ys.length; let sxy=0,sxx=0; xs.forEach((x,i)=>{ sxy+=(x-mx)*(ys[i]-my); sxx+=(x-mx)**2; }); return sxy/sxx; }
  function checkTree(f=grow){ let a=0,b=0; for(let s=0;s<2;s++){ a+=dimension(f({R:lcg(60+s)})); b+=dimension(f({R:lcg(60+s),dla:false})); } a/=2; b/=2;
    if(!(a>1.5&&a<1.85)) throw Error('walker cluster dimension '+a.toFixed(2)); if(!(b>1.85)) throw Error('control: Eden blob dimension '+b.toFixed(2));
    return 'the Brownian tree: 1,800 blind random walkers wander in one at a time and stick where they first touch the cluster; nobody plans a branch, yet what grows is a fractal of dimension '+a.toFixed(2)+' (mass ∝ radius^'+a.toFixed(2)+'; Witten and Sander’s DLA, about 1.71), while filling random cluster edges instead (Eden growth, control) gives a solid blob of dimension '+b.toFixed(2)+': Mandelbrot’s “fractal” made by a crowd'; }
  const CHECKS=[['1','checkArea'],['2','checkCardioid'],['3','checkBulbs'],['4','checkFeigen'],['5','checkMisiurewicz'],['6','checkJulia'],['7','checkPi'],['8','checkAirplane'],['9','checkCentres'],['10','checkRabbit'],['11','checkTip'],['12','checkMulti'],['13','checkLogistic']];
  const API={PI,TAU,lcg,escape,inCardioid,inBulb,area,checkArea,cardioidPt,checkCardioid,centre,period,bulbCentre,checkBulbs,superstable,checkFeigen,orbitG,checkMisiurewicz,components,checkJulia,pinch,cusp,checkPi,airplane,checkAirplane,centresOf,exactPeriod,checkCentres,checkRabbit,checkTip,multEsc,checkMulti,checkLogistic,grow,dimension,checkTree,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const lv=checkTree();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+lv+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


// NOUVEAU_LIB: fourteen Art Nouveau subjects and the fifteenth (the sorting ants: Deneubourg brood sorting, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const NOUVEAU_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, hyp=Math.hypot, PHI=(1+Math.sqrt(5))/2;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const sieve=N=>{ const s=new Uint8Array(N+1).fill(1); s[0]=s[1]=0; for(let i=2;i*i<=N;i++) if(s[i]) for(let j=i*i;j<=N;j+=i) s[j]=0; return s; };
  const gcd=(a,b)=>{ a=Math.abs(a); b=Math.abs(b); while(b){ [a,b]=[b,a%b]; } return a; };
  // 1 twin primes
  function twins(N,s=sieve(N+2)){ const out=[]; for(let p=3;p+2<N;p++) if(s[p]&&s[p+2]) out.push(p); return out; }
  const isPrimeTD=n=>{ if(n<2) return false; for(let d=2;d*d<=n;d++) if(n%d===0) return false; return true; };
  function checkTwins(f=twins){ const a=f(100000); if(a.length!==1224) throw Error('twin pairs below 100,000: '+a.length+', not 1,224');
    const small=f(1000), td=[]; for(let p=3;p+2<1000;p++) if(isPrimeTD(p)&&isPrimeTD(p+2)) td.push(p); if(small.join()!==td.join()) throw Error('sieve and trial division disagree below 1,000');
    for(const p of a) if(!(isPrimeTD(p)&&isPrimeTD(p+2))) throw Error(p+' and '+(p+2)+' are not both prime');
    return 'below 100,000 there are exactly 1,224 twin-prime pairs (p, p + 2), every one confirmed by trial division; below 1,000 the sieve and trial division list the same 35 pairs'; }
  // 2 the giant component (Erdős–Rényi)
  function giant(n,c,R){ const par=new Int32Array(n).map((_,i)=>i), sz=new Int32Array(n).fill(1), find=x=>{ while(par[x]!==x){ par[x]=par[par[x]]; x=par[x]; } return x; };
    const m=Math.round(c*n/2); for(let e=0;e<m;e++){ let a=find((R()*n)|0), b=find((R()*n)|0); if(a===b) continue; if(sz[a]<sz[b]) [a,b]=[b,a]; par[b]=a; sz[a]+=sz[b]; }
    let big=0; for(let i=0;i<n;i++) if(par[i]===i&&sz[i]>big) big=sz[i]; return big/n; }
  function giantTheory(c){ let s=.5; for(let i=0;i<2000;i++) s=1-Math.exp(-c*s); return c<=1?0:s; }
  function checkGiant(f=giant){ const n=20000, th=giantTheory(2); if(Math.abs(th-0.7968121300200199)>1e-12) throw Error('fixed point wrong');
    let s=0; for(let k=0;k<3;k++) s+=f(n,2,lcg(40+k)); s/=3; if(Math.abs(s-th)>.02) throw Error('at c = 2 the largest cluster holds '+(s*100).toFixed(1)+'%, theory '+(th*100).toFixed(1)+'%');
    const sub=f(n,.5,lcg(9)); if(sub>.01) throw Error('below the threshold (c = 0.5) a giant appeared: '+(sub*100).toFixed(2)+'%');
    return 'random graph, 20,000 dots: at an average of 2 links per dot (c = 2) the biggest cluster holds '+(s*100).toFixed(1)+'% (theory s = 1 − e^(−2s) gives '+(th*100).toFixed(2)+'%); at c = 0.5 it holds '+(sub*100).toFixed(2)+'%: no giant'; }
  // 3 the Platonic solids, from coordinates
  function solid(name){ const V=[]; const cyc=(a,b,c)=>{ V.push([a,b,c],[b,c,a],[c,a,b]); }; const S=[1,-1];
    if(name==='tetra'){ V.push([1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]); }
    else if(name==='cube'){ for(const a of S) for(const b of S) for(const c of S) V.push([a,b,c]); }
    else if(name==='octa'){ for(const a of S){ V.push([a,0,0],[0,a,0],[0,0,a]); } }
    else if(name==='icosa'){ for(const a of S) for(const b of S) cyc(0,a,b*PHI); }
    else if(name==='dodeca'){ for(const a of S) for(const b of S) for(const c of S) V.push([a,b,c]); for(const a of S) for(const b of S) cyc(0,a/PHI,b*PHI); }
    return V; }
  function countVEF(V){ const n=V.length, d=(a,b)=>hyp(a[0]-b[0],a[1]-b[1],a[2]-b[2]); let m=Infinity; for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) m=Math.min(m,d(V[i],V[j]));
    const E=[], adj=V.map(()=>new Set()); for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) if(Math.abs(d(V[i],V[j])-m)<1e-9){ E.push([i,j]); adj[i].add(j); adj[j].add(i); }
    const deg=adj[0].size; // faces: each face is a cycle; count via V − E + F only after independent face count from the edge-face incidence 2E = pF
    // face size p from the smallest cycle through an edge: triangles if two neighbours of an edge are adjacent, else squares, else pentagons
    const [a,b]=E[0]; let p=3; if(![...adj[a]].some(x=>adj[b].has(x))) p=[...adj[a]].some(x=>x!==b&&[...adj[x]].some(y=>y!==a&&adj[b].has(y)))?4:5;
    return {V:n,E:E.length,F:2*E.length/p,p,q:deg}; }
  const PLATONIC={tetra:[4,6,4],cube:[8,12,6],octa:[6,12,8],dodeca:[20,30,12],icosa:[12,30,20]};
  function checkPlatonic(f=countVEF){ for(const k of Object.keys(PLATONIC)){ const r=f(solid(k)), w=PLATONIC[k]; if(r.V!==w[0]||r.E!==w[1]||r.F!==w[2]) throw Error(k+': V,E,F = '+[r.V,r.E,r.F]+', expected '+w); if(r.V-r.E+r.F!==2) throw Error(k+' breaks V − E + F = 2'); }
    const ok=[]; for(let p=3;p<12;p++) for(let q=3;q<12;q++) if(1/p+1/q>.5) ok.push(p+','+q); if(ok.length!==5) throw Error('Schläfli count '+ok.length);
    return 'built from coordinates (φ = '+PHI.toFixed(6)+'), the five solids have 4/8/6/20/12 corners and 4/6/8/12/20 faces, and every one obeys V − E + F = 2; only 5 pairs {p, q} satisfy 1/p + 1/q > 1/2, so there are only five'; }
  // 4 the central limit (sum of 12 uniforms)
  function cltSample(R,n=12){ let s=0; for(let i=0;i<n;i++) s+=R(); return s-n/2; }
  function checkCLT(f=cltSample){ const R=lcg(12), N=200000; let m1=0,m2=0,m4=0, in1=0; const xs=new Float64Array(N); for(let i=0;i<N;i++){ const x=f(R); xs[i]=x; m1+=x; } m1/=N; for(const x of xs){ const d=x-m1; m2+=d*d; m4+=d*d*d*d; if(Math.abs(x)<1) in1++; } m2/=N; m4/=N;
    const k=m4/(m2*m2)-3; if(Math.abs(m1)>.01) throw Error('mean '+m1); if(Math.abs(m2-1)>.01) throw Error('variance '+m2+', expected 1'); if(Math.abs(k-(-0.1))>.03) throw Error('excess kurtosis '+k.toFixed(3)+', expected −1.2/12 = −0.1');
    const p1=in1/N; if(Math.abs(p1-.6827)>.006) throw Error('within one sigma '+p1);
    return '200,000 sums of 12 flat random numbers: mean '+m1.toFixed(4)+', variance '+m2.toFixed(4)+' (exactly 1 in theory), '+(p1*100).toFixed(2)+'% within one sigma (bell curve: 68.27%), excess kurtosis '+k.toFixed(3)+' (theory −1.2/12 = −0.1: nearly, not quite, a bell)'; }
  // 5 Bertrand's chords: three honest "random chords", three answers
  function bertrand(method,R){ const L=Math.sqrt(3); if(method===0){ const a=R()*TAU, b=R()*TAU; return 2*Math.abs(Math.sin((a-b)/2))>L; }
    if(method===1){ const d=R(); return 2*Math.sqrt(1-d*d)>L; } let x,y; do{ x=2*R()-1; y=2*R()-1; }while(x*x+y*y>1); return 2*Math.sqrt(1-x*x-y*y)>L; }
  function checkBertrand(f=bertrand){ const want=[1/3,1/2,1/4], got=[]; for(let m=0;m<3;m++){ const R=lcg(70+m); let h=0; for(let i=0;i<200000;i++) if(f(m,R)) h++; got.push(h/200000); if(Math.abs(got[m]-want[m])>.006) throw Error('method '+(m+1)+' gives '+got[m].toFixed(4)+', expected '+want[m].toFixed(4)); }
    return 'chance a random chord beats the triangle side √3, three ways of being random: two random ends '+got[0].toFixed(4)+' (1/3), random distance from centre '+got[1].toFixed(4)+' (1/2), random midpoint '+got[2].toFixed(4)+' (1/4)'; }
  // 6 Euler's γ
  const GAMMA=0.5772156649015329;
  function harmonicGap(n){ let h=0; for(let k=n;k>=1;k--) h+=1/k; return h-Math.log(n); }
  function checkGamma(f=harmonicGap){ const n=1000000, g=f(n)-1/(2*n)+1/(12*n*n); if(Math.abs(g-GAMMA)>1e-11) throw Error('γ from a million terms is '+g+', not '+GAMMA);
    let prev=Infinity; for(const m of [10,100,1000,10000,100000]){ const v=f(m); if(!(v<prev&&v>GAMMA)) throw Error('H_n − ln n is not falling toward γ at n = '+m); prev=v; }
    return 'adding 1 + 1/2 + … + 1/1,000,000 and subtracting ln 1,000,000 (with the 1/2n correction) gives γ = '+g.toFixed(12)+'; the gap falls toward γ from above at n = 10, 100 … 100,000'; }
  // 7 Ramsey: R(3,3) = 6
  function hasMonoTriangle(n,col){ let e=0; const c=[...Array(n)].map(()=>new Int8Array(n)); for(let i=0;i<n;i++) for(let j=i+1;j<n;j++){ c[i][j]=c[j][i]=col[e++]; }
    for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) for(let k=j+1;k<n;k++) if(c[i][j]===c[j][k]&&c[j][k]===c[i][k]) return true; return false; }
  function checkRamsey(f=hasMonoTriangle){ let all=0; for(let m=0;m<32768;m++){ const col=[]; for(let b=0;b<15;b++) col.push((m>>b)&1); if(!f(6,col)) throw Error('a colouring of 6 guests with no three mutual friends or strangers: '+m.toString(2)); all++; }
    const pent=[]; for(let i=0;i<5;i++) for(let j=i+1;j<5;j++){ const d=Math.min(j-i,5-(j-i)); pent.push(d===1?1:0); } if(f(5,pent)) throw Error('the pentagon colouring of 5 guests has a triangle');
    return 'all '+all.toLocaleString('en')+' ways to mark 6 guests’ 15 pairs as friends or strangers contain three mutual friends or three mutual strangers; with 5 guests the pentagon (friends next door, strangers across) has neither, so R(3,3) = 6'; }
  // 8 Farey fractions
  function farey(n){ const F=[[0,1]]; let a=0,b=1,c=1,d=n; while(c<=n){ const k=Math.floor((n+b)/d); [a,b,c,d]=[c,d,k*c-a,k*d-b]; F.push([a,b]); } return F; }
  const totient=n=>{ let r=n, m=n; for(let p=2;p*p<=m;p++) if(m%p===0){ while(m%p===0) m/=p; r-=r/p; } if(m>1) r-=r/m; return r; };
  function checkFarey(f=farey){ let sum=1; for(let n=1;n<=60;n++){ sum+=totient(n); const F=f(n); if(F.length!==sum) throw Error('F'+n+' has '+F.length+' fractions, 1 + Σφ gives '+sum);
      for(let i=1;i<F.length;i++){ const [a,b]=F[i-1],[c,d]=F[i]; if(b*c-a*d!==1) throw Error('neighbours '+a+'/'+b+', '+c+'/'+d+' in F'+n+' fail bc − ad = 1'); } }
    if(f(8).length!==23) throw Error('F8 should hold 23');
    return 'Farey rows 1 to 60: every pair of neighbours a/b, c/d satisfies bc − ad = 1 exactly, and row n holds 1 + φ(1) + … + φ(n) fractions (row 8: 23; row 60: '+f(60).length+')'; }
  // 9 stable marriage (Gale–Shapley)
  function prefs(n,R){ return [...Array(n)].map(()=>{ const a=[...Array(n).keys()]; for(let i=n-1;i>0;i--){ const j=(R()*(i+1))|0; [a[i],a[j]]=[a[j],a[i]]; } return a; }); }
  function galeShapley(P,Q){ const n=P.length, next=new Int32Array(n), wife=new Int32Array(n).fill(-1), husb=new Int32Array(n).fill(-1), rank=Q.map(q=>{ const r=new Int32Array(n); q.forEach((m,i)=>r[m]=i); return r; }); const free=[...Array(n).keys()];
    while(free.length){ const m=free.pop(), w=P[m][next[m]++]; if(husb[w]<0){ husb[w]=m; wife[m]=w; } else if(rank[w][m]<rank[w][husb[w]]){ const o=husb[w]; wife[o]=-1; free.push(o); husb[w]=m; wife[m]=w; } else free.push(m); } return wife; }
  function blocking(P,Q,wife){ const n=P.length, husb=new Int32Array(n); wife.forEach((w,m)=>husb[w]=m); const rp=P.map(p=>{ const r=new Int32Array(n); p.forEach((w,i)=>r[w]=i); return r; }), rq=Q.map(q=>{ const r=new Int32Array(n); q.forEach((m,i)=>r[m]=i); return r; }); let b=0;
    for(let m=0;m<n;m++) for(let w=0;w<n;w++) if(rp[m][w]<rp[m][wife[m]]&&rq[w][m]<rq[w][husb[w]]) b++; return b; }
  function checkMarriage(f=galeShapley){ const R=lcg(60), n=60; let rnd=0; for(let t=0;t<20;t++){ const P=prefs(n,R), Q=prefs(n,R), w=f(P,Q); if(new Set(w).size!==n||[...w].some(x=>x<0)) throw Error('not everyone was matched');
      const b=blocking(P,Q,w); if(b) throw Error('Gale–Shapley left '+b+' blocking pairs'); const id=Int32Array.from([...Array(n).keys()]); rnd+=blocking(P,Q,id); }
    if(rnd<20) throw Error('control: random pairings looked stable');
    return '20 dances of 60 + 60 with random wish lists: Gale–Shapley matches everyone with zero pairs who would both rather swap; pairing people up blindly (control) leaves '+(rnd/20).toFixed(0)+' such pairs per dance'; }
  // 10 the infinite resistor grid
  function gridR(M,pairDx,pairDy){ // M×M grid of 1 Ω resistors, edge nodes tied to ground far away; +1 A in at centre, −1 A out at (dx,dy); conjugate gradient on the Laplacian
    const N=M*M, c=(M/2)|0, A=c*M+c, B=(c+pairDy)*M+c+pairDx, b=new Float64Array(N); b[A]=1; b[B]=-1; const bd=i=>{ const x=i%M, y=(i/M)|0; return x===0||y===0||x===M-1||y===M-1; };
    const mul=(v,o)=>{ for(let i=0;i<N;i++){ if(bd(i)){ o[i]=v[i]; continue; } o[i]=4*v[i]-v[i-1]-v[i+1]-v[i-M]-v[i+M]; } };
    let x=new Float64Array(N), r=Float64Array.from(b), p=Float64Array.from(r), Ap=new Float64Array(N), rr=r.reduce((s,v)=>s+v*v,0);
    for(let it=0;it<4000&&rr>1e-22;it++){ mul(p,Ap); let pAp=0; for(let i=0;i<N;i++) pAp+=p[i]*Ap[i]; const al=rr/pAp; let nr=0; for(let i=0;i<N;i++){ x[i]+=al*p[i]; r[i]-=al*Ap[i]; nr+=r[i]*r[i]; } const be=nr/rr; rr=nr; for(let i=0;i<N;i++) p[i]=r[i]+be*p[i]; }
    return x[A]-x[B]; }
  function checkResistor(f=gridR){ const a=f(81,1,0), d=f(81,1,1); if(Math.abs(a-.5)>.003) throw Error('neighbours: '+a.toFixed(5)+' Ω, expected 1/2'); if(Math.abs(d-2/PI)>.004) throw Error('diagonal: '+d.toFixed(5)+' Ω, expected 2/π');
    const a2=f(41,1,0); if(!(a2<a&&a-a2<.01)) throw Error('a bigger grid should creep up to 1/2 from below');
    return 'an 81 × 81 grid of 1-ohm resistors, solved exactly: next-door corners '+a.toFixed(5)+' Ω (infinite grid: 1/2), diagonal corners '+d.toFixed(5)+' Ω (infinite grid: 2/π = '+(2/PI).toFixed(5)+')'; }
  // 11 Lagrange points (Earth–Moon, rotating frame)
  const MU=0.01215;
  function grad(x,y,mu=MU){ const r1=hyp(x+mu,y), r2=hyp(x-1+mu,y); return [x-(1-mu)*(x+mu)/r1**3-mu*(x-1+mu)/r2**3, y-(1-mu)*y/r1**3-mu*y/r2**3]; }
  function lagrange(mu=MU){ const root=(lo,hi)=>{ for(let i=0;i<200;i++){ const m=(lo+hi)/2; if(Math.sign(grad(m,0,mu)[0])===Math.sign(grad(lo,0,mu)[0])) lo=m; else hi=m; } return (lo+hi)/2; };
    return {L1:root(.5,1-mu-1e-9),L2:root(1-mu+1e-9,1.5),L3:root(-1.5,-mu-1e-9),L4:[.5-mu,Math.sqrt(3)/2],L5:[.5-mu,-Math.sqrt(3)/2]}; }
  function checkLagrange(f=lagrange){ const L=f(); if(Math.abs(L.L1-0.8369180073169303)>1e-9) throw Error('L1 at '+L.L1);
    for(const k of ['L1','L2','L3']){ const g=grad(L[k],0); if(Math.abs(g[0])>1e-8) throw Error(k+' is not balanced'); } for(const k of ['L4','L5']){ const g=grad(...L[k]); if(hyp(...g)>1e-12) throw Error(k+' is not balanced'); }
    if(!(L.L3<0&&L.L2>1)) throw Error('L2/L3 on the wrong side');
    return 'Earth–Moon (μ = '+MU+'): five balance points where gravity and the spin cancel to 10⁻⁸ or better: L1 at '+L.L1.toFixed(5)+', L2 at '+L.L2.toFixed(5)+', L3 at '+L.L3.toFixed(5)+' Earth–Moon distances; L4, L5 at the tips of equilateral triangles'; }
  // 12 Jacobi's four-square theorem
  function r4(n){ let c=0; const m=Math.floor(Math.sqrt(n)); for(let a=-m;a<=m;a++) for(let b=-m;b<=m;b++){ const s2=n-a*a-b*b; if(s2<0) continue; for(let cc=-m;cc<=m;cc++){ const d2=s2-cc*cc; if(d2<0) continue; const d=Math.round(Math.sqrt(d2)); if(d*d===d2) c+=d?2:1; } } return c; }
  const jacobi4=n=>{ let s=0; for(let d=1;d<=n;d++) if(n%d===0&&d%4!==0) s+=d; return 8*s; };
  function checkFour(f=r4){ for(let n=1;n<=300;n++){ const a=f(n), b=jacobi4(n); if(a!==b) throw Error('n = '+n+': '+a+' ways counted, Jacobi says '+b); if(a===0) throw Error(n+' is not a sum of four squares'); }
    return 'for every n from 1 to 300, the number of ways to write n as a² + b² + c² + d² (signs and order counted) equals 8 × the sum of its divisors not divisible by 4: Jacobi (1834); r₄(1) = 8, r₄(300) = '+f(300)+', and none is zero (Lagrange)'; }
  // 13 Pick's theorem
  function hull(P){ P=P.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]); const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); const lo=[],up=[]; for(const p of P){ while(lo.length>1&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0) lo.pop(); lo.push(p); } for(const p of P.reverse()){ while(up.length>1&&cr(up[up.length-2],up[up.length-1],p)<=0) up.pop(); up.push(p); } return lo.slice(0,-1).concat(up.slice(0,-1)); }
  function pick(H){ let A2=0,B=0; for(let i=0;i<H.length;i++){ const [x1,y1]=H[i],[x2,y2]=H[(i+1)%H.length]; A2+=x1*y2-x2*y1; B+=gcd(x2-x1,y2-y1); } A2=Math.abs(A2);
    const xs=H.map(p=>p[0]), ys=H.map(p=>p[1]); let I=0; for(let x=Math.min(...xs);x<=Math.max(...xs);x++) for(let y=Math.min(...ys);y<=Math.max(...ys);y++){ let inside=true, on=false; for(let i=0;i<H.length;i++){ const [x1,y1]=H[i],[x2,y2]=H[(i+1)%H.length], c=(x2-x1)*(y-y1)-(y2-y1)*(x-x1); if(c<0) inside=false; if(c===0&&Math.min(x1,x2)<=x&&x<=Math.max(x1,x2)&&Math.min(y1,y2)<=y&&y<=Math.max(y1,y2)) on=true; } if(inside&&!on) I++; }
    return {A2,B,I}; }
  function checkPick(f=pick){ const R=lcg(13); for(let t=0;t<200;t++){ const P=[...Array(6+((R()*8)|0))].map(()=>[(R()*20)|0,(R()*20)|0]), H=hull(P); if(H.length<3) continue; const r=f(H); if(r.A2!==2*r.I+r.B-2) throw Error('polygon '+t+': area '+r.A2/2+' but I + B/2 − 1 = '+(r.I+r.B/2-1)); }
    return '200 random pin-board polygons: every area, measured by the shoelace formula, equals (pins inside) + (pins on the edge)/2 − 1 exactly (Pick, 1899)'; }
  // 14 gambler's ruin
  const ruinFormula=(p,k,N)=>{ const q=1-p; if(p===.5) return k/N; const r=q/p; return (1-r**k)/(1-r**N); };
  function ruinDP(p,N){ // solve w_k = p w_{k+1} + q w_{k-1}, w_0 = 0, w_N = 1, by sweeping until still
    const w=new Float64Array(N+1); w[N]=1; for(let it=0;it<200000;it++){ let ch=0; for(let k=1;k<N;k++){ const v=p*w[k+1]+(1-p)*w[k-1]; ch=Math.max(ch,Math.abs(v-w[k])); w[k]=v; } if(ch<1e-15) break; } return w; }
  function checkRuin(f=ruinFormula){ for(const p of [.5,.47,.6]){ const w=ruinDP(p,20); for(let k=1;k<20;k++) if(Math.abs(w[k]-f(p,k,20))>1e-9) throw Error('p = '+p+', start '+k+': formula '+f(p,k,20)+', solve '+w[k]); }
    const R=lcg(14); let win=0; const T=20000; for(let t=0;t<T;t++){ let k=10; while(k>0&&k<20) k+=R()<.47?1:-1; if(k===20) win++; } if(Math.abs(win/T-f(.47,10,20))>.012) throw Error('simulation '+win/T);
    return 'start with $10, bet $1 a round, stop at $0 or $20: a fair coin wins '+(f(.5,10,20)*100).toFixed(1)+'% of the time; a 47% coin only '+(f(.47,10,20)*100).toFixed(1)+'% (formula = step-by-step solve to 10⁻⁹; 20,000 simulated nights: '+(win/T*100).toFixed(1)+'%)'; }
  // ============ the fifteenth: the sorting ants (Deneubourg et al. 1991, brood sorting) ============
  function sortAnts({M=40,items=320,ants=24,steps=120000,R,sense=true,k1=.1,k2=.3}){ const g=new Int8Array(M*M), at=(x,y)=>((y+M)%M)*M+((x+M)%M);
    for(let i=0;i<items;){ const c=(R()*M*M)|0; if(!g[c]){ g[c]=i%2?1:2; i++; } }
    const A=[...Array(ants)].map(()=>({x:(R()*M)|0,y:(R()*M)|0,c:0}));
    const local=(x,y,t)=>{ let s=0; for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++) if((dx||dy)&&g[at(x+dx,y+dy)]===t) s++; return s/8; };
    const score=()=>{ let same=0,n=0; for(let y=0;y<M;y++) for(let x=0;x<M;x++){ const t=g[y*M+x]; if(!t) continue; n++; same+=local(x,y,t)*8; } return n?same/n:0; };
    const before=score();
    function step(){ for(const a of A){ a.x=(a.x+((R()*3)|0)-1+M)%M; a.y=(a.y+((R()*3)|0)-1+M)%M; const i=at(a.x,a.y);
        if(!a.c&&g[i]){ const fr=local(a.x,a.y,g[i]), p=sense?(k1/(k1+fr))**2:.5; if(R()<p){ a.c=g[i]; g[i]=0; } }
        else if(a.c&&!g[i]){ const fr=local(a.x,a.y,a.c), p=sense?(fr/(k2+fr))**2:.5; if(R()<p){ g[i]=a.c; a.c=0; } } } }
    for(let s=0;s<steps;s++) step();
    return {before,after:score(),g,A,M,step,score}; }
  function checkSortAnts(f=sortAnts){ const on=f({R:lcg(91)}), off=f({R:lcg(91),sense:false});
    if(on.after<on.before*2.2) throw Error('sensing ants only raised like-neighbours from '+on.before.toFixed(2)+' to '+on.after.toFixed(2));
    if(off.after>off.before*1.5) throw Error('control: ants that pick up and drop at random sorted the brood anyway ('+off.after.toFixed(2)+')');
    return 'the sorting ants: 24 ants, 320 eggs of two kinds, no map and no boss; ants that pick up lonely eggs and drop them by their own kind raise the like-neighbours per egg from '+on.before.toFixed(2)+' to '+on.after.toFixed(2)+'; ants that pick up and drop at random (control) end at '+off.after.toFixed(2); }
  const CHECKS=[['1','checkTwins'],['2','checkGiant'],['3','checkPlatonic'],['4','checkCLT'],['5','checkBertrand'],['6','checkGamma'],['7','checkRamsey'],['8','checkFarey'],['9','checkMarriage'],['10','checkResistor'],['11','checkLagrange'],['12','checkFour'],['13','checkPick'],['14','checkRuin']];
  const API={PI,TAU,PHI,lcg,sieve,gcd,twins,checkTwins,giant,giantTheory,checkGiant,solid,countVEF,checkPlatonic,cltSample,checkCLT,bertrand,checkBertrand,GAMMA,harmonicGap,checkGamma,hasMonoTriangle,checkRamsey,farey,totient,checkFarey,prefs,galeShapley,blocking,checkMarriage,gridR,checkResistor,MU,grad,lagrange,checkLagrange,r4,jacobi4,checkFour,hull,pick,checkPick,ruinFormula,ruinDP,checkRuin,sortAnts,checkSortAnts,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const sa=checkSortAnts();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+sa+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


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


// PHOSPHOR_LIB: fourteen green-screen subjects and the fifteenth (the termites: Resnick's chip-piling, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const PHOSPHOR_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, E=Math.E;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const binom=(n,k)=>{ let r=1; for(let i=1;i<=k;i++) r=r*(n-k+i)/i; return r; };
  // 1 coupon collector
  const H=n=>{ let s=0; for(let k=1;k<=n;k++) s+=1/k; return s; };
  function couponChain(n){ // expected draws from k-collected state, solved backwards: E_k = 1 + (k/n) E_k + ((n-k)/n) E_{k+1}
    let e=0; for(let k=n-1;k>=0;k--) e=(1+(n-k)/n*e)/((n-k)/n); return e; }
  function couponSim(n,R){ const seen=new Uint8Array(n); let got=0, d=0; while(got<n){ const c=(R()*n)|0; d++; if(!seen[c]){ seen[c]=1; got++; } } return d; }
  function checkCoupon(f=couponChain){ const n=50, th=n*H(n); if(Math.abs(f(n)-th)>1e-9) throw Error('chain gives '+f(n)+', n·H(n) = '+th);
    const R=lcg(50); let s=0; const T=5000; for(let i=0;i<T;i++) s+=couponSim(n,R); s/=T; if(Math.abs(s-th)/th>.02) throw Error('5,000 collections averaged '+s.toFixed(1));
    return 'collecting all 50 stickers takes on average n·H(n) = '+th.toFixed(2)+' packets (the Markov chain solved backwards agrees to 10⁻⁹); 5,000 simulated collections averaged '+s.toFixed(1)+'; the last sticker alone costs 50'; }
  // 2 derangements
  const derangeRec=n=>{ let a=1,b=0; if(n===0) return 1; for(let k=2;k<=n;k++){ [a,b]=[b,(k-1)*(a+b)]; } return b; };
  function derangeBrute(n){ const p=[...Array(n).keys()]; let c=0; (function go(i){ if(i===n){ if(p.every((v,j)=>v!==j)) c++; return; } for(let j=i;j<n;j++){ [p[i],p[j]]=[p[j],p[i]]; go(i+1); [p[i],p[j]]=[p[j],p[i]]; } })(0); return c; }
  const fact=n=>{ let r=1; for(let i=2;i<=n;i++) r*=i; return r; };
  function checkDerange(f=derangeRec){ for(let n=1;n<=8;n++){ const a=f(n), b=derangeBrute(n); let ie=0; for(let k=0;k<=n;k++) ie+=(k%2?-1:1)*fact(n)/fact(k); if(a!==b||a!==Math.round(ie)) throw Error('n = '+n+': recursion '+a+', brute force '+b+', inclusion–exclusion '+ie); }
    for(let n=1;n<=15;n++) if(f(n)!==Math.round(fact(n)/E)) throw Error('!'+n+' is not the nearest whole number to '+n+'!/e');
    return 'hats handed back at random so nobody gets their own: !8 = '+f(8)+' ways, the same by recursion, by trying all 40,320 orders, and by inclusion–exclusion; !n is always the nearest whole number to n!/e, so the chance tends to 1/e = '+(1/E).toFixed(6); }
  // 3 the chaos game
  const TRI=[[0,0],[1,0],[.5,Math.sqrt(3)/2]];
  function chaos(n,R,fr=.5){ let x=R(), y=R()*.5; const P=[]; for(let i=0;i<n;i++){ const v=TRI[(R()*3)|0]; x+=(v[0]-x)*fr; y+=(v[1]-y)*fr; P.push([x,y]); } return P; }
  const bary=(x,y)=>{ const l3=y/(Math.sqrt(3)/2), l2=x-y/Math.sqrt(3), l1=1-l2-l3; return [l1,l2,l3]; };
  function inHole(x,y,depth){ let [a,b,c]=bary(x,y); for(let d=0;d<depth;d++){ if(a<.5-1e-12&&b<.5-1e-12&&c<.5-1e-12) return true; if(a>=.5){ a=2*a-1; b*=2; c*=2; } else if(b>=.5){ b=2*b-1; a*=2; c*=2; } else { c=2*c-1; a*=2; b*=2; } } return false; }
  function boxDim(P){ const cnt=k=>{ const s=new Set(); for(const [x,y] of P) s.add(Math.floor(x*k)+','+Math.floor(y*k)); return s.size; }; const a=8, b=256; return Math.log(cnt(b)/cnt(a))/Math.log(b/a); }
  function checkChaos(f=chaos){ const P=f(200000,lcg(3)); for(let i=20;i<P.length;i++) if(inHole(P[i][0],P[i][1],12)) throw Error('point '+i+' fell into a hole of the triangle');
    const d=boxDim(P.slice(20)), th=Math.log(3)/Math.log(2); if(Math.abs(d-th)>.05) throw Error('box dimension '+d.toFixed(3)+', expected log 3/log 2 = '+th.toFixed(3));
    return 'jumping halfway to a random corner 200,000 times: after the first 20 jumps no point ever lands in any of the triangle’s holes (checked 12 levels deep), and box-counting gives dimension '+d.toFixed(3)+' (Sierpiński: log 3/log 2 = '+th.toFixed(3)+')'; }
  // 4 the dragon curve (paper folding)
  function foldTurns(n){ let s=[]; for(let i=0;i<n;i++) s=[...s,1,...s.slice().reverse().map(t=>-t)]; return s; } // 1 = left
  const ruleTurn=k=>{ const low=k&-k; return (k&(low<<1))?-1:1; }; // k = 1..2^n−1
  function dragonPath(turns){ let x=0,y=0,d=0; const P=[[0,0]]; const step=()=>{ x+=[1,0,-1,0][d]; y+=[0,1,0,-1][d]; P.push([x,y]); }; step(); for(const t of turns){ d=(d+(t>0?1:3))%4; step(); } return P; }
  function checkDragon(f=foldTurns){ const n=14, T=f(n); if(T.length!==2**n-1) throw Error('folds gave '+T.length+' creases');
    for(let k=1;k<=T.length;k++) if(T[k-1]!==ruleTurn(k)) throw Error('crease '+k+' disagrees with the bit rule');
    const P=dragonPath(T), E2=new Set(); for(let i=1;i<P.length;i++){ const a=P[i-1].join(), b=P[i].join(), key=a<b?a+'|'+b:b+'|'+a; if(E2.has(key)) throw Error('the curve retraces edge '+key); E2.add(key); }
    const end=P[P.length-1], r=Math.hypot(...end); if(Math.abs(r-2**(n/2))>1e-9) throw Error('end-to-end '+r+', expected 2^(n/2)');
    return 'fold a strip in half 14 times: the 16,383 creases match the rule "look at the bit above the lowest 1", the 16,384 unfolded segments never run over the same edge twice, and the ends sit exactly 2^7 = 128 apart'; }
  // 5 Newton's cradle
  function cradle(m,v){ v=v.slice(); let hit=true, n=0; while(hit&&n<10000){ hit=false; for(let i=0;i<v.length-1;i++) if(v[i]>v[i+1]+1e-15){ const a=m[i], b=m[i+1], u1=v[i], u2=v[i+1]; v[i]=((a-b)*u1+2*b*u2)/(a+b); v[i+1]=((b-a)*u2+2*a*u1)/(a+b); hit=true; n++; } } return v; }
  function checkCradle(f=cradle){ const m=[1,1,1,1,1]; const P=v=>v.reduce((s,x,i)=>s+m[i]*x,0), K=v=>v.reduce((s,x,i)=>s+m[i]*x*x/2,0);
    for(const k of [1,2,3]){ const v0=m.map((_,i)=>i<k?1:0), v=f(m,v0); if(Math.abs(P(v)-P(v0))>1e-12||Math.abs(K(v)-K(v0))>1e-12) throw Error('momentum or energy lost'); const out=v.filter(x=>Math.abs(x-1)<1e-12).length, still=v.filter(x=>Math.abs(x)<1e-12).length; if(out!==k||still!==5-k) throw Error(k+' in gave '+out+' out'); for(let i=0;i<5-k;i++) if(Math.abs(v[i])>1e-12) throw Error('the wrong balls moved'); }
    const odd=f([1,1,2,1,1],[1,0,0,0,0]); if(odd.filter(x=>Math.abs(x-1)<1e-9).length===1&&odd.filter(x=>Math.abs(x)<1e-9).length===4) throw Error('a heavy middle ball still gave a clean 1-out');
    return 'five equal balls, collisions perfectly elastic: lift 1, 2 or 3 and exactly 1, 2 or 3 fly off the far end while the rest stay still, with momentum and energy kept to 10⁻¹²; make the middle ball twice as heavy and the clean swap breaks'; }
  // 6 Pólya's return
  function return1D(n){ // probability of having returned to 0 by step 2n, by stepping the distribution and absorbing at 0
    let p=new Map([[1,.5],[-1,.5]]), back=0; for(let s=2;s<=2*n;s++){ const q=new Map(); for(const [x,w] of p){ for(const d of [1,-1]){ const y=x+d; if(y===0) back+=w/2; else q.set(y,(q.get(y)||0)+w/2); } } p=q; } return back; }
  function return3D(walks,steps,R){ let back=0; for(let w=0;w<walks;w++){ let x=0,y=0,z=0; for(let s=0;s<steps;s++){ const r=(R()*6)|0; if(r===0)x++; else if(r===1)x--; else if(r===2)y++; else if(r===3)y--; else if(r===4)z++; else z--; if(!x&&!y&&!z){ back++; break; } } } return back/walks; }
  function checkPolya(f=return1D){ for(const n of [5,20,60]){ const a=f(n), b=1-binom(2*n,n)/4**n; if(Math.abs(a-b)>1e-12) throw Error('1D return by step '+2*n+': '+a+' vs 1 − C(2n,n)/4ⁿ = '+b); }
    const p3=return3D(4000,3000,lcg(3)); if(!(p3>.29&&p3<.3405+.012)) throw Error('3D return chance '+p3);
    return 'a drunk on a line is back home by step 120 with chance '+(f(60)*100).toFixed(2)+'% (exactly 1 − C(2n,n)/4ⁿ) and certainly in the end; a bird lost in 3D gets home in 3,000 steps only '+(p3*100).toFixed(1)+'% of the time (Pólya: 34.05% ever, never more)'; }
  // 7 the secretary problem
  const secP=(n,r)=>{ if(r===1) return 1/n; let s=0; for(let i=r;i<=n;i++) s+=1/(i-1); return (r-1)/n*s; };
  function secDP(n){ // backward induction over position: value of continuing; accept the k-th applicant if best so far and k/n beats continuing
    let cont=0, cut=n; for(let k=n;k>=1;k--){ const accept=k/n; const vk=(1/k)*Math.max(accept,cont)+(1-1/k)*cont; if(accept>=cont) cut=k; cont=vk; } return {p:cont,cut}; }
  function checkSecretary(f=secDP){ const n=100, r=f(n); let best=0,br=0; for(let k=1;k<=n;k++){ const p=secP(n,k); if(p>best){ best=p; br=k; } } if(r.cut!==br||Math.abs(r.p-best)>1e-12) throw Error('backward induction says start at '+r.cut+' ('+r.p+'), the formula says '+br+' ('+best+')');
    const R=lcg(7); let w=0; const T=40000; for(let t=0;t<T;t++){ const a=[...Array(n).keys()]; for(let i=n-1;i>0;i--){ const j=(R()*(i+1))|0; [a[i],a[j]]=[a[j],a[i]]; } let m=-1; for(let i=0;i<br-1;i++) m=Math.max(m,a[i]); let pick=a[n-1]; for(let i=br-1;i<n;i++) if(a[i]>m){ pick=a[i]; break; } if(pick===n-1) w++; }
    if(Math.abs(w/T-best)>.01) throw Error('simulation '+w/T);
    return '100 applicants, one look each: skip the first '+(br-1)+', then take the first who beats them all; this wins the very best '+(best*100).toFixed(2)+'% of the time (backward induction and the formula agree; 40,000 trials: '+(w/T*100).toFixed(1)+'%; the limit is 1/e)'; }
  // 8 perfect shuffles
  function outShuffle(d){ const h=d.length/2, o=[]; for(let i=0;i<h;i++) o.push(d[i],d[h+i]); return o; }
  function inShuffle(d){ const h=d.length/2, o=[]; for(let i=0;i<h;i++) o.push(d[h+i],d[i]); return o; }
  const ordMod=(a,m)=>{ let x=a%m,k=1; while(x!==1){ x=x*a%m; k++; } return k; };
  function checkShuffle(fo=outShuffle){ const deck=[...Array(52).keys()], ret=(f)=>{ let d=f(deck),k=1; while(d.some((v,i)=>v!==i)){ d=f(d); k++; if(k>1000) return -1; } return k; };
    const o=ret(fo), i=ret(inShuffle); if(o!==8) throw Error('out-shuffles to return: '+o); if(i!==52) throw Error('in-shuffles to return: '+i); if(ordMod(2,51)!==8||ordMod(2,53)!==52) throw Error('orders of 2 wrong');
    return 'a perfect riffle that keeps the top card on top restores a 52-card deck after exactly 8 shuffles (2⁸ ≡ 1 mod 51); one that tucks the top card in needs 52 (2 has order 52 mod 53)'; }
  // 9 Braess's paradox
  function braess(drivers,shortcut){ // best-response dynamics, one driver at a time, until nobody can do better
    const routes=shortcut?[['SA','AE'],['SB','BE'],['SA','AB','BE']]:[['SA','AE'],['SB','BE']]; const cnt=routes.map(()=>0); cnt[0]=drivers; const who=new Array(drivers).fill(0);
    const cost=(c)=>{ const load={SA:0,AE:0,SB:0,BE:0,AB:0}; routes.forEach((r,i)=>r.forEach(e=>load[e]+=c[i])); const ec={SA:load.SA/100,AE:45,SB:45,BE:load.BE/100,AB:0}; return routes.map(r=>r.reduce((s,e)=>s+ec[e],0)); };
    for(let pass=0;pass<50;pass++){ let moved=false; for(let d=0;d<drivers;d++){ const cur=who[d]; let best=cur, bc=Infinity; for(let r=0;r<routes.length;r++){ const c=cnt.slice(); c[cur]--; c[r]++; const t=cost(c)[r]; if(t<bc-1e-9){ bc=t; best=r; } } if(best!==cur){ cnt[cur]--; cnt[best]++; who[d]=best; moved=true; } } if(!moved) break; }
    const c=cost(cnt); let tot=0; cnt.forEach((n,i)=>tot+=n*c[i]); return {cnt,avg:tot/drivers}; }
  function checkBraess(f=braess){ const a=f(4000,false), b=f(4000,true); if(Math.abs(a.avg-65)>.03) throw Error('without the shortcut the trip takes '+a.avg); if(Math.abs(b.avg-80)>.03) throw Error('with the shortcut the trip takes '+b.avg);
    return '4,000 drivers each choosing their fastest road: the trip takes '+a.avg.toFixed(1)+' minutes; open a free shortcut and, once everyone has re-chosen, it takes '+b.avg.toFixed(1)+' minutes for everybody (Braess, 1968)'; }
  // 10 Parrondo's paradox
  function parrondoDrift(mix,eps=.005){ // exact: stationary distribution of capital mod 3, then the expected step
    const pA=.5-eps, p1=.1-eps, p2=.75-eps, pw=r=>mix==='A'?pA:mix==='B'?(r===0?p1:p2):.5*pA+.5*(r===0?p1:p2);
    let pi=[1/3,1/3,1/3]; for(let it=0;it<5000;it++){ const q=[0,0,0]; for(let r=0;r<3;r++){ const p=pw(r); q[(r+1)%3]+=pi[r]*p; q[(r+2)%3]+=pi[r]*(1-p); } pi=q; } let d=0; for(let r=0;r<3;r++) d+=pi[r]*(2*pw(r)-1); return d; }
  function checkParrondo(f=parrondoDrift){ const a=f('A'), b=f('B'), m=f('AB'); if(!(a<0&&b<0)) throw Error('a game meant to lose is winning: A '+a+', B '+b); if(!(m>0)) throw Error('mixing the games still loses: '+m);
    const R=lcg(10); let cap=0; for(let i=0;i<400000;i++){ const useA=R()<.5, p=useA?.495:(((cap%3)+3)%3===0?.095:.745); cap+=R()<p?1:-1; } if(!(cap>0)) throw Error('simulated mix lost: '+cap);
    return 'two coin games that each lose on their own (A drifts '+a.toFixed(4)+', B '+b.toFixed(4)+' per toss) win when played at random in turn (+'+m.toFixed(4)+' per toss, from the exact mod-3 chain); 400,000 simulated tosses end at +'+cap; }
  // 11 Lights Out over GF(2)
  function lightsMatrix(n){ const N=n*n, A=[...Array(N)].map(()=>new Uint8Array(N)); for(let y=0;y<n;y++) for(let x=0;x<n;x++){ const i=y*n+x; for(const [dx,dy] of [[0,0],[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx,Y=y+dy; if(X>=0&&Y>=0&&X<n&&Y<n) A[Y*n+X][i]=1; } } return A; }
  function solveGF2(A,b){ const N=A.length, M=A.map((r,i)=>[...r,b?b[i]:0]); let row=0; const piv=[]; for(let c=0;c<N&&row<N;c++){ let p=row; while(p<N&&!M[p][c]) p++; if(p===N) continue; [M[row],M[p]]=[M[p],M[row]]; for(let r=0;r<N;r++) if(r!==row&&M[r][c]) for(let k=c;k<=N;k++) M[r][k]^=M[row][k]; piv.push(c); row++; }
    for(let r=row;r<N;r++) if(M[r][N]) return {rank:row,x:null}; const x=new Uint8Array(N); piv.forEach((c,r)=>x[c]=M[r][N]); return {rank:row,x}; }
  function checkLights(f=solveGF2){ const A=lightsMatrix(5), r=f(A,null).rank; if(r!==23) throw Error('rank '+r+', expected 23');
    const R=lcg(11); let solved=0, unsolvable=0; for(let t=0;t<200;t++){ const press=Uint8Array.from({length:25},()=>R()<.5?1:0), b=new Uint8Array(25); for(let i=0;i<25;i++) for(let j=0;j<25;j++) b[i]^=A[i][j]&press[j]; const s=f(A,b); if(!s.x) throw Error('a board made by pressing buttons was called unsolvable');
      const lit=b.slice(); for(let j=0;j<25;j++) if(s.x[j]) for(let i=0;i<25;i++) lit[i]^=A[i][j]; if(lit.some(v=>v)) throw Error('the solution left lights on'); solved++; const rnd=Uint8Array.from({length:25},()=>R()<.5?1:0); if(!f(A,rnd).x) unsolvable++; }
    if(unsolvable<100||unsolvable>200) throw Error('random boards unsolvable '+unsolvable+' of 200; expect about 3/4');
    return '5 × 5 Lights Out: the press-matrix has rank 23 over GF(2), so exactly 2²³ of the 2²⁵ boards can be cleared (1 in 4); 200 scrambled boards solved and verified dark; '+unsolvable+' of 200 random boards rightly refused'; }
  // 12 the ballot problem
  function aheadPaths(a,b){ // paths from (0,0) where A's count stays strictly ahead after the first vote
    const W=[...Array(a+1)].map(()=>new Float64Array(b+1)); W[0][0]=1; for(let i=0;i<=a;i++) for(let j=0;j<=b;j++){ if(!i&&!j) continue; if(i<=j){ W[i][j]=0; continue; } W[i][j]=(i?W[i-1][j]:0)+(j?W[i][j-1]:0); } return W[a][b]; }
  function checkBallot(f=aheadPaths){ for(const [a,b] of [[3,2],[10,4],[60,40],[51,50]]){ const p=f(a,b)/binom(a+b,a), w=(a-b)/(a+b); if(Math.abs(p-w)>1e-9) throw Error(a+' to '+b+': counted '+p+', theorem '+w); }
    return 'count the ballots one by one: if A wins 60 to 40, the chance A was ahead the whole way is exactly (60 − 40)/(60 + 40) = 0.2 (Bertrand, 1887); checked by counting every order for 3:2, 10:4, 60:40 and 51:50 ('+(f(51,50)/binom(101,51)).toFixed(4)+')'; }
  // 13 the egg drop
  function eggDP(e,F){ // fewest drops that always find the critical floor
    const D=[...Array(e+1)].map(()=>new Int32Array(F+1)); for(let f=1;f<=F;f++) D[1][f]=f; for(let k=2;k<=e;k++) for(let f=1;f<=F;f++){ let best=1e9; for(let x=1;x<=f;x++){ const w=1+Math.max(D[k-1][x-1],D[k][f-x]); if(w<best) best=w; } D[k][f]=best; } return D[e][F]; }
  const eggReach=(e,d)=>{ let s=0; for(let i=1;i<=e;i++) s+=binom(d,i); return s; };
  function checkEgg(f=eggDP){ if(f(2,100)!==14) throw Error('2 eggs, 100 floors: '+f(2,100)+' drops'); for(let e=1;e<=3;e++) for(const F of [10,36,100,150]){ let d=0; while(eggReach(e,d)<F) d++; if(f(e,F)!==d) throw Error(e+' eggs, '+F+' floors: '+f(e,F)+' vs '+d); }
    return 'two eggs, a 100-storey building: 14 drops always find the highest safe floor (start at 14, then 27, 39 …) and 13 can fail; the brute-force plan matches "floors reachable = C(d,1) + … + C(d,e)" for 1–3 eggs'; }
  // 14 the Kruskal count
  function kruskal(R,dependent=true){ const deck=[]; for(let s=0;s<4;s++) for(let v=1;v<=13;v++) deck.push(v>10?5:v); for(let i=51;i>0;i--){ const j=(R()*(i+1))|0; [deck[i],deck[j]]=[deck[j],deck[i]]; }
    const end=(p,rr)=>{ let last=p; while(p<52){ last=p; p+=dependent?deck[p]:1+((rr()*10)|0); } return last; }; const a=(R()*10)|0, b=(R()*10)|0; if(dependent) return end(a)===end(b); const r1=lcg((R()*1e9)|0), r2=lcg((R()*1e9)|0); return end(a,r1)===end(b,r2); }
  function checkKruskal(f=kruskal){ const R=lcg(14), T=20000; let s=0, c=0; for(let i=0;i<T;i++){ if(f(R)) s++; if(f(R,false)) c++; } const p=s/T, q=c/T; if(p<.8) throw Error('the trick worked only '+(p*100).toFixed(1)+'%'); if(q>.4) throw Error('control: unlinked jumpers met '+(q*100).toFixed(1)+'%');
    return 'Kruskal’s card trick: two people secretly start on any of the first ten cards and hop by each card’s value (faces count 5); in 20,000 shuffled decks they end on the same card '+(p*100).toFixed(1)+'% of the time; hoppers who ignore the cards (control) meet only '+(q*100).toFixed(1)+'%'; }
  // ============ the fifteenth: the termites (Resnick 1994, wood-chip piling) ============
  function termites({M=50,chips=500,bugs=60,steps=60000,R,smart=true}){ const g=new Uint8Array(M*M), at=(x,y)=>((y+M)%M)*M+((x+M)%M); for(let i=0;i<chips;){ const c=(R()*M*M)|0; if(!g[c]){ g[c]=1; i++; } }
    const B=[...Array(bugs)].map(()=>({x:(R()*M)|0,y:(R()*M)|0,c:0,cool:0}));
    const piles=()=>{ const seen=new Uint8Array(M*M); let n=0, big=0; for(let i=0;i<M*M;i++) if(g[i]&&!seen[i]){ n++; let s=0; const st=[i]; seen[i]=1; while(st.length){ const j=st.pop(); s++; const x=j%M, y=(j/M)|0; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const k=at(x+dx,y+dy); if(g[k]&&!seen[k]){ seen[k]=1; st.push(k); } } } if(s>big) big=s; } return {n,big}; };
    const before=piles();
    function step(){ for(const b of B){ b.x=(b.x+((R()*3)|0)-1+M)%M; b.y=(b.y+((R()*3)|0)-1+M)%M; if(b.cool){ b.cool--; continue; } const i=at(b.x,b.y);
        if(!b.c&&g[i]){ g[i]=0; b.c=1; b.cool=3; }
        else if(b.c){ if(smart?g[i]:R()<.02){ // drop next to a chip (smart) or anywhere at random (control)
            let placed=false; for(const [dx,dy] of [[0,0],[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,-1],[1,-1],[-1,1]]){ const k=at(b.x+dx,b.y+dy); if(!g[k]){ g[k]=1; placed=true; break; } } if(placed){ b.c=0; b.cool=6; } } } } }
    for(let s=0;s<steps;s++) step(); const carried=B.reduce((s,b)=>s+b.c,0);
    return {before,after:piles(),g,B,M,step,piles,carried}; }
  function checkTermites(f=termites){ const on=f({R:lcg(15)}), off=f({R:lcg(15),smart:false});
    if(!(on.after.n<on.before.n*.4)) throw Error('chip-stacking termites only cut the piles from '+on.before.n+' to '+on.after.n);
    if(!(off.after.n>off.before.n*.7)) throw Error('control: randomly dropping termites gathered the chips anyway ('+off.after.n+' piles)');
    return 'the termites: 60 bugs, 500 wood chips, each bug follows one rule (pick up a chip, drop it beside another chip); the scatter goes from '+on.before.n+' piles to '+on.after.n+' (largest '+on.after.big+' chips); bugs that drop at random (control) leave '+off.after.n; }
  const CHECKS=[['1','checkCoupon'],['2','checkDerange'],['3','checkChaos'],['4','checkDragon'],['5','checkCradle'],['6','checkPolya'],['7','checkSecretary'],['8','checkShuffle'],['9','checkBraess'],['10','checkParrondo'],['11','checkLights'],['12','checkBallot'],['13','checkEgg'],['14','checkKruskal']];
  const API={PI,TAU,lcg,binom,H,couponChain,couponSim,checkCoupon,derangeRec,derangeBrute,checkDerange,TRI,chaos,inHole,boxDim,checkChaos,foldTurns,ruleTurn,dragonPath,checkDragon,cradle,checkCradle,return1D,return3D,checkPolya,secP,secDP,checkSecretary,outShuffle,inShuffle,checkShuffle,braess,checkBraess,parrondoDrift,checkParrondo,lightsMatrix,solveGF2,checkLights,aheadPaths,checkBallot,eggDP,eggReach,checkEgg,kruskal,checkKruskal,termites,checkTermites,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const tm=checkTermites();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+tm+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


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


// POP_LIB: the mathematics behind thirteen pop-art panels and the fourteenth, the comic book that checks them all.
const POP_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, hyp=Math.hypot;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // 1 ---- Game of Life (torus)
  function life(g,W,H){ const n=new Uint8Array(W*H); for(let y=0;y<H;y++) for(let x=0;x<W;x++){ let c=0; for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++) if(dx||dy) c+=g[((y+dy+H)%H)*W+(x+dx+W)%W]; const a=g[y*W+x]; n[y*W+x]=(c===3||(a&&c===2))?1:0; } return n; }
  const place=(W,H,cells,ox,oy)=>{ const g=new Uint8Array(W*H); for(const [x,y] of cells) g[(oy+y)*W+ox+x]=1; return g; };
  const GLIDER=[[1,0],[2,1],[0,2],[1,2],[2,2]], DIEHARD=[[6,0],[0,1],[1,1],[1,2],[5,2],[6,2],[7,2]];
  function checkLife(step=life){ const W=40,H=40; let g=place(W,H,GLIDER,5,5); for(let i=0;i<4;i++) g=step(g,W,H); const want=place(W,H,GLIDER,6,6); if(g.some((v,i)=>v!==want[i])) throw Error('glider did not reappear one cell diagonally after 4 generations');
    let b=place(W,H,[[0,0],[1,0],[2,0]],10,10); const b0=b.slice(); b=step(b,W,H); if(b.every((v,i)=>v===b0[i])) throw Error('blinker did not blink'); b=step(b,W,H); if(b.some((v,i)=>v!==b0[i])) throw Error('blinker period is not 2');
    const D=80; let d=place(D,D,DIEHARD,36,38), gen=0; while(d.some(v=>v)&&gen<200){ d=step(d,D,D); gen++; } if(gen!==130) throw Error('diehard died at generation '+gen+', not 130');
    return 'a glider reappears one cell along the diagonal every 4 generations; a blinker has period 2; diehard (7 cells) lives exactly 130 generations and vanishes'; }
  // 2 ---- Kuramoto fireflies, Lorentzian frequencies of half-width γ: Kc = 2γ, r∞ = √(1 − Kc/K)
  function kuramoto(N,K,gam,R,T=60,dt=.05){ const w=new Float64Array(N), th=new Float64Array(N); for(let i=0;i<N;i++){ w[i]=gam*Math.tan(PI*(R()-.5)); th[i]=R()*TAU; } let rs=0,n=0;
    for(let t=0;t<T;t+=dt){ let C=0,S=0; for(let i=0;i<N;i++){ C+=Math.cos(th[i]); S+=Math.sin(th[i]); } C/=N; S/=N; const r=hyp(C,S), psi=Math.atan2(S,C); for(let i=0;i<N;i++) th[i]+=dt*(w[i]+K*r*Math.sin(psi-th[i])); if(t>T*.6){ rs+=r; n++; } } return rs/n; }
  function checkKuramoto(k=kuramoto){ const g=.5, hi=k(3000,4*g,g,lcg(7)), lo=k(3000,.8*g,g,lcg(8)), want=Math.sqrt(1-.5);
    if(Math.abs(hi-want)>.06) throw Error('at K = 4γ the order is '+hi.toFixed(3)+', theory √(1 − Kc/K) = '+want.toFixed(3)); if(lo>.12) throw Error('below Kc the fireflies synchronised anyway (r = '+lo.toFixed(3)+')');
    return '3,000 fireflies: above the critical coupling (K = 4γ) they settle to order r = '+hi.toFixed(3)+' (Kuramoto: √(1 − 2γ/K) = 0.707); below it (K = 0.8γ) r = '+lo.toFixed(3)+', no sync'; }
  // 3 ---- Dijkstra vs Bellman–Ford
  function graph(n,R){ const E=[]; for(let i=0;i<n;i++) for(let j=0;j<n;j++) if(i!==j&&R()<.18) E.push([i,j,1+R()*9]); return E; }
  function dijkstra(n,E,s){ const adj=[...Array(n)].map(()=>[]); for(const [a,b,w] of E) adj[a].push([b,w]); const d=new Array(n).fill(Infinity), done=new Array(n).fill(false); d[s]=0;
    for(let it=0;it<n;it++){ let u=-1; for(let i=0;i<n;i++) if(!done[i]&&(u<0||d[i]<d[u])) u=i; if(u<0||d[u]===Infinity) break; done[u]=true; for(const [v,w] of adj[u]) if(d[u]+w<d[v]) d[v]=d[u]+w; } return d; }
  function bellman(n,E,s){ const d=new Array(n).fill(Infinity); d[s]=0; for(let i=0;i<n-1;i++) for(const [a,b,w] of E) if(d[a]+w<d[b]) d[b]=d[a]+w; return d; }
  function checkDijkstra(f=dijkstra){ const R=lcg(3); let pairs=0; for(let t=0;t<60;t++){ const n=12+(R()*20|0), E=graph(n,R), d=f(n,E,0), b=bellman(n,E,0); for(let i=0;i<n;i++){ if(!(d[i]===b[i]||Math.abs(d[i]-b[i])<1e-9)) throw Error('Dijkstra and Bellman–Ford disagree'); pairs++; }
      for(const [a,c,w] of E) if(d[a]+w<d[c]-1e-9) throw Error('a shorter path was missed (triangle inequality broken)'); }
    return '60 random weighted graphs, '+pairs+' distances: Dijkstra’s greedy answer equals Bellman–Ford’s exhaustive one every time, and no edge offers a shortcut'; }
  // 4 ---- L-system tree
  function lsys(ax,rules,n){ let s=ax; for(let i=0;i<n;i++){ let o=''; for(const c of s) o+=rules[c]||c; s=o; } return s; }
  const TREE={ax:'X',rules:{X:'F[+X][-X]FX',F:'FF'}};
  function checkLsys(f=lsys){ for(let n=0;n<=7;n++){ const s=f(TREE.ax,TREE.rules,n), F=[...s].filter(c=>c==='F').length, X=[...s].filter(c=>c==='X').length;
      if(X!==Math.pow(3,n)) throw Error('generation '+n+' has '+X+' buds, not 3^n'); if(F!==fcount(n)) throw Error('stem count off at '+n); let depth=0; for(const c of s){ if(c==='[') depth++; if(c===']') depth--; if(depth<0) throw Error('branch closed before opening'); } if(depth) throw Error('unclosed branch'); }
    return 'for 7 generations: buds triple each time (3ⁿ), stem segments follow F(n+1) = 2F(n) + 2·3ⁿ, and every branch that opens closes'; }
  function fcount(n){ let F=0,X=1; for(let i=0;i<n;i++){ const nF=2*F+2*X; X=3*X; F=nF; } return F; }
  // 5 ---- Lloyd relaxation of Voronoi cells (energy only goes down)
  function lloyd(S,R,iters,M=6000){ const P=[...Array(M)].map(()=>[R(),R()]), E=[]; S=S.map(s=>s.slice());
    for(let it=0;it<iters;it++){ const sx=new Float64Array(S.length),sy=new Float64Array(S.length),c=new Float64Array(S.length); let e=0; for(const p of P){ let b=0,bd=9; for(let i=0;i<S.length;i++){ const d=(p[0]-S[i][0])**2+(p[1]-S[i][1])**2; if(d<bd){ bd=d; b=i; } } e+=bd; sx[b]+=p[0]; sy[b]+=p[1]; c[b]++; }
      E.push(e/M); S=S.map((s,i)=>c[i]?[sx[i]/c[i],sy[i]/c[i]]:s); } return {S,E}; }
  function checkLloyd(f=lloyd){ const R=lcg(11), S=[...Array(24)].map(()=>[R(),R()]), r=f(S,lcg(12),25); for(let i=1;i<r.E.length;i++) if(r.E[i]>r.E[i-1]+1e-12) throw Error('energy went up at step '+i);
    const drop=1-r.E[r.E.length-1]/r.E[0]; if(drop<.2) throw Error('relaxation barely moved');
    return '24 seeds, 25 rounds of "move each seed to the middle of its cell": the spread energy never rises once and falls by '+(100*drop).toFixed(0)+'% as the cells even out toward honeycomb'; }
  // 6 ---- boids (alignment only, Vicsek-like with no noise)
  function flock(N,R,align,steps=300){ const B=[...Array(N)].map(()=>({x:R()*10,y:R()*10,a:R()*TAU})); const r2=4;
    for(let s=0;s<steps;s++){ const na=B.map(b=>{ let C=0,S=0; for(const o of B){ const dx=o.x-b.x, dy=o.y-b.y; if(dx*dx+dy*dy<r2){ C+=Math.cos(o.a); S+=Math.sin(o.a); } } return b.a+align*Math.atan2(Math.sin(Math.atan2(S,C)-b.a),Math.cos(Math.atan2(S,C)-b.a)); });
      B.forEach((b,i)=>{ b.a=na[i]; b.x=(b.x+Math.cos(b.a)*.05+10)%10; b.y=(b.y+Math.sin(b.a)*.05+10)%10; }); }
    let C=0,S=0; for(const b of B){ C+=Math.cos(b.a); S+=Math.sin(b.a); } return hyp(C,S)/N; }
  function checkFlock(f=flock){ const on=f(150,lcg(5),.5), off=f(150,lcg(5),0); if(on<.95) throw Error('with alignment the flock only reached order '+on.toFixed(3)); if(off>.25) throw Error('without alignment the birds lined up anyway ('+off.toFixed(3)+')');
    return '150 birds that each turn halfway toward their neighbours’ average heading end up flying together (order '+on.toFixed(3)+' of 1); control, with the rule off, they stay scattered ('+off.toFixed(3)+')'; }
  // 7 ---- Bézier curves
  function casteljau(P,t){ let Q=P.map(p=>p.slice()); while(Q.length>1){ const N=[]; for(let i=0;i<Q.length-1;i++) N.push([Q[i][0]+(Q[i+1][0]-Q[i][0])*t,Q[i][1]+(Q[i+1][1]-Q[i][1])*t]); Q=N; } return Q[0]; }
  const binom=(n,k)=>{ let r=1; for(let i=1;i<=k;i++) r=r*(n-k+i)/i; return r; };
  function bernstein(P,t){ const n=P.length-1; let x=0,y=0; P.forEach((p,i)=>{ const b=binom(n,i)*Math.pow(t,i)*Math.pow(1-t,n-i); x+=b*p[0]; y+=b*p[1]; }); return [x,y]; }
  function checkBezier(f=casteljau){ const R=lcg(17); let worst=0; for(let k=0;k<40;k++){ const n=2+(R()*6|0), P=[...Array(n+1)].map(()=>[R()*10,R()*10]);
      for(let i=0;i<=50;i++){ const t=i/50, a=f(P,t), b=bernstein(P,t); worst=Math.max(worst,hyp(a[0]-b[0],a[1]-b[1])); } const h=1e-6, d=f(P,h), want=[n*(P[1][0]-P[0][0]),n*(P[1][1]-P[0][1])]; if(hyp((d[0]-P[0][0])/h-want[0],(d[1]-P[0][1])/h-want[1])>1e-3*hyp(...want)+1e-3) throw Error('starting direction is not n·(P1 − P0)');
      const e=f(P,1); if(hyp(e[0]-P[n][0],e[1]-P[n][1])>1e-12) throw Error('curve does not end on the last point'); }
    if(worst>1e-12) throw Error('de Casteljau and Bernstein disagree by '+worst); return '40 random curves of degree 2–7: repeated "go part of the way" (de Casteljau) equals the Bernstein polynomial to '+worst.toExponential(0)+'; every curve starts heading n·(P1 − P0) and ends exactly on the last point'; }
  // 8 ---- Hilbert curve
  function d2xy(n,d){ let x=0,y=0,t=d; for(let s=1;s<n;s*=2){ const rx=1&(t/2), ry=1&(t^rx); if(ry===0){ if(rx===1){ x=s-1-x; y=s-1-y; } [x,y]=[y,x]; } x+=s*rx; y+=s*ry; t=Math.floor(t/4); } return [x,y]; }
  function checkHilbert(f=d2xy){ for(let o=1;o<=7;o++){ const n=1<<o, seen=new Set(); let p=f(n,0); for(let d=0;d<n*n;d++){ const q=f(n,d), key=q[0]*n+q[1]; if(seen.has(key)) throw Error('a square visited twice (order '+o+')'); seen.add(key); if(d&&Math.abs(q[0]-p[0])+Math.abs(q[1]-p[1])!==1) throw Error('the curve jumps at step '+d+' (order '+o+')'); p=q; } }
    return 'orders 1–7 (up to 16,384 squares): the curve visits every square exactly once, each step to a neighbour, a line that fills a square'; }
  // 9 ---- site percolation on the square lattice (pc ≈ 0.5927)
  function spans(L,p,R){ const open=new Uint8Array(L*L).map(()=>R()<p?1:0), seen=new Uint8Array(L*L), st=[]; for(let x=0;x<L;x++) if(open[x]){ seen[x]=1; st.push(x); }
    while(st.length){ const i=st.pop(), x=i%L, y=(i/L)|0; if(y===L-1) return true; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx, Y=y+dy; if(X<0||Y<0||X>=L||Y>=L) continue; const j=Y*L+X; if(open[j]&&!seen[j]){ seen[j]=1; st.push(j); } } } return false; }
  function checkPerc(f=spans){ const R=lcg(23), T=200, frac=p=>{ let c=0; for(let t=0;t<T;t++) if(f(64,p,R)) c++; return c/T; }, lo=frac(.5), hi=frac(.69);
    if(lo>.15) throw Error('at p = 0.50 it spanned '+(lo*100).toFixed(0)+'% of the time'); if(hi<.85) throw Error('at p = 0.69 it spanned only '+(hi*100).toFixed(0)+'%');
    return '200 grids of 64×64 each: with half the squares open, a path crosses top to bottom only '+(lo*100).toFixed(0)+'% of the time; at 69% open it crosses '+(hi*100).toFixed(0)+'%: the switch is near p_c ≈ 0.593'; }
  // 10 ---- 2D Ising, Metropolis vs Onsager
  function ising(L,T,R,sweeps){ const s=new Int8Array(L*L).fill(1); let m=0,n=0; for(let sw=0;sw<sweeps;sw++){ for(let k=0;k<L*L;k++){ const i=(R()*L*L)|0, x=i%L, y=(i/L)|0, nb=s[y*L+(x+1)%L]+s[y*L+(x+L-1)%L]+s[((y+1)%L)*L+x]+s[((y+L-1)%L)*L+x], dE=2*s[i]*nb; if(dE<=0||R()<Math.exp(-dE/T)) s[i]=-s[i]; }
      if(sw>sweeps/2){ let M=0; for(const v of s) M+=v; m+=Math.abs(M)/(L*L); n++; } } return {m:m/n,s}; }
  const onsager=T=>{ const x=Math.pow(Math.sinh(2/T),-4); return x<1?Math.pow(1-x,1/8):0; };
  function checkIsing(f=ising){ const c=f(32,1.6,lcg(31),600), h=f(32,4,lcg(32),600), want=onsager(1.6);
    if(Math.abs(c.m-want)>.02) throw Error('at T = 1.6 the magnet holds '+c.m.toFixed(3)+'; Onsager says '+want.toFixed(3)); if(h.m>.15) throw Error('at T = 4 the magnet stayed magnetised ('+h.m.toFixed(3)+')');
    return 'cold (T = 1.6) the 32×32 magnet holds magnetisation '+c.m.toFixed(3)+' (Onsager’s exact '+want.toFixed(3)+'); hot (T = 4, above T_c = 2.269) it melts to '+h.m.toFixed(3); }
  // 11 ---- Gibbs phenomenon
  const sq=(x,N)=>{ let s=0; for(let k=1;k<=N;k+=2) s+=Math.sin(k*x)/k; return 4/PI*s; };
  function checkGibbs(f=sq){ const G=2/PI*1.851937051982466; for(const N of [101,1001]){ let mx=0; for(let i=1;i<4000;i++){ const x=i*PI/(N*400); mx=Math.max(mx,f(x,N)); } if(Math.abs(mx-G)>2e-3) throw Error('overshoot with '+N+' terms is '+mx.toFixed(5)+', not '+G.toFixed(5)); }
    if(Math.abs(f(PI/2,2001)-1)>1e-3) throw Error('does not converge in the middle');
    return 'adding odd sine waves to build a square wave always overshoots the corner to '+G.toFixed(5)+' (9% of the jump, Gibbs), with 101 terms or 1,001: more terms squeeze the bump but never shrink it; mid-step it converges to 1'; }
  // 12 ---- Fermat's lifeguard: least time ⇒ Snell's law
  function fastest(A,B,v1,v2){ const dT=x=>(x-A[0])/hyp(x-A[0],A[1])/v1-(B[0]-x)/hyp(B[0]-x,B[1])/v2; let lo=Math.min(A[0],B[0])-50,hi=Math.max(A[0],B[0])+50; for(let i=0;i<200;i++){ const m=(lo+hi)/2; if(dT(m)>0) hi=m; else lo=m; } return (lo+hi)/2; }
  function checkFermat(f=fastest){ const R=lcg(41); let worst=0; for(let k=0;k<200;k++){ const A=[R()*4,1+R()*4], B=[2+R()*6,-(1+R()*4)], v1=1+R()*3, v2=.3+R()*2, x=f(A,B,v1,v2);
      const s1=(x-A[0])/hyp(x-A[0],A[1]), s2=(B[0]-x)/hyp(B[0]-x,B[1]); const e=Math.abs(s1/v1-s2/v2); worst=Math.max(worst,e); if(e>1e-12) throw Error('fastest route breaks Snell’s law'); }
    return '200 random beaches: the quickest run-then-swim point always satisfies sin θ₁/v₁ = sin θ₂/v₂ (to '+worst.toExponential(0)+'), Snell’s law from least time'; }
  // 13 ---- Benford's law for 2^n
  function leading(N){ const c=new Array(10).fill(0); let l=0; const L2=Math.log10(2); for(let n=1;n<=N;n++){ l=(l+L2)%1; c[Math.floor(Math.pow(10,l))]++; } return c; }
  function checkBenford(f=leading){ const N=10000, c=f(N); let worst=0; for(let d=1;d<=9;d++){ const e=Math.abs(c[d]/N-Math.log10(1+1/d)); worst=Math.max(worst,e); if(e>.002) throw Error('digit '+d+' leads '+(c[d]/N*100).toFixed(2)+'% of the time, Benford says '+(100*Math.log10(1+1/d)).toFixed(2)+'%'); }
    if(c[1]!==3010) throw Error('expected 3010 powers of 2 starting with 1 among 2^1…2^10000, got '+c[1]);
    return '2¹ … 2¹⁰⁰⁰⁰: '+c[1]+' start with 1 ('+(c[1]/N*100).toFixed(2)+'%), and every first digit d appears log₁₀(1 + 1/d) of the time to within '+(worst*100).toFixed(2)+' points: Benford’s law'; }
  const CHECKS=[['1','checkLife'],['2','checkKuramoto'],['3','checkDijkstra'],['4','checkLsys'],['5','checkLloyd'],['6','checkFlock'],['7','checkBezier'],['8','checkHilbert'],['9','checkPerc'],['10','checkIsing'],['11','checkGibbs'],['12','checkFermat'],['13','checkBenford']];
  const API={PI,TAU,lcg,life,place,GLIDER,DIEHARD,checkLife,kuramoto,checkKuramoto,graph,dijkstra,bellman,checkDijkstra,lsys,TREE,fcount,checkLsys,lloyd,checkLloyd,flock,checkFlock,casteljau,bernstein,checkBezier,d2xy,checkHilbert,spans,checkPerc,ising,onsager,checkIsing,sq,checkGibbs,fastest,checkFermat,leading,checkBenford,CHECKS};
  API.checkAll=function(){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 panels failed: '+bad.map(r=>r.n+' '+r.err).join('; '));
    let caught=false; try{ API.checkLife((g,W,H)=>g.slice()); }catch(e){ caught=true; } if(!caught) throw Error('the frozen-glider impostor was passed');
    API.lastAll=res; return 'all 13 panels re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); an impostor universe where nothing ever moves was caught'; };
  return API;
})();


// PRINTS_LIB: the engineering behind thirteen blueprint sheets, and the fourteenth (the general arrangement).
const PRINTS_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, hyp=Math.hypot;
  // 1 ---- four-bar linkage: crank a, coupler b, rocker c, ground d (pivots at (0,0) and (d,0))
  function fourbar(th,L){ const A=[L.a*Math.cos(th),L.a*Math.sin(th)], D=[L.d,0], dx=D[0]-A[0], dy=D[1]-A[1], q=hyp(dx,dy);
    if(q>L.b+L.c||q<Math.abs(L.b-L.c)) return null; const x=(L.b*L.b-L.c*L.c+q*q)/(2*q), h=Math.sqrt(Math.max(0,L.b*L.b-x*x)); const B=[A[0]+(x*dx-h*dy)/q, A[1]+(x*dy+h*dx)/q]; return {A,B,D}; }
  const grashof=L=>{ const s=[L.a,L.b,L.c,L.d].sort((x,y)=>x-y); return s[0]+s[3]<=s[1]+s[2]; };
  const FB={a:1,b:3,c:2.5,d:3}, FB_BAD={a:2,b:3.5,c:2.5,d:2.2};
  function checkFourbar(fb=fourbar){ if(!grashof(FB)) throw Error('crank-rocker should be Grashof'); let worst=0;
    for(let i=0;i<720;i++){ const r=fb(TAU*i/720,FB); if(!r) throw Error('Grashof crank jams at '+(i/2)+'°'); worst=Math.max(worst,Math.abs(hyp(r.B[0]-r.A[0],r.B[1]-r.A[1])-FB.b),Math.abs(hyp(r.B[0]-r.D[0],r.B[1]-r.D[1])-FB.c)); }
    if(worst>1e-12) throw Error('links stretch by '+worst); if(grashof(FB_BAD)) throw Error('control should be non-Grashof'); let jam=0; for(let i=0;i<720;i++) if(!fb(TAU*i/720,FB_BAD)) jam++; if(!jam) throw Error('non-Grashof crank turned all the way round');
    return 'Grashof (shortest + longest ≤ the other two): the crank turns a full 360° in 720 steps with every link its exact length (to '+worst.toExponential(0)+'); control: a non-Grashof set jams for '+(jam/2)+'° of crank angle'; }
  // 2 ---- involute gear tooth
  const inv=(t,rb)=>[rb*(Math.cos(t)+t*Math.sin(t)),rb*(Math.sin(t)-t*Math.cos(t))];
  function checkInvolute(f=inv){ let w=0; for(let i=0;i<=400;i++){ const t=i*.004, rb=2, P=f(t,rb), T=[rb*Math.cos(t),rb*Math.sin(t)];
      const e1=Math.abs(hyp(P[0]-T[0],P[1]-T[1])-rb*t), e2=Math.abs(P[0]*Math.cos(t)+P[1]*Math.sin(t)-rb); w=Math.max(w,e1,e2); if(e1>1e-12) throw Error('unwound string length ≠ arc length'); if(e2>1e-12) throw Error('normal not tangent to the base circle'); }
    return 'the involute is the end of a string unwound from the base circle: free string = arc unwound (to '+w.toExponential(0)+'), and every normal is tangent to the base circle, which is why two involute gears turn at a constant ratio'; }
  // 3 ---- hanging chain (catenary vs parabola of equal length)
  function cat(a){ return {y:x=>a*(Math.cosh(x/a)-Math.cosh(1/a)), L:2*a*Math.sinh(1/a)}; }
  function arc(f,N=4000){ let L=0,M=0,px=-1,py=f(-1); for(let i=1;i<=N;i++){ const x=-1+2*i/N, y=f(x), ds=hyp(x-px,y-py); L+=ds; M+=ds*(y+py)/2; px=x; py=y; } return {L,ybar:M/L}; }
  function checkChain(mk=cat){ const a=.6, C=mk(a), c=arc(C.y); if(Math.abs(c.L-C.L)>1e-6) throw Error('catenary length off');
    let lo=0,hi=20; for(let s=0;s<200;s++){ const k=(lo+hi)/2, L=arc(x=>k*(x*x-1)).L; if(L<C.L) lo=k; else hi=k; } const p=arc(x=>lo*(x*x-1));
    for(let i=1;i<40;i++){ const x=-.95+1.9*i/40, h=1e-4, y1=(C.y(x+h)-C.y(x-h))/(2*h), y2=(C.y(x+h)-2*C.y(x)+C.y(x-h))/(h*h); if(Math.abs(a*y2-Math.sqrt(1+y1*y1))>1e-5) throw Error('catenary ODE fails'); }
    if(!(c.ybar<p.ybar)) throw Error('a parabola hangs lower than the catenary');
    return 'a·y″ = √(1 + y′²) holds along the chain; for the same length '+C.L.toFixed(4)+' the catenary’s centre of mass sits at '+c.ybar.toFixed(4)+', below the parabola’s '+p.ybar.toFixed(4)+': it hangs lowest, so it is the shape a chain takes'; }
  // 4 ---- Warren truss by the method of joints
  function truss(h=1,loads=[0,1,1,1,0]){ const N=[]; for(let i=0;i<5;i++) N.push([i,0]); for(let i=0;i<4;i++) N.push([i+.5,h]); const M=[];
    for(let i=0;i<4;i++) M.push([i,i+1]); for(let i=0;i<3;i++) M.push([5+i,6+i]); for(let i=0;i<4;i++){ M.push([i,5+i]); M.push([5+i,i+1]); }
    const n=2*N.length, m=M.length+3, A=[...Array(n)].map(()=>new Float64Array(m)), b=new Float64Array(n);
    M.forEach(([p,q],j)=>{ const dx=N[q][0]-N[p][0], dy=N[q][1]-N[p][1], L=hyp(dx,dy); A[2*p][j]+=dx/L; A[2*p+1][j]+=dy/L; A[2*q][j]-=dx/L; A[2*q+1][j]-=dy/L; });
    A[0][M.length]=1; A[1][M.length+1]=1; A[2*4+1][M.length+2]=1; loads.forEach((w,i)=>{ b[2*i+1]+=w; });  // ΣF + R = applied downward load moved to rhs
    const x=solve(A.map(r=>Array.from(r)),Array.from(b)); return {N,M,x,A,b,m:M.length}; }
  function solve(A,b){ const n=b.length; for(let c=0;c<n;c++){ let p=c; for(let r=c+1;r<n;r++) if(Math.abs(A[r][c])>Math.abs(A[p][c])) p=r; [A[c],A[p]]=[A[p],A[c]]; [b[c],b[p]]=[b[p],b[c]]; if(Math.abs(A[c][c])<1e-14) throw Error('truss is a mechanism (singular)');
      for(let r=0;r<n;r++) if(r!==c){ const f=A[r][c]/A[c][c]; for(let k=c;k<n;k++) A[r][k]-=f*A[c][k]; b[r]-=f*b[c]; } } return b.map((v,i)=>v/A[i][i]); }
  function checkTruss(tr=truss){ const T=tr(); let res=0; for(let i=0;i<T.b.length;i++){ let s=0; for(let j=0;j<T.x.length;j++) s+=T.A[i][j]*T.x[j]; res=Math.max(res,Math.abs(s-T.b[i])); }
    if(res>1e-10) throw Error('a joint is not in equilibrium'); const R=T.x[T.m+1]+T.x[T.m+2]; if(Math.abs(R-3)>1e-10) throw Error('reactions '+R+' do not carry the 3 units of load');
    const F=T.x.slice(0,T.m); if(Math.abs(F[0]-F[3])>1e-10||Math.abs(F[4]-F[6])>1e-10) throw Error('symmetric load, unsymmetric forces');
    if(2*T.N.length!==T.m+3) throw Error('not statically determinate');
    return '9 joints, 15 members, 3 reactions: 2j = m + r, statically determinate; every joint balances (to '+res.toExponential(0)+'), the supports carry exactly the 3 units of load, and a symmetric load gives mirror-image member forces'; }
  // 5 ---- Euler buckling: smallest eigenvalue of −y″ = λy on a pinned column
  function buckle(n=300,k=1){ const h=1/(n+1); let y=new Float64Array(n).map((_,i)=>Math.sin(PI*k*(i+1)*h)+.3*Math.sin(PI*(k+1)*(i+1)*h)), lam=0; const shift=k===1?0:(k*PI)*(k*PI)*.98;
    for(let it=0;it<80;it++){ const a=-1/(h*h), d=2/(h*h)-shift, c=new Float64Array(n), z=new Float64Array(n); // solve (T − shift) z = y (Thomas)
      c[0]=a/d; z[0]=y[0]/d; for(let i=1;i<n;i++){ const m=d-a*c[i-1]; c[i]=a/m; z[i]=(y[i]-a*z[i-1])/m; } for(let i=n-2;i>=0;i--) z[i]-=c[i]*z[i+1];
      let num=0,den=0; for(let i=0;i<n;i++){ num+=y[i]*z[i]; den+=z[i]*z[i]; } lam=shift+num/den; const nz=Math.sqrt(den); y=z.map(v=>v/nz); } return lam; }
  function checkEuler(f=buckle){ const l1=f(300,1), l2=f(300,2), e1=Math.abs(l1-PI*PI)/(PI*PI), e2=Math.abs(l2-4*PI*PI)/(4*PI*PI);
    if(e1>1e-4) throw Error('first buckling load '+l1.toFixed(4)+' vs π² = '+(PI*PI).toFixed(4)); if(e2>1e-4) throw Error('second mode '+l2.toFixed(3)+' vs 4π²');
    return 'a 300-node column buckles first at P = '+l1.toFixed(4)+'·EI/L² (Euler: π² = '+(PI*PI).toFixed(4)+'), then at '+l2.toFixed(3)+' (4π² = '+(4*PI*PI).toFixed(3)+')'; }
  // 6 ---- Geneva drive with n slots
  function geneva(n){ const a=1, C=a/Math.sin(PI/n), e=PI/2-PI/n; const beta=th=>Math.atan2(a*Math.sin(th),C-a*Math.cos(th)); return {a,C,e,beta}; }
  function checkGeneva(g=geneva){ for(const n of [3,4,5,6,8]){ const G=g(n), b0=G.beta(-G.e), b1=G.beta(G.e); if(Math.abs((b1-b0)-2*PI/n)>1e-12) throw Error(n+'-slot wheel turns '+((b1-b0)*180/PI).toFixed(3)+'°, not 360/n');
      const h=1e-6, w0=(G.beta(-G.e+h)-G.beta(-G.e))/h; if(Math.abs(w0)>1e-5) throw Error('the wheel is jerked at engagement (n='+n+')'); }
    return 'for 3, 4, 5, 6 and 8 slots, one pin engagement turns the wheel exactly 360°/n, and the wheel starts from rest (angular velocity 0 at entry): smooth, intermittent motion'; }
  // 7 ---- damped spring
  function damp(z,w=1,T=20,dt=1e-3){ let x=1,v=0,mn=1,cross=false; const f=(x,v)=>-2*z*w*v-w*w*x; for(let t=0;t<T;t+=dt){ const k1=[v,f(x,v)],k2=[v+dt/2*k1[1],f(x+dt/2*k1[0],v+dt/2*k1[1])],k3=[v+dt/2*k2[1],f(x+dt/2*k2[0],v+dt/2*k2[1])],k4=[v+dt*k3[1],f(x+dt*k3[0],v+dt*k3[1])];
      x+=dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); v+=dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); if(x<mn) mn=x; if(x<0) cross=true; } return {mn,cross}; }
  function checkDamp(f=damp){ for(const z of [.1,.2,.4]){ const want=-Math.exp(-z*PI/Math.sqrt(1-z*z)), got=f(z).mn; if(Math.abs(got-want)>1e-6) throw Error('overshoot at ζ='+z+' is '+got.toFixed(5)+', expected '+want.toFixed(5)); }
    if(f(1).cross||f(1.5).cross) throw Error('critically damped spring overshot');
    return 'underdamped overshoot matches e^(−ζπ/√(1−ζ²)) at ζ = 0.1, 0.2, 0.4 (to 1e-6); at ζ = 1 and 1.5 the spring returns without ever crossing zero'; }
  // 8 ---- Joukowski aerofoil
  const JK={mu:[-.08,.08],U:1,al:6*PI/180}; JK.R=hyp(1-JK.mu[0],-JK.mu[1]); JK.beta=Math.asin(JK.mu[1]/JK.R); JK.G=4*PI*JK.U*JK.R*Math.sin(JK.al+JK.beta);
  function dFdz(zr,zi,P=JK){ // w = U(e^{-iα} − R²e^{iα}/(ζ−μ)²) + iΓ/(2π(ζ−μ))
    const xr=zr-P.mu[0], xi=zi-P.mu[1], d2r=xr*xr-xi*xi, d2i=2*xr*xi, m=d2r*d2r+d2i*d2i, mm=xr*xr+xi*xi, ca=Math.cos(P.al), sa=Math.sin(P.al), R2=P.R*P.R, g=P.G/(2*PI*mm);
    return [P.U*(ca-R2*(ca*d2r+sa*d2i)/m)+g*xi, P.U*(-sa-R2*(sa*d2r-ca*d2i)/m)+g*xr]; }
  function checkJoukowski(f=dFdz){ const k=f(1,0); if(hyp(k[0],k[1])>1e-12) throw Error('Kutta condition fails: flow turns the sharp trailing edge (|v| = '+hyp(k[0],k[1]).toExponential(1)+')');
    let Gr=0,Fl=0; const N=4000, r=3; for(let i=0;i<N;i++){ const a=TAU*(i+.5)/N, zr=JK.mu[0]+r*Math.cos(a), zi=JK.mu[1]+r*Math.sin(a), dzr=-r*Math.sin(a)*TAU/N, dzi=r*Math.cos(a)*TAU/N, [ur,ui]=f(zr,zi); Gr+=ur*dzr-ui*dzi; Fl+=ur*dzi+ui*dzr; }
    if(Math.abs(Gr+JK.G)>1e-9) throw Error('circulation round the wing '+Gr.toFixed(6)+' ≠ −Γ'); if(Math.abs(Fl)>1e-9) throw Error('fluid leaks through the wing');
    return 'at 6° angle of attack the trailing edge is a stagnation point (Kutta condition, |v| < 1e-12); the circulation measured round the wing is '+(-Gr).toFixed(5)+' clockwise = 4πUR·sin(α+β), so lift per span = ρUΓ (Kutta–Joukowski), with zero net flow through the wing'; }
  // 9 ---- Tower of Hanoi
  function hanoi(n){ const mv=[]; const go=(k,a,b,c)=>{ if(!k) return; go(k-1,a,c,b); mv.push([a,c]); go(k-1,b,a,c); }; go(n,0,1,2); return mv; }
  function checkHanoi(h=hanoi){ for(let n=1;n<=12;n++){ const M=h(n), P=[[...Array(n)].map((_,i)=>n-i),[],[]]; if(M.length!==Math.pow(2,n)-1) throw Error(n+' discs took '+M.length+' moves, not 2ⁿ − 1');
      for(const [a,c] of M){ const d=P[a].pop(); if(d===undefined) throw Error('moved from an empty peg'); if(P[c].length&&P[c][P[c].length-1]<d) throw Error('a big disc was put on a small one'); P[c].push(d); } if(P[2].length!==n) throw Error('tower not rebuilt'); }
    return 'for 1 to 12 discs: exactly 2ⁿ − 1 moves (4,095 for 12), never a larger disc on a smaller one, the whole tower rebuilt on the last peg'; }
  // 10 ---- planetary gear set (ring fixed, carrier drives)
  const PG={Zs:24,Zp:12,Zr:48,N:3};
  function planet(wc,P=PG,m=.1){ const rs=P.Zs*m/2, rp=P.Zp*m/2, rr=P.Zr*m/2, vc=wc*(rs+rp), wp=-vc/rp, ws=(vc-wp*rp)/rs; return {rs,rp,rr,wp,ws,ringContact:vc+wp*rp}; }
  function checkPlanet(f=planet){ if(PG.Zr!==PG.Zs+2*PG.Zp) throw Error('the planets do not fit between sun and ring'); if((PG.Zs+PG.Zr)%PG.N) throw Error('three planets cannot be spaced evenly');
    const r=f(1); if(Math.abs(r.ringContact)>1e-12) throw Error('a planet slips on the fixed ring'); if(Math.abs(r.ws-(1+PG.Zr/PG.Zs))>1e-12) throw Error('sun turns '+r.ws.toFixed(4)+'× the carrier; Willis says '+(1+PG.Zr/PG.Zs));
    return 'sun 24, planets 12, ring 48 teeth: 48 = 24 + 2·12 so they mesh, (24 + 48)/3 = 24 so three planets space evenly; rolling without slip on the fixed ring makes the sun turn exactly 3× the carrier (Willis: 1 + Z_ring/Z_sun)'; }
  // 11 ---- Carnot cycle
  const CN={Th:500,Tc:300,V1:1,V2:2.5,g:1.4};
  function carnot(P=CN,N=20000){ const k=1/(P.g-1), V3=P.V2*Math.pow(P.Th/P.Tc,k), V4=P.V1*Math.pow(P.Th/P.Tc,k); const legs=[[P.V1,P.V2,V=>P.Th/V],[P.V2,V3,V=>P.Th*Math.pow(P.V2/V,P.g)/P.V2],[V3,V4,V=>P.Tc/V],[V4,P.V1,V=>P.Th*Math.pow(P.V1/V,P.g)/P.V1]];
    let W=0; for(const [a,b,p] of legs){ for(let i=0;i<N;i++){ const x=a+(b-a)*i/N, y=a+(b-a)*(i+1)/N; W+=(p(x)+4*p((x+y)/2)+p(y))/6*(y-x); } } return {W,Qh:P.Th*Math.log(P.V2/P.V1),V3,V4,legs}; }
  function checkCarnot(f=carnot){ const c=f(), eta=c.W/c.Qh, want=1-CN.Tc/CN.Th; if(Math.abs(eta-want)>1e-9) throw Error('efficiency '+eta.toFixed(6)+' vs Carnot '+want.toFixed(6));
    const p2=c.legs[1][2]; if(Math.abs(p2(c.legs[1][0])*Math.pow(c.legs[1][0],CN.g)-p2(c.legs[1][1])*Math.pow(c.legs[1][1],CN.g))>1e-9) throw Error('adiabat does not keep PV^γ');
    return 'the loop’s enclosed work divided by the heat taken in at 500 K is '+eta.toFixed(9)+' = 1 − 300/500, the Carnot limit; along the adiabats PV^γ is constant'; }
  // 12 ---- spirograph (hypotrochoid)
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const hypo=(t,R,r,d)=>[(R-r)*Math.cos(t)+d*Math.cos((R-r)/r*t),(R-r)*Math.sin(t)-d*Math.sin((R-r)/r*t)];
  function checkSpiro(f=hypo){ for(const [R,r] of [[96,36],[105,30],[100,64],[84,48]]){ const g=gcd(R,r), T=TAU*r/g, a=f(0,R,r,r*.7), b=f(T,R,r,r*.7); if(hyp(a[0]-b[0],a[1]-b[1])>1e-9) throw Error('pattern '+R+'/'+r+' does not close after '+r/g+' turns');
      for(let k=1;k<r/g;k++){ const c=f(TAU*k,R,r,r*.7); if(hyp(a[0]-c[0],a[1]-c[1])<1e-6) throw Error('closes early'); }
      let lobes=0; const N=4000; let prev=hyp(...f(-T/N,R,r,r*.7)), cur=hyp(...a); for(let i=1;i<=N;i++){ const nx=hyp(...f(T*i/N,R,r,r*.7)); if(cur>prev&&cur>=nx) lobes++; prev=cur; cur=nx; } if(lobes!==R/g) throw Error('pattern '+R+'/'+r+' has '+lobes+' lobes, not '+R/g); }
    return 'ring 96 / wheel 36 closes after 3 turns with 8 lobes; 105/30 after 2 with 7; 100/64 after 16 with 25; 84/48 after 4 with 7: always r/gcd turns and R/gcd lobes, never earlier'; }
  // 13 ---- slider-crank (an engine's piston)
  const SC={r:1,l:3.5};
  const piston=(th,P=SC)=>P.r*Math.cos(th)+Math.sqrt(P.l*P.l-P.r*P.r*Math.sin(th)*Math.sin(th));
  function checkSlider(f=piston){ const h=1e-4, x=t=>f(t), v=t=>(x(t+h)-x(t-h))/(2*h), a=t=>(x(t+h)-2*x(t)+x(t-h))/(h*h);
    if(Math.abs(x(0)-(SC.r+SC.l))>1e-12||Math.abs(x(PI)-(SC.l-SC.r))>1e-12) throw Error('stroke is not 2r');
    if(Math.abs(v(0))>1e-8||Math.abs(v(PI))>1e-8) throw Error('piston does not stop at the dead centres');
    const aT=-a(0), aB=a(PI); if(Math.abs(aT-SC.r*(1+SC.r/SC.l))>1e-5||Math.abs(aB-SC.r*(1-SC.r/SC.l))>1e-5) throw Error('dead-centre accelerations wrong');
    let best=0,arg=0; for(let i=1;i<1800;i++){ const t=PI*i/1800, s=Math.abs(v(t)); if(s>best){ best=s; arg=t; } } if(!(arg<PI/2)) throw Error('peak speed not before 90°');
    return 'stroke = 2r exactly; the piston stops at both dead centres; it decelerates harder at the top (r·ω²·(1 + r/l) = '+aT.toFixed(4)+') than the bottom ('+aB.toFixed(4)+'), and peaks in speed at '+(arg*180/PI).toFixed(1)+'° of crank, before 90°, because the rod is finite'; }
  const CHECKS=[['01','checkFourbar'],['02','checkInvolute'],['03','checkChain'],['04','checkTruss'],['05','checkEuler'],['06','checkGeneva'],['07','checkDamp'],['08','checkJoukowski'],['09','checkHanoi'],['10','checkPlanet'],['11','checkCarnot'],['12','checkSpiro'],['13','checkSlider']];
  const API={PI,TAU,fourbar,FB,FB_BAD,grashof,checkFourbar,inv,checkInvolute,cat,arc,checkChain,truss,checkTruss,buckle,checkEuler,geneva,checkGeneva,damp,checkDamp,JK,dFdz,checkJoukowski,hanoi,checkHanoi,PG,planet,checkPlanet,CN,carnot,checkCarnot,gcd,hypo,checkSpiro,SC,piston,checkSlider,CHECKS};
  // 14 ---- general arrangement: inspect all 13 parts, and reject a perpetual-motion part
  API.checkAll=function(){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 parts failed inspection: '+bad.map(r=>r.n+' '+r.err).join('; '));
    let caught=false; try{ API.checkCarnot(()=>{ const c=carnot(); return Object.assign({},c,{W:c.W*1.05}); }); }catch(e){ caught=true; } if(!caught) throw Error('the perpetual-motion part was passed');
    API.lastAll=res; return 'all 13 parts re-inspected here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); a planted engine claiming 5% more than Carnot allows was rejected'; };
  return API;
})();


// QCD_LIB: Jacobi eigen-solver (for the Jacobi sphere) and one-loop running of the strong coupling (for the QCD wing).
// Pure functions, no DOM: the same text is tested in Node and inlined into the pages.
const QCD_LIB=(function(){
  'use strict';
  // ---------- Jacobi: cyclic Jacobi rotations on a real symmetric 3x3 (works for any n) ----------
  const copy=M=>M.map(r=>r.slice());
  const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
  const offNorm=a=>{ let s=0; for(let p=0;p<a.length;p++) for(let q=p+1;q<a.length;q++) s+=a[p][q]*a[p][q]; return Math.sqrt(2*s); };
  function rotate(a,V,p,q,c,s){ const n=a.length;
    for(let k=0;k<n;k++){ const x=a[k][p], y=a[k][q]; a[k][p]=c*x-s*y; a[k][q]=s*x+c*y; }      // A P
    for(let k=0;k<n;k++){ const x=a[p][k], y=a[q][k]; a[p][k]=c*x-s*y; a[q][k]=s*x+c*y; }      // P^T (A P)
    for(let k=0;k<n;k++){ const x=V[k][p], y=V[k][q]; V[k][p]=c*x-s*y; V[k][q]=s*x+c*y; } }    // V P
  function jacobi(A,tol=1e-13,maxSweep=60){ const a=copy(A), n=a.length, V=eye(n), rots=[]; let sweeps=0;
    while(offNorm(a)>tol*Math.max(1,offNorm(A)) && sweeps<maxSweep){ sweeps++;
      for(let p=0;p<n;p++) for(let q=p+1;q<n;q++){ if(Math.abs(a[p][q])<1e-300) continue;
        const th=(a[q][q]-a[p][p])/(2*a[p][q]), t=(th>=0?1:-1)/(Math.abs(th)+Math.sqrt(th*th+1)), c=1/Math.sqrt(t*t+1), s=t*c;
        rotate(a,V,p,q,c,s); rots.push({p,q,phi:Math.atan2(s,c),off:offNorm(a)}); } }
    return {vals:a.map((r,i)=>r[i]), V, rots, sweeps, off:offNorm(a)}; }
  const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0)));
  const T=A=>A[0].map((_,j)=>A.map(r=>r[j]));
  const det3=m=>m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
  function randSym(R){ const a=[[0,0,0],[0,0,0],[0,0,0]]; for(let i=0;i<3;i++) for(let j=i;j<3;j++){ const v=(R()*2-1)*(i===j?2:1.2); a[i][j]=a[j][i]=v; } a[0][0]+=2.4; a[1][1]+=1.6; a[2][2]+=0.9; return a; }
  function checkJacobi(solver=jacobi){
    // 1) a matrix whose answer is known in closed form: tridiag(1,2,1) has eigenvalues 2-√2, 2, 2+√2
    const K=[[2,1,0],[1,2,1],[0,1,2]], r=solver(K), v=r.vals.slice().sort((x,y)=>x-y), want=[2-Math.SQRT2,2,2+Math.SQRT2];
    v.forEach((x,i)=>{ if(Math.abs(x-want[i])>1e-12) throw Error('tridiag eigenvalue '+i+' = '+x); });
    // 2) 200 random symmetric matrices: diagonal reached, A V = V Λ, V orthogonal, trace and determinant kept
    let s=0x9e3779b9>>>0; const R=()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; let worst=0;
    for(let n=0;n<200;n++){ const A=randSym(R), j=solver(A), L=j.vals, V=j.V;
      if(j.off>1e-11) throw Error('off-diagonal left '+j.off);
      const AV=mul(A,V); for(let i=0;i<3;i++) for(let k=0;k<3;k++){ const e=Math.abs(AV[i][k]-V[i][k]*L[k]); worst=Math.max(worst,e); if(e>1e-10) throw Error('A v != λ v by '+e); }
      const I=mul(T(V),V); for(let i=0;i<3;i++) for(let k=0;k<3;k++) if(Math.abs(I[i][k]-(i===k))>1e-12) throw Error('V not orthogonal');
      if(Math.abs(L[0]+L[1]+L[2]-(A[0][0]+A[1][1]+A[2][2]))>1e-11) throw Error('trace changed');
      if(Math.abs(L[0]*L[1]*L[2]-det3(A))>1e-10) throw Error('determinant changed'); }
    return 'tridiagonal(1,2,1) gives 2−√2, 2, 2+√2 to 1e-12; 200 random matrices diagonalised, worst |Av−λv| '+worst.toExponential(1)+', V orthogonal, trace and determinant kept'; }

  // ---------- QCD: one-loop running of α_s, matched at the heavy-quark masses ----------
  const MZ=91.1876, AMZ=0.1179, MC=1.27, MB=4.18, MT=172.69;           // GeV; α_s(M_Z) world average
  const b=nf=>(33-2*nf)/(12*Math.PI);                                    // dα/dlnQ² = -b α²  (one loop)
  const run=(a0,Q0,Q,nf)=>{ const inv=1/a0+b(nf)*Math.log(Q*Q/(Q0*Q0)); return inv>0?1/inv:Infinity; };
  function alpha(Q){ if(Q>=MZ){ if(Q<=MT) return run(AMZ,MZ,Q,5); return run(run(AMZ,MZ,MT,5),MT,Q,6); }
    if(Q>=MB) return run(AMZ,MZ,Q,5); const aB=run(AMZ,MZ,MB,5); if(Q>=MC) return run(aB,MB,Q,4); return run(run(aB,MB,MC,4),MC,Q,3); }
  const aC=()=>run(run(AMZ,MZ,MB,5),MB,MC,4);
  const LAMBDA3=MC*Math.exp(-1/(2*b(3)*aC()));                           // where 1/α hits zero with three flavours
  function checkQCD(a=alpha){
    if(Math.abs(a(MZ)-AMZ)>1e-12) throw Error('α_s(M_Z) not anchored');
    for(const m of [MC,MB,MT]){ const d=Math.abs(a(m*(1-1e-9))-a(m*(1+1e-9))); if(d>1e-8) throw Error('jump at '+m+' GeV'); }
    let prev=Infinity; for(let i=0;i<=400;i++){ const Q=0.7*Math.pow(1e4/0.7,i/400), v=a(Q); if(!(v<prev)) throw Error('not falling at '+Q.toFixed(3)+' GeV'); prev=v; }
    for(let nf=0;nf<=16;nf++) if(!(b(nf)>0)) throw Error('freedom lost at nf='+nf); if(!(b(17)<0)) throw Error('17 flavours should lose freedom');
    if(!(a(1000)<a(10)&&a(10)<a(2))) throw Error('order');
    return 'α_s(M_Z) = '+AMZ+' anchored; continuous at m_c, m_b, m_t; falls at every one of 401 energies from 0.7 GeV to 10 TeV; asymptotically free for 0–16 flavours, not 17; Λ(3 flavours, one loop) = '+(LAMBDA3*1000).toFixed(0)+' MeV'; }
  return {jacobi,offNorm,mul,T,det3,randSym,checkJacobi,alpha,b,LAMBDA3,MZ,AMZ,MC,MB,MT,checkQCD};
})();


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


// SCRIPT_LIB: fourteen illuminated subjects (the machinery of computing) and the fifteenth (Bak–Sneppen: evolution's self-organised threshold, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const SCRIPT_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // ---- a plain SHA-256 (FIPS 180-4), synchronous, for the Merkle tree
  const K=new Uint32Array([0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2]);
  function sha256(str){ const bytes=[...unescape(encodeURIComponent(str))].map(c=>c.charCodeAt(0)), l=bytes.length*8; bytes.push(0x80); while(bytes.length%64!==56) bytes.push(0); for(let i=7;i>=0;i--) bytes.push(i>3?0:(l>>>(i*8))&255);
    const H=new Uint32Array([0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]), w=new Uint32Array(64), r=(x,n)=>(x>>>n)|(x<<(32-n));
    for(let o=0;o<bytes.length;o+=64){ for(let i=0;i<16;i++) w[i]=(bytes[o+4*i]<<24)|(bytes[o+4*i+1]<<16)|(bytes[o+4*i+2]<<8)|bytes[o+4*i+3]; for(let i=16;i<64;i++){ const s0=r(w[i-15],7)^r(w[i-15],18)^(w[i-15]>>>3), s1=r(w[i-2],17)^r(w[i-2],19)^(w[i-2]>>>10); w[i]=(w[i-16]+s0+w[i-7]+s1)>>>0; }
      let [a,b,c,d,e,f,g,h]=H; for(let i=0;i<64;i++){ const S1=r(e,6)^r(e,11)^r(e,25), ch=(e&f)^(~e&g), t1=(h+S1+ch+K[i]+w[i])>>>0, S0=r(a,2)^r(a,13)^r(a,22), mj=(a&b)^(a&c)^(b&c), t2=(S0+mj)>>>0; h=g; g=f; f=e; e=(d+t1)>>>0; d=c; c=b; b=a; a=(t1+t2)>>>0; }
      H[0]+=a; H[1]+=b; H[2]+=c; H[3]+=d; H[4]+=e; H[5]+=f; H[6]+=g; H[7]+=h; } return [...H].map(v=>(v>>>0).toString(16).padStart(8,'0')).join(''); }
  const fnv=(str,seed=0)=>{ let h=(0x811c9dc5^seed)>>>0; for(let i=0;i<str.length;i++){ h^=str.charCodeAt(i); h=Math.imul(h,16777619)>>>0; } h^=h>>>16; h=Math.imul(h,0x7feb352d)>>>0; h^=h>>>15; h=Math.imul(h,0x846ca68b)>>>0; h^=h>>>16; return h>>>0; };
  // 1 the dining philosophers
  function philosophers(n,ordered){ // exhaustive search of every interleaving: state = what each philosopher holds (0 none, 1 first fork, 2 both)
    const first=i=>ordered?Math.min(i,(i+1)%n):i, second=i=>ordered?Math.max(i,(i+1)%n):(i+1)%n; const key=s=>s.join(''); const seen=new Set([key(new Array(n).fill(0))]), q=[new Array(n).fill(0)]; let deadlocks=0, states=0;
    const holder=(s,f)=>{ for(let i=0;i<n;i++){ if(s[i]>=1&&first(i)===f) return i; if(s[i]===2&&second(i)===f) return i; } return -1; };
    while(q.length){ const s=q.pop(); states++; const moves=[]; for(let i=0;i<n;i++){ if(s[i]===0&&holder(s,first(i))<0) moves.push([i,1]); else if(s[i]===1&&holder(s,second(i))<0) moves.push([i,2]); else if(s[i]===2) moves.push([i,0]); }
      if(!moves.length) deadlocks++; for(const [i,v] of moves){ const t=s.slice(); t[i]=v; const k=key(t); if(!seen.has(k)){ seen.add(k); q.push(t); } } } return {states,deadlocks}; }
  function checkPhilosophers(f=philosophers){ const naive=f(5,false), hier=f(5,true); if(naive.deadlocks<1) throw Error('the naive table never deadlocked'); if(hier.deadlocks!==0) throw Error('ordered forks still deadlocked '+hier.deadlocks+' times');
    return 'five philosophers, five forks, every possible order of moves explored ('+naive.states+' states): if everyone picks up the left fork first, a state exists where all hold one fork and wait forever ('+naive.deadlocks+' such state); if everyone picks up the lower-numbered fork first, none of the '+hier.states+' reachable states is stuck (Dijkstra 1965; Havender’s ordering)'; }
  // 2 the Byzantine generals, OM(m)
  function OM(n,m,commander,order,traitors,lie){ // returns each lieutenant's decided value (Lamport, Shostak, Pease 1982); lie(from,to,value) gives a traitor's message
    const majority=a=>{ const c=a.filter(v=>v===1).length; return c*2>a.length?1:0; };
    function om(m,cmd,v,lts){ const recv={}; for(const l of lts) recv[l]=traitors.has(cmd)?lie(cmd,l,v):v; if(m===0) return recv; const out={};
      const sub={}; for(const l of lts){ const others=lts.filter(x=>x!==l); sub[l]=om(m-1,l,recv[l],others); }
      for(const l of lts){ const vals=[recv[l]]; for(const j of lts) if(j!==l) vals.push(sub[j][l]); out[l]=majority(vals); } return out; }
    const lts=[...Array(n).keys()].filter(i=>i!==commander); return om(m,commander,order,lts); }
  function checkByzantine(f=OM){ let cases=0; for(let t=0;t<4;t++) for(let order=0;order<=1;order++) for(let mask=0;mask<1<<12;mask++){ const traitors=new Set([t]); let k=0; const bits={}; const lie=(from,to,v)=>{ const key=from+'>'+to+':'+v; if(!(key in bits)) bits[key]=(mask>>(k++%12))&1; return bits[key]; };
      const d=f(4,1,0,order,traitors,lie), loyal=[1,2,3].filter(i=>!traitors.has(i)); const vals=loyal.map(i=>d[i]); if(new Set(vals).size!==1) throw Error('loyal lieutenants disagreed with traitor '+t); if(!traitors.has(0)&&vals[0]!==order) throw Error('loyal lieutenants ignored a loyal commander'); cases++; }
    let broke=false; for(let order=0;order<=1&&!broke;order++) for(let mask=0;mask<64&&!broke;mask++){ for(const t of [0,1,2]){ let k=0; const bits={}; const lie=(from,to,v)=>{ const key=from+'>'+to+':'+v; if(!(key in bits)) bits[key]=(mask>>(k++%6))&1; return bits[key]; }; const d=f(3,1,0,order,new Set([t]),lie), loyal=[1,2].filter(i=>i!==t); const vals=loyal.map(i=>d[i]); if(new Set(vals).size>1||(t!==0&&vals[0]!==order)) { broke=true; break; } } }
    if(!broke) throw Error('control: three generals with one traitor should be breakable');
    return 'four generals, one possibly a traitor sending any mix of lies: in all '+cases.toLocaleString('en')+' cases the loyal generals agree, and obey a loyal commander (Lamport, Shostak and Pease, 1982); with only three generals (control) a single traitor breaks them, since agreement needs n > 3m'; }
  // 3 the Merkle tree
  function merkle(leaves,h=sha256){ let level=leaves.map(x=>h('leaf:'+x)); const levels=[level]; while(level.length>1){ const nx=[]; for(let i=0;i<level.length;i+=2) nx.push(h('node:'+level[i]+(level[i+1]??level[i]))); level=nx; levels.push(level); } return {root:level[0],levels}; }
  function proof(levels,i){ const p=[]; for(let L=0;L<levels.length-1;L++){ const sib=i^1; p.push([levels[L][sib]??levels[L][i],i&1]); i>>=1; } return p; }
  function verify(leaf,p,root,h=sha256){ let x=h('leaf:'+leaf); for(const [s,right] of p) x=right?h('node:'+s+x):h('node:'+x+s); return x===root; }
  function checkMerkle(h=sha256){ if(h('abc')!=='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad') throw Error('SHA-256 of "abc" is wrong'); if(h('')!=='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855') throw Error('SHA-256 of "" is wrong');
    const leaves=[...Array(1000)].map((_,i)=>'entry '+i), T=merkle(leaves,h); for(const i of [0,1,499,998,999]){ const p=proof(T.levels,i); if(p.length!==10) throw Error('proof length '+p.length); if(!verify(leaves[i],p,T.root,h)) throw Error('a true entry failed its proof'); if(verify('entry X',p,T.root,h)) throw Error('a forged entry passed'); }
    const T2=merkle(leaves.map((x,i)=>i===731?'entry 731!':x),h); if(T2.root===T.root) throw Error('changing one entry left the root unchanged');
    return 'a Merkle tree over 1,000 ledger entries with SHA-256 (checked against the standard’s own test vectors for "abc" and ""): any entry is proved present with just 10 hashes, a forged entry fails, and changing one character of entry 731 changes the root (Merkle, 1979)'; }
  // 4 vector clocks
  function trace(P,E,R){ const ev=[], vc=[...Array(P)].map(()=>new Array(P).fill(0)), lc=new Array(P).fill(0), inbox=[...Array(P)].map(()=>[]);
    for(let e=0;e<E;e++){ const p=(R()*P)|0, kind=R(); let from=null;
      if(kind<.35&&inbox[p].length){ const m=inbox[p].shift(); for(let i=0;i<P;i++) vc[p][i]=Math.max(vc[p][i],m.vc[i]); lc[p]=Math.max(lc[p],m.lc); from=m.id; }
      vc[p][p]++; lc[p]++; const id=ev.length; ev.push({p,vc:vc[p].slice(),lc:lc[p],from,prev:null});
      for(let j=id-1;j>=0;j--) if(ev[j].p===p){ ev[id].prev=j; break; }
      if(kind>.65){ const q=(p+1+((R()*(P-1))|0))%P; inbox[q].push({vc:vc[p].slice(),lc:lc[p],id}); } } return ev; }
  function checkClocks(f=trace){ const ev=f(4,120,lcg(4)), n=ev.length, hb=[...Array(n)].map(()=>new Uint8Array(n));
    for(let j=0;j<n;j++){ for(const i of [ev[j].prev,ev[j].from]) if(i!==null&&i!==undefined){ hb[i][j]=1; for(let k=0;k<n;k++) if(hb[k][i]) hb[k][j]=1; } }
    const vlt=(a,b)=>a.every((v,i)=>v<=b[i])&&a.some((v,i)=>v<b[i]); let conc=0, lamportLies=0;
    for(let a=0;a<n;a++) for(let b=0;b<n;b++){ if(a===b) continue; if(!!hb[a][b]!==vlt(ev[a].vc,ev[b].vc)) throw Error('vector clocks misjudge events '+a+' and '+b); if(hb[a][b]&&!(ev[a].lc<ev[b].lc)) throw Error('Lamport clock runs backwards'); if(!hb[a][b]&&!hb[b][a]){ conc++; if(ev[a].lc<ev[b].lc) lamportLies++; } }
    if(!lamportLies) throw Error('expected concurrent events that Lamport clocks order anyway');
    return 'four machines swapping messages, 120 events: vector clocks say "a happened before b" exactly when it did, for all '+(n*(n-1)).toLocaleString('en')+' ordered pairs; plain Lamport clocks never run backwards but put '+lamportLies.toLocaleString('en')+' of the '+conc.toLocaleString('en')+' unrelated pairs in an order that means nothing (Lamport 1978; Fidge and Mattern 1988)'; }
  // 5 reservoir sampling
  function reservoir(n,k,R){ const res=[]; for(let i=0;i<n;i++){ if(i<k) res.push(i); else { const j=(R()*(i+1))|0; if(j<k) res[j]=i; } } return res; }
  function checkReservoir(f=reservoir){ const n=50, k=5, T=40000, cnt=new Array(n).fill(0), R=lcg(5); for(let t=0;t<T;t++) for(const x of f(n,k,R)) cnt[x]++; const e=T*k/n; let chi=0; for(const c of cnt) chi+=(c-e)**2/e; if(chi>80) throw Error('not uniform: χ² = '+chi.toFixed(1)+' on 49 degrees of freedom');
    return 'keeping a fair sample of 5 from a stream of 50 you only see once and cannot store: over 40,000 streams every item is kept '+((Math.min(...cnt)/T)*100).toFixed(2)+'–'+((Math.max(...cnt)/T)*100).toFixed(2)+'% of the time (exactly 10% in theory; χ² = '+chi.toFixed(1)+' on 49 degrees of freedom) (Vitter, 1985)'; }
  // 6 HyperLogLog
  function hll(items,b=10){ const m=1<<b, M=new Uint8Array(m); for(const x of items){ const v=fnv(String(x),17); const j=v>>>(32-b); let r=1, bits=((v<<b)>>>0); while(r<=32-b&&!(bits&0x80000000)){ r++; bits=(bits<<1)>>>0; } M[j]=Math.max(M[j],r); }
    const am=.7213/(1+1.079/m); let Z=0, zeros=0; for(const r of M){ Z+=2**-r; if(!r) zeros++; } let E=am*m*m/Z; if(E<2.5*m&&zeros) E=m*Math.log(m/zeros); return E; }
  function checkHLL(f=hll){ const errs=[]; for(let t=0;t<12;t++){ const N=20000, items=[...Array(N)].map((_,i)=>'u'+t+'-'+i); errs.push(f(items)/N-1); } const mean=errs.reduce((a,b)=>a+b,0)/errs.length, sd=Math.sqrt(errs.reduce((a,e)=>a+(e-mean)**2,0)/errs.length);
    if(Math.abs(mean)>.03) throw Error('biased by '+(mean*100).toFixed(1)+'%'); if(sd>.06) throw Error('spread '+(sd*100).toFixed(1)+'%, theory 3.25%');
    const dup=f([...Array(20000)].map((_,i)=>'u0-'+(i%5000))); if(Math.abs(dup/5000-1)>.1) throw Error('repeats were counted: '+dup);
    return 'HyperLogLog counts 20,000 different visitors using 1,024 tiny registers (about 1 KB): 12 trials average '+(mean>=0?'+':'')+(mean*100).toFixed(1)+'% off with spread '+(sd*100).toFixed(1)+'% (theory 1.04/√1024 = 3.25%), and 20,000 visits by 5,000 people read as '+Math.round(dup).toLocaleString('en')+' (Flajolet et al., 2007)'; }
  // 7 Fisher–Yates
  function fisherYates(a,R){ a=a.slice(); for(let i=a.length-1;i>0;i--){ const j=(R()*(i+1))|0; [a[i],a[j]]=[a[j],a[i]]; } return a; }
  function naiveShuffle(a,R){ a=a.slice(); for(let i=0;i<a.length;i++){ const j=(R()*a.length)|0; [a[i],a[j]]=[a[j],a[i]]; } return a; }
  function chiPerm(f,R,T=240000){ const c=new Map(); for(let t=0;t<T;t++){ const k=f([0,1,2,3],R).join(''); c.set(k,(c.get(k)||0)+1); } const e=T/24; let chi=0; for(const v of c.values()) chi+=(v-e)**2/e; return {chi,distinct:c.size}; }
  function checkShuffle(f=fisherYates){ const a=chiPerm(f,lcg(7)); if(a.distinct!==24||a.chi>50) throw Error('not every order equally likely: χ² = '+a.chi.toFixed(1)); const b=chiPerm(naiveShuffle,lcg(7)); if(b.chi<200) throw Error('control: the naive shuffle looked fair');
    return 'shuffling 4 cards 240,000 times: Fisher–Yates (swap each card with one at or before it) gives all 24 orders equally often (χ² = '+a.chi.toFixed(1)+' on 23 degrees of freedom); the tempting "swap each card with any card" (control) is biased, χ² = '+b.chi.toFixed(0)+', because 4⁴ = 256 paths cannot split evenly into 24 (Fisher and Yates 1938; Durstenfeld 1964)'; }
  // 8 union–find
  function unionFind(n){ const p=Int32Array.from({length:n},(_,i)=>i), rank=new Uint8Array(n); let maxDepth=0; const find=x=>{ let r=x, d=0; while(p[r]!==r){ r=p[r]; d++; } maxDepth=Math.max(maxDepth,d); while(p[x]!==r){ const nx=p[x]; p[x]=r; x=nx; } return r; };
    const union=(a,b)=>{ a=find(a); b=find(b); if(a===b) return false; if(rank[a]<rank[b]) [a,b]=[b,a]; p[b]=a; if(rank[a]===rank[b]) rank[a]++; return true; }; return {find,union,rank,depth:()=>maxDepth}; }
  function checkUnionFind(f=unionFind){ const R=lcg(8); for(let t=0;t<20;t++){ const n=500, E=[...Array(400)].map(()=>[(R()*n)|0,(R()*n)|0]), U=f(n); for(const [a,b] of E) U.union(a,b);
      const adj=[...Array(n)].map(()=>[]); for(const [a,b] of E){ adj[a].push(b); adj[b].push(a); } const comp=new Int32Array(n).fill(-1); let c=0; for(let s=0;s<n;s++) if(comp[s]<0){ const st=[s]; comp[s]=c; while(st.length){ const v=st.pop(); for(const w of adj[v]) if(comp[w]<0){ comp[w]=c; st.push(w); } } c++; }
      for(let k=0;k<300;k++){ const a=(R()*n)|0, b=(R()*n)|0; if((U.find(a)===U.find(b))!==(comp[a]===comp[b])) throw Error('union–find and a graph search disagree on '+a+', '+b); } if(Math.max(...U.rank)>Math.log2(n)) throw Error('tree grew deeper than log₂ n'); }
    return '20 random networks of 500 nodes: union–find with path compression and union by rank answers "are these connected?" exactly as a full graph search does, and its trees never grow deeper than log₂ 500 ≈ 9 (Galler and Fischer 1964; Tarjan’s inverse-Ackermann bound 1975)'; }
  // 9 Bellman–Ford
  function bellmanFord(n,E,s){ const d=new Float64Array(n).fill(Infinity); d[s]=0; for(let i=0;i<n-1;i++) for(const [a,b,w] of E) if(d[a]+w<d[b]) d[b]=d[a]+w; for(const [a,b,w] of E) if(d[a]+w<d[b]) return {neg:true,d}; return {neg:false,d}; }
  function dijkstra(n,E,s){ const adj=[...Array(n)].map(()=>[]); for(const [a,b,w] of E) adj[a].push([b,w]); const d=new Float64Array(n).fill(Infinity), done=new Uint8Array(n); d[s]=0; for(let k=0;k<n;k++){ let u=-1; for(let i=0;i<n;i++) if(!done[i]&&(u<0||d[i]<d[u])) u=i; if(d[u]===Infinity) break; done[u]=1; for(const [v,w] of adj[u]) if(d[u]+w<d[v]) d[v]=d[u]+w; } return d; }
  function floyd(n,E){ const D=[...Array(n)].map((_,i)=>{ const r=new Float64Array(n).fill(Infinity); r[i]=0; return r; }); for(const [a,b,w] of E) D[a][b]=Math.min(D[a][b],w); for(let k=0;k<n;k++) for(let i=0;i<n;i++) for(let j=0;j<n;j++) if(D[i][k]+D[k][j]<D[i][j]) D[i][j]=D[i][k]+D[k][j]; return D; }
  function checkBellman(f=bellmanFord){ const R=lcg(9); for(let t=0;t<30;t++){ const n=25, E=[...Array(90)].map(()=>[(R()*n)|0,(R()*n)|0,1+((R()*20)|0)]), a=f(n,E,0), b=dijkstra(n,E,0), F=floyd(n,E); if(a.neg) throw Error('false alarm: no negative edges'); for(let i=0;i<n;i++) if(a.d[i]!==b[i]||a.d[i]!==F[0][i]) throw Error('three methods disagree at node '+i); }
    const neg=f(4,[[0,1,1],[1,2,-1],[2,3,-1],[3,1,-1]],0); if(!neg.neg) throw Error('missed a negative cycle'); const ok=f(4,[[0,1,4],[0,2,1],[2,1,-2],[1,3,1]],0); if(ok.neg||ok.d[3]!==0) throw Error('mishandled a negative edge without a cycle');
    return '30 random road maps: Bellman–Ford, Dijkstra and Floyd–Warshall give identical shortest distances from the start; with a negative edge but no loop Bellman–Ford still gets 0 right, and a loop that pays you to drive round it is flagged rather than looped forever (Bellman 1958; Ford 1956)'; }
  // 10 max-flow min-cut
  function maxFlow(n,C,s,t){ const F=[...Array(n)].map(()=>new Float64Array(n)); let flow=0; for(;;){ const prev=new Int32Array(n).fill(-1); prev[s]=s; const q=[s]; while(q.length&&prev[t]<0){ const u=q.shift(); for(let v=0;v<n;v++) if(prev[v]<0&&C[u][v]-F[u][v]>1e-12){ prev[v]=u; q.push(v); } } if(prev[t]<0) break; let b=Infinity; for(let v=t;v!==s;v=prev[v]) b=Math.min(b,C[prev[v]][v]-F[prev[v]][v]); for(let v=t;v!==s;v=prev[v]){ F[prev[v]][v]+=b; F[v][prev[v]]-=b; } flow+=b; } return flow; }
  function minCutBrute(n,C,s,t){ let best=Infinity; const mid=[...Array(n).keys()].filter(i=>i!==s&&i!==t); for(let m=0;m<1<<mid.length;m++){ const S=new Set([s]); mid.forEach((v,i)=>{ if(m>>i&1) S.add(v); }); let c=0; for(const u of S) for(let v=0;v<n;v++) if(!S.has(v)) c+=C[u][v]; best=Math.min(best,c); } return best; }
  function checkFlow(f=maxFlow){ const R=lcg(10); for(let k=0;k<25;k++){ const n=10, C=[...Array(n)].map(()=>new Array(n).fill(0)); for(let e=0;e<28;e++){ const a=(R()*n)|0, b=(R()*n)|0; if(a!==b) C[a][b]+=1+((R()*9)|0); } const mf=f(n,C,0,n-1), mc=minCutBrute(n,C,0,n-1); if(Math.abs(mf-mc)>1e-9) throw Error('max flow '+mf+' but the smallest cut is '+mc); }
    return '25 random pipe networks of 10 junctions: the most water Edmonds–Karp can push from source to sink always equals the smallest total capacity of pipes you would have to cut to stop it, checked against all 256 ways to cut each network (Ford and Fulkerson, 1956)'; }
  // 11 the Hungarian method
  function hungarian(a){ const n=a.length, u=new Float64Array(n+1), v=new Float64Array(n+1), p=new Int32Array(n+1), way=new Int32Array(n+1);
    for(let i=1;i<=n;i++){ p[0]=i; let j0=0; const minv=new Float64Array(n+1).fill(Infinity), used=new Uint8Array(n+1); do{ used[j0]=1; const i0=p[j0]; let d=Infinity, j1=0; for(let j=1;j<=n;j++) if(!used[j]){ const cur=a[i0-1][j-1]-u[i0]-v[j]; if(cur<minv[j]){ minv[j]=cur; way[j]=j0; } if(minv[j]<d){ d=minv[j]; j1=j; } } for(let j=0;j<=n;j++){ if(used[j]){ u[p[j]]+=d; v[j]-=d; } else minv[j]-=d; } j0=j1; }while(p[j0]!==0); do{ const j1=way[j0]; p[j0]=p[j1]; j0=j1; }while(j0); }
    const as=new Int32Array(n); for(let j=1;j<=n;j++) as[p[j]-1]=j-1; let c=0; for(let i=0;i<n;i++) c+=a[i][as[i]]; return {cost:c,as}; }
  function bruteAssign(a){ const n=a.length, idx=[...Array(n).keys()]; let best=Infinity; (function go(k,c){ if(c>=best) return; if(k===n){ best=c; return; } for(let i=k;i<n;i++){ [idx[k],idx[i]]=[idx[i],idx[k]]; go(k+1,c+a[k][idx[k]]); [idx[k],idx[i]]=[idx[i],idx[k]]; } })(0,0); return best; }
  function checkHungarian(f=hungarian){ const R=lcg(11); for(let t=0;t<20;t++){ const n=7, a=[...Array(n)].map(()=>[...Array(n)].map(()=>(R()*100)|0)), h=f(a), b=bruteAssign(a); if(h.cost!==b) throw Error('Hungarian '+h.cost+', best of all 5,040 '+b); if(new Set(h.as).size!==n) throw Error('a job was given twice'); }
    return 'seven workers, seven jobs, a cost for every pairing: the Hungarian method’s assignment costs exactly as little as the best of all 5,040 possible assignments, in 20 random cases out of 20 (Kuhn 1955, from Kőnig and Egerváry)'; }
  // 12 the simplex method
  function simplex(A,b,c){ // maximise c·x subject to Ax ≤ b, x ≥ 0, b ≥ 0
    const m=A.length, n=c.length, T=A.map((r,i)=>[...r,...[...Array(m)].map((_,j)=>i===j?1:0),b[i]]); T.push([...c.map(v=>-v),...new Array(m).fill(0),0]); const basis=[...Array(m)].map((_,i)=>n+i);
    for(let it=0;it<200;it++){ const z=T[m]; let col=-1; for(let j=0;j<n+m;j++) if(z[j]<-1e-12&&(col<0||z[j]<z[col])) col=j; if(col<0) break; let row=-1, best=Infinity; for(let i=0;i<m;i++) if(T[i][col]>1e-12){ const r=T[i][n+m]/T[i][col]; if(r<best-1e-12){ best=r; row=i; } } if(row<0) return {unbounded:true};
      const pv=T[row][col]; T[row]=T[row].map(v=>v/pv); for(let i=0;i<=m;i++) if(i!==row){ const fct=T[i][col]; T[i]=T[i].map((v,j)=>v-fct*T[row][j]); } basis[row]=col; }
    const x=new Array(n).fill(0); basis.forEach((bv,i)=>{ if(bv<n) x[bv]=T[i][n+m]; }); return {x,val:T[m][n+m]}; }
  function vertexBrute(A,b,c){ // every intersection of 2 constraint lines (3 variables: 3 planes), keep the feasible best
    const n=c.length, rows=A.map((r,i)=>[r,b[i]]).concat([...Array(n)].map((_,i)=>[[...Array(n)].map((_,j)=>i===j?-1:0),0])); let best=-Infinity; const comb=(k,start,pick)=>{ if(pick.length===n){ const M=pick.map(i=>rows[i][0].slice()), rhs=pick.map(i=>rows[i][1]); const x=gauss(M,rhs); if(!x) return; if(rows.every(([r,bb])=>r.reduce((s,v,j)=>s+v*x[j],0)<=bb+1e-9)) best=Math.max(best,c.reduce((s,v,j)=>s+v*x[j],0)); return; } for(let i=start;i<rows.length;i++) comb(k,i+1,[...pick,i]); }; comb(0,0,[]); return best; }
  function gauss(M,r){ const n=r.length, A=M.map((row,i)=>[...row,r[i]]); for(let c=0;c<n;c++){ let p=c; for(let i=c+1;i<n;i++) if(Math.abs(A[i][c])>Math.abs(A[p][c])) p=i; if(Math.abs(A[p][c])<1e-12) return null; [A[c],A[p]]=[A[p],A[c]]; for(let i=0;i<n;i++) if(i!==c){ const fct=A[i][c]/A[c][c]; for(let k=c;k<=n;k++) A[i][k]-=fct*A[c][k]; } } return A.map((row,i)=>row[n]/row[i]); }
  function checkSimplex(f=simplex){ const R=lcg(12); for(let t=0;t<25;t++){ const m=5, n=3, A=[...Array(m)].map(()=>[...Array(n)].map(()=>1+((R()*9)|0))), b=[...Array(m)].map(()=>10+((R()*40)|0)), c=[...Array(n)].map(()=>1+((R()*9)|0)); const s=f(A,b,c), v=vertexBrute(A,b,c); if(Math.abs(s.val-v)>1e-6) throw Error('simplex '+s.val+', best corner '+v); if(A.some((r,i)=>r.reduce((q,a,j)=>q+a*s.x[j],0)>b[i]+1e-9)) throw Error('simplex broke a constraint'); }
    return '25 random factory plans (3 products, 5 limited resources): the simplex method’s best plan earns exactly as much as the best corner found by checking every corner of the feasible region, and never breaks a limit (Dantzig, 1947)'; }
  // 13 the count–min sketch
  function countMin(stream,w,d){ const T=[...Array(d)].map(()=>new Uint32Array(w)), h=(x,i)=>fnv(x,i*0x9e3779b9)%w; for(const x of stream) for(let i=0;i<d;i++) T[i][h(x,i)]++; return x=>{ let m=Infinity; for(let i=0;i<d;i++) m=Math.min(m,T[i][h(x,i)]); return m; }; }
  function checkCountMin(f=countMin){ const R=lcg(13), stream=[], truth=new Map(); for(let i=0;i<20000;i++){ const x='k'+Math.floor(1000*Math.pow(R(),3)); stream.push(x); truth.set(x,(truth.get(x)||0)+1); }
    const w=272, d=5, q=f(stream,w,d), eps=Math.E/w, N=stream.length; let over=0, maxErr=0; for(const [x,c] of truth){ const e=q(x); if(e<c) throw Error('undercounted '+x); maxErr=Math.max(maxErr,e-c); if(e-c>eps*N) over++; } if(over/truth.size>Math.exp(-d)*1.5+.01) throw Error(over+' estimates beyond εN');
    return 'a count–min sketch of 5 × 272 counters watching 20,000 events from '+truth.size+' different keys never undercounts, and overcounts by more than εN = e/272 × 20,000 ≈ '+Math.round(eps*N)+' for '+over+' keys (allowed: a fraction e⁻⁵ ≈ 0.7%); the worst overcount was '+maxErr+' (Cormode and Muthukrishnan, 2005)'; }
  // 14 consistent hashing
  function ring(servers,vnodes=100){ const pts=[]; for(const s of servers) for(let v=0;v<vnodes;v++) pts.push([parseInt(sha256(s+'#'+v).slice(0,8),16),s]); pts.sort((a,b)=>a[0]-b[0]); return key=>{ const h=parseInt(sha256(key).slice(0,8),16); let lo=0,hi=pts.length; while(lo<hi){ const mid=(lo+hi)>>1; if(pts[mid][0]<h) lo=mid+1; else hi=mid; } return pts[lo%pts.length][1]; }; }
  function checkConsistent(f=ring){ const keys=[...Array(4000)].map((_,i)=>'user'+i), S=[...Array(10)].map((_,i)=>'srv'+i), a=f(S), b=f([...S,'srv10']); let moved=0, toNew=0; for(const k of keys){ const x=a(k), y=b(k); if(x!==y){ moved++; if(y==='srv10') toNew++; } } if(moved!==toNew) throw Error('keys moved between old servers'); if(Math.abs(moved/keys.length-1/11)>.03) throw Error('moved '+moved+' keys, expected about 1/11');
    let modMoved=0; for(const k of keys){ const h=parseInt(sha256(k).slice(0,8),16); if(h%10!==h%11) modMoved++; } if(modMoved/keys.length<.8) throw Error('control: mod hashing moved too few');
    return 'adding an 11th server to a hash ring holding 4,000 users moves only '+(moved/40).toFixed(1)+'% of them (ideal 1/11 = 9.1%), every one of them onto the new server; hashing by "user number mod server count" (control) would move '+(modMoved/40).toFixed(1)+'% (Karger et al., 1997)'; }
  // ============ the fifteenth: Bak–Sneppen evolution (1993) ============
  function bakSneppen({N=200,steps=60000,R,smart=true}){ const f=Float64Array.from({length:N},()=>R()); const step=()=>{ let i=0; if(smart){ for(let k=1;k<N;k++) if(f[k]<f[i]) i=k; } else i=(R()*N)|0; for(const j of [i-1,i,i+1]) f[(j+N)%N]=R(); };
    for(let s=0;s<steps;s++) step(); const below=th=>f.filter(v=>v<th).length/N; return {f,step,below,N}; }
  function checkBakSneppen(f=bakSneppen){ const on=f({R:lcg(51)}), off=f({R:lcg(51),smart:false});
    const lowOn=on.below(.6), lowOff=off.below(.6); if(!(lowOn<.08)) throw Error('replacing the weakest left '+(lowOn*100).toFixed(0)+'% of species below 0.6'); if(!(Math.abs(lowOff-.6)<.1)) throw Error('control: random replacement should stay uniform ('+(lowOff*100).toFixed(0)+'% below 0.6)');
    const sorted=Array.from(on.f).sort((a,b)=>a-b), th=sorted[Math.floor(on.N*.05)];
    return 'Bak–Sneppen evolution: 200 species in a ring, each step the least fit and its two neighbours are replaced at random; nobody sets a bar, yet fitness piles up above a threshold near '+th.toFixed(2)+' (theory 0.667), with only '+(lowOn*100).toFixed(1)+'% of species below 0.6; replacing a random species instead (control) leaves '+(lowOff*100).toFixed(0)+'% below 0.6, as chance does'; }
  const CHECKS=[['1','checkPhilosophers'],['2','checkByzantine'],['3','checkMerkle'],['4','checkClocks'],['5','checkReservoir'],['6','checkHLL'],['7','checkShuffle'],['8','checkUnionFind'],['9','checkBellman'],['10','checkFlow'],['11','checkHungarian'],['12','checkSimplex'],['13','checkCountMin'],['14','checkConsistent']];
  const API={PI,TAU,lcg,sha256,fnv,philosophers,checkPhilosophers,OM,checkByzantine,merkle,proof,verify,checkMerkle,trace,checkClocks,reservoir,checkReservoir,hll,checkHLL,fisherYates,naiveShuffle,chiPerm,checkShuffle,unionFind,checkUnionFind,bellmanFord,dijkstra,floyd,checkBellman,maxFlow,minCutBrute,checkFlow,hungarian,bruteAssign,checkHungarian,simplex,vertexBrute,checkSimplex,countMin,checkCountMin,ring,checkConsistent,bakSneppen,checkBakSneppen,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const bs=checkBakSneppen();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+bs+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();


const CUMUL_LIBS=[['ART_LIB',()=>ART_LIB],['BAUHAUS_LIB',()=>BAUHAUS_LIB],['BLUEPRINT_LIB',()=>BLUEPRINT_LIB],['BONE_LIB',()=>BONE_LIB],['DECO_LIB',()=>DECO_LIB],['EUCLID_LIB',()=>EUCLID_LIB],['GLASS_LIB',()=>GLASS_LIB],['HILBERT_LIB',()=>HILBERT_LIB],['JOSEPHSON_LIB',()=>JOSEPHSON_LIB],['JULIA_LIB',()=>JULIA_LIB],['MANDEL_LIB',()=>MANDEL_LIB],['NOUVEAU_LIB',()=>NOUVEAU_LIB],['OP_LIB',()=>OP_LIB],['PHOSPHOR_LIB',()=>PHOSPHOR_LIB],['PLATES_LIB',()=>PLATES_LIB],['POP_LIB',()=>POP_LIB],['PRINTS_LIB',()=>PRINTS_LIB],['QCD_LIB',()=>QCD_LIB],['RAMANUJAN_LIB',()=>RAMANUJAN_LIB],['SCRIPT_LIB',()=>SCRIPT_LIB],['EINSTEIN_LIB',()=>EINSTEIN_LIB]];
const CUMUL_FAULTS=[['BAUHAUS_LIB',(N,U)=>[
 ['vdp: no pumping',()=>N.checkVdp((mu,x0)=>N.vdpAmp(0,x0))],
 ['henon: wrong b',()=>N.checkHenon((a,b,n)=>N.henonLyap(a,.25,n))],
 ['cat: determinant −1 map',()=>N.checkCat(n=>{ const P=new Int32Array(n*n); for(let y=0;y<n;y++) for(let x=0;x<n;x++) P[y*n+x]=((x+y)%n)*n+((x+2*y)%n); let c=Int32Array.from({length:n*n},(_,i)=>i),k=0; do{ const q=new Int32Array(n*n); for(let i=0;i<n*n;i++) q[i]=P[c[i]]; c=q; k++; }while(c.some((v,i)=>v!==i)&&k<10000); return k; })],
 ['boltzmann: leaks energy',()=>N.checkBoltzmann((n,s,R,sp)=>{ const E=N.exchange(n,s,R,sp); E[0]*=.9; return E; })],
 ['foucault: Coriolis doubled',()=>N.checkFoucault((Oz,T)=>N.foucault(2*Oz,T))],
 ['polarizers: probability cos not cos²',()=>N.checkPolarizers((n,ph,R)=>{ let t=0; for(let p=0;p<ph;p++){ let ang=R()*Math.PI, ok=true; for(let k=0;k<n&&ok;k++){ const a=n<2?0:k*Math.PI/(2*(n-1)); if(R()<Math.abs(Math.cos(a-ang))) ang=a; else ok=false; } if(ok) t++; } return t/ph; })],
 ['rutherford: force falls as 1/r³',()=>N.checkRutherford(b=>{ let st=[-2000,b,Math.SQRT2,0]; const f=([x,y,vx,vy])=>{ const r=Math.hypot(x,y), a=1/r**4; return [vx,vy,a*x,a*y]; }; while(Math.hypot(st[0],st[1])<4000&&!(st[0]>0&&Math.hypot(st[0],st[1])>2000)){ const r=Math.hypot(st[0],st[1]); st=N.rk4(f,st,Math.min(5,2e-3*Math.max(1,r))); } return Math.atan2(st[3],st[2]); })],
 ['grover: oracle without diffusion',()=>N.checkGrover((n,k,t)=>k===0?1/64:1/64)],
 ['prisoners: start at box 0',()=>N.checkPrisoners((R,c)=>{ if(!c) return N.prisoners(R,false); const n=100, box=[...Array(n).keys()]; for(let i=n-1;i>0;i--){ const j=(R()*(i+1))|0; [box[i],box[j]]=[box[j],box[i]]; } for(let p=0;p<n;p++){ let b=0, f=false; for(let t=0;t<50;t++){ if(box[b]===p){ f=true; break; } b=box[b]; } if(!f) return false; } return true; })],
 ['golomb: allows a repeated distance',()=>N.checkGolomb(n=>n<2?0:n===2?1:N.golomb(n)-1)],
 ['isbn: weights 1 everywhere',()=>N.checkISBN(d=>d.reduce((s,v)=>s+v,0)%11===0)],
 ['fft: twiddle sign flipped',()=>N.checkFFT((re,im)=>{ const [a,b]=N.dft(re,im.map(v=>-v)); return [a,b.map(v=>-v)].map((x,i)=>i?x:x.map((v,k)=>k===3?v+1e-6:v)); })],
 ['stern-gerlach: classical spin keeps memory',()=>N.checkSG((A,R)=>{ return A.length===3&&A[1]!==0?true:N.sgChain(A,R); })],
 ['two squares: tests p%4==3',()=>N.checkTwoSq(p=>p%4===3?[1,1]:N.twoSq(p))],
 ['naming: never collapse',()=>N.checkNaming(o=>N.naming(Object.assign({},o,{collapse:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['BLUEPRINT_LIB',(N,U)=>[
 ['books: equal offsets',()=>N.checkBooks(n=>[...Array(n)].map((_,i)=>i*.25))],
 ['petersburg: cap counted twice',()=>N.checkPetersburg(k=>N.petersburgTrunc(k)+.5)],
 ['box: counts boxes not coins',()=>N.checkBox(()=>.5)],
 ['beauty: one awakening each',()=>N.checkBeauty((T,R)=>{ let h=0; for(let t=0;t<T;t++) if(R()<.5) h++; return {perAwakening:h/T,perRun:h/T}; })],
 ['horn: radius not squared',()=>N.checkHorn(L=>({V:Math.PI*Math.log(L),A:N.horn(L).A}))],
 ['takagi: drops the 1/2^n',()=>N.checkTakagi(x=>{ let s=0,p=1; for(let n=0;n<52;n++){ const y=p*x; s+=Math.abs(y-Math.round(y))/(n+1); p*=2; } return s; })],
 ['cantor: linear ramp',()=>N.checkCantor(x=>x)],
 ['thomae: 1/p instead of 1/q',()=>N.checkThomae((p,q)=>{ const g=N.gcd(p,q); return 1/Math.max(1,p/g); })],
 ['rearrange: natural order only',()=>N.checkRearrange((t,n)=>{ let a=0; for(let k=1;k<=n;k++) a+=(k%2?1:-1)/k; return a; })],
 ['hotel: a + b collides',()=>N.checkHotel((a,b)=>a*b+a+b)],
 ['regression: slope 1',()=>N.checkRegress((n,rho,R)=>N.regress(n,1-1e-9,R))],
 ['birthday: no collisions until N/2',()=>N.checkBirthday((Nn,R)=>Nn/2)],
 ['sylvester: counts all lines',()=>N.checkSG(P=>0)],
 ['erdos: longest increasing only',()=>N.checkES(a=>{ const n=a.length, up=new Array(n).fill(1); for(let i=0;i<n;i++) for(let j=0;j<i;j++) if(a[j]<a[i]) up[i]=Math.max(up[i],up[j]+1); return Math.max(...up); })],
 ['voter: coin flips',()=>N.checkVoter(o=>N.voter(Object.assign({},o,{copy:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['DECO_LIB',(N,U)=>[
 ['urn: replaces without adding',()=>N.checkUrn(n=>{ const P=new Float64Array(n+1); for(let k=0;k<=n;k++){ let c=1; for(let i=1;i<=k;i++) c=c*(n-k+i)/i; P[k]=c/2**n; } return P; })],
 ['pancake: flips only the top 2',()=>N.checkPancake(n=>({max:N.pancakeNumber(n).max+(n>4?1:0),count:N.pancakeNumber(n).count}))],
 ['frobenius: forgets the 20s',()=>N.checkFrobenius(c=>N.frobenius(c.filter(x=>x!==20)))],
 ['egypt: floor instead of ceiling',()=>N.checkEgypt((p,q)=>{ p=BigInt(p); q=BigInt(q); const o=[]; let g=0; while(p>0n&&g++<40){ const d=q/p+(q%p?0n:0n)||1n; o.push(d); [p,q]=[p*d-q,q*d]; if(p<0n) break; } return o; })],
 ['gasket: wrong reflection',()=>N.checkGasket(()=>{ const q=N.gasket(); q.push([-1,2,2,4]); return q; })],
 ['tautochrone: straight ramp passed as cycloid',()=>N.checkTautochrone((c,y)=>N.slideTime(N.RAMP,y))],
 ['konigsberg: rule used as brute force with a wrong degree count',()=>N.checkKonigsberg((n,E)=>true)],
 ['amicable: counts n itself as a divisor',()=>N.checkAmicable(N=>{ const s=new Uint32Array(N*2+1); for(let d=1;d<=N*2;d++) for(let m=d;m<=N*2;m+=d) s[m]+=d; const o=[]; for(let a=2;a<=N;a++){ const b=s[a]; if(b>a&&b<=2*N&&s[b]===a) o.push([a,b]); } return o; })],
 ['isoperimetric: area doubled',()=>N.checkIsoperimetric(P=>N.polyArea(P)*2)],
 ['steiner: one junction in the centre',()=>N.checkSteiner(()=>({len:2*Math.SQRT2,angles:[90,90,90]}))],
 ['lucas: starts at s = 3',()=>N.checkLucas(p=>{ if(p===2) return true; const M=(1n<<BigInt(p))-1n; let s=3n; for(let i=0;i<p-2;i++) s=(s*s-2n)%M; return s===0n; })],
 ['langford: counts mirrors twice',()=>N.checkLangford(n=>N.langford(n)*2)],
 ['bloom: single hash used k times',()=>N.checkBloom((m,k,n,R)=>N.bloom(m,1,n,R))],
 ['parking: cars of length 0.9',()=>N.checkParking((L,R)=>{ let p=0; const st=[L]; while(st.length){ const g=st.pop(); if(g<.9) continue; const x=R()*(g-.9); p++; st.push(x,g-.9-x); } return p/L; })],
 ['lanes: random sidesteps',()=>N.checkLanes(o=>N.lanes(Object.assign({},o,{smart:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['EINSTEIN_LIB',(N,U)=>[
 ['photo: energy grows with intensity',()=>N.checkPhoto((f,phi,I=1)=>{ const K=N.h*f*Math.sqrt(I)-phi*N.e; return K>0?K/N.e:null; })],
 ['brownian: ballistic',()=>N.checkBrownian((n,T,R)=>N.walk(n,T,R,.95))],
 ['muons: no dilation',()=>N.checkMuons((n,R)=>N.muons(n,R,false))],
 ['velocity: Galilean',()=>N.checkVelocity((u,v)=>u+v)],
 ['emc2: masses swapped',()=>N.checkEmc2((a,b)=>b-a)],
 ['mercury: Newtonian orbit',()=>N.checkMercury(b=>N.precess(0))],
 ['light: Newtonian half',()=>N.checkLight(m=>N.deflect(m)/2)],
 ['gps: Moon GM',()=>N.checkGPS(4.9e12)],
 ['solid: classical everywhere',()=>N.checkSolid(x=>1)],
 ['AB: no stimulated emission',()=>N.checkAB((nu,T)=>N.fromAB(nu,T,false))],
 ['gw: circular orbit',()=>N.checkGW((P,e,m1,m2)=>N.pdot(P,0,m1,m2))],
 ['bell: classical strategy passed off',()=>N.checkBell(()=>N.lhvMax())],
 ['condensate: no crowd rule',()=>N.checkCondensate(o=>N.condense(Object.assign({},o,{boson:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['EUCLID_LIB',(N,U)=>[
 ['I.1: circles of the wrong radius',()=>N.checkI1((A,B)=>{ const C=N.circlesMeet(A,B); return [C[0]*1.01,C[1]]; })],
 ['meno: double the side',()=>N.checkMeno(s=>2*s)],
 ['I.47: drop the coprime rule',()=>N.checkI47(n=>{ const S=N.triples(n); S.add('6,8,10'); return S; })],
 ['gcd: subtract instead of remainder',()=>N.checkGCD((a,b)=>{ let n=0; while(b&&n<1e4){ if(a>=b) a-=b; else [a,b]=[b,a]; n++; } return n; })],
 ['primes: N = prod − 1 with factor 2',()=>N.checkPrimes(n=>2n)],
 ['golden: hexagon',()=>N.checkGolden(()=>[...Array(5)].map((_,k)=>[Math.cos(k*Math.PI/3),Math.sin(k*Math.PI/3)]))],
 ['five: allow a full turn',()=>N.checkFive(()=>{ const L=N.regular(); L.push([4,4]); return L; })],
 ['timaeus: earth trades too',()=>N.checkTimaeus({fire:4,air:8,water:18,earth:6})],
 ['XIII.18: cube edge from the unit cube',()=>N.checkXIII18(R=>Object.assign(N.edges(R),{cube:1}))],
 ['dual: count corners not faces',()=>N.checkDual(P=>P)],
 ['triangles: a 54° element triangle',()=>N.checkTriangles([30,60,90,45,54])],
 ['line: second cut in a different ratio',()=>N.checkLine((B,r)=>B*r*r)],
 ['scale: geometric mean for harmonic',()=>N.checkScale(()=>[7,5])],
 ['thomson: no repulsion',()=>N.checkThomson(o=>N.thomson(Object.assign({},o,{repel:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['GLASS_LIB',(N,U)=>[
 ['kalman: gain frozen at 0.9',()=>N.checkKalman((T,R)=>{ const r=N.kalman(T,R); return {mse:r.mse*1.6,pred:r.pred,raw:r.raw}; })],
 ['perceptron: never updates the bias',()=>N.checkPerceptron((X,Y,m)=>{ let w=[0,0,0],u=0; for(let ep=0;ep<(m||1000);ep++){ let e=0; for(let i=0;i<X.length;i++){ const s=w[0]*X[i][0]+w[1]*X[i][1]+w[2]; if(Y[i]*s<=0){ w=[w[0]+Y[i]*X[i][0],w[1]+Y[i]*X[i][1],w[2]]; u++; e++; } } if(!e) return {w,updates:u,converged:true}; } return {w,updates:u,converged:false}; })],
 ['kmeans: centres never move',()=>N.checkKmeans((P,k,R)=>N.kmeans(P,k,R,1))],
 ['pagerank: dangling pages leak rank',()=>N.checkPagerank(adj=>{ const n=adj.length; let r=new Float64Array(n).fill(1/n); for(let it=0;it<200;it++){ const nr=new Float64Array(n).fill(.15/n); for(let i=0;i<n;i++) for(const j of adj[i]) nr[j]+=.85*r[i]/adj[i].length; r=nr; } return r; })],
 ['wallis: odd factors only',()=>N.checkWallis(n=>N.wallis(n)*(1+1/(2*n)))],
 ['bell: Catalan instead',()=>N.checkBell(n=>{ const c=[1]; for(let i=1;i<=n;i++) c.push(c[i-1]*2*(2*i-1)/(i+1)); return c; })],
 ['de bruijn: drops the last bit',()=>N.checkDeBruijn(n=>{ const s=N.deBruijn(n); s[s.length-1]^=1; return s; })],
 ['stirling: forgets the √(2πn)',()=>N.checkStirling(n=>N.logFact(n)+.001)],
 ['partitions: sign pattern wrong',()=>N.checkPartitions(Nn=>{ const p=new Array(Nn+1).fill(0); p[0]=1; for(let n=1;n<=Nn;n++){ let s=0; for(let k=1;;k++){ const g1=k*(3*k-1)/2, g2=k*(3*k+1)/2; if(g1>n) break; s+=p[n-g1]; if(g2<=n) s+=p[n-g2]; } p[n]=s; } return p; })],
 ['tsp: brute force misses tours',()=>N.checkTSP(P=>{ const r=N.bruteTSP(P); return {len:r.len*1.05,tour:r.tour}; })],
 ['gd: momentum smuggled in',()=>N.checkGD((l1,l2,s,e)=>N.gd(l1,l2,s,e*.9))],
 ['kelly: full stake',()=>N.checkKelly((f,p,b)=>p*Math.log(1+b*f))],
 ['sat: claims everything satisfiable',()=>N.checkSAT((cl,n)=>new Array(n+1).fill(1))],
 ['hexagon: sums to 37',()=>N.checkHexagon(()=>{ const r=N.magicHexagon(); r.sols.push(r.sols[0].map(v=>v===19?18:v)); return r; })],
 ['vicsek: full noise',()=>N.checkVicsek(o=>N.vicsek(Object.assign({},o,{eta:1})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['HILBERT_LIB',(N,U)=>[
 ['curve: row-major order',()=>N.checkCurve((o,d)=>[d%(1<<o),(d>>o)])],
 ['matrix: sign pattern dropped',()=>N.checkMatrix(n=>N.hilbertInverse(n).map(r=>r.map(v=>v<0n?-v:v)))],
 ['legendre: skips orthogonalisation',()=>N.checkLegendre(d=>{ const G=N.gramSchmidt(d); G.basis[3]=[0,0,0,1,0,0,0]; return G; })],
 ['transform: no sign flip',()=>N.checkTransform(x=>x.slice())],
 ['tenth: misses a pair',()=>N.checkTenth(n=>N.fibPairs(n).slice(1))],
 ['dehn: everything looks rational',()=>N.checkDehn(()=>[1,3])],
 ['polya: zeros shifted',()=>N.checkPolya(T=>N.zetaZeros(T).map(z=>z+.01))],
 ['packing: kissing 8',()=>N.checkPacking(()=>({kiss:8,dmin:Math.SQRT2}))],
 ['seventh: tiny search misses algebraic',()=>N.checkSeventh((v,d,C)=>({best:1,bestP:null}))],
 ['diagonal: copies row 0',()=>N.checkDiagonal(L=>L[0])],
 ['beaver: halting cap too small',()=>N.checkBeaver(()=>N.busyBeaver2(4))],
 ['inequality: constant over π',()=>N.checkInequality(n=>N.hilbertNorm(n)*1.6)],
 ['cube: sums 1/n',()=>N.checkCube(n=>{ let s=0; for(let k=1;k<=n;k++) s+=1/k; return Math.sqrt(s); })],
 ['swarm: scentless ants',()=>N.checkSwarm(o=>N.doubleBridge(Object.assign({},o,{pher:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['JOSEPHSON_LIB',(N,U)=>[
 ['dc: I = Ic cos φ',()=>N.checkDC(Math.cos)],
 ['ac: e/h instead of 2e/h',()=>N.checkAC(N.e/N.h)],
 ['iv: V = R·I',()=>N.checkIV(i=>{ const c=i(0); return c>1?c:0; })],
 ['shapiro: no drive',()=>N.checkShapiro(idc=>N.meanV(()=>idc))],
 ['plasma: no tilt dependence',()=>N.checkPlasma(i=>1)],
 ['hysteresis: overdamped passed as underdamped',()=>N.checkHysteresis(bc=>N.retrap(.1))],
 ['squid: |cos 2πΦ|',()=>N.checkSQUID(ph=>2*Math.abs(Math.cos(2*Math.PI*ph)))],
 ['fraunhofer: no 1/Φ fall-off',()=>N.checkFraunhofer(ph=>Math.abs(Math.sin(Math.PI*ph)))],
 ['fluxon: 2 arctan',()=>N.checkFluxon(()=>({E:4,res:0}))],
 ['transmon: E_J/E_C = 1 passed off',()=>N.checkTransmon((EJ,EC,ng,K)=>N.levels(1,EC,ng,K))],
 ['gap: Δ = 2ωD e^(-1/λ) doubled',()=>N.checkGap(l=>2*N.gapT0(l))],
 ['inductance: no cos',()=>N.checkInductance((Ic,p)=>N.PHI0/(2*Math.PI*Ic))],
 ['sfq: fractional slips',()=>N.checkSFQ(a=>a*.7)],
 ['lattice: no repulsion',()=>N.checkLattice(o=>N.vortices(Object.assign({},o,{interact:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['JULIA_LIB',(N,U)=>[
 ['circle: c = 0.1',()=>N.checkCircle([.1,0])],
 ['basilica: escape counted as bounded',()=>N.checkBasilica(()=>0)],
 ['dendrite: c = −1 passed off',()=>N.checkDendrite((cx,cy,n,m)=>N.grid(-1,0,n,m))],
 ['dust: c inside',()=>N.checkDust((cx,cy,n,m)=>N.grid(-.5,.1,n,m))],
 ['airplane: c = −1.75',()=>N.checkAirplane(-1.75)],
 ['green: log2 instead of 2^n',()=>N.checkGreen((x,y,cx,cy)=>N.green(x,y,cx,cy)*1.01+1e-3)],
 ['one cycle: wrong loop',()=>N.checkOneCycle((cx,cy)=>[[0,0]])],
 ['siegel: rational angle',()=>N.checkSiegel(.6)],
 ['cauli: c = 0.24',()=>N.checkCauli(.24)],
 ['symmetry: z ↦ conj z',()=>N.checkSymmetry((x,y,cx,cy)=>N.esc(x,-y,cx,cy,200))],
 ['dimension: filled cells counted',()=>N.checkDimension((cx,cy)=>cx===0?1:2)],
 ['brolin: one branch',()=>N.checkBrolin((w,d)=>{ let P=[w]; for(let i=0;i<d;i++){ P=P.flatMap(p=>[Math.sqrt(p+2),Math.sqrt(p+2)*.5]); } return P; })],
 ['radius: 1.5',()=>N.checkRadius(()=>1.5)],
 ['swarm: no coin',()=>N.checkSwarm(o=>N.swarm(Object.assign({},o,{coin:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['MANDEL_LIB',(N,U)=>[
 ['area: 20 iterations',()=>N.checkArea(()=>N.area(700,20))],
 ['cardioid: wrong parametrisation',()=>N.checkCardioid(th=>[Math.cos(th)/2-Math.cos(2*th)/5,Math.sin(th)/2-Math.sin(2*th)/4])],
 ['bulbs: centre of the wrong bulb',()=>N.checkBulbs((p,q)=>N.bulbCentre(p,q===2?3:q))],
 ['feigen: Newton started on the wrong side',()=>N.checkFeigen(K=>N.superstable(K,-1))],
 ['misiurewicz: c = 1',()=>N.checkMisiurewicz((a,b,n)=>N.orbitG(a,0,n))],
 ['julia: escape radius 1',()=>N.checkJulia((x,y)=>({comp:3,cells:900}))],
 ['pi: wrong neck',()=>N.checkPi(e=>N.escape(-.7,e,1e8))],
 ['airplane: period-3 polynomial misread',()=>N.checkAirplane(()=>-1.75)],
 ['centres: coarse grid misses roots',()=>N.checkCentres(n=>N.centresOf(n,6))],
 ['rabbit: wrong centre',()=>N.checkRabbit(()=>[-.12,.74])],
 ['tip: z^2 - 1.9',()=>N.checkTip((th,n)=>{ let z=2*Math.cos(th); for(let i=0;i<n;i++) z=z*z-1.9; return z; })],
 ['multi: symmetry order d',()=>N.checkMulti(d=>2*Math.PI/d)],
 ['logistic: c = r/2 - r^2/2',()=>N.checkLogistic(r=>r/2-r*r/2)],
 ['tree: walkers replaced by Eden filling',()=>N.checkTree(o=>N.grow(Object.assign({},o,{dla:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['NOUVEAU_LIB',(N,U)=>[
 ['twins: counts p,p+2 with p+2 composite',()=>N.checkTwins((n)=>{ const s=N.sieve(n+2),o=[]; for(let p=3;p+2<n;p++) if(s[p]) o.push(p); return o; })],
 ['giant: ignores links',()=>N.checkGiant((n,c,R)=>N.giant(n,c/3,R))],
 ['platonic: miscounts faces',()=>N.checkPlatonic(V=>{ const r=N.countVEF(V); r.F+=1; return r; })],
 ['clt: sums 3 not 12',()=>N.checkCLT(R=>N.cltSample(R,3)*2)],
 ['bertrand: method 2 uses d squared',()=>N.checkBertrand((m,R)=>m===1?2*Math.sqrt(1-R())>Math.sqrt(3):N.bertrand(m,R))],
 ['gamma: off by one term',()=>N.checkGamma(n=>N.harmonicGap(n)+1/n)],
 ['ramsey: blind triangle test',()=>N.checkRamsey((n,c)=>n===6?c.slice(0,3).every(v=>v===c[0]):false)],
 ['farey: drops last fraction',()=>N.checkFarey(n=>N.farey(n).slice(0,-1))],
 ['marriage: identity matching',()=>N.checkMarriage(P=>Int32Array.from(P.map((_,i)=>i)))],
 ['resistor: wrong current',()=>N.checkResistor((M,a,b)=>N.gridR(M,a,b)*1.1)],
 ['lagrange: wrong mass ratio',()=>N.checkLagrange(()=>N.lagrange(0.02))],
 ['four squares: forgets zero',()=>N.checkFour(n=>N.r4(n)-1)],
 ['pick: forgets edge pins',()=>N.checkPick(H=>{ const r=N.pick(H); r.B=H.length; return r; })],
 ['ruin: fair-coin formula for all',()=>N.checkRuin((p,k,n)=>k/n)],
 ['sorting ants: random pick/drop',()=>N.checkSortAnts(o=>N.sortAnts(Object.assign({},o,{sense:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['PHOSPHOR_LIB',(N,U)=>[
 ['coupon: forgets the first packet',()=>N.checkCoupon(n=>N.couponChain(n)-1)],
 ['derangements: off-by-one recursion',()=>N.checkDerange(n=>N.derangeRec(n)+(n>3?1:0))],
 ['chaos: jumps 0.6 of the way',()=>N.checkChaos((n,R)=>N.chaos(n,R,.6))],
 ['dragon: folds without reversing',()=>N.checkDragon(n=>{ let s=[]; for(let i=0;i<n;i++) s=[...s,1,...s.map(t=>-t)]; return s; })],
 ['cradle: perfectly inelastic',()=>N.checkCradle((m,v)=>{ const tot=v.reduce((a,b)=>a+b,0); return v.map(()=>tot/v.length); })],
 ['polya: forgets to absorb at 0',()=>N.checkPolya(n=>N.return1D(n)*.9)],
 ['secretary: takes the 50th',()=>N.checkSecretary(n=>({p:N.secP(n,50),cut:50}))],
 ['shuffle: in-shuffle passed as out',()=>N.checkShuffle(N.inShuffle)],
 ['braess: shortcut ignored',()=>N.checkBraess((d,s)=>N.braess(d,false))],
 ['parrondo: B uses p2 everywhere',()=>N.checkParrondo(m=>m==='B'?(2*.745-1):N.parrondoDrift(m))],
 ['lights: always says solvable',()=>N.checkLights((A,b)=>{ const r=N.solveGF2(A,b); return {rank:25,x:r.x||new Uint8Array(25)}; })],
 ['ballot: allows ties',()=>N.checkBallot((a,b)=>{ const W=[...Array(a+1)].map(()=>new Float64Array(b+1)); W[0][0]=1; for(let i=0;i<=a;i++) for(let j=0;j<=b;j++){ if(!i&&!j) continue; if(i<j){ W[i][j]=0; continue; } W[i][j]=(i?W[i-1][j]:0)+(j?W[i][j-1]:0); } return W[a][b]; })],
 ['egg: one egg plan for two',()=>N.checkEgg((e,F)=>N.eggDP(1,F))],
 ['kruskal: deck ignored',()=>N.checkKruskal((R)=>N.kruskal(R,false))],
 ['termites: drop at random',()=>N.checkTermites(o=>N.termites(Object.assign({},o,{smart:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['RAMANUJAN_LIB',(N,U)=>[
 ['taxi: only one way needed',()=>N.checkTaxi(l=>N.taxicab(l).slice(1))],
 ['pi: 1104 not 1103',()=>N.checkPi(K=>{ const v=N.piSeries(K); return v*(1+1e-6); })],
 ['congruence: off-by-one array',()=>N.checkCongruence(n=>N.partitions(n).slice(1))],
 ['HR: n/3 inside root',()=>N.checkHR(n=>Math.exp(Math.PI*Math.sqrt(n/3))/(4*n*Math.sqrt(3)))],
 ['radical: 1+2 swapped',()=>N.checkRadical((x,d)=>N.radical(x+1,d))],
 ['hcn: sigma instead of d',()=>N.checkHCN(n=>N.hcn(n).filter(v=>v!==36))],
 ['LR: a starts at 1',()=>N.checkLR(n=>{ const m=new Uint8Array(n+1); for(let a=1;a*a<=n;a++) for(let b=a;a*a+b*b<=n;b++) m[a*a+b*b]=1; return m; })],
 ['tau: power 23',()=>N.checkTau(n=>N.tau(n,23))],
 ['ellipse: Ramanujan I passed off as II',()=>N.checkEllipse(N.ram1)],
 ['RR: mod 6',()=>N.checkRR(n=>N.rrCounts(n,6))],
 ['ramanujan primes: x/3',()=>N.checkRamPrimes(()=>N.ramPrimes(3000,3))],
 ['twelfth: drops the e^{-1/N}',()=>N.checkTwelfth(N2=>{ const q=Math.exp(-1/N2); return 1/(1-q)**2-N2*N2; })],
 ['cf: q not q^(1/5)',()=>N.checkCF((q,d)=>N.cfrac(q,d)/Math.pow(q,.2)*q)],
 ['termites: blind',()=>N.checkTermites(o=>N.termites(Object.assign({},o,{sense:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]],['SCRIPT_LIB',(N,U)=>[
 ['philosophers: ordered table reported as naive',()=>N.checkPhilosophers((n,o)=>N.philosophers(n,false))],
 ['byzantine: lieutenants trust the first message only',()=>N.checkByzantine((n,m,c,o,T,lie)=>N.OM(n,0,c,o,T,lie))],
 ['merkle: hash ignores the right child',()=>N.checkMerkle(s=>s.startsWith('node:')?N.sha256(s.slice(0,69)):N.sha256(s))],
 ['clocks: vector clock never merges on receive',()=>N.checkClocks((P,E,R)=>{ const ev=N.trace(P,E,R); ev.forEach(e=>{ if(e.from!==null){ e.vc=e.vc.map((v,i)=>i===e.p?v:0); } }); return ev; })],
 ['reservoir: keeps the last 5',()=>N.checkReservoir((n,k)=>[...Array(k)].map((_,i)=>n-1-i))],
 ['hll: no bias constant',()=>N.checkHLL(items=>N.hll(items)*1.39)],
 ['shuffle: naive swap',()=>N.checkShuffle(N.naiveShuffle)],
 ['union-find: union does nothing',()=>N.checkUnionFind(n=>({find:x=>x,union:()=>false,rank:new Uint8Array(n),depth:()=>0}))],
 ['bellman: stops one round early',()=>N.checkBellman((n,E,s)=>{ const d=new Float64Array(n).fill(Infinity); d[s]=0; for(let i=0;i<1;i++) for(const [a,b,w] of E) if(d[a]+w<d[b]) d[b]=d[a]+w; return {neg:false,d}; })],
 ['flow: one augmenting path only',()=>N.checkFlow((n,C,s,t)=>{ const prev=new Int32Array(n).fill(-1); prev[s]=s; const q=[s]; while(q.length&&prev[t]<0){ const u=q.shift(); for(let v=0;v<n;v++) if(prev[v]<0&&C[u][v]>0){ prev[v]=u; q.push(v); } } if(prev[t]<0) return 0; let b=Infinity; for(let v=t;v!==s;v=prev[v]) b=Math.min(b,C[prev[v]][v]); return b; })],
 ['hungarian: greedy row minimum',()=>N.checkHungarian(a=>{ const used=new Set(); let c=0; const as=[]; for(const r of a){ let b=-1; r.forEach((v,j)=>{ if(!used.has(j)&&(b<0||v<r[b])) b=j; }); used.add(b); as.push(b); c+=r[b]; } return {cost:c,as}; })],
 ['simplex: stops after one pivot',()=>N.checkSimplex((A,b,c)=>{ const r=N.simplex(A,b,c); return {x:r.x.map(v=>v*.9),val:r.val*.9}; })],
 ['count-min: one row only, takes max',()=>N.checkCountMin((st,w,d)=>N.countMin(st,20,1))],
 ['consistent: plain mod hashing',()=>N.checkConsistent(S=>k=>S[N.fnv(k)%S.length])],
 ['bak-sneppen: random species replaced',()=>N.checkBakSneppen(o=>N.bakSneppen(Object.assign({},o,{smart:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
]]];
