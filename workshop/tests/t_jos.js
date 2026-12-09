const N=require('/home/claude/mayhem/josephsonlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,260)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('L',N.checkLattice(),Date.now()-t);}catch(e){console.log('L FAIL',e.message,Date.now()-t);}
const faults=[
 ['dc: I = Ic cos φ',()=>N.checkDC(Math.cos)],
 ['ac: e/h instead of 2e/h',()=>N.checkAC(N.e/N.h)],
 ['iv: V = R·I',()=>N.checkIV(i=>{ const c=i(0); return c>1?c:0; })],
 ['shapiro: no drive',()=>N.checkShapiro(idc=>N.meanV(()=>idc))],
 ['plasma: no tilt dependence',()=>N.checkPlasma(i=>1)],
 ['hysteresis: overdamped passed as underdamped',()=>N.checkHysteresis(bc=>N.retrap(.1))],
 ['squid: |cos 2πΦ|',()=>N.checkSQUID(ph=>2*Math.abs(Math.cos(2*Math.PI*ph)))],
 ['fraunhofer: no 1/Φ fall-off',()=>N.checkFraunhofer(ph=>Math.abs(Math.sin(Math.PI*ph)))],
 ['fluxon: 2 arctan',()=>N.checkFluxon(()=>({E:4,res:0}))],
 ['transmon: E_J/E_C = 1 passed off',()=>N.checkTransmon((EJ,EC,ng,K)=>N.levels(1,EC,ng,K))],
 ['gap: Δ = 2ωD e^(-1/λ) doubled',()=>N.checkGap(l=>2*N.gapT0(l))],
 ['inductance: no cos',()=>N.checkInductance((Ic,p)=>N.PHI0/(2*Math.PI*Ic))],
 ['sfq: fractional slips',()=>N.checkSFQ(a=>a*.7)],
 ['lattice: no repulsion',()=>N.checkLattice(o=>N.vortices(Object.assign({},o,{interact:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,70)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
