const N=require('/home/claude/mayhem/mendellib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,300)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkHardy(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['segregation: claims 2:1',()=>N.checkSegregation(2)],
 ['chi: tests against 2:1',()=>N.checkChi(2/3)],
 ['dihybrid: 1:1:1:1',()=>N.checkDihybrid([1,1,1,1])],
 ['punnett: dominance needs two copies',()=>N.checkPunnett((a,b)=>a&&b)],
 ['testcross: claims 3:1',()=>N.checkTestcross(.75)],
 ['trihybrid: two genes linked',()=>N.checkTrihybrid(1)],
 ['two-to-one: 100 offspring per plant',()=>N.checkTwoToOne(100)],
 ['fisher: 42 degrees of freedom',()=>N.checkFisher(42)],
 ['scatter: spread taken as n/4',()=>N.checkScatter(n=>n/4)],
 ['drift: fixation claimed 1/2',()=>N.checkDrift(()=>.5)],
 ['linkage: linear map',()=>N.checkLinkage(d=>Math.min(d,.5))],
 ['bell: one gene',()=>N.checkBell(1)],
 ['power: 60 seeds',()=>N.checkPower(60)],
 ['hardy: like mates like',()=>N.checkHardy(o=>N.population(Object.assign({},o,{mating:'assortative'})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
