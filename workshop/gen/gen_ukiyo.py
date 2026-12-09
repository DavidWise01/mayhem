# Fifteen woodblock prints. Style for this batch (picked at random): UKIYO-E WOODBLOCK.
# New this batch, on every page: (1) an original generative print made on load (chaotic, from crypto randomness), and
# (2) a living agent colony (Physarum-style, stigmergic) that forages on that very print; emergence is proved on load
# against blind agents (the known-bad). Same sphere contract as always.
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
LIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
INK = r"""const IND='#22386b', IND2='#3d5a95', VER='#d2452f', CRM='#f2e6cf', KEY='#1b1b1b', SAGE='#7a9a7e', GOLD='#c99a3b';
  const ln=(g,a,b,c=KEY,w=1.6,al=1)=>{ g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalAlpha=1; };
  const poly=(g,P,c=KEY,w=1.6,close=false,fill=null,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); if(fill){ g.fillStyle=fill; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const disc=(g,p,r,f,c=KEY,w=1.4)=>{ g.beginPath(); g.arc(p[0],p[1],r,0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } };"""
S = []
def sp(**k): S.append(k)

sp(n='1', slug='coprime-lattice', name='The Orchard of Coprimes', motif='pines', check='U.checkCoprime()',
   blurb="Stand at a corner of an endless orchard and look out: you can see exactly the trees whose two coordinates share no factor, and that is 6/π² of them, about 61%.",
   eli5="Imagine an orchard with trees planted in perfect rows and columns, going on forever. You stand at one corner and look out. Lots of trees are hidden behind other trees in front of them! The ones you can see are the ones where the row number and column number don't share any number that divides them both (like 2 and 3, but not 2 and 4). About 61 out of every 100 trees are visible, and the exact number has π in it: 6 divided by π times π.",
   grown="A lattice point (a, b) is visible from the origin exactly when gcd(a, b) = 1. The density of such pairs is 1/ζ(2) = 6/π² ≈ 0.6079 (Dirichlet, 1849), because the chance no prime divides both is Π(1 − 1/p²). The page counts all 9 million pairs up to 3,000 with Euler's totient (Σφ(n) gives the coprime pairs) and cross-checks 90,000 of them by direct gcd. The drawing shows the visible trees in 3D with sight lines from the corner.",
   draw=INK+r'''const N=26; let t=0; return k=>{ t+=.004; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.75+Math.sin(t)*.12,.55,10), sc=5.6/N, o=cam([-2.8,-2.8,0]);
    for(let a=N;a>=1;a--) for(let b=N;b>=1;b--){ const base=cam([(a)*sc-2.8,(b)*sc-2.8,0]), top=cam([(a)*sc-2.8,(b)*sc-2.8,.35]), vis=U.gcd(a,b)===1; if(vis&&(a+b)%5===0) ln(g,o,top,VER,.6,.25); ln(g,base,top,vis?KEY:'#b9ab90',vis?1.6:.8); disc(g,top,vis?3.2:1.6,vis?SAGE:'#d8ccb2',vis?KEY:null,1); }
    disc(g,o,6,VER); return 'visible trees up to '+N+': '+(()=>{ let c=0; for(let a=1;a<=N;a++) for(let b=1;b<=N;b++) if(U.gcd(a,b)===1) c++; return c; })()+' of '+N*N+' (6/π² ≈ 61%)'; };''')
sp(n='2', slug='magic-squares', name='The Magic Squares', motif='lanterns', check='U.checkMagic()',
   blurb="Fill an n by n grid with 1 to n² so that every row, column and diagonal adds to the same number; there are recipes for every odd size and every multiple of four.",
   eli5="A magic square is a grid of numbers where every row, every column, and both corner-to-corner lines all add up to the same total. For a 3 by 3 square using 1 to 9, the magic total is 15. There's a clever trick for odd sizes: put 1 in the top middle, then keep stepping up and to the right, wrapping around the edges, and step down if you bump into a number. Here the numbers are drawn as towers: taller towers are bigger numbers.",
   grown="The Siamese method (de la Loubère, 1693) builds every odd-order square; doubly even orders (n divisible by 4) use the complement rule, replacing v by n² + 1 − v on the cells of the 'diagonal pattern'. The magic constant is n(n² + 1)/2. The page builds eleven squares (3–16) and proves every row, column and both diagonals hit the constant and that 1…n² each appear once. The drawing shows the squares as towers in 3D, cycling through sizes.",
   draw=INK+r'''const ns=[3,4,5,7,8]; let t=0, idx=0; return k=>{ t+=.004; if(++this.f%420===0) idx=(idx+1)%ns.length; const n=ns[idx], M=U.magic(n), g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t*.5,.6,10), sc=4.6/n, T=n*(n*n+1)/2;
    const cells=[]; for(let i=0;i<n;i++) for(let j=0;j<n;j++) cells.push([i,j]); cells.sort((a,b)=>cam([(b[1]-n/2)*sc,(b[0]-n/2)*sc,0])[2]-cam([(a[1]-n/2)*sc,(a[0]-n/2)*sc,0])[2]);
    for(const [i,j] of cells){ const v=M[i][j], h=v/(n*n)*2.4, x=(j-n/2+.5)*sc, y=(i-n/2+.5)*sc, w=sc*.38; const top=[[x-w,y-w],[x+w,y-w],[x+w,y+w],[x-w,y+w]].map(([a,b])=>cam([a,b,h-1])), bot=[[x-w,y-w],[x+w,y-w],[x+w,y+w],[x-w,y+w]].map(([a,b])=>cam([a,b,-1]));
      for(let s=0;s<4;s++) poly(g,[bot[s],bot[(s+1)%4],top[(s+1)%4],top[s]],KEY,1,true,s%2?IND:IND2); poly(g,top,KEY,1.2,true,v===n*n?VER:CRM); if(n<=5){ const c=cam([x,y,h-1]); g.fillStyle=KEY; g.font='bold 12px Georgia,serif'; g.fillText(v,c[0]-6,c[1]+4); } }
    return n+' × '+n+' square: every row, column and diagonal adds to '+T; };''')
