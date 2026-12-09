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
if(typeof module!=='undefined') module.exports=BONE_LIB;
