const N=require('/home/claude/mayhem/ancient3lib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkIsing(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['eudoxus: spheres turn the same way',()=>N.checkEudoxus(false)],
 ['aristarchus: sine for cosine',()=>N.checkAristarchus('sin')],
 ['hipparchus: π = 3',()=>N.checkHipparchus(3)],
 ['antikythera: 128 teeth',()=>N.checkAntikythera(128)],
 ['liu xin: no widening',()=>N.checkLiuXin(0)],
 ['menelaus: last ratio inverted',()=>N.checkMenelaus('wrong')],
 ['ptolemy: points off the circle',()=>N.checkPtolemy(false)],
 ['liu hui: sides simply halved',()=>N.checkLiuHui(true)],
 ['theon: base 10',()=>N.checkTheon(10)],
 ['hypatia: projected straight down',()=>N.checkHypatia('ortho')],
 ['aryabhata: radius 3600',()=>N.checkAryabhata(3600)],
 ['brahmagupta: not in a circle',()=>N.checkBrahmagupta(false)],
 ['bede: four-day week',()=>N.checkBede(4)],
 ['ising: too hot everywhere',()=>N.checkIsing(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,140)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
