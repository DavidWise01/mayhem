const N=require('/home/claude/mayhem/schrodingerlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,200)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
try{ console.log('S',N.checkCritic().slice(0,120));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['box: wall at 2 (wrong length unit)',()=>N.checkBox(2)],
 ['norm: explicit Euler, not Crank–Nicolson',()=>N.checkNorm(false)],
 ['spring: twice as stiff',()=>N.checkSpring(4)],
 ['balmer: no reduced-mass correction',()=>N.checkBalmer(1)],
 ['radial: helium-ion charge Z = 2',()=>N.checkRadial(2)],
 ['nodes: 2s polynomial for 3s',()=>N.checkNodes([2,-1,0.0001])],
 ['centre: e^(−r) for e^(−2r)',()=>N.checkCentre(1)],
 ['inside: within 2 a₀',()=>N.checkInside(2)],
 ['dot: 2 nm radius read as diameter',()=>N.checkDot(1e-9)],
 ['muon: electron mass for muon',()=>N.checkMuon(1)],
 ['positronium: reduced mass 1',()=>N.checkPositronium(1)],
 ['rydberg: n = 10',()=>N.checkRydberg(10)],
 ['helium: unshielded Z = 2',()=>N.checkHelium(2)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); const t0=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t0,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
