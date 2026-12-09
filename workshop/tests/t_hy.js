// probes: required
const N=require('/home/claude/mayhem/hylib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const MEAS={HalphaAirNm:656.28, ionEV:13.5984, isoShiftGHz:670.994334606, f12:2466061413187035, f12Unc:10, laserNm:243.13, oldRp:0.8775, oldRpUnc:0.0051, muRp:0.84087, muRpUnc:0.00039,
  rp2026:0.8433, rp2026Unc:0.0031, antiRel:2e-12, lambda21cm:21.106, antiHfsPpm:4, rp8D:0.8584, rp8DUnc:0.0051, chanceTop:0.10};
const faults=[
 ['balmer: n = 4 taken for H-alpha',()=>N.checkBalmer(4),['H-alpha is measured at 656.28 nm (air), red, not 486',()=>Math.abs(486.274-MEAS.HalphaAirNm)>100]],
 ['bohr: Z = 2 for hydrogen',()=>N.checkBohr(2),['hydrogen’s ionisation energy is measured at 13.5984 eV',()=>Math.abs(54.393-MEAS.ionEV)>10]],
 ['isotope: deuteron given the proton’s mass',()=>N.checkIsotope(1836.15267343),['the measured hydrogen–deuterium shift is 670.994 GHz, not zero',()=>MEAS.isoShiftGHz>100]],
 ['dirac: relativity switched off',()=>N.checkDirac(0),['Bohr alone misses the measured line by about 23 GHz',()=>Math.abs(2466038423700000-MEAS.f12)/1e9>20]],
 ['lamb: the Lamb shift left out',()=>N.checkLamb(0),['without it 7.1 GHz of the measured line is unexplained',()=>Math.abs(2466068515622000-MEAS.f12)/1e9>5]],
 ['twophoton: one photon at the full frequency',()=>N.checkTwoPhoton(1),['the experiment’s laser runs at 243 nm',()=>Math.abs(121.567-MEAS.laserNm)>50]],
 ['centre: the proton-size coefficient set to zero',()=>N.checkTwoUnknowns(0),['the two measured radii differ, so the size term cannot vanish',()=>Math.abs(MEAS.oldRp-MEAS.muRp)>10*MEAS.muRpUnc]],
 ['centre: the 1S–2S uncertainty read in kHz',()=>N.checkTwoUnknowns(1.5645,1e4),['the measured 1S–2S uncertainty is 10 Hz',()=>MEAS.f12Unc<100]],
 ['muonic: the old uncertainty read ten times too large',()=>N.checkMuonic(0.051),['the old radius was quoted ± 0.0051 fm',()=>MEAS.oldRpUnc<0.01]],
 ['settled: 0.8433 misread as 0.8533',()=>N.checkSettled(0.8533),['the 2026 result is 0.8433 fm',()=>Math.abs(0.8533-MEAS.rp2026)>3*MEAS.rp2026Unc]],
 ['anti: antihydrogen claimed 10⁻⁹ off hydrogen',()=>N.checkAnti(1e-9),['ALPHA measured agreement to 2×10⁻¹²',()=>1e-9>10*MEAS.antiRel]],
 ['21cm: megahertz read as gigahertz',()=>N.check21cm(1420405751768),['the line is at 21 cm, not 21 mm',()=>Math.abs(2.1106-MEAS.lambda21cm)>10]],
 ['antihfs: 4 ppb claimed for 4 ppm',()=>N.checkAntiHfs(0.004),['ALPHA reported 4 ppm (2026)',()=>MEAS.antiHfsPpm>=1]],
 ['tension: declared resolved',()=>N.checkTension(true),['the 2S–8D radius is 0.8584 ± 0.0051 fm',()=>Math.abs(MEAS.rp8D-MEAS.rp2026)/Math.hypot(MEAS.rp8DUnc,MEAS.rp2026Unc)>2]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: Bohr misses the measured line by about 9×10⁻⁶',()=>Math.abs(2466038423700000-MEAS.f12)/MEAS.f12>1e-6]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only near chance',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<1.5*MEAS.chanceTop; }]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
