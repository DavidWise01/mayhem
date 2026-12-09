const N=require('/home/claude/mayhem/heisenberglib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,120));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['bound: the tent taken as the minimum shape',()=>N.checkBound(N.SHAPES.tent)],
 ['atom: Coulomb constant without 4π',()=>N.checkAtom(1/N.e0)],
 ['zero: ground state at ħω, not ½ħω',()=>N.checkZero(1)],
 ['wave: 50 keV for 50 eV',()=>N.checkWave(50000)],
 ['width: lifetime in µs',()=>N.checkWidth(1.596e-6)],
 ['nucleus: 5 Å for 5 fm',()=>N.checkNucleus(5e5)],
 ['centre: p built from a, not a†',()=>N.checkCentre(12,false)],
 ['pion: range of the atom (52.9 pm)',()=>N.checkPion(52917)],
 ['W: Z mass for W',()=>N.checkW(91.19)],
 ['casimir: 10 µm gap',()=>N.checkCasimir(1e-5)],
 ['tunnel: 10 eV wall',()=>N.checkTunnel(10)],
 ['mirror: 40 g mirror',()=>N.checkMirror(0.04)],
 ['ball: 145 kg ball',()=>N.checkBall(145)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); const t0=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t0,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
