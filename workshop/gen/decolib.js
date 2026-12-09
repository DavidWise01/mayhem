// DECO_LIB: fourteen Art Deco subjects and the fifteenth (the lanes: counterflowing walkers sort themselves into lanes, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const DECO_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const gcd=(a,b)=>{ a=Math.abs(a); b=Math.abs(b); while(b){ [a,b]=[b,a%b]; } return a; };
  const bgcd=(a,b)=>{ a=a<0n?-a:a; b=b<0n?-b:b; while(b){ [a,b]=[b,a%b]; } return a; };
  // 1 Pólya's urn
  function urn(steps,R){ let r=1,b=1; for(let i=0;i<steps;i++){ if(R()<r/(r+b)) r++; else b++; } return r/(r+b); }
  function urnExact(n){ // distribution of red after n draws: P(red = k+1) = 1/(n+1) for k = 0..n, by stepping the distribution
    let P=new Float64Array([1]); for(let s=0;s<n;s++){ const Q=new Float64Array(s+2); for(let k=0;k<=s;k++){ const r=k+1, t=s+2; Q[k+1]+=P[k]*r/t; Q[k]+=P[k]*(t-r)/t; } P=Q; } return P; }
  function checkUrn(f=urnExact){ const P=f(200); for(let k=0;k<=200;k++) if(Math.abs(P[k]-1/201)>1e-12) throw Error('after 200 draws P(red = '+(k+1)+') = '+P[k]+', not 1/201');
    const R=lcg(1), B=new Array(10).fill(0), T=20000; for(let i=0;i<T;i++) B[Math.min(9,Math.floor(urn(500,R)*10))]++; let chi=0; for(const c of B) chi+=(c-T/10)**2/(T/10); if(chi>27.9) throw Error('final shares not flat: χ² = '+chi.toFixed(1));
    return 'an urn starts with one red and one blue ball; draw one, put it back with another of its colour: after 200 draws every count of red from 1 to 201 is exactly equally likely (1/201 each), and 20,000 urns of 500 draws spread flat across all ten tenths (χ² = '+chi.toFixed(1)+', 9 degrees of freedom)'; }
  // 2 pancake sorting
  function pancakeNumber(n){ const start=[...Array(n).keys()].join(''); const seen=new Map([[start,0]]); let q=[start], d=0, max=0;
    while(q.length){ const nq=[]; for(const s of q){ for(let k=2;k<=n;k++){ const t=s.slice(0,k).split('').reverse().join('')+s.slice(k); if(!seen.has(t)){ seen.set(t,d+1); nq.push(t); } } } if(nq.length) max=d+1; q=nq; d++; } return {max,count:seen.size}; }
  const PANCAKE=[0,1,3,4,5,7,8];
  function checkPancake(f=pancakeNumber){ for(let n=1;n<=7;n++){ const r=f(n); let fact=1; for(let i=2;i<=n;i++) fact*=i; if(r.count!==fact) throw Error('n = '+n+': only '+r.count+' stacks reached'); if(r.max!==PANCAKE[n-1]) throw Error('n = '+n+': worst stack needs '+r.max+' flips, known '+PANCAKE[n-1]); }
    return 'searching every stack of up to 7 pancakes (5,040 orders for 7): a spatula flip of the top k sorts any stack, and the worst stacks need 0, 1, 3, 4, 5, 7, 8 flips; every order is reachable'; }
  // 3 the Frobenius coin problem
  function frobenius(coins,limit=2000){ const ok=new Uint8Array(limit+1); ok[0]=1; for(let v=1;v<=limit;v++) for(const c of coins) if(v>=c&&ok[v-c]){ ok[v]=1; break; } let last=-1; for(let v=0;v<=limit;v++) if(!ok[v]) last=v; return last; }
  function checkFrobenius(f=frobenius){ if(f([6,9,20])!==43) throw Error('nuggets 6, 9, 20: largest impossible order '+f([6,9,20]));
    for(let a=2;a<=15;a++) for(let b=a+1;b<=25;b++) if(gcd(a,b)===1&&f([a,b])!==a*b-a-b) throw Error(a+' and '+b+': '+f([a,b])+', not ab − a − b = '+(a*b-a-b));
    return 'boxes of 6, 9 and 20 nuggets: 43 is the largest order you cannot make exactly, and every order above it can be made; for two coin sizes a, b with no common factor the answer is always ab − a − b (checked for every pair up to 15 × 25)'; }
  // 4 Egyptian fractions (Fibonacci–Sylvester greedy)
  function egypt(p,q){ p=BigInt(p); q=BigInt(q); const out=[]; while(p>0n){ const d=(q+p-1n)/p; out.push(d); [p,q]=[p*d-q,q*d]; const g=bgcd(p,q); if(g>1n){ p/=g; q/=g; } } return out; }
  function checkEgypt(f=egypt){ let worst=0, wq=''; for(let q=2;q<=60;q++) for(let p=1;p<q;p++){ if(gcd(p,q)!==1) continue; const D=f(p,q); let N=0n, M=1n; for(const d of D){ N=N*d+M; M=M*d; const g=bgcd(N,M); N/=g; M/=g; }
      if(N!==BigInt(p)||M!==BigInt(q)) throw Error(p+'/'+q+' expansion sums to '+N+'/'+M); for(let i=1;i<D.length;i++) if(!(D[i]>D[i-1])) throw Error(p+'/'+q+' repeats a unit fraction'); if(D.length>p) throw Error(p+'/'+q+' needs more than '+p+' terms'); if(D.length>worst){ worst=D.length; wq=p+'/'+q; } }
    return 'every fraction p/q below 1 with q up to 60 is a sum of different unit fractions by the greedy rule (always take the largest 1/d that fits), summed back exactly in big integers, never more than p terms; the longest is '+wq+' with '+worst+' terms; 4/5 = 1/2 + 1/4 + 1/20'; }
  // 5 the Apollonian gasket (Descartes' circle theorem)
  function gasket(root=[-1,2,2,3],maxK=200){ const quads=[], seen=new Set(); const stack=[[root,-1]]; while(stack.length){ const [q,from]=stack.pop(); quads.push(q); for(let i=0;i<4;i++){ if(i===from) continue; const s=q.reduce((a,b)=>a+b,0)-q[i], n=2*s-q[i]; if(n>maxK) continue; const nq=q.slice(); nq[i]=n; stack.push([nq,i]); } } return quads; }
  function checkGasket(f=gasket){ const Q=f(); const curv=new Set(); for(const q of Q){ const s=q.reduce((a,b)=>a+b,0), s2=q.reduce((a,b)=>a+b*b,0); if(Math.abs(2*s2-s*s)>1e-9) throw Error('quadruple '+q+' breaks Descartes: 2Σk² ≠ (Σk)²'); for(const k of q){ if(!Number.isInteger(k)) throw Error('a curvature is not a whole number: '+k); curv.add(k); } }
    if(Q.length<100) throw Error('too few circles');
    return 'packing circles into a circle of curvature −1 starting from 2, 2, 3: all '+Q.length+' kissing quadruples up to curvature 200 obey Descartes’ rule 2(k₁² + k₂² + k₃² + k₄²) = (k₁ + k₂ + k₃ + k₄)², and every curvature is a whole number ('+curv.size+' different ones)'; }
  // 6 the tautochrone (cycloid)
  function slideTime(curve,y0,dt=2e-5){ // bead on a frictionless wire, released at rest at height y0 above the bottom; g = 1, r = 1; time to reach the bottom
    let t=0, s=curve.s(y0), v=0; while(s>0){ const a=-curve.slope(s); v+=a*dt; s+=v*dt; t+=dt; if(t>100) break; } return t; }
  const CYC={ s:y=>Math.sqrt(8*y), slope:s=>s/4 };  // cycloid with r = 1: arc length from the bottom s = √(8y), so the tangential pull is s/4
  const RAMP={ s:y=>y*Math.SQRT2, slope:s=>Math.SQRT1_2 }; // a 45° straight ramp
  function checkTautochrone(f=slideTime){ const T=[.3,.8,1.4,1.95].map(y=>f(CYC,y)), want=PI; for(const t of T) if(Math.abs(t-want)>2e-3) throw Error('on the cycloid a bead took '+t.toFixed(4)+', not π√(r/g) = '+want.toFixed(4));
    const S=[.3,1.95].map(y=>f(RAMP,y)); if(Math.abs(S[0]-S[1])<.2) throw Error('control: the straight ramp should not be a tautochrone');
    return 'beads let go from four different heights on an upside-down cycloid all reach the bottom after '+T.map(t=>t.toFixed(3)).join(', ')+' (π√(r/g) = 3.142, Huygens 1673); on a straight ramp (control) they take '+S.map(t=>t.toFixed(2)).join(' and '); }
  // 7 the bridges of Königsberg
  function eulerianBrute(n,E){ const used=new Uint8Array(E.length); const go=(v,k)=>{ if(k===E.length) return true; for(let i=0;i<E.length;i++){ if(used[i]) continue; const [a,b]=E[i]; if(a!==v&&b!==v) continue; used[i]=1; if(go(a===v?b:a,k+1)) return true; used[i]=0; } return false; }; for(let s=0;s<n;s++) if(go(s,0)) return true; return false; }
  const eulerRule=(n,E)=>{ const d=new Array(n).fill(0); for(const [a,b] of E){ d[a]++; d[b]++; } const odd=d.filter(x=>x%2).length; return odd===0||odd===2; };
  const KB=[[0,1],[0,1],[0,2],[0,2],[0,3],[1,3],[2,3]]; // land masses: 0 the island (Kneiphof), 1 north bank, 2 south bank, 3 east
  function checkKonigsberg(f=eulerianBrute){ if(f(4,KB)) throw Error('a walk over all seven bridges once was found'); const deg=[0,0,0,0]; for(const [a,b] of KB){ deg[a]++; deg[b]++; }
    const R=lcg(7); let n2=0; for(let t=0;t<300;t++){ const n=4, m=4+((R()*4)|0), E=[]; for(let i=0;i<m;i++){ const a=(R()*n)|0; let b=(R()*n)|0; if(b===a) b=(a+1)%n; E.push([a,b]); } const seen=new Set(), adj=[...Array(n)].map(()=>[]); for(const [a,b] of E){ adj[a].push(b); adj[b].push(a); } const st=[E[0][0]]; seen.add(E[0][0]); while(st.length){ const v=st.pop(); for(const w of adj[v]) if(!seen.has(w)){ seen.add(w); st.push(w); } } if([...Array(n).keys()].some(v=>adj[v].length&&!seen.has(v))) continue; if(f(n,E)!==eulerRule(n,E)) throw Error('a town where Euler’s rule and brute force disagree'); n2++; }
    const plus=KB.concat([[1,2]]); if(!f(4,plus)) throw Error('with an eighth bridge between the banks there should be a walk');
    return 'Königsberg’s seven bridges: trying every order, no walk crosses each exactly once; the land masses touch '+deg.join(', ')+' bridges, four odd counts where Euler (1736) allows at most two; '+n2+' random connected towns agree with his rule, and add an eighth bridge between the two banks and a walk appears at once (now only the island and the east land are odd)'; }
  // 8 amicable pairs
  function divSums(N){ const s=new Uint32Array(N+1); for(let d=1;d<=N/2;d++) for(let m=2*d;m<=N;m+=d) s[m]+=d; return s; }
  function amicable(N,s=divSums(N*2)){ const out=[]; for(let a=2;a<=N;a++){ const b=s[a]; if(b>a&&b<=2*N&&s[b]===a) out.push([a,b]); } return out; }
  function checkAmicable(f=amicable){ const P=f(20000), want='220,284|1184,1210|2620,2924|5020,5564|6232,6368|10744,10856|12285,14595|17296,18416'; if(P.map(p=>p.join()).join('|')!==want) throw Error('pairs found: '+P.map(p=>p.join('+')).join(' '));
    const td=n=>{ let s=1; for(let d=2;d*d<=n;d++) if(n%d===0){ s+=d; if(d*d!==n) s+=n/d; } return s; }; for(const [a,b] of P) if(td(a)!==b||td(b)!==a) throw Error(a+', '+b+' fail by trial division');
    return 'amicable numbers below 20,000: exactly 8 pairs, starting with 220 and 284 (each one’s divisors add up to the other) and ending with 17,296 and 18,416 (Fermat, 1636); each pair re-checked by trial division'; }
  // 9 the isoperimetric inequality
  function polyArea(P){ let a=0; for(let i=0;i<P.length;i++){ const [x1,y1]=P[i],[x2,y2]=P[(i+1)%P.length]; a+=x1*y2-x2*y1; } return Math.abs(a)/2; }
  const perim=P=>{ let L=0; for(let i=0;i<P.length;i++){ const [x1,y1]=P[i],[x2,y2]=P[(i+1)%P.length]; L+=Math.hypot(x2-x1,y2-y1); } return L; };
  function checkIsoperimetric(f=polyArea){ const R=lcg(9); let best=0; for(let t=0;t<5000;t++){ const n=3+((R()*12)|0), P=[...Array(n)].map((_,i)=>{ const a=i/n*TAU+(R()-.5)*.4, r=.5+R(); return [r*Math.cos(a),r*Math.sin(a)]; }); const q=4*PI*f(P)/perim(P)**2; if(q>1+1e-12) throw Error('a polygon beat the circle: Q = '+q); best=Math.max(best,q); }
    let prev=0; for(let n=3;n<=64;n++){ const P=[...Array(n)].map((_,i)=>[Math.cos(i/n*TAU),Math.sin(i/n*TAU)]), q=4*PI*f(P)/perim(P)**2, th=PI/(n*Math.tan(PI/n)); if(Math.abs(q-th)>1e-12) throw Error('regular '+n+'-gon'); if(!(q>prev)) throw Error('more sides did not help at n = '+n); prev=q; }
    return 'for a fence of fixed length, area ≤ length²/4π, with equality only for the circle: 5,000 random fences all fall short (best '+(best*100).toFixed(1)+'% of the circle), and regular polygons climb toward it with every side added ('+(prev*100).toFixed(3)+'% at 64 sides, exactly π/(n tan(π/n)))'; }
  // 10 the Steiner tree (soap film) on a square
  function steinerSquare(iter=4000){ // two free junctions joining the four corners of the unit square: (0,0)(1,0) to S1, (0,1)(1,1) to S2, S1–S2; minimise total length
    let s1=[.5,.3], s2=[.5,.7]; const C=[[0,0],[1,0],[0,1],[1,1]], d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
    const L=(a,b)=>d(a,C[0])+d(a,C[1])+d(b,C[2])+d(b,C[3])+d(a,b); let h=.05;
    for(let it=0;it<iter;it++){ let moved=false; for(const p of [s1,s2]) for(const [dx,dy] of [[h,0],[-h,0],[0,h],[0,-h]]){ const L0=L(s1,s2); p[0]+=dx; p[1]+=dy; if(L(s1,s2)<L0-1e-15) moved=true; else { p[0]-=dx; p[1]-=dy; } } if(!moved) h/=2; if(h<1e-12) break; }
    const ang=(p,a,b)=>{ const u=[a[0]-p[0],a[1]-p[1]], v=[b[0]-p[0],b[1]-p[1]]; return Math.acos((u[0]*v[0]+u[1]*v[1])/Math.hypot(...u)/Math.hypot(...v))*180/PI; };
    return {len:L(s1,s2),s1,s2,angles:[ang(s1,C[0],C[1]),ang(s1,C[0],s2),ang(s1,C[1],s2)]}; }
  function checkSteiner(f=steinerSquare){ const r=f(), want=1+Math.sqrt(3); if(Math.abs(r.len-want)>1e-9) throw Error('shortest network '+r.len.toFixed(6)+', expected 1 + √3 = '+want.toFixed(6)); for(const a of r.angles) if(Math.abs(a-120)>1e-4) throw Error('a junction angle is '+a.toFixed(3)+'°, not 120°');
    return 'joining the four corners of a square with the least road: two extra junctions give 1 + √3 = '+want.toFixed(6)+' (the two diagonals cost 2.828, three sides 3); at both junctions the roads meet at exactly 120°, as soap films do'; }
  // 11 Lucas–Lehmer
  function lucasLehmer(p){ if(p===2) return true; const M=(1n<<BigInt(p))-1n; let s=4n; for(let i=0;i<p-2;i++) s=(s*s-2n)%M; return s===0n; }
  function checkLucas(f=lucasLehmer){ const ps=[]; for(let p=2;p<=127;p++){ let pr=true; for(let d=2;d*d<=p;d++) if(p%d===0) pr=false; if(pr&&f(p)) ps.push(p); } if(ps.join()!=='2,3,5,7,13,17,19,31,61,89,107,127') throw Error('Mersenne exponents found: '+ps.join(', '));
    for(const p of [2,3,5,7,11,13,17,19,23,29,31]){ const M=2**p-1; let pr=M>1; for(let d=2;d*d<=M;d++) if(M%d===0){ pr=false; break; } if(pr!==f(p)) throw Error('2^'+p+' − 1: Lucas–Lehmer and trial division disagree'); }
    return 'the Lucas–Lehmer test (square, subtract 2, repeat p − 2 times) finds the 12 Mersenne primes 2^p − 1 with p ≤ 127: p = '+ps.join(', ')+'; for p ≤ 31 it agrees with plain trial division, including 2¹¹ − 1 = 23 × 89'; }
  // 12 Langford pairs
  function langford(n){ const a=new Int8Array(2*n); let count=0; (function go(k){ if(k===0){ count++; return; } for(let i=0;i+k+1<2*n;i++) if(!a[i]&&!a[i+k+1]){ a[i]=a[i+k+1]=k; go(k-1); a[i]=a[i+k+1]=0; } })(n); return count/2; }
  function checkLangford(f=langford){ const want={1:0,2:0,3:1,4:1,5:0,6:0,7:26,8:150}; for(let n=1;n<=8;n++){ const c=f(n); if(c!==want[n]) throw Error('n = '+n+': '+c+' arrangements, known '+want[n]); if((c>0)!==(n%4===0||n%4===3)) throw Error('Davies’ rule fails at '+n); }
    return 'Langford’s blocks (two 1s with one block between, two 2s with two between, …): the only way for three colours is 3 1 2 1 3 2, four colours have one, seven have 26 and eight have 150 (mirror images counted once); it is possible exactly when n leaves 0 or 3 on division by 4 (Davies, 1959)'; }
  // 13 the Bloom filter
  function bloom(m,k,n,R){ const mix=v=>{ v=Math.imul(v^(v>>>16),0x7feb352d); v=Math.imul(v^(v>>>15),0x846ca68b); return (v^(v>>>16))>>>0; }; const bits=new Uint8Array(m), h=x=>{ const out=[]; const a=mix(x)%m, b=1+mix(x^0x5bd1e995)%(m-1); for(let i=0;i<k;i++) out.push((a+i*b)%m); return out; };
    const S=new Set(); while(S.size<n) S.add((R()*1e9)|0); for(const x of S) for(const i of h(x)) bits[i]=1; for(const x of S) if(!h(x).every(i=>bits[i])) return {fn:1};
    let fp=0, t=0; while(t<100000){ const y=(R()*1e9)|0; if(S.has(y)) continue; t++; if(h(y).every(i=>bits[i])) fp++; } return {fn:0,fp:fp/t}; }
  function checkBloom(f=bloom){ const m=10007, n=1000; for(const k of [3,7]){ const r=f(m,k,n,lcg(k)); if(r.fn) throw Error('a stored item was reported missing'); const th=(1-Math.exp(-k*n/m))**k; if(Math.abs(r.fp-th)/th>.12) throw Error('k = '+k+': false alarms '+r.fp+', theory '+th); }
    const r7=f(m,7,n,lcg(7)), th7=(1-Math.exp(-7*1000/10007))**7;
    return 'a 10,007-bit Bloom filter (a prime length, so double hashing visits every bit) holding 1,000 items never forgets one it was given, and with 7 hash functions it raises a false alarm '+(r7.fp*100).toFixed(2)+'% of the time on 100,000 strangers (theory (1 − e^(−kn/m))^k = '+(th7*100).toFixed(2)+'%), using 10 bits an item'; }
  // 14 Rényi's parking problem
  function park(L,R){ // cars of length 1 park at uniformly random free spots on a kerb of length L until no gap of length ≥ 1 remains (exact recursive gap filling)
    let parked=0; const st=[L]; while(st.length){ const g=st.pop(); if(g<1) continue; const x=R()*(g-1); parked++; st.push(x,g-1-x); } return parked/L; }
  const RENYI=0.7475979202534114;
  function checkParking(f=park){ const R=lcg(14); let s=0; const T=400; for(let i=0;i<T;i++) s+=f(2000,R); s/=T; if(Math.abs(s-RENYI)>.002) throw Error('kerb filled to '+s.toFixed(4)+', Rényi says '+RENYI.toFixed(4));
    return 'cars parking at random spots on a long kerb until nobody else fits fill '+(s*100).toFixed(2)+'% of it (400 kerbs of 2,000 car lengths); Rényi (1958): 74.76%, a quarter of the kerb wasted with no rule broken'; }
  // ============ the fifteenth: the lanes (counterflowing walkers sort themselves) ============
  function lanes({W=60,H=30,N=500,steps=1500,R,smart=true}){ const g=new Int8Array(W*H), P=[]; while(P.length<N){ const i=(R()*W*H)|0; if(g[i]) continue; const d=P.length%2?1:-1; g[i]=d; P.push({x:i%W,y:(i/W)|0,d}); }
    const at=(x,y)=>((y+H)%H)*W+((x+W)%W);
    const order=()=>{ let s=0,n=0; for(let y=0;y<H;y++){ let r=0,l=0; for(let x=0;x<W;x++){ const v=g[y*W+x]; if(v>0) r++; else if(v<0) l++; } if(r+l){ s+=Math.abs(r-l); n+=r+l; } } return n?s/n:0; };
    const before=order();
    function step(){ for(let k=P.length-1;k>0;k--){ const j=(R()*(k+1))|0; [P[k],P[j]]=[P[j],P[k]]; }
      for(const p of P){ const ahead=at(p.x+p.d,p.y); let tx=p.x, ty=p.y;
        if(smart){ if(!g[ahead]){ tx=p.x+p.d; } else if(g[ahead]===-p.d){ const dy=R()<.5?1:-1; if(!g[at(p.x,p.y+dy)]) ty=p.y+dy; else if(!g[at(p.x,p.y-dy)]) ty=p.y-dy; } }
        else { const r=R(); if(r<.5){ if(!g[ahead]) tx=p.x+p.d; } else { const dy=r<.75?1:-1; if(!g[at(p.x,p.y+dy)]) ty=p.y+dy; } }
        if(tx!==p.x||ty!==p.y){ g[at(p.x,p.y)]=0; p.x=((tx%W)+W)%W; p.y=((ty%H)+H)%H; g[at(p.x,p.y)]=p.d; } } }
    for(let s=0;s<steps;s++) step(); return {before,after:order(),g,P,W,H,step,order}; }
  function checkLanes(f=lanes){ const on=f({R:lcg(21)}), off=f({R:lcg(21),smart:false});
    if(!(on.after>.6&&on.after>on.before*3)) throw Error('walkers who step aside only reached lane order '+on.after.toFixed(2)+' (from '+on.before.toFixed(2)+')');
    if(!(off.after<on.before*2.2)) throw Error('control: walkers who sidestep at random formed lanes anyway ('+off.after.toFixed(2)+')');
    return 'the lanes: 500 walkers, half going east and half west on a 60 × 30 corridor, each stepping aside only when someone walks straight at them; lane order (how one-way each row is) climbs from '+on.before.toFixed(2)+' to '+on.after.toFixed(2)+'; walkers who sidestep at random (control) reach '+off.after.toFixed(2); }
  const CHECKS=[['1','checkUrn'],['2','checkPancake'],['3','checkFrobenius'],['4','checkEgypt'],['5','checkGasket'],['6','checkTautochrone'],['7','checkKonigsberg'],['8','checkAmicable'],['9','checkIsoperimetric'],['10','checkSteiner'],['11','checkLucas'],['12','checkLangford'],['13','checkBloom'],['14','checkParking']];
  const API={PI,TAU,lcg,gcd,urn,urnExact,checkUrn,pancakeNumber,checkPancake,frobenius,checkFrobenius,egypt,checkEgypt,gasket,checkGasket,slideTime,CYC,RAMP,checkTautochrone,KB,eulerianBrute,eulerRule,checkKonigsberg,divSums,amicable,checkAmicable,polyArea,perim,checkIsoperimetric,steinerSquare,checkSteiner,lucasLehmer,checkLucas,langford,checkLangford,bloom,checkBloom,park,RENYI,checkParking,lanes,checkLanes,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const ln=checkLanes();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+ln+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=DECO_LIB;