sp(n='3', slug='sorting-race', name='The Sorting Race', motif='boat', check='U.checkSorts()',
   blurb="Two ways to put a crowd in height order: swap neighbours until nobody is out of place, or split, sort the halves and zip them together. One takes about n²/4 swaps, the other about n log n comparisons.",
   eli5="Two teams have to line up shortest to tallest. Team Blue does it the simple way: walk along, and whenever someone is taller than the person after them, they swap, over and over. Team Red is clever: split into two groups, sort each group, then merge them like zipping a zipper. With a few people both are quick, but with lots of people the clever way wins by a mile. Watch both teams race.",
   grown="Insertion sort performs exactly one swap per inversion, the number of out-of-order pairs, about n²/4 on random input; merge sort needs at most n⌈log₂n⌉ comparisons. The page proves both outputs sorted on 200 random lists, the swap count equal to the inversion count exactly (counted independently during the merge), and merge sort's comparison bound. The drawing replays both on the same 48 random heights, one step per tick.",
   draw=INK+r'''const n=48; let A,ins,ms,t=0; function reset(){ A=[...Array(n)].map(()=>rnd()); ins={a:A.slice(),i:1,j:1,ops:0,done:false}; const frames=[]; const a=A.slice(); let ops=0; const m=(lo,hi)=>{ if(hi-lo<2) return; const md=(lo+hi)>>1; m(lo,md); m(md,hi); const L=a.slice(lo,md), R=a.slice(md,hi); let i=0,j=0,kk=lo; while(i<L.length||j<R.length){ ops++; a[kk++]=(j>=R.length||(i<L.length&&L[i]<=R[j]))?L[i++]:R[j++]; frames.push([a.slice(),ops]); } }; m(0,n); ms={frames,f:0}; } reset();
  return k=>{ t+=.004; for(let s=0;s<3;s++){ if(!ins.done){ const a=ins.a; if(ins.j>0&&a[ins.j-1]>a[ins.j]){ [a[ins.j-1],a[ins.j]]=[a[ins.j],a[ins.j-1]]; ins.j--; ins.ops++; } else { ins.i++; ins.j=ins.i; if(ins.i>=n) ins.done=true; } } if(ms.f<ms.frames.length-1) ms.f++; }
    if(ins.done&&++this.h>200){ this.h=0; reset(); } if(this.h===undefined) this.h=0; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.35,.4,9);
    [[ins.a,-1.1,IND,'insertion: '+ins.ops+' swaps'],[ms.frames[ms.f][0],1.1,VER,'merge: '+ms.frames[ms.f][1]+' writes']].forEach(([a,y,c,lab])=>{ a.forEach((v,i)=>{ const x=(i/n-.5)*6, b=cam([x,y,-1.2]), tp=cam([x,y,-1.2+v*2.6]); ln(g,b,tp,c,Math.max(2,k.w/n*.45)); }); const L=cam([-3.2,y,-1.5]); g.fillStyle=KEY; g.font='italic 13px Georgia,serif'; g.fillText(lab,L[0],L[1]+16); });
    return 'same 48 heights · blue: swap neighbours · red: split and merge'; };''')
sp(n='4', slug='pendulum-wave', name='The Pendulum Wave', motif='lanterns', check='U.checkPendWave()',
   blurb="Fifteen pendulums of carefully chosen lengths swing 51, 52 … 65 times a minute: they snake, braid, split into two rows at 30 seconds, and all line up again at 60.",
   eli5="Hang fifteen balls on strings of slightly different lengths, the long ones swing slowly and the short ones swing fast. Let go of them all together. At first they make a snake, then they get all jumbled, then at exactly half a minute they make two neat rows swinging opposite ways, and at exactly one minute they're all lined up again, as if by magic. It's not magic: each one does exactly one more swing per minute than the one before.",
   grown="A small-angle pendulum of length L has period 2π√(L/g). Choosing L_k = g·(60/(2π(51 + k)))² makes pendulum k complete exactly 51 + k swings in 60 s, so their phases realign at 60 s and split into two anti-phase sets at 30 s, with travelling, standing and chaotic-looking patterns between. The page proves the swing counts, the realignment and the alternation exactly. The drawing runs in real time from the computed lengths, in 3D along a beam.",
   draw=INK+r'''const K=U.PW.K, L=[...Array(K)].map((_,k)=>U.pwLen(k)); let t0=performance.now();
  return k=>{ const t=((performance.now()-t0)/1000)%60, g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.85,.3,9), top0=cam([-3,0,2.2]), top1=cam([3,0,2.2]); ln(g,top0,top1,KEY,5);
    for(let i=0;i<K;i++){ const w=2*Math.PI*Math.sqrt(9.81/L[i]), th=.35*Math.cos(w*t), y=(i/(K-1)-.5)*6, len=L[i]*9, top=cam([y*0+(-3+6*i/(K-1)),0,2.2]), bob=cam([-3+6*i/(K-1),Math.sin(th)*len,2.2-Math.cos(th)*len]); ln(g,top,bob,KEY,1.1); disc(g,bob,7,i%2?VER:IND); }
    return 't = '+t.toFixed(1)+' s · pendulum k swings 51 + k times a minute · two rows at 30 s, aligned at 60 s'; };''')
sp(n='5', slug='newton-basins', name="Newton's Three Rivers", motif='boat', check='U.checkNewton()',
   blurb="Ask Newton's method to solve z³ = 1 from every starting point: each start drains to one of three answers, and the borders between their basins are infinitely tangled.",
   eli5="There are three special numbers that, multiplied by themselves three times, make 1. Newton's method is a way of guessing, then improving your guess, again and again, until you land on one of them. Start from any spot on the map and see which of the three you end up at, and paint that spot its colour. The map splits into three rivers, and where they meet, the edges are wiggly forever: from right on the border you might end up anywhere!",
   grown="Newton's iteration z ← z − (z³ − 1)/(3z²) converges to one of the three cube roots of unity from almost every start; near a simple root it converges quadratically, with e_{k+1}/e_k² → |f″/2f′| = 1. The basin boundaries form a fractal Julia set of the rational map, every boundary point touching all three basins (Cayley's 1879 question, answered by fractal geometry). The page proves 3,000 random starts all converge, the threefold balance, and the quadratic rate. The drawing paints the basins progressively, shaded by iteration count.",
   draw=INK+r'''const W=220,H=150, cv=document.createElement('canvas'); cv.width=W; cv.height=H; const x2=cv.getContext('2d'), im=x2.createImageData(W,H); let row=0, t=0; const cols=[[34,56,107],[210,69,47],[201,154,59]];
  return k=>{ t+=.004; const t0=performance.now(); while(row<H&&performance.now()-t0<10){ for(let i=0;i<W;i++){ const r=U.newton((i/W-.5)*3.2,(row/H-.5)*2.2), c=r.root<0?[27,27,27]:cols[r.root], sh=Math.max(.35,1-r.k/22), o=(row*W+i)*4; im.data[o]=c[0]*sh+242*(1-sh)*.3; im.data[o+1]=c[1]*sh+230*(1-sh)*.3; im.data[o+2]=c[2]*sh+207*(1-sh)*.3; im.data[o+3]=255; } row++; }
    x2.putImageData(im,0,0); const g=k.g; g.clearRect(0,0,k.w,k.h); g.save(); g.translate(k.w/2,k.h/2); g.transform(1,0,-.18,.82,0,0); g.drawImage(cv,-k.w*.42,-k.h*.4,k.w*.84,k.h*.8); g.strokeStyle=KEY; g.lineWidth=3; g.strokeRect(-k.w*.42,-k.h*.4,k.w*.84,k.h*.8); g.restore();
    return row<H?'painting row '+row+' of '+H:'three basins: indigo → 1, vermilion and gold → the two complex cube roots'; };''')
