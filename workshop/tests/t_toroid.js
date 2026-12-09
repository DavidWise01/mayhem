const N=require('/home/claude/mayhem/toroidlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,330)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkPatricia(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['ring: claimed to trap a charge',()=>N.checkRing(true)],
 ['vortex: Γ/(πd)',()=>N.checkVortex((G,d)=>G/(Math.PI*d))],
 ['hopf: claimed unlinked',()=>N.checkHopf(0)],
 ['safety: straight-tube rule',()=>N.checkSafety((R0,a,k,r)=>a/(R0*k))],
 ['clairaut: sin instead of cos',()=>N.checkClairaut('sin')],
 ['willmore: roundest at 2',()=>N.checkWillmore(2)],
 ['hoop: period of radius-long pendulum',()=>N.checkHoop((R,g)=>2*Math.PI*Math.sqrt(R/g))],
 ['betti: claimed sphere-like',()=>N.checkBetti([1,0,1])],
 ['kam: claimed rings survive at 1.2',()=>N.checkKAM(1.2)],
 ['doughnut: claimed same cooking',()=>N.checkDoughnut(true)],
 ['plasmid: writhe ignored',()=>N.checkPlasmid(true)],
 ['ripple: claimed 1/N',()=>N.checkRipple(true)],
 ['glider: home after 2N',()=>N.checkGlider(n=>2*n)],
 ['patricia: no measuring, no twist',()=>N.checkPatricia(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
