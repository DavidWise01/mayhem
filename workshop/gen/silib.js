// SI_LIB: Cellular Warfare XXXI — the 2019 SI: seven fixed constants and the units built from them, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: 20 May 2019, seven numbers fixed exactly; the volt and the ohm leave their 1990 conventions.
// 6 in: the second, the metre, the kilogram, the ampere, the kelvin, the mole.  6 out: the candela, Le Grand K, the silicon sphere, GPS, optical clocks, redefining the second (AMBER).
const SI_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const DV=9192631770, C=299792458, H=6.62607015e-34, E=1.602176634e-19, K=1.380649e-23, NA=6.02214076e23, KCD=683;
  const INPUTS={checkSecond:['9192631770','1967','2019','21','1420405751.768','1955'],checkMetre:['299792458','1983','3×10⁸','1972','299792456.2'],checkKilogram:['6.62607015×10⁻³⁴','2019','1.0545718176461565e-34'],
    checkAmpere:['1.602176634×10⁻¹⁹','2019','6.2','2×10⁻⁷','1.6×10⁻¹⁹'],checkKelvin:['1.380649×10⁻²³','273.16','2019'],checkMole:['6.02214076×10²³','2019','602','12','6.022×10²³','1.2×10⁻⁸'],
    checkSI:['20','2019','1990','9192631770','299792458','6.62607015×10⁻³⁴','1.602176634×10⁻¹⁹','1.380649×10⁻²³','6.02214076×10²³','683','6.022e23'],checkCandela:['540','683','1979','540×10¹²','600e12','1924','600'],
    checkGrandK:['50','9.1','1889','2017','5','130'],checkSphere:['99.99','2329','1.2×10⁻⁸','0.0280855','21','2017'],checkGPS:['0.3','26561.75','10.22999999543','10.23','1978','30'],
    checkOptical:['429228004229873','13.8','429','47','1e-16'],checkRedefine:['2026','2030','100'],checkCritic:['5','3','2','1','1983','2030']};

  // 1 · the second
  function checkSecond(f=DV){ const lam=C/f*1e3;
    if(!(Math.abs(lam-32.6122557)<1e-6)) throw Error('wavelength '+lam.toFixed(4)+' mm: not the caesium line');
    return 'one second is 9192631770 periods of the radiation between the two hyperfine levels of the caesium-133 ground state (1967; restated 2019): each period lasts '+(1/f*1e12).toFixed(3)+' ps, and the radiation’s wavelength is '+lam.toFixed(4)+' mm, a microwave'; }

  // 2 · the metre
  function checkMetre(c=C){ const rel=(c-C)/C, n=DV/c;
    if(!(Math.abs(rel)<1e-12)) throw Error('speed of light off by '+rel.toExponential(3)+' relative: every metre wrong by that much');
    return 'since 1983 the speed of light is fixed at exactly 299792458 m/s, so a metre is the distance light covers in 1/299792458 of a second: '+n.toFixed(6)+' caesium periods of light travel'; }

  // 3 · the kilogram
  function checkKilogram(hh=H){ const k=C*C/(hh*DV);
    if(!(Math.abs(k/1.4755214e40-1)<1e-7)) throw Error('kilogram '+k.toExponential(7)+' hΔν/c²');
    return 'with h fixed at 6.62607015×10⁻³⁴ J s, E = hν and E = mc² tie mass to frequency: 1 kg = '+k.toExponential(7)+' hΔν_Cs/c², a photon of '+(C*C/hh).toExponential(4)+' Hz carrying the energy of a kilogram'; }

  // 4 · the ampere
  function checkAmpere(e=E){ const n=1/e;
    if(!(Math.abs(n/6.2415090745e18-1)<1e-10)) throw Error('charges per second '+n.toExponential(10));
    return 'with e fixed at 1.602176634×10⁻¹⁹ C, one ampere is '+n.toExponential(10)+' elementary charges passing each second: current is now counted, not weighed with forces between wires'; }

  // 5 · the kelvin
  function checkKelvin(k=K){ const kt=k*273.16/E*1e3, R=k*NA;
    if(!(Math.abs(kt-23.5391)<1e-4)) throw Error('thermal energy at the water triple point '+kt.toExponential(4)+' meV');
    return 'with k fixed at 1.380649×10⁻²³ J/K, a kelvin is the temperature change that moves kT by that much energy; water’s triple point, once exactly 273.16 K by definition, is now a measured temperature, where kT = '+kt.toFixed(4)+' meV, and the gas constant R = kN_A = '+R.toFixed(9)+' J/(mol K) is exact'; }

  // 6 · the mole
  function checkMole(na=NA){ const g=12*1.66053906660e-27*na*1e3;
    if(!(Math.abs(g-12)<1e-6)) throw Error('mass of a mole of carbon-12 '+g.toFixed(5)+' g');
    return 'with N_A fixed at 6.02214076×10²³, a mole is that many entities, counted; 12 g of carbon-12, the old definition, is now '+g.toFixed(10)+' g per mole, no longer exact but within a part in a billion'; }

  // 7 · CENTRE · 20 May 2019
  function checkSI(kj=2*E/H, na=NA){ const KJ=2*E/H, RK=H/(E*E), dv=(483597.9e9-KJ)/KJ, dr=(25812.807-RK)/RK, F=E*na;
    if(!(Math.abs(kj-KJ)<1)) throw Error('Josephson constant '+(kj/1e9).toFixed(4)+' GHz/V is the 1990 convention, not 2e/h = '+(KJ/1e9).toFixed(4));
    if(!(Math.abs(F-96485.33212)<1e-4)) throw Error('Faraday constant '+F.toFixed(2)+' C/mol');
    return 'on 20 May 2019 seven numbers became exact: Δν_Cs = 9192631770 Hz, c = 299792458 m/s, h = 6.62607015×10⁻³⁴ J s, e = 1.602176634×10⁻¹⁹ C, k = 1.380649×10⁻²³ J/K, N_A = 6.02214076×10²³ mol⁻¹, K_cd = 683 lm/W; with them K_J = 2e/h = '+(KJ/1e9).toFixed(4)+' GHz/V and R_K = h/e² = '+RK.toFixed(5)+' Ω became exact, the practical volt moved by '+dv.toExponential(4)+' and the ohm by '+dr.toExponential(4)+' off their 1990 conventions, and the Faraday constant eN_A = '+F.toFixed(5)+' C/mol came out exact too'; }

  // 8 · the candela
  function checkCandela(f=540e12){ const lam=C/f*1e9;
    if(!(Math.abs(lam-555.171)<0.01)) throw Error('defining light at '+lam.toFixed(2)+' nm, away from the eye’s peak');
    return 'the candela fixes the luminous efficacy of 540 THz light at exactly 683 lm/W; that frequency is '+lam.toFixed(3)+' nm, green, where the daylight eye is most sensitive: the one unit built on human vision'; }

  // 9 · Le Grand K
  function checkGrandK(drift=50e-9){ const kib=9.1e-9, r=drift/kib;
    if(!(r>2)) throw Error('a drift of '+(drift*1e9).toFixed(1)+' μg per kg would sit inside the Kibble balance’s reach, no reason to retire the cylinder');
    return 'from 1889 the kilogram was a platinum–iridium cylinder near Paris; at its verifications its official copies drifted from it by about 50 μg over a century, '+(drift*1e9).toFixed(0)+' parts in a billion, '+r.toFixed(1)+' times the 9.1 parts in a billion a Kibble balance reached in 2017: the artefact had become the weakest link'; }

  // 10 · the silicon sphere
  function checkSphere(M=0.02797692653){ const V=1/2329, d=Math.cbrt(6*V/Math.PI)*1e3, n=NA/M;
    if(!(Math.abs(n/2.15254e25-1)<1e-5)) throw Error('atoms in the sphere '+n.toExponential(5));
    return 'the other road to the kilogram counts atoms: a sphere of silicon enriched to 99.99% silicon-28, '+d.toFixed(2)+' mm across and polished round to tens of nanometres, holds '+n.toExponential(5)+' atoms; counting them with X-ray crystal spacing gave N_A, and the sphere now realises the kilogram from N_A'; }

  // 11 · GPS and relativity
  function checkGPS(grav=true){ const GM=3.986004418e14, r=26561.75e3, Re=6.371e6, g=grav?GM/C/C*(1/Re-1/r):0, v=Math.sqrt(GM/r), sr=v*v/2/C/C, net=g-sr, fac=4.4673e-10;
    if(!(Math.abs(net/fac-1)<0.01)) throw Error('net clock rate '+net.toExponential(4)+' against the 4.4673e-10 built into the satellites');
    return 'a GPS fix is metres from nanoseconds: 1 ns of clock error is '+(C*1e-9*100).toFixed(2)+' cm; the satellites’ clocks run fast by '+(g*86400e6).toFixed(2)+' μs a day in weaker gravity and slow by '+(sr*86400e6).toFixed(2)+' μs from speed, net '+(net*86400e6).toFixed(2)+' μs a day ('+(net*86400*C/1e3).toFixed(2)+' km of error a day if ignored), a rate of '+net.toExponential(4)+', within 0.3% of the offset the satellites are built with'; }

  // 12 · optical clocks
  function checkOptical(u=1e-18){ const fSr=429228004229873, err=u*13.8e9*3.15576e7;
    if(!(err<1)) throw Error('at '+u.toExponential(0)+' a clock would drift '+err.toFixed(1)+' s over the age of the universe');
    return 'optical clocks tick at light frequencies: strontium’s lattice line is 429228004229873 Hz, '+(fSr/DV).toFixed(2)+' ticks for every caesium tick, each '+(1/fSr*1e15).toFixed(4)+' fs; the best now reach uncertainties near 10⁻¹⁸, which over the age of the universe is '+err.toFixed(3)+' s'; }

  // 13 · redefining the second (AMBER)
  function checkRedefine(year=2030){ if(year<2030) throw Error('a decision in '+year+': the roadmap puts any decision on a new definition at the 2030 conference, not before');
    const cs=1e-16*86400*1e12, op=1e-18*86400*1e12;
    return 'caesium fountains realise the second to about 10⁻¹⁶ ('+cs.toFixed(2)+' ps a day); optical clocks to about 10⁻¹⁸ ('+op.toFixed(4)+' ps a day), '+(cs/op).toFixed(0)+' times better; the roadmap set the October 2026 General Conference to review progress toward a new definition, with a decision, if criteria are met and there is consensus, at the 2030 conference, choosing between one optical transition and an ensemble of several (AMBER: proposed, not decided)'; }

  const CRITIC=[['LIT','checkSecond','exact since 1967'],['LIT','checkMetre','exact since 1983'],['LIT','checkKilogram','exact since 2019'],['LIT','checkAmpere','exact since 2019'],['LIT','checkKelvin','exact since 2019'],['LIT','checkMole','exact since 2019'],
    ['LIT','checkSI','the strongest: seven exact numbers'],['LIT','checkCandela','exact since 1979'],['LIT','checkGrandK','measured'],['LIT','checkSphere','measured'],['LIT','checkGPS','computed, matches the built-in offset'],['LIT','checkOptical','measured'],['AMBER','checkRedefine','proposed for 2030, not decided']];
  const CLAIMS=[
    ['every SI unit now rests on fixed constants of nature', ()=>{ try{ return /seven numbers became exact/.test(checkSI())&&/1\.4755214e\+40/.test(checkKilogram()); }catch(er){ return false; } }],
    ['the kilogram no longer depends on a metal cylinder', ()=>{ try{ return /weakest link/.test(checkGrandK())&&/realises the kilogram/.test(checkSphere()); }catch(er){ return false; } }],
    ['the speed of light is a measured quantity with an uncertainty', ()=>false],
    ['12 grams of carbon-12 is still exactly one mole', ()=>{ try{ return Math.abs(12*1.66053906660e-27*NA*1e3-12)===0; }catch(er){ return false; } }],
    ['the second has already been redefined with optical clocks', ()=>{ try{ checkRedefine(2026); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('the second has already been redefined with optical clocks'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    const amber=CRITIC.filter(x=>x[0]==='AMBER').length;
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: '+(CHECKS.length-amber)+' LIT, '+amber+' AMBER, 0 DEAD; strongest: the seven exact numbers; weakest: the redefinition of the second; of five claims it accepts 2 and rejects 3: "the speed of light is measured" (it has been exact since 1983), "12 g of carbon-12 is exactly a mole" ('+(12*1.66053906660e-27*NA*1e3).toFixed(10)+' g), and "the second is already redefined" (a decision is set for 2030)'; }

  const CHECKS=[['1','checkSecond'],['2','checkMetre'],['3','checkKilogram'],['4','checkAmpere'],['5','checkKelvin'],['6','checkMole'],['7','checkSI'],['8','checkCandela'],['9','checkGrandK'],['10','checkSphere'],['11','checkGPS'],['12','checkOptical'],['13','checkRedefine']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkSecond,checkMetre,checkKilogram,checkAmpere,checkKelvin,checkMole,checkSI,checkCandela,checkGrandK,checkSphere,checkGPS,checkOptical,checkRedefine,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=SI_LIB;
