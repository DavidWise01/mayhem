// GLASS_LIB: fourteen stained-glass subjects and the fifteenth (the Vicsek flock: alignment out of noise, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const GLASS_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gauss=R=>{ let u=0; while(!u) u=R(); return Math.sqrt(-2*Math.log(u))*Math.cos(TAU*R()); };
  // 1 the Kalman filter
  function kalman(T,R,q=.01,r=1){ // constant-velocity target, position measured with noise variance r; returns empirical mean square position error after settling, and the filter's own steady prediction
    let x=[0,1], P=[[10,0],[0,10]], truth=[0,1], se=0, n=0, raw=0;
    for(let t=0;t<T;t++){ truth=[truth[0]+truth[1],truth[1]+Math.sqrt(q)*gauss(R)]; const z=truth[0]+Math.sqrt(r)*gauss(R);
      x=[x[0]+x[1],x[1]]; P=[[P[0][0]+P[0][1]+P[1][0]+P[1][1],P[0][1]+P[1][1]],[P[1][0]+P[1][1],P[1][1]+q]];
      const S=P[0][0]+r, K=[P[0][0]/S,P[1][0]/S], y=z-x[0]; x=[x[0]+K[0]*y,x[1]+K[1]*y]; P=[[(1-K[0])*P[0][0],(1-K[0])*P[0][1]],[P[1][0]-K[1]*P[0][0],P[1][1]-K[1]*P[0][1]]];
      if(t>200){ se+=(x[0]-truth[0])**2; raw+=(z-truth[0])**2; n++; } } return {mse:se/n,pred:P[0][0],raw:raw/n}; }
  function checkKalman(f=kalman){ const r=f(40000,lcg(1)); if(Math.abs(r.mse/r.pred-1)>.08) throw Error('measured error '+r.mse.toFixed(4)+' vs the filter’s own estimate '+r.pred.toFixed(4)); if(!(r.mse<r.raw*.6)) throw Error('the filter is no better than the raw readings');
    return 'tracking a drifting target from noisy readings (noise variance 1): the Kalman filter’s actual squared error '+r.mse.toFixed(3)+' matches its own prediction '+r.pred.toFixed(3)+' within 8%, against '+r.raw.toFixed(3)+' for the raw readings (Kalman, 1960)'; }
  // 2 the perceptron
  function perceptron(X,Y,maxEpochs=1000){ let w=[0,0,0], updates=0; for(let ep=0;ep<maxEpochs;ep++){ let errs=0; for(let i=0;i<X.length;i++){ const [a,b]=X[i], s=w[0]*a+w[1]*b+w[2]; if(Y[i]*s<=0){ w=[w[0]+Y[i]*a,w[1]+Y[i]*b,w[2]+Y[i]]; updates++; errs++; } } if(!errs) return {w,updates,converged:true}; } return {w,updates,converged:false}; }
  function checkPerceptron(f=perceptron){ const R=lcg(2), X=[], Y=[], u=[.6,-.8], c=.5; while(X.length<200){ const p=[R()*2-1,R()*2-1], m=(u[0]*p[0]+u[1]*p[1]+c); if(Math.abs(m)<.1) continue; X.push(p); Y.push(m>0?1:-1); }
    const Rr=Math.max(...X.map(([a,b])=>Math.hypot(a,b,1))), gamma=Math.min(...X.map(([a,b],i)=>Y[i]*(u[0]*a+u[1]*b+c)))/Math.hypot(u[0],u[1],c), bound=(Rr/gamma)**2; const r=f(X,Y);
    if(!r.converged) throw Error('did not converge on separable points'); if(r.updates>bound) throw Error('took '+r.updates+' updates, Novikoff allows '+bound.toFixed(0)); for(let i=0;i<X.length;i++) if(Y[i]*(r.w[0]*X[i][0]+r.w[1]*X[i][1]+r.w[2])<=0) throw Error('a point is still on the wrong side');
    const xor=f([[0,0],[1,1],[0,1],[1,0]],[-1,-1,1,1],500); if(xor.converged) throw Error('control: the perceptron learned XOR');
    return 'the perceptron learns a straight line through 200 separable points in '+r.updates+' corrections, inside Novikoff’s bound of '+bound.toFixed(0)+'; on XOR (control), which no straight line separates, it never settles (Rosenblatt 1958; Minsky and Papert 1969)'; }
  // 3 k-means
  function kmeans(P,k,R,iters=50){ let C=[...Array(k)].map(()=>P[(R()*P.length)|0].slice()), lab=new Int32Array(P.length), hist=[];
    for(let it=0;it<iters;it++){ let J=0; P.forEach((p,i)=>{ let b=0,bd=Infinity; C.forEach((c,j)=>{ const d=(p[0]-c[0])**2+(p[1]-c[1])**2; if(d<bd){ bd=d; b=j; } }); lab[i]=b; J+=bd; }); hist.push(J);
      C=C.map((c,j)=>{ const m=P.filter((_,i)=>lab[i]===j); return m.length?[m.reduce((s,p)=>s+p[0],0)/m.length,m.reduce((s,p)=>s+p[1],0)/m.length]:c; }); } return {C,lab,hist}; }
  function checkKmeans(f=kmeans){ const R=lcg(3), centres=[[-2,-2],[2,-2],[-2,2],[2,2]], P=[], T=[]; centres.forEach((c,j)=>{ for(let i=0;i<100;i++){ P.push([c[0]+gauss(R)*.4,c[1]+gauss(R)*.4]); T.push(j); } });
    let best=null; for(let s=0;s<5;s++){ const r=f(P,4,lcg(30+s)); for(let i=1;i<r.hist.length;i++) if(r.hist[i]>r.hist[i-1]+1e-9) throw Error('the spread went up between rounds'); if(!best||r.hist.at(-1)<best.hist.at(-1)) best=r; }
    const map=new Map(); let agree=0; for(let i=0;i<P.length;i++){ const key=best.lab[i]; if(!map.has(key)) map.set(key,new Array(4).fill(0)); map.get(key)[T[i]]++; } for(const v of map.values()) agree+=Math.max(...v);
    if(agree<396) throw Error('only '+agree+' of 400 points in the right group');
    return 'k-means on 400 points from 4 hidden groups: every round the total spread can only fall (it did, '+best.hist[0].toFixed(0)+' → '+best.hist.at(-1).toFixed(0)+'), and the best of 5 starts puts '+agree+' of 400 points with their true group (Lloyd 1957)'; }
  // 4 PageRank
  function pagerank(adj,d=.85,iters=200){ const n=adj.length; let r=new Float64Array(n).fill(1/n); for(let it=0;it<iters;it++){ const nr=new Float64Array(n).fill((1-d)/n); for(let i=0;i<n;i++){ const out=adj[i]; if(!out.length){ for(let j=0;j<n;j++) nr[j]+=d*r[i]/n; } else for(const j of out) nr[j]+=d*r[i]/out.length; } r=nr; } return r; }
  function solve(A,b){ const n=b.length, M=A.map((r,i)=>[...r,b[i]]); for(let c=0;c<n;c++){ let p=c; for(let r=c+1;r<n;r++) if(Math.abs(M[r][c])>Math.abs(M[p][c])) p=r; [M[c],M[p]]=[M[p],M[c]]; for(let r=0;r<n;r++){ if(r===c) continue; const f=M[r][c]/M[c][c]; for(let k=c;k<=n;k++) M[r][k]-=f*M[c][k]; } } return M.map((r,i)=>r[n]/r[i]); }
  function checkPagerank(f=pagerank){ const R=lcg(4), n=40, adj=[...Array(n)].map((_,i)=>{ const o=new Set(); const k=i%9===0?0:1+((R()*4)|0); while(o.size<k){ const j=(R()*n)|0; if(j!==i) o.add(j); } return [...o]; });
    const r=f(adj), s=r.reduce((a,b)=>a+b,0); if(Math.abs(s-1)>1e-12) throw Error('ranks sum to '+s);
    const d=.85, A=[...Array(n)].map((_,i)=>new Array(n).fill(0)); for(let i=0;i<n;i++){ for(let j=0;j<n;j++) A[j][i]+=adj[i].length?0:-d/n; for(const j of adj[i]) A[j][i]-=d/adj[i].length; } for(let i=0;i<n;i++) A[i][i]+=1; const x=solve(A,new Array(n).fill((1-d)/n));
    let err=0; for(let i=0;i<n;i++) err=Math.max(err,Math.abs(x[i]-r[i])); if(err>1e-10) throw Error('power iteration and the linear solve differ by '+err);
    const top=[...r.keys()].sort((a,b)=>r[b]-r[a])[0];
    return 'PageRank on a 40-page web (some pages linking nowhere): a random surfer who follows links 85% of the time ends up spread so that the ranks add to exactly 1, and 200 rounds of following agree with solving the linear equations directly to '+err.toExponential(0)+'; page '+top+' wins with '+(r[top]*100).toFixed(1)+'% (Brin and Page, 1998)'; }
  // 5 the Wallis product
  function wallis(n){ let p=1; for(let k=1;k<=n;k++){ const a=4*k*k; p*=a/(a-1); } return p; }
  function checkWallis(f=wallis){ for(const n of [10,1000,100000]){ const p=f(n), err=PI/2-p, pred=PI/(8*n); if(!(err>0)) throw Error('product overshot π/2'); if(Math.abs(err/pred-1)>.1) throw Error('n = '+n+': gap '+err+', expected about π/(8n) = '+pred); }
    return 'Wallis (1656): (2·2)/(1·3) · (4·4)/(3·5) · (6·6)/(5·7) · … creeps up to π/2: after 100,000 factors it gives '+(2*f(100000)).toFixed(9)+' for π, short by about π/(8n) each time, as predicted'; }
  // 6 Bell numbers
  function bellTriangle(n){ const B=[1]; let row=[1]; for(let i=1;i<=n;i++){ const nr=[row[row.length-1]]; for(const v of row) nr.push(nr[nr.length-1]+v); B.push(nr[0]); row=nr; } return B; }
  function setPartitions(n){ let c=0; const a=new Int32Array(n); (function go(i,m){ if(i===n){ c++; return; } for(let b=0;b<=m;b++){ a[i]=b; go(i+1,Math.max(m,b+1)); } })(0,0); return c; }
  function checkBell(f=bellTriangle){ const B=f(12); for(let n=0;n<=10;n++){ const b=n?setPartitions(n):1; if(B[n]!==b) throw Error('B('+n+') = '+B[n]+' by the triangle, '+b+' by listing every split'); }
    if(B[12]!==4213597) throw Error('B(12) = '+B[12]);
    return 'the ways to split n people into groups: 1, 1, 2, 5, 15, 52, 203, 877, 4,140, 21,147, 115,975 for n = 0…10, the same from Peirce’s triangle and from listing every split; 12 people can be grouped '+B[12].toLocaleString('en')+' ways'; }
  // 7 de Bruijn sequences
  function deBruijn(n){ const a=new Array(2*n).fill(0), out=[]; (function db(t,p){ if(t>n){ if(n%p===0) for(let j=1;j<=p;j++) out.push(a[j]); } else { a[t]=a[t-p]; db(t+1,p); for(let j=a[t-p]+1;j<2;j++){ a[t]=j; db(t+1,t); } } })(1,1); return out; }
  const isDB=(s,n)=>{ const L=s.length; if(L!==1<<n) return false; const seen=new Uint8Array(L); for(let i=0;i<L;i++){ let v=0; for(let k=0;k<n;k++) v=v*2+s[(i+k)%L]; if(seen[v]) return false; seen[v]=1; } return true; };
  function checkDeBruijn(f=deBruijn){ for(let n=1;n<=14;n++) if(!isDB(f(n),n)) throw Error('n = '+n+': not every '+n+'-bit word appears exactly once');
    for(const n of [3,4]){ const L=1<<n; let c=0; for(let m=0;m<(1<<L);m++){ const s=[...Array(L)].map((_,i)=>(m>>i)&1); if(isDB(s,n)) c++; } const want=(2**(2**(n-1)-n))*L; if(c!==want) throw Error('n = '+n+': '+c+' strings, theory '+want); }
    return 'a ring of 2ⁿ bits in which every n-bit word appears exactly once, built from Lyndon words, checked for n = 1…14 (16,384 bits holding every 14-bit word); counting by brute force there are exactly 2^(2^(n−1)−n) different rings for n = 3 and 4, as de Bruijn (1946) proved'; }
  // 8 Stirling's formula
  function logFact(n){ let s=0; for(let k=2;k<=n;k++) s+=Math.log(k); return s; }
  function checkStirling(f=logFact){ for(const n of [10,50,170]){ const st=.5*Math.log(TAU*n)+n*Math.log(n)-n, rel=Math.exp(f(n)-st)-1, pred=1/(12*n); if(Math.abs(rel/pred-1)>.02) throw Error('n = '+n+': n!/Stirling − 1 = '+rel+', expected ≈ 1/(12n)'); }
    const r10=Math.exp(logFact(10)-(.5*Math.log(TAU*10)+10*Math.log(10)-10));
    return 'n! ≈ √(2πn)(n/e)ⁿ: for 10! the formula is off by '+((r10-1)*100).toFixed(2)+'%, and at n = 10, 50 and 170 the shortfall is 1/(12n) to within 2% (de Moivre and Stirling, 1730)'; }
  // 9 integer partitions
  function partitionsEuler(N){ const p=new Array(N+1).fill(0); p[0]=1; for(let n=1;n<=N;n++){ let s=0; for(let k=1;;k++){ const g1=k*(3*k-1)/2, g2=k*(3*k+1)/2; if(g1>n) break; const sg=k%2?1:-1; s+=sg*p[n-g1]; if(g2<=n) s+=sg*p[n-g2]; } p[n]=s; } return p; }
  function checkPartitions(f=partitionsEuler){ const p=f(100), q=new Array(101).fill(0); q[0]=1; for(let part=1;part<=100;part++) for(let n=part;n<=100;n++) q[n]+=q[n-part];
    for(let n=0;n<=100;n++) if(p[n]!==q[n]) throw Error('p('+n+'): pentagonal '+p[n]+', direct '+q[n]); if(p[100]!==190569292) throw Error('p(100) = '+p[100]);
    for(let k=0;5*k+4<=100;k++) if(p[5*k+4]%5) throw Error('Ramanujan fails at '+(5*k+4));
    return 'the ways to write n as a sum of whole numbers: p(100) = 190,569,292, the same from Euler’s pentagonal recurrence and from direct counting for every n ≤ 100; and p(4), p(9), p(14) … p(99) are all multiples of 5, as Ramanujan noticed (1919)'; }
  // 10 the travelling salesman
  const tourLen=(P,t)=>{ let s=0; for(let i=0;i<t.length;i++){ const a=P[t[i]], b=P[t[(i+1)%t.length]]; s+=Math.hypot(a[0]-b[0],a[1]-b[1]); } return s; };
  function bruteTSP(P){ const n=P.length, rest=[...Array(n-1).keys()].map(i=>i+1); let best=Infinity, bt=null; (function go(arr,k){ if(k===arr.length){ if(arr[0]>arr[arr.length-1]) return; const t=[0,...arr], L=tourLen(P,t); if(L<best){ best=L; bt=t; } return; } for(let i=k;i<arr.length;i++){ [arr[k],arr[i]]=[arr[i],arr[k]]; go(arr,k+1); [arr[k],arr[i]]=[arr[i],arr[k]]; } })(rest,0); return {len:best,tour:bt}; }
  function twoOpt(P,t){ t=t.slice(); let improved=true; while(improved){ improved=false; for(let i=1;i<t.length-1;i++) for(let j=i+1;j<t.length;j++){ const a=P[t[i-1]], b=P[t[i]], c=P[t[j]], d=P[t[(j+1)%t.length]]; const dd=Math.hypot(a[0]-c[0],a[1]-c[1])+Math.hypot(b[0]-d[0],b[1]-d[1])-Math.hypot(a[0]-b[0],a[1]-b[1])-Math.hypot(c[0]-d[0],c[1]-d[1]); if(dd<-1e-12){ t.splice(i,j-i+1,...t.slice(i,j+1).reverse()); improved=true; } } } return t; }
  function checkTSP(f=bruteTSP){ const R=lcg(10); let hit=0, worst=1; for(let k=0;k<6;k++){ const P=[...Array(9)].map(()=>[R(),R()]), opt=f(P); let best=Infinity; for(let s=0;s<20;s++){ const t=[0,...[...Array(8).keys()].map(i=>i+1).sort(()=>R()-.5)]; best=Math.min(best,tourLen(P,twoOpt(P,t))); } if(best<opt.len-1e-9) throw Error('2-opt beat the brute-force optimum'); worst=Math.max(worst,best/opt.len); if(best<opt.len+1e-9) hit++; }
    return 'nine cities, all 20,160 round trips tried: 2-opt (keep uncrossing any two roads that cross) with 20 random starts found the true best tour in '+hit+' of 6 maps'+(worst>1+1e-9?' and was never more than '+((worst-1)*100).toFixed(1)+'% longer':'')+'; no shortcut ever beat the brute-force best'; }
  // 11 gradient descent in Jacobi space
  function gd(l1,l2,steps,eta){ let x=[1,1], hist=[]; for(let s=0;s<steps;s++){ x=[x[0]-eta*l1*x[0],x[1]-eta*l2*x[1]]; hist.push(Math.hypot(x[0],x[1])); } return hist; }
  function checkGD(f=gd){ const th=PI/6, A=[[3*Math.cos(th)**2+.3*Math.sin(th)**2,(3-.3)*Math.cos(th)*Math.sin(th)],[(3-.3)*Math.cos(th)*Math.sin(th),3*Math.sin(th)**2+.3*Math.cos(th)**2]];
    const tr=A[0][0]+A[1][1], det=A[0][0]*A[1][1]-A[0][1]**2, l1=(tr+Math.sqrt(tr*tr-4*det))/2, l2=(tr-Math.sqrt(tr*tr-4*det))/2; if(Math.abs(l1-3)>1e-12||Math.abs(l2-.3)>1e-12) throw Error('Jacobi axes wrong: '+l1+', '+l2);
    const kappa=l1/l2, eta=2/(l1+l2), h=f(l1,l2,60,eta), rate=Math.pow(h[59]/h[19],1/40), want=(kappa-1)/(kappa+1); if(Math.abs(rate-want)>1e-6) throw Error('shrinks by '+rate+' per step, theory (κ − 1)/(κ + 1) = '+want);
    const bad=f(l1,l2,40,2.2/l1); if(!(bad[39]>bad[0])) throw Error('control: a step past 2/λ_max should blow up');
    return 'rolling downhill on a tilted bowl: in its own principal axes (Jacobi space) the bowl has curvatures 3 and 0.3, and with the best step 2/(λ₁ + λ₂) the distance to the bottom shrinks by exactly (κ − 1)/(κ + 1) = '+want.toFixed(6)+' per step; a step past 2/λ_max (control) blows up'; }
  // 12 the Kelly criterion
  const kellyGrowth=(f,p,b)=>p*Math.log(1+b*f)+(1-p)*Math.log(1-f);
  function checkKelly(g=kellyGrowth){ const p=.6, b=1, fstar=p-(1-p)/b; let best=0, bf=0; for(let f=0;f<.99;f+=.0005){ const v=g(f,p,b); if(v>best){ best=v; bf=f; } } if(Math.abs(bf-fstar)>.001) throw Error('best fraction '+bf+', Kelly says '+fstar);
    const R=lcg(12), run=f=>{ let w=0; for(let i=0;i<20000;i++) w+=R()<p?Math.log(1+b*f):Math.log(1-f); return w/20000; }; const k=run(fstar), half=run(fstar/2), dbl=g(2*fstar,p,b);
    if(!(k>half&&half>0)) throw Error('simulation: Kelly '+k+', half '+half); if(!(dbl<0)) throw Error('double-Kelly should shrink the pot on average: '+dbl);
    return 'a 60% coin at even money: betting the fraction p − q/b = 20% of your pot each time grows it fastest ('+(Math.exp(best)*100-100).toFixed(2)+'% a bet on average); 20,000 simulated bets agree that half-Kelly grows slower, and betting double (40%) shrinks the pot on average ('+(dbl*100).toFixed(2)+'% a bet in the log) even though every bet is in your favour (Kelly, 1956)'; }
  // 13 the 3-SAT phase transition
  function dpll(cl,n){ const asg=new Int8Array(n+1); const go=()=>{ let changed=true; const trail=[]; while(changed){ changed=false; for(const c of cl){ let sat=false, un=0, last=0; for(const l of c){ const v=asg[Math.abs(l)]; if(!v){ un++; last=l; } else if((v>0)===(l>0)){ sat=true; break; } } if(sat) continue; if(!un){ for(const v of trail) asg[v]=0; return false; } if(un===1){ asg[Math.abs(last)]=last>0?1:-1; trail.push(Math.abs(last)); changed=true; } } }
      let v=0; for(let i=1;i<=n;i++) if(!asg[i]){ v=i; break; } if(!v) return true; for(const s of [1,-1]){ asg[v]=s; if(go()) return true; asg[v]=0; } for(const u of trail) asg[u]=0; return false; };
    return go()?Array.from(asg):null; }
  function rand3(n,m,R){ return [...Array(m)].map(()=>{ const vs=new Set(); while(vs.size<3) vs.add(1+((R()*n)|0)); return [...vs].map(v=>R()<.5?v:-v); }); }
  function checkSAT(f=dpll){ const R=lcg(13), n=20, frac=[]; for(const ratio of [3,4.26,6]){ let s=0; for(let t=0;t<40;t++){ const cl=rand3(n,Math.round(ratio*n),R), a=f(cl,n); if(a){ for(const c of cl) if(!c.some(l=>(a[Math.abs(l)]>0)===(l>0))) throw Error('the solver’s answer breaks a clause'); s++; } } frac.push(s/40); }
    if(!(frac[0]>.9&&frac[2]<.1)) throw Error('no transition: '+frac.join(', '));
    return 'random puzzles of 20 yes/no switches and 3-switch rules: with 3 rules per switch '+(frac[0]*100).toFixed(0)+'% can be satisfied, at 4.26 '+(frac[1]*100).toFixed(0)+'%, at 6 only '+(frac[2]*100).toFixed(0)+'%; every answer the solver gives is re-checked rule by rule (the satisfiability threshold, Mitchell, Selman and Levesque 1992)'; }
  // 14 the magic hexagon
  function magicHexagon(){ // 19 cells in rows of 3,4,5,4,3; every straight line (15 of them) sums to 38
    const rows=[[0,1,2],[3,4,5,6],[7,8,9,10,11],[12,13,14,15],[16,17,18]]; const cube=[]; rows.forEach((r,ri)=>r.forEach((c,ci)=>{ const q=ri<=2?ci-ri:ci-2, rr=ri-2; cube[c]=[q,rr]; }));
    const lines=[]; for(const dir of [[1,0],[0,1],[-1,1]]){ const groups=new Map(); cube.forEach(([q,r],c)=>{ const key=dir[0]===1&&dir[1]===0?r:dir[0]===0?q:q+r; if(!groups.has(key)) groups.set(key,[]); groups.get(key).push(c); }); for(const g of groups.values()) lines.push(g); }
    const order=[0,1,2,6,11,15,18,17,16,12,7,3,4,5,10,14,13,8,9]; const val=new Int32Array(19).fill(0), used=new Uint8Array(20); const sols=[];
    const lineOf=lines.map(l=>l.slice()); const ok=()=>{ for(const l of lineOf){ let s=0, full=true; for(const c of l){ if(!val[c]) full=false; s+=val[c]; } if(full?s!==38:s>=38+(l.some(c=>!val[c])?0:1)) return false; } return true; };
    (function go(k){ if(k===19){ sols.push(Array.from(val)); return; } const c=order[k]; for(let v=1;v<=19;v++){ if(used[v]) continue; val[c]=v; used[v]=1; if(ok()) go(k+1); val[c]=0; used[v]=0; } })(0);
    return {sols,lines}; }
  function checkHexagon(f=magicHexagon){ const {sols,lines}=f(); if(lines.length!==15) throw Error(lines.length+' lines'); if(sols.length!==12) throw Error(sols.length+' solutions, expected 12 (one hexagon, its 6 turns and 6 mirror images)');
    for(const s of sols) for(const l of lines) if(l.reduce((a,c)=>a+s[c],0)!==38) throw Error('a line does not sum to 38');
    return 'place 1 to 19 in a hexagon of 19 cells so every one of the 15 straight lines adds to 38: a complete search finds 12 arrangements, which are one single hexagon turned and flipped (Clifford Adams, 1957 after 47 years); no other size of magic hexagon exists'; }
  // ============ the fifteenth: the Vicsek flock (Vicsek et al. 1995) ============
  function vicsek({N=300,L=10,r=1,v=.05,eta=.3,steps=600,R}){ const B=[...Array(N)].map(()=>({x:R()*L,y:R()*L,a:R()*TAU})); const order=()=>{ let sx=0,sy=0; for(const b of B){ sx+=Math.cos(b.a); sy+=Math.sin(b.a); } return Math.hypot(sx,sy)/N; };
    const before=order(), cell=Math.ceil(L/r);
    function step(){ const grid=new Map(); B.forEach((b,i)=>{ const k=((b.x/r)|0)+','+((b.y/r)|0); if(!grid.has(k)) grid.set(k,[]); grid.get(k).push(i); }); const na=B.map(b=>{ let sx=0,sy=0; const cx=(b.x/r)|0, cy=(b.y/r)|0; for(let dx=-1;dx<=1;dx++) for(let dy=-1;dy<=1;dy++){ const k=(((cx+dx)%cell+cell)%cell)+','+(((cy+dy)%cell+cell)%cell); const list=grid.get(k); if(!list) continue; for(const j of list){ const o=B[j]; let ddx=Math.abs(o.x-b.x), ddy=Math.abs(o.y-b.y); ddx=Math.min(ddx,L-ddx); ddy=Math.min(ddy,L-ddy); if(ddx*ddx+ddy*ddy<=r*r){ sx+=Math.cos(o.a); sy+=Math.sin(o.a); } } } return Math.atan2(sy,sx)+eta*(R()-.5)*TAU; });
      B.forEach((b,i)=>{ b.a=na[i]; b.x=((b.x+v*Math.cos(b.a))%L+L)%L; b.y=((b.y+v*Math.sin(b.a))%L+L)%L; }); }
    for(let s=0;s<steps;s++) step(); return {B,step,order,before,after:order(),L}; }
  function checkVicsek(f=vicsek){ const on=f({R:lcg(41)}), off=f({R:lcg(41),eta:1});
    if(!(on.after>.8)) throw Error('birds that copy their neighbours reached only order '+on.after.toFixed(2)); if(!(off.after<.25)) throw Error('control: birds that ignore their neighbours (pure noise) lined up anyway ('+off.after.toFixed(2)+')');
    return 'the Vicsek flock: 300 birds, each flying at the average heading of birds within one length plus a random wobble; alignment climbs from '+on.before.toFixed(2)+' to '+on.after.toFixed(2)+' (1 = all one way); with the wobble turned to full (control) it stays at '+off.after.toFixed(2); }
  const CHECKS=[['1','checkKalman'],['2','checkPerceptron'],['3','checkKmeans'],['4','checkPagerank'],['5','checkWallis'],['6','checkBell'],['7','checkDeBruijn'],['8','checkStirling'],['9','checkPartitions'],['10','checkTSP'],['11','checkGD'],['12','checkKelly'],['13','checkSAT'],['14','checkHexagon']];
  const API={PI,TAU,lcg,gauss,kalman,checkKalman,perceptron,checkPerceptron,kmeans,checkKmeans,pagerank,solve,checkPagerank,wallis,checkWallis,bellTriangle,setPartitions,checkBell,deBruijn,isDB,checkDeBruijn,logFact,checkStirling,partitionsEuler,checkPartitions,tourLen,bruteTSP,twoOpt,checkTSP,gd,checkGD,kellyGrowth,checkKelly,dpll,rand3,checkSAT,magicHexagon,checkHexagon,vicsek,checkVicsek,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const vk=checkVicsek();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+vk+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=GLASS_LIB;