sp(n='6', slug='perfect-maze', name='The Perfect Maze', motif='pines', check='U.checkMaze()',
   blurb="Carve passages by wandering at random and backing up at dead ends: the result connects every room, and between any two rooms there is exactly one path.",
   eli5="Start in one room of a big grid and knock down a wall into a random room you haven't visited yet. Keep going. When you get stuck, walk back until you find a room with an unvisited neighbour, and keep carving. When you're done, every room is connected, and there are no loops, so there's exactly one way to get from any room to any other. Then the red thread finds the way out.",
   grown="Randomised depth-first search carves a uniform-looking spanning tree of the grid graph: n rooms, n − 1 passages, connected, therefore acyclic, so the path between any two rooms is unique (a perfect maze). The page proves edges = rooms − 1, full connectivity and that no passage crosses a wall for mazes of 80, 600 and 1,350 rooms. The drawing carves live, then threads the unique path from corner to corner by breadth-first search.",
   draw=INK+r'''const W=30,H=20; let E, shown=0, path=null, t=0; function reset(){ E=U.maze(W,H,rnd); shown=0; path=null; } reset();
  return k=>{ t+=.004; if(shown<E.length) shown+=6; else if(!path){ const adj=[...Array(W*H)].map(()=>[]); for(const [a,b] of E){ adj[a].push(b); adj[b].push(a); } const prev=new Int32Array(W*H).fill(-1), q=[0]; prev[0]=0; while(q.length){ const u=q.shift(); for(const v of adj[u]) if(prev[v]<0){ prev[v]=u; q.push(v); } } path=[]; for(let v=W*H-1;v!==0;v=prev[v]) path.push(v); path.push(0); this.h=0; } else if(++this.h>240) reset();
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.15,1.1,10), sc=5.6/W, C=i=>cam([((i%W)+.5-W/2)*sc,(((i/W)|0)+.5-H/2)*sc,0]);
    g.lineCap='round'; for(let i=0;i<Math.min(shown,E.length);i++){ const [a,b]=E[i]; ln(g,C(a),C(b),IND,Math.max(3,k.w/W*.5)); }
    if(path){ poly(g,path.map(C),VER,3); } disc(g,C(0),5,GOLD); disc(g,C(W*H-1),5,VER); return path?'the one path from corner to corner: '+path.length+' rooms':'carving: '+Math.min(shown,E.length)+' of '+(W*H-1)+' passages'; };''')
sp(n='7', slug='drum-modes', name='The Round Drum', motif='lanterns', check='U.checkDrum()',
   blurb="A drumskin vibrates in rings and wedges; its pitches are set by the zeros of Bessel functions, 1 : 1.59 : 2.14 : 2.30, not whole-number harmonics, which is why a drum thuds rather than sings.",
   eli5="When you hit a drum, the skin wobbles. Sometimes the whole middle goes up and down; sometimes one half goes up while the other half goes down; sometimes it wobbles in rings like ripples. Each way of wobbling has its own note. On a guitar string the notes fit together nicely (double, triple...), which sounds musical. On a round drum they don't fit nicely, so a drum goes THUD instead of singing a tune.",
   grown="A circular membrane fixed at radius 1 vibrates in modes J_m(j_{mn} r)·cos(mθ)·cos(ω_{mn} t) with ω_{mn} ∝ j_{mn}, the n-th zero of the Bessel function J_m. The page sums the Bessel series directly, finds the zeros by bisection, and proves j₀₁ = 2.4048256, j₁₁ = 3.8317060, j₂₁ = 5.1356223 and j₀₂ = 5.5200781 to 10⁻¹⁰ (they match scipy). The drawing cycles the four modes as a 3D surface.",
   draw=INK+r'''const modes=[[0,1],[1,1],[2,1],[0,2]], Z=modes.map(([m,n])=>U.besselZero(m,n)); let t=0, mi=0; const NR=14, NT=40;
  return k=>{ t+=.05; if(++this.f%360===0) mi=(mi+1)%4; const [m]=modes[mi], j=Z[mi], amp=Math.cos(t*j*.35)*.9, g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t*.03,.55,8);
    for(let a=0;a<NT;a+=2){ const pts=[]; for(let r=0;r<=NR;r++){ const rr=r/NR, th=a/NT*2*Math.PI; pts.push(cam([rr*2.4*Math.cos(th),rr*2.4*Math.sin(th),U.besselJ(m,j*rr)*Math.cos(m*th)*amp*1.4])); } poly(g,pts,IND,1,false,null,.7); }
    for(let r=1;r<=NR;r++){ const pts=[]; for(let a=0;a<=NT;a++){ const rr=r/NR, th=a/NT*2*Math.PI; pts.push(cam([rr*2.4*Math.cos(th),rr*2.4*Math.sin(th),U.besselJ(m,j*rr)*Math.cos(m*th)*amp*1.4])); } poly(g,pts,r===NR?KEY:VER,r===NR?2.4:1,false,null,r===NR?1:.6); }
    return 'mode (m, n) = ('+modes[mi]+') · pitch ∝ '+j.toFixed(4)+' · ratio to the fundamental '+(j/Z[0]).toFixed(3); };''')
sp(n='8', slug='figure-eight', name='The Figure-Eight Dance', motif='cranes', check='U.checkEight()',
   blurb="Three equal suns, no fourth body, no table: they chase each other round a single figure-eight forever. Found by computer in 1993, proved to exist in 2000.",
   eli5="Three stars, all the same size, pulling on each other with gravity. Usually three stars make a big mess and one gets flung away. But there's one magical way to start them where they all follow the same path, a figure 8, one after another, like three kids playing follow-the-leader around a figure 8 forever.",
   grown="Cris Moore found the figure-eight choreography numerically in 1993; Alain Chenciner and Richard Montgomery proved its existence in 2000 by minimising the action. With G = m = 1, the initial positions ±(0.97000436, −0.24308753), (0, 0) and velocities from Carles Simó's values give period T ≈ 6.32591398. The page integrates one period with a leapfrog step of 10⁻⁴ and proves every body returns within 2 × 10⁻⁴ with energy conserved to 10⁻⁸.",
   draw=INK+r'''let p=[[U.FE.x1[0],U.FE.x1[1]],[-U.FE.x1[0],-U.FE.x1[1]],[0,0]], v=[[-U.FE.v3[0]/2,-U.FE.v3[1]/2],[-U.FE.v3[0]/2,-U.FE.v3[1]/2],[U.FE.v3[0],U.FE.v3[1]]]; const tr=[[],[],[]]; let t=0;
  const acc=p=>p.map((a,i)=>{ let ax=0,ay=0; p.forEach((b,j)=>{ if(i!==j){ const dx=b[0]-a[0], dy=b[1]-a[1], r3=Math.pow(dx*dx+dy*dy,1.5); ax+=dx/r3; ay+=dy/r3; } }); return [ax,ay]; });
  return k=>{ for(let s=0;s<40;s++){ const dt=5e-4, a=acc(p); for(let i=0;i<3;i++){ v[i][0]+=a[i][0]*dt/2; v[i][1]+=a[i][1]*dt/2; p[i][0]+=v[i][0]*dt; p[i][1]+=v[i][1]*dt; } const b=acc(p); for(let i=0;i<3;i++){ v[i][0]+=b[i][0]*dt/2; v[i][1]+=b[i][1]*dt/2; } t+=dt; }
    p.forEach((q,i)=>{ tr[i].push(q.slice()); if(tr[i].length>260) tr[i].shift(); }); const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t*.1)*.3,1.0,8), Q=q=>cam([q[0]*2.6,q[1]*2.6,0]), cs=[VER,IND,GOLD];
    tr.forEach((T,i)=>poly(g,T.map(Q),cs[i],2.4,false,null,.85)); p.forEach((q,i)=>disc(g,Q(q),10,cs[i])); return 't = '+t.toFixed(2)+' of the period 6.3259'; };''')
