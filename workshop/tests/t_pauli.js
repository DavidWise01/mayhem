const N=require('/home/claude/mayhem/paulilib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,210)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,120));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['antisym: + sign (bosons)',()=>N.checkAntisym(1)],
 ['spins: spin-1 for spin-½',()=>N.checkSpins(3)],
 ['shells: no spin (n²)',()=>N.checkShells(1)],
 ['noble: no spin factor',()=>N.checkNoble(1)],
 ['fermi: proton mass for electron',()=>N.checkFermi(1.67262192e-27)],
 ['heat: room temperature 3000 K',()=>N.checkHeat(3000)],
 ['centre: full angle, not half',()=>N.checkCentre(1)],
 ['pressure: factor 2/3 for 2/5',()=>N.checkPressure(2/3)],
 ['chandra: hydrogen star μ_e = 1',()=>N.checkChandra(1)],
 ['neutron: electron mass',()=>N.checkNeutron(N.me)],
 ['helium: ζ(3/2) → ζ(3)',()=>N.checkHelium(1.2021)],
 ['colour: symmetric colour',()=>N.checkColour(false)],
 ['without: Z = 1 (hydrogen)',()=>N.checkWithout(1)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
