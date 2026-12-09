const N=require('/home/claude/mayhem/ancientlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkNaming(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['imhotep: every slab the full base',()=>N.checkImhotep(true)],
 ['hemiunu: seked read upside down',()=>N.checkHemiunu(true)],
 ['shuruppak: 1/7 cut to three places',()=>N.checkShuruppak(true)],
 ['surveyor: adjacent sides averaged',()=>N.checkSurveyor(true)],
 ['enheduanna: sidereal month',()=>N.checkEnheduanna(27.321661)],
 ['sargonic: base 10',()=>N.checkSargonic(10)],
 ['gudea: product not lcm',()=>N.checkGudea(true)],
 ['shulgi: carry at 100',()=>N.checkShulgi(100)],
 ['reisner: tripling table',()=>N.checkReisner(3)],
 ['moscow: average of end areas',()=>N.checkMoscow('mean')],
 ['hammurabi: simple interest',()=>N.checkHammurabi(false)],
 ['ybc: x and 1/x averaged',()=>N.checkYBC(false)],
 ['ahmes: 1/n + 1/n',()=>N.checkAhmes(false)],
 ['naming: listeners never adopt',()=>N.checkNaming(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,140)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