sp(n='9', slug='rsa-locks', name='The Two-Key Lock', motif='bridge', check='U.checkRSA()',
   blurb="A lock anyone can close and only one key opens: raise the message to the power 17 mod 3,233 to lock it, to the power 2,753 to unlock. The secret is that 3,233 is 61 × 53.",
   eli5="Imagine a magic padlock. Anybody can snap it shut, because the 'lock' recipe is public. But only one person has the key to open it. The trick uses a giant clock with 3,233 hours: locking is jumping around the clock in a special way, and unlocking jumps back. To make the key you need to know that 3,233 is 61 times 53, which is easy to check but very hard to figure out when the numbers are enormous. That's how your phone keeps secrets.",
   grown="RSA (Rivest, Shamir and Adleman, 1977): with n = pq and e·d ≡ 1 (mod φ(n)), (mᵉ)ᵈ ≡ m (mod n) for every m, by Euler's theorem and the Chinese remainder theorem. The page uses p = 61, q = 53, e = 17, d = 2,753 (17·2,753 = 46,801 = 15·3,120 + 1), proves the round trip for all 3,233 messages with exact big integers, and checks Fermat's little theorem. The drawing shows a smaller lock (n = 187, e = 7, d = 23) as a chord diagram, one message travelling out and back.",
   draw=INK+r'''const n=187, e=7, d=23, mp=(b,x,m)=>{ let r=1; b%=m; while(x>0){ if(x&1) r=r*b%m; b=b*b%m; x>>=1; } return r; }; let t=0, msg=2;
  return k=>{ t+=.004; if(++this.f%240===0) msg=2+((rnd()*(n-3))|0); const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.25,1.05,9), P=i=>{ const a=i/n*2*Math.PI; return cam([Math.cos(a)*2.5,Math.sin(a)*2.5,0]); };
    for(let i=0;i<n;i++){ const j=mp(i,e,n); ln(g,P(i),P(j),IND,.7,.35); } for(let i=0;i<n;i++) disc(g,P(i),1.6,KEY,null);
    const c=mp(msg,e,n), back=mp(c,d,n), ph=(this.f%240)/240; ln(g,P(msg),P(c),VER,3,Math.min(1,ph*3)); if(ph>.5) ln(g,P(c),P(back),GOLD,3,Math.min(1,(ph-.5)*3));
    disc(g,P(msg),6,VER); disc(g,P(c),6,GOLD); return 'message '+msg+' → locked '+c+' (power 7 mod 187) → unlocked '+back+' (power 23)'; };''')
sp(n='10', slug='huffman-code', name="Huffman's Tree", motif='pines', check='U.checkHuffman()',
   blurb="Give the commonest letters the shortest codes: join the two rarest symbols again and again, and the tree you build is the best possible prefix code.",
   eli5="If you had to send a message using only dots and dashes, you'd want the letters you use most (like 'e') to be short and rare ones (like 'z') to be long. Huffman's trick: take the two rarest letters and tie them together into a little branch. Treat that branch as one new letter. Keep tying the two rarest things together until you have one big tree. Then each letter's code is the path from the top of the tree to it: left is 0, right is 1.",
   grown="David Huffman's 1952 algorithm repeatedly merges the two least frequent nodes; the resulting prefix code minimises the average codeword length L among all prefix codes, with H ≤ L < H + 1 (H the entropy) and Kraft sum Σ2^(−ℓᵢ) = 1 for a full binary tree. The page builds the code for this world's motto and proves the prefix property, Kraft equality and the entropy bounds. The drawing grows the tree in 3D, frequent symbols near the top.",
   draw=INK+r'''const freq={}; for(const c of U.TEXT) freq[c]=(freq[c]||0)+1; const code=U.huffman(freq), syms=Object.keys(code).sort((a,b)=>code[a].length-code[b].length||code[a].localeCompare(code[b])); let t=0;
  return k=>{ t+=.004; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.35,.2,9), D=Math.max(...syms.map(s=>code[s].length)), pos=c=>{ let x=0; for(let i=0;i<c.length;i++) x+=(c[i]==='1'?1:-1)*3/Math.pow(2,i+.5); return cam([x,0,2.4-c.length*4.6/D]); };
    const nodes=new Set(['']); syms.forEach(s=>{ for(let i=1;i<=code[s].length;i++) nodes.add(code[s].slice(0,i)); }); for(const nd of nodes) if(nd){ ln(g,pos(nd.slice(0,-1)),pos(nd),KEY,1.4); }
    syms.forEach(s=>{ const p=pos(code[s]); disc(g,p,5+freq[s]*.5,s===' '?GOLD:VER); g.fillStyle=KEY; g.font='bold 12px Georgia,serif'; g.fillText(s===' '?'␣':s,p[0]-4,p[1]+18); });
    const L=syms.reduce((a,s)=>a+freq[s]*code[s].length,0)/U.TEXT.length; return syms.length+' symbols · average '+L.toFixed(3)+' bits per letter (fixed-length would need '+Math.ceil(Math.log2(syms.length))+')'; };''')
sp(n='11', slug='epidemic-curve', name='The Epidemic Curve', motif='cranes', check='U.checkSIR()',
   blurb="Susceptible, infected, recovered: the outbreak rises and falls, and how many are ever touched depends on one number, R₀, through z = 1 − e^(−R₀z).",
   eli5="When a cold goes around a school, each sick kid passes it to some others before getting better. The magic number R₀ says how many, on average. If it's less than 1, the cold fizzles out. If it's more than 1, it spreads, rises to a peak, then falls as fewer people are left to catch it. A simple equation tells you, ahead of time, how many will catch it in the end.",
   grown="Kermack and McKendrick's SIR model (1927): Ṡ = −βSI, İ = βSI − γI, Ṙ = γI with R₀ = β/γ. The final fraction ever infected z satisfies z = 1 − e^(−R₀z), with no outbreak when R₀ ≤ 1. The page integrates with RK4 for R₀ = 1.5, 2.5 and 4 and proves the end state matches the final-size law to 0.1%, and that R₀ = 0.9 never takes off. The drawing sweeps R₀ and draws the three curves as layered ribbons in 3D.",
   draw=INK+r'''let t=0; return k=>{ t+=.003; const R0=1.2+2.8*(.5-.5*Math.cos(t)), g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.5,.4,9); let S=1-1e-4, I=1e-4, R=0; const b=R0*.1, gm=.1, pts=[[],[],[]];
    for(let s=0;s<=600;s++){ if(s%4===0){ const x=(s/600-.5)*6; pts[0].push(cam([x,-1,S*2.4-1.2])); pts[1].push(cam([x,0,I*2.4*2-1.2])); pts[2].push(cam([x,1,R*2.4-1.2])); } const dS=-b*S*I, dI=b*S*I-gm*I; S+=dS*.6; I+=dI*.6; R=1-S-I; }
    [[pts[0],IND],[pts[1],VER],[pts[2],SAGE]].forEach(([P,c])=>poly(g,P,c,3)); const z=U.finalSize(R0), fz=cam([3,1,z*2.4-1.2]); disc(g,fz,6,GOLD);
    return 'R₀ = '+R0.toFixed(2)+' · ever infected '+(z*100).toFixed(1)+'% (gold: z = 1 − e^(−R₀z)) · indigo S, vermilion I (×2), green R'; };''')
