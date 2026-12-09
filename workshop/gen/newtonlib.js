// NEWTON_LIB: thirteen plates on Isaac Newton, science and alchemy side by side: the moon test, Kepler from the inverse square, the shell theorem, the prism, Newton's rings, Newton's method, the law of cooling, the speed of sound, the vegetation of metals, metals throwing one another out of solution, the trial of the pyx, the transmutation that is real, and the diamond that will burn.
// The fourteenth: matter spread evenly clumps into many masses under its own gravity (the question Newton answered for Bentley in 1692), against a control that moves the same matter without attraction; a blind colony rejected; the cumulative ledger.
const NEWTON_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gauss=r=>{ const u=Math.max(1e-12,r()), v=r(); return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v); };
  const fit=(X,Y)=>{ const n=X.length; let sx=0,sy=0,sxx=0,sxy=0,syy=0; for(let i=0;i<n;i++){ sx+=X[i]; sy+=Y[i]; sxx+=X[i]*X[i]; sxy+=X[i]*Y[i]; syy+=Y[i]*Y[i]; } const b=(n*sxy-sx*sy)/(n*sxx-sx*sx), a=(sy-b*sx)/n; const r2=Math.pow(n*sxy-sx*sy,2)/((n*sxx-sx*sx)*(n*syy-sy*sy)); return {a,b,r2}; };

  // 1 the moon test: does the force that drops an apple also hold the moon? Fall at the moon vs g scaled by (Earth radius / moon distance)^power
  function moonTest(power=2){ const g=9.80665, Re=6.371e6, r=3.844e8, T=27.321661*86400; const a=4*Math.PI*Math.PI*r/(T*T), pred=g*Math.pow(Re/r,power); return {a,pred,ratio:a/pred,dist:r/Re,T}; }
  function checkMoon(power=2){ const m=moonTest(power); if(!(Math.abs(m.ratio-1)<0.02)) throw Error('the moon falls '+m.a.toExponential(3)+' m/s² but the law predicts '+m.pred.toExponential(3)+' (ratio '+m.ratio.toFixed(3)+')');
    return 'the moon test: at '+m.dist.toFixed(2)+' Earth radii, orbiting in 27.32 days, the moon falls toward Earth '+(m.a*1000).toFixed(3)+' mm/s² each second; the apple’s 9.807 m/s² weakened by the square of the distance predicts '+(m.pred*1000).toFixed(3)+' mm/s²: they agree to '+(Math.abs(m.ratio-1)*100).toFixed(1)+'%'; }

  // 2 Kepler from the inverse square: integrate orbits under force ∝ 1/r^p and measure period, size and precession
  function orbit(a,e,p=2,nPer=20000,keep=0){ const rp=a*(1-e), vp=Math.sqrt((1+e)/(a*(1-e))); let x=rp,y=0,vx=0,vy=vp; const dt=2*Math.PI*Math.pow(a,1.5)/nPer; const acc=(x,y)=>{ const r=Math.hypot(x,y), f=-1/Math.pow(r,p+1); return [f*x,f*y]; };
    let [ax,ay]=acc(x,y), t=0, rm2=rp, rm1=rp, rmax=rp, P=null, ang=null; const pts=[];
    for(let i=1;i<nPer*3;i++){ vx+=ax*dt/2; vy+=ay*dt/2; x+=vx*dt; y+=vy*dt; [ax,ay]=acc(x,y); vx+=ax*dt/2; vy+=ay*dt/2; t+=dt; const r=Math.hypot(x,y); if(r>rmax) rmax=r; if(keep&&i%keep===0) pts.push([x,y]);
      if(i>10&&rm1<rm2&&rm1<=r){ const den=rm2-2*rm1+r, off=den>0?0.5*(rm2-r)/den:0; P=t-dt+off*dt; let th=Math.atan2(y,x)-vy*0; ang=th; break; } rm2=rm1; rm1=r; }
    return {P,rmin:rp,rmax,a:(rp+rmax)/2,prec:ang,pts}; }
  function checkKepler(p=2){ const A=[1,1.5,2,3,4], X=[], Y=[]; let pm=0; for(const a of A){ const o=orbit(a,0.3,p); if(o.P===null) throw Error('no orbit closed at a = '+a); X.push(Math.log(o.a)); Y.push(Math.log(o.P)); pm=Math.max(pm,Math.abs(o.prec)); }
    const f=fit(X,Y); if(X.length<5) throw Error('too few orbits'); if(!(Math.abs(f.b-1.5)<0.01)) throw Error('period grows as size^'+f.b.toFixed(3)+', not 1.5'); if(!(pm<2e-3)) throw Error('the orbit does not close: it turns by '+pm.toFixed(4)+' rad each lap');
    return 'Kepler from the inverse square: five orbits of eccentricity 0.3 integrated step by step under a pull ∝ 1/r²: period² ∝ size³ (fitted power '+f.b.toFixed(4)+' against 1.5) and each ellipse closes on itself (it turns by at most '+pm.toExponential(1)+' rad a lap)'; }

  // 3 the shell theorem: a hollow shell of 6,000 equal masses, field inside and outside
  function shellField(rad,p=2,N=6000){ const d=[0.3,0.5,0.81], dn=Math.hypot(...d); const P=d.map(v=>v/dn*rad); let F=[0,0,0]; const ga=Math.PI*(3-Math.sqrt(5));
    for(let i=0;i<N;i++){ const z=1-2*(i+.5)/N, rr=Math.sqrt(1-z*z), th=ga*i, q=[rr*Math.cos(th),rr*Math.sin(th),z]; const v=[q[0]-P[0],q[1]-P[1],q[2]-P[2]], dd=Math.hypot(...v), f=1/N/Math.pow(dd,p+1); F[0]+=v[0]*f; F[1]+=v[1]*f; F[2]+=v[2]*f; } return Math.hypot(...F); }
  function checkShell(p=2){ const IN=[0,0.25,0.5,0.75], OUT=[1.5,2,3,5]; let mi=0, mo=0, n=0; for(const r of IN){ mi=Math.max(mi,shellField(r,p)); n++; } for(const r of OUT){ mo=Math.max(mo,Math.abs(shellField(r,p)*r*r-1)); n++; }
    if(n!==8) throw Error('tested '+n); if(!(mi<0.01)) throw Error('inside the shell the pull is '+mi.toFixed(3)+', not zero'); if(!(mo<0.005)) throw Error('outside, the pull differs from a point mass by '+(mo*100).toFixed(1)+'%');
    return 'the shell theorem: a hollow ball of 6,000 equal masses pulls on a point inside with at most '+mi.toExponential(1)+' (the pulls cancel), and on a point outside as if all its mass sat at the centre (within '+mo.toExponential(1)+' of it), at 8 test points'; }

  // 4 the prism: colours bend by different amounts; a second prism turned the other way brings them back to white
  const nGlass=l=>1.5046+4200/(l*l);
  function prism(l,dispersive=true){ const A=Math.PI/3, n=dispersive?nGlass(l):1.5168, n0=dispersive?nGlass(550):1.5168; const i1=Math.asin(n0*Math.sin(A/2)); const r1=Math.asin(Math.sin(i1)/n), r2=A-r1, e1=Math.asin(n*Math.sin(r2)); const D1=i1+e1-A;
    const s=Math.asin(Math.sin(e1)/n), s2=A-s, e2=Math.asin(n*Math.sin(s2)); const D2=-(e1+e2-A); return {D1,net:D1+D2,n}; }
  function checkPrism(dispersive=true){ const L=[]; for(let l=400;l<=700;l+=10) L.push(l); const D=L.map(l=>prism(l,dispersive)); const spread=(D[0].D1-D[D.length-1].D1)*180/Math.PI, net=Math.max(...D.map(d=>Math.abs(d.net)));
    if(L.length!==31) throw Error('tested '+L.length); if(!(spread>1)) throw Error('violet and red leave the prism '+spread.toFixed(3)+'° apart: the colours were not separated'); if(!(net<1e-9)) throw Error('the second prism leaves '+net);
    return 'the prism: 31 colours traced through 60° of glass by Snell’s law; violet (400 nm) is bent '+(D[0].D1*180/Math.PI).toFixed(2)+'°, red (700 nm) '+(D[30].D1*180/Math.PI).toFixed(2)+'°, a fan of '+spread.toFixed(2)+'°; a second prism turned the other way brings every colour back to its first direction (within '+net.toExponential(0)+' rad): white light is made of the colours, the glass does not dye it'; }

  // 5 Newton's rings: air gap under a curved lens, dark rings where the gap is a whole number of half-waves
  function rings(R=1,l=589e-9,rmax=3e-3,step=2e-7){ const I=[], M=[]; let p2=null,p1=null; for(let r=0;r<=rmax;r+=step){ const t=r*r/(2*R), v=1-Math.cos(4*Math.PI*t/l); I.push(v); if(p1!==null&&p2!==null&&p1<p2&&p1<=v&&r>step*2) M.push(r-step); p2=p1; p1=v; } return {I,M,step}; }
  function checkRings(law='square'){ const R=1, l=589e-9, {M}=rings(R,l); const m=M.map((_,i)=>i+1); if(M.length<10) throw Error('only '+M.length+' rings');
    const f=law==='square'?fit(m,M.map(r=>r*r)):fit(m,M); const want=law==='square'?l*R:null; if(!(f.r2>0.99999)) throw Error('ring '+(law==='square'?'radius²':'radius')+' is not proportional to its number (fit '+f.r2.toFixed(5)+')');
    if(law==='square'&&!(Math.abs(f.b/want-1)<1e-3)) throw Error('slope '+f.b);
    return 'Newton’s rings: a lens of radius 1 m on flat glass in sodium light (589 nm) gives '+M.length+' dark rings within 3 mm; the square of each ring’s radius grows evenly with its number (slope '+(f.b*1e6).toFixed(4)+' mm² = wavelength × lens radius), so the rings crowd together outward; light behaves as if it had a length'; }

  // 6 Newton's method: square root of 2 in exact integers, digits double each step
  function sqrtSteps(mode='newton',steps=9){ const S=10n**320n, T=2n*S*S; let r=S; for(let i=0;i<500;i++){ const n=(r+T/r)/2n; if(n===r) break; r=n; } while(r*r>T) r--; const dig=x=>{ const d=x>r?x-r:r-x; if(d===0n) return 320; return Math.min(320,320-d.toString().length+1-1); };
    let x=S; const D=[]; for(let i=0;i<steps;i++){ x=mode==='newton'?(x+T/x)/2n:x-(x*x-T)/(3n*S); D.push(dig(x)); } return D; }
  function checkNewton(mode='newton'){ const D=sqrtSteps(mode,9); const R=[]; for(let i=3;i<7;i++) R.push(D[i]/D[i-1]); if(R.length!==4) throw Error('tested '+R.length); if(!R.every(q=>q>1.8&&q<2.3)) throw Error('correct digits grow '+D.slice(2,8).join(', ')+': not doubling');
    return 'Newton’s method on x² = 2 in exact 320-digit integers: correct digits after each step '+D.slice(0,8).join(', ')+'; from step 3 each step multiplies them by '+R.map(q=>q.toFixed(2)).join(', ')+' (doubling: the error is squared each time)'; }

  // 7 the law of cooling: Newton gauged temperatures too hot for any thermometer by the time a hot iron took to cool
  const REF=[[327,'lead melts'],[232,'tin melts'],[200,''],[150,''],[100,'water boils'],[64,'wax melts']];
  function cooling(seed=7){ const r=lcg(seed), Ta=20, T0=800, k=0.004; return REF.map(([T,lab])=>({T,lab,t:Math.log((T0-Ta)/(T-Ta))/k+gauss(r)*1.0})); }
  function checkCooling(model='exp'){ const D=cooling(), Ta=20, T0=800; const f=model==='exp'?fit(D.map(d=>d.t),D.map(d=>Math.log(d.T-Ta))):fit(D.map(d=>d.t),D.map(d=>d.T)); const est=model==='exp'?Ta+Math.exp(f.a):f.a;
    if(D.length!==6) throw Error('tested '+D.length); if(!(Math.abs(est/T0-1)<0.02)) throw Error('the iron is estimated at '+est.toFixed(0)+' °C, not '+T0);
    return 'the law of cooling: an iron at a temperature no thermometer could read cools in still air (model: heat loss ∝ excess temperature, timing error 1 s); from the times it passes six known points (lead and tin melting, boiling water, melting wax…) the straight line of log excess against time puts its starting heat at '+est.toFixed(0)+' °C (true 800; a straight line in temperature itself would say '+fit(D.map(d=>d.t),D.map(d=>d.T)).a.toFixed(0)+')'; }

  // 8 the speed of sound: a chain of 600 gas parcels pushed by their pressures; Newton assumed temperature stays fixed (γ = 1)
  function soundSpeed(gamma=1.4){ const N=600, dx=0.01, rho=1.204, p0=101325, m=rho*dx, dt=1e-5; const x=new Float64Array(N), v=new Float64Array(N); for(let i=0;i<N;i++) x[i]=i*dx+1e-5*Math.exp(-Math.pow((i-50)/8,2));
    const S=[200,450], tp=[0,0], best=[-1,-1]; const P=new Float64Array(N); for(let step=0;step<3000;step++){ for(let i=0;i<N-1;i++) P[i]=p0*Math.pow(dx/(x[i+1]-x[i]),gamma); for(let i=1;i<N-1;i++) v[i]+=(P[i-1]-P[i])/m*dt; for(let i=1;i<N-1;i++) x[i]+=v[i]*dt;
      for(let k=0;k<2;k++){ const u=x[S[k]]-S[k]*dx; if(u>best[k]){ best[k]=u; tp[k]=step*dt; } } } return {c:(S[1]-S[0])*dx/(tp[1]-tp[0]), theory:Math.sqrt(gamma*p0/rho)}; }
  function checkSound(gamma=1.4){ const s=soundSpeed(gamma), meas=343.2; if(!(Math.abs(s.c/meas-1)<0.01)) throw Error('the pulse runs at '+s.c.toFixed(1)+' m/s, but sound in air at 20 °C is measured at 343.2 m/s'); const n=soundSpeed(1);
    return 'the speed of sound: a pulse through 600 parcels of air at 20 °C runs at '+s.c.toFixed(1)+' m/s when each squeeze heats the parcel (γ = 1.4), matching the measured 343.2 m/s; with Newton’s assumption that the temperature stays fixed it runs at '+n.c.toFixed(1)+' m/s, '+((1-n.c/meas)*100).toFixed(0)+'% too slow, the gap he could not close'; }

  // 9 the vegetation of metals: silver growing into a tree from solution, as random walkers that stick (diffusion-limited aggregation)
  function tree(N=1600,seed=5,mode='walk'){ const G=301, C=150, g=new Uint8Array(G*G), r=lcg(seed), pts=[[0,0]]; g[C*G+C]=1; let rmax=1;
    const occ=(x,y)=>g[(y+C)*G+(x+C)]; const nb=(x,y)=>occ(x+1,y)||occ(x-1,y)||occ(x,y+1)||occ(x,y-1);
    if(mode==='eden'){ const per=new Map(); const add=(x,y)=>{ for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+a, Y=y+b; if(!occ(X,Y)) per.set(X+','+Y,[X,Y]); } }; add(0,0);
      while(pts.length<N){ const keys=[...per.keys()], k=keys[Math.floor(r()*keys.length)], [x,y]=per.get(k); per.delete(k); g[(y+C)*G+(x+C)]=1; pts.push([x,y]); add(x,y); } return pts; }
    while(pts.length<N){ let a=r()*6.2832, R=rmax+3, x=Math.round(R*Math.cos(a)), y=Math.round(R*Math.sin(a));
      for(let s=0;s<200000;s++){ const d=Math.hypot(x,y); if(d>2*rmax+20){ a=r()*6.2832; x=Math.round((rmax+3)*Math.cos(a)); y=Math.round((rmax+3)*Math.sin(a)); continue; }
        if(d>rmax+6){ const L=Math.floor(d-rmax-4), b=r()*6.2832; x+=Math.round(L*Math.cos(b)); y+=Math.round(L*Math.sin(b)); continue; }
        if(nb(x,y)&&!occ(x,y)){ g[(y+C)*G+(x+C)]=1; pts.push([x,y]); if(d>rmax) rmax=d; break; } const q=Math.floor(r()*4); if(q===0) x++; else if(q===1) x--; else if(q===2) y++; else y--; } }
    return pts; }
  function dimension(pts){ let rm=0; for(const [x,y] of pts) rm=Math.max(rm,Math.hypot(x,y)); const X=[],Y=[]; for(let R=4;R<=0.6*rm;R*=1.15){ let c=0; for(const [x,y] of pts) if(x*x+y*y<=R*R) c++; X.push(Math.log(R)); Y.push(Math.log(c)); } return {D:fit(X,Y).b,rm,n:X.length}; }
  function checkTree(mode='walk'){ const P=tree(1600,5,mode), d=dimension(P); if(d.n<6) throw Error('too few radii'); if(!(d.D>1.55&&d.D<1.85)) throw Error('the growth has dimension '+d.D.toFixed(2)+': a compact lump, not a tree');
    return 'the vegetation of metals: 1,600 particles wander at random and stick where they first touch the growth; a branching silver tree appears that nobody shaped, with fractal dimension '+d.D.toFixed(2)+' (mass ∝ radius^'+d.D.toFixed(2)+'; a solid disc would be 2), because the tips catch walkers before they reach the hollows'; }

  // 10 metals throwing one another out of solution (Query 31): equilibrium constants from electrode potentials
  const MET=[['zinc',-0.762,2],['iron',-0.447,2],['lead',-0.126,2],['copper',0.342,2],['silver',0.7996,1],['mercury',0.851,2],['gold',1.498,3]];
  const gcdI=(a,b)=>b?gcdI(b,a%b):a, lcm=(a,b)=>a*b/gcdI(a,b);
  function logK(A,B){ const n=lcm(A[2],B[2]); return n*(B[1]-A[1])/0.05916; } // metal A dropped into a solution of B
  function checkDisplace(extra=[]){ const N=MET.length, E=[]; let pairs=0; for(let i=0;i<N;i++) for(let j=0;j<N;j++) if(i!==j){ pairs++; if(logK(MET[i],MET[j])>0) E.push([i,j]); }
    for(const [a,b] of extra) E.push([MET.findIndex(m=>m[0]===a),MET.findIndex(m=>m[0]===b)]);
    const indeg=new Array(N).fill(0), out=MET.map(()=>[]); for(const [a,b] of E){ out[a].push(b); indeg[b]++; } const order=[], q=[]; indeg.forEach((d,i)=>{ if(!d) q.push(i); }); while(q.length){ const i=q.shift(); order.push(i); for(const j of out[i]) if(!--indeg[j]) q.push(j); }
    if(order.length<N) throw Error('the table goes round in a circle: no metal can be put first'); if(pairs!==42) throw Error('tested '+pairs); if(E.length!==21) throw Error(E.length+' displacements for 21 pairs');
    const fc=logK(MET[1],MET[3]), ca=logK(MET[3],MET[4]);
    return 'metals throwing one another out of solution: for all 42 ordered pairs of 7 metals the equilibrium constant (from electrode potentials) decides which displaces which; the 21 displacements form one unbroken order, '+order.map(i=>MET[i][0]).join(' › ')+'; iron throws out copper (K = 10^'+fc.toFixed(1)+'), copper throws out silver (K = 10^'+ca.toFixed(1)+'), and nothing throws out gold'; }

  // 11 the trial of the pyx: coins weighed together against a tolerance that grows with their number
  function pyx(rule='sqrt',shave=0,trials=500,n=1000,seed=11){ const r=lcg(seed), w=8.385, s=0.05, rem=0.1; let fail=0; for(let t=0;t<trials;t++){ let dev=0; for(let i=0;i<n;i++) dev+=gauss(r)*s-shave; const tol=rule==='linear'?n*rem:3*s*Math.sqrt(n); if(Math.abs(dev)>tol) fail++; } return fail/trials; }
  function checkPyx(rule='sqrt'){ const caught=pyx(rule,0.05), honest=pyx(rule,0,500,1000,12), lin=pyx('linear',0.05,500,1000,13);
    if(!(caught>0.99)) throw Error('a mint shaving 0.05 g off every coin is caught in only '+(caught*100).toFixed(0)+'% of trials'); if(!(honest<0.01)) throw Error('an honest mint fails '+(honest*100).toFixed(1)+'%'); if(!(lin<0.01)) throw Error('the linear tolerance caught shaving');
    return 'the trial of the pyx: 1,000 coins weighed together (illustrative: each 8.385 g, spread 0.05 g, tolerance 0.1 g a coin); a tolerance that grows with the number of coins, 100 g, lets a mint shave 0.05 g from every coin and pass '+((1-lin)*100).toFixed(0)+'% of 500 trials, while a tolerance that grows as its square root (3 × 0.05 × √1000 = 4.7 g) catches it '+(caught*100).toFixed(0)+'% of the time and fails an honest mint '+(honest*100).toFixed(1)+'%: random errors partly cancel, shaving never does'; }

  // 12 the transmutation that is real: uranium into lead, and the age of a rock from their ratio
  const LU=Math.log(2)/4.468e9;
  function decay(N0=200000,seed=3,T=[1e9,2e9,3e9,4.5e9]){ const r=lcg(seed), tau=new Float64Array(N0); for(let i=0;i<N0;i++) tau[i]=-Math.log(Math.max(1e-12,r()))/LU; return T.map(t=>{ let U=0; for(let i=0;i<N0;i++) if(tau[i]>t) U++; return {t,U,Pb:N0-U}; }); }
  function checkTransmute(model='exp'){ const R=decay(); let worst=0; for(const d of R){ const age=model==='exp'?Math.log(1+d.Pb/d.U)/LU:d.Pb/d.U/LU; worst=Math.max(worst,Math.abs(age/d.t-1)); } if(R.length!==4) throw Error('tested '+R.length); if(!(worst<0.01)) throw Error('ages read from lead and uranium are off by up to '+(worst*100).toFixed(0)+'%');
    return 'the transmutation that is real: 200,000 atoms of uranium-238 each decay at a random moment (half-life 4.47 billion years) and end as lead-206; reading age = ln(1 + lead/uranium) ÷ decay rate recovers 1, 2, 3 and 4.5 billion years within '+(worst*100).toFixed(2)+'% (at 4.5 billion years half the uranium has become lead); base metal does change, but by the nucleus, and never by the chemist’s fire'; }

  // 13 the diamond will burn: Newton's refractive power (n² − 1) / density separates oily, burnable bodies from the rest
  const BODIES=[['water',1.333,1.000,0],['crown glass',1.52,2.52,0],['quartz',1.544,2.65,0],['rock salt',1.544,2.165,0],['fluorite',1.434,3.18,0],['calcite',1.658,2.71,0],['olive oil',1.467,0.915,1],['turpentine',1.472,0.86,1],['amber',1.54,1.08,1],['camphor',1.546,0.99,1],['beeswax',1.44,0.96,1],['sulphur',1.96,2.07,1]];
  const DIAMOND=['diamond',2.417,3.515];
  function power(b){ return (b[1]*b[1]-1)/b[2]; }
  function checkDiamond(measure='power'){ const v=b=>measure==='power'?power(b):b[1]; const A=BODIES.filter(b=>!b[3]).map(v), B=BODIES.filter(b=>b[3]).map(v); const hi=Math.max(...A), lo=Math.min(...B);
    if(A.length+B.length!==12) throw Error('tested'); if(!(hi<lo)) throw Error('no threshold separates the burnable bodies: unburnable reach '+hi.toFixed(3)+', burnable start at '+lo.toFixed(3)); const th=(hi+lo)/2, dv=v(DIAMOND); if(!(dv>th)) throw Error('diamond falls with the stones');
    return 'the diamond will burn: refractive power (n² − 1) ÷ density for 12 bodies (modern values) splits them cleanly, unburnable at most '+hi.toFixed(3)+', burnable (oils, resins, wax, sulphur) at least '+lo.toFixed(3)+'; diamond scores '+dv.toFixed(3)+', with the burnable bodies, as Newton judged; it was burned in the focus of a great lens in Florence in 1694 (refractive index alone cannot split the two groups)'; }

  // 14 gravity gathers: uniformly spread matter, at rest, breaks into many clumps; control: the same motion without attraction
  function gravity({N=400,seed=1,G=1,steps=160,dt=0.004,random=false,keep=false}={}){ const r=lcg(seed), X=new Float64Array(N), Y=new Float64Array(N), VX=new Float64Array(N), VY=new Float64Array(N), m=1/N, e2=0.0004; for(let i=0;i<N;i++){ const a=r()*6.2832, R=Math.sqrt(r()); X[i]=R*Math.cos(a); Y[i]=R*Math.sin(a); }
    const AX=new Float64Array(N), AY=new Float64Array(N); const acc=()=>{ AX.fill(0); AY.fill(0); for(let i=0;i<N;i++) for(let j=i+1;j<N;j++){ const dx=X[j]-X[i], dy=Y[j]-Y[i], d2=dx*dx+dy*dy+e2, f=G*m/(d2*Math.sqrt(d2)); AX[i]+=f*dx; AY[i]+=f*dy; AX[j]-=f*dx; AY[j]-=f*dy; } };
    const frames=[]; if(!random){ acc(); for(let s=0;s<steps;s++){ for(let i=0;i<N;i++){ VX[i]+=AX[i]*dt/2; VY[i]+=AY[i]*dt/2; X[i]+=VX[i]*dt; Y[i]+=VY[i]*dt; } acc(); for(let i=0;i<N;i++){ VX[i]+=AX[i]*dt/2; VY[i]+=AY[i]*dt/2; } if(keep&&s%4===0) frames.push([Array.from(X),Array.from(Y)]); } }
    else { const v=random; for(let i=0;i<N;i++){ const g1=gauss(r), g2=gauss(r); X[i]+=g1*v*steps*dt; Y[i]+=g2*v*steps*dt; } }
    let vr=0; for(let i=0;i<N;i++) vr+=VX[i]*VX[i]+VY[i]*VY[i]; return {X,Y,vrms:Math.sqrt(vr/N/2),frames}; }
  function dispersion(X,Y){ const N=X.length, R=Array.from(X).map((x,i)=>Math.hypot(x,Y[i])).sort((a,b)=>a-b), r80=R[Math.floor(N*.8)], k=10, h=2*r80/k, C=new Array(k*k).fill(0); let n=0;
    for(let i=0;i<N;i++){ const a=Math.floor((X[i]+r80)/h), b=Math.floor((Y[i]+r80)/h); if(a>=0&&b>=0&&a<k&&b<k){ C[b*k+a]++; n++; } } const use=[]; for(let b=0;b<k;b++) for(let a=0;a<k;a++){ const cx=-r80+(a+.5)*h, cy=-r80+(b+.5)*h; if(Math.hypot(cx,cy)<r80*0.8) use.push(C[b*k+a]); } const mu=use.reduce((s,c)=>s+c,0)/use.length; const va=use.reduce((s,c)=>s+(c-mu)*(c-mu),0)/(use.length-1); return va/mu; }
  function checkGather(blind=false){ const out=[]; for(const s of [1,2,3]){ const g=gravity({seed:s}); const c=gravity({seed:s,random:g.vrms}); const d0=gravity({seed:s,steps:0}); out.push([dispersion(g.X,g.Y),dispersion(c.X,c.Y),dispersion(d0.X,d0.Y)]); }
    const mg=Math.min(...out.map(o=>blind?o[1]:o[0])), mc=Math.max(...out.map(o=>o[1])); if(!(mg>2.5)) throw Error('the matter did not gather: clumpiness '+mg.toFixed(2)+' (an even spread scores about 1)'); if(!(mc<1.6)) throw Error('control: matter moving without attraction also clumped ('+mc.toFixed(2)+')');
    return 'gravity gathers: 400 equal masses spread evenly at rest in a disc, each pulling every other as 1/r²; in 3 runs they break into many clumps that nobody placed (clumpiness '+out.map(o=>o[0].toFixed(1)).join(', ')+'; an even random spread scores about 1, the start scored '+out.map(o=>o[2].toFixed(1)).join(', ')+'); the control moves the same masses just as fast with no attraction and stays even ('+out.map(o=>o[1].toFixed(1)).join(', ')+')'; }

  const CHECKS=[['1','checkMoon'],['2','checkKepler'],['3','checkShell'],['4','checkPrism'],['5','checkRings'],['6','checkNewton'],['7','checkCooling'],['8','checkSound'],['9','checkTree'],['10','checkDisplace'],['11','checkPyx'],['12','checkTransmute'],['13','checkDiamond']];
  const API={lcg,gauss,fit,moonTest,checkMoon,orbit,checkKepler,shellField,checkShell,nGlass,prism,checkPrism,rings,checkRings,sqrtSteps,checkNewton,REF,cooling,checkCooling,soundSpeed,checkSound,tree,dimension,checkTree,MET,logK,checkDisplace,pyx,checkPyx,LU,decay,checkTransmute,BODIES,DIAMOND,power,checkDiamond,gravity,dispersion,checkGather,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkGather();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=NEWTON_LIB;
