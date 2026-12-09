const N=require('/home/claude/mayhem/half5lib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkSpirals(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['uqlidisi: base 3',()=>N.checkUqlidisi(3)],
 ['biruni: height over dip',()=>N.checkBiruni('flat')],
 ['khazini: densities averaged by weight',()=>N.checkKhazini('density')],
 ['sharaf: threshold b³/27',()=>N.checkSharaf(1/27)],
 ['zhu: no shift between digits',()=>N.checkZhu(false)],
 ['madhava: no correction',()=>N.checkMadhava(0)],
 ['chuquet: arithmetic mean',()=>N.checkChuquet('mean')],
 ['bombelli: real cube roots only',()=>N.checkBombelli(false)],
 ['huygens: one counter each',()=>N.checkHuygens(1)],
 ['euler: n − 1 for φ(n)',()=>N.checkEuler('fermat')],
 ['hamilton: commuting product',()=>N.checkHamilton(true)],
 ['fisher: cups as coin tosses',()=>N.checkFisher('coin')],
 ['appel-haken: three colours',()=>N.checkAppelHaken(3)],
 ['spirals: no recovery time',()=>N.checkSpirals(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,140)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
