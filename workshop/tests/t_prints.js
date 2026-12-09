const P=require('/home/claude/mayhem/printslib.js');
for(const [n,k] of P.CHECKS.concat([['14','checkAll']])){ const t=Date.now(); try{ console.log('OK  ',n,k,P[k](),'['+(Date.now()-t)+'ms]'); }catch(e){ console.log('FAIL',n,k,e.message); } }
const bad={
 checkFourbar:()=>P.checkFourbar((th,L)=>{const r=P.fourbar(th,L);if(r)r.B=[r.B[0]*1.001,r.B[1]];return r;}),
 checkInvolute:()=>P.checkInvolute((t,rb)=>[rb*(Math.cos(t)+t*Math.sin(t)),rb*(Math.sin(t)-.98*t*Math.cos(t))]),
 checkChain:()=>P.checkChain(a=>({y:x=>.95*a*(Math.cosh(x/a)-Math.cosh(1/a)),L:2*a*Math.sinh(1/a)})),
 checkTruss:()=>P.checkTruss(()=>{const T=P.truss();T.x[2]*=1.01;return T;}),
 checkEuler:()=>P.checkEuler((n,k)=>P.buckle(n,k)*(k===1?1.01:1)),
 checkGeneva:()=>P.checkGeneva(n=>{const G=P.geneva(n),C=G.C*1.05;G.beta=th=>Math.atan2(Math.sin(th),C-Math.cos(th));return G;}),
 checkDamp:()=>P.checkDamp((z,w)=>P.damp(z*1.03,w)),
 checkJoukowski:()=>P.checkJoukowski((zr,zi)=>P.dFdz(zr,zi,Object.assign({},P.JK,{G:P.JK.G*1.02}))),
 checkHanoi:()=>P.checkHanoi(n=>{const M=P.hanoi(n);if(M.length>2)[M[1],M[2]]=[M[2],M[1]];return M;}),
 checkPlanet:()=>P.checkPlanet(wc=>{const r=P.planet(wc);r.ws*=1.01;return r;}),
 checkCarnot:()=>P.checkCarnot(()=>{const c=P.carnot();return Object.assign({},c,{W:c.W*1.05});}),
 checkSpiro:()=>P.checkSpiro((t,R,r,d)=>P.hypo(t,R,r+.5,d)),
 checkSlider:()=>P.checkSlider(th=>Math.cos(th)+Math.sqrt(3.5*3.5-Math.sin(th)*Math.sin(th))+.002*Math.sin(th)),
};
let c=0; for(const [k,f] of Object.entries(bad)){ try{ f(); console.log('MISSED',k); }catch(e){ c++; console.log('caught',k,'->',e.message.slice(0,90)); } } console.log('caught',c,'of 13');
