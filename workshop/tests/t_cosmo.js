const N=require('/home/claude/mayhem/cosmolib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['hubble: Hubble’s own 500',()=>N.checkHubble(500)],
 ['critical: H₀ 6.74',()=>N.checkCritical(6.74)],
 ['stretch: z = 1.432',()=>N.checkStretch(1.432)],
 ['equality: matter ten times thinner',()=>N.checkEquality(0.0315)],
 ['accel: matter 1, no dark energy',()=>N.checkAccel(1)],
 ['onset: matter 0.5',()=>N.checkOnset(0.5)],
 ['centre: SH0ES H₀ 73.04 in the Planck model',()=>N.checkAge(73.04)],
 ['centre: H₀ 6.74',()=>N.checkAge(6.74)],
 ['horizon: CMB at z = 11',()=>N.checkHorizon(11)],
 ['earliest: z = 1.432',()=>N.checkEarliest(1.432)],
 ['supernova: z = 0.05',()=>N.checkSupernova(0.05)],
 ['vacuum: ħ ten times larger',()=>N.checkVacuum(1.054571817e-33)],
 ['future: matter 0.5',()=>N.checkFuture(0.5)],
 ['tension: ladder equal to the CMB',()=>N.checkTension(67.4)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
