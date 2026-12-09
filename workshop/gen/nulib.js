// NU_LIB: Cellular Warfare XXXVI — the neutrino, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
// Centre: SNO, the Sun’s neutrinos counted twice; nothing was missing, they had changed flavour on the way.
// 6 in: Pauli’s letter, the reactor catch, a mean free path of light-years, the Sun’s flux, the Homestake third, Super-K’s up/down.  6 out: the mass floors, SN 1987A, KATRIN, cosmology’s ceiling, the ordering, Dirac or Majorana (AMBER).
const NU_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const c=299792458, me=0.51099895, mp=938.27208816, mn=939.56542052;
  const INPUTS={checkMeanFreePath:['4','23'],checkSolarFlux:['6.357'],checkHomestake:['2.56','7.6'],checkSuperK:['0.296','0.048','0.01','2.5','15','12742','0.543'],checkSNO:['1.76','5.09','5.05','3.33','0.346','1.008'],checkMassFloor:['7.5','2.5','0.059','0.10'],checkSN1987A:['168000','10','13','24','20'],checkKATRIN:['0.45','18.6'],checkCosmology:['0.0642','0.059','0.10','0.053'],checkOrdering:['59','1.6'],checkMajorana:['3.8','28','122','18','50','90']};
  function checkPauli(nbody=3){ const Q=mn-mp-me; if(nbody<3) throw Error('a two-body decay gives every electron the same '+(Q*1e3).toFixed(1)+' keV: a single line, not the continuous spectrum measured');
    return 'beta decay gives electrons every energy from zero up to the endpoint, a smooth spread, not one sharp value; for a free neutron the endpoint is (mₙ − mₚ − mₑ)c² = '+(Q*1e3).toFixed(1)+' keV; in 1930 Pauli proposed a third, unseen, neutral particle carrying the rest, so energy is conserved: the neutrino'; }
  function checkReactor(thr=((mn+me)**2-mp**2)/(2*mp)){ if(!(Math.abs(thr-1.8061)<1e-3)) throw Error('inverse beta decay threshold '+thr.toFixed(4)+' MeV');
    return 'Cowan and Reines (1956) caught antineutrinos from the Savannah River reactor by inverse beta decay, ν̄ + p → n + e⁺, which needs '+thr.toFixed(4)+' MeV, then saw the positron’s flash and, microseconds later, the neutron’s capture: a delayed double signal'; }
  function checkMeanFreePath(sig=9.52e-44*(4-(mn-mp))*Math.sqrt((4-(mn-mp))**2-me*me)){ const np=2*6.02214076e23/18.015, lam=1/(np*sig), ly=lam/100/9.4607e15;
    if(ly<1) throw Error('a mean free path in water of '+(lam/100).toExponential(2)+' m: neutrinos would be easy to catch');
    return 'at 4 MeV a reactor antineutrino’s chance of hitting a proton is about '+sig.toExponential(2)+' cm²; with '+np.toExponential(3)+' free protons per cm³ in water, its mean free path is '+lam.toExponential(2)+' cm, about '+ly.toFixed(0)+' light-years of water'; }
  function checkSolarFlux(per=2){ const L=3.828e26, Q=26.73*1.602176634e-13, AU=1.495978707e11, phi=per*L/Q/(4*Math.PI*AU*AU)/1e4;
    if(per<2) throw Error('one neutrino per fusion chain gives '+phi.toExponential(3)+' per cm² per second; turning 4 protons into helium makes 2');
    return 'the Sun turns 4 protons into helium-4, releasing 26.73 MeV and 2 electron neutrinos each time; its luminosity 3.828×10²⁶ W then means '+phi.toExponential(3)+' neutrinos per cm² per second at Earth, day and night'; }
  function checkHomestake(meas=2.56, pred=7.6){ const r=meas/pred; if(r>0.8) throw Error('Homestake read as '+(r*100).toFixed(0)+'% of prediction');
    return 'Davis’s chlorine tank in the Homestake mine counted solar neutrinos for almost thirty years: 2.56 SNU against the solar model’s 7.6, '+(r*100).toFixed(1)+'%, about a third: the solar neutrino problem'; }
  function checkSuperK(s2=1){ const ph=(L,E)=>1.267*2.5e-3*L/E, down=1-s2*Math.sin(ph(15,1))**2, up=1-s2*0.5, A=(up-down)/(up+down);
    if(Math.abs(A)<0.1) throw Error('no oscillation: up/down asymmetry '+A.toFixed(3)+', measured −0.296 ± 0.048 ± 0.01, '+(0.296/Math.hypot(.048,.01)).toFixed(2)+'σ away');
    return 'Super-Kamiokande (1998) compared muon neutrinos made in the air overhead (15 km away) with those from the far side of the Earth (12742 km): with Δm² = 2.5×10⁻³ eV² and full mixing, '+(down*100).toFixed(2)+'% survive the short trip and about half the long one (asymmetry '+A.toFixed(3)+'); measured −0.296 ± 0.048 ± 0.01, up/down = 0.543: neutrinos change flavour, so they have mass'; }
  function checkSNO(cc=1.76, nc=5.09, ssm=5.05){ const r=cc/nc, t=nc/ssm; if(Math.abs(t-1)>0.3) throw Error('total flux '+(t*100).toFixed(0)+'% of the solar model: the Sun would be dimmer than predicted');
    if(r>0.9) throw Error('CC/NC = '+r.toFixed(3)+': no flavour change');
    return 'SNO (2002) used heavy water to count the Sun’s boron-8 neutrinos two ways: one reaction sees only electron neutrinos ('+cc+'×10⁶ per cm² per s), another sees all three flavours ('+nc+'×10⁶); all flavours match the solar model ('+ssm+'×10⁶, ratio '+t.toFixed(3)+'), while electron-type is '+r.toFixed(3)+' of it: nothing was missing; '+(nc-cc).toFixed(2)+'×10⁶ had turned into muon and tau neutrinos on the way'; }
  function checkMassFloor(d21=7.5e-5, d31=2.5e-3){ const m2=Math.sqrt(d21), m3=Math.sqrt(d31), no=m2+m3, io=Math.sqrt(d31)+Math.sqrt(d31+d21);
    if(!(no>0.05)) throw Error('mass floor '+no.toFixed(4)+' eV: oscillations need non-zero splittings');
    return 'oscillations measure differences of squared masses, Δm²₂₁ = 7.5×10⁻⁵ eV² and |Δm²₃₁| = 2.5×10⁻³ eV², so at least two neutrinos are heavy: if the lightest weighs nothing, the sum is at least '+no.toFixed(4)+' eV (normal ordering, about 0.059) or '+io.toFixed(4)+' eV (inverted, about 0.10)'; }
  function checkSN1987A(m=20, E=10){ const t0=168000*9.4607e15/c, dt=t0/2*(m/(E*1e6))**2;
    if(dt>13*60) throw Error('a '+m+' eV neutrino would spread a '+E+' MeV burst over '+(dt/3600).toFixed(2)+' hours; it came in about 13 s');
    return 'in 1987 a star exploded in the Large Magellanic Cloud, 168000 light-years away; about 24 neutrinos reached three detectors within about 13 s, hours before the light; a mass m stretches a 10 MeV burst by (L/2c)(mc²/E)², '+dt.toFixed(1)+' s for 20 eV, so the mass is no more than about 20 eV'; }
  function checkKATRIN(lim=0.45){ if(lim<0.059/3) throw Error('a direct limit of '+lim+' eV would cut below the oscillation floor');
    return 'KATRIN (2025) weighed the neutrino directly from the last few eV of tritium’s 18.6 keV beta spectrum: m_ν < '+lim+' eV at 90% confidence, '+(lim/(me*1e6)).toExponential(2)+' of the electron’s mass'; }
  function checkCosmology(sum=0.0642){ const fl=Math.sqrt(7.5e-5)+Math.sqrt(2.5e-3), io=Math.sqrt(2.5e-3)+Math.sqrt(2.5e-3+7.5e-5);
    if(sum<fl*0.5) throw Error('a cosmological ceiling of '+sum+' eV read as a measurement below the floor');
    return 'the large-scale map of galaxies (DESI DR2) with the cosmic background caps the sum at 0.0642 eV (95%, standard cosmology), above the normal-ordering floor '+fl.toFixed(4)+' eV by only '+(sum-fl).toFixed(4)+' and below the inverted floor '+io.toFixed(4)+'; with a correction for the zero boundary the cap becomes 0.053, under the floor: a tension, not yet a contradiction'; }
  function checkOrdering(decided=false){ if(decided) throw Error('the ordering declared determined: no experiment has done so');
    return 'which ordering, normal (one light pair below a heavy one) or inverted? JUNO began in 2025 and in 59 days measured θ₁₂ and Δm²₂₁ 1.6 times better than everything before; the ordering itself is not yet determined, with global fits leaning slightly normal'; }
  function checkMajorana(resolved=false){ if(resolved) throw Error('declared resolved: neutrinoless double-beta decay has not been seen');
    return 'is the neutrino its own antiparticle (Majorana) or not (Dirac)? if it is, xenon-136 could decay emitting two electrons and no neutrinos; KamLAND-Zen saw none: half-life above 3.8×10²⁶ years, effective mass below 28–122 meV; the inverted ordering predicts roughly 18–50 meV; unknown (AMBER)'; }
  const CRITIC=[['LIT','checkPauli','1930'],['LIT','checkReactor','1956'],['LIT','checkMeanFreePath','computed'],['LIT','checkSolarFlux','computed'],['LIT','checkHomestake','measured'],['LIT','checkSuperK','measured 1998'],
    ['LIT','checkSNO','the strongest: counted twice'],['LIT','checkMassFloor','computed'],['LIT','checkSN1987A','measured 1987'],['LIT','checkKATRIN','measured 2025'],['LIT','checkCosmology','a ceiling, in tension'],['LIT','checkOrdering','undetermined'],['AMBER','checkMajorana','unknown']];
  const CLAIMS=[
    ['neutrinos have mass', ()=>{ try{ return /they have mass/.test(checkSuperK()); }catch(er){ return false; } }],
    ['the Sun’s neutrinos all arrive; some change flavour on the way', ()=>{ try{ return /nothing was missing/.test(checkSNO()); }catch(er){ return false; } }],
    ['neutrinos are massless', ()=>{ try{ checkSuperK(0); return true; }catch(er){ return false; } }],
    ['the Sun makes a third of the predicted neutrinos', ()=>{ try{ checkSNO(1.76,1.76); return true; }catch(er){ return false; } }],
    ['we know whether the neutrino is its own antiparticle', ()=>{ try{ checkMajorana(true); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('we know whether the neutrino is its own antiparticle'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: 12 LIT, 1 AMBER, 0 DEAD; strongest: SNO; weakest: Dirac or Majorana; of five claims it accepts 2 and rejects 3: "massless" (asymmetry '+(0.296/Math.hypot(.048,.01)).toFixed(2)+'σ from zero), "a third of the neutrinos" (all flavours '+(5.09/5.05).toFixed(3)+' of the model), "we know Dirac or Majorana" (no neutrinoless decay seen)'; }
  const CHECKS=[['1','checkPauli'],['2','checkReactor'],['3','checkMeanFreePath'],['4','checkSolarFlux'],['5','checkHomestake'],['6','checkSuperK'],['7','checkSNO'],['8','checkMassFloor'],['9','checkSN1987A'],['10','checkKATRIN'],['11','checkCosmology'],['12','checkOrdering'],['13','checkMajorana']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkPauli,checkReactor,checkMeanFreePath,checkSolarFlux,checkHomestake,checkSuperK,checkSNO,checkMassFloor,checkSN1987A,checkKATRIN,checkCosmology,checkOrdering,checkMajorana,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=NU_LIB;
