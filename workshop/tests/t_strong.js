const N=require('/home/claude/mayhem/stronglib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['gluons: two colours',()=>N.checkGluons(2)],
 ['R: one colour',()=>N.checkR(1)],
 ['running: three flavours called five at 10 GeV',()=>N.checkRunning(10,3)],
 ['lambda: no quarks (pure gluon b₀ = 11)',()=>N.checkLambda(0)],
 ['string: tension in GeV/fm read as GeV²',()=>N.checkString(0.9)],
 ['scale: radius of a nucleus of lead',()=>N.checkScale(5.5)],
 ['centre: up quark at its own 2.16 GeV',()=>N.checkCentre(2160)],
 ['pion: condensate (100 MeV)³',()=>N.checkPion(100)],
 ['deuteron: the deuteron mass 1 MeV high',()=>N.checkDeuteron(1876.61294257)],
 ['plasma: 155 GeV for 155 MeV',()=>N.checkPlasma(155000)],
 ['multiplets: two flavours',()=>N.checkMultiplets(2)],
 ['omega: two steps past the Ξ*',()=>N.checkOmega(2)],
 ['top: width 0.142 GeV',()=>N.checkTop(0.142)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
