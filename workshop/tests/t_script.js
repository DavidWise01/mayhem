const N=require('/home/claude/mayhem/scriptlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
const faults=[
 ['philosophers: ordered table reported as naive',()=>N.checkPhilosophers((n,o)=>N.philosophers(n,false))],
 ['byzantine: lieutenants trust the first message only',()=>N.checkByzantine((n,m,c,o,T,lie)=>N.OM(n,0,c,o,T,lie))],
 ['merkle: hash ignores the right child',()=>N.checkMerkle(s=>s.startsWith('node:')?N.sha256(s.slice(0,69)):N.sha256(s))],
 ['clocks: vector clock never merges on receive',()=>N.checkClocks((P,E,R)=>{ const ev=N.trace(P,E,R); ev.forEach(e=>{ if(e.from!==null){ e.vc=e.vc.map((v,i)=>i===e.p?v:0); } }); return ev; })],
 ['reservoir: keeps the last 5',()=>N.checkReservoir((n,k)=>[...Array(k)].map((_,i)=>n-1-i))],
 ['hll: no bias constant',()=>N.checkHLL(items=>N.hll(items)*1.39)],
 ['shuffle: naive swap',()=>N.checkShuffle(N.naiveShuffle)],
 ['union-find: union does nothing',()=>N.checkUnionFind(n=>({find:x=>x,union:()=>false,rank:new Uint8Array(n),depth:()=>0}))],
 ['bellman: stops one round early',()=>N.checkBellman((n,E,s)=>{ const d=new Float64Array(n).fill(Infinity); d[s]=0; for(let i=0;i<1;i++) for(const [a,b,w] of E) if(d[a]+w<d[b]) d[b]=d[a]+w; return {neg:false,d}; })],
 ['flow: one augmenting path only',()=>N.checkFlow((n,C,s,t)=>{ const prev=new Int32Array(n).fill(-1); prev[s]=s; const q=[s]; while(q.length&&prev[t]<0){ const u=q.shift(); for(let v=0;v<n;v++) if(prev[v]<0&&C[u][v]>0){ prev[v]=u; q.push(v); } } if(prev[t]<0) return 0; let b=Infinity; for(let v=t;v!==s;v=prev[v]) b=Math.min(b,C[prev[v]][v]); return b; })],
 ['hungarian: greedy row minimum',()=>N.checkHungarian(a=>{ const used=new Set(); let c=0; const as=[]; for(const r of a){ let b=-1; r.forEach((v,j)=>{ if(!used.has(j)&&(b<0||v<r[b])) b=j; }); used.add(b); as.push(b); c+=r[b]; } return {cost:c,as}; })],
 ['simplex: stops after one pivot',()=>N.checkSimplex((A,b,c)=>{ const r=N.simplex(A,b,c); return {x:r.x.map(v=>v*.9),val:r.val*.9}; })],
 ['count-min: one row only, takes max',()=>N.checkCountMin((st,w,d)=>N.countMin(st,20,1))],
 ['consistent: plain mod hashing',()=>N.checkConsistent(S=>k=>S[N.fnv(k)%S.length])],
 ['bak-sneppen: random species replaced',()=>N.checkBakSneppen(o=>N.bakSneppen(Object.assign({},o,{smart:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); console.log(N.checkAll(U).slice(0,80));
