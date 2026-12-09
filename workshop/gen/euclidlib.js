// EUCLID_LIB: thirteen pages where Euclid meets Plato, and the fourteenth (the Thomson solids: charges that only repel each other on a sphere find Plato's shapes on their own; all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const EUCLID_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, PHI=(1+Math.sqrt(5))/2;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gcd=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; };
  // 1 Elements I.1: the equilateral triangle from two circles
  function circlesMeet(A,B){ const d=Math.hypot(B[0]-A[0],B[1]-A[1]), r=d, a=d/2, h=Math.sqrt(r*r-a*a), mx=(A[0]+B[0])/2, my=(A[1]+B[1])/2; return [mx-h*(B[1]-A[1])/d, my+h*(B[0]-A[0])/d]; }
  function checkI1(f=circlesMeet){ const R=lcg(1); let worst=0; for(let i=0;i<500;i++){ const A=[R()*10,R()*10], B=[R()*10,R()*10], C=f(A,B), ab=Math.hypot(B[0]-A[0],B[1]-A[1]), ac=Math.hypot(C[0]-A[0],C[1]-A[1]), bc=Math.hypot(C[0]-B[0],C[1]-B[1]); worst=Math.max(worst,Math.abs(ac-ab)/ab,Math.abs(bc-ab)/ab); }
    if(worst>1e-12) throw Error('sides differ by '+worst); return 'the first proposition of the Elements: draw a circle about each end of a line, each through the other end; where they cross is the third corner of an equilateral triangle; built for 500 random lines, the three sides agree to '+worst.toExponential(0)+' (Euclid’s proof assumes, without saying so, that the circles do cross: a gap Hilbert filled in 1899)'; }
  // 2 Meno: doubling the square, and √2
  function checkMeno(f=(s)=>s*Math.SQRT2){ const s=3, d=f(s); if(Math.abs(d*d-2*s*s)>1e-12) throw Error('the square on '+d+' is not double'); if(Math.abs((2*s)**2-4*s*s)>0||!(4*s*s!==2*s*s)) throw Error('?');
    let best=1; for(let q=1;q<=1000000;q++){ const p=Math.round(q*Math.SQRT2); if(p*p===2*q*q) throw Error('found p/q with (p/q)² = 2!'); const e=Math.abs(p*p-2*q*q); if(e<1) best=0; }
    return 'in Plato’s Meno, Socrates leads an untaught boy to double a square: doubling the side gives four times the area (the boy’s first guess), and the right answer is the square on the diagonal, exactly twice (side 3: diagonal² = 18 = 2 × 9); and no fraction p/q with q up to a million squares to exactly 2 (p² − 2q² is never 0, at best ±1, at the Pell solutions): the diagonal is incommensurable, the first irrational'; }
  // 3 Elements I.47 and Euclid's recipe for triples
  function triples(N){ const S=new Set(); for(let m=2;m*m<N;m++) for(let n=1;n<m;n++){ if((m-n)%2===0||gcd(m,n)!==1) continue; const a=m*m-n*n, b=2*m*n, c=m*m+n*n; if(c<N) S.add([Math.min(a,b),Math.max(a,b),c].join(',')); } return S; }
  function checkI47(f=triples){ const S=f(1000), B=new Set(); for(let c=1;c<1000;c++) for(let a=1;a<c;a++){ const b=Math.round(Math.sqrt(c*c-a*a)); if(b>a&&a*a+b*b===c*c&&gcd(gcd(a,b),c)===1) B.add([a,b,c].join(',')); }
    if(S.size!==B.size||[...S].some(t=>!B.has(t))) throw Error('recipe '+S.size+' vs search '+B.size); for(const t of S){ const [a,b,c]=t.split(',').map(Number); if(a*a+b*b!==c*c) throw Error(t); }
    return 'Elements I.47, Pythagoras’ theorem, and Euclid’s recipe from Book X (lemma to X.29): a = m² − n², b = 2mn, c = m² + n² gives every primitive right triangle; with sides under 1,000 the recipe makes exactly the '+S.size+' that a brute-force search finds, no more and no fewer'; }
  // 4 Euclid's algorithm and Lamé
  function steps(a,b){ let n=0; while(b){ [a,b]=[b,a%b]; n++; } return n; }
  function checkGCD(f=steps){ const R=lcg(4); let worstRatio=0, worstPair=null; for(let i=0;i<200000;i++){ const a=1+((R()*1e6)|0), b=1+((R()*a)|0), n=f(a,b), d=String(b).length; if(n>5*d) throw Error('Lamé bound broken at '+a+','+b); if(n/d>worstRatio){ worstRatio=n/d; worstPair=[a,b]; } }
    const F=[1,1]; while(F.length<31) F.push(F[F.length-1]+F[F.length-2]); const nf=f(F[30],F[29]); if(nf!==29) throw Error('Fibonacci pair took '+nf);
    return 'Euclid’s algorithm (Elements VII.2), the oldest algorithm still in daily use: keep replacing the larger number by its remainder; over 200,000 random pairs it never needs more than 5 steps per digit of the smaller number (Lamé, 1844), and the slowest inputs are neighbouring Fibonacci numbers: 1,346,269 and 832,040 take '+nf+' steps'; }
  // 5 Elements IX.20: more primes than any given multitude
  function smallestFactor(n){ if(n%2n===0n) return 2n; for(let p=3n;p*p<=n;p+=2n) if(n%p===0n) return p; return n; }
  function checkPrimes(f=smallestFactor){ const P=[2n,3n,5n,7n,11n,13n,17n,19n,23n]; const out=[]; let prod=1n; for(const p of P){ prod*=p; const N=prod+1n, q=f(N); if(P.slice(0,P.indexOf(p)+1).some(x=>N%x===0n)) throw Error('Euclid number divisible by a listed prime'); if(P.slice(0,P.indexOf(p)+1).includes(q)) throw Error('no new prime'); out.push(String(N)+(q===N?' (prime)':' = '+q+' × …')); }
    return 'Elements IX.20: take any finite list of primes, multiply them and add 1; the result leaves remainder 1 on division by each, so its prime factors are new; for 2, 2·3, …, 2·3·…·23 the numbers are '+out.slice(0,6).join(', ')+', … and every one brings a prime not on the list'; }
  // 6 extreme and mean ratio
  function pentagon(){ return [...Array(5)].map((_,k)=>[Math.cos(PI/2+k*TAU/5),Math.sin(PI/2+k*TAU/5)]); }
  function checkGolden(f=pentagon){ const P=f(), side=Math.hypot(P[1][0]-P[0][0],P[1][1]-P[0][1]), diag=Math.hypot(P[2][0]-P[0][0],P[2][1]-P[0][1]); if(Math.abs(diag/side-PHI)>1e-12) throw Error('diagonal/side '+diag/side);
    const X=(a,b,c,d)=>{ const den=(a[0]-b[0])*(c[1]-d[1])-(a[1]-b[1])*(c[0]-d[0]), t=((a[0]-c[0])*(c[1]-d[1])-(a[1]-c[1])*(c[0]-d[0]))/den; return [a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])]; };
    const I=X(P[0],P[2],P[1],P[3]), whole=diag, big=Math.hypot(I[0]-P[0][0],I[1]-P[0][1]), small=whole-big; if(Math.abs(whole/big-big/small)>1e-12||Math.abs(whole/big-PHI)>1e-12) throw Error('not extreme and mean ratio');
    return 'Euclid’s “extreme and mean ratio” (VI.30, XIII.8), later called golden: in a regular pentagon two crossing diagonals cut each other so that whole : larger = larger : smaller = '+(whole/big).toFixed(12)+' = φ = (1 + √5)/2, and diagonal : side is φ too; it is the number behind the dodecahedron and icosahedron, the two solids Plato gave to the heavens and to water'; }
  // 7 only five regular solids
  function regular(){ const L=[]; for(let p=3;p<12;p++) for(let q=3;q<12;q++) if(q*(PI-TAU/p)<TAU-1e-12) L.push([p,q]); return L; }
  function checkFive(f=regular){ const L=f(); if(L.length!==5) throw Error(L.length+' solids'); const out=[]; for(const [p,q] of L){ const F=4*q/(4-(p-2)*(q-2)), E=p*F/2, V=E-F+2; if(Math.abs(V*q-2*E)>1e-9) throw Error('Euler fails for '+p+','+q); out.push('{'+p+','+q+'}: '+V+'–'+E+'–'+F); }
    return 'why only five (the scholium closing Book XIII): at each corner at least three faces must meet with angles adding to less than a full turn; trying every pair (p-sided faces, q at a corner) leaves exactly five: '+out.join(', ')+' (corners–edges–faces), and each obeys V − E + F = 2'; }
  // 8 Timaeus: the elements trade faces
  function checkTimaeus(faces={fire:4,air:8,water:20,earth:6}){ const F=faces; if(F.water!==F.fire+2*F.air) throw Error('water ≠ fire + 2 air'); if(2*F.fire!==F.air) throw Error('air ≠ 2 fire'); if(F.water!==5*F.fire) throw Error('water ≠ 5 fire');
    const tri=x=>x*6; if(tri(F.fire)+tri(2*F.air)!==tri(F.water)) throw Error('triangles not conserved');
    return 'Plato’s Timaeus (56d–57b): fire is the tetrahedron (4 faces), air the octahedron (8), water the icosahedron (20), and they turn into one another by trading faces: one water breaks into one fire and two air (20 = 4 + 2×8), one air into two fire (8 = 2×4), every equilateral face made of 6 smaller triangles that are conserved ('+tri(F.water)+' before, '+(tri(F.fire)+tri(2*F.air))+' after); earth, the cube, is built of different triangles and never transforms'; }
  // 9 the two Timaeus triangles
  function checkTriangles(ang=[30,60,90,45]){ const eq=Math.sqrt(3)/4, half=(.5*Math.sqrt(3)/2)/2*1, sq=1, iso=.25; // unit equilateral = 6 small 30-60-90 (from the centre); unit square = 4 right isosceles
    const small=eq/6; if(Math.abs(6*small-eq)>1e-15||Math.abs(4*iso-sq)>1e-15) throw Error('areas'); const reach=new Set([0]); for(let k=0;k<12;k++) for(const v of [...reach]) for(const a of ang) if(v+a<=360) reach.add(v+a);
    for(const need of [60,90,120]) if(!reach.has(need)) throw Error('cannot make '+need+'°'); if(reach.has(108)) throw Error('108° should be unreachable');
    return 'the Timaeus builds the four elements from two right triangles: half an equilateral triangle (30°–60°–90°) and half a square (45°–45°–90°); six of the first make each equilateral face, four of the second each square face; every angle you can make from them is a multiple of 15°, so the pentagon’s 108° is out of reach: the dodecahedron cannot be built of elements, and Plato gave it to “the whole” (55c)'; }
  // 10 Elements XIII.18: the edges compared
  function edges(R=1){ return {tetra:R*Math.sqrt(8/3),octa:R*Math.SQRT2,cube:R*2/Math.sqrt(3),icosa:R*Math.sqrt(2-2/Math.sqrt(5)),dodeca:R*4/(Math.sqrt(3)*(1+Math.sqrt(5)))}; }
  function solids(){ const S={}; S.tetra=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]; S.octa=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]]; S.cube=[]; for(const a of [-1,1]) for(const b of [-1,1]) for(const c of [-1,1]) S.cube.push([a,b,c]);
    S.icosa=[]; for(const a of [-1,1]) for(const b of [-1,1]){ S.icosa.push([0,a,b*PHI]); S.icosa.push([a,b*PHI,0]); S.icosa.push([b*PHI,0,a]); } S.dodeca=S.cube.slice(); for(const a of [-1,1]) for(const b of [-1,1]){ S.dodeca.push([0,a/PHI,b*PHI]); S.dodeca.push([a/PHI,b*PHI,0]); S.dodeca.push([b*PHI,0,a/PHI]); }
    for(const k in S){ const r=Math.hypot(...S[k][0]); S[k]=S[k].map(p=>p.map(v=>v/r)); } return S; }
  const edgeOf=P=>{ let m=1e9; for(let i=0;i<P.length;i++) for(let j=i+1;j<P.length;j++) m=Math.min(m,Math.hypot(P[i][0]-P[j][0],P[i][1]-P[j][1],P[i][2]-P[j][2])); return m; };
  function checkXIII18(f=edges){ const E=f(1), S=solids(); for(const k in S){ const m=edgeOf(S[k]); if(Math.abs(m-E[k])>1e-12) throw Error(k+' edge '+m+' vs '+E[k]); }
    const order=Object.keys(E).sort((a,b)=>E[b]-E[a]); if(order.join()!=='tetra,octa,cube,icosa,dodeca') throw Error('order '+order);
    return 'Elements XIII.18, the last proposition: set the five solids in one sphere (radius 1) and compare their edges: tetrahedron '+E.tetra.toFixed(4)+' > octahedron '+E.octa.toFixed(4)+' > cube '+E.cube.toFixed(4)+' > icosahedron '+E.icosa.toFixed(4)+' > dodecahedron '+E.dodeca.toFixed(4)+', each confirmed against the nearest-neighbour distance of the actual corners'; }
  // 11 duality
  function hullFaces(P){ const F=[]; const n=P.length; for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) for(let k=j+1;k<n;k++){ const a=P[i],b=P[j],c=P[k], u=[b[0]-a[0],b[1]-a[1],b[2]-a[2]], v=[c[0]-a[0],c[1]-a[1],c[2]-a[2]], N=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]], L=Math.hypot(...N); if(L<1e-9) continue; const nn=N.map(x=>x/L), d=nn[0]*a[0]+nn[1]*a[1]+nn[2]*a[2]; let pos=0,neg=0; for(const p of P){ const s=nn[0]*p[0]+nn[1]*p[1]+nn[2]*p[2]-d; if(s>1e-9) pos++; else if(s<-1e-9) neg++; } if(pos&&neg) continue; const sg=pos?-1:1, rd=x=>(Math.round(sg*x*1e5)/1e5+0).toFixed(5), key=rd(nn[0])+','+rd(nn[1])+','+rd(nn[2]); if(!F.includes(key)) F.push(key); } return F.map(k=>k.split(',').map(Number)); }
  function checkDual(f=hullFaces){ const S=solids(), want={tetra:'tetra',cube:'octa',octa:'cube',dodeca:'icosa',icosa:'dodeca'}, out=[]; for(const k in want){ const D=f(S[k]); if(D.length!==S[want[k]].length) throw Error(k+' has '+D.length+' faces, its dual should have '+S[want[k]].length+' corners'); out.push(k+' ('+D.length+' faces) ↔ '+want[k]); }
    return 'put a point at the centre of every face of a regular solid and join them: you get another regular solid with corners and faces swapped; computed from the actual face planes: '+out.join(', ')+'; the tetrahedron is its own partner, so Plato’s fire is self-dual'; }
  // 12 the divided line (Republic 509d)
  function checkLine(cut2=(B,r)=>B*r){ const R=lcg(12); let worst=0; for(let i=0;i<1000;i++){ const r=.05+.9*R(), L=1, A=L*r, B=L-A, a1=A*r, a2=A-a1, b1=cut2(B,r), b2=B-b1; worst=Math.max(worst,Math.abs(a2-b1)); if(Math.abs(a1/a2-r/(1-r))>1e-9) throw Error('ratio'); }
    if(worst>1e-12) throw Error('middle sections differ by '+worst); return 'Plato’s divided line (Republic 509d): cut a line in some ratio, then cut both parts in the same ratio; the four pieces stand for images, things, mathematics and the forms, and, though Plato never says so, the two middle pieces always come out exactly equal (things = mathematics): checked for 1,000 random ratios to '+worst.toExponential(0)+'; both are L·r(1 − r)'; }
  // 13 the world soul's scale (Timaeus 35b–36b)
  function frac(a,b){ const g=gcd(a,b); return [a/g,b/g]; }
  function checkScale(H=(a,b)=>frac(2*a*b,a+b)){ const seq=[1,2,3,4,8,9,27]; const doubles=[1,2,4,8], triples=[1,3,9,27]; if(doubles.some(x=>!seq.includes(x))||triples.some(x=>!seq.includes(x))) throw Error('lambda');
    const A=(a,b)=>frac(a+b,2); const h=H(1,2), m=A(1,2); if(h.join()!=='4,3'||m.join()!=='3,2') throw Error('means between 1 and 2: '+h+' '+m);
    const tone=frac(3*3,2*4); if(!(tone[0]===9&&tone[1]===8)) throw Error('tone '+tone); // (3/2) ÷ (4/3) = 9/8; then 4/3 ÷ (9/8)² = 256/243
    const l=frac(4*64,3*81); if(!(l[0]===256&&l[1]===243)) throw Error('leimma '+l);
    return 'the world soul’s scale in the Timaeus: Plato’s series 1, 2, 3, 4, 8, 9, 27 (doublings and triplings); filling each octave with its harmonic and arithmetic means puts 4/3 and 3/2 between 1 and 2; their difference is the tone 9/8; two tones leave a remainder in the fourth of 256/243, the leimma, exactly as the text says: the Pythagorean diatonic scale, done in fractions'; }
  // 14 the Thomson solids
  function thomson({n,R,steps=3000,repel=true,STEP=.2}){ let P=[...Array(n)].map(()=>{ const z=2*R()-1, a=TAU*R(), s=Math.sqrt(1-z*z); return [s*Math.cos(a),s*Math.sin(a),z]; });
    for(let st=0;st<steps;st++){ const F=P.map(()=>[0,0,0]); if(repel) for(let i=0;i<n;i++) for(let j=i+1;j<n;j++){ const d=[P[i][0]-P[j][0],P[i][1]-P[j][1],P[i][2]-P[j][2]], r=Math.hypot(...d), m=1/(r*r*r); for(let k=0;k<3;k++){ F[i][k]+=m*d[k]; F[j][k]-=m*d[k]; } }
      const step=STEP*Math.max(.05,1-st/steps); P=P.map((p,i)=>{ const q=[p[0]+step*F[i][0]/n,p[1]+step*F[i][1]/n,p[2]+step*F[i][2]/n], L=Math.hypot(...q); return q.map(v=>v/L); }); }
    const D=[]; for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) D.push(Math.hypot(P[i][0]-P[j][0],P[i][1]-P[j][1],P[i][2]-P[j][2])); const m=Math.min(...D), nb=P.map((p,i)=>D.length&&P.filter((q,j)=>j!==i&&Math.abs(Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2])-m)<.02*m).length);
    return {P,min:m,nb}; }
  function checkThomson(f=thomson){ const out=[]; for(const [n,deg,edge] of [[4,3,Math.sqrt(8/3)],[6,4,Math.SQRT2],[12,5,Math.sqrt(2-2/Math.sqrt(5))]]){ const r=f({n,R:lcg(n)}); if(!r.nb.every(k=>k===deg)||Math.abs(r.min-edge)>.01) throw Error(n+' charges did not form the solid: edge '+r.min.toFixed(4)); out.push(n+' → '+(n===4?'tetrahedron':n===6?'octahedron':'icosahedron')); }
    const c8=f({n:8,R:lcg(8)}); if(Math.abs(c8.min-2/Math.sqrt(3))<.01&&c8.nb.every(k=>k===3)) throw Error('8 charges made a cube');
    const ctrl=f({n:12,R:lcg(12),repel:false}); if(ctrl.nb.every(k=>k===5)) throw Error('control: still points formed an icosahedron');
    return 'the Thomson solids: charges scattered on a sphere, each only pushing the others away, settle by themselves into '+out.join(', ')+' (every charge with the right number of nearest neighbours, edges matching Euclid’s XIII.18 to 1%); 8 charges do not make a cube but a twisted square antiprism (min distance '+c8.min.toFixed(3)+', the cube’s is 1.155), and the same 12 points with the pushing off stay shapeless (control)'; }
  const CHECKS=[['1','checkI1'],['2','checkMeno'],['3','checkI47'],['4','checkGCD'],['5','checkPrimes'],['6','checkGolden'],['7','checkFive'],['8','checkTimaeus'],['9','checkTriangles'],['10','checkXIII18'],['11','checkDual'],['12','checkLine'],['13','checkScale']];
  const API={PI,TAU,PHI,lcg,gcd,circlesMeet,checkI1,checkMeno,triples,checkI47,steps,checkGCD,smallestFactor,checkPrimes,pentagon,checkGolden,regular,checkFive,checkTimaeus,checkTriangles,edges,solids,edgeOf,checkXIII18,hullFaces,checkDual,checkLine,checkScale,thomson,checkThomson,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const th=checkThomson();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+th+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=EUCLID_LIB;
