const N=require('/home/claude/mayhem/riemannlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,360)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkRepel(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['sums: midpoint error halves',()=>N.checkSums(2)],
 ['rearrange: always ln 2',()=>N.checkRearrange(true)],
 ['zeta: π²/8',()=>N.checkZeta(Math.PI*Math.PI/8)],
 ['euler: product 3/2',()=>N.checkEuler(1.5)],
 ['zeros: first at 14.0',()=>N.checkZeros(14.0)],
 ['prime count: x/ln x best',()=>N.checkPrimeCount('xlog')],
 ['cr: z̄ claimed analytic',()=>N.checkCR(N.fConj)],
 ['sphere: projected from the centre',()=>N.checkSphere(N.gnomonic)],
 ['holonomy: claimed flat',()=>N.checkHolonomy(true)],
 ['surface: √z back after one loop',()=>N.checkSurface(1)],
 ['shock: moves at the left speed',()=>N.checkShock((a,b)=>a)],
 ['lebesgue: decays as 1/n²',()=>N.checkLebesgue(2)],
 ['explicit: zeros left out',()=>N.checkExplicit(false)],
 ['repel: random points passed off',()=>N.checkRepel(false)],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,100)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
