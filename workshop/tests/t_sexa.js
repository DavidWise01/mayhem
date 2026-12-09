const N=require('/home/claude/mayhem/sexalib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,200)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('S',N.checkSilver(),Date.now()-t);}catch(e){console.log('S FAIL',e.message,Date.now()-t);}
const faults=[
 ['place: base 50',()=>N.checkPlace(n=>{ const ip=[]; let x=n; while(x>0){ ip.unshift(x%50); x=Math.floor(x/50); } return {ip}; })],
 ['reciprocals: 1/8 misremembered',()=>N.checkReciprocals(n=>{ const r=N.recip(n); if(n===8) r.fp=[7,20]; return r; })],
 ['ybc: decimal 1.4142',()=>N.checkYBC(1.4142)],
 ['plimpton: a non-regular row',()=>N.checkPlimpton(()=>N.plimpton(N.PQ.map((pq,i)=>i===4?[7,4]:pq)))],
 ['heron: average with 3 ÷ guess',()=>N.checkHeron((x0,n)=>{ let x=N.Q(x0[0],x0[1]); const o=[]; for(let i=0;i<n;i++){ const [a,b]=x; x=N.Q(a*a+3n*b*b,2n*a*b); o.push(x); } return o; })],
 ['hymns: 40 hymns',()=>N.checkHymns(40)],
 ['month: 29;30',()=>N.checkMonth(()=>29.5)],
 ['metonic: 8-year cycle',()=>N.checkMetonic(99,8)],
 ['ambiguity: readings 10 apart',()=>N.checkAmbiguity(d=>[-2,-1,0,1,2].map(k=>90*10**k))],
 ['divide: reciprocal of 7 faked',()=>N.checkDivide((a,b)=>b===7?N.Q(a,7):N.divide(a,b))],
 ['divisors: 48 claimed',()=>N.checkDivisors(48)],
 ['clock: 100-minute hours',()=>N.checkClock(100)],
 ['regular: base-10 primes passed off',()=>N.checkRegular([2,5])],
 ['silver: even splits',()=>N.checkSilver(o=>N.trade(Object.assign({},o,{fair:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,70)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
