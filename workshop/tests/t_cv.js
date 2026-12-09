// probes: required
const N=require('/home/claude/mayhem/cvlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
// measured data the probes compare against
const MEAS={G_SI:6.6743e-11, fs2P_GHz:10.969, okloAgeGyr:[1.8,2.0], natUranium235pct:0.72, clockRate:1.0e-18, clockSig:1.1e-18, okloBound:1.1e-8, llr:7.1e-14, llrSig:7.6e-14, heliumYp:0.245,
  alphaInvRb2020:137.035999206, alphaRel:8.1e-11, planckRatio:0.9934, planckSig:0.0042, qFeII:1505, espresso:1.3, espressoTot:1.36, hoyleMeV:7.654, thoriumNm:148.382, dipoleSigma:4.1};
const faults=[
 ['dirac: G in cgs typed as SI',()=>N.checkDirac(6.6743e-8),['Cavendish-type measurements give G = 6.674×10⁻¹¹ in SI',()=>Math.abs(6.6743e-8/MEAS.G_SI-1)>10]],
 ['fine: α instead of α²',()=>N.checkFine(1),['hydrogen’s 2P splitting is measured near 11 GHz, not 1500',()=>Math.abs(1500.4-MEAS.fs2P_GHz)>100]],
 ['oklo: 1.8 million years taken for billion',()=>N.checkOklo(0.0018),['Oklo is dated 1.8 to 2.0 billion years; at 1.8 Myr uranium was already 0.72% U-235',()=>MEAS.okloAgeGyr[0]>1&&MEAS.natUranium235pct<1]],
 ['clocks: a detected drift of 10⁻¹⁶ per year',()=>N.checkClocks(1e-16,1e-17),['PTB measured (1.0 ± 1.1)×10⁻¹⁸ per year',()=>Math.abs(1e-16-MEAS.clockRate)>10*MEAS.clockSig]],
 ['llr: Dirac’s shrinking G',()=>N.checkLLR(-1/13.8e9),['lunar laser ranging measured (7.1 ± 7.6)×10⁻¹⁴ per year',()=>Math.abs(-1/13.8e9-MEAS.llr)>100*MEAS.llrSig]],
 ['helium: no neutron–proton mass difference (n/p = 1)',()=>N.checkHelium(1),['primordial helium measured near 0.245, not all helium',()=>Math.abs(1-MEAS.heliumYp)>0.5]],
 ['centre: ħ in place of h',()=>N.checkAlpha(6.62607015e-34/(2*Math.PI)),['measured 1/α is 137.036, not 21.8',()=>Math.abs(21.81-MEAS.alphaInvRb2020)>100]],
 ['centre: μ₀ kept exactly 4π×10⁻⁷ after 2019',()=>N.checkAlpha(undefined,4*Math.PI*1e-7),['α measured to 8.1×10⁻¹¹; exact μ₀ would shift it by 5.5×10⁻¹⁰',()=>Math.abs(137.035999159-137.035999084)/137.036>5*MEAS.alphaRel]],
 ['cmb: α at recombination 10% low',()=>N.checkCMB(0.9),['Planck measured 0.9934 ± 0.0042',()=>Math.abs(0.9-MEAS.planckRatio)>10*MEAS.planckSig]],
 ['multiplet: a line with q = 0 as the probe',()=>N.checkMultiplet(0),['iron II lines carry q near 1500 (many-body calculations)',()=>MEAS.qFeII>500]],
 ['espresso: the result read as 13 ppm',()=>N.checkESPRESSO(13),['ESPRESSO measured 1.3 ppm',()=>Math.abs(13-MEAS.espresso)>3*MEAS.espressoTot]],
 ['hoyle: no resonance, the level at threshold',()=>N.checkHoyle(7.2747),['the Hoyle state was measured at 7.654 MeV',()=>Math.abs(7.2747-MEAS.hoyleMeV)>0.2]],
 ['thorium: frequency read in Hz as kHz',()=>N.checkThorium(2020407384335),['the laser line was measured at 148.382 nm',()=>Math.abs(299792458/2020407384335*1e9-MEAS.thoriumNm)>1]],
 ['dipole: declared a 5σ discovery',()=>N.checkDipole(5),['King et al. reported 4.1σ',()=>MEAS.dipoleSigma<5]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 5 is false: lunar ranging puts Dirac’s rate 953σ out',()=>(1/13.8e9-MEAS.llr)/MEAS.llrSig>100]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only at chance (about 10%)',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<0.15; }]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
