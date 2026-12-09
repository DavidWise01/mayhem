const L=require('/home/claude/mayhem/artlib.js'); const t0=Date.now();
for(const k of ['checkEllip','checkTheta','checkMandel','checkPeriods','checkJulia','checkDust','checkDC','checkShapiro']){ const s=Date.now(); try{ console.log('OK  ',k,(Date.now()-s)+'ms ·',L[k]()); }catch(e){ console.log('FAIL',k,e.message); } }
console.log('dust crit esc', L.jesc(0,0,-.84,.32,2000));
// planted faults, one per check (the check must throw)
const bad={
 checkEllip:()=>L.checkEllip((u,m)=>{const r=L.ellipj(u*1.0001,m);return r;}),
 checkTheta:()=>L.checkTheta((x,y,q)=>{const r=L.th3(x,y,q);return [r[0]+q**9*2,r[1]];}),
 checkMandel:()=>L.checkMandel((a,b,m)=>{let x=0,y=0,i=0;for(;i<m;i++){const x2=x*x,y2=y*y;if(x2+y2>256)break;y=2*x*y+b;x=x2-y2+a*1.02;}return i>=m?-1:i;}),
 checkPeriods:()=>L.checkPeriods((a,b)=>{const p=L.period(a,b);return p===4?2:p;}),
 checkJulia:()=>L.checkJulia(t=>[Math.cos(t)/2-Math.cos(2*t)/4.01,Math.sin(t)/2-Math.sin(2*t)/4]),
 checkDust:()=>L.checkDust([-.12,.75]),
 checkDC:()=>L.checkDC((i,o)=>L.avgV(i,o)*(i>1?1.03:1)),
 checkShapiro:()=>L.checkShapiro((i,o)=>L.avgV(i,Object.assign({},o,{iac:0}))),
};
for(const [k,f] of Object.entries(bad)){ try{ f(); console.log('MISSED',k); }catch(e){ console.log('caught',k,'->',e.message); } }
console.log('total', Date.now()-t0,'ms');
