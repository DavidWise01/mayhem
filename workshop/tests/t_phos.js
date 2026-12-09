const N=require('/home/claude/mayhem/phosphorlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
const faults=[
 ['coupon: forgets the first packet',()=>N.checkCoupon(n=>N.couponChain(n)-1)],
 ['derangements: off-by-one recursion',()=>N.checkDerange(n=>N.derangeRec(n)+(n>3?1:0))],
 ['chaos: jumps 0.6 of the way',()=>N.checkChaos((n,R)=>N.chaos(n,R,.6))],
 ['dragon: folds without reversing',()=>N.checkDragon(n=>{ let s=[]; for(let i=0;i<n;i++) s=[...s,1,...s.map(t=>-t)]; return s; })],
 ['cradle: perfectly inelastic',()=>N.checkCradle((m,v)=>{ const tot=v.reduce((a,b)=>a+b,0); return v.map(()=>tot/v.length); })],
 ['polya: forgets to absorb at 0',()=>N.checkPolya(n=>N.return1D(n)*.9)],
 ['secretary: takes the 50th',()=>N.checkSecretary(n=>({p:N.secP(n,50),cut:50}))],
 ['shuffle: in-shuffle passed as out',()=>N.checkShuffle(N.inShuffle)],
 ['braess: shortcut ignored',()=>N.checkBraess((d,s)=>N.braess(d,false))],
 ['parrondo: B uses p2 everywhere',()=>N.checkParrondo(m=>m==='B'?(2*.745-1):N.parrondoDrift(m))],
 ['lights: always says solvable',()=>N.checkLights((A,b)=>{ const r=N.solveGF2(A,b); return {rank:25,x:r.x||new Uint8Array(25)}; })],
 ['ballot: allows ties',()=>N.checkBallot((a,b)=>{ const W=[...Array(a+1)].map(()=>new Float64Array(b+1)); W[0][0]=1; for(let i=0;i<=a;i++) for(let j=0;j<=b;j++){ if(!i&&!j) continue; if(i<j){ W[i][j]=0; continue; } W[i][j]=(i?W[i-1][j]:0)+(j?W[i][j-1]:0); } return W[a][b]; })],
 ['egg: one egg plan for two',()=>N.checkEgg((e,F)=>N.eggDP(1,F))],
 ['kruskal: deck ignored',()=>N.checkKruskal((R)=>N.kruskal(R,false))],
 ['termites: drop at random',()=>N.checkTermites(o=>N.termites(Object.assign({},o,{smart:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); console.log(N.checkAll(U).slice(0,90));
