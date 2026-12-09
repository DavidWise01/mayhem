const N=require('/home/claude/mayhem/dantelib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,460)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkFlock(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['terza: read as couplets',()=>N.checkTerza('couplet')],
 ['meter: no synalepha',()=>N.checkMeter(false)],
 ['threes: tercets with no closing line',()=>N.checkThrees(0)],
 ['zipf: letters for words',()=>N.checkZipf('letter')],
 ['heaps: tokens counted as kinds',()=>N.checkHeaps(false)],
 ['chance: shuffled letters',()=>N.checkChance(true)],
 ['fire/ice: cantos shuffled',()=>N.checkFireIce(true)],
 ['names: words shuffled',()=>N.checkNames(true)],
 ['florin: dross as dense as gold',()=>N.checkFlorin(19.32)],
 ['freeze: fixed heat drain',()=>N.checkFreeze('flux')],
 ['cone: straight cone for the funnel',()=>N.checkCone('cone')],
 ['giants: stress does not scale',()=>N.checkGiants('isometric')],
 ['centre: point-mass pull inside',()=>N.checkCentre('point')],
 ['flock: birds that never look',()=>N.checkFlock(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,110)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
