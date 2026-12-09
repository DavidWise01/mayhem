const P=require('/home/claude/mayhem/poplib.js');
for(const [n,k] of P.CHECKS.concat([['14','checkAll']])){ const t=Date.now(); try{ console.log('OK  ',n,k,P[k](),'['+(Date.now()-t)+'ms]'); }catch(e){ console.log('FAIL',n,k,e.message,'['+(Date.now()-t)+'ms]'); } }
const bad={
 checkLife:()=>P.checkLife((g,W,H)=>{const n=P.life(g,W,H);n[0]^=1;return n;}),
 checkKuramoto:()=>P.checkKuramoto((N,K,g,R)=>P.kuramoto(N,K*.5,g,R)),
 checkDijkstra:()=>P.checkDijkstra((n,E,s)=>{const d=P.dijkstra(n,E,s);d[n-1]+=.5;return d;}),
 checkLsys:()=>P.checkLsys((a,r,n)=>P.lsys(a,{X:'F[+X]FX',F:'FF'},n)),
 checkLloyd:()=>P.checkLloyd((S,R,it)=>{const r=P.lloyd(S,R,it);r.E[r.E.length-1]*=1.02;return r;}),
 checkFlock:()=>P.checkFlock((N,R,a)=>P.flock(N,R,a*0.02,60)),
 checkBezier:()=>P.checkBezier((Q,t)=>P.casteljau(Q,t*t)),
 checkHilbert:()=>P.checkHilbert((n,d)=>{const p=P.d2xy(n,d);return d===5?[p[1],p[0]]:p;}),
 checkPerc:()=>P.checkPerc((L,p,R)=>P.spans(L,p+.15,R)),
 checkIsing:()=>P.checkIsing((L,T,R,s)=>P.ising(L,T*1.4,R,s)),
 checkGibbs:()=>P.checkGibbs((x,N)=>{let s=0;for(let k=1;k<=N;k+=2)s+=Math.sin(k*x)/k*Math.exp(-k/400);return 4/Math.PI*s;}),
 checkFermat:()=>P.checkFermat((A,B,v1,v2)=>P.fastest(A,B,v2,v1)),
 checkBenford:()=>P.checkBenford(N=>{const c=new Array(10).fill(0);for(let n=1;n<=N;n++)c[1+(n%9)]++;return c;}),
};
let c=0; for(const [k,f] of Object.entries(bad)){ try{ f(); console.log('MISSED',k); }catch(e){ c++; console.log('caught',k,'->',e.message.slice(0,80)); } } console.log('caught',c,'of 13');
