const N=require('/home/claude/mayhem/kelvinlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,560)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkArrow(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['zero: one dense gas, no extrapolation',()=>N.checkZero(false)],
 ['carnot: efficiency from Celsius',()=>N.checkCarnot('celsius')],
 ['jt: ideal gas',()=>N.checkJT(true)],
 ['earth: surface never cools',()=>N.checkEarth(false)],
 ['sun: contraction powers 4.6 Gyr',()=>N.checkSun(true)],
 ['squares: cable as a wave line',()=>N.checkSquares('wave')],
 ['tides: moon rhythm only',()=>N.checkTides(false)],
 ['circulation: loop fixed in space',()=>N.checkCirculation(false)],
 ['kh: no surface tension',()=>N.checkKH(0)],
 ['wake: shallow water',()=>N.checkWake(false)],
 ['droplet: flat surface',()=>N.checkDroplet(true)],
 ['negative: unbounded oscillators',()=>N.checkNegative(false)],
 ['third law: no internal field',()=>N.checkThirdLaw(0)],
 ['arrow: ring with no markers',()=>N.checkArrow(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
