const N=require('/home/claude/mayhem/holelib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['horizon: ten suns read as one',()=>N.checkHorizon(10)],
 ['orbits: one sun read as ten',()=>N.checkOrbits(1)],
 ['tidal: one sun',()=>N.checkTidal(1)],
 ['clock: hovering at 1.5 r_s read as 2',()=>N.checkClock(1.5)],
 ['hawking: ten suns',()=>N.checkHawking(10)],
 ['entropy: two suns',()=>N.checkEntropy(2)],
 ['centre: final mass 65 (nothing radiated)',()=>N.checkMerger(65)],
 ['centre: final mass 32',()=>N.checkMerger(32)],
 ['chirp: 6.5 suns',()=>N.checkChirp(6.5)],
 ['arm: strain 10⁻²⁰',()=>N.checkArm(1e-20)],
 ['m87: a mass a thousand times too small',()=>N.checkM87(6.5e6)],
 ['sgra: S2 at 103 AU',()=>N.checkSgrA(103)],
 ['evaporate: ten suns',()=>N.checkEvaporate(10)],
 ['page: a quarter of the entropy',()=>N.checkPage(0.25)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
