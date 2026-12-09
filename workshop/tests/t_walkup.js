const N=require('/home/claude/mayhem/walkuplib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,250)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkWalk(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['arcs: a gap between arc I and II',()=>N.checkArcs([[1,119.5],[119.6,239.5],[239.51,360]])],
 ['pp: three hydrogens',()=>N.checkPP(3)],
 ['triple alpha: two alphas',()=>N.checkTripleAlpha(2)],
 ['ladder: steps of 2',()=>N.checkLadder(2)],
 ['wall: radius as A to the half',()=>N.checkWall(0.5)],
 ['slow: alpha decay never allowed',()=>N.checkSlow(1e9)],
 ['peaks: Ba-137 instead of Ba-138',()=>N.checkPeaks([[88,38],[137,56],[208,82]])],
 ['pu: one beta',()=>N.checkPu(1)],
 ['fission: no Coulomb term',()=>N.checkFission(Object.assign({},N.C,{aC:0}))],
 ['element 119: fill by n alone',()=>N.checkElement119('n')],
 ['next: model without the flattening',()=>N.checkNext(0)],
 ['island: N = 164 (the model\'s guess)',()=>N.checkIsland(114,164)],
 ['edge: Coulomb doubled',()=>N.checkEdge(Object.assign({},N.C,{aC:1.422}))],
 ['walk: steps chosen blind',()=>N.checkWalk(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
