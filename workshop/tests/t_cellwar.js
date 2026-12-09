const N=require('/home/claude/mayhem/cellwarlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,400)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkWar(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['notation: a bar weighs 1',()=>N.checkNotation(1)],
 ['neon: a 7-mark shell',()=>N.checkNeon(7)],
 ['fibonacci: dots and triple bars',()=>N.checkFibonacci([1,3])],
 ['move: 2 to move',()=>N.checkMove(2)],
 ['nim: may take 3',()=>N.checkNim([1,2,3])],
 ['lanchester: linear law',()=>N.checkLanchester('linear')],
 ['roles: walker beats guard too',()=>N.checkRoles([[0,-1,1],[1,0,1],[-1,-1,0]])],
 ['reach: diagonal moves',()=>N.checkReach(true)],
 ['supply: diagonal links',()=>N.checkSupply(true)],
 ['glider: survive only on 2',()=>N.checkGlider([2])],
 ['immigration: births need 3 of one colour',()=>N.checkImmigration(false)],
 ['conserve: merge loses one',()=>N.checkConserve((a,b)=>a+b-1)],
 ['wander: a drift east',()=>N.checkWander(0.1)],
 ['war: sensing off',()=>N.checkWar(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
