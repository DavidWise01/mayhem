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
if(typeof module!=='undefined') module.exports=ART_LIB;
