// probes: required
const N=require('/home/claude/mayhem/sclib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
// independent measured data the probes compare against (not the lib's own constants)
const MEAS={lamNb:39, lamPb:37, gapNb:1.5, bcsAl:3.53, HgShiftMilliK:41, flux:2.067833848e-15, KJ:483597.8484, mriGammaProton:42.577478, mu0:1.25663706212e-6, YBCO:93, H3S_GPa:155, ambientRecord:133};
const h=6.62607015e-34, e=1.602176634e-19;
const faults=[
 ['london: electron density 10²⁵ per m³',()=>N.checkLondon(1e25),['penetration depth far beyond measured metals (Nb 39 nm, Pb 37 nm)',()=>Math.sqrt(9.109e-31/(1.2566e-6*1e25*e*e))*1e9>10*MEAS.lamNb]],
 ['gap: niobium Tc read as 92.5 K',()=>N.checkGap(92.5),['predicted gap far from niobium’s measured 1.5 meV',()=>Math.abs(1.764*8.617e-5*92.5*1e3-MEAS.gapNb)>1]],
 ['bcs: Euler’s constant dropped',()=>N.checkBCS(0),['ratio far from aluminium’s measured 3.53',()=>Math.abs(2*Math.PI-MEAS.bcsAl)>0.5]],
 ['isotope: no isotope effect (exponent 0)',()=>N.checkIsotope(0),['mercury’s Tc measurably drops with mass',()=>MEAS.HgShiftMilliK>10]],
 ['flux: single electrons as carriers',()=>N.checkFlux(1),['h/e is twice the measured flux quantum',()=>Math.abs(h/e-MEAS.flux)/MEAS.flux>0.5]],
 ['critical: lead at 8 K',()=>N.checkCritical(8),['8 K is above lead’s measured Tc of 7.19 K',()=>8>7.19]],
 ['centre: carrier charge e (pairs ignored)',()=>N.checkJosephson(1),['K_J would be half the measured 483597.8484 GHz/V',()=>Math.abs(e/h/1e9-MEAS.KJ)>1000]],
 ['centre: carrier charge 4e',()=>N.checkJosephson(4),['K_J would be double the measured value',()=>Math.abs(4*e/h/1e9-MEAS.KJ)>1000]],
 ['squid: resolving only a thousandth of a quantum',()=>N.checkSQUID(1e-3),['2068 fT cannot resolve the brain’s ~100 fT',()=>h/(2*e)/1e-6*1e-3*1e15>100]],
 ['mri: electron gyromagnetic ratio used for protons',()=>N.checkMRI(28024.95),['far from the proton’s measured 42.577478 MHz/T',()=>Math.abs(28024.95-MEAS.mriGammaProton)>1]],
 ['maglev: μ₀ ten times too large',()=>N.checkMaglev(1.25663706e-5),['μ₀ is measured at 1.2566×10⁻⁶',()=>Math.abs(1.25663706e-5-MEAS.mu0)/MEAS.mu0>1]],
 ['cuprate: MgB₂’s 39 K taken for YBCO',()=>N.checkCuprate(39),['YBCO measures 93 K',()=>Math.abs(39-MEAS.YBCO)>5]],
 ['hydride: 15.5 GPa',()=>N.checkHydride(15.5),['H₃S superconducts at 155 GPa, measured',()=>Math.abs(15.5-MEAS.H3S_GPa)>10]],
 ['roomtemp: an ambient 293 K record claimed',()=>N.checkRoomTemp(293),['the confirmed ambient record is 133 K',()=>Math.abs(293-MEAS.ambientRecord)>10]],
 ['critic: no tests',()=>N.checkCritic(false),['one of the five claims is false (133 K < 293.15 K), so passing all five is wrong',()=>MEAS.ambientRecord<293.15]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only at chance (about 10%)',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<0.15; }]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
