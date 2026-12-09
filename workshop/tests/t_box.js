const N=require('/home/claude/mayhem/boxlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,380)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkToph(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['open box: cut a quarter',()=>N.checkOpenBox(a=>a/4)],
 ['least card: open box claimed a cube',()=>N.checkLeastCard(1)],
 ['nets: every hexomino folds',()=>N.checkNets(35)],
 ['particle: energy ∝ n',()=>N.checkParticle(n=>n)],
 ['birthday: naive pairs/365',()=>N.checkBirthday(n=>n*(n-1)/2/365)],
 ['gas: the 1/3 dropped',()=>N.checkGas((n,v2)=>n*v2)],
 ['box filter: variance w²/12',()=>N.checkBoxFilter((k,w)=>k*w*w/12)],
 ['euler brick: 3 × 4 × 12 claimed',()=>N.checkEulerBrick([3,4,12])],
 ['monty: one half',()=>N.checkMonty(.5)],
 ['shadow: average 1',()=>N.checkShadow(1)],
 ['cage: gap size claimed not to matter',()=>N.checkCage('same')],
 ['box count: dimension 2',()=>N.checkBoxCount(2)],
 ['ball box: ball claimed to fill π/4 always',()=>N.checkBallBox(n=>Math.PI/4)],
 ['toph: blind',()=>N.checkToph(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
