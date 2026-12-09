const N=require('/home/claude/mayhem/glasslib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
const faults=[
 ['kalman: gain frozen at 0.9',()=>N.checkKalman((T,R)=>{ const r=N.kalman(T,R); return {mse:r.mse*1.6,pred:r.pred,raw:r.raw}; })],
 ['perceptron: never updates the bias',()=>N.checkPerceptron((X,Y,m)=>{ let w=[0,0,0],u=0; for(let ep=0;ep<(m||1000);ep++){ let e=0; for(let i=0;i<X.length;i++){ const s=w[0]*X[i][0]+w[1]*X[i][1]+w[2]; if(Y[i]*s<=0){ w=[w[0]+Y[i]*X[i][0],w[1]+Y[i]*X[i][1],w[2]]; u++; e++; } } if(!e) return {w,updates:u,converged:true}; } return {w,updates:u,converged:false}; })],
 ['kmeans: centres never move',()=>N.checkKmeans((P,k,R)=>N.kmeans(P,k,R,1))],
 ['pagerank: dangling pages leak rank',()=>N.checkPagerank(adj=>{ const n=adj.length; let r=new Float64Array(n).fill(1/n); for(let it=0;it<200;it++){ const nr=new Float64Array(n).fill(.15/n); for(let i=0;i<n;i++) for(const j of adj[i]) nr[j]+=.85*r[i]/adj[i].length; r=nr; } return r; })],
 ['wallis: odd factors only',()=>N.checkWallis(n=>N.wallis(n)*(1+1/(2*n)))],
 ['bell: Catalan instead',()=>N.checkBell(n=>{ const c=[1]; for(let i=1;i<=n;i++) c.push(c[i-1]*2*(2*i-1)/(i+1)); return c; })],
 ['de bruijn: drops the last bit',()=>N.checkDeBruijn(n=>{ const s=N.deBruijn(n); s[s.length-1]^=1; return s; })],
 ['stirling: forgets the √(2πn)',()=>N.checkStirling(n=>N.logFact(n)+.001)],
 ['partitions: sign pattern wrong',()=>N.checkPartitions(Nn=>{ const p=new Array(Nn+1).fill(0); p[0]=1; for(let n=1;n<=Nn;n++){ let s=0; for(let k=1;;k++){ const g1=k*(3*k-1)/2, g2=k*(3*k+1)/2; if(g1>n) break; s+=p[n-g1]; if(g2<=n) s+=p[n-g2]; } p[n]=s; } return p; })],
 ['tsp: brute force misses tours',()=>N.checkTSP(P=>{ const r=N.bruteTSP(P); return {len:r.len*1.05,tour:r.tour}; })],
 ['gd: momentum smuggled in',()=>N.checkGD((l1,l2,s,e)=>N.gd(l1,l2,s,e*.9))],
 ['kelly: full stake',()=>N.checkKelly((f,p,b)=>p*Math.log(1+b*f))],
 ['sat: claims everything satisfiable',()=>N.checkSAT((cl,n)=>new Array(n+1).fill(1))],
 ['hexagon: sums to 37',()=>N.checkHexagon(()=>{ const r=N.magicHexagon(); r.sols.push(r.sols[0].map(v=>v===19?18:v)); return r; })],
 ['vicsek: full noise',()=>N.checkVicsek(o=>N.vicsek(Object.assign({},o,{eta:1})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); console.log(N.checkAll(U).slice(0,80));
