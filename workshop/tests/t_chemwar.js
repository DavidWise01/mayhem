const N=require('/home/claude/mayhem/chemwarlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,330)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkAssemble(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['hydrogen: O=O bond left out',()=>N.checkHydrogen(0)],
 ['helium: no screening (Z_eff = 2)',()=>N.checkHelium(2)],
 ['lithium: one H2 per lithium',()=>N.checkLithium(1)],
 ['beryllium: pairs squeezed to 90 degrees',()=>N.checkBeryllium([2,4,6])],
 ['boron: equal isotopes',()=>N.checkBoron(0.5)],
 ['carbon: five bonds allowed',()=>N.checkCarbon(5)],
 ['nitrogen: a double bond',()=>N.checkNitrogen(418)],
 ['oxygen: shared pairs counted once',()=>N.checkOxygen(1)],
 ['fluorine: chlorine\'s bond',()=>N.checkFluorine(242)],
 ['neon: [8] read as a closure',()=>N.checkNeon([0,2,8])],
 ['balance: TNT with 7 oxygens',()=>N.checkBalance(7)],
 ['hess: sign flipped',()=>N.checkHess(-1)],
 ['arrhenius: kJ read as J',()=>N.checkArrhenius(52.9)],
 ['assemble: valence ignored',()=>N.checkAssemble(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
