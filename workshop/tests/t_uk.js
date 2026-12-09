const U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of U.CHECKS.concat([['E','checkEmergence'],['B','checkBridge'],['15','checkAll']])){ const t=Date.now(); try{ console.log('OK  ',n,k,U[k]().slice(0,150),'['+(Date.now()-t)+'ms]'); }catch(e){ console.log('FAIL',n,k,e.message,'['+(Date.now()-t)+'ms]'); } }
const bad={
 checkCoprime:null,
 checkMagic:()=>U.checkMagic(n=>{const M=U.magic(n);[M[0][0],M[0][1]]=[M[0][1],M[0][0]];return M;}),
 checkSorts:()=>U.checkSorts(a=>{const r=U.sorts(a);r.c.ins+=a.length>5?1:0;return r;}),
 checkPendWave:()=>U.checkPendWave(k=>U.pwLen(k)*(k===7?1.0001:1)),
 checkNewton:()=>U.checkNewton((x,y)=>{const r=U.newton(x,y,3);return r;}),
 checkMaze:()=>U.checkMaze((W,H,R)=>{const E=U.maze(W,H,R);E.push([0,W]);return E;}),
 checkDrum:()=>U.checkDrum((m,n)=>U.besselZero(m,n)+1e-6),
 checkEight:()=>U.checkEight(()=>U.threeBody(6.3)),
 checkRSA:()=>U.checkRSA({p:61n,q:53n,e:17n,d:2751n}),
 checkHuffman:()=>U.checkHuffman(fq=>{const c=U.huffman(fq);const k=Object.keys(c)[0];c[k]=c[k]+'0';return c;}),
 checkSIR:()=>U.checkSIR(R0=>U.sir(R0*1.05)),
 checkCatalan:()=>U.checkCatalan(n=>U.dyck(n)+(n>5?1:0)),
 checkDoppler:()=>U.checkDoppler((f,c,v,a)=>U.doppler(f,c,-v,a)),
 checkReiter:()=>U.checkReiter((Rad,st)=>{const R=U.reiter(Rad,st);R.s[R.idx.get('2,0')]+=1e-6;return R;}),
 checkEmergence:()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))),
 checkBridge:()=>U.checkBridge((R,dep)=>U.bridge(R,dep===0?0:0)),
};
let c=0,t=0; for(const [k,f] of Object.entries(bad)){ if(!f) continue; t++; try{ f(); console.log('MISSED',k); }catch(e){ c++; console.log('caught',k,'->',e.message.slice(0,80)); } } console.log('caught',c,'of',t);
