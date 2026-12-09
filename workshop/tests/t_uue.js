const N=require('/home/claude/mayhem/uuelib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,200)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
try{ console.log('S',N.checkCritic());}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['name: no elision',()=>N.checkName(false)],
 ['place: fill by shell number n',()=>N.checkPlace('n')],
 ['recipe: Cm-248 + Ti-50',()=>N.checkRecipe([['Cm-248',96,248,'Ti-50',22,50]])],
 ['barrier: no 2 fm skin, A to the half',()=>N.checkBarrier(-6)],
 ['rate: cross-section 1000 fb',()=>N.checkRate(1000)],
 ['target: half-life 33 days',()=>N.checkTarget(33)],
 ['relativity: switched off',()=>N.checkRelativity(false)],
 ['chain: alpha removes 1 proton',()=>N.checkChain(1)],
 ['120: Cf-249 + V-51',()=>N.checkNext120([['Cf-249',98,'V-51',23]])],
 ['period 8: g as l = 5',()=>N.checkPeriod8(5)],
 ['dirac: Bohr formula',()=>N.checkDirac(false)],
 ['fissility: Coulomb halved',()=>N.checkFissility(0.3555)],
 ['island: N = 184 already',()=>N.checkIsland(184)],
 ['critic: no tests, passes everything',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,110)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
