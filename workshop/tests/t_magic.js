const N=require('/home/claude/mayhem/magiclib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,240)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkFall(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['chain: 27 x 2 taken as 52',()=>N.checkChain(52)],
 ['oscillator: no degeneracy',()=>N.checkOscillator(false)],
 ['spin-orbit: switched off',()=>N.checkSpinOrbit(0)],
 ['doubly: 40 counted as magic, 28 not',()=>N.checkDoubly([2,8,20,40,50,82,126])],
 ['spins: no spin-orbit',()=>N.checkSpins(false)],
 ['binding: no surface term',()=>N.checkBinding(Object.assign({},N.C,{aS:0}))],
 ['valley: no asymmetry term',()=>N.checkValley(0)],
 ['peak: Coulomb ten times too strong',()=>N.checkPeak(Object.assign({},N.C,{aC:7.11}))],
 ['radius: A to the half',()=>N.checkRadius(0.5)],
 ['thorium: alphas weigh 2',()=>N.checkThorium(2)],
 ['Q: five alphas',()=>N.checkQ(5)],
 ['two magics: spin-orbit off',()=>N.checkTwoMagics(0)],
 ['fissility: surface and Coulomb swapped',()=>N.checkFissility(true)],
 ['fall: decays chosen blind',()=>N.checkFall(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
