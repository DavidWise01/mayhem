// HILBERT_LIB: thirteen pages on David Hilbert's mathematics and problems, and the fourteenth (the Entscheidung swarm: ants deciding between two bridges, all thirteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const HILBERT_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // 1 the Hilbert curve: index → cell
  function d2xy(order,d){ let x=0,y=0; for(let s=1;s<(1<<order);s*=2){ const rx=1&(d>>1), ry=1&(d^rx); if(ry===0){ if(rx===1){ x=s-1-x; y=s-1-y; } [x,y]=[y,x]; } x+=s*rx; y+=s*ry; d>>=2; } return [x,y]; }
  function checkCurve(f=d2xy){ const o=7, n=1<<o, N=n*n, seen=new Uint8Array(N); let prev=null; for(let d=0;d<N;d++){ const [x,y]=f(o,d); if(x<0||y<0||x>=n||y>=n) throw Error('index '+d+' left the square'); const k=y*n+x; if(seen[k]) throw Error('cell visited twice'); seen[k]=1; if(prev&&Math.abs(prev[0]-x)+Math.abs(prev[1]-y)!==1) throw Error('step '+d+' jumps'); prev=[x,y]; }
    const W=256; let hw=0, sw=0; for(let s=0;s+W<=N;s+=W){ let a=1e9,b=-1e9,c=1e9,e=-1e9, A=1e9,B=-1e9,C=1e9,E=-1e9; for(let d=s;d<s+W;d++){ const [x,y]=f(o,d); a=Math.min(a,x); b=Math.max(b,x); c=Math.min(c,y); e=Math.max(e,y); const ry=(d/n)|0, rx=ry%2?n-1-d%n:d%n; A=Math.min(A,rx); B=Math.max(B,rx); C=Math.min(C,ry); E=Math.max(E,ry); } hw=Math.max(hw,Math.hypot(b-a,e-c)); sw=Math.max(sw,Math.hypot(B-A,E-C)); }
    if(!(hw<sw/2)) throw Error('Hilbert windows not tighter than the snake');
    return 'Hilbert’s curve (1891) on a 128 × 128 grid visits all 16,384 cells once, every step to a touching cell; any 256 consecutive steps stay within a patch '+hw.toFixed(1)+' cells across, while a back-and-forth snake spreads '+sw.toFixed(1)+' across: why databases and image formats use it to keep neighbours near'; }
  // 2 the Hilbert matrix
  const bc=(n,k)=>{ if(k<0||k>n) return 0n; let r=1n; for(let i=1;i<=k;i++) r=r*BigInt(n-k+i)/BigInt(i); return r; };
  function hilbertInverse(n){ const M=[]; for(let i=1;i<=n;i++){ const row=[]; for(let j=1;j<=n;j++){ const s=((i+j)%2?-1n:1n)*BigInt(i+j-1)*bc(n+i-1,n-j)*bc(n+j-1,n-i)*bc(i+j-2,i-1)**2n; row.push(s); } M.push(row); } return M; }
  function checkMatrix(f=hilbertInverse){ const n=8, Inv=f(n); let L=1n; const g=(a,b)=>{ while(b){ [a,b]=[b,a%b]; } return a; }; for(let k=1;k<=2*n;k++) L=L/g(L,BigInt(k))*BigInt(k);
    for(let i=1;i<=n;i++) for(let j=1;j<=n;j++){ let num=0n; for(let k=1;k<=n;k++) num+=Inv[k-1][j-1]*(L/BigInt(i+k-1)); if(num!==(i===j?L:0n)) throw Error('H · H⁻¹ is not the identity at '+i+','+j); }
    const m=12, H=[...Array(m)].map((_,i)=>[...Array(m)].map((_,j)=>1/(i+j+1))), x=new Array(m).fill(1), b=H.map(r=>r.reduce((s,v,j)=>s+v*x[j],0)); const A=H.map((r,i)=>[...r,b[i]]); for(let c=0;c<m;c++){ let p=c; for(let r=c+1;r<m;r++) if(Math.abs(A[r][c])>Math.abs(A[p][c])) p=r; [A[c],A[p]]=[A[p],A[c]]; for(let r=0;r<m;r++){ if(r===c) continue; const k=A[r][c]/A[c][c]; for(let q=c;q<=m;q++) A[r][q]-=k*A[c][q]; } } const sol=A.map((r,i)=>r[m]/r[i]); const err=Math.max(...sol.map(v=>Math.abs(v-1)));
    if(err<1e-4) throw Error('expected floating point to struggle on the 12 × 12 Hilbert matrix, error only '+err);
    return 'the Hilbert matrix 1/(i + j − 1) (1894): its 8 × 8 inverse has whole-number entries (the largest is '+Inv.flat().reduce((a,v)=>v<0n?(-v>a?-v:a):(v>a?v:a),0n).toLocaleString('en')+') and multiplying back gives the identity exactly in big integers; yet solving a 12 × 12 system in ordinary floating point misses the true answer by '+err.toExponential(1)+', because the matrix is nearly singular'; }
  // 3 Hilbert space: Legendre polynomials by Gram–Schmidt
  function gaussLegendre(n){ const x=[], w=[]; for(let i=1;i<=n;i++){ let z=Math.cos(PI*(i-.25)/(n+.5)), pp=0; for(let it=0;it<100;it++){ let p1=1,p2=0; for(let j=1;j<=n;j++){ const p3=p2; p2=p1; p1=((2*j-1)*z*p2-(j-1)*p3)/j; } pp=n*(z*p1-p2)/(z*z-1); const z1=z; z=z1-p1/pp; if(Math.abs(z-z1)<1e-15) break; } x.push(z); w.push(2/((1-z*z)*pp*pp)); } return {x,w}; }
  function gramSchmidt(deg){ const Q=gaussLegendre(40), ip=(a,b)=>Q.x.reduce((s,x,i)=>s+Q.w[i]*a(x)*b(x),0); const basis=[]; for(let k=0;k<=deg;k++){ let coef=new Array(deg+1).fill(0); coef[k]=1; const ev=c=>x=>c.reduce((s,v,i)=>s+v*x**i,0);
      for(const e of basis){ const p=ip(ev(coef),ev(e)); coef=coef.map((v,i)=>v-p*e[i]); } const nr=Math.sqrt(ip(ev(coef),ev(coef))); coef=coef.map(v=>v/nr); basis.push(coef); } return {basis,ip,ev:c=>x=>c.reduce((s,v,i)=>s+v*x**i,0)}; }
  function checkLegendre(f=gramSchmidt){ const G=f(6); for(let i=0;i<=6;i++) for(let j=0;j<=6;j++){ const v=G.ip(G.ev(G.basis[i]),G.ev(G.basis[j])); if(Math.abs(v-(i===j?1:0))>1e-10) throw Error('not orthonormal at '+i+','+j); }
    const p3=G.basis[3], want=[0,-1.5,0,2.5].map(v=>v*Math.sqrt(3.5)); for(let i=0;i<4;i++) if(Math.abs(Math.abs(p3[i])-Math.abs(want[i]))>1e-10) throw Error('degree 3 is not Legendre’s (5x³ − 3x)/2');
    const fx=x=>Math.abs(x), norm2=G.ip(fx,fx); let s=0; const out=[]; for(const e of G.basis){ const c=G.ip(fx,G.ev(e)); s+=c*c; out.push(norm2-s); } if(!(out.every((v,i)=>v>-1e-12&&(i===0||v<=out[i-1]+1e-15)))) throw Error('Bessel’s inequality failed');
    return 'in the Hilbert space of functions on [−1, 1], straightening 1, x, x², … by Gram–Schmidt gives exactly Legendre’s polynomials (degree 3: (5x³ − 3x)/2, scaled), orthonormal to 10⁻¹⁰; and |x| projected onto them loses less and less: the missing energy falls '+out.map(v=>v.toFixed(4)).slice(0,5).join(', ')+' … toward 0'; }
  // 4 the Hilbert transform
  function fft(re,im,inv=false){ const n=re.length; if(n===1) return [re.slice(),im.slice()]; const er=[],ei=[],or=[],oi=[]; for(let i=0;i<n;i+=2){ er.push(re[i]); ei.push(im[i]); or.push(re[i+1]); oi.push(im[i+1]); } const [Er,Ei]=fft(er,ei,inv), [Or,Oi]=fft(or,oi,inv), Rr=new Array(n), Ri=new Array(n); for(let k=0;k<n/2;k++){ const a=(inv?1:-1)*TAU*k/n, c=Math.cos(a), s=Math.sin(a), tr=c*Or[k]-s*Oi[k], ti=c*Oi[k]+s*Or[k]; Rr[k]=Er[k]+tr; Ri[k]=Ei[k]+ti; Rr[k+n/2]=Er[k]-tr; Ri[k+n/2]=Ei[k]-ti; } return [Rr,Ri]; }
  function hilbertT(x){ const n=x.length, [R,I]=fft(x,new Array(n).fill(0)); for(let k=0;k<n;k++){ const s=k===0||k===n/2?0:k<n/2?-1:1; const r=R[k], i=I[k]; R[k]=-s*i; I[k]=s*r; } // multiply by −i·sign(ω)
    const [a]=fft(R,I,true); return a.map(v=>v/n); }
  function checkTransform(f=hilbertT){ const n=256; for(const k of [1,5,17]){ const c=[...Array(n)].map((_,j)=>Math.cos(TAU*k*j/n)), h=f(c); const err=Math.max(...h.map((v,j)=>Math.abs(v-Math.sin(TAU*k*j/n)))); if(err>1e-10) throw Error('H[cos '+k+'t] is not sin: error '+err); }
    const x=[...Array(n)].map((_,j)=>Math.cos(TAU*3*j/n)*(1+.5*Math.cos(TAU*j/n))), hx=f(x), env=x.map((v,j)=>Math.hypot(v,hx[j])), want=[...Array(n)].map((_,j)=>1+.5*Math.cos(TAU*j/n)); const e2=Math.max(...env.map((v,j)=>Math.abs(v-want[j]))); if(e2>1e-10) throw Error('envelope wrong by '+e2);
    const hh=f(f(x)); if(Math.max(...hh.map((v,j)=>Math.abs(v+x[j])))>1e-10) throw Error('applying it twice should give −x');
    return 'the Hilbert transform shifts every tone by a quarter turn: cos becomes sin to 10⁻¹⁰ at 1, 5 and 17 cycles, doing it twice gives back −x, and pairing a signal with its transform recovers the envelope of an amplitude-modulated tone exactly (the analytic signal used in radio and seismology)'; }
  // 5 Hilbert's tenth problem: Fibonacci pairs are Diophantine
  function fibPairs(N){ const out=[]; for(let x=1;x<=N;x++) for(let y=1;y<=x;y++){ const v=x*x-x*y-y*y; if(v===1||v===-1) out.push([x,y]); } return out; }
  function checkTenth(f=fibPairs){ const P=f(2000), F=[1,1]; while(F[F.length-1]<=2000) F.push(F[F.length-1]+F[F.length-2]); const want=new Set(); for(let i=1;i<F.length;i++) if(F[i]<=2000&&F[i-1]>=1) want.add(F[i]+','+F[i-1]);
    const got=new Set(P.map(p=>p.join())); if(got.size!==want.size||[...want].some(w=>!got.has(w))) throw Error('solutions '+[...got].join(' ')+' are not the Fibonacci pairs');
    return 'Hilbert asked (problem 10, 1900) for a method to decide whether any whole-number equation has a solution; there is none (Matiyasevich, 1970), and the key step used this: x² − xy − y² = ±1 has a positive solution exactly when (x, y) are neighbouring Fibonacci numbers; searching every pair up to 2,000 finds just those '+P.length+': '+P.slice(0,6).map(p=>'('+p.join(',')+')').join(' ')+' …'; }
  // 6 Hilbert's third problem: Dehn's invariant
  function dehnRational(theta,qMax){ // is theta/π within 1e-12 of a fraction with denominator ≤ qMax?
    const r=theta/PI; for(let q=1;q<=qMax;q++){ const p=Math.round(r*q); if(Math.abs(r-p/q)<1e-12) return [p,q]; } return null; }
  function checkDehn(f=dehnRational){ if(!f(PI/2,10)) throw Error('the cube’s right angle should be a rational multiple of π'); const tet=Math.acos(1/3); if(f(tet,100000)) throw Error('arccos(1/3)/π looked rational');
    for(const th of [PI/3,2*PI/5,PI/7]) if(!f(th,100)) throw Error('a known rational angle was missed');
    return 'Hilbert’s third problem (1900): can a regular tetrahedron be cut into pieces that reassemble into a cube of equal volume? Dehn (1900) said no: the cube’s edges meet at π/2, a rational part of π, so its Dehn invariant is 0, while the tetrahedron’s dihedral angle arccos(1/3) = '+(tet*180/PI).toFixed(4)+'° is no fraction of π with denominator up to 100,000 (in fact irrational), so its invariant is not 0, and no cutting can change it'; }
  // 7 Hilbert–Pólya: the zeros of the zeta function
  function theta(t){ return t/2*Math.log(t/TAU)-t/2-PI/8+1/(48*t)+7/(5760*t**3); }
  // ζ(½ + it) by Euler–Maclaurin summation in complex arithmetic, then Z(t) = e^{iθ(t)} ζ(½ + it), which is real
  function zetaHalf(t,N=Math.max(40,Math.ceil(t/3))){ const s=[.5,t]; const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], div=(a,b)=>{ const d=b[0]*b[0]+b[1]*b[1]; return [(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d]; };
    const npow=(n,z)=>{ const l=Math.log(n), m=Math.exp(-z[0]*l), ph=-z[1]*l; return [m*Math.cos(ph),m*Math.sin(ph)]; }; // n^{-z}
    let S=[0,0]; for(let n=1;n<N;n++){ const v=npow(n,s); S[0]+=v[0]; S[1]+=v[1]; }
    const Ns=npow(N,s); const a=div(mul(Ns,[N,0]),[s[0]-1,s[1]]); S[0]+=a[0]+Ns[0]/2; S[1]+=a[1]+Ns[1]/2;
    const B=[1/6,-1/30,1/42,-1/30,5/66,-691/2730,7/6,-3617/510]; let fact=1, poly=[1,0], Npow=div(Ns,[N,0]); // N^{-s-1}
    for(let k=1;k<=B.length;k++){ fact*=(2*k-1)*(2*k); poly=mul(poly,[s[0]+2*k-2,s[1]]); const term=mul(poly,Npow); S[0]+=B[k-1]/fact*term[0]; S[1]+=B[k-1]/fact*term[1]; if(k<B.length){ poly=mul(poly,[s[0]+2*k-1,s[1]]); Npow=div(Npow,[N*N,0]); } }
    return S; }
  function Z(t){ const z=zetaHalf(t), th=theta(t); return Math.cos(th)*z[0]-Math.sin(th)*z[1]; }
  function zetaZeros(T){ const zs=[]; let a=10, fa=Z(a); for(let t=10.02;t<=T;t+=.02){ const fb=Z(t); if(fa*fb<0){ let lo=t-.02, hi=t; for(let i=0;i<60;i++){ const m=(lo+hi)/2; if(Z(lo)*Z(m)<=0) hi=m; else lo=m; } zs.push((lo+hi)/2); } fa=fb; } return zs; }
  function checkPolya(f=zetaZeros){ const z=f(400); if(Math.abs(z[0]-14.134725142)>2e-5) throw Error('first zero at '+z[0]); if(Math.abs(z[1]-21.022039639)>2e-5) throw Error('second zero at '+z[1]);
    const N=T=>theta(T)/PI+1; if(Math.abs(z.filter(v=>v<=400).length-Math.round(N(400)))>2) throw Error('counted '+z.length+' zeros below 400, the formula expects '+N(400).toFixed(1));
    const sp=[]; for(let i=1;i<z.length;i++){ const m=z[i]+z[i-1], dens=Math.log(m/2/TAU)/TAU; sp.push((z[i]-z[i-1])*dens); } const small=sp.filter(s=>s<.25).length/sp.length; if(small>.06) throw Error('spacings too often small ('+small+'): no level repulsion');
    return 'the Riemann zeta function’s zeros on the critical line, found by Euler–Maclaurin summation of ζ(½ + it): the first two at 14.13473 and 21.02204, '+z.length+' below height 400 (as the counting formula predicts), and neighbouring zeros repel: only '+(small*100).toFixed(1)+'% of normalised gaps are under 0.25 (random points: 22%), the pattern of a quantum system’s energy levels; Hilbert and Pólya guessed they are the eigenvalues of a self-adjoint operator'; }
  // 8 Hilbert's eighteenth problem: sphere packing
  function fccNeighbours(){ const P=[]; for(let x=-2;x<=2;x++) for(let y=-2;y<=2;y++) for(let z=-2;z<=2;z++) if((x+y+z)%2===0&&(x||y||z)) P.push([x,y,z]); const d=P.map(p=>Math.hypot(...p)), m=Math.min(...d); return {kiss:d.filter(v=>Math.abs(v-m)<1e-9).length, dmin:m}; }
  function checkPacking(f=fccNeighbours){ const r=f(); if(r.kiss!==12) throw Error('FCC kissing number '+r.kiss);
    const a=2, rad=r.dmin/2, fcc=4*(4/3)*PI*rad**3/a**3, sc=PI/6, bcc=PI*Math.sqrt(3)/8, hex=PI/Math.sqrt(12), sq=PI/4; if(Math.abs(fcc-PI/Math.sqrt(18))>1e-12) throw Error('FCC density '+fcc);
    const R=lcg(8); let inside=0; const T=60000; for(let i=0;i<T;i++){ const p=[R()*2,R()*2,R()*2]; let hit=false; for(const c of [[0,0,0],[1,1,0],[1,0,1],[0,1,1]]) for(let dx=-1;dx<=2&&!hit;dx++) for(let dy=-1;dy<=2&&!hit;dy++) for(let dz=-1;dz<=2&&!hit;dz++){ const q=[c[0]+2*dx,c[1]+2*dy,c[2]+2*dz]; if(Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2])<rad) hit=true; } if(hit) inside++; } if(Math.abs(inside/T-fcc)>.006) throw Error('Monte Carlo filled '+inside/T);
    return 'Hilbert’s eighteenth problem asked for the densest packing of equal spheres: the greengrocer’s stack (face-centred cubic) fills π/√18 = '+fcc.toFixed(5)+' of space (60,000 random points agree: '+(inside/T).toFixed(4)+'), beating body-centred '+bcc.toFixed(4)+' and simple cubic '+sc.toFixed(4)+', each ball touching 12 others; Kepler guessed it in 1611 and Hales proved it by computer in 1998 (formally checked 2014)'; }
  // 9 Hilbert's seventh problem: 2^√2
  function algebraicSearch(v,deg,C){ // smallest |P(v)| over integer polynomials of degree ≤ deg with |coefficients| ≤ C, not all zero
    let best=Infinity, bestP=null; const c=new Array(deg+1).fill(-C); for(;;){ if(c.some(x=>x)){ let s=0; for(let i=deg;i>=0;i--) s=s*v+c[i]; if(Math.abs(s)<best){ best=Math.abs(s); bestP=c.slice(); } } let i=0; while(i<=deg&&c[i]===C){ c[i]=-C; i++; } if(i>deg) break; c[i]++; } return {best,bestP}; }
  function checkSeventh(f=algebraicSearch){ const g=Math.pow(2,Math.SQRT2), r=f(g,4,8); if(r.best<1e-6) throw Error('2^√2 nearly solves '+r.bestP);
    const s=f(Math.SQRT2+1,2,4); if(s.best>1e-12) throw Error('control: 1 + √2 is algebraic (x² − 2x − 1) but was not found');
    return 'Hilbert’s seventh problem: is 2^√2 = '+g.toFixed(9)+' transcendental? Gelfond and Schneider proved yes (1934); as a numerical shadow, no polynomial of degree ≤ 4 with integer coefficients up to 8 (1.4 million of them) comes within 10⁻⁶ of zero at it (closest '+r.best.toExponential(2)+'), while the same search finds 1 + √2 instantly as a root of x² − 2x − 1'; }
  // 10 Hilbert's first problem: Cantor's diagonal
  function diagonal(list){ return list.map((s,i)=>s[i]==='0'?'1':'0').join(''); }
  function checkDiagonal(f=diagonal){ const R=lcg(10), n=500, L=[...Array(n)].map(()=>[...Array(n)].map(()=>R()<.5?'0':'1').join('')); const d=f(L); for(let i=0;i<n;i++) if(d===L[i]||d[i]===L[i][i]) throw Error('the diagonal string matches row '+i);
    const pairs=new Set(); for(let a=0;a<60;a++) for(let b=0;b<60;b++) pairs.add((a+b)*(a+b+1)/2+b); if(pairs.size!==3600) throw Error('pairs collided');
    return 'Hilbert’s first problem was Cantor’s continuum hypothesis; behind it, the diagonal argument: list 500 endless binary strings, flip the i-th digit of the i-th string, and the result differs from every string on the list, so the real numbers cannot be listed, unlike the fractions (pairs fit, 3,600 of 3,600 distinct); Gödel (1940) and Cohen (1963) showed the hypothesis itself can be neither proved nor refuted'; }
  // 11 the Entscheidungsproblem: busy beaver BB(2)
  function busyBeaver2(cap=100){ let best={ones:0,steps:0}; const trans=[]; for(let w=0;w<2;w++) for(const mv of [-1,1]) for(let nx=0;nx<3;nx++) trans.push([w,mv,nx]); // next 2 = halt
    let halting=0; for(let a=0;a<12;a++) for(let b=0;b<12;b++) for(let c=0;c<12;c++) for(let d=0;d<12;d++){ const T=[[trans[a],trans[b]],[trans[c],trans[d]]]; const tape=new Map(); let st=0, pos=0, steps=0;
      while(st!==2&&steps<cap){ const sym=tape.get(pos)||0, [w,mv,nx]=T[st][sym]; tape.set(pos,w); pos+=mv; st=nx; steps++; } if(st===2){ halting++; let ones=0; for(const v of tape.values()) ones+=v; if(ones>best.ones||(ones===best.ones&&steps>best.steps)) best={ones,steps}; if(steps>best.maxSteps||best.maxSteps===undefined) best.maxSteps=steps; } }
    return {...best,halting}; }
  function checkBeaver(f=busyBeaver2){ const r=f(); if(r.ones!==4) throw Error('most 1s by a halting 2-state machine '+r.ones+', known 4'); if(r.maxSteps!==6) throw Error('longest halting run '+r.maxSteps+', known 6');
    return 'Hilbert’s Entscheidungsproblem asked for a mechanical way to decide every mathematical statement; Turing (1936) showed none exists, and the busy beaver shows why: of all 20,736 two-state machines, '+r.halting.toLocaleString('en')+' halt, the champion writing 4 ones in 6 steps (Radó, 1962); the numbers then explode (BB(5) = 47,176,870 steps, settled only in 2024) and soon outrun any proof'; }
  // 12 Hilbert's inequality
  function hilbertNorm(N,iters=200){ let v=new Float64Array(N).fill(1/Math.sqrt(N)), lam=0; for(let it=0;it<iters;it++){ const w=new Float64Array(N); for(let m=0;m<N;m++){ let s=0; for(let n=0;n<N;n++) s+=v[n]/(m+n+2); w[m]=s; } lam=Math.hypot(...w); v=w.map(x=>x/lam); } return lam; }
  function checkInequality(f=hilbertNorm){ const L=[25,100,400].map(N=>f(N)); for(const l of L) if(!(l<PI)) throw Error('Σ aₘaₙ/(m + n) exceeded π Σ aₙ²: '+l); if(!(L[0]<L[1]&&L[1]<L[2])) throw Error('should climb toward π');
    return 'Hilbert’s inequality: for any numbers aₙ, Σ aₘaₙ/(m + n) ≤ π Σ aₙ², and π cannot be improved; the largest stretch of the matrix 1/(m + n) creeps up '+L.map(v=>v.toFixed(4)).join(', ')+' for sizes 25, 100, 400, always below π = 3.1416 (Hilbert’s lectures, 1906; Schur found the sharp constant)'; }
  // 13 the Hilbert cube
  function cubeDiameter(n){ let s=0; for(let k=n;k>=1;k--) s+=1/(k*k); return Math.sqrt(s); }
  function checkCube(f=cubeDiameter){ const want=PI/Math.sqrt(6); const d=f(1e6); if(Math.abs(d-want)>1e-6) throw Error('diameter '+d+' vs π/√6');
    const R=lcg(13); let worst=0; for(let t=0;t<2000;t++){ const p=[...Array(200)].map((_,k)=>R()/(k+1)), q=[...Array(200)].map((_,k)=>R()/(k+1)); worst=Math.max(worst,Math.hypot(...p.map((v,k)=>v-q[k]))); } if(worst>want) throw Error('two points further apart than the diameter');
    return 'the Hilbert cube is the box [0, 1] × [0, ½] × [0, ⅓] × … with infinitely many sides, each shorter than the last: its longest diagonal is √(1 + ¼ + ⅑ + …) = π/√6 = '+want.toFixed(6)+' (summed a million terms deep: '+d.toFixed(6)+'), so infinitely many directions fit in a finite, compact room; 2,000 random pairs of points never exceed it'; }
  // ============ the fourteenth: the Entscheidung swarm (Deneubourg double bridge, 1990) ============
  function doubleBridge({ants=4000,R,pher=true,k=20,shortLen=1,longLen=2}){ let ts=0, tl=0; const choices=[], inFlight=[]; let tick=0, i=0;
    const step=()=>{ tick++; for(let j=inFlight.length-1;j>=0;j--){ if(inFlight[j].done<=tick){ if(inFlight[j].short) ts++; else tl++; inFlight.splice(j,1); } } // pheromone laid on return
      if(i<ants){ const ps=pher?(k+ts)**2/((k+ts)**2+(k+tl)**2):.5, s=R()<ps; choices.push(s?1:0); if(s) ts+=.5; else tl+=.5; inFlight.push({short:s,done:tick+(s?shortLen:longLen)*20}); i++; } };
    for(let t=0;t<ants;t++) step(); const tail=choices.slice(-1000); return {shortShare:tail.reduce((a,b)=>a+b,0)/tail.length,choices,step,get ts(){return ts;},get tl(){return tl;}}; }
  function checkSwarm(f=doubleBridge){ let on=0, off=0; for(let s=0;s<5;s++){ on+=f({R:lcg(70+s)}).shortShare; off+=f({R:lcg(70+s),pher:false}).shortShare; } on/=5; off/=5;
    if(!(on>.8)) throw Error('scent-following ants chose the short bridge only '+(on*100).toFixed(0)+'%'); if(Math.abs(off-.5)>.04) throw Error('control: scentless ants preferred a bridge ('+(off*100).toFixed(0)+'%)');
    return 'the Entscheidung swarm: ants crossing to food by two bridges, one twice as long, each choosing by the scent left so far ((k + scent)² rule); no ant measures the bridges, yet across 5 colonies '+(on*100).toFixed(0)+'% of the last 1,000 crossings take the short one, while ants with no scent (control) split '+(off*100).toFixed(0)+'%: the decision Hilbert wanted from a machine, made by a crowd (Deneubourg et al., 1990)'; }
  const CHECKS=[['1','checkCurve'],['2','checkMatrix'],['3','checkLegendre'],['4','checkTransform'],['5','checkTenth'],['6','checkDehn'],['7','checkPolya'],['8','checkPacking'],['9','checkSeventh'],['10','checkDiagonal'],['11','checkBeaver'],['12','checkInequality'],['13','checkCube']];
  const API={PI,TAU,lcg,d2xy,checkCurve,bc,hilbertInverse,checkMatrix,gaussLegendre,gramSchmidt,checkLegendre,fft,hilbertT,checkTransform,fibPairs,checkTenth,dehnRational,checkDehn,theta,zetaHalf,Z,zetaZeros,checkPolya,fccNeighbours,checkPacking,algebraicSearch,checkSeventh,diagonal,checkDiagonal,busyBeaver2,checkBeaver,hilbertNorm,checkInequality,cubeDiameter,checkCube,doubleBridge,checkSwarm,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const sw=checkSwarm();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+sw+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=HILBERT_LIB;
