const N=require('/home/claude/mayhem/chem3lib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,260)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkCompete(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['sodium: Madelung constant 1 (one neighbour)',()=>N.checkSodium(1)],
 ['magnesium: energy per mole of O2',()=>N.checkMagnesium(true)],
 ['aluminium: iron oxide sign flipped',()=>N.checkAluminium(824.2)],
 ['silicon: packed like a metal',()=>N.checkSilicon('fcc')],
 ['phosphorus: kcal read as kJ',()=>N.checkPhosphorus(1)],
 ['sulfur: five cells',()=>N.checkSulfur(5)],
 ['chlorine: one electron per Cl2',()=>N.checkChlorine(1)],
 ['argon: closure at 20',()=>N.checkArgon([10,20])],
 ['gibbs: entropy sign flipped',()=>N.checkGibbs(-1)],
 ['acid: vinegar as a strong acid',()=>N.checkAcid(false)],
 ['nernst: one electron',()=>N.checkNernst(1)],
 ['graham: speed as 1/mass',()=>N.checkGraham(false)],
 ['equilibrium: [HI] not squared',()=>N.checkEquilibrium(false)],
 ['compete: bond energy ignored',()=>N.checkCompete(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
