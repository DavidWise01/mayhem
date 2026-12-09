const N=require('/home/claude/mayhem/diraclib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,300));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['gamma: γ0 with all + signs (no anticommuting)',()=>N.checkGamma(-1)],
 ['pauli: σy with the wrong sign',()=>N.checkPauli(-1)],
 ['g: α/π for α/2π',()=>N.checkG(N.alpha/Math.PI)],
 ['fine: α² for α⁴',()=>N.checkFine(2)],
 ['tremble: proton mass',()=>N.checkTremble(1.67262192369e-27)],
 ['pair: one mass only',()=>N.checkPair(1)],
 ['centre: β = γ0 with a sign broken',()=>N.checkCentre(-1)],
 ['anderson: momentum in GeV',()=>N.checkAnderson(63000)],
 ['annihilate: proton mass',()=>N.checkAnnihilate(1.67262192369e-27)],
 ['antiH: 1S–3S for 1S–2S',()=>N.checkAntiH(3)],
 ['monopole: n = 2 called the smallest',()=>N.checkMonopole(2)],
 ['asym: η = 6.1×10⁻⁹',()=>N.checkAsym(6.1e-9)],
 ['graphene: v_F = 10⁵',()=>N.checkGraphene(1e5)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
