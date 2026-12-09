const N=require('/home/claude/mayhem/half7lib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkTraffic(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['hapu: no water',()=>N.checkHapu(0.55)],
 ['abu simbel: formula inverted',()=>N.checkAbuSimbel('wrong')],
 ['pylos: 10, 6, 5',()=>N.checkPylos([10,6,5])],
 ['ramesses vi: solar day for sidereal',()=>N.checkRamessesVI(86400)],
 ['king wen: five lines',()=>N.checkKingWen(5)],
 ['byblos: 22 signs as numerals',()=>N.checkByblos(22)],
 ['yajnavalkya: lengths scaled like area',()=>N.checkYajnavalkya('linear')],
 ['hesiod: no precession',()=>N.checkHesiod(0)],
 ['mul.apin: tilt 10°',()=>N.checkMulApin(10)],
 ['eupalinos: north sign flipped',()=>N.checkEupalinos(-1)],
 ['hippasus: pairs from (1, 2)',()=>N.checkHippasus([1,2])],
 ['theodorus: legs 1 and k',()=>N.checkTheodorus('wrong')],
 ['menaechmus: y² = 3ax',()=>N.checkMenaechmus(3)],
 ['traffic: no random braking',()=>N.checkTraffic(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,140)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
