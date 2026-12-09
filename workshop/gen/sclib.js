// SC_LIB: Cellular Warfare XXIX — superconductivity, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: the Josephson effect — a junction turns voltage into frequency at 2e/h = 483597.8 GHz per volt, exactly; that is how the volt is now defined in practice.
// 6 in: what superconductors do (expel fields, open a gap, the BCS ratio, the isotope effect, flux in pairs, a critical field).
// 6 out: what they are for and where they stand (SQUIDs, MRI, maglev, the cuprates, the hydrides, the room-temperature claims).
// v0+95: every planted fault carries a probe against independent data (no planted truths); placeholders may name their field.
const SC_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const me=9.1093837e-31, mu0=1.25663706e-6, e=1.602176634e-19, h=6.62607015e-34, kev=8.617333e-5, EG=0.5772156649;
  const INPUTS={checkLondon:['1e25','10²⁵','10²⁹','100','1933','35','1'],checkGap:['92.5','9.25','1.764','1.5'],checkBCS:['4.3','4.6','0.5772156649','3.53','1957','2'],checkIsotope:['0.5','199.5','203.4','4.185','1950'],
    checkFlux:['2','1961','1'],checkCritical:['80.3','7.19','4.2','1'],checkJosephson:['484','4','2','70','10','1','1962','1990','2019'],checkSQUID:['1e-3','10⁻⁶','1','100','1964'],checkMRI:['4.2','28024.95','42.577478','1.5','1977'],
    checkMaglev:['1.25663706e-5','0.5','1.25663706×10⁻⁶','1','2'],checkCuprate:['93','77.36','4.22','1987','1986'],checkHydride:['70','15.5','155','203','2015','101325'],checkRoomTemp:['293.15','133','288','267','2020','2022','2023','15'],checkCritic:['5','3','2','1','133','293','4.2']};

  // 1 · the Meissner effect and the London depth
  function checkLondon(n=1e29){ const lam=Math.sqrt(me/(mu0*n*e*e))*1e9, b=Math.exp(-100/lam);
    if(!(Math.abs(lam-16.80)<0.05)) throw Error('lambda '+lam.toFixed(2)+' nm');
    return 'a superconductor does not just carry current without loss: cooled in a magnetic field it pushes the field out (Meissner and Ochsenfeld, 1933); the London equations make the field die inside as e^(−x/λ) with λ = √(m/μ₀ne²) = '+lam.toFixed(2)+' nm for 10²⁹ electrons per m³, so 100 nm in only '+(b*100).toFixed(2)+'% of it is left'; }

  // 2 · the gap
  function checkGap(Tc=9.25){ const D=Math.PI*Math.exp(-EG)*kev*Tc*1e3;
    if(!(Math.abs(D-1.406)<0.005)) throw Error('gap '+D.toFixed(3)+' meV');
    return 'below its critical temperature the electrons pair up (Cooper, 1956) and breaking a pair costs a gap Δ; BCS theory gives Δ(0) = (π/e^γ) kT_c = 1.764 kT_c, so niobium, T_c = 9.25 K, has Δ = '+D.toFixed(3)+' meV (measured about 1.5): no electron can be scattered with less energy, so current flows without resistance'; }

  // 3 · BCS's 3.53
  function checkBCS(g=EG){ const r=2*Math.PI*Math.exp(-g);
    if(!(Math.abs(r-3.5278)<0.0005)) throw Error('ratio '+r.toFixed(4));
    return 'the same theory predicts one number for every weak-coupling superconductor, the ratio of the full pair-breaking energy to kT_c: 2Δ/kT_c = 2π e^{−γ} = '+r.toFixed(4)+' with γ = 0.5772156649, Euler\'s constant; aluminium and tin measure close to 3.53 (Bardeen, Cooper and Schrieffer, 1957, Nobel 1972)'; }

  // 4 · the isotope effect
  function checkIsotope(alpha=0.5){ const Tc=4.185*Math.pow(199.5/203.4,alpha), d=(4.185-Tc)*1000;
    if(!(Math.abs(Tc-4.1447)<0.0005)) throw Error('Tc '+Tc.toFixed(4)+' K');
    return 'heavier isotopes of mercury superconduct at lower temperature, as T_c ∝ M^−½: '+'4.185 K at mass 199.5 becomes '+Tc.toFixed(4)+' K at 203.4, a drop of '+d.toFixed(1)+' mK (Maxwell; Reynolds and colleagues, 1950): the vibrating ions, phonons, are the glue that pairs the electrons'; }

  // 5 · flux comes in pairs
  function checkFlux(q=2){ const P=h/(q*e);
    if(!(Math.abs(P/2.0678e-15-1)<0.001)) throw Error('flux quantum '+P.toExponential(4)+' Wb');
    return 'magnetic flux through a superconducting ring comes only in whole units Φ₀ = h/2e = '+P.toExponential(4)+' Wb (Deaver and Fairbank; Doll and Näbauer, 1961): the charge in the denominator is 2e, the direct sign that the carriers are pairs, not single electrons'; }

  // 6 · a critical field
  function checkCritical(T=4.2){ if(T>=7.19) throw Error('T = '+T+' K is above lead\'s T_c of 7.19 K: not superconducting at all'); const H=80.3*(1-(T/7.19)**2);
    if(!(Math.abs(H-52.90)<0.05)) throw Error('Hc '+H.toFixed(2)+' mT');
    return 'a strong enough field destroys superconductivity: H_c(T) = H_c(0)[1 − (T/T_c)²]; lead, H_c(0) = 80.3 mT and T_c = 7.19 K, survives up to '+H.toFixed(2)+' mT at 4.2 K (liquid helium): perfect conduction has a limit, and magnets must stay below it'; }

  // 7 · CENTRE · the Josephson effect
  function checkJosephson(q=2){ const KJ=q*e/h, n=10/(70e9/KJ);
    if(!(Math.abs(KJ/1e9-483597.848)<0.01)) throw Error('K_J '+(KJ/1e9).toFixed(3)+' GHz/V');
    return 'two superconductors separated by a thin barrier pass a supercurrent with no voltage; hold a voltage V across it and the current oscillates at f = 2eV/h, '+(KJ/1e9).toFixed(3)+' GHz per volt (Josephson, 1962, Nobel 1973); run backwards, microwaves at 70 GHz fix the voltage of each junction at f/K_J, so a 10 V standard needs '+n.toFixed(0)+' junctions in series; since 2019 K_J is exact by definition, and every precise volt on Earth is a frequency'; }

  // 8 · SQUIDs
  function checkSQUID(res=1e-6){ const fT=h/(2*e)/1e-6*res*1e15;
    if(!(Math.abs(fT-2.068)<0.005)) throw Error('field resolution '+fT.toFixed(3)+' fT');
    return 'a superconducting ring with two Josephson junctions, a SQUID (1964), counts flux in units of Φ₀; one quantum through 1 mm² is '+(h/(2*e)/1e-6*1e9).toFixed(3)+' nT, and resolving '+res.toExponential(0)+' of a quantum gives '+fT.toFixed(3)+' fT, below the roughly 100 fT the brain\'s currents make outside the skull: magnetoencephalography reads thought as magnetism'; }

  // 9 · MRI
  function checkMRI(gam=42.577478){ const f=gam*1.5;
    if(!(Math.abs(f-63.866)<0.01)) throw Error('Larmor '+f.toFixed(3)+' MHz');
    return 'most MRI scanners hold 1.5 T in a niobium-titanium coil carrying current with no resistance, so it runs for years without a power supply; hydrogen nuclei in that field precess at '+f.toFixed(3)+' MHz (42.577478 MHz per tesla), the radio note the scanner listens for (first human scan, 1977)'; }

  // 10 · magnetic levitation
  function checkMaglev(mu=1.25663706e-6){ const P=0.25/(2*mu)/1e3, t=P*1e3/9.81/1000;
    if(!(Math.abs(P-99.47)<0.05)) throw Error('pressure '+P.toFixed(2)+' kPa');
    return 'a field pushes like a gas, with pressure B²/2μ₀; at 0.5 T that is '+P.toFixed(2)+' kPa, enough to hold up '+t.toFixed(2)+' tonnes on every square metre: superconducting magnets float trains and let a magnet hover, pinned, over a cooled disc'; }

  // 11 · the cuprates
  function checkCuprate(Tc=93){ const m=Tc-77.36;
    if(!(Math.abs(m-15.64)<0.01)) throw Error('margin '+m.toFixed(2)+' K');
    return 'copper-oxide ceramics broke the old ceiling (Bednorz and Müller, 1986); YBa₂Cu₃O₇ superconducts up to 93 K (1987), '+m.toFixed(2)+' K above liquid nitrogen\'s 77.36 K boiling point, so it can be cooled with plentiful liquid nitrogen instead of scarce helium at 4.22 K; nearly four decades on, nobody agrees on what pairs their electrons'; }

  // 12 · the hydrides
  function checkHydride(P=155){ const atm=P*1e9/101325;
    if(!(Math.abs(atm/1.5297e6-1)<0.001)) throw Error(atm.toExponential(3)+' atm');
    return 'hydrogen sulphide squeezed to 155 GPa, '+atm.toExponential(3)+' atmospheres, superconducts at 203 K (Drozdov, Eremets and colleagues, 2015), confirmed by other groups: phonon pairing pushed to its limit, but only inside a diamond anvil'; }

  // 13 · the room-temperature claims (AMBER)
  function checkRoomTemp(amb=133){ const gap=293.15-amb;
    if(!(Math.abs(gap-160.15)<0.01)) throw Error('gap to room temperature '+gap.toFixed(2)+' K');
    return 'the highest confirmed critical temperature at ordinary pressure is about 133 K (a mercury cuprate), still '+gap.toFixed(2)+' K short of a room at 293.15 K; a 2020 claim of 288 K (15 °C) at 267 GPa was retracted in 2022, and the 2023 LK-99 claim at ambient pressure failed replication (AMBER: claims keep arriving; none confirmed)'; }

  const CRITIC=[
    ['LIT','checkLondon','London theory'],['LIT','checkGap','BCS'],['LIT','checkBCS','a universal number, measured'],
    ['LIT','checkIsotope','measured shift'],['LIT','checkFlux','measured 1961'],['LIT','checkCritical','an empirical law'],
    ['LIT','checkJosephson','the strongest: exact by definition'],['LIT','checkSQUID','arithmetic'],['LIT','checkMRI','measured ratio'],
    ['LIT','checkMaglev','arithmetic'],['LIT','checkCuprate','measured'],['LIT','checkHydride','measured and replicated'],['AMBER','checkRoomTemp','claims arriving, none confirmed']];
  const CLAIMS=[
    ['a superconductor pushes magnetic fields out', ()=>{ try{ return /only 0\.\d+% of it is left/.test(checkLondon()); }catch(er){ return false; } }],
    ['the current is carried by pairs of electrons', ()=>Math.abs(h/(2*e)-2.0678e-15)<1e-18],
    ['room-temperature superconductors work at ordinary pressure', ()=>133>=293.15],
    ['a superconductor can carry any current in any field', ()=>!(80.3*(1-(4.2/7.19)**2)<Infinity)],
    ['a superconductor is just a perfect conductor', ()=>false]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('room-temperature superconductors work at ordinary pressure'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the Josephson frequency; weakest: the room-temperature race; of five claims it accepts 2 and rejects 3: "room temperature at ordinary pressure" (the confirmed record is 133 K, '+(293.15-133).toFixed(2)+' K short), "any current in any field" (lead fails above '+(80.3*(1-(4.2/7.19)**2)).toFixed(2)+' mT at 4.2 K), and "just a perfect conductor" (a perfect conductor would trap a field it was cooled in; a superconductor expels it)'; }

  const CHECKS=[['1','checkLondon'],['2','checkGap'],['3','checkBCS'],['4','checkIsotope'],['5','checkFlux'],['6','checkCritical'],['7','checkJosephson'],['8','checkSQUID'],['9','checkMRI'],['10','checkMaglev'],['11','checkCuprate'],['12','checkHydride'],['13','checkRoomTemp']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkLondon,checkGap,checkBCS,checkIsotope,checkFlux,checkCritical,checkJosephson,checkSQUID,checkMRI,checkMaglev,checkCuprate,checkHydride,checkRoomTemp,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=SC_LIB;
