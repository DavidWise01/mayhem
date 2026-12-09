const O=require('/home/claude/mayhem/oplib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of O.CHECKS.concat([['S','checkSchelling']])){ const t=Date.now(); try{ console.log('OK  ',n,k,O[k]().slice(0,140),'['+(Date.now()-t)+'ms]'); }catch(e){ console.log('FAIL',n,k,e.message,'['+(Date.now()-t)+'ms]'); } }
try{ const t=Date.now(); console.log('OK   15', O.checkAll(U).slice(0,120),'['+(Date.now()-t)+'ms]'); }catch(e){ console.log('FAIL 15',e.message); }
const bad={
 checkGoldbach:()=>O.checkGoldbach((n,s)=>n===9998?0:O.G(n,s)),
 checkPi:()=>O.checkPi(n=>{const d=O.spigot(n);return d.slice(0,200)+(d[200]==='9'?'0':'9')+d.slice(201);}),
 checkTraffic:()=>O.checkTraffic((L,r,s,R)=>{const x=O.traffic(L,r,s,R);x.flow*=1.01;return x;}),
 checkPacking:()=>O.checkPacking((t,M)=>O.packDensity(t,M)*(t==='hex'?.99:1)),
 checkMonty:()=>O.checkMonty(()=>({stay:.5,sw:.5})),
 checkBirthday:()=>O.checkBirthday(n=>{let q=1;for(let i=0;i<n;i++)q*=(366-i)/366;return 1-q;}),
 checkWigner:()=>O.checkWigner(A=>O.eig(A).map(x=>x*1.1)),
 checkEuler:()=>O.checkEuler((t,N)=>{const r=O.fresnel(t,N);return [r[0]*1.001,r[1]];}),
 checkString:()=>O.checkString((N,st)=>O.string(N,st+1)),
 checkJosephus:()=>O.checkJosephus((n,k)=>O.josephus(n,k===2?2:2)),
 checkPtree:()=>O.checkPtree((l,a)=>O.ptree(l,a).map((v,i)=>i===5?v*1.0001:v)),
 checkTorricelli:()=>O.checkTorricelli((h,k)=>O.drain(h,k*1.01)),
 checkSimpson:()=>O.checkSimpson({A:{small:[81,87],large:[192,263]},B:{small:[234,270],large:[55,80*0+50]}}),
 checkSchelling:()=>O.checkSchelling((L,t,R)=>O.schelling(L,0,R)),
};
let c=0; for(const [k,f] of Object.entries(bad)){ try{ f(); console.log('MISSED',k); }catch(e){ c++; console.log('caught',k,'->',e.message.slice(0,80)); } } console.log('caught',c,'of',Object.keys(bad).length);
