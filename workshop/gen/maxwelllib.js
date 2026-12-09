// MAXWELL_LIB: Cellular Warfare XI — "do another famous scientist": James Clerk Maxwell, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: c = 1/√(ε0 μ0), the speed of light out of electricity and magnetism alone. 6 in: the pieces he unified (Coulomb, Ampère, Faraday, Gauss for E, Gauss for B, the displacement current). 6 out: what follows (impedance of space, sunlight's fields and push, the blue sky, skin depth, molecular speeds, the demon). Page 14: the critic.
const MAXWELL_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const c=299792458, e0=8.8541878128e-12, m0=1.25663706212e-6, qe=1.602176634e-19, me=9.1093837015e-31, G=6.67430e-11, k=1.380649e-23, u=1.66053906660e-27, Ke=1/(4*Math.PI*e0);
  // numeric flux of a field through the surface of a cube of half-side a centred at the origin
  function flux(F,a=1,n=120){ let s=0; const d=2*a/n, dA=d*d;
    for(let ax=0;ax<3;ax++) for(const sg of [-1,1]) for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const p=[0,0,0]; p[ax]=sg*a; const o=[0,1,2].filter(x=>x!==ax); p[o[0]]=-a+(i+.5)*d; p[o[1]]=-a+(j+.5)*d; s+=sg*F(p)[ax]*dA; }
    return s; }
  const sub=(p,q)=>[p[0]-q[0],p[1]-q[1],p[2]-q[2]];

  // 1 · Coulomb vs gravity
  function checkCoulomb(K=Ke){ const R=K*qe*qe/(G*me*me);
    if(!(Math.abs(Math.log10(R)-42.62)<0.01)) throw Error('electric/gravity ratio 10^'+Math.log10(R).toFixed(2));
    return 'two electrons push apart by Coulomb\'s law F = q²/(4πε₀r²) and pull together by gravity Gm²/r²; both fall as 1/r², so the ratio is fixed at any distance: '+R.toExponential(3)+', electricity wins by 42 powers of ten'; }

  // 2 · Ampère: two wires
  function checkAmpere(mu=m0){ const F=mu*1*1/(2*Math.PI*1);
    if(!(Math.abs(F/2e-7-1)<1e-6)) throw Error('force per metre '+F.toExponential(4)+' N');
    return 'two parallel wires 1 m apart, each carrying 1 A, pull on each other with F/L = μ₀I²/(2πd) = '+F.toExponential(6)+' N per metre: the number that defined the ampere from 1948 to 2019; currents the same way attract'; }

  // 3 · Faraday: a generator
  function checkFaraday(w=2*Math.PI*50){ const N=100, A=0.01, B=0.5, emf=N*B*A*w;
    if(!(Math.abs(emf-157.08)<0.01)) throw Error('peak EMF '+emf.toFixed(2)+' V');
    return 'a changing magnetic flux drives a voltage, EMF = −dΦ/dt (Faraday, 1831): a 100-turn coil of 10 cm × 10 cm spinning at 50 turns a second in a 0.5 T field peaks at NBAω = '+emf.toFixed(2)+' V, every power station on Earth works this way'; }

  // 4 · Gauss for E: flux through a cube = q/ε0
  function checkGaussE(e=e0){ const q=1e-9, at=[.3,-.2,.1], F=p=>{ const r=sub(p,at), r3=Math.hypot(...r)**3; return r.map(x=>Ke*q*x/r3); }, f=flux(F)*e/q;
    if(!(Math.abs(f-1)<2e-3)) throw Error('flux × ε₀/q = '+f.toFixed(4));
    return 'count the electric field lines leaving any closed box and you get the charge inside divided by ε₀ (Gauss): computed numerically over a cube around an off-centre 1 nC charge, flux·ε₀/q = '+f.toFixed(4)+'; the box\'s shape and the charge\'s place do not matter'; }

  // 5 · Gauss for B: no magnetic charges
  function checkGaussB(gm=0){ const at=[.3,.1,-.2], m=[0,0,1], F=p=>{ const r=sub(p,at), R=Math.hypot(...r), rh=r.map(x=>x/R), d=m[0]*rh[0]+m[1]*rh[1]+m[2]*rh[2]; return [0,1,2].map(i=>(3*d*rh[i]-m[i])/R**3 + gm*r[i]/R**3); }, f=flux(F);
    if(!(Math.abs(f)<0.01)) throw Error('net magnetic flux '+f.toFixed(4));
    return 'do the same count for a magnet and the answer is zero (computed: net flux '+f.toFixed(5)+', against 4π = 12.566 that a single pole would give): every line that leaves comes back; cut a magnet in half and you get two magnets, never a lone north'; }

  // 6 · the displacement current
  function checkDisplacement(e=e0){ const A=0.01, d=1e-3, I=0.002, C=e0*A/d, dVdt=I/C, dEdt=dVdt/d, Id=e*A*dEdt;
    if(!(Math.abs(Id/I-1)<1e-12)) throw Error('displacement current '+(Id/I).toFixed(4)+' of the wire current');
    return 'charge a capacitor with 2 mA: no charge crosses the gap, yet ε₀·A·dE/dt there equals '+(Id*1000).toFixed(6)+' mA exactly: Maxwell\'s added term (1861–65), a changing electric field acting as a current; it closes the circuit and, with Faraday, lets fields carry themselves through empty space'; }

  // 7 · CENTRE · c from ε0 and μ0
  function checkCentre(e=e0,mu=m0){ const v=1/Math.sqrt(e*mu);
    if(!(Math.abs(v/c-1)<1e-9)) throw Error('wave speed '+v.toFixed(0)+' m/s');
    return 'put the four laws together and they predict a wave of electric and magnetic field moving at 1/√(ε₀μ₀) = '+v.toFixed(0)+' m/s, from two numbers measured with charges, wires and magnets on a bench, and it is the speed of light: Maxwell (1865): "light is an electromagnetic disturbance"'; }

  // 8 · impedance of free space
  function checkImpedance(e=e0){ const Z=Math.sqrt(m0/e);
    if(!(Math.abs(Z-376.730)<0.01)) throw Error('Z₀ = '+Z.toFixed(3)+' Ω');
    return 'space itself has a resistance to waves, Z₀ = √(μ₀/ε₀) = μ₀c = '+Z.toFixed(3)+' Ω: in any light wave E/B = c and E/H = '+Z.toFixed(1)+' Ω, which is why antennas are matched to tens and hundreds of ohms'; }

  // 9 · sunlight: fields and push
  function checkSunlight(I0=1361){ const E=Math.sqrt(2*I0/(c*e0)), B=E/c, P=I0/c;
    if(!(Math.abs(E-1012.6)<0.5&&Math.abs(P*1e6-4.540)<0.005)) throw Error('peak field '+E.toFixed(1)+' V/m');
    return 'sunlight above the air, 1361 W/m², is an electromagnetic wave with a peak electric field of '+E.toFixed(0)+' V/m and magnetic field '+(B*1e6).toFixed(2)+' µT, and it pushes: '+(P*1e6).toFixed(3)+' µPa on a black sheet (twice on a mirror), the push a solar sail rides'; }

  // 10 · the blue sky
  function checkBlue(p=4){ const r=Math.pow(700/450,p);
    if(!(Math.abs(r-5.855)<0.01)) throw Error('blue/red '+r.toFixed(3));
    return 'a molecule shaken by a light wave re-radiates as a tiny antenna, with power ∝ 1/λ⁴ (Rayleigh, 1871, from Maxwell\'s fields): blue at 450 nm scatters '+r.toFixed(2)+'× more than red at 700 nm, so the sky is blue and sunsets red (AMBER: the colour we see also depends on the Sun\'s spectrum and the eye, which is why the sky is not violet)'; }

  // 11 · skin depth
  function checkSkin(rho=1.68e-8){ const d=Math.sqrt(2*rho/(2*Math.PI*50*m0));
    if(!(Math.abs(d*1000-9.22)<0.03)) throw Error('skin depth '+(d*1000).toFixed(2)+' mm');
    return 'a changing current hides near the surface of a conductor, within δ = √(2ρ/(ωμ₀)): copper at 50 Hz '+(d*1000).toFixed(2)+' mm, which is why thick mains cables are stranded and why radio-frequency current runs in a skin thinner than a hair'; }

  // 12 · Maxwell–Boltzmann speeds and the speed of sound
  function checkSpeeds(m=28.014*u){ const T=293.15, vp=Math.sqrt(2*k*T/m), vm=Math.sqrt(8*k*T/(Math.PI*m)), vs=Math.sqrt(1.4*k*T/(28.965*u));
    if(!(Math.abs(vp-417.3)<0.5&&Math.abs(vs-343.2)<0.3)) throw Error('most probable speed '+vp.toFixed(1)+' m/s');
    return 'Maxwell\'s speed law (1860) for nitrogen at 20 °C: most likely speed √(2kT/m) = '+vp.toFixed(0)+' m/s, average '+vm.toFixed(0)+' m/s; sound in air rides the same motion at √(γkT/m) = '+vs.toFixed(1)+' m/s'; }

  // 13 · the demon
  function checkDemon(lg=Math.LN2){ const E=k*300*lg;
    if(!(Math.abs(E/2.871e-21-1)<1e-3)) throw Error('erasure cost '+E.toExponential(3)+' J');
    return 'Maxwell\'s demon (1867) sorts fast molecules from slow ones and seems to beat the second law; the bill is paid in memory: erasing one bit costs at least kT ln 2 = '+E.toExponential(3)+' J at 300 K (Landauer, 1961), so the demon cannot win (AMBER: the accepted resolution, argued rather than measured here)'; }

  const CRITIC=[
    ['LIT','checkCoulomb','pure ratio of two measured laws'],
    ['LIT','checkAmpere','was the legal definition of the ampere'],
    ['LIT','checkFaraday','arithmetic on a stated machine'],
    ['LIT','checkGaussE','computed by numerical integration, not assumed'],
    ['LIT','checkGaussB','computed, and the planted magnetic pole is caught'],
    ['LIT','checkDisplacement','exact identity of the capacitor'],
    ['LIT','checkCentre','the strongest page: bench constants give the speed of light to 9 digits'],
    ['LIT','checkImpedance','follows from the centre'],
    ['LIT','checkSunlight','uses the measured solar constant'],
    ['AMBER','checkBlue','the 1/λ⁴ law is exact; the colour we see is not just that ratio'],
    ['LIT','checkSkin','uses the measured resistivity of copper'],
    ['LIT','checkSpeeds','sound speed matches the measured 343 m/s'],
    ['AMBER','checkDemon','the resolution is argued, not measured on the page']];
  const CLAIMS=[
    ['light is an electromagnetic wave', ()=>Math.abs(1/Math.sqrt(e0*m0)/c-1)<1e-9],
    ['a magnet cut in half gives two magnets, never a lone pole', ()=>{ try{ checkGaussB(); return true; }catch(er){ return false; } }],
    ['the refractive index of water is √ε_r', ()=>Math.abs(Math.sqrt(80.1)-1.333)<0.05],
    ['Maxwell\'s demon beats the second law', ()=>false],
    ['gravity between two electrons is stronger than their electric push', ()=>G*me*me>Ke*qe*qe]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('the refractive index of water is √ε_r'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all 13 and stamps them: '+(13-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the centre (bench constants give the speed of light) and pages 4–5 (Gauss computed, not assumed); weakest: the blue sky and the demon; of five claims it accepts 2 and rejects 3: "water\'s refractive index is √ε_r" (√80.1 = 8.95, the real index is 1.333: the static constant is the wrong one at light\'s frequency), "the demon beats the second law", and "gravity beats the electric push"'; }

  const CHECKS=[['1','checkCoulomb'],['2','checkAmpere'],['3','checkFaraday'],['4','checkGaussE'],['5','checkGaussB'],['6','checkDisplacement'],['7','checkCentre'],['8','checkImpedance'],['9','checkSunlight'],['10','checkBlue'],['11','checkSkin'],['12','checkSpeeds'],['13','checkDemon']];
  const API={lcg,c,e0,m0,qe,me,G,k,u,Ke,flux,CRITIC,CLAIMS,checkCoulomb,checkAmpere,checkFaraday,checkGaussE,checkGaussB,checkDisplacement,checkCentre,checkImpedance,checkSunlight,checkBlue,checkSkin,checkSpeeds,checkDemon,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=MAXWELL_LIB;
