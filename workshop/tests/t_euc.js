const N=require('/home/claude/mayhem/euclidlib.js'), U=require('/home/claude/mayhem/ukiyolib.js');
for(const [n,k] of N.CHECKS){ const t=Date.now(); try{ const s=N[k](); console.log(n, Date.now()-t,'ms', s.slice(0,240)); }catch(e){ console.log(n,'FAIL',Date.now()-t,e.message); } }
let t=Date.now(); try{ console.log('T',N.checkThomson(),Date.now()-t);}catch(e){console.log('T FAIL',e.message,Date.now()-t);}
const faults=[
 ['I.1: circles of the wrong radius',()=>N.checkI1((A,B)=>{ const C=N.circlesMeet(A,B); return [C[0]*1.01,C[1]]; })],
 ['meno: double the side',()=>N.checkMeno(s=>2*s)],
 ['I.47: drop the coprime rule',()=>N.checkI47(n=>{ const S=N.triples(n); S.add('6,8,10'); return S; })],
 ['gcd: subtract instead of remainder',()=>N.checkGCD((a,b)=>{ let n=0; while(b&&n<1e4){ if(a>=b) a-=b; else [a,b]=[b,a]; n++; } return n; })],
 ['primes: N = prod − 1 with factor 2',()=>N.checkPrimes(n=>2n)],
 ['golden: hexagon',()=>N.checkGolden(()=>[...Array(5)].map((_,k)=>[Math.cos(k*Math.PI/3),Math.sin(k*Math.PI/3)]))],
 ['five: allow a full turn',()=>N.checkFive(()=>{ const L=N.regular(); L.push([4,4]); return L; })],
 ['timaeus: earth trades too',()=>N.checkTimaeus({fire:4,air:8,water:18,earth:6})],
 ['XIII.18: cube edge from the unit cube',()=>N.checkXIII18(R=>Object.assign(N.edges(R),{cube:1}))],
 ['dual: count corners not faces',()=>N.checkDual(P=>P)],
 ['triangles: a 54° element triangle',()=>N.checkTriangles([30,60,90,45,54])],
 ['line: second cut in a different ratio',()=>N.checkLine((B,r)=>B*r*r)],
 ['scale: geometric mean for harmonic',()=>N.checkScale(()=>[7,5])],
 ['thomson: no repulsion',()=>N.checkThomson(o=>N.thomson(Object.assign({},o,{repel:false})))],
 ['emergence: blind colony',()=>U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false})))],
];
let caught=0; for(const [n,f] of faults){ try{ f(); console.log('MISSED',n); }catch(e){ caught++; console.log('caught',n,'→',e.message.slice(0,70)); } }
console.log(caught+'/'+faults.length+' planted faults caught'); t=Date.now(); try{ console.log(N.checkAll(U).slice(0,60), Date.now()-t,'ms'); }catch(e){ console.log('ALL FAIL',e.message); }
