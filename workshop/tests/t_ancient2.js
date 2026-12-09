const N=require('/home/claude/mayhem/ancient2lib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkKuramoto(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['amenemhet: straight-sided pot',()=>N.checkAmenemhet('cylinder')],
 ['senenmut: 360-day year',()=>N.checkSenenmut(360)],
 ['maya: largest part as common tick',()=>N.checkMaya('max')],
 ['hori: ramp as a block',()=>N.checkHori(true)],
 ['wu ding: eleven branches',()=>N.checkWuDing(11)],
 ['zhou: no tilt',()=>N.checkZhou(0)],
 ['hiram: π = 3',()=>N.checkHiram(3)],
 ['lagadha: 365-day years',()=>N.checkLagadha(365)],
 ['baudhayana: last term dropped',()=>N.checkBaudhayana(false)],
 ['nabonassar: star month for nodal',()=>N.checkNabonassar(27.321662)],
 ['thales: visible shadow only',()=>N.checkThales(false)],
 ['pythagoras: tempered fifth',()=>N.checkPythagoras(Math.pow(2,7/12))],
 ['hippocrates: semicircle radius 1',()=>N.checkHippocrates(1)],
 ['kuramoto: uncoupled',()=>N.checkKuramoto(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,140)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
