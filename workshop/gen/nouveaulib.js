// NOUVEAU_LIB: fourteen Art Nouveau subjects and the fifteenth (the sorting ants: Deneubourg brood sorting, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const NOUVEAU_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, hyp=Math.hypot, PHI=(1+Math.sqrt(5))/2;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const sieve=N=>{ const s=new Uint8Array(N+1).fill(1); s[0]=s[1]=0; for(let i=2;i*i<=N;i++) if(s[i]) for(let j=i*i;j<=N;j+=i) s[j]=0; return s; };
  const gcd=(a,b)=>{ a=Math.abs(a); b=Math.abs(b); while(b){ [a,b]=[b,a%b]; } return a; };
  // 1 twin primes
  function twins(N,s=sieve(N+2)){ const out=[]; for(let p=3;p+2<N;p++) if(s[p]&&s[p+2]) out.push(p); return out; }
  const isPrimeTD=n=>{ if(n<2) return false; for(let d=2;d*d<=n;d++) if(n%d===0) return false; return true; };
  function checkTwins(f=twins){ const a=f(100000); if(a.length!==1224) throw Error('twin pairs below 100,000: '+a.length+', not 1,224');
    const small=f(1000), td=[]; for(let p=3;p+2<1000;p++) if(isPrimeTD(p)&&isPrimeTD(p+2)) td.push(p); if(small.join()!==td.join()) throw Error('sieve and trial division disagree below 1,000');
    for(const p of a) if(!(isPrimeTD(p)&&isPrimeTD(p+2))) throw Error(p+' and '+(p+2)+' are not both prime');
    return 'below 100,000 there are exactly 1,224 twin-prime pairs (p, p + 2), every one confirmed by trial division; below 1,000 the sieve and trial division list the same 35 pairs'; }
  // 2 the giant component (Erdős–Rényi)
  function giant(n,c,R){ const par=new Int32Array(n).map((_,i)=>i), sz=new Int32Array(n).fill(1), find=x=>{ while(par[x]!==x){ par[x]=par[par[x]]; x=par[x]; } return x; };
    const m=Math.round(c*n/2); for(let e=0;e<m;e++){ let a=find((R()*n)|0), b=find((R()*n)|0); if(a===b) continue; if(sz[a]<sz[b]) [a,b]=[b,a]; par[b]=a; sz[a]+=sz[b]; }
    let big=0; for(let i=0;i<n;i++) if(par[i]===i&&sz[i]>big) big=sz[i]; return big/n; }
  function giantTheory(c){ let s=.5; for(let i=0;i<2000;i++) s=1-Math.exp(-c*s); return c<=1?0:s; }
  function checkGiant(f=giant){ const n=20000, th=giantTheory(2); if(Math.abs(th-0.7968121300200199)>1e-12) throw Error('fixed point wrong');
    let s=0; for(let k=0;k<3;k++) s+=f(n,2,lcg(40+k)); s/=3; if(Math.abs(s-th)>.02) throw Error('at c = 2 the largest cluster holds '+(s*100).toFixed(1)+'%, theory '+(th*100).toFixed(1)+'%');
    const sub=f(n,.5,lcg(9)); if(sub>.01) throw Error('below the threshold (c = 0.5) a giant appeared: '+(sub*100).toFixed(2)+'%');
    return 'random graph, 20,000 dots: at an average of 2 links per dot (c = 2) the biggest cluster holds '+(s*100).toFixed(1)+'% (theory s = 1 − e^(−2s) gives '+(th*100).toFixed(2)+'%); at c = 0.5 it holds '+(sub*100).toFixed(2)+'%: no giant'; }
  // 3 the Platonic solids, from coordinates
  function solid(name){ const V=[]; const cyc=(a,b,c)=>{ V.push([a,b,c],[b,c,a],[c,a,b]); }; const S=[1,-1];
    if(name==='tetra'){ V.push([1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]); }
    else if(name==='cube'){ for(const a of S) for(const b of S) for(const c of S) V.push([a,b,c]); }
    else if(name==='octa'){ for(const a of S){ V.push([a,0,0],[0,a,0],[0,0,a]); } }
    else if(name==='icosa'){ for(const a of S) for(const b of S) cyc(0,a,b*PHI); }
    else if(name==='dodeca'){ for(const a of S) for(const b of S) for(const c of S) V.push([a,b,c]); for(const a of S) for(const b of S) cyc(0,a/PHI,b*PHI); }
    return V; }
  function countVEF(V){ const n=V.length, d=(a,b)=>hyp(a[0]-b[0],a[1]-b[1],a[2]-b[2]); let m=Infinity; for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) m=Math.min(m,d(V[i],V[j]));
    const E=[], adj=V.map(()=>new Set()); for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) if(Math.abs(d(V[i],V[j])-m)<1e-9){ E.push([i,j]); adj[i].add(j); adj[j].add(i); }
    const deg=adj[0].size; // faces: each face is a cycle; count via V − E + F only after independent face count from the edge-face incidence 2E = pF
    // face size p from the smallest cycle through an edge: triangles if two neighbours of an edge are adjacent, else squares, else pentagons
    const [a,b]=E[0]; let p=3; if(![...adj[a]].some(x=>adj[b].has(x))) p=[...adj[a]].some(x=>x!==b&&[...adj[x]].some(y=>y!==a&&adj[b].has(y)))?4:5;
    return {V:n,E:E.length,F:2*E.length/p,p,q:deg}; }
  const PLATONIC={tetra:[4,6,4],cube:[8,12,6],octa:[6,12,8],dodeca:[20,30,12],icosa:[12,30,20]};
  function checkPlatonic(f=countVEF){ for(const k of Object.keys(PLATONIC)){ const r=f(solid(k)), w=PLATONIC[k]; if(r.V!==w[0]||r.E!==w[1]||r.F!==w[2]) throw Error(k+': V,E,F = '+[r.V,r.E,r.F]+', expected '+w); if(r.V-r.E+r.F!==2) throw Error(k+' breaks V − E + F = 2'); }
    const ok=[]; for(let p=3;p<12;p++) for(let q=3;q<12;q++) if(1/p+1/q>.5) ok.push(p+','+q); if(ok.length!==5) throw Error('Schläfli count '+ok.length);
    return 'built from coordinates (φ = '+PHI.toFixed(6)+'), the five solids have 4/8/6/20/12 corners and 4/6/8/12/20 faces, and every one obeys V − E + F = 2; only 5 pairs {p, q} satisfy 1/p + 1/q > 1/2, so there are only five'; }
  // 4 the central limit (sum of 12 uniforms)
  function cltSample(R,n=12){ let s=0; for(let i=0;i<n;i++) s+=R(); return s-n/2; }
  function checkCLT(f=cltSample){ const R=lcg(12), N=200000; let m1=0,m2=0,m4=0, in1=0; const xs=new Float64Array(N); for(let i=0;i<N;i++){ const x=f(R); xs[i]=x; m1+=x; } m1/=N; for(const x of xs){ const d=x-m1; m2+=d*d; m4+=d*d*d*d; if(Math.abs(x)<1) in1++; } m2/=N; m4/=N;
    const k=m4/(m2*m2)-3; if(Math.abs(m1)>.01) throw Error('mean '+m1); if(Math.abs(m2-1)>.01) throw Error('variance '+m2+', expected 1'); if(Math.abs(k-(-0.1))>.03) throw Error('excess kurtosis '+k.toFixed(3)+', expected −1.2/12 = −0.1');
    const p1=in1/N; if(Math.abs(p1-.6827)>.006) throw Error('within one sigma '+p1);
    return '200,000 sums of 12 flat random numbers: mean '+m1.toFixed(4)+', variance '+m2.toFixed(4)+' (exactly 1 in theory), '+(p1*100).toFixed(2)+'% within one sigma (bell curve: 68.27%), excess kurtosis '+k.toFixed(3)+' (theory −1.2/12 = −0.1: nearly, not quite, a bell)'; }
  // 5 Bertrand's chords: three honest "random chords", three answers
  function bertrand(method,R){ const L=Math.sqrt(3); if(method===0){ const a=R()*TAU, b=R()*TAU; return 2*Math.abs(Math.sin((a-b)/2))>L; }
    if(method===1){ const d=R(); return 2*Math.sqrt(1-d*d)>L; } let x,y; do{ x=2*R()-1; y=2*R()-1; }while(x*x+y*y>1); return 2*Math.sqrt(1-x*x-y*y)>L; }
  function checkBertrand(f=bertrand){ const want=[1/3,1/2,1/4], got=[]; for(let m=0;m<3;m++){ const R=lcg(70+m); let h=0; for(let i=0;i<200000;i++) if(f(m,R)) h++; got.push(h/200000); if(Math.abs(got[m]-want[m])>.006) throw Error('method '+(m+1)+' gives '+got[m].toFixed(4)+', expected '+want[m].toFixed(4)); }
    return 'chance a random chord beats the triangle side √3, three ways of being random: two random ends '+got[0].toFixed(4)+' (1/3), random distance from centre '+got[1].toFixed(4)+' (1/2), random midpoint '+got[2].toFixed(4)+' (1/4)'; }
  // 6 Euler's γ
  const GAMMA=0.5772156649015329;
  function harmonicGap(n){ let h=0; for(let k=n;k>=1;k--) h+=1/k; return h-Math.log(n); }
  function checkGamma(f=harmonicGap){ const n=1000000, g=f(n)-1/(2*n)+1/(12*n*n); if(Math.abs(g-GAMMA)>1e-11) throw Error('γ from a million terms is '+g+', not '+GAMMA);
    let prev=Infinity; for(const m of [10,100,1000,10000,100000]){ const v=f(m); if(!(v<prev&&v>GAMMA)) throw Error('H_n − ln n is not falling toward γ at n = '+m); prev=v; }
    return 'adding 1 + 1/2 + … + 1/1,000,000 and subtracting ln 1,000,000 (with the 1/2n correction) gives γ = '+g.toFixed(12)+'; the gap falls toward γ from above at n = 10, 100 … 100,000'; }
  // 7 Ramsey: R(3,3) = 6
  function hasMonoTriangle(n,col){ let e=0; const c=[...Array(n)].map(()=>new Int8Array(n)); for(let i=0;i<n;i++) for(let j=i+1;j<n;j++){ c[i][j]=c[j][i]=col[e++]; }
    for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) for(let k=j+1;k<n;k++) if(c[i][j]===c[j][k]&&c[j][k]===c[i][k]) return true; return false; }
  function checkRamsey(f=hasMonoTriangle){ let all=0; for(let m=0;m<32768;m++){ const col=[]; for(let b=0;b<15;b++) col.push((m>>b)&1); if(!f(6,col)) throw Error('a colouring of 6 guests with no three mutual friends or strangers: '+m.toString(2)); all++; }
    const pent=[]; for(let i=0;i<5;i++) for(let j=i+1;j<5;j++){ const d=Math.min(j-i,5-(j-i)); pent.push(d===1?1:0); } if(f(5,pent)) throw Error('the pentagon colouring of 5 guests has a triangle');
    return 'all '+all.toLocaleString('en')+' ways to mark 6 guests’ 15 pairs as friends or strangers contain three mutual friends or three mutual strangers; with 5 guests the pentagon (friends next door, strangers across) has neither, so R(3,3) = 6'; }
  // 8 Farey fractions
  function farey(n){ const F=[[0,1]]; let a=0,b=1,c=1,d=n; while(c<=n){ const k=Math.floor((n+b)/d); [a,b,c,d]=[c,d,k*c-a,k*d-b]; F.push([a,b]); } return F; }
  const totient=n=>{ let r=n, m=n; for(let p=2;p*p<=m;p++) if(m%p===0){ while(m%p===0) m/=p; r-=r/p; } if(m>1) r-=r/m; return r; };
  function checkFarey(f=farey){ let sum=1; for(let n=1;n<=60;n++){ sum+=totient(n); const F=f(n); if(F.length!==sum) throw Error('F'+n+' has '+F.length+' fractions, 1 + Σφ gives '+sum);
      for(let i=1;i<F.length;i++){ const [a,b]=F[i-1],[c,d]=F[i]; if(b*c-a*d!==1) throw Error('neighbours '+a+'/'+b+', '+c+'/'+d+' in F'+n+' fail bc − ad = 1'); } }
    if(f(8).length!==23) throw Error('F8 should hold 23');
    return 'Farey rows 1 to 60: every pair of neighbours a/b, c/d satisfies bc − ad = 1 exactly, and row n holds 1 + φ(1) + … + φ(n) fractions (row 8: 23; row 60: '+f(60).length+')'; }
  // 9 stable marriage (Gale–Shapley)
  function prefs(n,R){ return [...Array(n)].map(()=>{ const a=[...Array(n).keys()]; for(let i=n-1;i>0;i--){ const j=(R()*(i+1))|0; [a[i],a[j]]=[a[j],a[i]]; } return a; }); }
  function galeShapley(P,Q){ const n=P.length, next=new Int32Array(n), wife=new Int32Array(n).fill(-1), husb=new Int32Array(n).fill(-1), rank=Q.map(q=>{ const r=new Int32Array(n); q.forEach((m,i)=>r[m]=i); return r; }); const free=[...Array(n).keys()];
    while(free.length){ const m=free.pop(), w=P[m][next[m]++]; if(husb[w]<0){ husb[w]=m; wife[m]=w; } else if(rank[w][m]<rank[w][husb[w]]){ const o=husb[w]; wife[o]=-1; free.push(o); husb[w]=m; wife[m]=w; } else free.push(m); } return wife; }
  function blocking(P,Q,wife){ const n=P.length, husb=new Int32Array(n); wife.forEach((w,m)=>husb[w]=m); const rp=P.map(p=>{ const r=new Int32Array(n); p.forEach((w,i)=>r[w]=i); return r; }), rq=Q.map(q=>{ const r=new Int32Array(n); q.forEach((m,i)=>r[m]=i); return r; }); let b=0;
    for(let m=0;m<n;m++) for(let w=0;w<n;w++) if(rp[m][w]<rp[m][wife[m]]&&rq[w][m]<rq[w][husb[w]]) b++; return b; }
  function checkMarriage(f=galeShapley){ const R=lcg(60), n=60; let rnd=0; for(let t=0;t<20;t++){ const P=prefs(n,R), Q=prefs(n,R), w=f(P,Q); if(new Set(w).size!==n||[...w].some(x=>x<0)) throw Error('not everyone was matched');
      const b=blocking(P,Q,w); if(b) throw Error('Gale–Shapley left '+b+' blocking pairs'); const id=Int32Array.from([...Array(n).keys()]); rnd+=blocking(P,Q,id); }
    if(rnd<20) throw Error('control: random pairings looked stable');
    return '20 dances of 60 + 60 with random wish lists: Gale–Shapley matches everyone with zero pairs who would both rather swap; pairing people up blindly (control) leaves '+(rnd/20).toFixed(0)+' such pairs per dance'; }
  // 10 the infinite resistor grid
  function gridR(M,pairDx,pairDy){ // M×M grid of 1 Ω resistors, edge nodes tied to ground far away; +1 A in at centre, −1 A out at (dx,dy); conjugate gradient on the Laplacian
    const N=M*M, c=(M/2)|0, A=c*M+c, B=(c+pairDy)*M+c+pairDx, b=new Float64Array(N); b[A]=1; b[B]=-1; const bd=i=>{ const x=i%M, y=(i/M)|0; return x===0||y===0||x===M-1||y===M-1; };
    const mul=(v,o)=>{ for(let i=0;i<N;i++){ if(bd(i)){ o[i]=v[i]; continue; } o[i]=4*v[i]-v[i-1]-v[i+1]-v[i-M]-v[i+M]; } };
    let x=new Float64Array(N), r=Float64Array.from(b), p=Float64Array.from(r), Ap=new Float64Array(N), rr=r.reduce((s,v)=>s+v*v,0);
    for(let it=0;it<4000&&rr>1e-22;it++){ mul(p,Ap); let pAp=0; for(let i=0;i<N;i++) pAp+=p[i]*Ap[i]; const al=rr/pAp; let nr=0; for(let i=0;i<N;i++){ x[i]+=al*p[i]; r[i]-=al*Ap[i]; nr+=r[i]*r[i]; } const be=nr/rr; rr=nr; for(let i=0;i<N;i++) p[i]=r[i]+be*p[i]; }
    return x[A]-x[B]; }
  function checkResistor(f=gridR){ const a=f(81,1,0), d=f(81,1,1); if(Math.abs(a-.5)>.003) throw Error('neighbours: '+a.toFixed(5)+' Ω, expected 1/2'); if(Math.abs(d-2/PI)>.004) throw Error('diagonal: '+d.toFixed(5)+' Ω, expected 2/π');
    const a2=f(41,1,0); if(!(a2<a&&a-a2<.01)) throw Error('a bigger grid should creep up to 1/2 from below');
    return 'an 81 × 81 grid of 1-ohm resistors, solved exactly: next-door corners '+a.toFixed(5)+' Ω (infinite grid: 1/2), diagonal corners '+d.toFixed(5)+' Ω (infinite grid: 2/π = '+(2/PI).toFixed(5)+')'; }
  // 11 Lagrange points (Earth–Moon, rotating frame)
  const MU=0.01215;
  function grad(x,y,mu=MU){ const r1=hyp(x+mu,y), r2=hyp(x-1+mu,y); return [x-(1-mu)*(x+mu)/r1**3-mu*(x-1+mu)/r2**3, y-(1-mu)*y/r1**3-mu*y/r2**3]; }
  function lagrange(mu=MU){ const root=(lo,hi)=>{ for(let i=0;i<200;i++){ const m=(lo+hi)/2; if(Math.sign(grad(m,0,mu)[0])===Math.sign(grad(lo,0,mu)[0])) lo=m; else hi=m; } return (lo+hi)/2; };
    return {L1:root(.5,1-mu-1e-9),L2:root(1-mu+1e-9,1.5),L3:root(-1.5,-mu-1e-9),L4:[.5-mu,Math.sqrt(3)/2],L5:[.5-mu,-Math.sqrt(3)/2]}; }
  function checkLagrange(f=lagrange){ const L=f(); if(Math.abs(L.L1-0.8369180073169303)>1e-9) throw Error('L1 at '+L.L1);
    for(const k of ['L1','L2','L3']){ const g=grad(L[k],0); if(Math.abs(g[0])>1e-8) throw Error(k+' is not balanced'); } for(const k of ['L4','L5']){ const g=grad(...L[k]); if(hyp(...g)>1e-12) throw Error(k+' is not balanced'); }
    if(!(L.L3<0&&L.L2>1)) throw Error('L2/L3 on the wrong side');
    return 'Earth–Moon (μ = '+MU+'): five balance points where gravity and the spin cancel to 10⁻⁸ or better: L1 at '+L.L1.toFixed(5)+', L2 at '+L.L2.toFixed(5)+', L3 at '+L.L3.toFixed(5)+' Earth–Moon distances; L4, L5 at the tips of equilateral triangles'; }
  // 12 Jacobi's four-square theorem
  function r4(n){ let c=0; const m=Math.floor(Math.sqrt(n)); for(let a=-m;a<=m;a++) for(let b=-m;b<=m;b++){ const s2=n-a*a-b*b; if(s2<0) continue; for(let cc=-m;cc<=m;cc++){ const d2=s2-cc*cc; if(d2<0) continue; const d=Math.round(Math.sqrt(d2)); if(d*d===d2) c+=d?2:1; } } return c; }
  const jacobi4=n=>{ let s=0; for(let d=1;d<=n;d++) if(n%d===0&&d%4!==0) s+=d; return 8*s; };
  function checkFour(f=r4){ for(let n=1;n<=300;n++){ const a=f(n), b=jacobi4(n); if(a!==b) throw Error('n = '+n+': '+a+' ways counted, Jacobi says '+b); if(a===0) throw Error(n+' is not a sum of four squares'); }
    return 'for every n from 1 to 300, the number of ways to write n as a² + b² + c² + d² (signs and order counted) equals 8 × the sum of its divisors not divisible by 4: Jacobi (1834); r₄(1) = 8, r₄(300) = '+f(300)+', and none is zero (Lagrange)'; }
  // 13 Pick's theorem
  function hull(P){ P=P.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]); const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); const lo=[],up=[]; for(const p of P){ while(lo.length>1&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0) lo.pop(); lo.push(p); } for(const p of P.reverse()){ while(up.length>1&&cr(up[up.length-2],up[up.length-1],p)<=0) up.pop(); up.push(p); } return lo.slice(0,-1).concat(up.slice(0,-1)); }
  function pick(H){ let A2=0,B=0; for(let i=0;i<H.length;i++){ const [x1,y1]=H[i],[x2,y2]=H[(i+1)%H.length]; A2+=x1*y2-x2*y1; B+=gcd(x2-x1,y2-y1); } A2=Math.abs(A2);
    const xs=H.map(p=>p[0]), ys=H.map(p=>p[1]); let I=0; for(let x=Math.min(...xs);x<=Math.max(...xs);x++) for(let y=Math.min(...ys);y<=Math.max(...ys);y++){ let inside=true, on=false; for(let i=0;i<H.length;i++){ const [x1,y1]=H[i],[x2,y2]=H[(i+1)%H.length], c=(x2-x1)*(y-y1)-(y2-y1)*(x-x1); if(c<0) inside=false; if(c===0&&Math.min(x1,x2)<=x&&x<=Math.max(x1,x2)&&Math.min(y1,y2)<=y&&y<=Math.max(y1,y2)) on=true; } if(inside&&!on) I++; }
    return {A2,B,I}; }
  function checkPick(f=pick){ const R=lcg(13); for(let t=0;t<200;t++){ const P=[...Array(6+((R()*8)|0))].map(()=>[(R()*20)|0,(R()*20)|0]), H=hull(P); if(H.length<3) continue; const r=f(H); if(r.A2!==2*r.I+r.B-2) throw Error('polygon '+t+': area '+r.A2/2+' but I + B/2 − 1 = '+(r.I+r.B/2-1)); }
    return '200 random pin-board polygons: every area, measured by the shoelace formula, equals (pins inside) + (pins on the edge)/2 − 1 exactly (Pick, 1899)'; }
  // 14 gambler's ruin
  const ruinFormula=(p,k,N)=>{ const q=1-p; if(p===.5) return k/N; const r=q/p; return (1-r**k)/(1-r**N); };
  function ruinDP(p,N){ // solve w_k = p w_{k+1} + q w_{k-1}, w_0 = 0, w_N = 1, by sweeping until still
    const w=new Float64Array(N+1); w[N]=1; for(let it=0;it<200000;it++){ let ch=0; for(let k=1;k<N;k++){ const v=p*w[k+1]+(1-p)*w[k-1]; ch=Math.max(ch,Math.abs(v-w[k])); w[k]=v; } if(ch<1e-15) break; } return w; }
  function checkRuin(f=ruinFormula){ for(const p of [.5,.47,.6]){ const w=ruinDP(p,20); for(let k=1;k<20;k++) if(Math.abs(w[k]-f(p,k,20))>1e-9) throw Error('p = '+p+', start '+k+': formula '+f(p,k,20)+', solve '+w[k]); }
    const R=lcg(14); let win=0; const T=20000; for(let t=0;t<T;t++){ let k=10; while(k>0&&k<20) k+=R()<.47?1:-1; if(k===20) win++; } if(Math.abs(win/T-f(.47,10,20))>.012) throw Error('simulation '+win/T);
    return 'start with $10, bet $1 a round, stop at $0 or $20: a fair coin wins '+(f(.5,10,20)*100).toFixed(1)+'% of the time; a 47% coin only '+(f(.47,10,20)*100).toFixed(1)+'% (formula = step-by-step solve to 10⁻⁹; 20,000 simulated nights: '+(win/T*100).toFixed(1)+'%)'; }
  // ============ the fifteenth: the sorting ants (Deneubourg et al. 1991, brood sorting) ============
  function sortAnts({M=40,items=320,ants=24,steps=120000,R,sense=true,k1=.1,k2=.3}){ const g=new Int8Array(M*M), at=(x,y)=>((y+M)%M)*M+((x+M)%M);
    for(let i=0;i<items;){ const c=(R()*M*M)|0; if(!g[c]){ g[c]=i%2?1:2; i++; } }
    const A=[...Array(ants)].map(()=>({x:(R()*M)|0,y:(R()*M)|0,c:0}));
    const local=(x,y,t)=>{ let s=0; for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++) if((dx||dy)&&g[at(x+dx,y+dy)]===t) s++; return s/8; };
    const score=()=>{ let same=0,n=0; for(let y=0;y<M;y++) for(let x=0;x<M;x++){ const t=g[y*M+x]; if(!t) continue; n++; same+=local(x,y,t)*8; } return n?same/n:0; };
    const before=score();
    function step(){ for(const a of A){ a.x=(a.x+((R()*3)|0)-1+M)%M; a.y=(a.y+((R()*3)|0)-1+M)%M; const i=at(a.x,a.y);
        if(!a.c&&g[i]){ const fr=local(a.x,a.y,g[i]), p=sense?(k1/(k1+fr))**2:.5; if(R()<p){ a.c=g[i]; g[i]=0; } }
        else if(a.c&&!g[i]){ const fr=local(a.x,a.y,a.c), p=sense?(fr/(k2+fr))**2:.5; if(R()<p){ g[i]=a.c; a.c=0; } } } }
    for(let s=0;s<steps;s++) step();
    return {before,after:score(),g,A,M,step,score}; }
  function checkSortAnts(f=sortAnts){ const on=f({R:lcg(91)}), off=f({R:lcg(91),sense:false});
    if(on.after<on.before*2.2) throw Error('sensing ants only raised like-neighbours from '+on.before.toFixed(2)+' to '+on.after.toFixed(2));
    if(off.after>off.before*1.5) throw Error('control: ants that pick up and drop at random sorted the brood anyway ('+off.after.toFixed(2)+')');
    return 'the sorting ants: 24 ants, 320 eggs of two kinds, no map and no boss; ants that pick up lonely eggs and drop them by their own kind raise the like-neighbours per egg from '+on.before.toFixed(2)+' to '+on.after.toFixed(2)+'; ants that pick up and drop at random (control) end at '+off.after.toFixed(2); }
  const CHECKS=[['1','checkTwins'],['2','checkGiant'],['3','checkPlatonic'],['4','checkCLT'],['5','checkBertrand'],['6','checkGamma'],['7','checkRamsey'],['8','checkFarey'],['9','checkMarriage'],['10','checkResistor'],['11','checkLagrange'],['12','checkFour'],['13','checkPick'],['14','checkRuin']];
  const API={PI,TAU,PHI,lcg,sieve,gcd,twins,checkTwins,giant,giantTheory,checkGiant,solid,countVEF,checkPlatonic,cltSample,checkCLT,bertrand,checkBertrand,GAMMA,harmonicGap,checkGamma,hasMonoTriangle,checkRamsey,farey,totient,checkFarey,prefs,galeShapley,blocking,checkMarriage,gridR,checkResistor,MU,grad,lagrange,checkLagrange,r4,jacobi4,checkFour,hull,pick,checkPick,ruinFormula,ruinDP,checkRuin,sortAnts,checkSortAnts,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const sa=checkSortAnts();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+sa+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=NOUVEAU_LIB;
