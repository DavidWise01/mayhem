// probes: required
const N=require('/home/claude/mayhem/nulib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const MEAS={betaSpectrum:'continuous', neutronEndpointKeV:782, ibdDelayUs:200, reactorRateMeasured:true, waterMfpLy:23, solarFluxCm2s:6.4e10, homestakeSNU:2.56, modelSNU:7.6, skAsym:-0.296, skAsymErr:0.049, snoCC:1.76, snoNC:5.09, ssm:5.05, d21:7.5e-5, d31:2.5e-3, sn87SpreadS:13, katrinEV:0.45, desiSum:0.0642, junoDays:59, junoDesignDays:2190, kzHalfLifeYr:3.8e26, kzEvents0nu:0, chanceTop:0.10};
const faults=[
 ['pauli: a two-body decay',()=>N.checkPauli(2),['beta electrons come with a continuous spread of energies',()=>MEAS.betaSpectrum==='continuous'&&MEAS.neutronEndpointKeV>0]],
 ['reactor: the threshold read as mₙ − mₚ',()=>N.checkReactor(1.2933),['the detection needs the neutron and positron masses made from scratch: above 1.8 MeV',()=>MEAS.ibdDelayUs>0&&1.2933<1.8]],
 ['meanfree: a nuclear-sized cross-section (1 barn)',()=>N.checkMeanFreePath(1e-24),['reactor antineutrinos pass through about 23 light-years of water per interaction',()=>MEAS.waterMfpLy>1]],
 ['solar: one neutrino per helium nucleus',()=>N.checkSolarFlux(1),['the flux at Earth is about 6.4×10¹⁰ per cm² per second',()=>Math.abs(MEAS.solarFluxCm2s-6.357e10)/6.357e10<0.05]],
 ['homestake: measurement read as the prediction',()=>N.checkHomestake(7.6,7.6),['Homestake measured 2.56 SNU against 7.6 predicted',()=>MEAS.homestakeSNU/MEAS.modelSNU<0.5]],
 ['superk: no mixing',()=>N.checkSuperK(0),['Super-K measured an up/down asymmetry of −0.296',()=>Math.abs(MEAS.skAsym)/MEAS.skAsymErr>5]],
 ['sno: the total flux read as the electron-type flux',()=>N.checkSNO(1.76,1.76),['the all-flavour reaction counted 5.09×10⁶',()=>MEAS.snoNC/MEAS.ssm>0.8]],
 ['sno: no flavour change',()=>N.checkSNO(5.09,5.09),['the electron-only reaction counted 1.76×10⁶',()=>MEAS.snoCC/MEAS.snoNC<0.5]],
 ['massfloor: zero splittings',()=>N.checkMassFloor(0,0),['oscillations measure Δm²₃₁ = 2.5×10⁻³ eV²',()=>MEAS.d31>0&&MEAS.d21>0]],
 ['sn1987a: a 1 keV neutrino',()=>N.checkSN1987A(1000),['the burst lasted about 13 s',()=>MEAS.sn87SpreadS<60]],
 ['katrin: a limit below the floor',()=>N.checkKATRIN(0.01),['KATRIN’s limit is 0.45 eV',()=>MEAS.katrinEV>0.059]],
 ['cosmology: the ceiling read as a value near zero',()=>N.checkCosmology(0.001),['DESI DR2’s 95% cap is 0.0642 eV',()=>MEAS.desiSum>0.05]],
 ['ordering: declared determined',()=>N.checkOrdering(true),['JUNO has 59 days of data; its design reach for the ordering is about 6 years',()=>MEAS.junoDays<MEAS.junoDesignDays]],
 ['majorana: declared resolved',()=>N.checkMajorana(true),['KamLAND-Zen saw no neutrinoless decays: half-life above 3.8×10²⁶ yr',()=>MEAS.kzEvents0nu===0&&MEAS.kzHalfLifeYr>1e26]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: Super-K’s asymmetry is 6σ from zero',()=>Math.abs(MEAS.skAsym)/MEAS.skAsymErr>5]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only near chance',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<1.5*MEAS.chanceTop; }]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
