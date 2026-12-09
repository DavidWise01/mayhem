const N=require('/home/claude/mayhem/casimirlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,520)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkGather(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['zero point: classical oscillator',()=>N.checkZeroPoint(false)],
 ['modes: no free-space subtraction',()=>N.checkModes(false)],
 ['pressure: 1/a² law',()=>N.checkPressure(2)],
 ['scale: self-similar at every gap at room temperature',()=>N.checkScale(true)],
 ['catastrophe: Planck cut-off matches dark energy',()=>N.checkCatastrophe(true)],
 ['degeneracy: 1/r law spoiled',()=>N.checkDegeneracy(0.05)],
 ['correspond: jump of two',()=>N.checkCorrespond(2)],
 ['crack: radiation ∝ 1/r',()=>N.checkCrack(1)],
 ['fractal: smooth path',()=>N.checkFractal(true)],
 ['polder: no retardation',()=>N.checkPolder(false)],
 ['stiction: 1/d² pull',()=>N.checkStiction(2)],
 ['sphere: pressure × projected disk',()=>N.checkSphere('disk')],
 ['third: period ∝ n²',()=>N.checkThird(2)],
 ['gather: transparent walkers passed off',()=>N.checkGather(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
