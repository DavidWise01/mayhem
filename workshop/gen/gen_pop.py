# The comic: thirteen pop-art panels and a fourteenth, the comic book that checks them all.
# Style for this batch (picked at random): POP ART. Same sphere contract as always.
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
LIB = open('/home/claude/mayhem/poplib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=POP_LIB;", '')
INK = r"""const RED='#e8202a', YEL='#ffd400', BLU='#1f5fd1', BLK='#111', WHT='#fffdf5', PNK='#ff7eb6';
  const dots=(g,col,bg,sz=6)=>{ const c=document.createElement('canvas'); c.width=c.height=sz; const x=c.getContext('2d'); x.fillStyle=bg; x.fillRect(0,0,sz,sz); x.fillStyle=col; x.beginPath(); x.arc(sz/2,sz/2,sz*.32,0,7); x.fill(); return g.createPattern(c,'repeat'); };
  const out=(g,w=3)=>{ g.strokeStyle=BLK; g.lineWidth=w; g.stroke(); };
  const burst=(g,x,y,r,txt,col=YEL)=>{ g.beginPath(); for(let i=0;i<=24;i++){ const a=i/24*Math.PI*2, R=i%2?r*.62:r; i?g.lineTo(x+Math.cos(a)*R,y+Math.sin(a)*R):g.moveTo(x+Math.cos(a)*R,y+Math.sin(a)*R); } g.fillStyle=col; g.fill(); out(g,3);
    g.font='900 '+(r*.42|0)+'px "Arial Black",Impact,sans-serif'; g.textAlign='center'; g.textBaseline='middle'; g.lineWidth=4; g.strokeStyle=BLK; g.strokeText(txt,x,y); g.fillStyle=RED; g.fillText(txt,x,y); g.textAlign='start'; g.textBaseline='alphabetic'; };"""
S = []
def sp(**k): S.append(k)

sp(n='1', slug='game-of-life', name='The Game of Life', pow='BLINK!', check='P.checkLife()',
   blurb="Four rules on a grid of squares: lonely cells die, crowded cells die, three neighbours make a birth. Out of nothing but that, gliders walk and patterns live and die.",
   eli5="Imagine a big checkerboard where every square is either alive (coloured in) or empty. Every tick, each square looks at its 8 neighbours. Too few friends and it dies of loneliness; too many and it dies of crowding; exactly three neighbours and a new one is born. That's the whole game! But from those tiny rules, little creatures appear that walk across the board, called gliders, and some shapes blink forever.",
   grown="John Conway's Life (1970): a live cell survives with 2 or 3 live neighbours, a dead cell is born with exactly 3, on a torus. The page proves that a glider reappears translated one cell diagonally every 4 generations, that a blinker has period 2, and that the 7-cell 'diehard' lives exactly 130 generations before vanishing (independently confirmed in Python). The drawing runs a random soup in 3D and reseeds when it settles.",
   draw=INK+r'''const W=56,H=40; let g0, gen=0, t=0, still=0, prev=0; function seed(){ g0=new Uint8Array(W*H).map(()=>rnd()<.28?1:0); gen=0; still=0; } seed(); const red=null;
  return k=>{ t+=.003; if(++this.f%3===0){ g0=P.life(g0,W,H); gen++; const pop=g0.reduce((a,b)=>a+b,0); still=pop===prev?still+1:0; prev=pop; if(still>40||gen>900) seed(); }
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.25,1.0,10), sc=6/W, pat=this.pat||(this.pat=dots(g,RED,'#ff5a5a',5));
    for(let y=0;y<H;y++) for(let x=0;x<W;x++) if(g0[y*W+x]){ const a=cam([(x-W/2)*sc,(y-H/2)*sc,0]), b=cam([(x+1-W/2)*sc,(y+1-H/2)*sc,0]); g.fillStyle=pat; g.fillRect(a[0],a[1],b[0]-a[0]-1,b[1]-a[1]-1); g.strokeStyle=BLK; g.lineWidth=1.2; g.strokeRect(a[0],a[1],b[0]-a[0]-1,b[1]-a[1]-1); }
    if(gen%120<30) burst(g,k.w*.85,k.h*.18,46,'BLINK!'); return 'generation '+gen+' · alive '+prev; };''')
sp(n='2', slug='kuramoto-fireflies', name='The Fireflies', pow='SYNC!', check='P.checkKuramoto()',
   blurb="A swarm of fireflies, each with its own rhythm, each nudged by the others: below a critical pull they flash at random; above it, most of them lock into one beat.",
   eli5="Imagine a tree full of fireflies, each blinking at its own speed. Every firefly watches the others and tries a little to blink when they blink. If they don't try very hard, the tree just twinkles randomly. But turn up how hard they try past a certain point, and suddenly lots of them start flashing all together, like one big heartbeat. Real fireflies in some forests really do this!",
   grown="Kuramoto's model θ̇ᵢ = ωᵢ + K·r·sin(ψ − θᵢ), with natural frequencies drawn from a Lorentzian of half-width γ, has the exact large-N solution r = √(1 − 2γ/K) above K_c = 2γ and r = 0 below. The page simulates 3,000 oscillators and proves r ≈ 0.707 at K = 4γ and r ≈ 0 at K = 0.8γ. The drawing sweeps K up and down across K_c; the arrow is r·e^{iψ}.",
   draw=INK+r'''const N=260, g_=.5, w=new Float64Array(N), th=new Float64Array(N); for(let i=0;i<N;i++){ w[i]=g_*Math.tan(Math.PI*(rnd()-.5)); w[i]=Math.max(-6,Math.min(6,w[i])); th[i]=rnd()*6.283; } let t=0;
  return k=>{ t+=.004; const K=g_*(.4+3.6*(.5-.5*Math.cos(t*.5))); let C=0,S=0; for(let i=0;i<N;i++){ C+=Math.cos(th[i]); S+=Math.sin(th[i]); } C/=N; S/=N; const r=Math.hypot(C,S), psi=Math.atan2(S,C); for(let i=0;i<N;i++) th[i]+=.04*(w[i]+K*r*Math.sin(psi-th[i]));
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t*.4,.9,9);
    for(let i=0;i<N;i++){ const a=th[i], lit=Math.cos(a)>.96, rr=2.2+((i*37)%10)/12, q=cam([Math.cos(a)*rr,Math.sin(a)*rr,((i*53)%20)/20-.5]); g.beginPath(); g.arc(q[0],q[1],lit?6:3,0,7); g.fillStyle=lit?YEL:'rgba(31,95,209,.7)'; g.fill(); if(lit){ g.strokeStyle=BLK; g.lineWidth=1.5; g.stroke(); } }
    const o=cam([0,0,0]), e=cam([C*2.2,S*2.2,0]); g.strokeStyle=RED; g.lineWidth=6; g.beginPath(); g.moveTo(o[0],o[1]); g.lineTo(e[0],e[1]); g.stroke(); g.strokeStyle=BLK; g.lineWidth=2; g.stroke();
    if(r>.6) burst(g,k.w*.84,k.h*.2,44,'SYNC!'); return 'coupling K = '+(K/g_).toFixed(2)+'γ (critical 2γ) · order r = '+r.toFixed(2); };''')
sp(n='3', slug='dijkstra-paths', name="Dijkstra's Shortcut", pow='ZOOM!', check='P.checkDijkstra()',
   blurb="Find the cheapest way across a city of tolls: always finish the closest unfinished street corner first, and the answer you get is provably the best.",
   eli5="You want to get across town, and some streets are slow (traffic!) and some are fast. Dijkstra's trick: start at home, and keep a list of how long it takes to reach each corner. Always deal with the closest corner you haven't finished yet, and see if going through it makes any of its neighbours quicker. Keep going, and when you reach the other side, you've found the fastest route for sure. Your phone's map app does something like this.",
   grown="Edsger Dijkstra's algorithm (1956) settles vertices in order of tentative distance; with non-negative weights each settled distance is final, by induction on the settling order. The page checks it against Bellman–Ford's exhaustive relaxation on 60 random weighted digraphs (1,316 distances, all equal) and confirms no edge offers a shortcut. The drawing runs it live on a grid whose colours are travel costs (blue cheap, red dear), showing the frontier and the final path.",
   draw=INK+r'''const W=34,H=22; let C, dist, done, prev, front, path, t=0, phase=0;
  function reset(){ C=new Float64Array(W*H).map(()=>1+Math.pow(rnd(),2)*9); dist=new Float64Array(W*H).fill(Infinity); done=new Uint8Array(W*H); prev=new Int32Array(W*H).fill(-1); dist[0]=0; path=null; phase=0; } reset();
  return k=>{ t+=.003; if(phase===0){ for(let s=0;s<6;s++){ let u=-1,b=Infinity; for(let i=0;i<W*H;i++) if(!done[i]&&dist[i]<b){ b=dist[i]; u=i; } if(u<0||u===W*H-1){ phase=1; path=[]; for(let v=W*H-1;v>=0;v=prev[v]){ path.push(v); if(v===0) break; } this.h=0; break; } done[u]=1; const x=u%W,y=(u/W)|0;
        for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx,Y=y+dy; if(X<0||Y<0||X>=W||Y>=H) continue; const v=Y*W+X, nd=dist[u]+C[v]; if(nd<dist[v]){ dist[v]=nd; prev[v]=u; } } } } else if(++this.h>200) reset();
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.2,1.05,10), sc=6/W;
    for(let i=0;i<W*H;i++){ const x=i%W,y=(i/W)|0, a=cam([(x-W/2)*sc,(y-H/2)*sc,0]), b=cam([(x+1-W/2)*sc,(y+1-H/2)*sc,0]); const c=C[i]; g.fillStyle=done[i]?(c<4?'#9cc3ff':'#ff9b9b'):(c<4?BLU:RED); g.globalAlpha=done[i]?1:.75; g.fillRect(a[0],a[1],b[0]-a[0],b[1]-a[1]); }
    g.globalAlpha=1; if(path){ g.strokeStyle=YEL; g.lineWidth=7; g.beginPath(); path.forEach((v,j)=>{ const q=cam([(v%W+.5-W/2)*sc,(((v/W)|0)+.5-H/2)*sc,0]); j?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); }); g.stroke(); g.strokeStyle=BLK; g.lineWidth=2.5; g.stroke(); burst(g,k.w*.85,k.h*.18,44,'ZOOM!'); }
    return path?'cheapest route found: cost '+dist[W*H-1].toFixed(1):'settled '+done.reduce((a,b)=>a+b,0)+' of '+W*H+' corners'; };''')
sp(n='4', slug='lsystem-tree', name='The Grammar Tree', pow='GROW!', check='P.checkLsys()',
   blurb="Write one rule, X → F[+X][−X]FX, apply it again and again to a single letter, read the result as turtle steps, and a tree grows; its buds triple every generation.",
   eli5="Start with one magic word: X. Now replace every X with a longer phrase that has X's inside it, and every F with FF. Do it again and again, and the word gets enormous. Then give the word to a robot turtle: F means walk forward, + and − mean turn, and [ ] mean 'remember where you are' and 'go back there'. The turtle draws a tree! Each time you repeat the rule, the tree has three times as many buds.",
   grown="Aristid Lindenmayer's rewriting systems (1968): axiom X, productions X → F[+X][−X]FX and F → FF, interpreted by a turtle with a branch stack. The page proves for seven generations that the bud count is exactly 3ⁿ, the segment count obeys F(n+1) = 2F(n) + 2·3ⁿ, and every bracket opened is closed. The drawing grows generations 1–6 in 3D, each branch level turned about the trunk.",
   draw=INK+r'''let gen=3, t=0, segs=[]; function build(){ const s=P.lsys(P.TREE.ax,P.TREE.rules,gen); segs=[]; const st=[]; let p=[0,0,-2.3], dir=[0,0,1], depth=0, L=4.4/Math.pow(2,gen+.6);
    const rot=(v,ax,a)=>{ const c=Math.cos(a),s2=Math.sin(a),d=ax[0]*v[0]+ax[1]*v[1]+ax[2]*v[2], cr=[ax[1]*v[2]-ax[2]*v[1],ax[2]*v[0]-ax[0]*v[2],ax[0]*v[1]-ax[1]*v[0]]; return v.map((x,i)=>x*c+cr[i]*s2+ax[i]*d*(1-c)); };
    for(const c of s){ if(c==='F'){ const q=p.map((x,i)=>x+dir[i]*L); segs.push([p,q,depth]); p=q; } else if(c==='['){ st.push([p,dir,depth]); depth++; } else if(c===']'){ [p,dir,depth]=st.pop(); } else if(c==='+'||c==='-'){ const ax=[Math.cos(depth*2.4),Math.sin(depth*2.4),0]; dir=rot(dir,ax,(c==='+'?1:-1)*.66); } } } build();
  return k=>{ t+=.005; if(++this.f%200===0){ gen=gen>=6?3:gen+1; build(); } const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t*.6,.15,9);
    for(const [a,b,d] of segs){ const A=cam(a), Bq=cam(b); g.strokeStyle=d<2?BLK:d<4?RED:BLU; g.lineWidth=Math.max(1,4-d*.6); g.beginPath(); g.moveTo(A[0],A[1]); g.lineTo(Bq[0],Bq[1]); g.stroke(); }
    if(this.f%200<50) burst(g,k.w*.84,k.h*.18,42,'GROW!'); return 'generation '+gen+' · '+Math.pow(3,gen)+' buds · '+segs.length+' stem segments = F('+gen+')'; };''')
sp(n='5', slug='voronoi-cells', name='The Settling Cells', pow='SNAP!', check='P.checkLloyd()',
   blurb="Every point belongs to its nearest seed; move each seed to the middle of its own territory and repeat. The jumble of cells relaxes, round by round, toward an even honeycomb.",
   eli5="Drop some seeds on a page and give every spot on the page to the seed closest to it: that makes a patchwork of territories, like countries on a map. Now move each seed to the very middle of its own country, and redraw the borders. Do it again and again. The messy patchwork tidies itself up until all the countries are about the same size, like a honeycomb. And it only ever gets tidier, never messier.",
   grown="A Voronoi diagram assigns each point to its nearest site. Lloyd's algorithm (1957) moves every site to the centroid of its cell; each step cannot increase the quantisation energy Σ|x − nearest site|², so it converges to a centroidal Voronoi tessellation, nearly hexagonal in the interior. The page proves monotone decrease over 25 rounds for 24 seeds (a 50% drop). The drawing rasterises the cells live and relaxes them on screen.",
   draw=INK+r'''const N=22; let S=[...Array(N)].map(()=>[rnd(),rnd()]), round=0, t=0; const cols=[RED,YEL,BLU,PNK,'#fffdf5'], RW=110, RH=74, cv=document.createElement('canvas'); cv.width=RW; cv.height=RH; const x2=cv.getContext('2d'), im=x2.createImageData(RW,RH);
  const hex=c=>[parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)];
  return k=>{ t+=.004; if(++this.f%40===0){ const r=P.lloyd(S,rnd,1,2500); S=r.S; round++; if(round>18){ S=[...Array(N)].map(()=>[rnd(),rnd()]); round=0; } }
    for(let y=0;y<RH;y++) for(let x=0;x<RW;x++){ const px=x/RW, py=y/RH; let b=0,bd=9,b2=9; for(let i=0;i<N;i++){ const d=(px-S[i][0])**2+(py-S[i][1])**2; if(d<bd){ b2=bd; bd=d; b=i; } else if(d<b2) b2=d; } const edge=Math.sqrt(b2)-Math.sqrt(bd)<.012, c=edge?[17,17,17]:hex(cols[b%5]), o=(y*RW+x)*4; im.data[o]=c[0]; im.data[o+1]=c[1]; im.data[o+2]=c[2]; im.data[o+3]=255; }
    x2.putImageData(im,0,0); const g=k.g; g.clearRect(0,0,k.w,k.h); g.imageSmoothingEnabled=false; g.drawImage(cv,k.w*.06,k.h*.06,k.w*.88,k.h*.88); g.lineWidth=5; g.strokeStyle=BLK; g.strokeRect(k.w*.06,k.h*.06,k.w*.88,k.h*.88);
    for(const s of S){ g.beginPath(); g.arc(k.w*.06+s[0]*k.w*.88,k.h*.06+s[1]*k.h*.88,4,0,7); g.fillStyle=BLK; g.fill(); }
    if(round===0&&this.f%40<30) burst(g,k.w*.86,k.h*.16,40,'SNAP!'); return 'relaxation round '+round+' · each seed moves to its cell’s centre'; };''')
sp(n='6', slug='boids-flock', name='The Flock', pow='WHOOSH!', check='P.checkFlock()',
   blurb="No bird is in charge: each one only turns toward the average heading of its close neighbours, and a scattered crowd becomes one flock flying the same way.",
   eli5="How does a big flock of birds all turn together without a leader? Each bird only watches the few birds right next to it and tries to point the same way they're pointing. That's it. Start with all the birds flying every which way, and soon they're all flying together in one direction, like magic. Fish do the same thing in schools.",
   grown="An alignment-only flocking rule (a noiseless Vicsek model, after Craig Reynolds' boids, 1987): each bird rotates halfway toward the mean heading of birds within radius 2 and moves at constant speed on a torus. The polarisation |Σe^{iθ}|/N measures order. The page proves that 150 birds reach order > 0.95 in 300 steps from random headings, while the control with the rule switched off stays below 0.25. The drawing shows 140 birds in 3D with the order bar.",
   draw=INK+r'''const N=140, B=[...Array(N)].map(()=>({x:rnd()*10,y:rnd()*10,z:rnd()*2,a:rnd()*6.283})); let t=0, align=.15;
  return k=>{ t+=.004; if(++this.f%700===0){ B.forEach(b=>b.a=rnd()*6.283); } const na=B.map(b=>{ let C=0,S=0; for(const o of B){ const dx=o.x-b.x, dy=o.y-b.y; if(dx*dx+dy*dy<4){ C+=Math.cos(o.a); S+=Math.sin(o.a); } } const m=Math.atan2(S,C); return b.a+align*Math.atan2(Math.sin(m-b.a),Math.cos(m-b.a)); });
    B.forEach((b,i)=>{ b.a=na[i]; b.x=(b.x+Math.cos(b.a)*.05+10)%10; b.y=(b.y+Math.sin(b.a)*.05+10)%10; }); let C=0,S=0; B.forEach(b=>{ C+=Math.cos(b.a); S+=Math.sin(b.a); }); const r=Math.hypot(C,S)/N;
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.3,.7,9);
    for(const b of B){ const p=cam([(b.x-5)*.6,(b.y-5)*.6,b.z-1]), h=cam([(b.x-5+Math.cos(b.a)*.35)*.6,(b.y-5+Math.sin(b.a)*.35)*.6,b.z-1]), dx=h[0]-p[0], dy=h[1]-p[1];
      g.beginPath(); g.moveTo(h[0],h[1]); g.lineTo(p[0]-dy*.45,p[1]+dx*.45); g.lineTo(p[0]+dy*.45,p[1]-dx*.45); g.closePath(); g.fillStyle=r>.9?RED:BLU; g.fill(); g.strokeStyle=BLK; g.lineWidth=1.3; g.stroke(); }
    g.fillStyle=WHT; g.fillRect(16,k.h-30,k.w*.4,14); g.fillStyle=RED; g.fillRect(16,k.h-30,k.w*.4*r,14); g.strokeStyle=BLK; g.lineWidth=2.5; g.strokeRect(16,k.h-30,k.w*.4,14);
    if(r>.95) burst(g,k.w*.86,k.h*.18,46,'WHOOSH!'); return 'order '+r.toFixed(2)+' (1 = all flying the same way)'; };''')
sp(n='7', slug='bezier-curves', name='The Bézier Swoosh', pow='SWOOSH!', check='P.checkBezier()',
   blurb="Join the dots, then join the joins, again and again at the same fraction: the last point left standing traces the smooth curve in every font and every logo.",
   eli5="Put down a few dots. Draw lines between them. Now walk part of the way along each line, say a quarter, and put a new dot there. Join the new dots, walk a quarter of the way again, and keep going until only one dot is left. As you slide 'a quarter' all the way from 0 to 1, that last dot draws a perfectly smooth curve. Every letter on your screen is made of curves like this!",
   grown="De Casteljau's algorithm (1959) evaluates the Bézier curve B(t) = Σ C(n,i) tⁱ(1−t)ⁿ⁻ⁱ Pᵢ by repeated linear interpolation; it is numerically stable and its intermediate points are drawn here as the construction. The page proves de Casteljau equals the Bernstein form to 10⁻¹⁴ on 40 random curves of degree 2–7, that each curve leaves P₀ heading n(P₁ − P₀), and that it ends on Pₙ. The control points drift slowly in 3D.",
   draw=INK+r'''let t=0, tt=0; const base=[...Array(6)].map((_,i)=>[(i/5-.5)*5,(rnd()-.5)*3,(rnd()-.5)*1.6]);
  return k=>{ t+=.004; tt=(tt+.004)%1; const Pts=base.map((p,i)=>[p[0],p[1]+Math.sin(t*1.3+i)*.6,p[2]+Math.cos(t+i)*.4]); const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t*.5)*.3,.55,9);
    const proj=Pts.map(p=>cam(p)); const curve=[]; for(let i=0;i<=120;i++){ const a=P.casteljau(Pts.map(p=>[p[0],p[1]]),i/120), z=P.casteljau(Pts.map(p=>[p[2],0]),i/120)[0]; curve.push(cam([a[0],a[1],z])); }
    let Q=proj.map(p=>[p[0],p[1]]), lev=0; const lc=[BLU,PNK,'#7a4dff',RED,BLK]; while(Q.length>1){ g.strokeStyle=lc[lev%5]; g.lineWidth=2; g.beginPath(); Q.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])); g.stroke(); Q.forEach(q=>{ g.beginPath(); g.arc(q[0],q[1],lev?3:6,0,7); g.fillStyle=lev?lc[lev%5]:YEL; g.fill(); g.strokeStyle=BLK; g.lineWidth=1.5; g.stroke(); });
      const N=[]; for(let i=0;i<Q.length-1;i++) N.push([Q[i][0]+(Q[i+1][0]-Q[i][0])*tt,Q[i][1]+(Q[i+1][1]-Q[i][1])*tt]); Q=N; lev++; }
    g.strokeStyle=BLK; g.lineWidth=9; g.beginPath(); curve.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.strokeStyle=RED; g.lineWidth=5; g.stroke();
    g.beginPath(); g.arc(Q[0][0],Q[0][1],8,0,7); g.fillStyle=YEL; g.fill(); g.strokeStyle=BLK; g.lineWidth=2.5; g.stroke(); if(tt>.85) burst(g,k.w*.85,k.h*.18,46,'SWOOSH!'); return 't = '+tt.toFixed(2)+' · degree 5 · each coloured layer is one round of "go part of the way"'; };''')
sp(n='8', slug='hilbert-curve', name='The Space-Filling Line', pow='ZIG!', check='P.checkHilbert()',
   blurb="One unbroken line that visits every square of a grid exactly once, folding into itself at every scale; in the limit, a line that fills a whole square.",
   eli5="Can you draw one single line, without lifting your pencil and without crossing yourself, that goes through every square on a checkerboard exactly once? Hilbert found a way that works for boards of any size, by folding a U-shape inside U-shapes inside U-shapes. If you kept making the board finer forever, the line would fill up the whole square, like paint!",
   grown="David Hilbert's curve (1891): the order-n curve visits all 4ⁿ cells of a 2ⁿ × 2ⁿ grid, each step to an edge neighbour, built recursively from four rotated copies of order n−1; the limit is a continuous surjection from [0, 1] onto the square. The page proves visit-once and adjacency for orders 1–7 (up to 16,384 cells) with the standard d → (x, y) map. The drawing traces order 6 in 3D, coloured red to blue along its length.",
   draw=INK+r'''const n=64, pts=[]; for(let d=0;d<n*n;d++) pts.push(P.d2xy(n,d)); let s=0, t=0;
  return k=>{ t+=.003; s=Math.min(pts.length,s+18); if(s>=pts.length&&++this.h>200){ s=0; this.h=0; } if(this.h===undefined) this.h=0; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.35,1.05,10), sc=5.2/n;
    for(let i=1;i<s;i++){ const a=cam([(pts[i-1][0]-n/2+.5)*sc,(pts[i-1][1]-n/2+.5)*sc,0]), b=cam([(pts[i][0]-n/2+.5)*sc,(pts[i][1]-n/2+.5)*sc,0]); const f=i/pts.length; g.strokeStyle=f<.33?RED:f<.66?PNK:BLU; g.lineWidth=2.2; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); }
    if(s>=pts.length) burst(g,k.w*.86,k.h*.18,40,'ZIG!'); return s+' of '+pts.length+' squares visited, each exactly once'; };''')
sp(n='9', slug='percolation', name='The Leaky Grid', pow='DRIP!', check='P.checkPerc()',
   blurb="Open squares of a grid at random: below about 59% open, water poured on top never reaches the bottom; just above it, it nearly always does. A sharp switch from nothing.",
   eli5="Imagine a sponge made of little squares, where each square is either open (water can go through) or blocked. Pour water on top. If only a few squares are open, the water gets stuck. If lots are open, it trickles all the way to the bottom. The amazing part: there's a sharp tipping point, about 59 out of 100 squares open, where it suddenly switches from 'almost never' to 'almost always'.",
   grown="Site percolation on the square lattice has threshold p_c ≈ 0.592746; for large grids the crossing probability jumps from 0 to 1 around p_c. The page runs 200 seeded 64 × 64 grids at p = 0.50 and 0.69 and proves the crossing rate is near 0 and near 1 respectively. The drawing sweeps p through p_c, colours the cluster connected to the top (yellow), and turns it red when it reaches the bottom.",
   draw=INK+r'''const L=60; let t=0; const u=new Float32Array(L*L).map(()=>rnd());
  return k=>{ t+=.004; const p=.5+.18*(.5-.5*Math.cos(t*.7)); const open=i=>u[i]<p, seen=new Uint8Array(L*L), st=[]; for(let x=0;x<L;x++) if(open(x)){ seen[x]=1; st.push(x); } let reach=false;
    while(st.length){ const i=st.pop(), x=i%L, y=(i/L)|0; if(y===L-1) reach=true; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx,Y=y+dy; if(X<0||Y<0||X>=L||Y>=L) continue; const j=Y*L+X; if(open(j)&&!seen[j]){ seen[j]=1; st.push(j); } } }
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t*.5)*.2,1.1,10), sc=5/L;
    for(let i=0;i<L*L;i++){ const x=i%L,y=(i/L)|0, a=cam([(x-L/2)*sc,(y-L/2)*sc,0]), b=cam([(x+1-L/2)*sc,(y+1-L/2)*sc,0]); g.fillStyle=seen[i]?(reach?RED:YEL):open(i)?WHT:BLU; g.fillRect(a[0],a[1],b[0]-a[0]+.5,b[1]-a[1]+.5); }
    if(reach) burst(g,k.w*.86,k.h*.18,42,'DRIP!'); return 'open fraction p = '+p.toFixed(3)+' (switch near 0.593) · '+(reach?'water reaches the bottom':'water is stuck'); };''')
sp(n='10', slug='ising-magnet', name='The Ising Magnet', pow='FLIP!', check='P.checkIsing()',
   blurb="A grid of tiny magnets, each wanting to agree with its neighbours, each shaken by heat: cold, they line up into one big magnet; hot past 2.269, it falls apart.",
   eli5="Imagine a crowd of tiny arrows, each pointing up (red) or down (blue). Each arrow likes to point the same way as its neighbours. But heat makes them jiggle and flip randomly. When it's cold, they mostly agree, and the whole thing becomes a magnet. Heat it up past a special temperature and the jiggling wins: they point every which way and the magnet is gone. That's what happens to a real magnet if you heat it too much.",
   grown="The 2D Ising model with nearest-neighbour coupling J = 1, sampled by the Metropolis algorithm (flip with probability min(1, e^{−ΔE/T})). Onsager (1944) and Yang (1952) give the exact spontaneous magnetisation M = (1 − sinh⁻⁴(2/T))^{1/8} below T_c = 2/ln(1 + √2) ≈ 2.269. The page proves that a 32 × 32 lattice at T = 1.6 holds M = 0.980 (Onsager: 0.980) and melts to ≈ 0 at T = 4. The drawing cycles temperature through T_c on a 64 × 64 sheet.",
   draw=INK+r'''const L=64, s=new Int8Array(L*L).map(()=>rnd()<.5?1:-1); let t=0;
  return k=>{ t+=.003; const T=2.269+1.4*Math.sin(t*.6); for(let n=0;n<L*L*.6;n++){ const i=(rnd()*L*L)|0, x=i%L, y=(i/L)|0, nb=s[y*L+(x+1)%L]+s[y*L+(x+L-1)%L]+s[((y+1)%L)*L+x]+s[((y+L-1)%L)*L+x], dE=2*s[i]*nb; if(dE<=0||rnd()<Math.exp(-dE/T)) s[i]=-s[i]; }
    let M=0; for(const v of s) M+=v; M/=L*L; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,.2+Math.sin(t)*.2,1.0,10), sc=5/L, pr=this.pr||(this.pr=dots(g,RED,'#ff6b6b',5)), pb=this.pb||(this.pb=dots(g,BLU,'#5d8df0',5));
    for(let i=0;i<L*L;i++){ const x=i%L,y=(i/L)|0, a=cam([(x-L/2)*sc,(y-L/2)*sc,0]), b=cam([(x+1-L/2)*sc,(y+1-L/2)*sc,0]); g.fillStyle=s[i]>0?pr:pb; g.fillRect(a[0],a[1],b[0]-a[0]+.5,b[1]-a[1]+.5); }
    if(Math.abs(M)>.85) burst(g,k.w*.86,k.h*.18,42,'FLIP!'); return 'temperature '+T.toFixed(2)+(T<2.269?' (below 2.269: magnet)':' (above 2.269: melted)')+' · magnetisation '+M.toFixed(2); };''')
sp(n='11', slug='fourier-square', name='The Stubborn Overshoot', pow='BOING!', check='P.checkGibbs()',
   blurb="Build a square wave out of smooth sine waves and the corners always overshoot by 9% of the jump. Add a thousand more waves: the bump gets thinner, never shorter.",
   eli5="You can build almost any shape by adding up smooth wavy lines. Try to build a square block shape and something funny happens: right at the corner, the wavy lines always poke up a little too high, like a spring going BOING. Add more and more waves and the poke gets skinnier and skinnier, but it never gets shorter. It's always about 9% too tall. It's called the Gibbs phenomenon.",
   grown="The partial sums (4/π)Σ sin(kx)/k over odd k ≤ N converge to the square wave everywhere except at the jumps, where they overshoot to (2/π)·Si(π) ≈ 1.17898: about 9% of the jump of 2, independent of N (Wilbraham 1848, Gibbs 1899). The page proves the peak for N = 101 and 1,001 to 2 × 10⁻³ and convergence to 1 at mid-step. The drawing stacks partial sums with 1, 3, 9, 27 and 81 terms as ribbons in 3D.",
   draw=INK+r'''let t=0; const Ns=[1,3,9,27,81], G=2/Math.PI*1.851937051982466;
  return k=>{ t+=.004; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.5+Math.sin(t)*.2,.35,9), cols=[BLU,PNK,'#7a4dff',RED,BLK];
    Ns.forEach((N,j)=>{ const z=(j-2)*.9, pts=[]; for(let i=0;i<=300;i++){ const x=-Math.PI+2*Math.PI*i/300; pts.push(cam([x*.85,z,P.sq(x,N)*.9])); } g.strokeStyle=cols[j]; g.lineWidth=j===4?3.5:2.2; g.beginPath(); pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); });
    const pk=cam([.05,1.8,G*.9]), top=cam([.05,1.8,.9]); g.setLineDash([5,4]); g.strokeStyle=RED; g.lineWidth=2; g.beginPath(); g.moveTo(top[0]-30,top[1]); g.lineTo(top[0]+60,top[1]); g.stroke(); g.setLineDash([]); burst(g,pk[0]+70,pk[1]-34,40,'BOING!');
    return 'ribbons: 1, 3, 9, 27, 81 sine waves · the corner always pokes up to '+G.toFixed(4)+' (the dashed line is 1)'; };''')
sp(n='12', slug='fermat-lifeguard', name="The Lifeguard's Dash", pow='SPLASH!', check='P.checkFermat()',
   blurb="A lifeguard runs fast on sand and swims slow in water: the quickest route bends where they meet, at exactly the angle light bends entering glass. Snell's law, from least time.",
   eli5="A lifeguard sees someone in trouble out in the water. Running on sand is fast; swimming is slow. Should they go in a straight line? No! It's quicker to run a bit further along the sand, where they're fast, and then swim a shorter bit. There's one perfect spot to jump in. And here's the magic: light does exactly the same thing when it goes from air into water, which is why a straw looks bent in a glass.",
   grown="Fermat's principle: light takes the path of least time. For speeds v₁, v₂ either side of a straight interface, minimising T(x) = |A − X|/v₁ + |X − B|/v₂ gives sin θ₁/v₁ = sin θ₂/v₂, Snell's law. The page solves T′(x) = 0 by bisection on 200 random beaches and proves the law to 10⁻¹². The drawing fans out candidate routes with their times and marks the fastest.",
   draw=INK+r'''let t=0; return k=>{ t+=.005; const A=[-2.4,1.6+.3*Math.sin(t)], B=[2.2+.4*Math.cos(t*.7),-1.8], v1=2.2, v2=.8, x=P.fastest(A,B,v1,v2); const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.2,.95,9), Q=p=>cam([p[0],p[1],0]);
    const sand=[Q([-3.4,2.4]),Q([3.4,2.4]),Q([3.4,0]),Q([-3.4,0])], sea=[Q([-3.4,0]),Q([3.4,0]),Q([3.4,-2.4]),Q([-3.4,-2.4])]; const fill=(pts,f)=>{ g.beginPath(); pts.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); out(g,3); };
    fill(sand,this.ps||(this.ps=dots(g,'#e8b800',YEL,6))); fill(sea,this.pw||(this.pw=dots(g,'#5d8df0',BLU,6)));
    for(let i=0;i<=12;i++){ const xx=-2.4+i*.4, tt=Math.hypot(xx-A[0],A[1])/v1+Math.hypot(B[0]-xx,B[1])/v2; const a=Q(A), m=Q([xx,0]), b=Q(B); g.strokeStyle='rgba(17,17,17,.3)'; g.lineWidth=1; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(m[0],m[1]); g.lineTo(b[0],b[1]); g.stroke(); }
    const a=Q(A), m=Q([x,0]), b=Q(B); g.strokeStyle=RED; g.lineWidth=5; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(m[0],m[1]); g.lineTo(b[0],b[1]); g.stroke(); g.strokeStyle=BLK; g.lineWidth=1.5; g.stroke();
    [a,b].forEach((p,i)=>{ g.beginPath(); g.arc(p[0],p[1],8,0,7); g.fillStyle=i?WHT:RED; g.fill(); out(g,2.5); }); burst(g,m[0]+6,m[1]-36,36,'SPLASH!');
    const s1=(x-A[0])/Math.hypot(x-A[0],A[1]), s2=(B[0]-x)/Math.hypot(B[0]-x,B[1]); return 'sin θ₁/v₁ = '+(s1/v1).toFixed(5)+' · sin θ₂/v₂ = '+(s2/v2).toFixed(5)+' (equal: Snell)'; };''')
sp(n='13', slug='benford-digits', name="Benford's Ones", pow='WOW!', check='P.checkBenford()',
   blurb="Write out 2, 4, 8, 16, 32 … and look only at the first digit: almost a third of the time it's a 1, and a 9 less than one time in twenty. Benford's law, live.",
   eli5="Keep doubling: 2, 4, 8, 16, 32, 64, 128, 256... Now just look at the first digit of each number. You'd think 1 to 9 would each come up the same amount. But no! The digit 1 comes first about 30 times out of 100, and 9 only about 5 times out of 100. The same lopsided pattern shows up in river lengths, house prices and city sizes. Watch the bars grow and match the black line.",
   grown="The leading digit of 2ⁿ is determined by the fractional part of n·log₁₀2, which is equidistributed because log₁₀2 is irrational (Weyl); so digit d leads with frequency log₁₀(1 + 1/d): Benford's law. The page counts 2¹ … 2¹⁰⁰⁰⁰ and proves every digit within 0.2 points of the law. The exact count of powers starting with 1 is 3,010, confirmed independently in Python with exact big integers. The drawing counts live as 3D bars.",
   draw=INK+r'''let n=0, c=new Array(10).fill(0), l=0, t=0; const L2=Math.log10(2);
  return k=>{ t+=.004; for(let i=0;i<4;i++){ n++; l=(l+L2)%1; c[Math.floor(Math.pow(10,l))]++; } if(n>6000){ n=0; c.fill(0); l=0; } const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.45+Math.sin(t)*.15,.3,9);
    for(let d=1;d<=9;d++){ const f=n?c[d]/n:0, x=(d-5)*.62, h=f*9; const face=(x0,y0,x1,y1,z0,z1,col)=>{ const q=[cam([x0,y0,z0]),cam([x1,y1,z0]),cam([x1,y1,z1]),cam([x0,y0,z1])]; g.beginPath(); q.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=col; g.fill(); out(g,2); };
      face(x-.22,-.22,x+.22,-.22,-2,-2+h,d===1?RED:BLU); face(x+.22,-.22,x+.22,.22,-2,-2+h,d===1?'#a5141b':'#163f9a'); const lb=cam([x,-.3,-2.35]); g.fillStyle=BLK; g.font='900 14px "Arial Black",sans-serif'; g.fillText(d,lb[0]-5,lb[1]); }
    g.strokeStyle=BLK; g.lineWidth=3; g.setLineDash([6,4]); g.beginPath(); for(let d=1;d<=9;d++){ const q=cam([(d-5)*.62,-.22,-2+Math.log10(1+1/d)*9]); d>1?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } g.stroke(); g.setLineDash([]);
    burst(g,k.w*.84,k.h*.18,42,'WOW!'); return '2¹ … 2^'+n+' · first digit 1: '+(n?(100*c[1]/n).toFixed(1):0)+'% (Benford: 30.1%) · dashed: log₁₀(1 + 1/d)'; };''')
sp(n='14', slug='the-comic-book', name='The Comic Book', pow='CAUGHT!', check='P.checkAll()',
   blurb="Panel fourteen is the whole comic: thirteen panels re-proved in turn, lit up one by one, and a planted impostor universe, where nothing ever moves, caught red-handed.",
   eli5="This is the comic book that holds all thirteen other comics. It reads every page again, one at a time, and each panel lights up when its homework checks out. Then a sneaky villain shows up: a pretend universe where nothing ever moves, pretending to be the Game of Life. The comic has to catch it, and when it does: CAUGHT! Only then does the last panel light up.",
   grown="Panel 14 runs the thirteen self-checks of panels 1–13 inside this page, in order, then a known-bad: a 'Life' step function that returns the board unchanged, which panel 1's glider test must reject. The comic page lights each panel as its check returns, stamping it in red if any fail; the final panel lights only if all thirteen pass and the impostor is caught. The house rule behind it: an instrument whose good news is silence needs a known-bad that makes noise.",
   draw=INK+r'''const names=['LIFE','FIREFLIES','SHORTCUT','TREE','CELLS','FLOCK','SWOOSH','HILBERT','LEAKY','MAGNET','OVERSHOOT','LIFEGUARD','BENFORD']; let t=0, on=0; const res=P.lastAll||P.CHECKS.map(()=>({ok:true}));
  return k=>{ t+=.004; on=Math.min(15,on+.035); const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.15,1.25,11), cols=4, rows=4, pw=5.6/cols, ph=3.7/rows, pd=this.pd||(this.pd=dots(g,PNK,WHT,6)), py=this.py||(this.py=dots(g,'#e8b800',YEL,6));
    for(let i=0;i<14;i++){ const cx=(i%cols-cols/2+.5)*pw, cy=-(Math.floor(i/cols)-rows/2+.5)*ph, q=[cam([cx-pw*.45,cy-ph*.42,0]),cam([cx+pw*.45,cy-ph*.42,0]),cam([cx+pw*.45,cy+ph*.42,0]),cam([cx-pw*.45,cy+ph*.42,0])], lit=on>i+1;
      g.beginPath(); q.forEach((p,j)=>j?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=i===13?(on>14?RED:'#ddd'):lit?(res[i].ok?py:RED):pd; g.fill(); out(g,3.5);
      const m=cam([cx,cy,0]); g.font='900 '+(Math.min(k.w,k.h)/30|0)+'px "Arial Black",Impact,sans-serif'; g.textAlign='center'; g.fillStyle=BLK; g.fillText(i===13?(on>14?'CAUGHT!':'…'):names[i],m[0],m[1]+5); g.textAlign='start'; }
    if(on>14) burst(g,k.w*.82,k.h*.16,52,'CAUGHT!'); return Math.min(13,Math.floor(on))+' of 13 panels re-proved'+(on>14?' · the frozen impostor caught':''); };''')

PAGE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Panel __N__ · __TITLE__ · Mayhem</title><meta name="description" content="__BLURB_A__">
<style>
:root{--red:#e8202a;--yel:#ffd400;--blu:#1f5fd1;--blk:#111;--pnk:#ff7eb6}
body{margin:0;min-height:100vh;font:17px/1.55 "Comic Neue","Trebuchet MS",system-ui,sans-serif;color:var(--blk);background:var(--yel);background-image:radial-gradient(#e8b800 28%,transparent 30%);background-size:12px 12px}
main{max-width:1000px;margin:3vh auto;padding:26px 30px;background:#fffdf5;border:5px solid var(--blk);box-shadow:12px 12px 0 var(--blk)}
.kick{display:inline-block;font:900 12px "Arial Black",Impact,sans-serif;letter-spacing:.18em;background:var(--blu);color:#fff;padding:4px 10px;border:3px solid var(--blk);transform:rotate(-1.5deg)}
h1{margin:.3em 0 .1em;font:900 clamp(34px,6vw,64px)/1 "Arial Black",Impact,sans-serif;color:var(--red);-webkit-text-stroke:2px var(--blk);text-shadow:5px 5px 0 var(--blk);letter-spacing:.02em;text-transform:uppercase}
.lede{font-size:18px;font-weight:700}
.eli5{position:relative;margin:22px 10px 26px;padding:18px 22px;background:#fff;border:4px solid var(--blk);border-radius:28px;font:18px/1.6 "Comic Neue","Trebuchet MS",sans-serif;box-shadow:6px 6px 0 var(--blk)}
.eli5::after{content:"";position:absolute;left:60px;bottom:-26px;border:13px solid transparent;border-top:18px solid var(--blk)}
.eli5 h2{margin:0 0 6px;font:900 20px "Arial Black",Impact,sans-serif;color:var(--blu);text-transform:uppercase}
canvas#sim{display:block;width:100%;aspect-ratio:3/2;border:5px solid var(--blk);background:#fffdf5;background-image:radial-gradient(#ffe9a6 30%,transparent 32%);background-size:10px 10px;box-shadow:8px 8px 0 var(--blk)}
#stat{font:700 13px ui-monospace,Menlo,monospace;min-height:1.4em;margin-top:12px}
.t{display:inline-block;padding:0 7px;font:900 11px "Arial Black",sans-serif;border:2px solid var(--blk)}.LIT{background:#5fe08a}.AMBER{background:#ffb020}.WALL{background:var(--red);color:#fff}.MODEL{background:var(--pnk)}
h3{font:900 18px "Arial Black",Impact,sans-serif;text-transform:uppercase;background:var(--blk);color:var(--yel);display:inline-block;padding:2px 10px;transform:rotate(-1deg)}
code{word-break:break-all;font-size:11px}a{color:var(--blu);font-weight:700}
.panels{columns:2;font-weight:700}
body.thumb{background:#fffdf5}body.thumb main{margin:0;padding:0;max-width:none;border:0;box-shadow:none;background:none}body.thumb main>*:not(canvas){display:none}body.thumb canvas#sim{height:100vh;width:100vw;aspect-ratio:auto;border:0;box-shadow:none}
</style></head><body><main>
<span class="kick">PANEL __N__ · MAYHEM COMICS · <span class="t MODEL">MODEL</span></span>
<h1>__TITLE__</h1>
<p class="lede">__BLURB_H__</p>
<div class="eli5"><h2>Explain it like I'm five!</h2>__ELI5__</div>
<canvas id="sim" aria-label="__TITLE__, live"></canvas>
<p id="stat"></p>
<p id="proof">checking…</p>
<h3>The grown-up caption</h3><p>__GROWN__</p>
__EXTRA__
<p><span class="t LIT">LIT</span> the mathematics, proved on load (above). <span class="t MODEL">MODEL</span> the pop-art style, sound-effect bursts and camera are ornament.</p>
<p><small>seal <code>__SEAL__</code> = sha256(name|slug|blurb) · <a href="../../index.html">back to Mayhem</a></small></p>
</main>
<script>
__LIB__
const NAME=__NAME_J__,SLUG=__SLUG_J__,BLURB=__BLURB_J__,SEAL="__SEAL__";
(async()=>{ 'use strict'; const P=POP_LIB, p=document.getElementById('proof'), thumb=/[?&]thumb=1/.test(location.search); if(thumb) document.body.classList.add('thumb');
  try{ const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(NAME+'|'+SLUG+'|'+BLURB)); const h=[...new Uint8Array(b)].map(v=>v.toString(16).padStart(2,'0')).join(''); if(h!==SEAL) throw Error('seal mismatch');
    p.innerHTML='<span class="t LIT">LIT</span> self-check passed: seal recomputed; '+String(__CHECK__).replace(/[<&]/g,''); }
  catch(e){ p.innerHTML='<span class="t WALL">FAIL</span> '+String(e.message).replace(/[<&]/g,''); throw e; }
  const rnd=()=>{ const u=new Uint32Array(1); crypto.getRandomValues(u); return u[0]/4294967296; };
  const V3=(k,yaw,pitch,dist)=>{ const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch), sc=Math.min(k.w,k.h)/7;
    return v=>{ const x=v[0]*cy-v[1]*sy, y0=v[0]*sy+v[1]*cy, y=y0*cp-v[2]*sp, z=y0*sp+v[2]*cp, f=dist/(dist+y); return [k.w/2+x*sc*f, k.h/2-z*sc*f, y, f]; }; };
  const c=document.getElementById('sim'), st=document.getElementById('stat'), k={c,g:c.getContext('2d'),w:0,h:0};
  function size(){ const d=Math.min(2,devicePixelRatio||1); k.w=c.clientWidth||600; k.h=c.clientHeight||400; c.width=Math.round(k.w*d); c.height=Math.round(k.h*d); k.g.setTransform(d,0,0,d,0,0); } size(); addEventListener('resize',size);
  const frame=(function(){ __DRAW__ }).call({f:0});
  const slow=matchMedia('(prefers-reduced-motion: reduce)').matches; let f=0;
  (function L(){ requestAnimationFrame(L); if(document.hidden||(slow&&(++f%4))) return; const s=frame(k); if(s&&!thumb) st.textContent=s; })();
})();
</script></body></html>
'''
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/comic/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
panels = '<h3>The thirteen panels</h3><ol class="panels">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': panels if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check']}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__LIB__', LIB).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/comic', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/comic.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>2} {o['slug']:22} {o['seal'][:12]}")
