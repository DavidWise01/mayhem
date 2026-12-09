// QCD_LIB: Jacobi eigen-solver (for the Jacobi sphere) and one-loop running of the strong coupling (for the QCD wing).
// Pure functions, no DOM: the same text is tested in Node and inlined into the pages.
const QCD_LIB=(function(){
  'use strict';
  // ---------- Jacobi: cyclic Jacobi rotations on a real symmetric 3x3 (works for any n) ----------
  const copy=M=>M.map(r=>r.slice());
  const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
  const offNorm=a=>{ let s=0; for(let p=0;p<a.length;p++) for(let q=p+1;q<a.length;q++) s+=a[p][q]*a[p][q]; return Math.sqrt(2*s); };
  function rotate(a,V,p,q,c,s){ const n=a.length;
    for(let k=0;k<n;k++){ const x=a[k][p], y=a[k][q]; a[k][p]=c*x-s*y; a[k][q]=s*x+c*y; }      // A P
    for(let k=0;k<n;k++){ const x=a[p][k], y=a[q][k]; a[p][k]=c*x-s*y; a[q][k]=s*x+c*y; }      // P^T (A P)
    for(let k=0;k<n;k++){ const x=V[k][p], y=V[k][q]; V[k][p]=c*x-s*y; V[k][q]=s*x+c*y; } }    // V P
  function jacobi(A,tol=1e-13,maxSweep=60){ const a=copy(A), n=a.length, V=eye(n), rots=[]; let sweeps=0;
    while(offNorm(a)>tol*Math.max(1,offNorm(A)) && sweeps<maxSweep){ sweeps++;
      for(let p=0;p<n;p++) for(let q=p+1;q<n;q++){ if(Math.abs(a[p][q])<1e-300) continue;
        const th=(a[q][q]-a[p][p])/(2*a[p][q]), t=(th>=0?1:-1)/(Math.abs(th)+Math.sqrt(th*th+1)), c=1/Math.sqrt(t*t+1), s=t*c;
        rotate(a,V,p,q,c,s); rots.push({p,q,phi:Math.atan2(s,c),off:offNorm(a)}); } }
    return {vals:a.map((r,i)=>r[i]), V, rots, sweeps, off:offNorm(a)}; }
  const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0)));
  const T=A=>A[0].map((_,j)=>A.map(r=>r[j]));
  const det3=m=>m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
  function randSym(R){ const a=[[0,0,0],[0,0,0],[0,0,0]]; for(let i=0;i<3;i++) for(let j=i;j<3;j++){ const v=(R()*2-1)*(i===j?2:1.2); a[i][j]=a[j][i]=v; } a[0][0]+=2.4; a[1][1]+=1.6; a[2][2]+=0.9; return a; }
  function checkJacobi(solver=jacobi){
    // 1) a matrix whose answer is known in closed form: tridiag(1,2,1) has eigenvalues 2-√2, 2, 2+√2
    const K=[[2,1,0],[1,2,1],[0,1,2]], r=solver(K), v=r.vals.slice().sort((x,y)=>x-y), want=[2-Math.SQRT2,2,2+Math.SQRT2];
    v.forEach((x,i)=>{ if(Math.abs(x-want[i])>1e-12) throw Error('tridiag eigenvalue '+i+' = '+x); });
    // 2) 200 random symmetric matrices: diagonal reached, A V = V Λ, V orthogonal, trace and determinant kept
    let s=0x9e3779b9>>>0; const R=()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; let worst=0;
    for(let n=0;n<200;n++){ const A=randSym(R), j=solver(A), L=j.vals, V=j.V;
      if(j.off>1e-11) throw Error('off-diagonal left '+j.off);
      const AV=mul(A,V); for(let i=0;i<3;i++) for(let k=0;k<3;k++){ const e=Math.abs(AV[i][k]-V[i][k]*L[k]); worst=Math.max(worst,e); if(e>1e-10) throw Error('A v != λ v by '+e); }
      const I=mul(T(V),V); for(let i=0;i<3;i++) for(let k=0;k<3;k++) if(Math.abs(I[i][k]-(i===k))>1e-12) throw Error('V not orthogonal');
      if(Math.abs(L[0]+L[1]+L[2]-(A[0][0]+A[1][1]+A[2][2]))>1e-11) throw Error('trace changed');
      if(Math.abs(L[0]*L[1]*L[2]-det3(A))>1e-10) throw Error('determinant changed'); }
    return 'tridiagonal(1,2,1) gives 2−√2, 2, 2+√2 to 1e-12; 200 random matrices diagonalised, worst |Av−λv| '+worst.toExponential(1)+', V orthogonal, trace and determinant kept'; }

  // ---------- QCD: one-loop running of α_s, matched at the heavy-quark masses ----------
  const MZ=91.1876, AMZ=0.1179, MC=1.27, MB=4.18, MT=172.69;           // GeV; α_s(M_Z) world average
  const b=nf=>(33-2*nf)/(12*Math.PI);                                    // dα/dlnQ² = -b α²  (one loop)
  const run=(a0,Q0,Q,nf)=>{ const inv=1/a0+b(nf)*Math.log(Q*Q/(Q0*Q0)); return inv>0?1/inv:Infinity; };
  function alpha(Q){ if(Q>=MZ){ if(Q<=MT) return run(AMZ,MZ,Q,5); return run(run(AMZ,MZ,MT,5),MT,Q,6); }
    if(Q>=MB) return run(AMZ,MZ,Q,5); const aB=run(AMZ,MZ,MB,5); if(Q>=MC) return run(aB,MB,Q,4); return run(run(aB,MB,MC,4),MC,Q,3); }
  const aC=()=>run(run(AMZ,MZ,MB,5),MB,MC,4);
  const LAMBDA3=MC*Math.exp(-1/(2*b(3)*aC()));                           // where 1/α hits zero with three flavours
  function checkQCD(a=alpha){
    if(Math.abs(a(MZ)-AMZ)>1e-12) throw Error('α_s(M_Z) not anchored');
    for(const m of [MC,MB,MT]){ const d=Math.abs(a(m*(1-1e-9))-a(m*(1+1e-9))); if(d>1e-8) throw Error('jump at '+m+' GeV'); }
    let prev=Infinity; for(let i=0;i<=400;i++){ const Q=0.7*Math.pow(1e4/0.7,i/400), v=a(Q); if(!(v<prev)) throw Error('not falling at '+Q.toFixed(3)+' GeV'); prev=v; }
    for(let nf=0;nf<=16;nf++) if(!(b(nf)>0)) throw Error('freedom lost at nf='+nf); if(!(b(17)<0)) throw Error('17 flavours should lose freedom');
    if(!(a(1000)<a(10)&&a(10)<a(2))) throw Error('order');
    return 'α_s(M_Z) = '+AMZ+' anchored; continuous at m_c, m_b, m_t; falls at every one of 401 energies from 0.7 GeV to 10 TeV; asymptotically free for 0–16 flavours, not 17; Λ(3 flavours, one loop) = '+(LAMBDA3*1000).toFixed(0)+' MeV'; }
  return {jacobi,offNorm,mul,T,det3,randSym,checkJacobi,alpha,b,LAMBDA3,MZ,AMZ,MC,MB,MT,checkQCD};
})();
if(typeof module!=='undefined') module.exports=QCD_LIB;
