const N=require('/home/claude/mayhem/hawkinglib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,230)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,120));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['temp: 4π for 8π',()=>N.checkTemp(4)],
 ['kappa: 2GM for 4GM',()=>N.checkKappa(2)],
 ['unruh: π for 2π',()=>N.checkUnruh(1)],
 ['heat: positive sign',()=>N.checkHeat(1)],
 ['balance: CMB at 27.255 K',()=>N.checkBalance(27.255)],
 ['sun-hot: surface in °C (5499)',()=>N.checkSunHot(5499)],
 ['centre: G doubled',()=>N.checkCentre(2*N.G)],
 ['photons: mean energy 1 kT',()=>N.checkPhotons(1)],
 ['page: lifetime ∝ M² (like entropy)',()=>N.checkPage(2)],
 ['trans: log10 for ln',()=>N.checkTrans(Math.log10)],
 ['last: factor 512',()=>N.checkLast(512)],
 ['dumb: h for ħ',()=>N.checkDumb(1/Math.PI)],
 ['hum: peak at 1 kT',()=>N.checkHum(1)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
