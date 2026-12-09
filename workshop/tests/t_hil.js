const N=require('/home/claude/mayhem/hilbertlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
const faults=[
 ['curve: row-major order',()=>N.checkCurve((o,d)=>[d%(1<<o),(d>>o)])],
 ['matrix: sign pattern dropped',()=>N.checkMatrix(n=>N.hilbertInverse(n).map(r=>r.map(v=>v<0n?-v:v)))],
 ['legendre: skips orthogonalisation',()=>N.checkLegendre(d=>{ const G=N.gramSchmidt(d); G.basis[3]=[0,0,0,1,0,0,0]; return G; })],
 ['transform: no sign flip',()=>N.checkTransform(x=>x.slice())],
 ['tenth: misses a pair',()=>N.checkTenth(n=>N.fibPairs(n).slice(1))],
 ['dehn: everything looks rational',()=>N.checkDehn(()=>[1,3])],
 ['polya: zeros shifted',()=>N.checkPolya(T=>N.zetaZeros(T).map(z=>z+.01))],
 ['packing: kissing 8',()=>N.checkPacking(()=>({kiss:8,dmin:Math.SQRT2}))],
 ['seventh: tiny search misses algebraic',()=>N.checkSeventh((v,d,C)=>({best:1,bestP:null}))],
 ['diagonal: copies row 0',()=>N.checkDiagonal(L=>L[0])],
 ['beaver: halting cap too small',()=>N.checkBeaver(()=>N.busyBeaver2(4))],
 ['inequality: constant over π',()=>N.checkInequality(n=>N.hilbertNorm(n)*1.6)],
 ['cube: sums 1/n',()=>N.checkCube(n=>{ let s=0; for(let k=1;k<=n;k++) s+=1/k; return Math.sqrt(s); })],
 ['swarm: scentless ants',()=>N.checkSwarm(o=>N.doubleBridge(Object.assign({},o,{pher:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,80)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); console.log(N.checkAll(U).slice(0,80));
