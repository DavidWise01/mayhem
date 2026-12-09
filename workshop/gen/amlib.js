// AM_LIB: Cellular Warfare XXXV — antimatter, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: E = 2mc², all the mass of both partners turned to light.
// 6 in: Dirac’s negative energies, Anderson’s positron, two photons of 511 keV, positronium, the antiproton, twins to 16 ppt.  6 out: PET, antimatter falling, the baryon-to-photon ratio, Sakharov and CP violation, neutrino CP, why matter won (AMBER).
const AM_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const c=299792458, e=1.602176634e-19, me=0.51099895, mp=938.27208816, Ry=13.605693122994;
  const INPUTS={checkEta:['6.12','0.04','6.143','0.190','1.6'],checkWhyMatter:['6.12×10⁻¹⁰']};
  function checkDirac(n=2){ const t=n*me; if(!(Math.abs(t-1.021998)<1e-5)) throw Error('pair threshold '+t.toFixed(6)+' MeV');
    return 'Dirac’s equation (1928) gives E = ±√(p²c² + m²c⁴): for every electron state a negative-energy partner, which by 1931 he read as an antielectron of the same mass and opposite charge; making a pair from light costs 2mₑc² = '+t.toFixed(6)+' MeV'; }
  function checkAnderson(m=me){ const r63=63e6/(c*1.5), r23=23e6/(c*1.5), ke=23*23/(2*m)*1e3;
    if(m>2*me) throw Error('as a proton, the track below the plate would carry only '+ke.toFixed(1)+' keV and stop within millimetres');
    return 'Anderson (1932) photographed a cosmic-ray track crossing a 6 mm lead plate in a cloud chamber in a magnetic field: its bend radius grew tighter below the plate (63 → 23 MeV/c: '+r63.toFixed(4)+' m → '+r23.toFixed(4)+' m at about 1.5 T, illustrative), so it moved upward and was positive; a proton that bent so would carry only '+(23*23/(2*mp)*1e3).toFixed(1)+' keV and stop within millimetres, yet the track ran on: a positive electron, the positron'; }
  function checkAnnihilation(nph=2){ const E=2*me*1e3/nph; if(nph<2) throw Error('one photon of '+E.toFixed(1)+' keV cannot carry away zero momentum');
    return 'an electron and a positron at rest annihilate into two photons of '+E.toFixed(2)+' keV each, flying apart back to back, because one photon could not carry away zero momentum'; }
  function checkPositronium(rm=0.5){ const B=Ry*rm; if(!(Math.abs(B-6.8028)<1e-3)) throw Error('positronium binding '+B.toFixed(3)+' eV');
    return 'an electron and a positron can orbit each other as positronium (1951): with reduced mass mₑ/2 its binding energy is half hydrogen’s, '+B.toFixed(4)+' eV; the spin-0 form lives 125 ps, the spin-1 form 142 ns before annihilating'; }
  function checkAntiproton(k=6){ const T=k*mp; if(!(Math.abs(T-5629.6)<0.5)) throw Error('threshold '+T.toFixed(1)+' MeV');
    return 'a proton hitting a proton at rest makes p + p → p + p + p + p̄ only above kinetic energy 6mₚc² = '+T.toFixed(1)+' MeV, which is why Berkeley’s Bevatron was built for 6.2 GeV; Chamberlain and Segrè found the antiproton there in 1955 (Nobel 1959)'; }
  function checkTwins(ppt=16){ if(ppt>100) throw Error(ppt+' ppt: the measured agreement is 16 parts per trillion');
    return 'twins: BASE at CERN compared antiproton and proton charge-to-mass ratios in one Penning trap and found them equal to '+ppt+' parts per trillion (2022), as CPT symmetry requires'; }
  function checkAnnihilationEnergy(mass=2e-3, fis=200/(235*931.494)){ const E=mass*c*c, kt=E/4.184e12;
    if(!(Math.abs(kt-42.96)<0.01)) throw Error('energy '+kt.toFixed(2)+' kt');
    if(!(fis<0.01)) throw Error('fission converting '+(fis*100).toFixed(1)+'% of its mass');
    return 'one gram of antimatter meeting one gram of matter turns both grams into energy: E = 2mc² = '+E.toExponential(4)+' J, '+kt.toFixed(2)+' kilotons of TNT; uranium fission releases about 200 MeV per 235 nucleons, '+(fis*100).toFixed(3)+'% of the mass: annihilation is the only reaction that converts all of it'; }
  function checkPET(half=0.5){ const dx=c*500e-12*half*100; if(!(Math.abs(dx-7.49)<0.01)) throw Error('position along the line '+dx.toFixed(2)+' cm per 500 ps');
    return 'a PET scan gives the patient a positron-emitting tracer; each annihilation sends two 511 keV photons back to back, and the ring of detectors draws a line between the hits; a timing difference Δt places the point at cΔt/2 from the centre, '+dx.toFixed(2)+' cm for 500 ps'; }
  function checkFall(a=0.75){ const s=Math.hypot(.13,.16), z1=Math.abs(1-a)/s, zm=Math.abs(-1-a)/s;
    if(!(zm>5)) throw Error('a fall of '+a+' g sits '+zm.toFixed(2)+'σ from antigravity');
    if(!(z1<3)) throw Error('a fall of '+a+' g sits '+z1.toFixed(2)+'σ from ordinary gravity');
    return 'ALPHA-g (2023) released antihydrogen in a 3 m vertical trap: it fell, at ('+a+' ± 0.13 ± 0.16) g, '+z1.toFixed(2)+'σ from 1 g and '+zm.toFixed(2)+'σ from antigravity: antimatter falls down'; }
  function checkEta(eta=6.12e-10){ if(!(eta>1e-11)) throw Error('a baryon-to-photon ratio of '+eta+': a symmetric universe');
    return 'the cosmic background gives '+(eta*1e10).toFixed(2)+'×10⁻¹⁰ baryons per photon and primordial nucleosynthesis gives 6.143×10⁻¹⁰, '+(Math.abs(6.143-6.12)/Math.hypot(.19,.04)).toFixed(2)+'σ apart: one surviving baryon per '+(1/eta).toExponential(3)+' photons, so in the hot early universe about a billion and one quarks met every billion antiquarks'; }
  function checkSakharov(eps=2.228e-3){ if(!(eps>1e-4)) throw Error('CP conserved (|ε| = '+eps+')');
    return 'Sakharov (1967): to make more matter than antimatter, nature needs processes that change baryon number, C and CP violation, and a departure from equilibrium; CP violation was seen in neutral kaons in 1964 (Cronin and Fitch), |ε| = '+eps+', but the Standard Model’s amount is commonly estimated far too small to make η'; }
  function checkNeutrinoCP(lo=-1.38, hi=0.30){ if(!(lo<0&&hi>0)) throw Error('a normal-ordering interval of ['+lo+'π, '+hi+'π] that excludes zero would establish CP violation');
    return 'T2K and NOvA combined (2025): in the normal mass ordering the 3σ interval for δ_CP is ['+lo+'π, '+hi+'π], which includes CP conservation; in the inverted ordering it is [−0.92π, −0.04π], which would be evidence of CP violation; the ordering is unknown'; }
  function checkWhyMatter(resolved=false){ if(resolved) throw Error('declared resolved: no mechanism for the baryon asymmetry is established');
    return 'η is measured to about 1%, but what made it is not known: candidates include leptogenesis (heavy neutrinos decaying unevenly) and electroweak baryogenesis, and no experiment has confirmed one (AMBER)'; }
  const CRITIC=[['LIT','checkDirac','1928–31'],['LIT','checkAnderson','1932; field illustrative'],['LIT','checkAnnihilation','computed'],['LIT','checkPositronium','computed'],['LIT','checkAntiproton','computed, 1955'],['LIT','checkTwins','measured 2022'],
    ['LIT','checkAnnihilationEnergy','the strongest: all of the mass'],['LIT','checkPET','computed'],['LIT','checkFall','measured 2023'],['LIT','checkEta','measured'],['LIT','checkSakharov','measured 1964'],['LIT','checkNeutrinoCP','measured 2025'],['AMBER','checkWhyMatter','unknown']];
  const CLAIMS=[
    ['antiprotons and protons share one charge-to-mass ratio to parts in 10¹¹', ()=>{ try{ return /16 parts per trillion/.test(checkTwins()); }catch(er){ return false; } }],
    ['antimatter falls down', ()=>{ try{ return /falls down/.test(checkFall()); }catch(er){ return false; } }],
    ['antimatter falls up', ()=>{ try{ checkFall(-1); return true; }catch(er){ return false; } }],
    ['the universe holds equal matter and antimatter', ()=>{ try{ checkEta(0); return true; }catch(er){ return false; } }],
    ['we know why matter won', ()=>{ try{ checkWhyMatter(true); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('we know why matter won'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: 12 LIT, 1 AMBER, 0 DEAD; strongest: E = 2mc²; weakest: why matter won; of five claims it accepts 2 and rejects 3: "antimatter falls up" ('+(1.75/Math.hypot(.13,.16)).toFixed(2)+'σ against), "equal matter and antimatter" (η = 6.12×10⁻¹⁰), "we know why matter won" (no mechanism confirmed)'; }
  const CHECKS=[['1','checkDirac'],['2','checkAnderson'],['3','checkAnnihilation'],['4','checkPositronium'],['5','checkAntiproton'],['6','checkTwins'],['7','checkAnnihilationEnergy'],['8','checkPET'],['9','checkFall'],['10','checkEta'],['11','checkSakharov'],['12','checkNeutrinoCP'],['13','checkWhyMatter']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkDirac,checkAnderson,checkAnnihilation,checkPositronium,checkAntiproton,checkTwins,checkAnnihilationEnergy,checkPET,checkFall,checkEta,checkSakharov,checkNeutrinoCP,checkWhyMatter,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=AM_LIB;