sp(n='12', slug='catalan-mountains', name='The Catalan Mountains', motif='pines', check='U.checkCatalan()',
   blurb="Draw a mountain range of n up-strokes and n down-strokes that never dips below the ground: the number of ways is the n-th Catalan number, here drawn as ranges fading into mist.",
   eli5="Draw a mountain range with your pencil: each step goes up-and-right or down-and-right, you have to start and end on the ground, and you're never allowed to go underground. How many different mountain ranges can you draw with 5 ups and 5 downs? Exactly 42! With 13 ups and downs, 742,900. Those counts are called the Catalan numbers, and they show up everywhere, from brackets to trees to handshakes.",
   grown="Dyck paths of semilength n are counted by the Catalan numbers Cₙ = C(2n, n)/(n + 1), proved bijectively by the reflection principle (André, 1887). The page enumerates every path for n = 1…13 (up to 742,900 paths) and proves the count equals the formula. The drawing samples uniformly random Dyck paths (cycle lemma) and layers them as ukiyo-e ridgelines receding into mist.",
   draw=INK+r'''const n=14; function randDyck(){ const s=[...Array(n+1).fill(1),...Array(n).fill(-1)]; for(let i=s.length-1;i>0;i--){ const j=(rnd()*(i+1))|0; [s[i],s[j]]=[s[j],s[i]]; } let h=0,mn=0,mi=0; s.forEach((v,i)=>{ h+=v; if(h<mn){ mn=h; mi=i+1; } }); const r=s.slice(mi).concat(s.slice(0,mi)); return r.slice(1); }
  let R=[...Array(6)].map(randDyck), t=0; return k=>{ t+=.003; if(++this.f%400===0){ R.shift(); R.push(randDyck()); } const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.2,.25,9);
    R.forEach((P,li)=>{ const y=(5-li)*.8-1.5, pts=[cam([-3.2,y,-1.4])]; let h=0; P.forEach((v,i)=>{ h+=v; pts.push(cam([-3.2+6.4*(i+1)/P.length,y,-1.4+h*.32])); }); pts.push(cam([3.2,y,-1.4])); const a=.25+li*.13; poly(g,pts,KEY,1.4,true,li===5?IND:li%2?IND2:'#8aa0c8',a+.1); });
    const C=[1]; for(let i=1;i<=n;i++) C.push(C[i-1]*2*(2*i-1)/(i+1)); return 'each ridge: a random range of '+n+' ups and '+n+' downs, one of '+C[n].toLocaleString()+' possible'; };''')
sp(n='13', slug='doppler-crests', name='The Passing Horn', motif='boat', check='U.checkDoppler()',
   blurb="A horn moving toward you crowds its wave crests together and sounds higher; moving away it stretches them and sounds lower: f·c/(c ∓ v), seen here as rings bunching ahead of the boat.",
   eli5="When a fire truck races toward you, its siren sounds high: neee! When it passes and drives away, it suddenly sounds low: nyooow. That's because the truck is chasing its own sound waves, squishing them together in front and stretching them out behind. Squished waves sound higher, stretched waves sound lower. Watch the rings bunch up in front of the moving boat.",
   grown="A source moving at speed v emits crests every 1/f; each crest spreads at c from where it was emitted, so a listener ahead receives them every (c − v)/(cf) and hears f·c/(c − v), and one behind hears f·c/(c + v) (Christian Doppler, 1842). The page computes crest arrival times directly and proves both formulas to 10⁻⁶ for three cases, including a 440 Hz horn at 30 m/s (482.17 Hz ahead, 404.61 Hz behind). The drawing emits the crests live in 3D.",
   draw=INK+r'''const rings=[]; let t=0, x=-3; return k=>{ t+=.016; x+=.012; if(x>3.4){ x=-3.4; rings.length=0; } if(++this.f%10===0) rings.push([x,t]); const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.3,.85,9), c=.06;
    for(const [x0,t0] of rings){ const r=(t-t0)*(.012/.016)/.6, pts=[]; for(let i=0;i<=60;i++){ const a=i/60*2*Math.PI; pts.push(cam([x0+r*Math.cos(a),r*Math.sin(a),0])); } poly(g,pts,IND,1.4,false,null,Math.max(.1,1-r/4)); }
    const b=cam([x,0,0]), b2=cam([x-.35,0,0]); poly(g,[cam([x+.25,0,0]),cam([x-.3,.18,0]),cam([x-.3,-.18,0])],KEY,1.5,true,VER); const ear=[cam([3,0,0]),cam([-3,0,0])]; disc(g,ear[0],6,GOLD); disc(g,ear[1],6,SAGE);
    return 'v = 0.6 c · ahead (gold) hears '+(1/(1-.6)).toFixed(2)+'× the pitch, behind (green) '+(1/(1+.6)).toFixed(3)+'×'; };''')
