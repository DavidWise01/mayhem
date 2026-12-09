const P=require('/home/claude/mayhem/plateslib.js');
for(const [n,k] of P.CHECKS.concat([['XIV','checkAll']])){ const t=Date.now(); try{ console.log('OK  ',n,k,P[k](),'['+(Date.now()-t)+'ms]'); }catch(e){ console.log('FAIL',n,k,e.message); } }
const bad={
 checkPascal:()=>P.checkPascal(n=>{const r=P.pascalRow(n); if(r.length>2) r[1]=r[1]+1n; return r;}),
 checkCollatz:()=>P.checkCollatz(n=>{let s=0;while(n!==1&&s<5000){n=n%2?3*n+3:n/2;s++;}return n===1?s:-1;}),
 checkUlam:()=>P.checkUlam(n=>{const p=P.ulamXY(n);return n===50?[p[0]+1,p[1]]:p;}),
 checkRoots:()=>P.checkRoots(n=>P.roots(n).map(([x,y],k)=>k===1?[x*1.001,y]:[x,y])),
 checkBuffon:()=>P.checkBuffon((N,R)=>P.buffon(N,R)*1.02),
 checkFib:()=>P.checkFib(n=>{const F=P.fibs(n);F[45]+=1n;return F;}),
 checkSprings:()=>P.checkSprings((a,b)=>{const r=P.springs(a,b);return {w:r.w*1.01,dE:r.dE};}),
 checkBeats:()=>P.checkBeats((f1,f2,t)=>2*Math.cos(2*Math.PI*(f1-f2)*t)),
 checkRainbow:()=>P.checkRainbow((n,k)=>P.bow(1.36,k)),
 checkLV:()=>P.checkLV((x,y,T,dt)=>P.lv(x,y,T,(dt||.005)*20)),
 checkWalk:()=>P.checkWalk((W,N,R)=>P.walks(W,N*1.2|0,R)),
 checkGalton:()=>P.checkGalton((B,r,R)=>P.galton(B,r,()=>R()*.97)),
 checkMobius:()=>P.checkMobius((u,v)=>[(1+v/2*Math.cos(u))*Math.cos(u),(1+v/2*Math.cos(u))*Math.sin(u),v/2*Math.sin(u)]),
};
let c=0; for(const [k,f] of Object.entries(bad)){ try{ f(); console.log('MISSED',k); }catch(e){ c++; console.log('caught',k,'->',e.message.slice(0,90)); } } console.log('caught',c,'of',Object.keys(bad).length);
