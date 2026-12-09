const N=require('/home/claude/mayhem/qclib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['qubit: tilt read as 90°',()=>N.checkQubit(90)],
 ['interference: one Hadamard counted as two',()=>N.checkInterference(1)],
 ['exponential: 40 qubits',()=>N.checkExponential(40)],
 ['dj: 4 bits',()=>N.checkDJ(4)],
 ['grover: 4096 items',()=>N.checkGrover(4096)],
 ['noclone: orthogonal pair',()=>N.checkNoClone(0.5)],
 ['centre: a = 14 ≡ −1, only the trivial factor',()=>N.checkShor(14)],
 ['centre: a = 1, period 1, no half-period',()=>N.checkShor(1)],
 ['threshold: physical error 3×10⁻³',()=>N.checkThreshold(3e-3)],
 ['coherence: 10 μs',()=>N.checkCoherence(10)],
 ['pileup: fidelity 0.99',()=>N.checkPileup(0.99)],
 ['aes: 256-bit key',()=>N.checkAES(256)],
 ['atoms: 30 qubits',()=>N.checkAtoms(30)],
 ['supremacy: 2000 s',()=>N.checkSupremacy(2000)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