sp(n='14', slug='reiter-snowflake', name="Reiter's Snowflake", motif='cranes', check='U.checkReiter()',
   blurb="Water vapour diffuses across a hexagonal grid and freezes where ice already touches: a six-armed crystal grows, perfectly symmetric because the rules are, with no symmetry painted on.",
   eli5="A snowflake starts as a tiny speck of ice floating in cold, damp air. Bits of water in the air drift around and freeze onto it wherever they touch the ice. Because ice likes to make six-sided shapes, the snowflake grows six arms, all exactly the same. Here we grow one on a grid of tiny hexagons, and nobody tells it to be symmetric, it just is.",
   grown="Clifford Reiter's 2005 cellular model: on a hexagonal grid each cell holds a water level s; cells that are frozen (s ≥ 1) or touch a frozen cell are receptive and gain γ per step, while the rest diffuse by averaging with their six neighbours (α), with a constant-vapour boundary β. The page grows 90 steps from a single seed (α = 1, β = 0.4, γ = 0.001) and proves the crystal is invariant under all six rotations and the mirror to 10⁻¹⁵. The drawing grows a larger flake live.",
   draw=INK+r'''const Rad=30, al=1, be=.4, ga=.002; const cells=[], idx=new Map(); for(let q=-Rad;q<=Rad;q++) for(let r=Math.max(-Rad,-q-Rad);r<=Math.min(Rad,-q+Rad);r++){ idx.set(q+','+r,cells.length); cells.push([q,r]); }
  let s=new Float64Array(cells.length).fill(be); s[idx.get('0,0')]=1; const nb=cells.map(([q,r])=>[[1,0],[-1,0],[0,1],[0,-1],[1,-1],[-1,1]].map(([a,b])=>idx.get((q+a)+','+(r+b)))); let steps=0, t=0;
  function step(){ const rec=s.map((v,i)=>v>=1||nb[i].some(j=>j!==undefined&&s[j]>=1)); const v=s.map((x,i)=>rec[i]?0:x), ns=new Float64Array(s.length); s.forEach((x,i)=>{ const js=nb[i]; if(js.some(j=>j===undefined)){ ns[i]=be; return; } let a=0; for(const j of js) a+=v[j]; ns[i]=(rec[i]?x+ga:0)+v[i]+al/2*(a/6-v[i]); }); s=ns; steps++; }
  return k=>{ t+=.003; for(let i=0;i<3;i++) step(); if(steps>900){ s=new Float64Array(cells.length).fill(be); s[idx.get('0,0')]=1; steps=0; } const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t,1.2,10), sc=2.6/Rad; let fr=0;
    cells.forEach(([q,r],i)=>{ if(s[i]<1) return; fr++; const x=(q+r/2)*sc, y=r*Math.sqrt(3)/2*sc, c=cam([x,y,0]); const hx=[]; for(let a=0;a<6;a++){ const ang=a*Math.PI/3+Math.PI/6; hx.push(cam([x+Math.cos(ang)*sc*.58,y+Math.sin(ang)*sc*.58,0])); } poly(g,hx,IND,.6,true,s[i]>1.6?CRM:'#c9d6ee'); });
    return 'step '+steps+' · '+fr+' frozen cells · six arms, no symmetry imposed'; };''')
sp(n='15', slug='the-colony', name='The Colony', motif='bridge', check='U.checkAll()',
   blurb="The fifteenth print is made of the other fourteen: every subject re-proved in turn, a colony choosing the short bridge by its own trails, and a swarm of blind agents posing as emergent, rejected.",
   eli5="This print watches over all the others. First it re-does every page's homework, one by one. Then it runs an ant experiment: there are two bridges to the food, a short one and a long one. Nobody tells the ants which is shorter, but ants on the short bridge get back sooner and leave more smell, so more ants follow, and soon almost all of them use the short bridge. Then we sneak in a pretend colony of ants that can't smell anything at all, and the print has to say: that's not real teamwork, rejected.",
   grown="Print 15 runs the fourteen subject checks of prints 1–14 in this page, the emergence check that every print runs, and Deneubourg's double-bridge model (1990): each ant picks a branch with probability ∝ (k + pheromone)², and the short branch is reinforced twice as often per unit time. With trail-laying the colony settles on the short bridge in 40 of 40 runs; with no trail it splits 50/50. Finally a colony of blind agents is passed to the emergence check and must be rejected. The drawing runs the bridge live, with fourteen stamps for the fourteen prints.",
   draw=INK+r'''let ps=0, pl=0, ants=[], t=0, nS=0, nL=0; const res=U.lastAll||U.CHECKS.map(()=>({ok:true}));
  return k=>{ t+=.004; for(let i=0;i<2;i++){ const ws=Math.pow(20+ps,2), wl=Math.pow(20+pl,2); ants.push({short:rnd()<ws/(ws+wl),f:0}); } ants.forEach(a=>a.f+=a.short?.02:.01); ants=ants.filter(a=>{ if(a.f>=1){ if(a.short){ ps+=1; nS++; } else { pl+=1; nL++; } return false; } return true; }); ps*=.998; pl*=.998; if(nS+nL>1500){ ps=pl=0; nS=nL=0; ants=[]; }
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.2,.9,9), nest=[-2.8,0,0], food=[2.8,0,0], shortP=s=>[-2.8+5.6*s,Math.sin(Math.PI*s)*.6,0], longP=s=>[-2.8+5.6*s,-Math.sin(Math.PI*s)*2.1,0];
    poly(g,[...Array(41)].map((_,i)=>cam(shortP(i/40))),VER,2+Math.min(10,ps/6)); poly(g,[...Array(41)].map((_,i)=>cam(longP(i/40))),IND,2+Math.min(10,pl/6)); disc(g,cam(nest),10,KEY); disc(g,cam(food),10,GOLD);
    for(const a of ants) disc(g,cam((a.short?shortP:longP)(a.f)),2.2,KEY,null);
    for(let i=0;i<14;i++){ const p=cam([-2.9+i*.45,2.2,0]); g.fillStyle=res[i].ok?VER:'#888'; g.fillRect(p[0]-7,p[1]-7,14,14); g.fillStyle=CRM; g.font='bold 9px Georgia,serif'; g.fillText(i+1,p[0]-5,p[1]+3); }
    return 'short bridge '+(nS+nL?(100*nS/(nS+nL)).toFixed(0):0)+'% of trips · the red stamps above: the fourteen prints, all re-proved'; };''')

