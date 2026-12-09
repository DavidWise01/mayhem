const B=require('/home/claude/mayhem/bonelib.js');
for(const k of Object.keys(B).filter(k=>/^check/.test(k))){ const t=Date.now(); try{ console.log('OK  ',k,(Date.now()-t,''),B[k](),'['+(Date.now()-t)+'ms]'); }catch(e){ console.log('FAIL',k,e.message,'['+(Date.now()-t)+'ms]'); } }
const bad={
 checkLissajous:()=>B.checkLissajous(t=>B.lis(t,{a:3,b:4,c:7,px:0,py:0})),
 checkHopf:()=>B.checkHopf((th,ph,n)=>B.fiber(th,ph+.3,n)),
 checkChladni:()=>B.checkChladni((x,y,n,m)=>Math.sin(n*Math.PI*x)*Math.sin(m*Math.PI*y)-Math.sin(m*Math.PI*x)*Math.sin(n*Math.PI*y)),
 checkFourier:()=>B.checkFourier(P=>B.dft(P).slice(0,P.length-3)),
 checkKepler:()=>B.checkKepler((M,e)=>{let E=M;for(let i=0;i<3;i++)E=M+e*Math.sin(E);return E;}),
 checkPhyllo:()=>B.checkPhyllo(137.3*Math.PI/180),
 checkBrach:()=>B.checkBrach(c=>B.slide(c,9.81*1.01)),
 checkSlit:()=>B.checkSlit(x=>B.huygens(x,{lam:.5,d:5.3,a:1,L:2000})),
 checkSierp:()=>B.checkSierp(.45),
 checkHeat:()=>B.checkHeat((u,D,dt,dx)=>B.heatStep(u,D*1.05,dt,dx)),
};
for(const [k,f] of Object.entries(bad)){ try{ f(); console.log('MISSED',k); }catch(e){ console.log('caught',k,'->',e.message); } }
