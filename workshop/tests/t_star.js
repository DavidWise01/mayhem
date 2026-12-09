const N=require('/home/claude/mayhem/starlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['peak: core at 1.57×10⁶ K',()=>N.checkSunPeak(1.57e6)],
 ['sensitivity: carbon (Z 6) read as the slow step',()=>N.checkSensitivity(6)],
 ['lifetime: brightness as M³',()=>N.checkLifetime(3)],
 ['eddington: 10 solar masses for the per-mass figure',()=>N.checkEddington(10)],
 ['beryllium: mass of two heliums exactly',()=>N.checkBeryllium(8.0052065)],
 ['hoyle: Hoyle’s own 7.68 MeV',()=>N.checkHoyle(7.68)],
 ['centre: 24.7 MeV per helium (neutrinos subtracted twice)',()=>N.checkOnion(24.7)],
 ['centre: 0 MeV per helium',()=>N.checkOnion(0)],
 ['chandra: one nucleon per electron (hydrogen)',()=>N.checkChandra(1)],
 ['collapse: radius 120 km',()=>N.checkCollapse(120)],
 ['density: radius 24 km',()=>N.checkDensity(24)],
 ['spin: radius 1200 km',()=>N.checkSpin(1200)],
 ['sn1987a: 1.2 MeV neutrinos',()=>N.checkSN1987A(1.2)],
 ['rprocess: 10²⁰ neutrons per cm³',()=>N.checkRprocess(1e20)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
