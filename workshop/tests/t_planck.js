const N=require('/home/claude/mayhem/plancklib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
const faults=[
 ['units: h in place of ħ',()=>N.checkUnits(N.h)],
 ['stefan: classical law',()=>N.checkStefan('rj')],
 ['wien: classical law',()=>N.checkWien('rj')],
 ['oscillator: smooth energy',()=>N.checkOscillator(false)],
 ['cmb: classical photon count',()=>N.checkCMB(2.7255,'rj')],
 ['sun: temperature in Celsius',()=>N.checkSun(5772-273.15)],
 ['meet: no quantum',()=>N.checkMeet(false)],
 ['1899: ħ for his b',()=>N.checkPlanck1899(true)],
 ['body: Planck time without c',()=>N.checkBody(false)],
 ['glow: skin in Celsius',()=>N.checkGlow(33)],
 ['smallest: no gravity',()=>N.checkSmallest(false)],
 ['evaporate: loss ∝ 1/M',()=>N.checkEvaporate('wrong')],
 ['box: h in place of ħ',()=>N.checkBox(N.h)],
 ['share: oscillators that never trade',()=>N.checkShare(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],

];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
