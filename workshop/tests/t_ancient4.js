const N=require('/home/claude/mayhem/ancient4lib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkPercolation(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['khwarizmi: add b² not (b/2)²',()=>N.checkKhwarizmi(false)],
 ['thabit: 2 in place of 3',()=>N.checkThabit(2)],
 ['abul-wafa: interpolate from 0 to 3/4°',()=>N.checkAbulWafa(0,0.75)],
 ['khayyam: 8 in 32 (Julian)',()=>N.checkKhayyam(8,32)],
 ['bhaskara: checked in floating point',()=>N.checkBhaskara(false)],
 ['tusi: circle a third the size',()=>N.checkTusi(3)],
 ['oresme: squares not ones',()=>N.checkOresme(2)],
 ['kashi: only 20 doublings',()=>N.checkKashi(20)],
 ['tartaglia: minus in the root',()=>N.checkTartaglia(-1)],
 ['napier: both points steady',()=>N.checkNapier(false)],
 ['bernoulli: 255 draws',()=>N.checkBernoulli(255)],
 ['gauss: sign left out',()=>N.checkGauss(false)],
 ['poincare: cubic terms dropped',()=>N.checkPoincare(false)],
 ['percolation: board too sparse',()=>N.checkPercolation(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,140)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
