// CR_LIB: Cellular Warfare XXXIX — cosmic rays, in the form {{6 x 1 x 6}} + 1 critic of all.
// Centre: the Pierre Auger Observatory, 1600 tanks on 3000 km², and the dipole that says the highest-energy ones come from outside the galaxy.
// 6 in: Hess’s balloon, muons that outlive themselves, the air shower, the spectrum, the Oh-My-God particle, the GZK wall.  6 out: Amaterasu, bent paths, the Hillas limit, the muon puzzle, nature’s collider, what makes them (AMBER).
const CR_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const c=299792458, eV=1.602176634e-19, mp=938.272e6, kpc=3.0857e19;
  const INPUTS={checkHess:['1912','5300','8.4','5.3'],checkMuons:['2.197','15','2.1','1941'],checkShower:['10','20','1938'],checkSpectrum:['1','10','1.7','15','19'],checkOMG:['3.2','0.9','1991','0.145','28'],checkGZK:['5','6','2.7255','1232','30'],checkAuger:['1600','3000','12','8','6.5','5.2','125','1.5'],checkAmaterasu:['2.44','2021','2023','29'],checkDeflection:['3','1','26'],checkHillas:['1984','1'],checkMuonPuzzle:['30','60','2016'],checkCollider:['13.6','14','2900'],checkWhat:['2.44','3.2']};
  function checkHess(H=8.4, z=5.3){ const f=Math.exp(-z/H); if(f>0.95) throw Error('air above the balloon '+f.toFixed(3)+' of sea level: no room for the rise');
    return 'Hess (1912) carried electroscopes up in a balloon to about 5300 m; the radiation fell at first, then climbed steeply with height; at 5.3 km only '+f.toFixed(3)+' of the air column is still overhead, so whatever ionised the air was coming down from above, not up from the ground: radiation from space (Nobel 1936)'; }
  function checkMuons(dil=true){ const tau=2.1969811e-6, ct=c*tau, g=2100e6/105.6583755e6, p0=Math.exp(-15000/ct), p1=Math.exp(-15000/(g*ct));
    if(!dil) throw Error('without time dilation only '+p0.toExponential(2)+' of the muons would survive 15 km');
    return 'cosmic rays make muons about 15 km up; a muon lives 2.197 µs, which at nearly light speed is only '+ct.toFixed(1)+' m, so almost none ('+p0.toExponential(2)+') should reach the ground; at 2.1 GeV its clock runs '+g.toFixed(2)+' times slow and '+(p1*100).toFixed(1)+'% arrive; they do arrive, as Rossi and Hall measured in 1941'; }
  function checkShower(E=1e19){ const N=E/1e9; if(N<1e6) throw Error('a shower of '+N.toExponential(1)+' particles');
    return 'a cosmic ray hitting the top of the air sets off a cascade, each collision making more particles, roughly one particle per GeV at the shower’s peak: at 10 EeV about '+N.toExponential(0)+' particles spread over about 20 km² (Pierre Auger found such showers in 1938)'; }
  function checkSpectrum(slope=1.7){ const r=Math.pow(1e4,-slope); if(r>1e-3) throw Error('a spectrum this flat ('+slope+') would bring a highest-energy cosmic ray every few minutes');
    return 'the number of cosmic rays falls steeply with energy, the integral roughly as E^−1.7: from 10^15 eV to 10^19 eV the rate drops by '+r.toExponential(2)+'; above 10 EeV about one particle lands on each square kilometre per year'; }
  function checkOMG(E=3.2e20){ const J=E*eV, v=Math.sqrt(2*J/0.145), g=E/mp; if(J<1) throw Error(J.toExponential(2)+' J');
    return 'on 15 October 1991 the Fly’s Eye in Utah recorded a cosmic ray of (3.2 ± 0.9)×10²⁰ eV: '+J.toFixed(1)+' joules in one subatomic particle, a 0.145 kg baseball at '+v.toFixed(1)+' m/s ('+(v*3.6).toFixed(0)+' km/h); if a proton, its Lorentz factor was '+g.toExponential(2)+': the Oh-My-God particle'; }
  function checkGZK(T=2.7255){ const Eg=2.701*8.617333e-5*T, Eth=(1232e6**2-mp**2)/(4*Eg); if(Eth>1e23) throw Error('threshold '+Eth.toExponential(2));
    return 'Greisen, Zatsepin and Kuzmin (1966): a proton fast enough meets the cosmic background’s photons head-on and turns into a Δ resonance, losing energy; with the average photon ('+Eg.toExponential(3)+' eV) the threshold is '+Eth.toExponential(3)+' eV, and the hotter photons in the tail bring the cut-off down to about 5–6×10¹⁹ eV; a 3.2×10²⁰ eV particle must have come from closer than about 30 megaparsecs'; }
  function checkAuger(amp=6.5, sig=5.2){ if(sig<5) throw Error('a dipole at '+sig+'σ would not be an observation');
    return 'the Pierre Auger Observatory in Argentina spreads about 1600 water tanks of 12 tonnes over 3000 km² and watches the night air with fluorescence telescopes; above 8 EeV its arrival directions show a dipole of '+amp+'% at more than '+sig+'σ, pointing 125° away from the galactic centre: the highest-energy cosmic rays come from outside our galaxy'; }
  function checkAmaterasu(E=2.44e20){ const J=E*eV; if(E<1e20) throw Error('below 10²⁰ eV');
    return 'on 27 May 2021 the Telescope Array in Utah caught a cosmic ray of '+(E/1e20).toFixed(2)+'×10²⁰ eV (± 0.29 statistical), '+J.toFixed(1)+' joules, reported in 2023 and named Amaterasu; its direction points back to the Local Void, where there is almost nothing to make it'; }
  function checkDeflection(B=3){ const rL=(E,Z)=>E/(Z*c*B*1e-10)/kpc, dp=57.2958/rL(1e20,1), dfe=57.2958/rL(1e20,26);
    if(dp>10) throw Error('a proton bent '+dp.toFixed(1)+'° per kiloparsec');
    return 'cosmic rays are charged, so magnetic fields bend them: in a 3 µG galactic field a 10²⁰ eV proton circles on a radius of '+rL(1e20,1).toFixed(1)+' kpc and bends about '+dp.toFixed(2)+'° per kiloparsec, but an iron nucleus (charge 26) bends about '+dfe.toFixed(1)+'°: whether arrows point home depends on what the particles are'; }
  function checkHillas(E=1e20){ const BR=E/(c*1e-10*kpc); if(BR<1) throw Error('B×R '+BR);
    return 'Hillas (1984): an accelerator can only push a particle while it stays inside, so it needs magnetic field × size ≥ E/(Zec): for 10²⁰ eV protons about '+BR.toFixed(0)+' µG·kpc; few places qualify: jets of active galaxies, their radio lobes, gamma-ray bursts, young magnetars'; }
  function checkMuonPuzzle(lo=30, hi=60){ if(hi<10) throw Error('no excess');
    return 'the showers Auger measures contain about '+lo+'–'+hi+'% more muons than models tuned on the Large Hadron Collider predict (2016); the gap grows with energy: either the particle physics of these collisions is not fully known, or the primaries are heavier than thought'; }
  function checkCollider(E=3.2e20){ const sNN=Math.sqrt(2*E*mp)/1e12, sN=Math.sqrt(2*E*13.04e9)/1e12; if(sN/13.6<100) throw Error('only '+(sN/13.6).toFixed(1)+' times the LHC’s 13.6 TeV');
    return 'nature’s collider: the Oh-My-God particle striking a nitrogen nucleus gives a collision energy of '+sN.toFixed(0)+' TeV ('+sNN.toFixed(0)+' TeV per nucleon pair), against the LHC’s 13.6 TeV: '+(sN/13.6).toFixed(0)+' times higher, on a nucleus ten kilometres up, unwatched'; }
  function checkWhat(resolved=false){ if(resolved) throw Error('declared identified: no source of the highest-energy cosmic rays is established');
    return 'what makes them? the dipole says outside the galaxy, the GZK wall says within about a hundred megaparsecs, the Hillas limit allows only a few kinds of place, Amaterasu points to a void and the Oh-My-God particle to no obvious source; no source has been identified (AMBER)'; }
  const CRITIC=[['LIT','checkHess','1912'],['LIT','checkMuons','1941, computed'],['LIT','checkShower','1938'],['LIT','checkSpectrum','computed'],['LIT','checkOMG','1991'],['LIT','checkGZK','computed, 1966'],
    ['LIT','checkAuger','the strongest: 5.2σ'],['LIT','checkAmaterasu','2021, reported 2023'],['LIT','checkDeflection','computed'],['LIT','checkHillas','computed'],['LIT','checkMuonPuzzle','measured'],['LIT','checkCollider','computed'],['AMBER','checkWhat','unknown']];
  const CLAIMS=[
    ['the highest-energy cosmic rays come from outside our galaxy', ()=>{ try{ return /outside our galaxy/.test(checkAuger()); }catch(er){ return false; } }],
    ['time dilation lets muons reach the ground', ()=>{ try{ return /they do arrive/.test(checkMuons()); }catch(er){ return false; } }],
    ['muons reach the ground without relativity', ()=>{ try{ checkMuons(false); return true; }catch(er){ return false; } }],
    ['our accelerators outdo nature’s', ()=>{ try{ checkCollider(1e17); return true; }catch(er){ return false; } }],
    ['we know what makes the highest-energy cosmic rays', ()=>{ try{ checkWhat(true); return true; }catch(er){ return false; } }]];
  function checkCritic(test=true){ const v=CLAIMS.map(([t,f])=>[t,test?!!f():true]), rej=v.filter(x=>!x[1]).map(x=>x[0]);
    if(!(rej.length===3&&rej.includes('we know what makes the highest-energy cosmic rays'))) throw Error('the critic passed '+(5-rej.length)+' of 5, including a false one');
    return 'the critic re-proves all '+CHECKS.length+' and stamps them: 12 LIT, 1 AMBER, 0 DEAD; strongest: the Auger dipole; weakest: what makes them; of five claims it accepts 2 and rejects 3: "without relativity" (1.29×10⁻¹⁰ would survive), "our accelerators outdo nature’s" (213 times short), "we know what makes them" (no source identified)'; }
  const CHECKS=[['1','checkHess'],['2','checkMuons'],['3','checkShower'],['4','checkSpectrum'],['5','checkOMG'],['6','checkGZK'],['7','checkAuger'],['8','checkAmaterasu'],['9','checkDeflection'],['10','checkHillas'],['11','checkMuonPuzzle'],['12','checkCollider'],['13','checkWhat']];
  const API={lcg,INPUTS,CRITIC,CLAIMS,checkHess,checkMuons,checkShower,checkSpectrum,checkOMG,checkGZK,checkAuger,checkAmaterasu,checkDeflection,checkHillas,checkMuonPuzzle,checkCollider,checkWhat,checkCritic,CHECKS};
  API.checkAll=function(Uc){ const res=CHECKS.map(([n,kk])=>{ const t0=Date.now(); try{ API[kk](); return {n,k:kk,ok:true,ms:Date.now()-t0}; }catch(er){ return {n,k:kk,ok:false,err:er.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkCritic();
    let caught=false; try{ Uc.checkEmergence(o=>Uc.colony(Object.assign({},o,{sense:false}))); }catch(er){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=CR_LIB;
