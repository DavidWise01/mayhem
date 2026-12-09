// COSMO_LIB: Cellular Warfare XXV — "next" after the first minutes: the expanding universe, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the age — integrating the Friedmann equation with Planck's matter, radiation and dark energy gives 13.79 billion years.
// 6 in: the expansion (Hubble's law, the critical density, stretched light, matter overtaking radiation, the acceleration today, when it began).
// 6 out: living in it (the horizon, the earliest galaxy, the supernovae, the vacuum's 10^123 problem, the far future, the Hubble tension).
// v0+91: gen_shelf.py with the house-name gate; ensure_server before every shoot; numguard, slugguard, folder gate.
const COSMO_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const Mpc=3.0857e22, Gyr=3.15576e16, c=2.99792458e5, G=6.6743e-11, mp=1.67262192e-27;
  const P=(H0,Om)=>{ const h=H0/100, Og=2.473e-5/(h*h), Or=Og*(1+0.2271*3.046), OL=1-Om-Or; return {H0,Om,Or,OL,Hs:H0*1e3/Mpc,E:a=>Math.sqrt(Or/a**4+Om/a**3+OL)}; };
  const PL=P(67.4,0.315);
  const age=(p,a1)=>{ let s=0; const N=200000; for(let i=0;i<N;i++){ const a=(i+.5)/N*a1; s+=1/(a*p.E(a))*a1/N; } return s/p.Hs/Gyr; };
  const chi=(p,a1)=>{ let s=0; const N=400000; for(let i=0;i<N;i++){ const a=a1+(i+.5)/N*(1-a1); s+=1/(a*a*p.E(a))*(1-a1)/N; } return s*c/p.H0*3.2616e-3; };
  const dL=(z,om,ol)=>{ let s=0; const N=20000; for(let i=0;i<N;i++){ const zz=(i+.5)/N*z; s+=1/Math.sqrt(om*(1+zz)**3+ol)*z/N; } return (1+z)*s; };
  const INPUTS={checkHubble:['67.4','100','500','1929','1'],checkCritical:['0.2','6.74','67.4','3','8','6.7'],checkStretch:['1.432','121.567','14.32','10','1'],
    checkEquality:['2.473×10⁻⁵','0.2271','3.046','0.315','67.4','3402','0.0315'],checkAccel:['0.315','2','0'],checkOnset:['0.5','0.315','2','1'],
    checkAge:['0.023','6.74','73.04','13.5','67.4','0.315','13.797','1','0.0315'],checkHorizon:['13.8','11','1100','1','0.315'],checkEarliest:['1.432','14.32','1','2024'],checkSupernova:['0.05','0.5','1','0','0.315','1998','2011'],
    checkVacuum:['10¹⁹','1.054571817×10⁻³⁴','6.7432'],checkFuture:['67.4','0.5','16','2007','0.315','1','2'],checkTension:['67.4','0.5','73.04','1.04','5','1'],checkCritic:['5','3','2','1','13.8']};

  // 1 · Hubble's law
  function checkHubble(H0=67.4){ const v=H0*100, T=1/(H0*1e3/Mpc)/Gyr;
    if(!(Math.abs(T-14.507)<0.01)) throw Error('Hubble time '+T.toFixed(3)+' Gyr');
    return 'distant galaxies recede at a speed proportional to their distance, v = H₀d; with H₀ = 67.4 km/s per megaparsec a galaxy 100 Mpc away recedes at '+v.toFixed(0)+' km/s; running that backwards at a constant rate, everything was together 1/H₀ = '+T.toFixed(3)+' billion years ago (Hubble\'s own 1929 value, 500, gave 2 billion: younger than the Earth)'; }

  // 2 · the critical density
  function checkCritical(H0=67.4){ const Hs=H0*1e3/Mpc, rc=3*Hs*Hs/(8*Math.PI*G);
    if(!(Math.abs(rc/8.533e-27-1)<0.005)) throw Error('critical density '+rc.toExponential(3));
    return 'the density that would make space exactly flat is ρ_c = 3H₀²/8πG = '+rc.toExponential(3)+' kg/m³, the mass of '+(rc/mp).toFixed(2)+' hydrogen atoms in a cubic metre; space is measured to be flat, so the universe holds just that much, in every form together'; }

  // 3 · stretched light
  function checkStretch(z=14.32){ const nm=121.567*(1+z);
    if(!(Math.abs(nm-1862.4)<0.5)) throw Error('observed '+nm.toFixed(1)+' nm');
    return 'expansion stretches every wavelength by the same factor 1 + z; hydrogen\'s ultraviolet Lyman-α line at 121.567 nm, sent from a galaxy at z = 14.32, arrives at '+nm.toFixed(1)+' nm, deep in the infrared: why the earliest galaxies are found by infrared telescopes'; }

  // 4 · matter overtakes radiation
  function checkEquality(Om=0.315){ const p=P(67.4,Om), z=Om/p.Or-1;
    if(!(Math.abs(z-3419)<10)) throw Error('equality z '+z.toFixed(0));
    return 'radiation thins as 1/a⁴ (fewer photons and each one stretched) but matter only as 1/a³; with Ω_r = '+p.Or.toExponential(3)+' (photons, 2.473×10⁻⁵/h², plus three neutrino families) against Ω_m = 0.315, matter took over at z = '+z.toFixed(0)+' (Planck 3402), about '+(age(p,1/(1+z))*1e6).toFixed(0)+' thousand years in, and only after that could gravity start pulling structure together'; }

  // 5 · speeding up now
  function checkAccel(Om=0.315){ const p=P(67.4,Om), q=Om/2+p.Or-p.OL;
    if(!(Math.abs(q+0.5273)<0.002)) throw Error('q0 '+q.toFixed(4));
    return 'whether the expansion slows or speeds up is set by q₀ = Ω_m/2 + Ω_r − Ω_Λ; with matter 0.315 and dark energy '+p.OL.toFixed(4)+', q₀ = '+q.toFixed(4)+': negative, so it is speeding up'; }

  // 6 · when the speeding-up began
  function checkOnset(Om=0.315){ const p=P(67.4,Om), z=Math.cbrt(2*p.OL/Om)-1, zm=Math.cbrt(p.OL/Om)-1;
    if(!(Math.abs(z-0.632)<0.003)) throw Error('acceleration from z '+z.toFixed(3));
    return 'matter\'s pull thins as (1+z)³ while dark energy stays the same; the expansion turned from slowing to speeding up when Ω_m(1+z)³/2 fell below Ω_Λ, at z = '+z.toFixed(3)+', '+(age(p,1)-age(p,1/(1+z))).toFixed(2)+' billion years ago; dark energy outweighed matter only from z = '+zm.toFixed(3)+', '+(age(p,1)-age(p,1/(1+zm))).toFixed(2)+' billion years ago'; }

  // 7 · CENTRE · the age
  function checkAge(H0=67.4){ const p=P(H0,0.315), t=age(p,1), T=1/p.Hs/Gyr;
    if(!(Math.abs(t-13.791)<0.01)) throw Error('age '+t.toFixed(3)+' Gyr');
    return 'the Friedmann equation H(a) = H₀√(Ω_r a⁻⁴ + Ω_m a⁻³ + Ω_Λ) says how fast the universe grows at every size; adding up dt = da/(aH) from the Big Bang to today gives '+t.toFixed(3)+' billion years (Planck: 13.797), '+(t/T).toFixed(3)+' of the naive 1/H₀: the early slowing by matter and the late speeding by dark energy almost cancel'; }

  // 8 · the horizon
  function checkHorizon(zl=1100){ const p=PL, r=chi(p,1e-9), d=chi(p,1/(1+zl));
    if(!(Math.abs(r-46.12)<0.1&&Math.abs(d-45.23)<0.1)) throw Error('horizon '+r.toFixed(2)+' Gly, last scattering '+d.toFixed(2)+' Gly');
    return 'light has had 13.8 billion years to reach us, but the space it crossed kept stretching; the farthest matter whose light could ever have reached us is now '+r.toFixed(1)+' billion light-years away, and the gas that sent the microwave background (z = 1100) is now '+d.toFixed(1)+' billion light-years away: the observable universe is about '+(2*r).toFixed(0)+' billion light-years across'; }

  // 9 · the earliest galaxy
  function checkEarliest(z=14.32){ const t=age(PL,1/(1+z))*1000;
    if(!(Math.abs(t-285.6)<1)) throw Error(t.toFixed(1)+' Myr');
    return 'JADES-GS-z14-0, at z = 14.32 (found by JWST in 2024), is seen as it was '+t.toFixed(1)+' million years after the Big Bang, '+(t/13791*100).toFixed(2)+'% of the way into cosmic history, already bright with stars'; }

  // 10 · the supernovae
  function checkSupernova(z=0.5){ const dm=5*Math.log10(dL(z,0.315,0.685)/dL(z,1,0));
    if(!(Math.abs(dm-0.388)<0.005)) throw Error('dimming '+dm.toFixed(3)+' mag');
    return 'type Ia supernovae all peak at nearly the same brightness, so how faint they look says how far their light travelled; at z = 0.5 they look '+dm.toFixed(3)+' magnitudes fainter ('+((Math.pow(10,dm/2.5)-1)*100).toFixed(0)+'% dimmer) than in a universe of matter alone: more distance than slowing allows, so the expansion is speeding up (Riess, Schmidt and Perlmutter, 1998; Nobel 2011)'; }

  // 11 · the vacuum's problem
  function checkVacuum(hb=1.054571817e-34){ const p=PL, rL=p.OL*3*p.Hs**2/(8*Math.PI*G)*(c*1e3)**2, pl=Math.pow(c*1e3,7)/(hb*G*G), r=Math.log10(pl/rL);
    if(!(Math.abs(r-122.95)<0.05)) throw Error('log ratio '+r.toFixed(2));
    return 'dark energy amounts to '+rL.toExponential(3)+' J per m³, the energy of about '+(rL/1.602176634e-10).toFixed(1)+' GeV in each cubic metre; the naive guess from quantum fields cut off at the Planck scale, c⁷/(ħG²), is '+pl.toExponential(2)+' J/m³, 10^'+r.toFixed(2)+' times more: the worst mismatch between theory and measurement in physics, still unexplained'; }

  // 12 · the far future
  function checkFuture(Om=0.315){ const p=P(67.4,Om), Hi=67.4*Math.sqrt(p.OL), d=Math.LN2/(p.Hs*Math.sqrt(p.OL))/Gyr;
    if(!(Math.abs(d-12.15)<0.05)) throw Error('doubling '+d.toFixed(2)+' Gyr');
    return 'as matter thins, dark energy alone sets the pace: H falls toward 67.4√Ω_Λ = '+Hi.toFixed(2)+' km/s/Mpc and stays there, so distances double every '+d.toFixed(2)+' billion years, forever; galaxies beyond our local group will slip one by one out of sight'; }

  // 13 · the Hubble tension (AMBER)
  function checkTension(Hl=73.04){ const s=(Hl-67.4)/Math.sqrt(0.5**2+1.04**2), tl=age(P(Hl,0.315),1);
    if(!(Math.abs(s-4.89)<0.02)) throw Error('tension '+s.toFixed(2)+'σ');
    return 'the early universe (the CMB, with this shelf\'s model) gives H₀ = 67.4 ± 0.5; the nearby ladder of Cepheids and supernovae gives 73.04 ± 1.04, '+s.toFixed(2)+' standard deviations apart; with 73.04 the same model would make the universe '+tl.toFixed(2)+' billion years old: either a measurement is off, or the model is missing something (AMBER: unresolved)'; }

  const CRITIC=[
    ['LIT','checkHubble','measured'],['LIT','checkCritical','arithmetic'],['LIT','checkStretch','measured line'],
    ['LIT','checkEquality','measured densities'],['LIT','checkAccel','the deceleration parameter'],['LIT','checkOnset','the same densities'],
    ['LIT','checkAge','the strongest: an integral that lands on 13.79'],['LIT','checkHorizon','an integral'],['LIT','checkEarliest','measured redshift'],
    ['LIT','checkSupernova','measured in 1998'],['LIT','checkVacuum','arithmetic on a naive guess, labelled as such'],['LIT','checkFuture','the model, run forward'],['AMBER','checkTension','unresolved']];
  const CLAIMS=[
    ['the expansion is speeding up', ()=>{ try{ return /q₀ = -0\.\d+: negative/.test(checkAccel()); }catch(er){ return false; } }],
    ['the universe is about 13.8 billion years old', ()=>{ try{ const t=age(PL,1); return t>13.7&&t<13.9; }catch(er){ return false; } }],
    ['the observable universe is 13.8 billion light-years in radius', ()=>Math.abs(chi(PL,1e-9)-13.8)<1],
    ['the expansion has always been speeding up', ()=>{ const z=2, a=1/(1+z), E2=PL.Om/a**3+PL.OL; return (PL.Om/a**3/2-PL.OL)/E2 < 0; }],
    ['the universe is mostly matter', ()=>PL.Om>0.5]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('the observable universe is 13.8 billion light-years in radius'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the age; weakest: the Hubble tension, two good measurements that disagree; of five claims it accepts 2 and rejects 3: "the observable universe is 13.8 billion light-years in radius" (it is '+chi(PL,1e-9).toFixed(1)+', because space stretched while the light travelled), "it has always been speeding up" (before z = '+(Math.cbrt(2*PL.OL/PL.Om)-1).toFixed(3)+' it was slowing), and "the universe is mostly matter" (matter is '+(PL.Om*100).toFixed(1)+'%)'; }

  const CHECKS=[['1','checkHubble'],['2','checkCritical'],['3','checkStretch'],['4','checkEquality'],['5','checkAccel'],['6','checkOnset'],['7','checkAge'],['8','checkHorizon'],['9','checkEarliest'],['10','checkSupernova'],['11','checkVacuum'],['12','checkFuture'],['13','checkTension']];
  const API={lcg,P,PL,age,chi,dL,INPUTS,CRITIC,CLAIMS,checkHubble,checkCritical,checkStretch,checkEquality,checkAccel,checkOnset,checkAge,checkHorizon,checkEarliest,checkSupernova,checkVacuum,checkFuture,checkTension,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=COSMO_LIB;
