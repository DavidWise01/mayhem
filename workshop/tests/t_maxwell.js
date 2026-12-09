const N=require('/home/claude/mayhem/maxwelllib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, Date.now()-t, N[k]().slice(0,200)); }catch(e){ console.log(n,'FAIL',e.message); } }
try{ console.log('S',N.checkCritic().slice(0,120));}catch(e){console.log('S FAIL',e.message);}
const faults=[
 ['coulomb: k without 4π',()=>N.checkCoulomb(1/N.e0)],
 ['ampere: μ₀ in gauss units (×10⁴)',()=>N.checkAmpere(N.m0*1e4)],
 ['faraday: ω = 50 not 2π·50',()=>N.checkFaraday(50)],
 ['gauss E: ε₀ doubled',()=>N.checkGaussE(2*N.e0)],
 ['gauss B: a magnetic pole hidden inside',()=>N.checkGaussB(1)],
 ['displacement: ε₀ for εr=2.2 dielectric',()=>N.checkDisplacement(2.2*N.e0)],
 ['centre: ε₀ in pF/m',()=>N.checkCentre(8.8541878128,N.m0)],
 ['impedance: ε₀ with 4π folded in',()=>N.checkImpedance(4*Math.PI*N.e0)],
 ['sunlight: 1361 kW/m²',()=>N.checkSunlight(1361e3)],
 ['blue: 1/λ² law',()=>N.checkBlue(2)],
 ['skin: resistivity of aluminium',()=>N.checkSkin(2.65e-8)],
 ['speeds: mass of O₂ for N₂',()=>N.checkSpeeds(31.998*N.u)],
 ['demon: ln 10 for ln 2',()=>N.checkDemon(Math.LN10)],
 ['critic: no tests',()=>N.checkCritic(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); const t0=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t0,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
