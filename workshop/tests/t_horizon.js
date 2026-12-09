const N=require('/home/claude/mayhem/horizonlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,200)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['radius: GM/c²',()=>N.checkRadius(1)],
 ['escape: GM/r',()=>N.checkEscape(1)],
 ['crossing: horizon GM/c²',()=>N.checkCrossing(1)],
 ['density: as 1/M',()=>N.checkDensity(1)],
 ['life: factor 512',()=>N.checkLife(512)],
 ['entropy: (area/2)',()=>N.checkEntropy(2)],
 ['centre: twice the Planck mass',()=>N.checkCentre(2*N.mP)],
 ['bits: (ln 10 for ln 2)',()=>N.checkBits(Math.LN10)],
 ['glow size: Wien b in mm',()=>N.checkGlowSize(2.897771955)],
 ['power: factor 1536',()=>N.checkPower(1536)],
 ['localise: horizon GM/c²',()=>N.checkLocalise(1)],
 ['today: factor 512',()=>N.checkToday(512)],
 ['shadow: distance in light-years as kpc',()=>N.checkShadow(4.297e6*N.Msun,8.277e3*9.4607e15)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
