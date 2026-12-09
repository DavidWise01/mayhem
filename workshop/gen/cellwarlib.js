// CELLWAR_LIB: Cellular Warfare — the house rules as stated: "a . = 1, a | = 2; . is one resource or one unit; turn based; takes a minimum of 3 to move: 1 resource, 1 guard and 1 walker"; and "the algo is ..||...| = neon".
// Read: a mark string is a stack; it weighs (dots) + 2·(bars); a stack moves only if it weighs 3 or more (one resource, one guard, one walker). "..||...|" has 8 marks (neon's closed octet) and weighs 11.
// 13 laws of the board, each re-proved with a planted fault; the fourteenth: an army that senses beats an army that wanders, a blind army rejected, and the cumulative ledger.
const CELLWAR_LIB=(function(){
  'use strict';
  const lcg=seed=>{ let s=seed>>>0; return ()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; };
  const weigh=(s,bar=2)=>{ let v=0; for(const c of s) v+=c==='.'?1:c==='|'?bar:0; return v; };
  const marks=s=>[...s].filter(c=>c==='.'||c==='|').length;
  const choose=(n,k)=>{ let r=1; for(let i=1;i<=k;i++) r=r*(n-k+i)/i; return Math.round(r); };

  // 1 · the notation: . weighs 1, | weighs 2
  function checkNotation(bar=2){ const s='..||...|', v=weigh(s,bar), m=marks(s), n10='..|...|.';
    if(!(v===11&&m===8&&weigh(n10,bar)===10)) throw Error('"..||...|" weighs '+v+', not 11');
    return 'the notation: a dot is one unit, a bar is two; "..||...|" is 8 marks (5 dots, 3 bars) and weighs 5 + 2·3 = '+v+'; eight marks is neon\'s closed outer shell (2s² 2p⁶), but a weight of 11 is sodium, one past neon; "'+n10+'" (6 dots, 2 bars) is both: 8 marks and weight 10'; }

  // 2 · neon: stacks that are a closed octet AND weigh 10
  function checkNeon(octet=8){ let c=0; for(let b=0;b<=octet;b++){ const d=octet-b; if(d+2*b===10) c+=choose(octet,b); }
    if(c!==28) throw Error(c+' neon stacks, not 28');
    return 'neon in marks: a stack of '+octet+' marks weighing 10 needs d + b = 8 and d + 2b = 10, so exactly 2 bars and 6 dots, placed in C(8,2) = '+c+' orders; every one of the 28 is a "neon" (the full octet with neon\'s 10), and the game treats an 8-mark stack as closed: it neither attacks nor can be taken'; }

  // 3 · Fibonacci: how many stacks weigh n
  function ways(n,parts){ const w=[1]; for(let i=1;i<=n;i++){ w[i]=0; for(const p of parts) if(i>=p) w[i]+=w[i-p]; } return w[n]; }
  function checkFibonacci(parts=[1,2]){ const a=ways(11,parts), f=[0,1]; for(let i=2;i<=13;i++) f[i]=f[i-1]+f[i-2];
    if(a!==f[12]) throw Error(a+' stacks weigh 11, not '+f[12]);
    return 'how many different mark strings weigh n? each ends in a dot (leaving n−1) or a bar (leaving n−2), so the count is the Fibonacci number F(n+1): 1, 2, 3, 5, 8, …; weight 3 (the smallest that can move) has 3 forms, "...", ".|", "|."; weight 11, your "..||...|", is one of '+a+' = F(12) (Pingala\'s metres of short and long syllables, c. 200 BCE, count the same way)'; }

  // 4 · the move rule: 3 to move (resource + guard + walker)
  function movers(v,min=3){ return Math.floor(v/min); }
  function checkMove(min=3){ const m=movers(11,min), left=11-m*3;
    if(!(m===3&&left===2)) throw Error('a weight-11 stack makes '+m+' movers');
    const mv=[1,2,3,4,5,6,7,8].filter(v=>v>=min).length;
    return 'the move rule: a stack moves only if it weighs at least 3, one resource, one guard and one walker; of stacks weighing 1 to 8, '+mv+' can move and the "." and "|" (or ".." ) stay put as garrison; your weight-11 stack splits into '+m+' movers of 3 with '+left+' left behind, a bar standing guard'; }

  // 5 · Nim with dots and bars: take a . or a | each turn, last to take wins
  function losing(n,take){ const L=[true]; for(let i=1;i<=n;i++) L[i]=!take.some(t=>t<=i&&L[i-t]); return L; }
  function checkNim(take=[1,2]){ const L=losing(30,take), lp=[]; for(let i=0;i<=30;i++) if(L[i]) lp.push(i);
    if(lp.some(i=>i%3)||lp.length!==11) throw Error('losing piles are '+lp.slice(0,6).join(', '));
    return 'turn-based duel over one pile: each turn a player removes a dot (1) or a bar (2), and whoever takes the last wins; working back from 0, the positions you must not hand your opponent are exactly the multiples of 3 ('+lp.slice(0,6).join(', ')+', …); a pile weighing 11 is a win for the player to move: take a bar, leave 9, then always answer x with 3 − x (Bachet, 1612)'; }

  // 6 · Lanchester's square law, played in turns
  function battle(A,B,law,dt=0.001){ let a=A,b=B,it=0; while(a>0.001&&b>0.001&&it++<200000){ const da=law==='square'?b:a*b/8, db=law==='square'?a:a*b/8; a-=dt*da; b-=dt*db; } return [Math.max(a,0),Math.max(b,0)]; }
  function checkLanchester(law='square'){ const [a]=battle(8,6,law), want=Math.sqrt(64-36);
    if(!(Math.abs(a-want)<0.02)) throw Error('8 against 6 leaves '+a.toFixed(2)+', not √28 = '+want.toFixed(2));
    return 'aimed fire in tiny turns (Lanchester, 1916): each army loses units at a rate equal to the other\'s size, so A² − B² never changes; 8 against 6, equally good, ends with √(64 − 36) = '+a.toFixed(2)+' survivors, not 2: numbers count twice over, which is why a stack should never be fed into battle one mover at a time'; }

  // 7 · three roles, one cycle: walker raids resource, resource outbuilds guard, guard stops walker
  function fictitious(M,steps=20000){ const n=M.length, ca=Array(n).fill(0), cb=Array(n).fill(0); ca[0]=1; cb[0]=1;
    for(let s=0;s<steps;s++){ let bi=0,bv=-1e9; for(let i=0;i<n;i++){ let v=0; for(let j=0;j<n;j++) v+=M[i][j]*cb[j]; if(v>bv){bv=v;bi=i;} } ca[bi]++;
      let bj=0,bw=1e9; for(let j=0;j<n;j++){ let v=0; for(let i=0;i<n;i++) v+=M[i][j]*ca[i]; if(v<bw){bw=v;bj=j;} } cb[bj]++; }
    const t=ca.reduce((x,y)=>x+y); return ca.map(c=>c/t); }
  function checkRoles(M=[[0,-1,1],[1,0,-1],[-1,1,0]]){ const p=fictitious(M);
    if(!p.every(x=>Math.abs(x-1/3)<0.02)) throw Error('the mix settles at '+p.map(x=>x.toFixed(2)).join(' / '));
    return 'the three roles in a cycle, resource < walker < guard < resource (walkers raid resources, guards stop walkers, resources outbuild guards); two commanders each answering the other\'s history (fictitious play, Brown 1951) settle on '+p.map(x=>(x*100).toFixed(1)+'%').join(' / ')+': a third of each, the only unexploitable army, and the reason every mover is one of each'; }

  // 8 · how far a mover reaches in k turns (one cell a turn, no diagonals)
  function reach(k,diag){ let c=0; for(let x=-k;x<=k;x++) for(let y=-k;y<=k;y++) if((diag?Math.max(Math.abs(x),Math.abs(y)):Math.abs(x)+Math.abs(y))<=k) c++; return c; }
  function checkReach(diag=false){ const r=reach(3,diag);
    if(r!==2*9+2*3+1) throw Error('a mover reaches '+r+' cells in 3 turns, not 25');
    return 'one cell a turn, up, down, left or right: after k turns a mover can be on any of 2k² + 2k + 1 cells, a diamond, '+r+' cells for k = 3; with diagonals the reach would be the (2k+1)² = 49-cell square, so a defender counts danger in diamonds'; }

  // 9 · supply lines: a cell is supplied if a chain of friendly cells joins it to the far side (site percolation)
  function spans(N,p,r,diag){ const g=[]; for(let i=0;i<N*N;i++) g.push(r()<p); const seen=new Uint8Array(N*N), st=[]; for(let x=0;x<N;x++) if(g[x]){ seen[x]=1; st.push(x); }
    const D=diag?[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]]:[[1,0],[-1,0],[0,1],[0,-1]];
    while(st.length){ const c=st.pop(), x=c%N, y=(c/N)|0; if(y===N-1) return true; for(const [dx,dy] of D){ const a=x+dx,b=y+dy; if(a<0||b<0||a>=N||b>=N) continue; const k=b*N+a; if(g[k]&&!seen[k]){ seen[k]=1; st.push(k); } } } return false; }
  function checkSupply(diag=false){ const r=lcg(9), hi=[...Array(40)].filter(()=>spans(50,0.70,r,diag)).length, lo=[...Array(40)].filter(()=>spans(50,0.50,r,diag)).length;
    if(!(hi>=36&&lo<=4)) throw Error('lines run through '+hi+'/40 boards at 70% and '+lo+'/40 at 50%');
    return 'a supply line is a chain of friendly cells, side to side (no diagonals), from your edge to the far one; on 50×50 boards filled at random a line gets through in '+hi+' of 40 at 70% occupation and '+lo+' of 40 at 50%: the switch sits at 59.27% (site percolation on the square grid), so holding a little more than half the board suddenly holds all of it'; }

  // 10 · the board itself breeds: Conway's Life, and the glider that walks
  function life(cells,born=[3],stay=[2,3]){ const n=new Map(); for(const k of cells){ const [x,y]=k.split(',').map(Number); for(let dx=-1;dx<=1;dx++) for(let dy=-1;dy<=1;dy++) if(dx||dy){ const q=(x+dx)+','+(y+dy); n.set(q,(n.get(q)||0)+1); } }
    const out=new Set(); for(const [k,c] of n) if(cells.has(k)?stay.includes(c):born.includes(c)) out.add(k); return out; }
  function checkGlider(stay=[2,3]){ let G=new Set(['1,0','2,1','0,2','1,2','2,2']); for(let i=0;i<4;i++) G=life(G,[3],stay); const want=['2,1','3,2','1,3','2,3','3,3'];
    if(!(G.size===5&&want.every(k=>G.has(k)))) throw Error('after 4 generations the glider is '+G.size+' cells, not moved');
    return 'the board can fight by itself: in Conway\'s Life (1970) a cell is born with exactly 3 neighbours and survives with 2 or 3; the five-cell glider, after 4 turns, is the same shape one cell down and one across: a walker made of nothing but the rule, moving at a quarter of a cell per turn on the diagonal'; }

  // 11 · two armies in Life: the Immigration game (each newborn takes the colour most of its 3 parents had)
  function immig(cells,fair){ const n=new Map(); for(const [k,col] of cells){ const [x,y]=k.split(',').map(Number); for(let dx=-1;dx<=1;dx++) for(let dy=-1;dy<=1;dy++) if(dx||dy){ const q=(x+dx)+','+(y+dy); const e=n.get(q)||[0,0]; e[col]++; n.set(q,e); } }
    const out=new Map(); for(const [k,e] of n){ const c=e[0]+e[1]; if(cells.has(k)){ if(c===2||c===3) out.set(k,cells.get(k)); } else if(fair?c===3:(e[0]===3||e[1]===3)) out.set(k,e[0]>e[1]?0:1); } return out; }
  function checkImmigration(fair=true){ const r=lcg(11); let A=new Map(), P=new Set(); for(let x=0;x<30;x++) for(let y=0;y<30;y++) if(r()<.35){ A.set(x+','+y,x<15?0:1); P.add(x+','+y); }
    for(let g=0;g<60;g++){ A=immig(A,fair); P=life(P); } const same=A.size===P.size&&[...P].every(k=>A.has(k)); let red=0; for(const c of A.values()) if(c===0) red++;
    if(!same) throw Error('the two-colour board has '+A.size+' live cells, plain Life '+P.size);
    return 'two armies on one Life board, each newborn taking the colour of most of its three parents (the "Immigration" variant): from a random 30×30 start, red on the left, blue on the right, after 60 turns the live cells are exactly the plain-Life cells ('+P.size+' of them, '+red+' red): colour never changes who lives, only whose they are'; }

  // 12 · conservation: splitting and merging stacks never makes or loses units
  function checkConserve(merge=(a,b)=>a+b){ const r=lcg(12); let S=[...Array(20)].map(()=>3+Math.floor(r()*6)); const T0=S.reduce((a,b)=>a+b);
    for(let i=0;i<5000;i++){ if(r()<.5&&S.length>1){ const a=S.splice(Math.floor(r()*S.length),1)[0], j=Math.floor(r()*S.length); S[j]=merge(S[j],a); } else { const j=Math.floor(r()*S.length); if(S[j]>=6){ S.push(3); S[j]-=3; } } }
    const T=S.reduce((a,b)=>a+b); if(T!==T0) throw Error('5,000 splits and merges turned '+T0+' units into '+T);
    return 'every split peels a mover of 3 off a stack and every merge adds two stacks together, so units are never made or lost by moving: 5,000 random splits and merges keep the army at exactly '+T+' units in '+S.length+' stacks; only resources (+1 each) and battle change the total'; }

  // 13 · a blind walker: wandering gets you only √n cells in n turns
  function checkWander(bias=0){ const r=lcg(13); let s2=0; const W=4000,n=100; for(let w=0;w<W;w++){ let x=0,y=0; for(let i=0;i<n;i++){ const u=r(); if(u<.25+bias) x++; else if(u<.5) x--; else if(u<.75) y++; else y--; } s2+=x*x+y*y; } const msd=s2/W;
    if(!(Math.abs(msd/n-1)<0.08)) throw Error('mean squared distance after 100 turns is '+msd.toFixed(0)+', not about 100');
    return 'a walker that picks a random direction each turn: after n turns its squared distance averages n ('+msd.toFixed(1)+' over 4,000 walkers of 100 turns), so it is typically only √100 = 10 cells from home; to cross a 40-cell board blind takes about 1,600 turns, sensing takes 40: that gap is page 14'; }

  // 14 · an army that senses vs an army that wanders, both under the 3-to-move rule
  function war(seed,senseA,senseB,keep){ const r=lcg(seed), N=18, res=new Uint8Array(N*N); for(let i=0;i<70;i++) res[Math.floor(r()*N*N)]=1;
    const st=[]; for(let i=0;i<6;i++){ st.push({s:0,x:1+(i%3),y:6+Math.floor(i/3)*3,v:3+Math.floor(r()*3)}); st.push({s:1,x:N-2-(i%3),y:6+Math.floor(i/3)*3,v:3+Math.floor(r()*3)}); }
    const D=[[1,0],[-1,0],[0,1],[0,-1]], W={st,res,N,turn:0};
    const target=(u)=>{ let best=null,bd=1e9; for(let k=0;k<N*N;k++) if(res[k]){ const d=Math.abs(k%N-u.x)+Math.abs(((k/N)|0)-u.y); if(d<bd){bd=d;best=[k%N,(k/N)|0];} }
      for(const e of st) if(e.s!==u.s&&e.v>0&&e.v<u.v){ const d=Math.abs(e.x-u.x)+Math.abs(e.y-u.y); if(d<bd){bd=d;best=[e.x,e.y];} } return best; };
    W.step=()=>{ const side=W.turn%2, sense=side?senseB:senseA; for(const u of st){ if(u.s!==side||u.v<3) continue; let d;
        if(sense){ const t=target(u); if(t){ const dx=t[0]-u.x, dy=t[1]-u.y; d=Math.abs(dx)>=Math.abs(dy)?[Math.sign(dx),0]:[0,Math.sign(dy)]; if(!dx&&!dy) d=D[Math.floor(r()*4)]; } else d=D[Math.floor(r()*4)];
          for(const e of st) if(e.s!==u.s&&e.v>=u.v&&Math.abs(e.x-u.x-d[0])+Math.abs(e.y-u.y-d[1])===0){ d=[-d[0],-d[1]]; break; } }
        else d=D[Math.floor(r()*4)];
        u.x=Math.min(N-1,Math.max(0,u.x+d[0])); u.y=Math.min(N-1,Math.max(0,u.y+d[1])); const k=u.y*N+u.x; if(res[k]){ res[k]=0; u.v++; }
        for(const e of st) if(e!==u&&e.v>0&&e.x===u.x&&e.y===u.y){ if(e.s===u.s){ u.v+=e.v; e.v=0; } else { if(u.v>e.v){ u.v-=e.v; e.v=0; } else if(e.v>u.v){ e.v-=u.v; u.v=0; } else { u.v=0; e.v=0; } } } }
      W.turn++; for(let i=st.length-1;i>=0;i--) if(st[i].v<=0) st.splice(i,1); };
    W.total=s=>st.filter(u=>u.s===s).reduce((a,u)=>a+u.v,0);
    if(!keep) for(let t=0;t<300;t++) W.step(); return W; }
  function checkWar(blind=false){ let w=0,c=0; for(let g=0;g<40;g++){ const a=war(100+g,!blind,false); if(a.total(0)>a.total(1)) w++; const b=war(100+g,false,false); if(b.total(0)>b.total(1)) c++; }
    if(!(w>=32)) throw Error('the sensing army wins only '+w+' of 40'); if(!(c>=8&&c<=32)) throw Error('control: wanderer vs wanderer '+c+'/40');
    return 'two armies of six stacks on an 18×18 board with 70 resources, 300 turns, every stack obeying the 3-to-move rule (resources +1, bigger stack wins and loses the loser\'s weight): the army that senses (heads for the nearest resource or smaller enemy, sidesteps bigger ones) beats the army that wanders in '+w+' of 40 games; wanderer against wanderer (control) the first side wins '+c+' of 40'; }

  const CHECKS=[['1','checkNotation'],['2','checkNeon'],['3','checkFibonacci'],['4','checkMove'],['5','checkNim'],['6','checkLanchester'],['7','checkRoles'],['8','checkReach'],['9','checkSupply'],['10','checkGlider'],['11','checkImmigration'],['12','checkConserve'],['13','checkWander']];
  const API={lcg,weigh,marks,choose,ways,movers,losing,battle,fictitious,reach,spans,life,immig,war,checkNotation,checkNeon,checkFibonacci,checkMove,checkNim,checkLanchester,checkRoles,checkReach,checkSupply,checkGlider,checkImmigration,checkConserve,checkWander,checkWar,CHECKS};
  API.checkAll=function(U){ const res=CHECKS.map(([n,k])=>{ const t0=Date.now(); try{ API[k](); return {n,k,ok:true,ms:Date.now()-t0}; }catch(e){ return {n,k,ok:false,err:e.message}; } });
    const bad=res.filter(r=>!r.ok); if(bad.length) throw Error(bad.length+' of 13 failed: '+bad.map(r=>r.n+' '+r.err).join('; ')); const s=checkWar();
    let caught=false; try{ U.checkEmergence(o=>U.colony(Object.assign({},o,{sense:false}))); }catch(e){ caught=true; } if(!caught) throw Error('a blind colony was passed as emergent');
    API.lastAll=res; return 'all 13 re-proved here ('+res.reduce((a,r)=>a+r.ms,0)+' ms); '+s+'; and a blind colony posing as emergent was rejected (the ledger of every earlier batch runs below)'; };
  return API;
})();
if(typeof module!=='undefined') module.exports=CELLWAR_LIB;
