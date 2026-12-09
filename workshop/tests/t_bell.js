const N=require('/home/claude/mayhem/belllib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['classical: three settings each read as two',()=>N.checkClassical(3)],
 ['singlet: 60° read as 90°',()=>N.checkSinglet(60)],
 ['angles: Bob’s second at 90°',()=>N.checkAngles(90)],
 ['tsirelson: 10° grid too coarse to find the peak',()=>N.checkTsirelson(10)],
 ['malus: 45° read as 22.5°',()=>N.checkMalus(45)],
 ['nosignal: a box that leaks Alice’s setting to Bob',()=>N.checkNoSignal(0.2)],
 ['centre: visibility 0.6',()=>N.checkViolation(0.6)],
 ['centre: visibility 0.9',()=>N.checkViolation(0.9)],
 ['aspect: S = 2.07',()=>N.checkAspect(2.07)],
 ['delft: S = 2.04',()=>N.checkDelft(2.04)],
 ['light: 12.8 km',()=>N.checkLight(12.8)],
 ['teleport: qutrits read as qubits',()=>N.checkTeleport(3)],
 ['qkd: one-way rate 0.5',()=>N.checkQKD(0.5)],
 ['pr: bound claimed 3',()=>N.checkPR(3)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
