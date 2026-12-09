const N=require('/home/claude/mayhem/qedlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,230)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,200));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['alpha: ε₀ doubled',()=>N.checkAlpha(2*8.8541878128e-12)],
 ['exchange: a massive photon (m = 1)',()=>N.checkExchange(1)],
 ['thomson: proton mass',()=>N.checkThomson(1.67262192369e-27)],
 ['compton: angle 180°',()=>N.checkCompton(180)],
 ['mupair: 100 GeV',()=>N.checkMuPair(100)],
 ['radius: α²',()=>N.checkRadius(Math.pow(1/137.035999,2))],
 ['centre: series cut after two loops',()=>N.checkCentre(2)],
 ['centre: muon and tau loops forgotten',()=>N.checkCentre(5,false)],
 ['invert: target with the first loop only',()=>N.checkInvert(N.aRb/(2*Math.PI))],
 ['hyperfine: g_p = 2 (a bare Dirac proton)',()=>N.checkHyperfine(2)],
 ['positronium: α⁴',()=>N.checkPositronium(4)],
 ['running: at 10 GeV called the Z mass',()=>N.checkRunning(10)],
 ['field: muon mass',()=>N.checkField(1.883531627e-28)],
 ['horizon: today’s sky at 27 K',()=>N.checkHorizon(27.255)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); const t0=Date.now(); try{ console.log(N.checkAll(U).slice(0,60),Date.now()-t0,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
