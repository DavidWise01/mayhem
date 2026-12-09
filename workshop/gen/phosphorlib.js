// PHOSPHOR_LIB: fourteen green-screen subjects and the fifteenth (the termites: Resnick's chip-piling, all fourteen, a blind colony).
// The foraging colony and its emergence check come from UKIYO_LIB, loaded alongside.
const PHOSPHOR_LIB=(function(){
  'use strict';
  const PI=Math.PI, TAU=2*PI, E=Math.E;
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const binom=(n,k)=>{ let r=1; for(let i=1;i<=k;i++) r=r*(n-k+i)/i; return r; };
  // 1 coupon collector
  const H=n=>{ let s=0; for(let k=1;k<=n;k++) s+=1/k; return s; };
  function couponChain(n){ // expected draws from k-collected state, solved backwards: E_k = 1 + (k/n) E_k + ((n-k)/n) E_{k+1}
    let e=0; for(let k=n-1;k>=0;k--) e=(1+(n-k)/n*e)/((n-k)/n); return e; }
  function couponSim(n,R){ const seen=new Uint8Array(n); let got=0, d=0; while(got<n){ const c=(R()*n)|0; d++; if(!seen[c]){ seen[c]=1; got++; } } return d; }
  function checkCoupon(f=couponChain){ const n=50, th=n*H(n); if(Math.abs(f(n)-th)>1e-9) throw Error('chain gives '+f(n)+', n·H(n) = '+th);
    const R=lcg(50); let s=0; const T=5000; for(let i=0;i<T;i++) s+=couponSim(n,R); s/=T; if(Math.abs(s-th)/th>.02) throw Error('5,000 collections averaged '+s.toFixed(1));
    return 'collecting all 50 stickers takes on average n·H(n) = '+th.toFixed(2)+' packets (the Markov chain solved backwards agrees to 10⁻⁹); 5,000 simulated collections averaged '+s.toFixed(1)+'; the last sticker alone costs 50'; }
  // 2 derangements
  const derangeRec=n=>{ let a=1,b=0; if(n===0) return 1; for(let k=2;k<=n;k++){ [a,b]=[b,(k-1)*(a+b)]; } return b; };
  function derangeBrute(n){ const p=[...Array(n).keys()]; let c=0; (function go(i){ if(i===n){ if(p.every((v,j)=>v!==j)) c++; return; } for(let j=i;j<n;j++){ [p[i],p[j]]=[p[j],p[i]]; go(i+1); [p[i],p[j]]=[p[j],p[i]]; } })(0); return c; }
  const fact=n=>{ let r=1; for(let i=2;i<=n;i++) r*=i; return r; };
  function checkDerange(f=derangeRec){ for(let n=1;n<=8;n++){ const a=f(n), b=derangeBrute(n); let ie=0; for(let k=0;k<=n;k++) ie+=(k%2?-1:1)*fact(n)/fact(k); if(a!==b||a!==Math.round(ie)) throw Error('n = '+n+': recursion '+a+', brute force '+b+', inclusion–exclusion '+ie); }
    for(let n=1;n<=15;n++) if(f(n)!==Math.round(fact(n)/E)) throw Error('!'+n+' is not the nearest whole number to '+n+'!/e');
    return 'hats handed back at random so nobody gets their own: !8 = '+f(8)+' ways, the same by recursion, by trying all 40,320 orders, and by inclusion–exclusion; !n is always the nearest whole number to n!/e, so the chance tends to 1/e = '+(1/E).toFixed(6); }
  // 3 the chaos game
  const TRI=[[0,0],[1,0],[.5,Math.sqrt(3)/2]];
  function chaos(n,R,fr=.5){ let x=R(), y=R()*.5; const P=[]; for(let i=0;i<n;i++){ const v=TRI[(R()*3)|0]; x+=(v[0]-x)*fr; y+=(v[1]-y)*fr; P.push([x,y]); } return P; }
  const bary=(x,y)=>{ const l3=y/(Math.sqrt(3)/2), l2=x-y/Math.sqrt(3), l1=1-l2-l3; return [l1,l2,l3]; };
  function inHole(x,y,depth){ let [a,b,c]=bary(x,y); for(let d=0;d<depth;d++){ if(a<.5-1e-12&&b<.5-1e-12&&c<.5-1e-12) return true; if(a>=.5){ a=2*a-1; b*=2; c*=2; } else if(b>=.5){ b=2*b-1; a*=2; c*=2; } else { c=2*c-1; a*=2; b*=2; } } return false; }
  function boxDim(P){ const cnt=k=>{ const s=new Set(); for(const [x,y] of P) s.add(Math.floor(x*k)+','+Math.floor(y*k)); return s.size; }; const a=8, b=256; return Math.log(cnt(b)/cnt(a))/Math.log(b/a); }
  function checkChaos(f=chaos){ const P=f(200000,lcg(3)); for(let i=20;i<P.length;i++) if(inHole(P[i][0],P[i][1],12)) throw Error('point '+i+' fell into a hole of the triangle');
    const d=boxDim(P.slice(20)), th=Math.log(3)/Math.log(2); if(Math.abs(d-th)>.05) throw Error('box dimension '+d.toFixed(3)+', expected log 3/log 2 = '+th.toFixed(3));
    return 'jumping halfway to a random corner 200,000 times: after the first 20 jumps no point ever lands in any of the triangle’s holes (checked 12 levels deep), and box-counting gives dimension '+d.toFixed(3)+' (Sierpiński: log 3/log 2 = '+th.toFixed(3)+')'; }
  // 4 the dragon curve (paper folding)
  function foldTurns(n){ let s=[]; for(let i=0;i<n;i++) s=[...s,1,...s.slice().reverse().map(t=>-t)]; return s; } // 1 = left
  const ruleTurn=k=>{ const low=k&-k; return (k&(low<<1))?-1:1; }; // k = 1..2^n−1
  function dragonPath(turns){ let x=0,y=0,d=0; const P=[[0,0]]; const step=()=>{ x+=[1,0,-1,0][d]; y+=[0,1,0,-1][d]; P.push([x,y]); }; step(); for(const t of turns){ d=(d+(t>0?1:3))%4; step(); } return P; }
  function checkDragon(f=foldTurns){ const n=14, T=f(n); if(T.length!==2**n-1) throw Error('folds gave '+T.length+' creases');
    for(let k=1;k<=T.length;k++) if(T[k-1]!==ruleTurn(k)) throw Error('crease '+k+' disagrees with the bit rule');
    const P=dragonPath(T), E2=new Set(); for(let i=1;i<P.length;i++){ const a=P[i-1].join(), b=P[i].join(), key=a<b?a+'|'+b:b+'|'+a; if(E2.has(key)) throw Error('the curve retraces edge '+key); E2.add(key); }
    const end=P[P.length-1], r=Math.hypot(...end); if(Math.abs(r-2**(n/2))>1e-9) throw Error('end-to-end '+r+', expected 2^(n/2)');
    return 'fold a strip in half 14 times: the 16,383 creases match the rule "look at the bit above the lowest 1", the 16,384 unfolded segments never run over the same edge twice, and the ends sit exactly 2^7 = 128 apart'; }
  // 5 Newton's cradle
  function cradle(m,v){ v=v.slice(); let hit=true, n=0; while(hit&&n<10000){ hit=false; for(let i=0;i<v.length-1;i++) if(v[i]>v[i+1]+1e-15){ const a=m[i], b=m[i+1], u1=v[i], u2=v[i+1]; v[i]=((a-b)*u1+2*b*u2)/(a+b); v[i+1]=((b-a)*u2+2*a*u1)/(a+b); hit=true; n++; } } return v; }
  function checkCradle(f=cradle){ const m=[1,1,1,1,1]; const P=v=>v.reduce((s,x,i)=>s+m[i]*x,0), K=v=>v.reduce((s,x,i)=>s+m[i]*x*x/2,0);
    for(const k of [1,2,3]){ const v0=m.map((_,i)=>i<k?1:0), v=f(m,v0); if(Math.abs(P(v)-P(v0))>1e-12||Math.abs(K(v)-K(v0))>1e-12) throw Error('momentum or energy lost'); const out=v.filter(x=>Math.abs(x-1)<1e-12).length, still=v.filter(x=>Math.abs(x)<1e-12).length; if(out!==k||still!==5-k) throw Error(k+' in gave '+out+' out'); for(let i=0;i<5-k;i++) if(Math.abs(v[i])>1e-12) throw Error('the wrong balls moved'); }
    const odd=f([1,1,2,1,1],[1,0,0,0,0]); if(odd.filter(x=>Math.abs(x-1)<1e-9).length===1&&odd.filter(x=>Math.abs(x)<1e-9).length===4) throw Error('a heavy middle ball still gave a clean 1-out');
    return 'five equal balls, collisions perfectly elastic: lift 1, 2 or 3 and exactly 1, 2 or 3 fly off the far end while the rest stay still, with momentum and energy kept to 10⁻¹²; make the middle ball twice as heavy and the clean swap breaks'; }
  // 6 Pólya's return
  function return1D(n){ // probability of having returned to 0 by step 2n, by stepping the distribution and absorbing at 0
    let p=new Map([[1,.5],[-1,.5]]), back=0; for(let s=2;s<=2*n;s++){ const q=new Map(); for(const [x,w] of p){ for(const d of [1,-1]){ const y=x+d; if(y===0) back+=w/2; else q.set(y,(q.get(y)||0)+w/2); } } p=q; } return back; }
  function return3D(walks,steps,R){ let back=0; for(let w=0;w<walks;w++){ let x=0,y=0,z=0; for(let s=0;s<steps;s++){ const r=(R()*6)|0; if(r===0)x++; else if(r===1)x--; else if(r===2)y++; else if(r===3)y--; else if(r===4)z++; else z--; if(!x&&!y&&!z){ back++; break; } } } return back/walks; }
  function checkPolya(f=return1D){ for(const n of [5,20,60]){ const a=f(n), b=1-binom(2*n,n)/4**n; if(Math.abs(a-b)>1e-12) throw Error('1D return by step '+2*n+': '+a+' vs 1 − C(2n,n)/4ⁿ = '+b); }
    const p3=return3D(4000,3000,lcg(3)); if(!(p3>.29&&p3<.3405+.012)) throw Error('3D return chance '+p3);
    return 'a drunk on a line is back home by step 120 with chance '+(f(60)*100).toFixed(2)+'% (exactly 1 − C(2n,n)/4ⁿ) and certainly in the end; a bird lost in 3D gets home in 3,000 steps only '+(p3*100).toFixed(1)+'% of the time (Pólya: 34.05% ever, never more)'; }
  // 7 the secretary problem
  const secP=(n,r)=>{ if(r===1) return 1/n; let s=0; for(let i=r;i<=n;i++) s+=1/(i-1); return (r-1)/n*s; };
  function secDP(n){ // backward induction over position: value of continuing; accept the k-th applicant if best so far and k/n beats continuing
    let cont=0, cut=n; for(let k=n;k>=1;k--){ const accept=k/n; const vk=(1/k)*Math.max(accept,cont)+(1-1/k)*cont; if(accept>=cont) cut=k; cont=vk; } return {p:cont,cut}; }
  function checkSecretary(f=secDP){ const n=100, r=f(n); let best=0,br=0; for(let k=1;k<=n;k++){ const p=secP(n,k); if(p>best){ best=p; br=k; } } if(r.cut!==br||Math.abs(r.p-best)>1e-12) throw Error('backward induction says start at '+r.cut+' ('+r.p+'), the formula says '+br+' ('+best+')');
    const R=lcg(7); let w=0; const T=40000; for(let t=0;t<T;t++){ const a=[...Array(n).keys()]; for(let i=n-1;i>0;i--){ const j=(R()*(i+1))|0; [a[i],a[j]]=[a[j],a[i]]; } let m=-1; for(let i=0;i<br-1;i++) m=Math.max(m,a[i]); let pick=a[n-1]; for(let i=br-1;i<n;i++) if(a[i]>m){ pick=a[i]; break; } if(pick===n-1) w++; }
    if(Math.abs(w/T-best)>.01) throw Error('simulation '+w/T);
    return '100 applicants, one look each: skip the first '+(br-1)+', then take the first who beats them all; this wins the very best '+(best*100).toFixed(2)+'% of the time (backward induction and the formula agree; 40,000 trials: '+(w/T*100).toFixed(1)+'%; the limit is 1/e)'; }
  // 8 perfect shuffles
  function outShuffle(d){ const h=d.length/2, o=[]; for(let i=0;i<h;i++) o.push(d[i],d[h+i]); return o; }
  function inShuffle(d){ const h=d.length/2, o=[]; for(let i=0;i<h;i++) o.push(d[h+i],d[i]); return o; }
  const ordMod=(a,m)=>{ let x=a%m,k=1; while(x!==1){ x=x*a%m; k++; } return k; };
  function checkShuffle(fo=outShuffle){ const deck=[...Array(52).keys()], ret=(f)=>{ let d=f(deck),k=1; while(d.some((v,i)=>v!==i)){ d=f(d); k++; if(k>1000) return -1; } return k; };
    const o=ret(fo), i=ret(inShuffle); if(o!==8) throw Error('out-shuffles to return: '+o); if(i!==52) throw Error('in-shuffles to return: '+i); if(ordMod(2,51)!==8||ordMod(2,53)!==52) throw Error('orders of 2 wrong');
    return 'a perfect riffle that keeps the top card on top restores a 52-card deck after exactly 8 shuffles (2⁸ ≡ 1 mod 51); one that tucks the top card in needs 52 (2 has order 52 mod 53)'; }
  // 9 Braess's paradox
  function braess(drivers,shortcut){ // best-response dynamics, one driver at a time, until nobody can do better
    const routes=shortcut?[['SA','AE'],['SB','BE'],['SA','AB','BE']]:[['SA','AE'],['SB','BE']]; const cnt=routes.map(()=>0); cnt[0]=drivers; const who=new Array(drivers).fill(0);
    const cost=(c)=>{ const load={SA:0,AE:0,SB:0,BE:0,AB:0}; routes.forEach((r,i)=>r.forEach(e=>load[e]+=c[i])); const ec={SA:load.SA/100,AE:45,SB:45,BE:load.BE/100,AB:0}; return routes.map(r=>r.reduce((s,e)=>s+ec[e],0)); };
    for(let pass=0;pass<50;pass++){ let moved=false; for(let d=0;d<drivers;d++){ const cur=who[d]; let best=cur, bc=Infinity; for(let r=0;r<routes.length;r++){ const c=cnt.slice(); c[cur]--; c[r]++; const t=cost(c)[r]; if(t<bc-1e-9){ bc=t; best=r; } } if(best!==cur){ cnt[cur]--; cnt[best]++; who[d]=best; moved=true; } } if(!moved) break; }
    const c=cost(cnt); let tot=0; cnt.forEach((n,i)=>tot+=n*c[i]); return {cnt,avg:tot/drivers}; }
  function checkBraess(f=braess){ const a=f(4000,false), b=f(4000,true); if(Math.abs(a.avg-65)>.03) throw Error('without the shortcut the trip takes '+a.avg); if(Math.abs(b.avg-80)>.03) throw Error('with the shortcut the trip takes '+b.avg);
    return '4,000 drivers each choosing their fastest road: the trip takes '+a.avg.toFixed(1)+' minutes; open a free shortcut and, once everyone has re-chosen, it takes '+b.avg.toFixed(1)+' minutes for everybody (Braess, 1968)'; }
  // 10 Parrondo's paradox
  function parrondoDrift(mix,eps=.005){ // exact: stationary distribution of capital mod 3, then the expected step
    const pA=.5-eps, p1=.1-eps, p2=.75-eps, pw=r=>mix==='A'?pA:mix==='B'?(r===0?p1:p2):.5*pA+.5*(r===0?p1:p2);
    let pi=[1/3,1/3,1/3]; for(let it=0;it<5000;it++){ const q=[0,0,0]; for(let r=0;r<3;r++){ const p=pw(r); q[(r+1)%3]+=pi[r]*p; q[(r+2)%3]+=pi[r]*(1-p); } pi=q; } let d=0; for(let r=0;r<3;r++) d+=pi[r]*(2*pw(r)-1); return d; }
  function checkParrondo(f=parrondoDrift){ const a=f('A'), b=f('B'), m=f('AB'); if(!(a<0&&b<0)) throw Error('a game meant to lose is winning: A '+a+', B '+b); if(!(m>0)) throw Error('mixing the games still loses: '+m);
    const R=lcg(10); let cap=0; for(let i=0;i<400000;i++){ const useA=R()<.5, p=useA?.495:(((cap%3)+3)%3===0?.095:.745); cap+=R()<p?1:-1; } if(!(cap>0)) throw Error('simulated mix lost: '+cap);
    return 'two coin games that each lose on their own (A drifts '+a.toFixed(4)+', B '+b.toFixed(4)+' per toss) win when played at random in turn (+'+m.toFixed(4)+' per toss, from the exact mod-3 chain); 400,000 simulated tosses end at +'+cap; }
  // 11 Lights Out over GF(2)
  function lightsMatrix(n){ const N=n*n, A=[...Array(N)].map(()=>new Uint8Array(N)); for(let y=0;y<n;y++) for(let x=0;x<n;x++){ const i=y*n+x; for(const [dx,dy] of [[0,0],[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx,Y=y+dy; if(X>=0&&Y>=0&&X<n&&Y<n) A[Y*n+X][i]=1; } } return A; }
  function solveGF2(A,b){ const N=A.length, M=A.map((r,i)=>[...r,b?b[i]:0]); let row=0; const piv=[]; for(let c=0;c<N&&row<N;c++){ let p=row; while(p<N&&!M[p][c]) p++; if(p===N) continue; [M[row],M[p]]=[M[p],M[row]]; for(let r=0;r<N;r++) if(r!==row&&M[r][c]) for(let k=c;k<=N;k++) M[r][k]^=M[row][k]; piv.push(c); row++; }
    for(let r=row;r<N;r++) if(M[r][N]) return {rank:row,x:null}; const x=new Uint8Array(N); piv.forEach((c,r)=>x[c]=M[r][N]); return {rank:row,x}; }
  function checkLights(f=solveGF2){ const A=lightsMatrix(5), r=f(A,null).rank; if(r!==23) throw Error('rank '+r+', expected 23');
    const R=lcg(11); let solved=0, unsolvable=0; for(let t=0;t<200;t++){ const press=Uint8Array.from({length:25},()=>R()<.5?1:0), b=new Uint8Array(25); for(let i=0;i<25;i++) for(let j=0;j<25;j++) b[i]^=A[i][j]&press[j]; const s=f(A,b); if(!s.x) throw Error('a board made by pressing buttons was called unsolvable');
      const lit=b.slice(); for(let j=0;j<25;j++) if(s.x[j]) for(let i=0;i<25;i++) lit[i]^=A[i][j]; if(lit.some(v=>v)) throw Error('the solution left lights on'); solved++; const rnd=Uint8Array.from({length:25},()=>R()<.5?1:0); if(!f(A,rnd).x) unsolvable++; }
    if(unsolvable<100||unsolvable>200) throw Error('random boards unsolvable '+unsolvable+' of 200; expect about 3/4');
    return '5 × 5 Lights Out: the press-matrix has rank 23 over GF(2), so exactly 2²³ of the 2²⁵ boards can be cleared (1 in 4); 200 scrambled boards solved and verified dark; '+unsolvable+' of 200 random boards rightly refused'; }
  // 12 the ballot problem
  function aheadPaths(a,b){ // paths from (0,0) where A's count stays strictly ahead after the first vote
    const W=[...Array(a+1)].map(()=>new Float64Array(b+1)); W[0][0]=1; for(let i=0;i<=a;i++) for(let j=0;j<=b;j++){ if(!i&&!j) continue; if(i<=j){ W[i][j]=0; continue; } W[i][j]=(i?W[i-1][j]:0)+(j?W[i][j-1]:0); } return W[a][b]; }
  function checkBallot(f=aheadPaths){ for(const [a,b] of [[3,2],[10,4],[60,40],[51,50]]){ const p=f(a,b)/binom(a+b,a), w=(a-b)/(a+b); if(Math.abs(p-w)>1e-9) throw Error(a+' to '+b+': counted '+p+', theorem '+w); }
    return 'count the ballots one by one: if A wins 60 to 40, the chance A was ahead the whole way is exactly (60 − 40)/(60 + 40) = 0.2 (Bertrand, 1887); checked by counting every order for 3:2, 10:4, 60:40 and 51:50 ('+(f(51,50)/binom(101,51)).toFixed(4)+')'; }
  // 13 the egg drop
  function eggDP(e,F){ // fewest drops that always find the critical floor
    const D=[...Array(e+1)].map(()=>new Int32Array(F+1)); for(let f=1;f<=F;f++) D[1][f]=f; for(let k=2;k<=e;k++) for(let f=1;f<=F;f++){ let best=1e9; for(let x=1;x<=f;x++){ const w=1+Math.max(D[k-1][x-1],D[k][f-x]); if(w<best) best=w; } D[k][f]=best; } return D[e][F]; }
  const eggReach=(e,d)=>{ let s=0; for(let i=1;i<=e;i++) s+=binom(d,i); return s; };
  function checkEgg(f=eggDP){ if(f(2,100)!==14) throw Error('2 eggs, 100 floors: '+f(2,100)+' drops'); for(let e=1;e<=3;e++) for(const F of [10,36,100,150]){ let d=0; while(eggReach(e,d)<F) d++; if(f(e,F)!==d) throw Error(e+' eggs, '+F+' floors: '+f(e,F)+' vs '+d); }
    return 'two eggs, a 100-storey building: 14 drops always find the highest safe floor (start at 14, then 27, 39 …) and 13 can fail; the brute-force plan matches "floors reachable = C(d,1) + … + C(d,e)" for 1–3 eggs'; }
  // 14 the Kruskal count
  function kruskal(R,dependent=true){ const deck=[]; for(let s=0;s<4;s++) for(let v=1;v<=13;v++) deck.push(v>10?5:v); for(let i=51;i>0;i--){ const j=(R()*(i+1))|0; [deck[i],deck[j]]=[deck[j],deck[i]]; }
    const end=(p,rr)=>{ let last=p; while(p<52){ last=p; p+=dependent?deck[p]:1+((rr()*10)|0); } return last; }; const a=(R()*10)|0, b=(R()*10)|0; if(dependent) return end(a)===end(b); const r1=lcg((R()*1e9)|0), r2=lcg((R()*1e9)|0); return end(a,r1)===end(b,r2); }
  function checkKruskal(f=kruskal){ const R=lcg(14), T=20000; let s=0, c=0; for(let i=0;i<T;i++){ if(f(R)) s++; if(f(R,false)) c++; } const p=s/T, q=c/T; if(p<.8) throw Error('the trick worked only '+(p*100).toFixed(1)+'%'); if(q>.4) throw Error('control: unlinked jumpers met '+(q*100).toFixed(1)+'%');
    return 'Kruskal’s card trick: two people secretly start on any of the first ten cards and hop by each card’s value (faces count 5); in 20,000 shuffled decks they end on the same card '+(p*100).toFixed(1)+'% of the time; hoppers who ignore the cards (control) meet only '+(q*100).toFixed(1)+'%'; }
  // ============ the fifteenth: the termites (Resnick 1994, wood-chip piling) ============
  function termites({M=50,chips=500,bugs=60,steps=60000,R,smart=true}){ const g=new Uint8Array(M*M), at=(x,y)=>((y+M)%M)*M+((x+M)%M); for(let i=0;i<chips;){ const c=(R()*M*M)|0; if(!g[c]){ g[c]=1; i++; } }
    const B=[...Array(bugs)].map(()=>({x:(R()*M)|0,y:(R()*M)|0,c:0,cool:0}));
    const piles=()=>{ const seen=new Uint8Array(M*M); let n=0, big=0; for(let i=0;i<M*M;i++) if(g[i]&&!seen[i]){ n++; let s=0; const st=[i]; seen[i]=1; while(st.length){ const j=st.pop(); s++; const x=j%M, y=(j/M)|0; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const k=at(x+dx,y+dy); if(g[k]&&!seen[k]){ seen[k]=1; st.push(k); } } } if(s>big) big=s; } return {n,big}; };
    const before=piles();
    function step(){ for(const b of B){ b.x=(b.x+((R()*3)|0)-1+M)%M; b.y=(b.y+((R()*3)|0)-1+M)%M; if(b.cool){ b.cool--; continue; } const i=at(b.x,b.y);
        if(!b.c&&g[i]){ g[i]=0; b.c=1; b.cool=3; }
        else if(b.c){ if(smart?g[i]:R()<.02){ // drop next to a chip (smart) or anywhere at random (control)
            let placed=false; for(const [dx,dy] of [[0,0],[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,-1],[1,-1],[-1,1]]){ const k=at(b.x+dx,b.y+dy); if(!g[k]){ g[k]=1; placed=true; break; } } if(placed){ b.c=0; b.cool=6; } } } } }
    for(let s=0;s<steps;s++) step(); const carried=B.reduce((s,b)=>s+b.c,0);
    return {before,after:piles(),g,B,M,step,piles,carried}; }
  function checkTermites(f=termites){ const on=f({R:lcg(15)}), off=f({R:lcg(15),smart:false});
    if(!(on.after.n<on.before.n*.4)) throw Error('chip-stacking termites only cut the piles from '+on.before.n+' to '+on.after.n);
    if(!(off.after.n>off.before.n*.7)) throw Error('control: randomly dropping termites gathered the chips anyway ('+off.after.n+' piles)');
    return 'the termites: 60 bugs, 500 wood chips, each bug follows one rule (pick up a chip, drop it beside another chip); the scatter goes from '+on.before.n+' piles to '+on.after.n+' (largest '+on.after.big+' chips); bugs that drop at random (control) leave '+off.after.n; }
  const CHECKS=[['1','checkCoupon'],['2','checkDerange'],['3','checkChaos'],['4','checkDragon'],['5','checkCradle'],['6','checkPolya'],['7','checkSecretary'],['8','checkShuffle'],['9','checkBraess'],['10','checkParrondo'],['11','checkLights'],['12','checkBallot'],['13','checkEgg'],['14','checkKruskal']];
  const API={PI,TAU,lcg,binom,H,couponChain,couponSim,checkCoupon,derangeRec,derangeBrute,checkDerange,TRI,chaos,inHole,boxDim,checkChaos,foldTurns,ruleTurn,dragonPath,checkDragon,cradle,checkCradle,return1D,return3D,checkPolya,secP,secDP,checkSecretary,outShuffle,inShuffle,checkShuffle,braess,checkBraess,parrondoDrift,checkParrondo,lightsMatrix,solveGF2,checkLights,aheadPaths,checkBallot,eggDP,eggReach,checkEgg,kruskal,checkKruskal,termites,checkTermites,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 14 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const tm=checkTermites();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 14 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+tm+'; and a blind colony posing as emergent was rejected'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=PHOSPHOR_LIB;
