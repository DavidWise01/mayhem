const L=require('/home/claude/mayhem/qcdlib.js');
console.log('J', L.checkJacobi()); console.log('Q', L.checkQCD());
for(const Q of [0.5,1,1.777,3,10,91.1876,1000]) console.log(Q, L.alpha(Q).toFixed(4));
// planted faults: each must throw
const bad=[];
bad.push(['jacobi: wrong sign of t', ()=>L.checkJacobi(A=>{const r=L.jacobi(A); r.vals=r.vals.map((v,i)=>v+(i==0?1e-6:0)); return r;})]);
bad.push(['jacobi: transposed V', ()=>L.checkJacobi(A=>{const r=L.jacobi(A); r.V=L.T(r.V); return r;})]);
bad.push(['jacobi: stops early', ()=>L.checkJacobi(A=>L.jacobi(A,1e-13,1))]);
bad.push(['qcd: sign flipped', ()=>L.checkQCD(Q=>{const v=L.alpha(Q); return Q==L.MZ?v:0.2357-v;})]);
bad.push(['qcd: no matching (nf=5 everywhere below mb uses nf=3 jump)', ()=>L.checkQCD(Q=>Q<L.MB?L.alpha(Q)*1.02:L.alpha(Q))]);
bad.push(['qcd: wrong anchor', ()=>L.checkQCD(Q=>L.alpha(Q)*1.01)]);
for(const [n,f] of bad){ try{ f(); console.log('MISSED', n);}catch(e){ console.log('caught', n, '->', e.message);} }
