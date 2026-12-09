const N=require('/home/claude/mayhem/ramanujanlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ console.log(n, (Date.now()-t), N[k]().slice(0,150)); }catch(e){ console.log(n,'FAIL',e.message); } }
const faults=[
 ['taxi: only one way needed',()=>N.checkTaxi(l=>N.taxicab(l).slice(1))],
 ['pi: 1104 not 1103',()=>N.checkPi(K=>{ const v=N.piSeries(K); return v*(1+1e-6); })],
 ['congruence: off-by-one array',()=>N.checkCongruence(n=>N.partitions(n).slice(1))],
 ['HR: n/3 inside root',()=>N.checkHR(n=>Math.exp(Math.PI*Math.sqrt(n/3))/(4*n*Math.sqrt(3)))],
 ['radical: 1+2 swapped',()=>N.checkRadical((x,d)=>N.radical(x+1,d))],
 ['hcn: sigma instead of d',()=>N.checkHCN(n=>N.hcn(n).filter(v=>v!==36))],
 ['LR: a starts at 1',()=>N.checkLR(n=>{ const m=new Uint8Array(n+1); for(let a=1;a*a<=n;a++) for(let b=a;a*a+b*b<=n;b++) m[a*a+b*b]=1; return m; })],
 ['tau: power 23',()=>N.checkTau(n=>N.tau(n,23))],
 ['ellipse: Ramanujan I passed off as II',()=>N.checkEllipse(N.ram1)],
 ['RR: mod 6',()=>N.checkRR(n=>N.rrCounts(n,6))],
 ['ramanujan primes: x/3',()=>N.checkRamPrimes(()=>N.ramPrimes(3000,3))],
 ['twelfth: drops the e^{-1/N}',()=>N.checkTwelfth(N2=>{ const q=Math.exp(-1/N2); return 1/(1-q)**2-N2*N2; })],
 ['cf: q not q^(1/5)',()=>N.checkCF((q,d)=>N.cfrac(q,d)/Math.pow(q,.2)*q)],
 ['termites: blind',()=>N.checkTermites(o=>N.termites(Object.assign({},o,{sense:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,70)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); const t=Date.now(); console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms');
