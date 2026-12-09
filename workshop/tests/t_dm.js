// probes: required
const N=require('/home/claude/mayhem/dmlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const MEAS={comaSigmaKms:1000, rotFlatKms:230, rotFalloff:0.03, bulletSigma:8, wc:0.120, wb:0.0224, ycmbAtoms:0.0224, etaCMB:6.12, ripple:1e-5, zrec:1100, galaxiesExist:1, rhoLocal:0.3, desiSum:0.0642, erosSeen:1, erosExp:42, lzLimit:2.2e-48, xeB8:4.7, snoNC:5.09, lzExcess:0, chanceTop:0.10};
const faults=[
 ['zwicky: observed speed set to the expected 80 km/s',()=>N.checkZwicky(80),['Coma’s galaxies move at about 1000 km/s',()=>MEAS.comaSigmaKms>300]],
 ['rubin: a Keplerian fall-off',()=>N.checkRubin(false),['measured curves stay flat to within a few percent far out',()=>MEAS.rotFalloff<0.2&&MEAS.rotFlatKms>150]],
 ['bullet: mass follows the gas',()=>N.checkBullet(0),['lensing mass is offset from the gas at 8σ',()=>MEAS.bulletSigma>5]],
 ['peaks: no dark matter in the fit',()=>N.checkPeaks(0),['the background’s fit gives Ω_c h² = 0.120',()=>MEAS.wc>0.05]],
 ['atoms: η off by a factor 3',()=>N.checkAtoms(2.04),['the background gives Ω_b h² = 0.0224, matching η = 6.12×10⁻¹⁰',()=>Math.abs(MEAS.etaCMB/273.9-MEAS.ycmbAtoms)<0.002]],
 ['growth: atoms alone',()=>N.checkGrowth(false),['galaxies exist: ripples of 10⁻⁵ became order-1 clumps',()=>MEAS.galaxiesExist>MEAS.ripple*(1+MEAS.zrec)]],
 ['budget: dark read as a minority',()=>N.checkBudget(0.0224,0.120),['Ω_c h² = 0.120 and Ω_b h² = 0.0224 are measured, in that order',()=>MEAS.wc>MEAS.wb]],
 ['local: GeV read as MeV (×1000 too dense)',()=>N.checkLocal(300),['the standard local density is 0.3 GeV/cm³',()=>MEAS.rhoLocal<1]],
 ['notneutrinos: a neutrino sum of 11.2 eV',()=>N.checkNotNeutrinos(11.2),['cosmology caps the sum at 0.0642 eV',()=>MEAS.desiSum<1]],
 ['machos: as many events as predicted',()=>N.checkMachos(42),['EROS-2 found 1 candidate against about 42 expected',()=>MEAS.erosSeen/MEAS.erosExp<0.2]],
 ['lz: a limit a barn-scale cross-section',()=>N.checkLZ(1e-24),['LZ’s limit at 40 GeV is 2.2×10⁻⁴⁸ cm²',()=>MEAS.lzLimit<1e-44]],
 ['fog: xenon flux read in the wrong units (×100)',()=>N.checkFog(470),['XENONnT measured 4.7×10⁶ per cm² per s, SNO 5.09×10⁶',()=>Math.abs(MEAS.xeB8/MEAS.snoNC-1)<0.6]],
 ['what: declared identified',()=>N.checkWhat(true),['LZ saw no excess over background',()=>MEAS.lzExcess===0&&MEAS.lzLimit<1e-44]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: cosmology caps neutrinos at 0.0642 eV in total',()=>MEAS.desiSum<1]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only near chance',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<1.5*MEAS.chanceTop; }]],
 ['atoms: η read ten times too large',()=>N.checkAtoms(61.2),['η measured from the background is 6.12×10⁻¹⁰',()=>MEAS.etaCMB<10]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
