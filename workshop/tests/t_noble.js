const N=require('/home/claude/mayhem/noblelib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,600)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkCondense(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['helium: weighed as nitrogen',()=>N.checkHelium(28)],
 ['neon: Paschen without the ln ln term',()=>N.checkNeon(true)],
 ['argon: no branching (all decays to argon)',()=>N.checkArgon(5.543e-10)],
 ['krypton: a tenth of the waves',()=>N.checkKrypton(165076.373)],
 ['xenon: krypton ions',()=>N.checkXenon(83.798)],
 ['radon: radon that never decays',()=>N.checkRadon(false)],
 ['oganesson: fill by n alone',()=>N.checkOganesson('n')],
 ['hydrogen: proton g-factor 2',()=>N.checkHydrogen(2)],
 ['fluorine: no square root',()=>N.checkFluorine(false)],
 ['chlorine: equal isotopes',()=>N.checkChlorine(0.5)],
 ['bromine: kJ read as J',()=>N.checkBromine(29.96)],
 ['iodine: half-lives added',()=>N.checkIodine('sum')],
 ['astatine: no branching',()=>N.checkAstatine(1)],
 ['condense: attraction off',()=>N.checkCondense(true)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,120)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
