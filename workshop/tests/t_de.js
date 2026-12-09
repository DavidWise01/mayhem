// probes: required
const N=require('/home/claude/mayhem/delib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const MEAS={H0planck:67.4, oldestStarsGyr:12, snFainterPct:25, firstPeakEll:220, rdMpc:147, OmegaM:0.315, OmegaL:0.685, sh0es:73.17, sh0esErr:0.86, planckErr:0.5, desiSig:3.1, desiSigMax:4.2, chanceTop:0.10};
const faults=[
 ['hubble: H₀ in km/s per kiloparsec',()=>N.checkHubble(67400),['H₀ is about 67–73 km/s per megaparsec',()=>MEAS.H0planck>50&&MEAS.H0planck<100]],
 ['slowing: matter that pushes',()=>N.checkSlowing(-1),['matter attracts: Ω_m = 0.315 > 0',()=>MEAS.OmegaM>0]],
 ['supernovae: no dark energy',()=>N.checkSupernovae(1,0),['distant supernovae came in about 25% fainter than a slowing universe predicts',()=>MEAS.snFainterPct>10]],
 ['flat: a curved universe',()=>N.checkFlat(0.315,false),['the first peak sits at ℓ ≈ 220',()=>Math.abs(MEAS.firstPeakEll-220)<20]],
 ['ruler: the sound horizon in kiloparsecs',()=>N.checkRuler(147000),['the ruler is about 147 Mpc',()=>MEAS.rdMpc<300]],
 ['turnover: no dark energy',()=>N.checkTurnover(1,0),['Ω_Λ = 0.685 is measured',()=>MEAS.OmegaL>0.3]],
 ['constant: Ω_Λ = 0',()=>N.checkConstant(0),['the background, supernovae and the ruler give Ω_Λ ≈ 0.685',()=>MEAS.OmegaL>0.3]],
 ['vacuum: the estimate equal to the measurement',()=>N.checkVacuum(1e122),['the measured Ω_Λ is 0.685, not 10¹²²',()=>MEAS.OmegaL<1]],
 ['age: matter only',()=>N.checkAge(1,0),['the oldest stars are about 12 billion years old',()=>MEAS.oldestStarsGyr>10]],
 ['tension: the ladder read as the background',()=>N.checkTension(67.4,67.4),['SH0ES measures 73.17 ± 0.86',()=>(MEAS.sh0es-MEAS.H0planck)/Math.hypot(MEAS.sh0esErr,MEAS.planckErr)>3]],
 ['desi: declared a 5σ discovery',()=>N.checkDESI(5.2),['DESI’s preference is 3.1σ, at most 4.2σ with supernovae',()=>MEAS.desiSigMax<5]],
 ['future: Ω_Λ read as 400 (a unit slip)',()=>N.checkFuture(400),['Ω_Λ = 0.685',()=>MEAS.OmegaL<1]],
 ['what: declared known',()=>N.checkWhat(true),['DESI’s hint is below 5σ',()=>MEAS.desiSigMax<5]],
 ['critic: no tests',()=>N.checkCritic(false),['claim 3 is false: Ω_Λ = 0.685 makes the expansion speed up',()=>MEAS.OmegaM/2-MEAS.OmegaL<0]],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),['blind agents sit on the richest tenth only near chance',()=>{ const R=U.lcg(77), food=U.synthFood(90,60,R), c=U.colony({W:90,H:60,food,N:400,R:U.lcg(6),sense:false}); for(let k=0;k<260;k++) c.step(); return c.stats().onTop<1.5*MEAS.chanceTop; }]],
 ['supernovae: dark energy halved',()=>N.checkSupernovae(0.315,0.1),['the supernovae are about 25% fainter, not a few percent',()=>MEAS.snFainterPct>15]],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
