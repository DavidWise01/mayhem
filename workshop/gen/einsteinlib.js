// EINSTEIN_LIB: thirteen pages on Einstein's physics, and the fourteenth (the condensate: particles whose only rule is "join the crowd" piling into one state; all thirteen; and the cumulative ledger of every earlier batch).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside. SI constants: exact 2019 values where defined.
const EINSTEIN_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, c=299792458, h=6.62607015e-34, hbar=h/TAU, kB=1.380649e-23, e=1.602176634e-19, NA=6.02214076e23, G=6.67430e-11;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gauss=R=>{ let u=0,v=0; while(!u) u=R(); v=R(); return Math.sqrt(-2*Math.log(u))*Math.cos(TAU*v); };
  // 1 the photoelectric effect (1905)
  function stopping(f,phiEV,intensity=1){ const K=h*f-phiEV*e; return K>0?K/e:null; }
  function checkPhoto(f=stopping){ const phi=2.3, pts=[]; for(let k=0;k<12;k++){ const nu=6e14+k*5e13, V=f(nu,phi); if(V!==null) pts.push([nu,V]); } const n=pts.length, mx=pts.reduce((a,p)=>a+p[0],0)/n, my=pts.reduce((a,p)=>a+p[1],0)/n; let sxy=0,sxx=0; for(const [x,y] of pts){ sxy+=(x-mx)*(y-my); sxx+=(x-mx)**2; } const slope=sxy/sxx, f0=phi*e/h;
    if(Math.abs(slope/(h/e)-1)>1e-9) throw Error('slope '+slope); for(const I of [1,100,1e6]) if(f(f0*.98,phi,I)!==null) throw Error('electrons below threshold at intensity '+I); if(f(f0*1.02,phi,1e-6)===null) throw Error('none above threshold at low intensity');
    return 'light comes in packets of energy hf (1905): an electron leaves the metal with at most hf − φ, so the stopping voltage rises with frequency at exactly h/e = '+(h/e*1e15).toFixed(6)+' × 10⁻¹⁵ V·s (the line on this page, as Millikan measured in 1916); below the threshold f₀ = φ/h = '+(f0/1e12).toFixed(0)+' THz (φ = 2.3 eV) no electron leaves however bright the light, and above it even the faintest light frees some'; }
  // 2 Brownian motion (1905)
  function walk(N,T,R,persist=0){ let s2=0, k4=0; const X=new Float64Array(N), V=new Float64Array(N); for(let t=0;t<T;t++) for(let i=0;i<N;i++){ V[i]=persist*V[i]+(persist?Math.sqrt(1-persist*persist):1)*gauss(R); X[i]+=V[i]; } for(let i=0;i<N;i++){ s2+=X[i]*X[i]; k4+=X[i]**4; } s2/=N; return {msd:s2,kurt:k4/N/(s2*s2)}; }
  function checkBrownian(f=walk){ const R=lcg(2), a=f(4000,100,R), b=f(4000,400,R); if(Math.abs(a.msd/100-1)>.05||Math.abs(b.msd/400-1)>.05) throw Error('⟨x²⟩ not ∝ t: '+a.msd+', '+b.msd); if(Math.abs(b.kurt-3)>.25) throw Error('not Gaussian: kurtosis '+b.kurt);
    const p=f(2000,100,lcg(3),.95); if(p.msd/100<5) throw Error('control: persistent walk should spread faster');
    const D=kB*293/(6*PI*1e-3*.5e-6); return 'Einstein’s 1905 Brownian motion: a grain kicked at random by molecules wanders so that its mean square distance grows in proportion to time, ⟨x²⟩ = 2Dt (measured: '+(a.msd/100).toFixed(3)+' and '+(b.msd/400).toFixed(3)+' of the prediction at two times, bell-shaped, kurtosis '+b.kurt.toFixed(2)+'); a walker that keeps its direction (control) spreads '+(p.msd/100).toFixed(0)+'× faster; for a 1 µm sphere in water at 20 °C, D = kT/6πηa = '+(D*1e13).toFixed(2)+' × 10⁻¹³ m²/s, about 0.9 µm per second: Perrin measured it and weighed the atom'; }
  // 3 time dilation: muons
  function muons(N,R,dilate=true){ const tau=2.1969811e-6, v=.9995*c, d=15000, t=d/v, g=1/Math.sqrt(1-.9995**2), T=dilate?t/g:t; let s=0; for(let i=0;i<N;i++) if(-tau*Math.log(1-R())>T) s++; return {frac:s/N,want:Math.exp(-T/tau),g}; }
  function checkMuons(f=muons){ const a=f(200000,lcg(3)), b=f(200000,lcg(4),false); if(Math.abs(a.frac-a.want)>.006) throw Error('survival '+a.frac+' vs '+a.want); if(Math.abs(a.want-.4859)>.002) throw Error('expected '+a.want); if(b.frac>1e-4) throw Error('control: undilated muons survive');
    return 'muons made 15 km up, falling at 0.9995c, live 2.2 µs at rest and should almost all decay in the 50 µs trip (expected survivors e^−22.8 ≈ 10⁻¹⁰, and none of 200,000 simulated without relativity); with their clocks slowed by γ = '+a.g.toFixed(2)+', '+(a.frac*100).toFixed(1)+'% reach the ground (expected '+(a.want*100).toFixed(1)+'%), as cosmic-ray detectors find'; }
  // 4 velocity addition
  const addV=(u,v)=>(u+v)/(1+u*v);
  function checkVelocity(f=addV){ const R=lcg(4); let worst=0; for(let i=0;i<20000;i++){ const u=2*R()-1, v=2*R()-1, w=f(u,v); if(!(Math.abs(w)<1)) throw Error('faster than light: '+w); worst=Math.max(worst,Math.abs(Math.atanh(w)-Math.atanh(u)-Math.atanh(v))); }
    const B=x=>[[1/Math.sqrt(1-x*x),x/Math.sqrt(1-x*x)],[x/Math.sqrt(1-x*x),1/Math.sqrt(1-x*x)]], m=(A,C)=>[[A[0][0]*C[0][0]+A[0][1]*C[1][0],A[0][0]*C[0][1]+A[0][1]*C[1][1]],[A[1][0]*C[0][0]+A[1][1]*C[1][0],A[1][0]*C[0][1]+A[1][1]*C[1][1]]], P=m(B(.6),B(.7)), W=B(f(.6,.7));
    if(Math.abs(P[0][1]-W[0][1])>1e-12) throw Error('boosts do not compose');
    return 'add speeds relativistically, w = (u + v)/(1 + uv/c²), and you never pass light: 20,000 random pairs, all below c, and their rapidities (atanh of speed) simply add, to '+worst.toExponential(0)+'; two boosts of 0.6c and 0.7c make one boost of '+f(.6,.7).toFixed(4)+'c, not 1.3c'; }
  // 5 E = mc²
  const U_MEV=931.49410242, mH=1.00782503207, mn=1.00866491595, mHe=4.00260325413;
  function checkEmc2(m=(a,b)=>a-b){ const bind=m(2*mH+2*mn,mHe)*U_MEV, sun=m(4*mH,mHe)*U_MEV, J=1e-3*c*c; if(Math.abs(bind-28.2957)>1e-3) throw Error('He-4 binding '+bind); if(Math.abs(sun-26.7315)>1e-3) throw Error('4H → He '+sun);
    return 'E = mc²: a helium-4 nucleus weighs less than its two protons and two neutrons by 0.0304 u, and that missing mass is its binding energy, '+bind.toFixed(3)+' MeV; four hydrogen atoms fusing to helium (the sun’s fuel) give up '+sun.toFixed(3)+' MeV, 0.7% of their mass; and one gram turned wholly to energy is '+(J/1e13).toFixed(4)+' × 10¹³ J, about 21 kilotons'; }
  // 6 the interval and the twins
  function checkInterval(){ const R=lcg(6); let worst=0; for(let i=0;i<5000;i++){ const t=10*(R()-.5), x=10*(R()-.5), v=1.98*R()-.99, g=1/Math.sqrt(1-v*v), t2=g*(t-v*x), x2=g*(x-v*t); worst=Math.max(worst,Math.abs((t2*t2-x2*x2)-(t*t-x*x))/(1+Math.abs(t*t-x*x))); } if(worst>1e-11) throw Error('interval changed by '+worst);
    let tau=0; const dt=1e-4; for(let t=0;t<20;t+=dt){ const v=.8; tau+=Math.sqrt(1-v*v)*dt; } if(Math.abs(tau-12)>1e-3) throw Error('traveller ages '+tau);
    return 'every observer disagrees about time and distance but agrees on the interval t² − x²: 5,000 random events under random boosts keep it to '+worst.toExponential(0)+'; and the twin who flies out and back at 0.8c for 20 years of the stay-at-home’s time ages only '+tau.toFixed(3)+' years, the proper time along the path'; }
  // 7 Mercury's perihelion
  function precess(beta,ecc=.2){ let u=1+ecc, du=0, phi=0; const dp=1e-4; const acc=u=>1+3*beta*u*u-u; let prevdu=0, peri=[]; for(let k=0;k<2.4e5;k++){ const k1=acc(u), u1=u+du*dp/2, d1=du+k1*dp/2, k2=acc(u1), u2=u+d1*dp/2, d2=du+k2*dp/2, k3=acc(u2), u3=u+d2*dp, d3=du+k3*dp, k4=acc(u3); u+=dp/6*(du+2*d1+2*d2+d3); du+=dp/6*(k1+2*k2+2*k3+k4); phi+=dp; if(prevdu>0&&du<=0) peri.push(phi-dp*du/(du-prevdu)); prevdu=du; } return (peri[2]-peri[1])-TAU; }
  function checkMercury(f=precess){ const b=1e-4, num=f(b), want=6*PI*b; if(!(Math.abs(num/want-1)<.01)) throw Error('numerical precession '+num+' vs '+want);
    const GM=1.32712440018e20, a=57.909e9, ec=.20563, P=87.9691, dphi=6*PI*GM/(c*c*a*(1-ec*ec)), arc=dphi*(36525/P)*180/PI*3600; if(Math.abs(arc-42.98)>.05) throw Error('arcsec per century '+arc);
    return 'general relativity adds a small 1/r³ pull to Newton’s gravity, so orbits don’t quite close: integrating the orbit equation u″ + u = 1 + 3βu² gives a turn of '+num.toExponential(4)+' per orbit, matching 6πβ; for Mercury that is '+arc.toFixed(2)+'″ per century, the anomaly astronomers had measured since 1859 and Einstein explained in November 1915'; }
  // 8 the bending of light
  function deflect(m){ let u=0, du=1, phi=0; const dp=2e-5; const acc=u=>3*m*u*u-u; while(true){ const k1=acc(u), u1=u+du*dp/2, d1=du+k1*dp/2, k2=acc(u1), u2=u+d1*dp/2, d2=du+k2*dp/2, k3=acc(u2), u3=u+d2*dp, d3=du+k3*dp, k4=acc(u3); const nu=u+dp/6*(du+2*d1+2*d2+d3), ndu=du+dp/6*(k1+2*k2+2*k3+k4); phi+=dp; if(nu<0){ return phi-dp*nu/(nu-u)-PI; } u=nu; du=ndu; if(phi>7) return NaN; } }
  function checkLight(f=deflect){ const m=1e-4, d=f(m), want=4*m; if(Math.abs(d/want-1)>.01) throw Error('deflection '+d+' vs '+want); const sun=4*1.32712440018e20/(c*c*6.957e8)*180/PI*3600;
    return 'a ray of light grazing a mass bends: tracing it through the Schwarzschild orbit equation gives '+d.toExponential(4)+' radians for GM/c²b = 10⁻⁴, matching 4GM/c²b (twice the Newtonian value); for starlight grazing the sun that is '+sun.toFixed(3)+'″, what Eddington’s 1919 eclipse expedition set out to see'; }
  // 9 GPS clocks
  function checkGPS(GM=3.986004418e14){ const RE=6.371e6, r=26561.75e3, v=Math.sqrt(GM/r), day=86400e6, gr=GM*(1/RE-1/r)/(c*c)*day, sr=-v*v/(2*c*c)*day, net=gr+sr;
    if(!(Math.abs(gr-45.7)<.2&&Math.abs(sr+7.2)<.1&&Math.abs(net-38.5)<.3)) throw Error('GR '+gr+' SR '+sr);
    return 'GPS satellite clocks run fast by '+gr.toFixed(1)+' µs a day because gravity is weaker up there (general relativity) and slow by '+(-sr).toFixed(1)+' µs because they move at '+(v/1000).toFixed(2)+' km/s (special relativity): net '+net.toFixed(1)+' µs a day, which uncorrected would put positions off by about '+(net*1e-6*c/1000).toFixed(0)+' km a day; the satellites’ clocks are set slow before launch to cancel it'; }
  // 10 the Einstein solid (1907)
  const einsteinC=x=>x*x*Math.exp(x)/(Math.exp(x)-1)**2;
  function checkSolid(f=einsteinC){ for(const x of [.2,1,3,8]){ let Z=0,E=0,E2=0; for(let n=0;n<2000;n++){ const w=Math.exp(-x*n); Z+=w; E+=n*x*w; E2+=(n*x)**2*w; } const varE=E2/Z-(E/Z)**2; if(Math.abs(varE-f(x))>1e-9) throw Error('heat capacity at x = '+x); }
    if(!(f(.2)>.996)) throw Error('Dulong–Petit'); if(!(f(10)<.005)) throw Error('freeze-out'); const dia=f(1320/300);
    return 'Einstein’s 1907 quantum solid: atoms vibrate only in whole quanta, so the heat capacity per atom is 3k·x²eˣ/(eˣ − 1)², x = θ/T (matched to the direct sum over levels at four temperatures); hot, it gives the classical 3k (Dulong–Petit, '+f(.2).toFixed(4)+' at T = 5θ); cold, it freezes out; diamond (θ ≈ 1,320 K) at room temperature has only '+(dia*100).toFixed(0)+'% of the classical value, the puzzle the theory solved'; }
  // 11 stimulated emission: A and B (1916)
  function planck(nu,T){ return 8*PI*h*nu**3/c**3/(Math.exp(h*nu/(kB*T))-1); }
  function fromAB(nu,T,stim=true){ const A_B=8*PI*h*nu**3/c**3, ratio=Math.exp(-h*nu/(kB*T)); return stim?A_B/(1/ratio-1):A_B*ratio; } // N2/N1 = e^{-hν/kT}; balance B N1 ρ = A N2 + B N2 ρ
  function checkAB(f=fromAB){ const R=lcg(11); let worst=0; for(let i=0;i<500;i++){ const nu=Math.pow(10,11+4*R()), x=Math.pow(10,-3+4.7*R()), T=h*nu/(kB*x); worst=Math.max(worst,Math.abs(f(nu,T)/planck(nu,T)-1)); } if(!(worst<1e-9)) throw Error('not Planck: '+worst);
    const w=fromAB(1e11,3000,false)/planck(1e11,3000); if(!(w<.1)) throw Error('control: no stimulated emission still fits');
    return 'atoms absorb, emit on their own (A), and are pushed to emit by light already there (B, stimulated emission, 1916); balancing the three in equilibrium reproduces Planck’s law exactly (500 random frequencies and temperatures, to '+worst.toExponential(0)+'); leave out stimulated emission and you get Wien’s law, wrong by a factor '+(1/w).toFixed(0)+' at 100 GHz and 3,000 K; that extra term is the L-A-S-E in laser'; }
  // 12 gravitational waves: the Hulse–Taylor pulsar
  function pdot(Pb,ecc,m1,m2){ const Tsun=4.925490947e-6, fe=(1+73/24*ecc*ecc+37/96*ecc**4)/Math.pow(1-ecc*ecc,3.5); return -192*PI/5*Math.pow(TAU*Tsun/Pb,5/3)*fe*m1*m2*Math.pow(m1+m2,-1/3); }
  function checkGW(f=pdot){ const v=f(.322997448918*86400,.6171334,1.4398,1.3886); if(Math.abs(v/(-2.402e-12)-1)>.003) throw Error('Ṗ '+v); const circ=f(.322997448918*86400,0,1.4398,1.3886);
    return 'two neutron stars orbiting every 7.75 hours (the Hulse–Taylor pulsar, found 1974) lose energy to gravitational waves; Einstein’s quadrupole formula (Peters–Mathews) predicts the orbit shrinks so its period changes by '+(v*1e12).toFixed(3)+' × 10⁻¹² seconds per second, against 2.398 ± 0.004 observed; the eccentric orbit matters: a circular one would lose '+(v/circ).toFixed(1)+'× less; Nobel 1993, and waves themselves heard by LIGO in 2015'; }
  // 13 EPR and Bell (CHSH)
  function chshQM(N,R){ const ang=[[0,PI/4],[0,3*PI/4],[PI/2,PI/4],[PI/2,3*PI/4]], S=[1,-1,1,1]; let tot=0; ang.forEach(([a,b],k)=>{ const E=-Math.cos(a-b), p=(1+E)/2; let s=0; for(let i=0;i<N;i++) s+=(R()<p?1:-1); tot+=S[k]*s/N; }); return Math.abs(tot); }
  function lhvMax(){ let best=0; for(let m=0;m<16;m++){ const A=[m&1?1:-1,m&2?1:-1], B=[m&4?1:-1,m&8?1:-1]; const s=Math.abs(A[0]*B[0]-A[0]*B[1]+A[1]*B[0]+A[1]*B[1]); best=Math.max(best,s); } return best; }
  function checkBell(f=chshQM){ const s=f(100000,lcg(13)), l=lhvMax(); if(Math.abs(s-2*Math.SQRT2)>.03) throw Error('QM S = '+s); if(l!==2) throw Error('LHV max '+l); if(!(s>2.6)) throw Error('no violation');
    return 'Einstein, Podolsky and Rosen (1935) argued quantum mechanics must be incomplete; Bell (1964) showed any local “hidden instructions” obey S ≤ 2 in the CHSH test: all 16 deterministic strategies max out at exactly '+l+'; entangled pairs, sampled here 400,000 times with the quantum rule, give S = '+s.toFixed(3)+' (theory 2√2 = 2.828), the violation Aspect (1982) and the 2022 Nobel experiments measured'; }
  // 14 Bose–Einstein condensation, as agents
  function condense({N=600,T=4,steps=1.5e6,R,boson=true,K=40}){ const key=(a,b,d)=>(a*K+b)*K+d, n=new Map(), P=[]; let acc=0, cnt=0; for(let i=0;i<N;i++){ const s=[(R()*6)|0,(R()*6)|0,(R()*6)|0]; P.push(s); const k=key(...s); n.set(k,(n.get(k)||0)+1); }
    for(let st=0;st<steps;st++){ const i=(R()*N)|0, s=P[i], ax=(R()*3)|0, d=R()<.5?-1:1, t=s.slice(); t[ax]+=d; if(t[ax]<0||t[ax]>=K) continue; const ks=key(...s), kt=key(...t), ns=n.get(ks), nt=n.get(kt)||0;
      let A=Math.exp(-d/T); if(boson) A*=(nt+1)/ns; if(A>=1||R()<A){ n.set(ks,ns-1); n.set(kt,nt+1); P[i]=t; } if(st>steps/2&&st%N===0){ acc+=(n.get(key(0,0,0))||0); cnt++; } }
    return acc/cnt/N; }
  function checkCondensate(f=condense){ const a=f({R:lcg(14)}), b=f({R:lcg(14),boson:false}), hot=f({R:lcg(15),T:12}), cls=Math.pow(1-Math.exp(-1/4),3);
    if(!(a>.4)) throw Error('bosons did not condense: '+a); if(!(Math.abs(b-cls)<.004)) throw Error('classical ground fraction '+b+' vs '+cls); if(!(hot<.1)) throw Error('condensed above Tc: '+hot);
    const Tc=Math.cbrt(600/1.2020569); return 'the condensate: 600 particles in a bowl-shaped trap hop between energy levels, and the only difference between the two kinds is one rule: a boson is more likely to jump into a state the more particles are already there (the (n + 1) factor Einstein found in 1924); at a temperature below T_c ≈ '+Tc.toFixed(1)+' quanta, '+(a*100).toFixed(0)+'% of the bosons pile into the single lowest state, while ordinary particles under the same moves leave '+(b*100).toFixed(2)+'% there on average (the Boltzmann share is '+(cls*100).toFixed(2)+'%), and bosons above T_c don’t pile up ('+(hot*100).toFixed(1)+'%): Bose–Einstein condensation, first made in a lab in 1995'; }
  const CHECKS=[['1','checkPhoto'],['2','checkBrownian'],['3','checkMuons'],['4','checkVelocity'],['5','checkEmc2'],['6','checkInterval'],['7','checkMercury'],['8','checkLight'],['9','checkGPS'],['10','checkSolid'],['11','checkAB'],['12','checkGW'],['13','checkBell']];
  const API={PI,TAU,c,h,hbar,kB,e,NA,G,lcg,gauss,stopping,checkPhoto,walk,checkBrownian,muons,checkMuons,addV,checkVelocity,checkEmc2,checkInterval,precess,checkMercury,deflect,checkLight,checkGPS,einsteinC,checkSolid,planck,fromAB,checkAB,pdot,checkGW,chshQM,lhvMax,checkBell,condense,checkCondensate,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const bec=checkCondensate();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+bec+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=EINSTEIN_LIB;
