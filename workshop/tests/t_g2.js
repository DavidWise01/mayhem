// probes: required
const N=require('/home/claude/mayhem/g2lib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const MEAS={muB:9.2740100783e-24, kusch:0.00119, kuschSd:0.00005, ae:0.00115965218059, trapNuC:150e9, aePpt:0.13, paperAlphaPpb:0.11, alphaG2:137.035999166, lamb:1057.845, muonPpb:127, mmuOverMe:206.768, rMuonic:0.84087, csRecoilKHz:2, alphaInv:137.036, rbVsCsSigma:5.5};
const faults=[
 ['bohr: proton mass in the magneton',()=>N.checkBohr(1.67262192369e-27),['the electron’s moment is measured at about one Bohr magneton, 9.27×10⁻²⁴ J/T',()=>Math.abs(5.05e-27/MEAS.muB-1)>0.5]],
 ['kusch: g exactly 2 (no anomaly)',()=>N.checkKusch(0),['Kusch and Foley measured 0.00119 ± 0.00005',()=>MEAS.kusch/MEAS.kuschSd>10]],
 ['schwinger: α/π instead of α/2π',()=>N.checkSchwinger(1),['the measured anomaly is 0.00116, not 0.00232',()=>Math.abs(0.002323-MEAS.ae)>1e-3]],
 ['series: the second-order sign flipped',()=>N.checkSeries(-1),['the flipped series misses the measured anomaly by far more than its 1.3×10⁻¹³ uncertainty',()=>{ const x=(1/137.035999206)/Math.PI; const f=.5*x+.328478965579193*x*x+1.181241456587*x**3-1.912245764926*x**4; return Math.abs(f-MEAS.ae)>1e4*1.3e-13; }]],
 ['trap: proton mass in the cyclotron frequency',()=>N.checkTrap(1.67262192369e-27),['the one-electron trap runs near 150 GHz',()=>Math.abs(150.04e9/1836-MEAS.trapNuC)>1e9]],
 ['precision: 1.3 ppt read for 0.13',()=>N.checkPrecision(1.3e-12),['the paper states 0.13 ppt and α to 0.11 ppb',()=>Math.abs(1.3e-12/MEAS.ae*1e9-MEAS.paperAlphaPpb)>0.5]],
 ['centre: Schwinger’s term alone inverted for α',()=>N.checkThree(1),['the g − 2 value of 1/α is 137.035999166',()=>Math.abs(137.2437-MEAS.alphaG2)>0.1]],
 ['centre: the second-order sign flipped in the inversion',()=>N.checkThree(4,-1),['the flipped series gives 1/α far from 137.035999166',()=>{ const f=a=>{ const x=a/Math.PI; return .5*x+.328478965579193*x*x+1.181241456587*x**3-1.912245764926*x**4; }; let lo=.0070,hi=.0075; for(let i=0;i<200;i++){ const m=(lo+hi)/2; f(m)<MEAS.ae?lo=m:hi=m; } return Math.abs(1/lo-MEAS.alphaG2)>1e-3; }]],
 ['lamb: the logarithm dropped',()=>N.checkLamb(false),['Lamb and Retherford measured about 1000 MHz; today 1057.845',()=>MEAS.lamb>500]],
 ['muon: the mass ratio not squared',()=>N.checkMuon(1),['heavy-particle loops scale as the mass squared; (206.768)² ≈ 42753',()=>Math.abs(MEAS.mmuOverMe**2-206.768)>1000]],
 ['radius: an electron in place of the muon',()=>N.checkRadius(1),['the muon is measured at 206.768 electron masses',()=>MEAS.mmuOverMe>100]],
 ['recoil: one atomic mass unit for caesium',()=>N.checkRecoil(1),['caesium recoil runs near 2 kHz (Berkeley)',()=>Math.abs(2.066*132.9-MEAS.csRecoilKHz)>10]],
 ['rydberg: the factor 2 dropped',()=>N.checkRydberg(1),['measured 1/α is 137.036, not 193.8',()=>Math.abs(137.036*Math.SQRT2-MEAS.alphaInv)>10]],
 ['tension: declared resolved',()=>N.checkTension(true),['caesium and rubidium differ by about 5.5σ',()=>MEAS.rbVsCsSigma>5]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: Kusch and Foley measured g/2 = 1.00119',()=>MEAS.kusch>0]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only at chance (about 10%)',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<0.15; }]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
