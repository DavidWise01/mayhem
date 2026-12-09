const N=require('/home/claude/mayhem/half6lib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkRPS(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['apollonius: reflect off the radius',()=>N.checkApollonius('radius')],
 ['hypsicles: (s−2) for (s−4)',()=>N.checkHypsicles('wrong')],
 ['sosigenes: 365-day year',()=>N.checkSosigenes(365)],
 ['heron: half base times side',()=>N.checkHeron('naive')],
 ['zhang heng: π = 3',()=>N.checkZhangHeng(3)],
 ['diophantus: straight-line guess',()=>N.checkDiophantus('line')],
 ['pappus: path of the outer edge',()=>N.checkPappus('edge')],
 ['sunzi: moduli 3, 6, 7',()=>N.checkSunzi([3,6,7])],
 ['zu: 22/7',()=>N.checkZu([22,7])],
 ['varahamihira: orders counted',()=>N.checkVarahamihira(true)],
 ['li chunfeng: circle as the whole square',()=>N.checkLiChunfeng(1)],
 ['alcuin: boat holds two',()=>N.checkAlcuin(2)],
 ['kindi: no counting',()=>N.checkKindi(false)],
 ['rps: everyone mixed',()=>N.checkRPS(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,140)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
