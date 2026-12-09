const N=require('/home/claude/mayhem/decaylib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,220)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['activity: radium half-life 16 years',()=>N.checkActivity(16)],
 ['alpha: hydrogen mass used for the alpha',()=>N.checkAlpha(1.00782503)],
 ['tunnel: polonium alpha at 4.954 MeV',()=>N.checkTunnel(4.954)],
 ['beta: helium-3 mass used for tritium',()=>N.checkBeta(3.01602932)],
 ['gamma: 1.332 keV read for MeV',()=>N.checkGamma(0.001332)],
 ['secular: radium half-life 16000 years',()=>N.checkSecular(16000)],
 ['centre: chain to lead-207',()=>N.checkChain(207)],
 ['centre: chain to lead-208',()=>N.checkChain(208)],
 ['zircon: uranium-235 half-life used',()=>N.checkZircon(7.04e8)],
 ['heat: the full 51.7 MeV kept, neutrinos ignored',()=>N.checkHeat(51.7)],
 ['radon: half-life in hours not days',()=>N.checkRadon(3.8235/24)],
 ['banana: 1400 g of potassium',()=>N.checkBanana(1400)],
 ['rtg: plutonium-239 half-life (24110 years)',()=>N.checkRTG(24110)],
 ['thorium: 8.355733 keV',()=>N.checkThorium(8355.733)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
