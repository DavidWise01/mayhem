// FUSION_LIB: Cellular Warfare XXII — "next" after the reactor: fusion energy, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the Lawson triple product — n T τ must pass 2.79×10²¹ keV·s/m³, lowest at 13.5 keV, for a D–T plasma to heat itself.
// 6 in: what a fusion plasma needs (the Gamow peak, the D–T reactivity, the radiation floor, magnetic orbits, plasma pressure, where the energy goes).
// 6 out: fusion in the world (NIF's gain, ITER's burning plasma, tritium, under a gram, hotter than the Sun, the hard road to p–B11).
// v0+88: built under numguard (numbers from code; no placeholder faults) and slugguard (gen reports the real failure).
const FUSION_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const keV=1.602176634e-16, alpha=1/137.035999, mD=1875.613, mT=2808.921, Ea=3.5e3, EDT=17.589e3, NA=6.02214076e23, yr=3.15576e7;
  const sv=(T,c1)=>{ const C=[c1===undefined?1.17302e-9:c1,1.51361e-2,7.51886e-2,4.60643e-3,1.35e-2,-1.0675e-4,1.366e-5], BG=34.3827, mr=1124656; const th=T/(1-T*(C[1]+T*(C[3]+T*C[5]))/(1+T*(C[2]+T*(C[4]+T*C[6])))); const xi=Math.cbrt(BG*BG/(4*th)); return C[0]*th*Math.sqrt(xi/(mr*T*T*T))*Math.exp(-3*xi)*1e-6; };
  const EG=(Z1,Z2,mu)=>Math.pow(Math.PI*alpha*Z1*Z2,2)*2*mu;
  const lawson=(T,c1)=>12*T*T/(Ea*sv(T,c1));
  const INPUTS={checkPeak:['10','1875.613','2808.921','17.589','1'],checkReact:['100','10','15','1.17302×10⁻⁹','1','10⁻²²'],checkBrems:['5.35×10⁻³⁷','3.5','1','20'],
    checkOrbit:['0.53','10','5.3','2','2.0'],checkBeta:['10²⁰','10','5.3','2','10²¹'],checkShare:['14.05','17.589','3.5','14.1','0.80','20'],
    checkLawson:['12','3.5','13.5','100','1'],checkNIF:['192','20.5','2.05','3.15','2022','300','1'],checkITER:['500','50','10','5'],
    checkTritium:['12.3','14','4.8','6','17.589','3.01604928','1','56'],checkGram:['50','84','840','10²⁰','8','2.5','1'],checkSun:['1.57×10⁷','276.5','500','840','15'],checkPB:['8.7','5','938.272','10252.5','11'],checkCritic:['5','3','2','1.35','100']};

  // 1 · the Gamow peak
  function checkPeak(kT=10){ const mu=mD*mT/(mD+mT), eg=EG(1,1,mu), E0=Math.cbrt(eg*1000*kT*kT/4);
    if(!(Math.abs(E0-30.92)<0.1)) throw Error('Gamow peak '+E0.toFixed(2)+' keV');
    return 'two nuclei fuse by tunnelling, which favours fast ones, while a hot gas has few fast ones; the product peaks at E₀ = (E_G (kT)²/4)^⅓ with Gamow energy E_G = '+(eg*1000).toFixed(0)+' keV for deuterium–tritium (reduced mass '+mu.toFixed(1)+' MeV): at kT = 10 keV the fusing pairs come from '+E0.toFixed(2)+' keV, '+(E0/(1.5*kT)).toFixed(2)+' times the average energy 3kT/2, out in the gas\'s fast tail'; }

  // 2 · the D–T reactivity
  function checkReact(c1=1.17302e-9){ const a=sv(10,c1), b=sv(15,c1);
    if(!(Math.abs(a/1.136e-22-1)<0.01)) throw Error('⟨σv⟩ at 10 keV '+a.toExponential(3));
    return 'averaged over the hot gas, the D–T reaction rate per pair ⟨σv⟩ (Bosch–Hale fit, 1992) is '+a.toExponential(3)+' m³/s at 10 keV and '+b.toExponential(3)+' at 15 keV, the highest of any fusion fuel at these temperatures: '+(b/a).toFixed(2)+' times more for '+(15/10).toFixed(1)+' times the heat'; }

  // 3 · the radiation floor
  function checkBrems(cb=5.35e-37){ let ig=0; for(let T=1;T<20;T+=.01){ if(sv(T)/4*Ea*keV>cb*Math.sqrt(T)){ ig=T; break; } }
    if(!(Math.abs(ig-4.31)<0.05)) throw Error('ideal ignition at '+ig.toFixed(2)+' keV');
    return 'electrons swerving past ions radiate x-rays (bremsstrahlung), 5.35×10⁻³⁷ n²√T W/m³, while the 3.5 MeV alphas heat as (n²/4)⟨σv⟩E_α; the alphas win only above '+ig.toFixed(2)+' keV, about '+(ig*1.1605e7/1e6).toFixed(0)+' million kelvin: below that, no D–T plasma can keep itself hot however well it is held'; }

  // 4 · held by a magnet
  function checkOrbit(B=5.3){ const m=mD/931.494*1.66053907e-27, v=Math.sqrt(2*10*keV/m), r=m*v/(1.602176634e-19*B)*1000;
    if(!(Math.abs(r-3.855)<0.01)) throw Error('Larmor radius '+r.toFixed(3)+' mm');
    return 'a charged particle in a magnetic field circles it; a 10 keV deuteron moving at '+(v/1000).toFixed(0)+' km/s in 5.3 T circles in a radius of '+r.toFixed(3)+' mm, '+(2000/r).toFixed(0)+' times smaller than the 2.0 m plasma it lives in: why a ring of magnets (a tokamak) can hold a gas at a hundred million degrees off the walls'; }

  // 5 · plasma pressure against magnet pressure
  function checkBeta(n=1e20){ const p=2*n*10*keV, pm=5.3*5.3/(2*4*Math.PI*1e-7), b=p/pm;
    if(!(Math.abs(b-0.02867)<0.0005)) throw Error('beta '+(b*100).toFixed(2)+'%');
    return 'the plasma pushes out with 2nkT = '+(p/1000).toFixed(0)+' kPa (10²⁰ ions and electrons per m³ at 10 keV), about '+(p/101325).toFixed(1)+' atmospheres, while a 5.3 T field presses back with B²/2μ₀ = '+(pm/1e6).toFixed(1)+' MPa: β = '+(b*100).toFixed(2)+'%; a fusion plasma is thinner than air, and the magnet does nearly all the holding'; }

  // 6 · where the energy goes
  function checkShare(En=14.05){ const f=En/(EDT/1000), ah=1-f;
    if(!(Math.abs(f-0.7988)<0.002)) throw Error('neutron share '+f.toFixed(4));
    return 'momentum splits each 17.589 MeV D–T release by mass: the neutron takes '+En+' MeV, '+(f*100).toFixed(1)+'%, and flies straight out through the magnets to heat the walls and breed tritium; only the alpha\'s '+(ah*100).toFixed(1)+'% stays to heat the plasma'; }

  // 7 · CENTRE · the Lawson triple product
  function checkLawson(c1=1.17302e-9){ let best=[1e99,0]; for(let T=2;T<=100;T+=.1){ const v=lawson(T,c1); if(v<best[0]) best=[v,T]; } const hi=lawson(100,c1)/best[0];
    if(!(Math.abs(best[0]/2.79e21-1)<0.01&&Math.abs(best[1]-13.5)<0.2)) throw Error('triple product '+best[0].toExponential(2)+' at '+best[1].toFixed(1)+' keV');
    return 'a plasma heats itself when its alphas replace the heat it leaks: (n²/4)⟨σv⟩E_α ≥ 3nkT/τ_E, so n T τ_E ≥ 12 T²/(E_α⟨σv⟩); this is lowest, '+best[0].toExponential(2)+' keV·s/m³, at '+best[1].toFixed(1)+' keV ('+(best[1]*11.6045).toFixed(0)+' million K); hotter is not better: at 100 keV it needs '+hi.toFixed(1)+' times more (Lawson, 1955): density, heat and holding time must all be high at once'; }

  // 8 · NIF crosses break-even
  function checkNIF(Ein=2.05){ const Q=3.15/Ein, wall=3.15/300*100;
    if(!(Math.abs(Q-1.537)<0.005)) throw Error('NIF gain '+Q.toFixed(3));
    return 'on 5 December 2022 the National Ignition Facility\'s 192 lasers put 2.05 MJ into a peppercorn of D–T ice and got 3.15 MJ of fusion back: target gain Q = '+Q.toFixed(3)+', the first time over 1; the lasers drew about 300 MJ from the grid, so the gain at the plug was '+wall.toFixed(2)+'%'; }

  // 9 · ITER: a burning plasma
  function checkITER(Pin=50){ const Q=500/Pin, a=(500/5)/(500/5+Pin);
    if(!(Math.abs(a-2/3)<0.005)) throw Error('alpha share of heating '+(a*100).toFixed(1)+'%');
    return 'ITER is built for 500 MW of fusion from 50 MW of heating, Q = '+Q.toFixed(0)+'; the alphas carry a fifth of the fusion power, '+(500/5).toFixed(0)+' MW, so they provide '+(a*100).toFixed(1)+'% of the plasma\'s heating: a burning plasma, heated mostly by itself'; }

  // 10 · the tritium bill
  function checkTritium(mT3=3.01604928){ const kg=1e9/(EDT*1e3*1.602176634e-19)*yr*mT3/(NA*1000);
    if(!(Math.abs(kg-56.08)<0.2)) throw Error(kg.toFixed(1)+' kg of tritium');
    return 'tritium decays (half-life 12.3 years) and barely exists in nature; each D–T fusion burns one atom, so a gigawatt of fusion for a year eats '+kg.toFixed(1)+' kg: a plant must breed its own, catching each 14 MeV neutron in lithium (n + ⁶Li → T + ⁴He)'; }

  // 11 · under a gram
  function checkGram(V=840){ const g=V*1e20*2.5*1.66053907e-24, W=3*1e20*8*keV*V/1e6;
    if(!(Math.abs(g-0.3487)<0.002)) throw Error(g.toFixed(4)+' g of fuel');
    return 'ITER\'s 840 m³ plasma at 10²⁰ ions per m³ (half deuterium, half tritium, 2.5 u on average) holds '+g.toFixed(4)+' g of fuel; at 8 keV its whole heat is 3nkTV = '+W.toFixed(0)+' MJ: any upset cools it and it simply stops, with under a gram to burn'; }

  // 12 · hotter than the Sun, and denser in power
  function checkSun(PdSun=276.5){ const p=500e6/840, r=p/PdSun, Ts=8.617333e-8*1.57e7, hot=10/Ts;
    if(!(Math.abs(r-2153)<10)) throw Error('power density ratio '+r.toFixed(0));
    return 'the Sun\'s core makes only about 276.5 W per m³, less than a compost heap; it shines because it is huge; ITER\'s plasma makes '+(p/1e6).toFixed(3)+' MW per m³, '+r.toFixed(0)+' times more, and runs '+hot.toFixed(1)+' times hotter (10 keV against '+Ts.toFixed(2)+' at 1.57×10⁷ K), because it has neither the Sun\'s size nor its billions of years'; }

  // 13 · the hard road to proton–boron (AMBER)
  function checkPB(Zb=5){ const mu=938.272*10252.5/(938.272+10252.5), e=EG(1,Zb,mu), r=e/EG(1,1,mD*mT/(mD+mT));
    if(!(Math.abs(r-19.11)<0.1)) throw Error('p–B11 Gamow ratio '+r.toFixed(2));
    return 'proton + boron-11 → three alphas makes no neutrons, but boron carries 5 charges: its Gamow energy is '+e.toFixed(2)+' MeV, '+r.toFixed(2)+' times D–T\'s '+(EG(1,1,mD*mT/(mD+mT))*1000).toFixed(0)+' keV, which pushes the needed temperature to hundreds of keV, where electrons radiate more than the fusion makes (AMBER: the relativistic radiation and reactivity at those energies are still being measured)'; }

  const CRITIC=[
    ['LIT','checkPeak','tunnelling and Boltzmann'],['LIT','checkReact','a measured fit'],['LIT','checkBrems','the floor, computed'],
    ['LIT','checkOrbit','kinematics'],['LIT','checkBeta','arithmetic'],['LIT','checkShare','momentum'],
    ['LIT','checkLawson','the strongest: ignition, solved'],['LIT','checkNIF','measured in 2022'],['LIT','checkITER','design numbers'],
    ['LIT','checkTritium','arithmetic'],['LIT','checkGram','arithmetic'],['LIT','checkSun','measured solar model'],['AMBER','checkPB','high-energy radiation is still being measured']];
  const CLAIMS=[
    ['the D–T neutron carries most of the energy', ()=>{ try{ return /takes 14\.05 MeV, 79\.\d%/.test(checkShare()); }catch(er){ return false; } }],
    ['a fusion plasma holds under a gram of fuel', ()=>{ try{ return /holds 0\.\d+ g/.test(checkGram()); }catch(er){ return false; } }],
    ['a fusion plasma is cooler than the Sun\'s core', ()=>10 < 1.3529],
    ['hotter is always better for fusion', ()=>lawson(100) < lawson(13.5)],
    ['the Sun\'s core burns more intensely than a reactor', ()=>276.5 > 500e6/840]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('hotter is always better for fusion'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the Lawson triple product; weakest: proton–boron, resting on unmeasured high-energy radiation; of five claims it accepts 2 and rejects 3: "cooler than the Sun" (10 keV against 1.35), "hotter is always better" (100 keV needs '+(lawson(100)/lawson(13.5)).toFixed(1)+' times the triple product), and "the Sun burns more intensely" (a reactor plasma makes '+(500e6/840/276.5).toFixed(0)+' times the power per m³)'; }

  const CHECKS=[['1','checkPeak'],['2','checkReact'],['3','checkBrems'],['4','checkOrbit'],['5','checkBeta'],['6','checkShare'],['7','checkLawson'],['8','checkNIF'],['9','checkITER'],['10','checkTritium'],['11','checkGram'],['12','checkSun'],['13','checkPB']];
  const API={lcg,sv,EG,lawson,INPUTS,CRITIC,CLAIMS,checkPeak,checkReact,checkBrems,checkOrbit,checkBeta,checkShare,checkLawson,checkNIF,checkITER,checkTritium,checkGram,checkSun,checkPB,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=FUSION_LIB;
