const N=require('/home/claude/mayhem/foundlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,190)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
try{ console.log('S',N.checkCritic().slice(0,200));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['quantum: ħ for h',()=>N.checkQuantum(N.hb)],
 ['peak: classical law',()=>N.checkPeak('rj')],
 ['total: π to the 4th',()=>N.checkTotal(4)],
 ['catastrophe: Planck law (no catastrophe)',()=>N.checkCatastrophe('planck')],
 ['threshold: work function 3 eV',()=>N.checkThreshold(3)],
 ['bohr: ħ for h',()=>N.checkBohr(N.hb)],
 ['units: h for ħ',()=>N.checkUnits(N.h)],
 ['scale: proton radius in pm',()=>N.checkScale(0.8414e-12)],
 ['hole: radius GM/c²',()=>N.checkHole(1)],
 ['gap: LHC at 13.6 PeV',()=>N.checkGap(13600)],
 ['hawking: Earth mass',()=>N.checkHawking(5.97e24)],
 ['alpha: Planck charge doubled',()=>N.checkAlpha(2)],
 ['cmb: 3 K',()=>N.checkCMB(3)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,100)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
