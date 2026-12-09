const N=require('/home/claude/mayhem/unifylib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkSandpile(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['mandel: escape radius 1',()=>N.checkMandel(1)],
 ['feigenbaum: guesses never solved',()=>N.checkFeigenbaum(false)],
 ['julia: five iterations only',()=>N.checkJulia(5)],
 ['josephson: no microwaves',()=>N.checkJosephson(0)],
 ['saha: Boltzmann factor alone',()=>N.checkSaha(false)],
 ['jacobi: frame turning left out',()=>N.checkJacobi(false)],
 ['jacobi space: no rotations',()=>N.checkJacobiSpace(false)],
 ['equal: h in place of ħ',()=>N.checkEqual(N.h)],
 ['mercury: Newton only',()=>N.checkMercury(false)],
 ['hawking: entropy as volume',()=>N.checkHawking('volume')],
 ['bell: local hidden plan passed as quantum',()=>N.checkBell(false)],
 ['bridge: flat space',()=>N.checkBridge(false)],
 ['together: no Boltzmann k',()=>N.checkTogether(false)],
 ['sandpile: no passing grains',()=>N.checkSandpile(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
