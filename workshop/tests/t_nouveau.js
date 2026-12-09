const N=require('/home/claude/mayhem/nouveaulib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
const faults=[
 ['twins: counts p,p+2 with p+2 composite',()=>N.checkTwins((n)=>{ const s=N.sieve(n+2),o=[]; for(let p=3;p+2<n;p++) if(s[p]) o.push(p); return o; })],
 ['giant: ignores links',()=>N.checkGiant((n,c,R)=>N.giant(n,c/3,R))],
 ['platonic: miscounts faces',()=>N.checkPlatonic(V=>{ const r=N.countVEF(V); r.F+=1; return r; })],
 ['clt: sums 3 not 12',()=>N.checkCLT(R=>N.cltSample(R,3)*2)],
 ['bertrand: method 2 uses d squared',()=>N.checkBertrand((m,R)=>m===1?2*Math.sqrt(1-R())>Math.sqrt(3):N.bertrand(m,R))],
 ['gamma: off by one term',()=>N.checkGamma(n=>N.harmonicGap(n)+1/n)],
 ['ramsey: blind triangle test',()=>N.checkRamsey((n,c)=>n===6?c.slice(0,3).every(v=>v===c[0]):false)],
 ['farey: drops last fraction',()=>N.checkFarey(n=>N.farey(n).slice(0,-1))],
 ['marriage: identity matching',()=>N.checkMarriage(P=>Int32Array.from(P.map((_,i)=>i)))],
 ['resistor: wrong current',()=>N.checkResistor((M,a,b)=>N.gridR(M,a,b)*1.1)],
 ['lagrange: wrong mass ratio',()=>N.checkLagrange(()=>N.lagrange(0.02))],
 ['four squares: forgets zero',()=>N.checkFour(n=>N.r4(n)-1)],
 ['pick: forgets edge pins',()=>N.checkPick(H=>{ const r=N.pick(H); r.B=H.length; return r; })],
 ['ruin: fair-coin formula for all',()=>N.checkRuin((p,k,n)=>k/n)],
 ['sorting ants: random pick/drop',()=>N.checkSortAnts(o=>N.sortAnts(Object.assign({},o,{sense:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,90)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); console.log(N.checkAll(U).slice(0,120));
