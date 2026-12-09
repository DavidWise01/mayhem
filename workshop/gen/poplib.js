// POP_LIB: the mathematics behind thirteen pop-art panels and the fourteenth, the comic book that checks them all.
const POP_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, hyp=Math.hypot;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  // 1 ---- Game of Life (torus)
  function life(g,W,H){ const n=new Uint8Array(W*H); for(let y=0;y<H;y++) for(let x=0;x<W;x++){ let c=0; for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++) if(dx||dy) c+=g[((y+dy+H)%H)*W+(x+dx+W)%W]; const a=g[y*W+x]; n[y*W+x]=(c===3||(a&&c===2))?1:0; } return n; }
  const place=(W,H,cells,ox,oy)=>{ const g=new Uint8Array(W*H); for(const [x,y] of cells) g[(oy+y)*W+ox+x]=1; return g; };
  const GLIDER=[[1,0],[2,1],[0,2],[1,2],[2,2]], DIEHARD=[[6,0],[0,1],[1,1],[1,2],[5,2],[6,2],[7,2]];
  function checkLife(step=life){ const W=40,H=40; let g=place(W,H,GLIDER,5,5); for(let i=0;i<4;i++) g=step(g,W,H); const want=place(W,H,GLIDER,6,6); if(g.some((v,i)=>v!==want[i])) throw Error('glider did not reappear one cell diagonally after 4 generations');
    let b=place(W,H,[[0,0],[1,0],[2,0]],10,10); const b0=b.slice(); b=step(b,W,H); if(b.every((v,i)=>v===b0[i])) throw Error('blinker did not blink'); b=step(b,W,H); if(b.some((v,i)=>v!==b0[i])) throw Error('blinker period is not 2');
    const D=80; let d=place(D,D,DIEHARD,36,38), gen=0; while(d.some(v=>v)&&gen<200){ d=step(d,D,D); gen++; } if(gen!==130) throw Error('diehard died at generation '+gen+', not 130');
    return 'a glider reappears one cell along the diagonal every 4 generations; a blinker has period 2; diehard (7 cells) lives exactly 130 generations and vanishes'; }
  // 2 ---- Kuramoto fireflies, Lorentzian frequencies of half-width γ: Kc = 2γ, r∞ = √(1 − Kc/K)
  function kuramoto(N,K,gam,R,T=60,dt=.05){ const w=new Float64Array(N), th=new Float64Array(N); for(let i=0;i<N;i++){ w[i]=gam*Math.tan(PI*(R()-.5)); th[i]=R()*TAU; } let rs=0,n=0;
    for(let t=0;t<T;t+=dt){ let C=0,S=0; for(let i=0;i<N;i++){ C+=Math.cos(th[i]); S+=Math.sin(th[i]); } C/=N; S/=N; const r=hyp(C,S), psi=Math.atan2(S,C); for(let i=0;i<N;i++) th[i]+=dt*(w[i]+K*r*Math.sin(psi-th[i])); if(t>T*.6){ rs+=r; n++; } } return rs/n; }
  function checkKuramoto(k=kuramoto){ const g=.5, hi=k(3000,4*g,g,lcg(7)), lo=k(3000,.8*g,g,lcg(8)), want=Math.sqrt(1-.5);
    if(Math.abs(hi-want)>.06) throw Error('at K = 4γ the order is '+hi.toFixed(3)+', theory √(1 − Kc/K) = '+want.toFixed(3)); if(lo>.12) throw Error('below Kc the fireflies synchronised anyway (r = '+lo.toFixed(3)+')');
    return '3,000 fireflies: above the critical coupling (K = 4γ) they settle to order r = '+hi.toFixed(3)+' (Kuramoto: √(1 − 2γ/K) = 0.707); below it (K = 0.8γ) r = '+lo.toFixed(3)+', no sync'; }
  // 3 ---- Dijkstra vs Bellman–Ford
  function graph(n,R){ const E=[]; for(let i=0;i<n;i++) for(let j=0;j<n;j++) if(i!==j&&R()<.18) E.push([i,j,1+R()*9]); return E; }
  function dijkstra(n,E,s){ const adj=[...Array(n)].map(()=>[]); for(const [a,b,w] of E) adj[a].push([b,w]); const d=new Array(n).fill(Infinity), done=new Array(n).fill(false); d[s]=0;
    for(let it=0;it<n;it++){ let u=-1; for(let i=0;i<n;i++) if(!done[i]&&(u<0||d[i]<d[u])) u=i; if(u<0||d[u]===Infinity) break; done[u]=true; for(const [v,w] of adj[u]) if(d[u]+w<d[v]) d[v]=d[u]+w; } return d; }
  function bellman(n,E,s){ const d=new Array(n).fill(Infinity); d[s]=0; for(let i=0;i<n-1;i++) for(const [a,b,w] of E) if(d[a]+w<d[b]) d[b]=d[a]+w; return d; }
  function checkDijkstra(f=dijkstra){ const R=lcg(3); let pairs=0; for(let t=0;t<60;t++){ const n=12+(R()*20|0), E=graph(n,R), d=f(n,E,0), b=bellman(n,E,0); for(let i=0;i<n;i++){ if(!(d[i]===b[i]||Math.abs(d[i]-b[i])<1e-9)) throw Error('Dijkstra and Bellman–Ford disagree'); pairs++; }
      for(const [a,c,w] of E) if(d[a]+w<d[c]-1e-9) throw Error('a shorter path was missed (triangle inequality broken)'); }
    return '60 random weighted graphs, '+pairs+' distances: Dijkstra’s greedy answer equals Bellman–Ford’s exhaustive one every time, and no edge offers a shortcut'; }
  // 4 ---- L-system tree
  function lsys(ax,rules,n){ let s=ax; for(let i=0;i<n;i++){ let o=''; for(const c of s) o+=rules[c]||c; s=o; } return s; }
  const TREE={ax:'X',rules:{X:'F[+X][-X]FX',F:'FF'}};
  function checkLsys(f=lsys){ for(let n=0;n<=7;n++){ const s=f(TREE.ax,TREE.rules,n), F=[...s].filter(c=>c==='F').length, X=[...s].filter(c=>c==='X').length;
      if(X!==Math.pow(3,n)) throw Error('generation '+n+' has '+X+' buds, not 3^n'); if(F!==fcount(n)) throw Error('stem count off at '+n); let depth=0; for(const c of s){ if(c==='[') depth++; if(c===']') depth--; if(depth<0) throw Error('branch closed before opening'); } if(depth) throw Error('unclosed branch'); }
    return 'for 7 generations: buds triple each time (3ⁿ), stem segments follow F(n+1) = 2F(n) + 2·3ⁿ, and every branch that opens closes'; }
  function fcount(n){ let F=0,X=1; for(let i=0;i<n;i++){ const nF=2*F+2*X; X=3*X; F=nF; } return F; }
  // 5 ---- Lloyd relaxation of Voronoi cells (energy only goes down)
  function lloyd(S,R,iters,M=6000){ const P=[...Array(M)].map(()=>[R(),R()]), E=[]; S=S.map(s=>s.slice());
    for(let it=0;it<iters;it++){ const sx=new Float64Array(S.length),sy=new Float64Array(S.length),c=new Float64Array(S.length); let e=0; for(const p of P){ let b=0,bd=9; for(let i=0;i<S.length;i++){ const d=(p[0]-S[i][0])**2+(p[1]-S[i][1])**2; if(d<bd){ bd=d; b=i; } } e+=bd; sx[b]+=p[0]; sy[b]+=p[1]; c[b]++; }
      E.push(e/M); S=S.map((s,i)=>c[i]?[sx[i]/c[i],sy[i]/c[i]]:s); } return {S,E}; }
  function checkLloyd(f=lloyd){ const R=lcg(11), S=[...Array(24)].map(()=>[R(),R()]), r=f(S,lcg(12),25); for(let i=1;i<r.E.length;i++) if(r.E[i]>r.E[i-1]+1e-12) throw Error('energy went up at step '+i);
    const drop=1-r.E[r.E.length-1]/r.E[0]; if(drop<.2) throw Error('relaxation barely moved');
    return '24 seeds, 25 rounds of "move each seed to the middle of its cell": the spread energy never rises once and falls by '+(100*drop).toFixed(0)+'% as the cells even out toward honeycomb'; }
  // 6 ---- boids (alignment only, Vicsek-like with no noise)
  function flock(N,R,align,steps=300){ const B=[...Array(N)].map(()=>({x:R()*10,y:R()*10,a:R()*TAU})); const r2=4;
    for(let s=0;s<steps;s++){ const na=B.map(b=>{ let C=0,S=0; for(const o of B){ const dx=o.x-b.x, dy=o.y-b.y; if(dx*dx+dy*dy<r2){ C+=Math.cos(o.a); S+=Math.sin(o.a); } } return b.a+align*Math.atan2(Math.sin(Math.atan2(S,C)-b.a),Math.cos(Math.atan2(S,C)-b.a)); });
      B.forEach((b,i)=>{ b.a=na[i]; b.x=(b.x+Math.cos(b.a)*.05+10)%10; b.y=(b.y+Math.sin(b.a)*.05+10)%10; }); }
    let C=0,S=0; for(const b of B){ C+=Math.cos(b.a); S+=Math.sin(b.a); } return hyp(C,S)/N; }
  function checkFlock(f=flock){ const on=f(150,lcg(5),.5), off=f(150,lcg(5),0); if(on<.95) throw Error('with alignment the flock only reached order '+on.toFixed(3)); if(off>.25) throw Error('without alignment the birds lined up anyway ('+off.toFixed(3)+')');
    return '150 birds that each turn halfway toward their neighbours’ average heading end up flying together (order '+on.toFixed(3)+' of 1); control, with the rule off, they stay scattered ('+off.toFixed(3)+')'; }
  // 7 ---- Bézier curves
  function casteljau(P,t){ let Q=P.map(p=>p.slice()); while(Q.length>1){ const N=[]; for(let i=0;i<Q.length-1;i++) N.push([Q[i][0]+(Q[i+1][0]-Q[i][0])*t,Q[i][1]+(Q[i+1][1]-Q[i][1])*t]); Q=N; } return Q[0]; }
  const binom=(n,k)=>{ let r=1; for(let i=1;i<=k;i++) r=r*(n-k+i)/i; return r; };
  function bernstein(P,t){ const n=P.length-1; let x=0,y=0; P.forEach((p,i)=>{ const b=binom(n,i)*Math.pow(t,i)*Math.pow(1-t,n-i); x+=b*p[0]; y+=b*p[1]; }); return [x,y]; }
  function checkBezier(f=casteljau){ const R=lcg(17); let worst=0; for(let k=0;k<40;k++){ const n=2+(R()*6|0), P=[...Array(n+1)].map(()=>[R()*10,R()*10]);
      for(let i=0;i<=50;i++){ const t=i/50, a=f(P,t), b=bernstein(P,t); worst=Math.max(worst,hyp(a[0]-b[0],a[1]-b[1])); } const h=1e-6, d=f(P,h), want=[n*(P[1][0]-P[0][0]),n*(P[1][1]-P[0][1])]; if(hyp((d[0]-P[0][0])/h-want[0],(d[1]-P[0][1])/h-want[1])>1e-3*hyp(...want)+1e-3) throw Error('starting direction is not n·(P1 − P0)');
      const e=f(P,1); if(hyp(e[0]-P[n][0],e[1]-P[n][1])>1e-12) throw Error('curve does not end on the last point'); }
    if(worst>1e-12) throw Error('de Casteljau and Bernstein disagree by '+worst); return '40 random curves of degree 2–7: repeated "go part of the way" (de Casteljau) equals the Bernstein polynomial to '+worst.toExponential(0)+'; every curve starts heading n·(P1 − P0) and ends exactly on the last point'; }
  // 8 ---- Hilbert curve
  function d2xy(n,d){ let x=0,y=0,t=d; for(let s=1;s<n;s*=2){ const rx=1&(t/2), ry=1&(t^rx); if(ry===0){ if(rx===1){ x=s-1-x; y=s-1-y; } [x,y]=[y,x]; } x+=s*rx; y+=s*ry; t=Math.floor(t/4); } return [x,y]; }
  function checkHilbert(f=d2xy){ for(let o=1;o<=7;o++){ const n=1<<o, seen=new Set(); let p=f(n,0); for(let d=0;d<n*n;d++){ const q=f(n,d), key=q[0]*n+q[1]; if(seen.has(key)) throw Error('a square visited twice (order '+o+')'); seen.add(key); if(d&&Math.abs(q[0]-p[0])+Math.abs(q[1]-p[1])!==1) throw Error('the curve jumps at step '+d+' (order '+o+')'); p=q; } }
    return 'orders 1–7 (up to 16,384 squares): the curve visits every square exactly once, each step to a neighbour, a line that fills a square'; }
  // 9 ---- site percolation on the square lattice (pc ≈ 0.5927)
  function spans(L,p,R){ const open=new Uint8Array(L*L).map(()=>R()<p?1:0), seen=new Uint8Array(L*L), st=[]; for(let x=0;x<L;x++) if(open[x]){ seen[x]=1; st.push(x); }
    while(st.length){ const i=st.pop(), x=i%L, y=(i/L)|0; if(y===L-1) return true; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx, Y=y+dy; if(X<0||Y<0||X>=L||Y>=L) continue; const j=Y*L+X; if(open[j]&&!seen[j]){ seen[j]=1; st.push(j); } } } return false; }
  function checkPerc(f=spans){ const R=lcg(23), T=200, frac=p=>{ let c=0; for(let t=0;t<T;t++) if(f(64,p,R)) c++; return c/T; }, lo=frac(.5), hi=frac(.69);
    if(lo>.15) throw Error('at p = 0.50 it spanned '+(lo*100).toFixed(0)+'% of the time'); if(hi<.85) throw Error('at p = 0.69 it spanned only '+(hi*100).toFixed(0)+'%');
    return '200 grids of 64×64 each: with half the squares open, a path crosses top to bottom only '+(lo*100).toFixed(0)+'% of the time; at 69% open it crosses '+(hi*100).toFixed(0)+'%: the switch is near p_c ≈ 0.593'; }
  // 10 ---- 2D Ising, Metropolis vs Onsager
  function ising(L,T,R,sweeps){ const s=new Int8Array(L*L).fill(1); let m=0,n=0; for(let sw=0;sw<sweeps;sw++){ for(let k=0;k<L*L;k++){ const i=(R()*L*L)|0, x=i%L, y=(i/L)|0, nb=s[y*L+(x+1)%L]+s[y*L+(x+L-1)%L]+s[((y+1)%L)*L+x]+s[((y+L-1)%L)*L+x], dE=2*s[i]*nb; if(dE<=0||R()<Math.exp(-dE/T)) s[i]=-s[i]; }
      if(sw>sweeps/2){ let M=0; for(const v of s) M+=v; m+=Math.abs(M)/(L*L); n++; } } return {m:m/n,s}; }
  const onsager=T=>{ const x=Math.pow(Math.sinh(2/T),-4); return x<1?Math.pow(1-x,1/8):0; };
  function checkIsing(f=ising){ const c=f(32,1.6,lcg(31),600), h=f(32,4,lcg(32),600), want=onsager(1.6);
    if(Math.abs(c.m-want)>.02) throw Error('at T = 1.6 the magnet holds '+c.m.toFixed(3)+'; Onsager says '+want.toFixed(3)); if(h.m>.15) throw Error('at T = 4 the magnet stayed magnetised ('+h.m.toFixed(3)+')');
    return 'cold (T = 1.6) the 32×32 magnet holds magnetisation '+c.m.toFixed(3)+' (Onsager’s exact '+want.toFixed(3)+'); hot (T = 4, above T_c = 2.269) it melts to '+h.m.toFixed(3); }
  // 11 ---- Gibbs phenomenon
  const sq=(x,N)=>{ let s=0; for(let k=1;k<=N;k+=2) s+=Math.sin(k*x)/k; return 4/PI*s; };
  function checkGibbs(f=sq){ const G=2/PI*1.851937051982466; for(const N of [101,1001]){ let mx=0; for(let i=1;i<4000;i++){ const x=i*PI/(N*400); mx=Math.max(mx,f(x,N)); } if(Math.abs(mx-G)>2e-3) throw Error('overshoot with '+N+' terms is '+mx.toFixed(5)+', not '+G.toFixed(5)); }
    if(Math.abs(f(PI/2,2001)-1)>1e-3) throw Error('does not converge in the middle');
    return 'adding odd sine waves to build a square wave always overshoots the corner to '+G.toFixed(5)+' (9% of the jump, Gibbs), with 101 terms or 1,001: more terms squeeze the bump but never shrink it; mid-step it converges to 1'; }
  // 12 ---- Fermat's lifeguard: least time ⇒ Snell's law
  function fastest(A,B,v1,v2){ const dT=x=>(x-A[0])/hyp(x-A[0],A[1])/v1-(B[0]-x)/hyp(B[0]-x,B[1])/v2; let lo=Math.min(A[0],B[0])-50,hi=Math.max(A[0],B[0])+50; for(let i=0;i<200;i++){ const m=(lo+hi)/2; if(dT(m)>0) hi=m; else lo=m; } return (lo+hi)/2; }
  function checkFermat(f=fastest){ const R=lcg(41); let worst=0; for(let k=0;k<200;k++){ const A=[R()*4,1+R()*4], B=[2+R()*6,-(1+R()*4)], v1=1+R()*3, v2=.3+R()*2, x=f(A,B,v1,v2);
      const s1=(x-A[0])/hyp(x-A[0],A[1]), s2=(B[0]-x)/hyp(B[0]-x,B[1]); const e=Math.abs(s1/v1-s2/v2); worst=Math.max(worst,e); if(e>1e-12) throw Error('fastest route breaks Snell’s law'); }
    return '200 random beaches: the quickest run-then-swim point always satisfies sin θ₁/v₁ = sin θ₂/v₂ (to '+worst.toExponential(0)+'), Snell’s law from least time'; }
  // 13 ---- Benford's law for 2^n
  function leading(N){ const c=new Array(10).fill(0); let l=0; const L2=Math.log10(2); for(let n=1;n<=N;n++){ l=(l+L2)%1; c[Math.floor(Math.pow(10,l))]++; } return c; }
  function checkBenford(f=leading){ const N=10000, c=f(N); let worst=0; for(let d=1;d<=9;d++){ const e=Math.abs(c[d]/N-Math.log10(1+1/d)); worst=Math.max(worst,e); if(e>.002) throw Error('digit '+d+' leads '+(c[d]/N*100).toFixed(2)+'% of the time, Benford says '+(100*Math.log10(1+1/d)).toFixed(2)+'%'); }
    if(c[1]!==3010) throw Error('expected 3010 powers of 2 starting with 1 among 2^1…2^10000, got '+c[1]);
    return '2¹ … 2¹⁰⁰⁰⁰: '+c[1]+' start with 1 ('+(c[1]/N*100).toFixed(2)+'%), and every first digit d appears log₁₀(1 + 1/d) of the time to within '+(worst*100).toFixed(2)+' points: Benford’s law'; }
  const CHECKS=[['1','checkLife'],['2','checkKuramoto'],['3','checkDijkstra'],['4','checkLsys'],['5','checkLloyd'],['6','checkFlock'],['7','checkBezier'],['8','checkHilbert'],['9','checkPerc'],['10','checkIsing'],['11','checkGibbs'],['12','checkFermat'],['13','checkBenford']];
  const API={PI,TAU,lcg,life,place,GLIDER,DIEHARD,checkLife,kuramoto,checkKuramoto,graph,dijkstra,bellman,checkDijkstra,lsys,TREE,fcount,checkLsys,lloyd,checkLloyd,flock,checkFlock,casteljau,bernstein,checkBezier,d2xy,checkHilbert,spans,checkPerc,ising,onsager,checkIsing,sq,checkGibbs,fastest,checkFermat,leading,checkBenford,CHECKS};
  API.checkAll=function(){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 panels failed: '+bad.map(r=>r.n+' '+r.err).join('; '));
    let caught=false; try{ API.checkLife((g,W,H)=>g.slice()); }catch(e){ caught=true; } if(!caught) throw Error('the frozen-glider impostor was passed');
    API.lastAll=res; return 'all 13 panels re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); an impostor universe where nothing ever moves was caught'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=POP_LIB;
