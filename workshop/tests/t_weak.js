const N=require('/home/claude/mayhem/weaklib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ try{ console.log(n, N[k]().slice(0,240)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,160));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['muon: G_F doubled',()=>N.checkMuon(2*1.1663788e-5)],
 ['wmass: α at zero energy, not at the W',()=>N.checkWmass(1/137.035999)],
 ['mixing: the Z mass for the W',()=>N.checkMixing(91.1876)],
 ['neutrinos: G_F 10% low',()=>N.checkNeutrinos(1.1663788e-5*0.9)],
 ['neutron: the muon mass for the electron',()=>N.checkNeutron(105.6583755)],
 ['pion: no helicity suppression (mass ratio to the zeroth power)',()=>N.checkPion(0)],
 ['centre: G_F in units of 10⁻⁶',()=>N.checkCentre(1.1663788e-6)],
 ['osc: the 1.267 factor dropped',()=>N.checkOsc(1)],
 ['numass: the solar Δm² as the heaviest',()=>N.checkNuMass(7.4e-5)],
 ['solar: one neutrino per helium',()=>N.checkSolar(53.46)],
 ['width: quarks with one colour',()=>N.checkWidth(1)],
 ['weakness: sin²θ_W = 1 (no mixing)',()=>N.checkWeakness(1)],
 ['earth: cross-section per nucleus of lead',()=>N.checkEarth(0.67e-38*207)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); try{ console.log(N.checkAll(U).slice(0,60)); }catch(e){ console.log('ALL FAIL',e.message); }
