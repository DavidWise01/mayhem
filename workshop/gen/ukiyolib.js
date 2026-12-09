// UKIYO_LIB: fourteen woodblock subjects, the agent colony that forages on every print, and the fifteenth (the colony of colonies).
const UKIYO_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, hyp=Math.hypot;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // ============ THE COLONY: Physarum-style agents (sense ahead-left-right, turn to the strongest, deposit, trail diffuses) ============
  function colony({W,H,food,N=500,R,sense=true,SD=5,SA=.6,RA=.45,dep=1,decay=.9}){
    const trail=new Float32Array(W*H), tmp=new Float32Array(W*H), visits=new Float32Array(W*H), A=[];
    for(let i=0;i<N;i++) A.push({x:R()*W,y:R()*H,a:R()*TAU});
    const at=(x,y)=>{ x=((x%W)+W)%W|0; y=((y%H)+H)%H|0; return y*W+x; };
    const smell=(x,y)=>{ const i=at(x,y); return trail[i]+8*food[i]; };
    function step(){ for(const g of A){ if(sense){ const f=smell(g.x+Math.cos(g.a)*SD,g.y+Math.sin(g.a)*SD), l=smell(g.x+Math.cos(g.a-SA)*SD,g.y+Math.sin(g.a-SA)*SD), r=smell(g.x+Math.cos(g.a+SA)*SD,g.y+Math.sin(g.a+SA)*SD);
          if(f>=l&&f>=r){} else if(l>r) g.a-=RA; else if(r>l) g.a+=RA; else g.a+=(R()<.5?-1:1)*RA; } else g.a+=(R()-.5)*2*RA;
        g.x=(g.x+Math.cos(g.a)+W)%W; g.y=(g.y+Math.sin(g.a)+H)%H; const i=at(g.x,g.y); trail[i]+=dep*(1+2*food[i]); visits[i]++; }
      for(let y=0;y<H;y++) for(let x=0;x<W;x++){ let s=0; for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++) s+=trail[at(x+dx,y+dy)]; tmp[y*W+x]=s/9*decay; } trail.set(tmp); }
    function stats(){ const idx=[...food.keys()].sort((a,b)=>food[b]-food[a]), top=new Set(idx.slice(0,Math.round(W*H*.1))); let on=0,all=0; visits.forEach((v,i)=>{ all+=v; if(top.has(i)) on+=v; }); return {onTop:all?on/all:0}; }
    return {A,trail,visits,step,stats,W,H}; }
  function synthFood(W,H,R){ const f=new Float32Array(W*H), blobs=[...Array(5)].map(()=>[R()*W,R()*H,4+R()*8]); for(let y=0;y<H;y++) for(let x=0;x<W;x++){ let v=0; for(const [bx,by,s] of blobs) v+=Math.exp(-((x-bx)**2+(y-by)**2)/(2*s*s)); v+=Math.exp(-((y-H*.5-Math.sin(x/W*TAU)*H*.2)**2)/8)*.8; f[y*W+x]=Math.min(1,v); } return f; }
  function checkEmergence(mk=colony){ const R=lcg(77), W=90, H=60, food=synthFood(W,H,R); const run=sense=>{ const c=mk({W,H,food,N:400,R:lcg(sense?5:6),sense}); for(let s=0;s<260;s++) c.step(); return c.stats().onTop; };
    const on=run(true), off=run(false); if(on<.38) throw Error('with sensing the colony spent only '+(on*100).toFixed(0)+'% of its time on the richest 10%'); if(off>.18) throw Error('control: blind agents crowded the food anyway ('+(off*100).toFixed(0)+'%)');
    return 'emergence: 400 agents that only sniff ahead-left-right and follow each other’s trails spend '+(on*100).toFixed(0)+'% of their time on the richest 10% of the picture; blind agents (control, the known-bad) spend '+(off*100).toFixed(0)+'%, about chance'; }

  // ============ THE FOURTEEN ============
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  function checkCoprime(){ const N=3000, phi=new Int32Array(N+1).map((_,i)=>i); for(let i=2;i<=N;i++) if(phi[i]===i) for(let j=i;j<=N;j+=i) phi[j]-=phi[j]/i; let S=0; for(let n=1;n<=N;n++) S+=phi[n]; const frac=(2*S-1)/(N*N), want=6/(PI*PI);
    let direct=0; for(let a=1;a<=300;a++) for(let b=1;b<=300;b++) if(gcd(a,b)===1) direct++; let S3=0; for(let n=1;n<=300;n++) S3+=phi[n]; if(direct!==2*S3-1) throw Error('totient count disagrees with gcd count');
    if(Math.abs(frac-want)>.001) throw Error('coprime fraction '+frac.toFixed(5)+' vs 6/π² = '+want.toFixed(5));
    return 'of all '+N*N+' pairs up to 3,000, a fraction '+frac.toFixed(5)+' share no factor (6/π² = '+want.toFixed(5)+'); the totient count equals a direct gcd count of 90,000 pairs'; }
  function magic(n){ const M=[...Array(n)].map(()=>new Array(n).fill(0)); if(n%2){ let i=0,j=(n-1)/2; for(let k=1;k<=n*n;k++){ M[i][j]=k; const ni=(i-1+n)%n, nj=(j+1)%n; if(M[ni][nj]){ i=(i+1)%n; } else { i=ni; j=nj; } } }
    else if(n%4===0){ for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const v=i*n+j+1, keep=((i%4===0||i%4===3)&&(j%4===0||j%4===3))||((i%4===1||i%4===2)&&(j%4===1||j%4===2)); M[i][j]=keep?n*n+1-v:v; } } return M; }
  function checkMagic(f=magic){ const ns=[3,4,5,7,8,9,11,12,13,15,16]; for(const n of ns){ const M=f(n), T=n*(n*n+1)/2, seen=new Set(); let d1=0,d2=0; for(let i=0;i<n;i++){ let r=0,c=0; for(let j=0;j<n;j++){ r+=M[i][j]; c+=M[j][i]; seen.add(M[i][j]); } if(r!==T||c!==T) throw Error(n+'×'+n+' row '+i+' sums '+r+' and column '+i+' sums '+c+', both should be '+T); d1+=M[i][i]; d2+=M[i][n-1-i]; }
      if(d1!==T||d2!==T) throw Error(n+'×'+n+' diagonal off'); if(seen.size!==n*n||Math.min(...seen)!==1||Math.max(...seen)!==n*n) throw Error(n+'×'+n+' does not use 1…n² once each'); }
    return 'eleven squares from 3×3 to 16×16 (every odd size, and every multiple of 4): each uses 1…n² exactly once, and every row, column and both diagonals add to n(n²+1)/2'; }
  function sorts(a){ const c={ins:0,merge:0,inv:0}; const b=a.slice(); for(let i=1;i<b.length;i++){ let j=i; while(j>0&&b[j-1]>b[j]){ [b[j-1],b[j]]=[b[j],b[j-1]]; j--; c.ins++; } }
    const ms=x=>{ if(x.length<2) return x; const m=x.length>>1, L=ms(x.slice(0,m)), Rr=ms(x.slice(m)), o=[]; let i=0,j=0; while(i<L.length&&j<Rr.length){ c.merge++; if(L[i]<=Rr[j]) o.push(L[i++]); else { o.push(Rr[j++]); c.inv+=L.length-i; } } return o.concat(L.slice(i),Rr.slice(j)); };
    const m=ms(a); return {b,m,c}; }
  function checkSorts(f=sorts){ const R=lcg(13); for(let t=0;t<200;t++){ const n=1+(R()*300|0), a=[...Array(n)].map(()=>R()*1000|0), r=f(a), s=a.slice().sort((x,y)=>x-y);
      if(r.b.some((v,i)=>v!==s[i])||r.m.some((v,i)=>v!==s[i])) throw Error('a sort returned an unsorted list'); if(r.c.ins!==r.c.inv) throw Error('insertion-sort swaps '+r.c.ins+' ≠ inversions '+r.c.inv); if(r.c.merge>n*Math.ceil(Math.log2(Math.max(2,n)))) throw Error('merge sort compared too often'); }
    return '200 random lists up to 300 long: insertion sort and merge sort both return sorted lists; insertion’s swap count equals the number of out-of-order pairs exactly, and merge sort never needs more than n·⌈log₂n⌉ comparisons'; }
  const PW={G:60,N0:51,K:15,g:9.81}; const pwLen=k=>PW.g*Math.pow(PW.G/(TAU*(PW.N0+k)),2);
  function checkPendWave(L=pwLen){ for(let k=0;k<PW.K;k++){ const T=TAU*Math.sqrt(L(k)/PW.g), cycles=PW.G/T; if(Math.abs(cycles-(PW.N0+k))>1e-9) throw Error('pendulum '+k+' swings '+cycles.toFixed(4)+' times in 60 s'); }
    for(let k=0;k<PW.K;k++){ const T=TAU*Math.sqrt(L(k)/PW.g), p60=((60/T)%1+1)%1, p30=((30/T)%1+1)%1, d=x=>Math.min(x,1-x); if(d(p60)>1e-9) throw Error('pendulum '+k+' not realigned at 60 s');
      if((PW.N0+k)%2 ? Math.abs(p30-.5)>1e-9 : d(p30)>1e-9) throw Error('pendulum '+k+' not in its alternating row at 30 s'); }
    return '15 pendulums with lengths g·(60/(2π(51+k)))²: pendulum k swings exactly 51+k times a minute, so at 30 s they split into two alternating rows and at 60 s they all line up again'; }
  function newton(zr,zi,max=60){ let k=0; for(;k<max;k++){ const r2=zr*zr-zi*zi, i2=2*zr*zi, fr=zr*r2-zi*i2-1, fi=zr*i2+zi*r2, dr=3*r2, di=3*i2, m=dr*dr+di*di; if(m<1e-30) return {root:-1,k}; const qr=(fr*dr+fi*di)/m, qi=(fi*dr-fr*di)/m; zr-=qr; zi-=qi; if(qr*qr+qi*qi<1e-28) break; }
    const roots=[[1,0],[-.5,Math.sqrt(3)/2],[-.5,-Math.sqrt(3)/2]]; let best=-1,bd=1e-6; roots.forEach((r,i)=>{ const d=hyp(zr-r[0],zi-r[1]); if(d<bd){ bd=d; best=i; } }); return {root:best,k,zr,zi}; }
  function checkNewton(f=newton){ const R=lcg(9); let conv=0; const cnt=[0,0,0]; for(let i=0;i<3000;i++){ const r=f(R()*4-2,R()*4-2); if(r.root>=0){ conv++; cnt[r.root]++; } } if(conv<2990) throw Error('only '+conv+' of 3000 starts found a root');
    let z=1.3, e=[]; for(let k=0;k<5;k++){ z=z-(z*z*z-1)/(3*z*z); e.push(Math.abs(z-1)); } const ratio=e[3]/(e[2]*e[2]); if(Math.abs(ratio-1)>.05) throw Error('convergence is not quadratic (ratio '+ratio.toFixed(3)+')');
    if(Math.min(...cnt)<800) throw Error('the three basins are lopsided');
    return conv+' of 3,000 random starts reach a cube root of 1 (basins '+cnt.join(' / ')+', a threefold symmetry); near the root the error squares each step: e₄/e₃² = '+ratio.toFixed(3)+' (theory |f″/2f′| = 1)'; }
  function maze(W,H,R){ const vis=new Uint8Array(W*H), E=[], st=[0]; vis[0]=1; while(st.length){ const c=st[st.length-1], x=c%W, y=(c/W)|0, nb=[]; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx,Y=y+dy; if(X>=0&&Y>=0&&X<W&&Y<H&&!vis[Y*W+X]) nb.push(Y*W+X); }
      if(!nb.length){ st.pop(); continue; } const n=nb[(R()*nb.length)|0]; vis[n]=1; E.push([c,n]); st.push(n); } return E; }
  function checkMaze(f=maze){ for(const [W,H] of [[10,8],[30,20],[45,30]]){ const E=f(W,H,lcg(W*H)), n=W*H; if(E.length!==n-1) throw Error('maze has '+E.length+' passages, a perfect maze on '+n+' cells needs '+(n-1));
      const adj=[...Array(n)].map(()=>[]); for(const [a,b] of E){ adj[a].push(b); adj[b].push(a); if(Math.abs(a-b)!==1&&Math.abs(a-b)!==W) throw Error('a passage jumps through a wall'); } const seen=new Uint8Array(n), q=[0]; seen[0]=1; while(q.length){ const u=q.pop(); for(const v of adj[u]) if(!seen[v]){ seen[v]=1; q.push(v); } } if(seen.some(v=>!v)) throw Error('some rooms cannot be reached'); }
    return 'three mazes (80, 600 and 1,350 rooms): exactly rooms − 1 passages and every room reachable, so between any two rooms there is exactly one path, a perfect maze'; }
  function besselJ(m,x){ let s=0, t=Math.pow(x/2,m); for(let k=1;k<=m;k++) t/=k; for(let k=0;k<80;k++){ s+=t; t*=-(x*x/4)/((k+1)*(k+1+m)); } return s; }
  const besselZero=(m,n)=>{ let x=.1, c=0, prev=besselJ(m,x); for(;;){ const y=besselJ(m,x+.01); if(prev*y<0){ c++; if(c===n){ let lo=x,hi=x+.01; for(let i=0;i<100;i++){ const md=(lo+hi)/2; if(besselJ(m,lo)*besselJ(m,md)<=0) hi=md; else lo=md; } return (lo+hi)/2; } } prev=y; x+=.01; } };
  function checkDrum(z=besselZero){ const want=[[0,1,2.404825557695773],[1,1,3.831705970207512],[2,1,5.135622301840683],[0,2,5.520078110286311]]; for(const [m,n,w] of want){ const v=z(m,n); if(Math.abs(v-w)>1e-10) throw Error('j'+m+','+n+' = '+v+' not '+w); }
    return 'a round drum sounds at frequencies proportional to the zeros of Bessel functions: j₀₁ = 2.4048256, j₁₁ = 3.8317060, j₂₁ = 5.1356223, j₀₂ = 5.5200781 (to 1e-10), ratios 1 : 1.593 : 2.136 : 2.295, which is why a drum is not in tune like a string'; }
  const FE={x1:[.97000436,-.24308753],v3:[-.93240737,-.86473146],T:6.32591398};
  function threeBody(T=FE.T,dt=1e-4){ let p=[[FE.x1[0],FE.x1[1]],[-FE.x1[0],-FE.x1[1]],[0,0]], v=[[-FE.v3[0]/2,-FE.v3[1]/2],[-FE.v3[0]/2,-FE.v3[1]/2],[FE.v3[0],FE.v3[1]]]; const p0=JSON.parse(JSON.stringify(p));
    const acc=p=>p.map((a,i)=>{ let ax=0,ay=0; p.forEach((b,j)=>{ if(i!==j){ const dx=b[0]-a[0], dy=b[1]-a[1], r3=Math.pow(dx*dx+dy*dy,1.5); ax+=dx/r3; ay+=dy/r3; } }); return [ax,ay]; });
    const E=()=>{ let k=0,u=0; v.forEach(q=>k+=.5*(q[0]*q[0]+q[1]*q[1])); for(let i=0;i<3;i++) for(let j=i+1;j<3;j++) u-=1/hyp(p[i][0]-p[j][0],p[i][1]-p[j][1]); return k+u; }, E0=E(); let a=acc(p), dE=0;
    const n=Math.round(T/dt); for(let s=0;s<n;s++){ for(let i=0;i<3;i++){ v[i][0]+=a[i][0]*dt/2; v[i][1]+=a[i][1]*dt/2; p[i][0]+=v[i][0]*dt; p[i][1]+=v[i][1]*dt; } a=acc(p); for(let i=0;i<3;i++){ v[i][0]+=a[i][0]*dt/2; v[i][1]+=a[i][1]*dt/2; } if(s%200===0) dE=Math.max(dE,Math.abs(E()-E0)); }
    return {back:Math.max(...p.map((q,i)=>hyp(q[0]-p0[i][0],q[1]-p0[i][1]))),dE}; }
  function checkEight(f=threeBody){ const r=f(); if(r.back>2e-4) throw Error('after one period the bodies are '+r.back.toExponential(1)+' from their start'); if(r.dE>1e-8) throw Error('energy drifts '+r.dE);
    return 'three equal suns chase each other round one figure-eight: after one period T = 6.3259 every body is back within '+r.back.toExponential(1)+' of where it began, energy kept to '+r.dE.toExponential(0)+' (Chenciner–Montgomery orbit)'; }
  const modpow=(b,e,m)=>{ let r=1n; b%=m; while(e>0n){ if(e&1n) r=r*b%m; b=b*b%m; e>>=1n; } return r; };
  const RSA={p:61n,q:53n,e:17n,d:2753n};
  function checkRSA(K=RSA){ const n=K.p*K.q, phi=(K.p-1n)*(K.q-1n); if(K.e*K.d%phi!==1n) throw Error('e·d is not 1 mod φ(n)'); for(let m=0n;m<n;m++){ if(modpow(modpow(m,K.e,n),K.d,n)!==m) throw Error('message '+m+' did not come back'); }
    for(const pr of [61n,53n,101n,7919n]) for(const a of [2n,3n,10n]) if(modpow(a,pr-1n,pr)!==1n) throw Error('Fermat fails for '+pr);
    return 'n = 61 × 53 = 3,233, e = 17, d = 2,753: e·d ≡ 1 (mod 3,120), and every one of the 3,233 possible messages locks and unlocks back to itself; Fermat’s little theorem holds for the test primes'; }
  function huffman(freq){ let nodes=Object.entries(freq).map(([s,f])=>({s,f})); while(nodes.length>1){ nodes.sort((a,b)=>a.f-b.f||String(a.s||'').localeCompare(String(b.s||''))); const a=nodes.shift(), b=nodes.shift(); nodes.push({f:a.f+b.f,l:a,r:b}); }
    const code={}; const walk=(n,p)=>{ if(n.s!==undefined){ code[n.s]=p||'0'; return; } walk(n.l,p+'0'); walk(n.r,p+'1'); }; walk(nodes[0],''); return code; }
  const TEXT='the keeper does not stop them each steward races for control of the world and the world keeps running';
  function checkHuffman(f=huffman){ const freq={}; for(const c of TEXT) freq[c]=(freq[c]||0)+1; const code=f(freq), N=TEXT.length, syms=Object.keys(freq);
    let kraft=0, L=0, H=0; for(const s of syms){ kraft+=Math.pow(2,-code[s].length); L+=freq[s]/N*code[s].length; H-=freq[s]/N*Math.log2(freq[s]/N); }
    for(const a of syms) for(const b of syms) if(a!==b&&code[b].startsWith(code[a])) throw Error('code for "'+a+'" is a prefix of "'+b+'"'); if(Math.abs(kraft-1)>1e-12) throw Error('Kraft sum '+kraft); if(!(L>=H-1e-12&&L<H+1)) throw Error('average length outside [H, H+1)');
    return 'a code for the '+syms.length+' symbols of this page’s motto: no codeword starts another, Kraft sum exactly 1, and the average '+L.toFixed(3)+' bits sits between the entropy '+H.toFixed(3)+' and '+(H+1).toFixed(3)+', as Shannon says it must'; }
  function sir(R0,T=1500,dt=.05){ let S=1-1e-6, I=1e-6, Rr=0; const g=.1, b=R0*g; for(let t=0;t<T;t+=dt){ const k=(S,I)=>[-b*S*I,b*S*I-g*I]; const k1=k(S,I),k2=k(S+dt/2*k1[0],I+dt/2*k1[1]),k3=k(S+dt/2*k2[0],I+dt/2*k2[1]),k4=k(S+dt*k3[0],I+dt*k3[1]); const dS=dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]), dI=dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); S+=dS; I+=dI; Rr-=dS+dI; } return {S,I,R:1-S}; }
  function finalSize(R0){ let z=.5; for(let i=0;i<200;i++) z=1-Math.exp(-R0*z); return z; }
  function checkSIR(f=sir){ for(const R0 of [1.5,2.5,4]){ const r=f(R0), want=finalSize(R0); if(Math.abs(r.R-want)>1e-3) throw Error('R₀ = '+R0+': '+(r.R*100).toFixed(2)+'% ever infected, final-size law says '+(want*100).toFixed(2)+'%'); }
    if(f(.9).R>.01) throw Error('with R₀ < 1 the epidemic took off');
    return 'the simulated epidemic ends exactly where the final-size law z = 1 − e^(−R₀z) says: '+[1.5,2.5,4].map(R=>'R₀ '+R+' → '+(finalSize(R)*100).toFixed(1)+'%').join(', ')+'; with R₀ = 0.9 it never takes off'; }
  function dyck(n){ let c=0; const go=(u,d)=>{ if(u===n&&d===n){ c++; return; } if(u<n) go(u+1,d); if(d<u) go(u,d+1); }; go(0,0); return c; }
  function checkCatalan(f=dyck){ let C=1; for(let n=1;n<=13;n++){ C=C*2*(2*n-1)/(n+1); if(f(n)!==C) throw Error('there are '+f(n)+' mountain ranges of width '+n+', not '+C); }
    return 'counting every mountain range of up-strokes and down-strokes that never dips below the ground, for widths 1–13, gives exactly the Catalan numbers C(2n,n)/(n+1): 1, 2, 5, 14, 42 … 742,900'; }
  function doppler(f,c,v,ahead=true){ const T=1/f, X=ahead?1000:-1000; const arr=[]; for(let k=0;k<200;k++){ const te=k*T, xs=v*te; arr.push(te+Math.abs(X-xs)/c); } return 1/((arr[arr.length-1]-arr[0])/(arr.length-1)); }
  function checkDoppler(d=doppler){ for(const [f,c,v] of [[440,343,30],[1000,343,100],[5,1,.6]]){ const a=d(f,c,v,true), b=d(f,c,v,false); if(Math.abs(a-f*c/(c-v))>1e-6*f||Math.abs(b-f*c/(c+v))>1e-6*f) throw Error('heard '+a.toFixed(3)+'/'+b.toFixed(3)+' Hz'); }
    return 'counting the crests that reach a listener: a 440 Hz horn moving at 30 m/s is heard at '+d(440,343,30,true).toFixed(2)+' Hz ahead and '+d(440,343,30,false).toFixed(2)+' Hz behind, exactly f·c/(c ∓ v)'; }
  // Reiter's snowflake on a hexagonal grid (axial coordinates), exact sixfold symmetry
  function reiter(Rad=26,steps=120,al=1,be=.4,ga=.001){ const cells=[], idx=new Map(); for(let q=-Rad;q<=Rad;q++) for(let r=Math.max(-Rad,-q-Rad);r<=Math.min(Rad,-q+Rad);r++){ idx.set(q+','+r,cells.length); cells.push([q,r]); }
    let s=new Float64Array(cells.length).fill(be); s[idx.get('0,0')]=1; const nb=cells.map(([q,r])=>[[1,0],[-1,0],[0,1],[0,-1],[1,-1],[-1,1]].map(([a,b])=>idx.get((q+a)+','+(r+b))));
    for(let t=0;t<steps;t++){ const rec=s.map((v,i)=>v>=1||nb[i].some(j=>j!==undefined&&s[j]>=1)), u=new Float64Array(s.length), w=new Float64Array(s.length); s.forEach((v,i)=>{ if(rec[i]){ u[i]=v; w[i]=ga; } else u[i]=0; });
      const v=s.map((x,i)=>rec[i]?0:x), ns=new Float64Array(s.length); s.forEach((_,i)=>{ const js=nb[i]; if(js.some(j=>j===undefined)){ ns[i]=be; return; } let a=0; for(const j of js) a+=v[j]; ns[i]=u[i]+w[i]+v[i]+al/2*(a/6-v[i]); }); s=ns; }
    return {cells,idx,s}; }
  function checkReiter(f=reiter){ const R=f(20,90), rot=([q,r])=>[-r,q+r], refl=([q,r])=>[r,q]; let worst=0, frozen=0;
    R.cells.forEach((c,i)=>{ if(R.s[i]>=1) frozen++; let c2=c; for(let k=0;k<5;k++){ c2=rot(c2); const j=R.idx.get(c2[0]+','+c2[1]); worst=Math.max(worst,Math.abs(R.s[i]-R.s[j])); } const m=refl(c), j=R.idx.get(m[0]+','+m[1]); worst=Math.max(worst,Math.abs(R.s[i]-R.s[j])); });
    if(worst>1e-9) throw Error('the snowflake lost its symmetry by '+worst.toExponential(1)); if(frozen<7) throw Error('the crystal did not grow');
    return 'Reiter’s hexagonal model grows a '+frozen+'-cell crystal in 90 steps that is identical under all six rotations and the mirror, to '+worst.toExponential(0)+': symmetry kept by the rules, not painted on'; }

  // ============ the fifteenth: a colony choosing the short bridge (Deneubourg's double bridge) ============
  function bridge(R,dep=1,ants=2000){ let s=0,l=0, ps=0, pl=0; const k=20; for(let a=0;a<ants;a++){ const ws=Math.pow(k+ps,2), wl=Math.pow(k+pl,2); if(R()<ws/(ws+wl)){ s++; ps+=dep; } else { l++; pl+=dep*.5; } } return s/(s+l); }
  function checkBridge(f=bridge){ let conv=0; const runs=40; for(let i=0;i<runs;i++) if(f(lcg(100+i))>.8) conv++; let blind=0; for(let i=0;i<runs;i++){ const r=f(lcg(300+i),0); blind+=r; } blind/=runs;
    if(conv<30) throw Error('the colony found the short bridge in only '+conv+' of '+runs+' runs'); if(Math.abs(blind-.5)>.05) throw Error('without pheromone the ants still preferred a side');
    return 'Deneubourg’s double bridge: ants that lay trail and follow it settle on the short bridge in '+conv+' of '+runs+' colonies (short trips reinforce faster); with no trail (control) they split '+(blind*100).toFixed(0)+'/'+(100-blind*100).toFixed(0); }
  const CHECKS=[['1','checkCoprime'],['2','checkMagic'],['3','checkSorts'],['4','checkPendWave'],['5','checkNewton'],['6','checkMaze'],['7','checkDrum'],['8','checkEight'],['9','checkRSA'],['10','checkHuffman'],['11','checkSIR'],['12','checkCatalan'],['13','checkDoppler'],['14','checkReiter']];
  const API={PI,TAU,lcg,colony,synthFood,checkEmergence,gcd,checkCoprime,magic,checkMagic,sorts,checkSorts,PW,pwLen,checkPendWave,newton,checkNewton,maze,checkMaze,besselJ,besselZero,checkDrum,FE,threeBody,checkEight,modpow,RSA,checkRSA,huffman,TEXT,checkHuffman,sir,finalSize,checkSIR,dyck,checkCatalan,doppler,checkDoppler,reiter,checkReiter,bridge,checkBridge,CHECKS};
  API.checkAll=function(){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 prints failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const br=checkBridge();
    let caught=false; try{ checkEmergence(o=>colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a colony of blind agents was passed as emergent');
    API.lastAll=res; return 'all 14 prints re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+br+'; and a colony of blind agents posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=UKIYO_LIB;
