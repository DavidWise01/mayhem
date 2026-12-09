const N=require('/home/claude/mayhem/bigbanglib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['eta: baryon density ten times high',()=>N.checkEta(0.2237)],
 ['clock: g* = 10.75 after annihilation',()=>N.checkClock(10.75)],
 ['freeze: freeze-out at 0.08 MeV',()=>N.checkFreeze(0.08)],
 ['bottleneck: deuterium bound by 22.246 MeV',()=>N.checkBottleneck(22.246)],
 ['wait: neutron lifetime 87.84 s',()=>N.checkWait(87.84)],
 ['stop: helium mass of four protons',()=>N.checkStop(4*1.00782503)],
 ['centre: freeze-out at 2 MeV',()=>N.checkHelium(2)],
 ['centre: freeze-out at 0.4 MeV',()=>N.checkHelium(0.4)],
 ['recomb: ionisation energy 1.36 eV',()=>N.checkRecomb(1.36057)],
 ['wien: 27.255 K',()=>N.checkWien(27.255)],
 ['neutrino sea: one family',()=>N.checkNeutrinoSea(1)],
 ['atoms: Ω_m h² equal to Ω_b h²',()=>N.checkAtoms(0.02237)],
 ['families: 3 counted as an extra',()=>N.checkFamilies(3)],
 ['lithium: prediction equal to observation',()=>N.checkLithium(1.6e-10)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
