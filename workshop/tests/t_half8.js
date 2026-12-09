const N=require('/home/claude/mayhem/half8lib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkRBN(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const bad9=N.P322.map((r,i)=>i===8?[541,769]:r);
const faults=[
 ['sneferu: no bend',()=>N.checkSneferu(Math.atan(7/5)*180/Math.PI)],
 ['stonehenge: latitude ignored',()=>N.checkStonehenge(0)],
 ['ebla: marks counted as digits',()=>N.checkEbla('positional')],
 ['weni: 0.45 m cubit',()=>N.checkWeni(0.45)],
 ['pepi: annual counts',()=>N.checkPepi(1)],
 ['harappa: decimal weights',()=>N.checkHarappa([1,2,5,10,20,50,100])],
 ['asyut: solar day for sidereal',()=>N.checkAsyut(86400)],
 ['hekanakht: 300 ro to the hekat',()=>N.checkHekanakht(300)],
 ['susa: 0;57,30',()=>N.checkSusa([0,57,30])],
 ['plimpton: row 9 uncorrected (541)',()=>N.checkPlimpton(bad9)],
 ['ammisaduqa: a 365-day cycle',()=>N.checkAmmisaduqa(365)],
 ['leather roll: 1/10 + 1/40 = 1/9',()=>N.checkLeatherRoll([[[10,40],[1,9]]].concat(N.EMLR.slice(1)))],
 ['thutmose: shadow linear in hours',()=>N.checkThutmose('linear')],
 ['rbn: four inputs each',()=>N.checkRBN(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,140)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
