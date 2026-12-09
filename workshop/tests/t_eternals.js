const N=require('/home/claude/mayhem/eternalslib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkHopfield(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['agm: t never updated',()=>N.checkAGM(false)],
 ['euler: real rate, not imaginary',()=>N.checkEuler(false)],
 ['draws: until the total passes 2',()=>N.checkDraws(2)],
 ['dottie: 2 cos x',()=>N.checkDottie(2)],
 ['gauss: e^(−x²/2)',()=>N.checkGauss(true)],
 ['khinchin: the golden ratio',()=>N.checkKhinchin('golden')],
 ['conway: seed 22',()=>N.checkConway('22')],
 ['kaprekar: five digits',()=>N.checkKaprekar(5)],
 ['alpha: h for ħ',()=>N.checkAlpha(false)],
 ['light: μ0 a thousand times too big',()=>N.checkLight(1.25663706212e-3)],
 ['rydberg: no proton recoil',()=>N.checkRydberg(false)],
 ['interval: Galilean observers',()=>N.checkInterval(true)],
 ['reversible: no XOR with the past',()=>N.checkReversible(false)],
 ['hopfield: random wiring',()=>N.checkHopfield(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