ART = r"""
  // ---------- THE PRINT: an original ukiyo-e-style landscape made on load (MODEL), and the colony living on it ----------
  function makePrint(W,H,motif){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), R=rnd;
    g.fillStyle='#f2e6cf'; g.fillRect(0,0,W,H); for(let i=0;i<500;i++){ g.strokeStyle='rgba(150,120,80,'+(R()*.06)+')'; g.lineWidth=.6; const x=R()*W, y=R()*H; g.beginPath(); g.moveTo(x,y); g.lineTo(x+(R()-.5)*30,y+(R()-.5)*6); g.stroke(); }
    const dawn=R()<.4, sky=g.createLinearGradient(0,0,0,H*.55); sky.addColorStop(0,dawn?'#d2452f':'#22386b'); sky.addColorStop(1,'rgba(242,230,207,0)'); g.fillStyle=sky; g.fillRect(0,0,W,H*.55);
    const sx=W*(.15+.7*R()), sy=H*(.12+.2*R()), sr=H*(.07+.05*R()); g.fillStyle=dawn?'#f2e6cf':'#d2452f'; g.beginPath(); g.arc(sx,sy,sr,0,7); g.fill();
    const ridge=(base,amp,rough)=>{ const P=[]; let y=0; for(let x=0;x<=W;x+=4){ y+=((R()-.5)*rough); y*=.96; P.push([x,base+Math.sin(x/W*Math.PI*(1+R()*.02))*-amp+y]); } return P; };
    [[.52,H*.18,6,'#3d5a95'],[.62,H*.12,5,'#22386b'],[.72,H*.07,4,'#1b2a52']].forEach(([b,a,r,col],li)=>{ const P=ridge(H*b,a*(.6+R()*.8),r); const gr=g.createLinearGradient(0,H*b-a,0,H); gr.addColorStop(0,col); gr.addColorStop(1,'rgba(242,230,207,.1)');
      g.beginPath(); g.moveTo(0,H); P.forEach(p=>g.lineTo(p[0],p[1])); g.lineTo(W,H); g.closePath(); g.fillStyle=gr; g.fill(); g.strokeStyle='#1b1b1b'; g.lineWidth=1.4; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke();
      if(li<2){ const my=H*b+H*.04; g.fillStyle='rgba(242,230,207,.85)'; for(let m=0;m<3;m++){ const x=R()*W*.8, w=W*(.15+R()*.25); g.beginPath(); g.ellipse(x+w/2,my+R()*H*.03,w/2,H*.018,0,0,7); g.fill(); } } });
    const sea=H*.82; g.fillStyle='#22386b'; g.fillRect(0,sea,W,H-sea); g.strokeStyle='#f2e6cf'; g.lineWidth=1; const rr=10; for(let y=sea+rr*.5,row=0;y<H+rr;y+=rr*.55,row++) for(let x=(row%2)*rr;x<W+rr;x+=rr*2) for(let q=1;q<=3;q++){ g.beginPath(); g.arc(x,y,rr*q/3,Math.PI,2*Math.PI); g.stroke(); }
    g.strokeStyle='#1b1b1b'; g.fillStyle='#1b1b1b';
    if(motif==='pines') for(let i=0;i<5;i++){ const x=W*(.05+R()*.9), y=H*(.66+R()*.1), h=H*(.08+R()*.08); g.lineWidth=2; g.beginPath(); g.moveTo(x,y); g.lineTo(x+(R()-.5)*8,y-h); g.stroke(); for(let j=0;j<3;j++){ g.beginPath(); g.ellipse(x+(R()-.5)*16,y-h*(.5+j*.22),12+R()*8,3+R()*2,(R()-.5)*.4,0,7); g.fillStyle='#2f4a3a'; g.fill(); } }
    if(motif==='cranes') for(let i=0;i<7;i++){ const x=W*(.2+R()*.6), y=H*(.12+R()*.25), s=6+R()*6; g.lineWidth=1.6; g.beginPath(); g.moveTo(x-s,y-s*.4); g.quadraticCurveTo(x-s*.4,y,x,y); g.quadraticCurveTo(x+s*.4,y,x+s,y-s*.4); g.stroke(); }
    if(motif==='boat'){ const x=W*(.3+R()*.4), y=sea+H*.04; g.beginPath(); g.moveTo(x-30,y); g.quadraticCurveTo(x,y+12,x+34,y-4); g.lineTo(x-30,y); g.fillStyle='#5a3a22'; g.fill(); g.stroke(); g.lineWidth=1.5; g.beginPath(); g.moveTo(x,y); g.lineTo(x,y-34); g.stroke(); g.fillStyle='#f2e6cf'; g.fillRect(x+1,y-32,16,22); g.strokeRect(x+1,y-32,16,22); }
    if(motif==='lanterns') for(let i=0;i<6;i++){ const x=W*(.1+i*.15), y=H*(.32+Math.sin(i)*.04); g.lineWidth=1; g.beginPath(); g.moveTo(x,y-14); g.lineTo(x,y-26); g.stroke(); g.fillStyle='#d2452f'; g.beginPath(); g.ellipse(x,y,7,11,0,0,7); g.fill(); g.stroke(); }
    if(motif==='bridge'){ const y=sea-2; g.lineWidth=3; g.strokeStyle='#d2452f'; g.beginPath(); g.moveTo(W*.18,y); g.quadraticCurveTo(W*.5,y-H*.16,W*.82,y); g.stroke(); g.lineWidth=1.4; g.strokeStyle='#1b1b1b'; for(let i=1;i<10;i++){ const x=W*(.18+.064*i), yy=y-Math.sin(Math.PI*i/10)*H*.155*.9; g.beginPath(); g.moveTo(x,yy); g.lineTo(x,y+4); g.stroke(); } }
    g.fillStyle='#d2452f'; g.fillRect(W-38,H-46,26,32); g.fillStyle='#f2e6cf'; g.font='bold 9px Georgia,serif'; g.fillText('ERIS',W-36,H-27); g.strokeStyle='#1b1b1b'; g.lineWidth=3; g.strokeRect(1.5,1.5,W-3,H-3);
    return c; }
  function printFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, L=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++) L[i]=(.3*d[4*i]+.59*d[4*i+1]+.11*d[4*i+2])/255; for(let y=1;y<GH-1;y++) for(let xx=1;xx<GW-1;xx++){ const i=y*GW+xx, e=Math.abs(L[i+1]-L[i-1])+Math.abs(L[i+GW]-L[i-GW]); F[i]=Math.min(1,e*2.2+(1-L[i])*.25); } return F; }
"""

