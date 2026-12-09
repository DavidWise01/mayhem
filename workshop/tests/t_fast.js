const N=require('/home/claude/mayhem/fastlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,230)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkFast(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['neutron: neutron weighs a proton',()=>N.checkNeutron(1.007276466621)],
 ['drip: no asymmetry term',()=>N.checkDrip(0)],
 ['race: cross-section 1000x too small',()=>N.checkRace(3e-20)],
 ['flood: 150 neutrons',()=>N.checkFlood(150)],
 ['excess: capture only while bound by 5 MeV',()=>N.checkExcess(5)],
 ['freeze: (no parameter) mass 130 as 131',()=>N.checkFreeze([131,195,197])],
 ['onlyfast: flood too small to pass lead',()=>N.checkOnlyFast(120)],
 ['u235: decay constants swapped',()=>N.checkU235(Math.LN2/4.468e9)],
 ['oklo: 1 billion years ago',()=>N.checkOklo(1.0e9)],
 ['left: U-238 half-life 1 Gyr',()=>N.checkLeft(1)],
 ['overshoot: only 180 neutrons',()=>N.checkOvershoot(180)],
 ['ye: 100 neutrons',()=>N.checkYe(100)],
 ['gold: flood of 180 (overshoots lead)',()=>N.checkGold(180)],
 ['fast: capture-or-decay by random',()=>N.checkFast(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
