const N=require('/home/claude/mayhem/fusionlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['peak: kT 1 keV',()=>N.checkPeak(1)],
 ['react: fit constant ten times high',()=>N.checkReact(1.17302e-8)],
 ['brems: radiation ten times stronger',()=>N.checkBrems(5.35e-36)],
 ['orbit: field 0.53 T',()=>N.checkOrbit(0.53)],
 ['beta: density 10²¹',()=>N.checkBeta(1e21)],
 ['share: neutron given 3.5 MeV',()=>N.checkShare(3.5)],
 ['centre: reactivity ten times low',()=>N.checkLawson(1.17302e-10)],
 ['centre: reactivity ten times high',()=>N.checkLawson(1.17302e-8)],
 ['nif: 20.5 MJ of laser',()=>N.checkNIF(20.5)],
 ['iter: 500 MW of heating',()=>N.checkITER(500)],
 ['tritium: deuterium mass used',()=>N.checkTritium(2.01410178)],
 ['gram: 84 m³ plasma',()=>N.checkGram(84)],
 ['sun: core power density 2765 W/m³',()=>N.checkSun(2765)],
 ['pb: boron charge 1',()=>N.checkPB(1)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