PAGE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Print __N__ · __TITLE__ · Mayhem</title><meta name="description" content="__BLURB_A__">
<style>
:root{--ind:#22386b;--ver:#d2452f;--crm:#f2e6cf;--key:#1b1b1b;--gold:#c99a3b}
body{margin:0;min-height:100vh;font:17px/1.65 Georgia,"Hiragino Mincho ProN",serif;color:var(--key);background:linear-gradient(180deg,#22386b 0,#3d5a95 220px,#e9dcc0 220px);}
main{position:relative;max-width:1000px;margin:4vh auto;padding:30px 36px 30px 92px;background:var(--crm);border:3px solid var(--key);box-shadow:0 18px 50px rgba(0,0,0,.35);background-image:repeating-linear-gradient(90deg,rgba(150,120,80,.035) 0 2px,transparent 2px 7px)}
.cart{position:absolute;left:22px;top:30px;writing-mode:vertical-rl;background:var(--crm);border:3px solid var(--key);padding:14px 8px;font:700 20px Georgia,serif;letter-spacing:.12em;box-shadow:4px 4px 0 var(--ind)}
.cart small{font-size:11px;letter-spacing:.3em;color:var(--ver)}
.kick{font:700 11px Georgia,serif;letter-spacing:.3em;color:var(--ind);text-transform:uppercase}
h1{margin:.2em 0;font:700 clamp(28px,4.4vw,44px)/1.1 Georgia,serif;color:var(--ind)}
.eli5{margin:18px 0;padding:16px 22px;background:#fbf4e4;border:3px solid var(--key);border-left:14px solid var(--ver);font-size:18px;box-shadow:5px 5px 0 var(--ind)}
.eli5 h2{margin:0 0 6px;font:700 20px Georgia,serif;color:var(--ver)}
figure{margin:20px 0}figcaption{font:italic 14px Georgia,serif;color:#5a4a3a;margin-top:6px}
canvas{display:block;width:100%;border:3px solid var(--key)}
canvas#sim{aspect-ratio:3/2;background:radial-gradient(circle at 50% 40%,#fbf4e4,#efe2c6)}
canvas#art{aspect-ratio:3/2;background:#f2e6cf}
#stat,#emer{font:13px Georgia,serif;font-style:italic;color:#4a3a2a;min-height:1.4em}
.t{display:inline-block;padding:0 7px;font:700 11px Georgia,serif;border:2px solid var(--key)}.LIT{background:#8fc79a}.AMBER{background:#f0c070}.WALL{background:var(--ver);color:#fff}.MODEL{background:#c8d3ea}
h3{font:700 19px Georgia,serif;color:var(--ind);border-bottom:3px solid var(--ver);display:inline-block}
.seal{position:absolute;right:26px;top:26px;width:54px;height:54px;background:var(--ver);color:var(--crm);font:700 12px Georgia,serif;display:grid;place-items:center;border:2px solid #8b1d10;transform:rotate(4deg)}
code{word-break:break-all;font-size:11px}a{color:var(--ver)}
.prints{columns:2;font-size:15px}
body.thumb{background:#f2e6cf}body.thumb main{margin:0;padding:0;max-width:none;border:0;box-shadow:none;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style></head><body><main>
<div class="cart">__TITLE__ <small>PRINT __N__ OF 15</small></div><div class="seal">ERIS</div>
<p class="kick"><span class="t MODEL">MODEL</span> a print of Mayhem, kept by ERIS</p>
<h1>__TITLE__</h1>
<p>__BLURB_H__</p>
<div class="eli5"><h2>Explain it like I'm five</h2>__ELI5__<br><br><b>And the little red dots on the print?</b> They're a colony of tiny creatures. Each one can only sniff a little way ahead, to the left and to the right, and walks toward the strongest smell, leaving a smell trail behind. Nobody is in charge. But together they find the interesting parts of the picture (the edges, the dark shapes) and make roads along them. That's called <i>emergence</i>: the team does something no single creature planned.</div>
<figure><canvas id="sim" aria-label="__TITLE__, live"></canvas><figcaption>Fig. 1. The subject, drawn live.</figcaption></figure>
<p id="stat"></p>
<p id="proof">checking…</p>
<figure class="pf"><canvas id="art" aria-label="the print, with the colony living on it"></canvas><figcaption>The print: an original woodblock-style landscape made fresh on this load (never the same twice), and the colony of 600 agents foraging on it.</figcaption></figure>
<p id="emer"></p>
<h3>What the scholar says</h3><p>__GROWN__</p>
<p><b>The colony.</b> Each agent senses the trail-plus-picture field at three points ahead (left, centre, right), turns toward the strongest, steps, and deposits trail, more where the print is rich; the trail diffuses and evaporates (a Physarum model after Jeff Jones, 2010). The picture is the food: edges and dark masses of this very print. Emergence is proved on load against a control colony of blind agents, the known-bad, which must not show it.</p>
__EXTRA__
<p><span class="t LIT">LIT</span> the subject and the emergence, proved on load (above). <span class="t AMBER">AMBER</span> the live colony’s percentage, which depends on this load’s random print. <span class="t MODEL">MODEL</span> the print, the woodblock style, the cartouche and the seal are ornament.</p>
<p><small>seal <code>__SEAL__</code> = sha256(name|slug|blurb) · <a href="../../index.html">back to Mayhem</a></small></p>
</main>
<script>
__LIB__
const NAME=__NAME_J__,SLUG=__SLUG_J__,BLURB=__BLURB_J__,SEAL="__SEAL__";
(async()=>{ 'use strict'; const U=UKIYO_LIB, p=document.getElementById('proof'), thumb=/[?&]thumb=1/.test(location.search); if(thumb) document.body.classList.add('thumb');
  const rnd=()=>{ const u=new Uint32Array(1); crypto.getRandomValues(u); return u[0]/4294967296; };
  try{ const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(NAME+'|'+SLUG+'|'+BLURB)); const h=[...new Uint8Array(b)].map(v=>v.toString(16).padStart(2,'0')).join(''); if(h!==SEAL) throw Error('seal mismatch');
    const subj=String(__CHECK__), emer=thumb?'':U.checkEmergence(); p.innerHTML='<span class="t LIT">LIT</span> self-check passed: seal recomputed; '+subj.replace(/[<&]/g,'')+(emer?'<br><span class="t LIT">LIT</span> '+emer.replace(/[<&]/g,''):''); }
  catch(e){ p.innerHTML='<span class="t WALL">FAIL</span> '+String(e.message).replace(/[<&]/g,''); throw e; }
  const V3=(k,yaw,pitch,dist)=>{ const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch), sc=Math.min(k.w,k.h)/7;
    return v=>{ const x=v[0]*cy-v[1]*sy, y0=v[0]*sy+v[1]*cy, y=y0*cp-v[2]*sp, z=y0*sp+v[2]*cp, f=dist/(dist+y); return [k.w/2+x*sc*f, k.h/2-z*sc*f, y, f]; }; };
  const mk=id=>{ const c=document.getElementById(id), k={c,g:c.getContext('2d'),w:0,h:0}; const size=()=>{ const d=Math.min(2,devicePixelRatio||1); k.w=c.clientWidth||600; k.h=c.clientHeight||400; c.width=Math.round(k.w*d); c.height=Math.round(k.h*d); k.g.setTransform(d,0,0,d,0,0); }; size(); addEventListener('resize',size); return k; };
  const ks=mk('sim'), ka=mk('art'), st=document.getElementById('stat'), em=document.getElementById('emer');
  __ART__
  // the print and its colony
  const PW=480, PH=320, GW=120, GH=80; let print, colony, made=0; function remake(){ print=makePrint(PW,PH,__MOTIF__); colony=U.colony({W:GW,H:GH,food:printFood(print,GW,GH),N:600,R:rnd}); made=performance.now(); } remake();
  const frame=(function(){ __DRAW__ }).call({f:0});
  const slow=matchMedia('(prefers-reduced-motion: reduce)').matches; let f=0;
  (function L(){ requestAnimationFrame(L); if(document.hidden||(slow&&(++f%4))) return;
    if(!thumb){ const s=frame(ks); if(s) st.textContent=s; }
    if(performance.now()-made>45000) remake(); colony.step(); const g=ka.g; g.clearRect(0,0,ka.w,ka.h); g.drawImage(print,0,0,ka.w,ka.h);
    const T=colony.trail; let mx=0; for(let i=0;i<T.length;i+=7) if(T[i]>mx) mx=T[i]; const cw=ka.w/GW, chh=ka.h/GH; g.fillStyle='#d2452f';
    for(let i=0;i<T.length;i++){ const v=T[i]/(mx||1); if(v>.12){ g.globalAlpha=Math.min(.55,v*.7); g.fillRect((i%GW)*cw,((i/GW)|0)*chh,cw,chh); } } g.globalAlpha=1; g.fillStyle='#1b1b1b'; for(const a of colony.A) g.fillRect(a.x*cw-1,a.y*chh-1,2,2);
    if(!thumb&&(f++%30===0)) em.textContent='live colony (AMBER): '+(colony.stats().onTop*100).toFixed(0)+'% of its visits so far fall on the richest 10% of this print (chance would be 10%)'; })();
})();
</script></body></html>
'''
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/prints-ukiyo/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra15 = '<h3>The fourteen prints</h3><ol class="prints">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:14]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra15 if s['n'] == '15' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__MOTIF__': json.dumps(s['motif'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('\\u2019', '’').replace('__LIB__', LIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/prints-ukiyo', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/ukiyo.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>2} {o['slug']:22} {o['seal'][:12]}")
