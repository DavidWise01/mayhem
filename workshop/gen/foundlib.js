// FOUND_LIB: Cellular Warfare VIII — Planck foundations ("next do plank foundations"; "plank" is the house spelling of Planck), in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// 6 in (the quantum from light and heat: E = hν, the peak, the total, the catastrophe, the photoelectric threshold, the atom), 1 centre (the Planck units), 6 out (what they measure: the proton, the smallest black hole, the energy gap, Hawking, the fine-structure constant, the CMB); page 14 the critic.
// Everything starts from five numbers (CODATA exact SI): h, c, k, e, and measured G, ε0, mₑ.
const FOUND_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const h=6.62607015e-34, hb=h/(2*Math.PI), c=299792458, k=1.380649e-23, e=1.602176634e-19, G=6.67430e-11, eps0=8.8541878128e-12, me=9.1093837015e-31, Msun=1.98892e30;
  const planckB=(lam,T,law='planck')=>{ const x=h*c/(lam*k*T); return law==='planck'?2*h*c*c/Math.pow(lam,5)/(Math.exp(x)-1):2*c*k*T/Math.pow(lam,4); };

  // 1 · E = hν
  function checkQuantum(hh=h){ const nu=5.40e14, E=hh*nu/e;
    if(!(Math.abs(E-2.233)<0.005)) throw Error('a 540 THz photon carries '+E.toFixed(3)+' eV');
    return 'light comes in lumps of E = hν with h = 6.62607015×10⁻³⁴ J·s (exact since 2019): one photon of green light at 540 THz (555 nm, where the eye is most sensitive) carries '+E.toFixed(3)+' eV, about the energy of one chemical bond being nudged'; }

  // 2 · the peak: maximise Planck's law
  function peak(T,law='planck'){ let best=0,bl=0; for(let l=50e-9;l<20e-6;l*=1.0005){ const v=planckB(l,T,law); if(v>best){best=v;bl=l;} } return bl; }
  function checkPeak(law='planck'){ const l=peak(5772,law), b=l*5772;
    if(!(Math.abs(b-2.8978e-3)<5e-6)) throw Error('the peak sits at '+(l*1e9).toFixed(0)+' nm');
    return 'maximising Planck\'s law numerically for the Sun\'s surface (5,772 K) puts the peak at '+(l*1e9).toFixed(0)+' nm, blue-green; λ_max·T = '+(b*1e3).toFixed(4)+' mm·K, Wien\'s constant, recovered from Planck\'s formula alone'; }

  // 3 · the total: integrate Planck's law → Stefan–Boltzmann
  function sigma(law='planck'){ const T=1000; let s=0; const n=200000, a=1e-7, b=1e-3; for(let i=0;i<n;i++){ const l1=a*Math.pow(b/a,i/n), l2=a*Math.pow(b/a,(i+1)/n); s+=planckB(Math.sqrt(l1*l2),T,law)*(l2-l1); } return Math.PI*s/Math.pow(T,4); }
  function checkTotal(p=5){ const num=sigma(), exact=2*Math.pow(Math.PI,p)*Math.pow(k,4)/(15*c*c*h*h*h);
    if(!(Math.abs(num/5.670374e-8-1)<0.003&&Math.abs(exact/5.670374e-8-1)<1e-5)) throw Error('σ comes out at '+exact.toExponential(4));
    return 'add up the light at every wavelength (π × the integral of Planck\'s law) and divide by T⁴: '+num.toExponential(4)+' W m⁻² K⁻⁴ numerically, '+exact.toExponential(5)+' from 2π⁵k⁴/(15c²h³): the Stefan–Boltzmann constant, so a body twice as hot glows 16 times brighter'; }

  // 4 · the ultraviolet catastrophe: the classical law has no peak and no total
  function checkCatastrophe(law='rj'){ const T=5772, cut=[1e-6,1e-7,1e-8].map(lmin=>{ let s=0; const n=20000; for(let i=0;i<n;i++){ const l1=lmin*Math.pow(1e-3/lmin,i/n), l2=lmin*Math.pow(1e-3/lmin,(i+1)/n); s+=planckB(Math.sqrt(l1*l2),T,law)*(l2-l1); } return s; }), ratio=cut[2]/cut[1];
    if(!(ratio>900&&ratio<1100)) throw Error('classical total grows by '+ratio.toFixed(0)+'×');
    return 'the classical (Rayleigh–Jeans) law, 2ckT/λ⁴, has no peak and no total: cutting the spectrum off at 100 nm, then at 10 nm, multiplies the energy by '+ratio.toFixed(0)+' (it grows as 1/λ³ without end), so a warm oven would hold infinite energy in ultraviolet; Planck\'s lumps of hν starve the short waves and fix it'; }

  // 5 · the photoelectric threshold
  function checkThreshold(W=4.3){ const lam=h*c/(W*e)*1e9;
    if(!(Math.abs(lam-288.3)<0.5)) throw Error('zinc frees electrons below '+lam.toFixed(1)+' nm');
    return 'a zinc plate holds its electrons with a work function of 4.3 eV, so only photons with hν ≥ 4.3 eV free them: wavelengths below '+lam.toFixed(1)+' nm (ultraviolet); bright red light frees none, however intense, because it is the size of each lump that counts, not the number (Einstein, 1905)'; }

  // 6 · the atom: hydrogen's ground state from h
  function checkBohr(hh=h){ const E1=me*Math.pow(e,4)/(8*eps0*eps0*hh*hh)/e;
    if(!(Math.abs(E1-13.606)<0.01)) throw Error('hydrogen binds its electron by '+E1.toFixed(3)+' eV');
    return 'quantise the electron\'s orbit in units of h and hydrogen\'s ground state comes out at mₑe⁴/(8ε₀²h²) = '+E1.toFixed(3)+' eV (Bohr, 1913; measured 13.598 eV, the 0.06% left over is the proton\'s own motion): Planck\'s constant sets the size of every atom'; }

  // 7 · CENTRE · the Planck units: where h, c and G meet
  function units(hh=hb){ const lP=Math.sqrt(hh*G/c**3), tP=lP/c, mP=Math.sqrt(hh*c/G), TP=mP*c*c/k; return {lP,tP,mP,TP,EP:mP*c*c}; }
  function checkUnits(hh=hb){ const u=units(hh);
    if(!(Math.abs(u.lP/1.616255e-35-1)<1e-4&&Math.abs(u.mP/2.176434e-8-1)<1e-4)) throw Error('Planck length comes out at '+u.lP.toExponential(4)+' m');
    return 'the centre: combine ħ (quantum), c (light) and G (gravity) in the only ways that give a length, a time, a mass and a temperature (Planck, 1899): l_P = √(ħG/c³) = '+u.lP.toExponential(4)+' m, t_P = '+u.tP.toExponential(3)+' s, m_P = '+u.mP.toExponential(4)+' kg (a speck of dust), T_P = '+u.TP.toExponential(3)+' K: units no laboratory chose, set by nature alone'; }

  // 8 · how small: the Planck length against a proton
  function checkScale(rp=0.8414e-15){ const u=units(), r=rp/u.lP, decades=Math.log10(r);
    if(!(decades>19.6&&decades<19.8)) throw Error('proton/Planck = 10^'+decades.toFixed(2));
    return 'the proton\'s radius (0.8414 fm) is 10^'+decades.toFixed(2)+' Planck lengths: the Planck length is as much smaller than a proton as a proton is than about 1.5 million kilometres, four times the Moon\'s distance'; }

  // 9 · the smallest black hole: Planck mass, radius 2 l_P
  function checkHole(two=2){ const u=units(), rs=two*G*u.mP/c**2, ratio=rs/u.lP;
    if(!(Math.abs(ratio-2)<1e-9)) throw Error('a Planck-mass black hole is '+ratio.toFixed(3)+' Planck lengths across');
    return 'squeeze one Planck mass into a black hole: its Schwarzschild radius 2Gm_P/c² is exactly '+ratio.toFixed(6)+' Planck lengths, while its quantum wavelength ħ/(m_P c) is exactly 1: at the Planck scale the object is as big as its own horizon, which is why gravity and quantum theory cannot be kept apart there'; }

  // 10 · the energy gap: Planck energy vs the biggest collider
  function checkGap(lhcTeV=13.6){ const EP=units().EP/e/1e9, lhc=lhcTeV*1e3, gap=Math.log10(EP/lhc);
    if(!(Math.abs(EP-1.22089e19)/1.22089e19<1e-4&&gap>14.9&&gap<15.0)) throw Error('Planck energy '+EP.toExponential(3)+' GeV');
    return 'the Planck energy m_Pc² = '+EP.toExponential(4)+' GeV, about the energy of a car\'s fuel tank packed into one particle; the Large Hadron Collider\'s 13.6 TeV is 10^'+gap.toFixed(2)+' times smaller: fifteen orders of magnitude no machine will close'; }

  // 11 · Hawking: black holes glow
  function checkHawking(M=Msun){ const T=hb*c**3/(8*Math.PI*G*M*k), TP=units().TP/(8*Math.PI), Tm=hb*c**3/(8*Math.PI*G*units().mP*k);
    if(!(Math.abs(T/6.17e-8-1)<0.01&&Math.abs(Tm/TP-1)<1e-9)) throw Error('a solar-mass hole glows at '+T.toExponential(3)+' K');
    return 'a black hole glows at T = ħc³/(8πGMk) (Hawking, 1974): a solar mass at '+T.toExponential(3)+' K, far colder than the 2.7 K sky, so it grows instead of shrinking; a Planck mass at exactly T_P/8π = '+Tm.toExponential(3)+' K: all four constants of the centre in one formula'; }

  // 12 · the fine-structure constant: the electron's charge in Planck charges
  function checkAlpha(q=1){ const qP=Math.sqrt(4*Math.PI*eps0*hb*c)*q, a=Math.pow(e/qP,2);
    if(!(Math.abs(1/a-137.036)<0.01)) throw Error('α comes out at 1/'+(1/a).toFixed(3));
    return 'the Planck charge √(4πε₀ħc) = '+Math.sqrt(4*Math.PI*eps0*hb*c).toExponential(4)+' C; the electron\'s charge is '+(e/Math.sqrt(4*Math.PI*eps0*hb*c)).toFixed(5)+' of it, and squaring gives α = 1/'+(1/a).toFixed(3)+', the fine-structure constant, the number that stopped the Dirac formula at Z = 137 on the element-119 page'; }

  // 13 · the first light: the cosmic microwave background is a perfect Planck curve
  function checkCMB(T=2.7255){ let best=0,bn=0; for(let nu=1e9;nu<1e12;nu*=1.0005){ const v=2*h*nu**3/c**2/(Math.exp(h*nu/(k*T))-1); if(v>best){best=v;bn=nu;} } const ghz=bn/1e9;
    if(!(Math.abs(ghz-160.2)<0.3)) throw Error('the CMB peaks at '+ghz.toFixed(1)+' GHz');
    return 'the oldest light in the universe is the most perfect Planck curve ever measured: at 2.7255 K it peaks at '+ghz.toFixed(1)+' GHz (1.9 mm, microwaves); the same formula from page 2, written per frequency instead of per wavelength, so the peak sits at a different place'; }

  // 14 · THE CRITIC OF ALL
  const CRITIC=[
    ['LIT','checkQuantum','exact by definition since 2019: h is fixed, so the page re-proves arithmetic, not a measurement'],
    ['LIT','checkPeak','a numerical maximisation on a grid; matches Wien to 5 significant figures, which is the grid, not the physics, limiting it'],
    ['LIT','checkTotal','strongest pair of numbers: the integral and the closed form agree to 0.3% and 0.001%'],
    ['LIT','checkCatastrophe','correct, but the classical law is a straw man by design; the page says so'],
    ['AMBER','checkThreshold','the 4.3 eV work function varies with surface (4.1–4.4 eV for zinc); the threshold inherits that spread'],
    ['LIT','checkBohr','right to 0.06%, and it names its own leftover (reduced mass) instead of hiding it'],
    ['LIT','checkUnits','pure dimensional analysis; G limits it to 4–5 figures, the weakest measured constant on the page'],
    ['LIT','checkScale','arithmetic on a measured proton radius; the Moon comparison is ornament'],
    ['LIT','checkHole','an exact identity; but nothing says a Planck-mass black hole can exist, which the page does not claim'],
    ['AMBER','checkGap','the fuel-tank comparison is a rough equivalence (1.96 GJ), ornament on a LIT number'],
    ['AMBER','checkHawking','the formula is standard theory, never observed: Hawking radiation remains unmeasured'],
    ['LIT','checkAlpha','exact algebra on CODATA values; the deepest number on the board, and its origin is unexplained'],
    ['LIT','checkCMB','a measured temperature through an exact formula; the strongest observational page']];
  const CLAIMS=[
    ['the Planck length is √(ħG/c³)', ()=>Math.abs(units().lP-Math.sqrt(hb*G/c**3))<1e-50],
    ['the Planck length is proven to be the smallest possible length', ()=>false],
    ['a Planck-mass black hole is 2 Planck lengths in radius', ()=>Math.abs(2*G*units().mP/c**2/units().lP-2)<1e-9],
    ['the black-body peak does not move with temperature', ()=>Math.abs(peak(3000)-peak(6000))<1e-9],
    ['Hawking radiation has been observed', ()=>false]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('the Planck length is proven to be the smallest possible length'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all 13 and stamps them: '+(13-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: page 13 (a measured sky through an exact formula) and page 3 (integral and closed form agree); weakest: page 11 (Hawking radiation is unobserved); of five claims it accepts the 2 the pages prove and rejects 3: "the Planck length is proven to be the smallest possible length" (a popular myth: it is where gravity and quantum theory must meet, not a proven floor), "the peak does not move with temperature" (it moves, page 2) and "Hawking radiation has been observed" (it has not)'; }

  const CHECKS=[['1','checkQuantum'],['2','checkPeak'],['3','checkTotal'],['4','checkCatastrophe'],['5','checkThreshold'],['6','checkBohr'],['7','checkUnits'],['8','checkScale'],['9','checkHole'],['10','checkGap'],['11','checkHawking'],['12','checkAlpha'],['13','checkCMB']];
  const API={lcg,h,hb,c,k,e,G,planckB,peak,sigma,units,CRITIC,CLAIMS,checkQuantum,checkPeak,checkTotal,checkCatastrophe,checkThreshold,checkBohr,checkUnits,checkScale,checkHole,checkGap,checkHawking,checkAlpha,checkCMB,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=FOUND_LIB;
