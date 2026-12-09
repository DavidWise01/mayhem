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
if(typeof module!=='undefined') module.exports=PRINTS_LIB;
