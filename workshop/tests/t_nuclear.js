const N=require('/home/claude/mayhem/nuclearlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['density: radius constant 1.2 read as 2.1',()=>N.checkDensity(2.1)],
 ['iron: volume term 14 MeV',()=>N.checkIron(14)],
 ['peak: no asymmetry term',()=>N.checkPeak(0)],
 ['barrier: protons 20 fm apart',()=>N.checkBarrier(20)],
 ['valley: no neutron excess',()=>N.checkValley(0)],
 ['magic: nucleons without spin (one per state)',()=>N.checkMagic(1)],
 ['centre: U-238 split',()=>N.checkCentre(238)],
 ['uranium: 20 MeV per fission',()=>N.checkUranium(20)],
 ['dt: deuterium mass of hydrogen',()=>N.checkDT(1.00782503)],
 ['sun: luminosity a factor 10 low',()=>N.checkSun(3.828e25)],
 ['carbon: half-life 573 years',()=>N.checkCarbon(573)],
 ['oklo: 2 million years ago',()=>N.checkOklo(2e6)],
 ['limit: A = Z',()=>N.checkLimit(1)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
