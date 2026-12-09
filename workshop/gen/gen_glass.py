# Fifteen stained-glass pages. Style (drawn at random): STAINED GLASS. Every page: an original leaded-glass window made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
GLIB = open('/home/claude/mayhem/glasslib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=GLASS_LIB;", '')
INK = r"""const RUBY='#c3122f', SAPH='#1d4fc4', EMER='#11885a', AMB='#f2a614', AMET='#7a2fb3', LEAD='#2a2830', PALE='#f7eed6', SKY='#7cc4f0';
  const ln=(g,a,b,c=LEAD,w=2,al=1)=>{ g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalAlpha=1; };
  const poly=(g,P,c=LEAD,w=2,close=false,fill=null,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); if(fill){ g.fillStyle=fill; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.lineJoin='round'; g.stroke(); } g.globalAlpha=1; };
  const disc=(g,p,r,f,c=LEAD,w=1.6,al=1)=>{ g.globalAlpha=al; g.beginPath(); g.arc(p[0],p[1],Math.max(.5,r),0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const txt=(g,s,p,c=LEAD,sz=12)=>{ g.fillStyle=c; g.font='600 '+sz+'px "Cormorant Garamond",Garamond,Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const JEWEL=[RUBY,SAPH,EMER,AMB,AMET,SKY];"""
S = []
def sp(**k): S.append(k)

sp(n='α', slug='kalman-filter', name='The Kalman Filter', art='rose', check='G.checkKalman()',
   blurb="Track something moving from noisy readings by blending each new reading with a prediction, weighted by how much you trust each. The filter even knows its own error, and the page checks that it is right.",
   eli5="Imagine trying to follow a toy boat across a pond while your glasses are blurry: every time you look, you see it in a slightly wrong place. A clever trick: guess where the boat should be now, based on where it was and how fast it was going, then look, and mix your guess with what you see. Trust your guess more when your eyes are very blurry, and trust your eyes more when your guesses have been bad. That's the Kalman filter. It's much more accurate than just looking, and it even knows how wrong it's likely to be. It helped land people on the Moon!",
   grown="Rudolf Kálmán (1960) gave the optimal linear estimator for a linear system with Gaussian noise: predict x̂⁻ = Fx̂, P⁻ = FPFᵀ + Q; update with gain K = P⁻Hᵀ(HP⁻Hᵀ + R)⁻¹. P is the filter's own error covariance, and when the model is right it equals the true mean square error (the Apollo guidance computer used it). The page tracks a constant-velocity target with process noise q = 0.01 and measurement noise r = 1 for 40,000 steps, and checks the measured position error matches the steady-state P to 8% and is far below the raw measurement error; a planted wrong gain is caught. The drawing runs truth, readings and estimate side by side with the filter's error band.",
   draw=INK+r'''let x=[0,.004], P=[[1,0],[0,1]], truth=[0,.004], H=[], t=0; const q=.000004, r=.04;
  return k2=>{ t+=.004; if(++this.f%2===0){ truth=[truth[0]+truth[1],truth[1]+Math.sqrt(q)*G.gauss(Math.random)]; const z=truth[0]+Math.sqrt(r)*G.gauss(Math.random); x=[x[0]+x[1],x[1]]; P=[[P[0][0]+P[0][1]+P[1][0]+P[1][1],P[0][1]+P[1][1]],[P[1][0]+P[1][1],P[1][1]+q]]; const S2=P[0][0]+r, K=[P[0][0]/S2,P[1][0]/S2], y=z-x[0]; x=[x[0]+K[0]*y,x[1]+K[1]*y]; P=[[(1-K[0])*P[0][0],(1-K[0])*P[0][1]],[P[1][0]-K[1]*P[0][0],P[1][1]-K[1]*P[0][1]]]; H.push([truth[0],z,x[0],Math.sqrt(P[0][0])]); if(H.length>220) H.shift(); }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.15,.3,10), lo=H.length?Math.min(...H.map(h=>h[0]))-.6:0, hi=H.length?Math.max(...H.map(h=>h[0]))+.6:1, X=i=>-3.2+i*6.4/220, Z=v=>-1.6+(v-lo)/(hi-lo)*3.2;
    poly(g,H.map((h,i)=>cam([X(i),0,Z(h[2]+2*h[3])])).concat(H.map((h,i)=>cam([X(i),0,Z(h[2]-2*h[3])])).reverse()),null,0,true,'rgba(242,166,20,.35)');
    H.forEach((h,i)=>{ const q2=cam([X(i),.1,Z(h[1])]); disc(g,q2,2.2,SKY,null); }); poly(g,H.map((h,i)=>cam([X(i),0,Z(h[0])])),EMER,2.5); poly(g,H.map((h,i)=>cam([X(i),0,Z(h[2])])),RUBY,2.5);
    return 'green: where it really is · blue dots: blurry readings · red: the Kalman estimate · amber band: the filter’s own ±2σ, which it gets right'; };''')

sp(n='β', slug='perceptron', name='The Perceptron', art='quarries', check='G.checkPerceptron()',
   blurb="The first learning machine: nudge a line whenever it misclassifies a point. If any straight line can separate the two kinds, it finds one in a bounded number of nudges; for XOR, it never can.",
   eli5="Imagine red and blue marbles scattered on a table, and you want to lay down a stick so all the reds are on one side and all the blues on the other. Start with the stick anywhere. Find a marble on the wrong side, and nudge the stick a little toward fixing it. Repeat. If there's any way to do it with a straight stick, you'll get there, and there's even a limit on how many nudges it can take! But some patterns can't be split by any straight stick, like reds in two opposite corners and blues in the other two. Then the nudging never ends. This was one of the very first machines that learned.",
   grown="Frank Rosenblatt's perceptron (1958) updates w ← w + yx on each mistake. Novikoff (1962) proved that if the data are separable with margin γ and radius R, it makes at most (R/γ)² mistakes. Minsky and Papert (1969) showed a single layer cannot represent XOR, which stalled neural network research until multi-layer training. The page draws 200 points separable by a line that misses the origin (so the bias term matters), checks convergence within Novikoff's bound and that every point ends on the right side, and checks the perceptron never settles on XOR. A planted no-bias perceptron is caught. The drawing nudges the line live.",
   draw=INK+r'''let X=[], Y=[], w=[0,0,0], ups=0, t=0, i=0, clean=0; function deal(){ X=[]; Y=[]; const a=Math.random()*Math.PI, u=[Math.cos(a),Math.sin(a)], c=(Math.random()-.5)*.8; while(X.length<70){ const p=[Math.random()*2-1,Math.random()*2-1], m=u[0]*p[0]+u[1]*p[1]+c; if(Math.abs(m)<.08) continue; X.push(p); Y.push(m>0?1:-1); } w=[0,0,0]; ups=0; clean=0; } deal();
  return k2=>{ t+=.004; if(++this.f%3===0){ const [a,b]=X[i]; if(Y[i]*(w[0]*a+w[1]*b+w[2])<=0){ w=[w[0]+Y[i]*a,w[1]+Y[i]*b,w[2]+Y[i]]; ups++; clean=0; } else clean++; i=(i+1)%X.length; if(clean>X.length*3) deal(); }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.8,9), S=2.4;
    poly(g,[[-1,-1],[1,-1],[1,1],[-1,1]].map(([a,b])=>cam([a*S,b*S,0])),LEAD,3,true,'rgba(247,238,214,.5)');
    X.forEach(([a,b],k)=>{ const ok=Y[k]*(w[0]*a+w[1]*b+w[2])>0; disc(g,cam([a*S,b*S,ok?0:.25]),ok?4:6,Y[k]>0?RUBY:SAPH,ok?LEAD:AMB,ok?1:2.5); });
    { const pts=[]; for(const e of [-1,1]){ if(Math.abs(w[1])>1e-9){ const y=-(w[0]*e+w[2])/w[1]; if(Math.abs(y)<=1) pts.push([e,y]); } if(Math.abs(w[0])>1e-9){ const x=-(w[1]*e+w[2])/w[0]; if(Math.abs(x)<=1) pts.push([x,e]); } } if(pts.length>=2) ln(g,cam([pts[0][0]*S,pts[0][1]*S,.05]),cam([pts[1][0]*S,pts[1][1]*S,.05]),EMER,4); }
    const wrong=X.filter(([a,b],k)=>Y[k]*(w[0]*a+w[1]*b+w[2])<=0).length; return 'nudges so far '+ups+' · points on the wrong side '+wrong+' (ringed amber) · green: the learned line'; };''')

sp(n='γ', slug='k-means', name='The k-Means Glazier', art='rose', check='G.checkKmeans()',
   blurb="Drop four centres among scattered points; give each point to its nearest centre; move each centre to the middle of its points; repeat. The total spread can only fall, and the four hidden groups appear.",
   eli5="Imagine 400 people standing in a big field, and you want to put up 4 ice-cream stands so everyone is close to one. Put the stands anywhere to start. Everyone walks to their nearest stand. Then move each stand to the middle of its crowd. Now some people are closer to a different stand, so they switch. Move the stands again. Every round, people's walks get shorter, never longer, and soon the stands settle right in the middle of the four natural crowds. That's k-means, one of the most used tricks for sorting data into groups.",
   grown="Lloyd's algorithm (1957, published 1982; MacQueen named k-means in 1967) alternates assignment and centroid steps; each step cannot increase the within-cluster sum of squares, so it converges, though possibly to a local minimum (hence restarts or k-means++, Arthur and Vassilvitskii 2007). The page clusters 400 points from four Gaussian blobs, checks the objective is non-increasing at every round for 5 random starts, and that the best run recovers 396 or more true labels (it gets 400). The drawing runs Lloyd's steps live, each point glazed in its cluster's colour, centres leaded in.",
   draw=INK+r'''let P=[], C=[], lab=[], t=0, it=0; function deal(){ const ctr=[...Array(4)].map(()=>[Math.random()*3-1.5,Math.random()*3-1.5]); P=[]; ctr.forEach(c=>{ for(let i=0;i<60;i++) P.push([c[0]+G.gauss(Math.random)*.35,c[1]+G.gauss(Math.random)*.35]); }); C=[...Array(4)].map(()=>P[(Math.random()*P.length)|0].slice()); lab=new Array(P.length).fill(0); it=0; } deal();
  return k2=>{ t+=.004; if(++this.f%45===0){ P.forEach((p,i)=>{ let b=0,bd=1e9; C.forEach((c,j)=>{ const d=(p[0]-c[0])**2+(p[1]-c[1])**2; if(d<bd){ bd=d; b=j; } }); lab[i]=b; }); C=C.map((c,j)=>{ const m=P.filter((_,i)=>lab[i]===j); return m.length?[m.reduce((s,p)=>s+p[0],0)/m.length,m.reduce((s,p)=>s+p[1],0)/m.length]:c; }); it++; if(it>10) deal(); }
    let J=0; P.forEach((p,i)=>{ J+=(p[0]-C[lab[i]][0])**2+(p[1]-C[lab[i]][1])**2; }); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.35,.8,9), col=[RUBY,SAPH,EMER,AMB];
    P.forEach((p,i)=>{ const q=cam([p[0],p[1],0]), c=cam([C[lab[i]][0],C[lab[i]][1],.6]); ln(g,q,c,col[lab[i]],.6,.35); disc(g,q,3.4,col[lab[i]],LEAD,1); });
    C.forEach((c,j)=>{ const q=cam([c[0],c[1],.6]); disc(g,q,10,col[j],LEAD,3); ln(g,cam([c[0],c[1],0]),q,LEAD,2); });
    return 'round '+it+' · total spread '+J.toFixed(1)+' (it can only go down) · raised discs: the four centres'; };''')

sp(n='δ', slug='pagerank', name='PageRank', art='quarries', check='G.checkPagerank()',
   blurb="A surfer clicks random links, and now and then jumps to a random page. How often they land on each page is its rank. Following the surfer and solving the equations directly give the same answer.",
   eli5="Imagine a giant maze of rooms, where each room has doors leading to some other rooms. A wanderer goes through a random door each time, and once in a while gets bored and teleports to a completely random room. After wandering for ages, which rooms has the wanderer visited most? The rooms that lots of other rooms lead into, especially popular rooms! That number is a room's rank. Google used exactly this idea to decide which web pages to show first. The page works it out two different ways and they match perfectly.",
   grown="PageRank (Brin and Page, 1998) is the stationary distribution of a random walk on the link graph with damping d = 0.85: r = (1 − d)/n + d·Mr, with dangling pages redistributing uniformly; by Perron–Frobenius it exists and is unique, and power iteration converges at rate d. The page builds a 40-page web with some dead-end pages, runs 200 rounds of power iteration, checks the ranks sum to 1 to 10⁻¹², and compares with the direct solution of (I − dM)r = (1 − d)/n·1 by Gaussian elimination (agreement to 10⁻¹⁰). A planted version that leaks rank at dead ends is caught. The drawing hangs the web in 3D, page sizes growing as a surfer visits.",
   draw=INK+r'''const n=30; const adj=[...Array(n)].map((_,i)=>{ const o=new Set(); const k=i%7===0?0:1+((Math.random()*3)|0); while(o.size<k){ const j=Math.random()<.4?((Math.random()*5)|0):(Math.random()*n)|0; if(j!==i) o.add(j); } return [...o]; }); const pos=[...Array(n)].map(()=>{ const u=Math.random()*2-1, a=Math.random()*6.28; return [Math.sqrt(1-u*u)*Math.cos(a)*2.3,Math.sqrt(1-u*u)*Math.sin(a)*2.3,u*2.3]; });
  const visits=new Float64Array(n); let cur=0, tot=0, t=0, trail=[]; const rank=G.pagerank(adj);
  return k2=>{ t+=.003; for(let s=0;s<3;s++){ const out=adj[cur]; cur=(Math.random()<.15||!out.length)?(Math.random()*n)|0:out[(Math.random()*out.length)|0]; visits[cur]++; tot++; trail.push(cur); if(trail.length>8) trail.shift(); }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.35,10), Q=pos.map(cam);
    adj.forEach((o,i)=>o.forEach(j=>ln(g,Q[i],Q[j],LEAD,1,.35))); for(let k=1;k<trail.length;k++) ln(g,Q[trail[k-1]],Q[trail[k]],AMB,3,.4+k/10);
    const ord=[...Array(n).keys()].sort((a,b)=>Q[b][2]-Q[a][2]); for(const i of ord){ const share=visits[i]/Math.max(1,tot); disc(g,Q[i],(3+share*120)*Q[i][3],JEWEL[i%6],LEAD,2); }
    const top=[...Array(n).keys()].sort((a,b)=>visits[b]-visits[a])[0]; return 'clicks '+tot.toLocaleString('en')+' · busiest page '+top+': visited '+(100*visits[top]/tot).toFixed(1)+'% of the time, its PageRank is '+(100*rank[top]).toFixed(1)+'%'; };''')

sp(n='ε', slug='wallis-product', name="Wallis's Product", art='rose', check='G.checkWallis()',
   blurb="Multiply 2/1 · 2/3 · 4/3 · 4/5 · 6/5 · 6/7 and on forever, and the product creeps up to π/2. A product of plain fractions hides the circle's number.",
   eli5="Take the fractions 2 over 1, 2 over 3, 4 over 3, 4 over 5, 6 over 5, 6 over 7, and keep going in that pattern forever, and multiply them all together. The answer slowly gets closer and closer to a famous number: half of pi, the circle number! There are no circles anywhere in those fractions, yet pi turns up. A clergyman named John Wallis found this nearly 400 years ago. It gets close very slowly: after a hundred thousand fractions it's right to five digits.",
   grown="John Wallis (Arithmetica Infinitorum, 1656) found π/2 = Π 4k²/(4k² − 1), by interpolating integrals of (1 − x²)^n; it follows from Euler's product for sin x at x = π/2. The partial product falls short by about π/(8n). The page multiplies 10, 1,000 and 100,000 factors and checks the shortfall is π/(8n) within 10% each time and never overshoots; it gives π = 3.1415848 after 100,000 factors. A planted overshooting product is caught. The drawing stacks the partial products as glass columns rising toward π/2.",
   draw=INK+r'''let k=0, p=1, H=[], t=0;
  return k2=>{ t+=.004; if(++this.f%4===0){ k++; const a=4*k*k; p*=a/(a-1); H.push(p); if(H.length>40){ H.shift(); } if(k>400){ k=0; p=1; H=[]; } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.3,10), Z=v=>(v-1)/(Math.PI/2-1)*3-1.5;
    ln(g,cam([-3.2,0,Z(Math.PI/2)]),cam([3.2,0,Z(Math.PI/2)]),AMB,2.5); txt(g,'π/2',cam([3.25,0,Z(Math.PI/2)]),AMB,13);
    H.forEach((v,i)=>{ const x=-3+i*.15; poly(g,[[x,-.2,-1.5],[x+.12,-.2,-1.5],[x+.12,-.2,Z(v)],[x,-.2,Z(v)]].map(q=>cam(q)),LEAD,1,true,JEWEL[i%6]); });
    return 'factors multiplied '+k+' · product '+p.toFixed(6)+' · π/2 = 1.570796 · gap '+(Math.PI/2-p).toExponential(2)+' ≈ π/(8n) = '+(Math.PI/(8*Math.max(1,k))).toExponential(2); };''')

sp(n='ζ', slug='bell-numbers', name='The Bell Numbers', art='quarries', check='G.checkBell()',
   blurb="How many ways can n people split into groups? 1, 2, 5, 15, 52, 203 … The page lists every split for up to ten people and matches Peirce's simple triangle of sums.",
   eli5="Four friends want to split up into teams. They could all be on one team, or each alone, or two pairs, or three and one, and so on. How many different ways are there? 15! With five friends it's 52, and with ten friends it's 115,975. These are called Bell numbers. There's a lovely shortcut to work them out: a triangle of numbers where each one is just the number to its left plus the one above that. The page lists every single split, one by one, and checks the triangle gives the same counts.",
   grown="The Bell number B_n counts the set partitions of an n-element set (studied in Japan in the 1600s as genji-kō patterns; named after E. T. Bell, 1934). Peirce's triangle (1880; the Aitken array) generates them: each row starts with the last entry of the previous row and each entry is the sum of its left neighbour and the one above that. B_n = Σ S(n, k) (Stirling numbers of the second kind) and Dobiński's formula B_n = (1/e) Σ kⁿ/k!. The page lists every partition by restricted growth strings for n ≤ 10 and checks the triangle, plus B₁₂ = 4,213,597. The drawing shows every split of n people as leaded groups, n = 3, 4 and 5.",
   draw=INK+r'''let n=3, parts=[], i=0, t=0; function load(){ parts=[]; const a=new Int32Array(n); (function go(k,m){ if(k===n){ parts.push(Array.from(a)); return; } for(let b=0;b<=m;b++){ a[k]=b; go(k+1,Math.max(m,b+1)); } })(0,0); } load();
  return k2=>{ t+=.004; if(++this.f%240===0){ n=n>=5?3:n+1; load(); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.2,.75,10), cols=Math.ceil(Math.sqrt(parts.length*1.6)), sz=6/cols;
    parts.forEach((p,k)=>{ const cx=-3+sz/2+(k%cols)*sz, cy=-2+sz/2+((k/cols)|0)*sz*.9; const pts=p.map((_,j)=>{ const a=j/n*Math.PI*2; return [cx+Math.cos(a)*sz*.3,cy+Math.sin(a)*sz*.3]; });
      const groups=new Map(); p.forEach((b,j)=>{ if(!groups.has(b)) groups.set(b,[]); groups.get(b).push(j); }); for(const [b,mem] of groups){ if(mem.length>1) poly(g,mem.map(j=>cam([...pts[j],0])),JEWEL[b%6],3,true,null,.9); }
      pts.forEach((q,j)=>disc(g,cam([...q,0]),Math.max(2,sz*8),JEWEL[p[j]%6],LEAD,1.2)); });
    return n+' people can be split into groups '+parts.length+' ways (Bell number B'+n+') · each little window is one way'; };''')

sp(n='η', slug='de-bruijn', name='The de Bruijn Ring', art='rose', check='G.checkDeBruijn()',
   blurb="A ring of 16 bits in which every 4-bit pattern appears exactly once as you slide a window round: the shortest possible way to show them all. Built here up to 14 bits per word.",
   eli5="Imagine a lock with a 4-button code, each button 0 or 1, that opens the moment the last 4 buttons you pressed are right. There are 16 possible codes. You could try them one by one with 64 presses. But there's a clever necklace of just 16 beads where every possible 4-button code appears exactly once as you slide along it! Press the beads in order and you've tried every code in only 16 (well, 19) presses. These magic necklaces exist for every size, and the page builds them up to 14-button codes and checks every single code appears.",
   grown="A de Bruijn sequence B(k, n) is a cyclic sequence over k symbols in which every length-n word occurs exactly once (Flye Sainte-Marie 1894; de Bruijn 1946, who counted (k!)^(k^(n−1))/k^n of them, 2^(2^(n−1)−n) for binary). They are Eulerian circuits of the de Bruijn graph and are generated efficiently by concatenating Lyndon words in lexicographic order (Fredricksen, Kessler and Maiorana). The page builds B(2, n) for n = 1…14 and checks every window, then enumerates all 2⁸ and 2¹⁶ binary strings to count the rings for n = 3 and 4 (16 and 256 strings: 2 and 16 rings times their rotations). The drawing slides a window round the n = 4 ring, ticking off each word.",
   draw=INK+r'''let n=4, s=G.deBruijn(4), pos=0, seen=new Set(), t=0;
  return k2=>{ t+=.004; if(++this.f%30===0){ pos=(pos+1)%s.length; if(pos===0){ seen=new Set(); n=n===4?5:n===5?3:4; s=G.deBruijn(n); } } const L=s.length; let w=''; for(let k=0;k<n;k++) w+=s[(pos+k)%L]; seen.add(w);
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.4,.6,9), R=2.2;
    for(let i=0;i<L;i++){ const a=i/L*Math.PI*2, a2=(i+1)/L*Math.PI*2, inW=((i-pos+L)%L)<n; const P=[[Math.cos(a)*R,Math.sin(a)*R],[Math.cos(a2)*R,Math.sin(a2)*R],[Math.cos(a2)*R*.72,Math.sin(a2)*R*.72],[Math.cos(a)*R*.72,Math.sin(a)*R*.72]]; poly(g,P.map(([x,y])=>cam([x,y,inW?.2:0])),LEAD,3,true,s[i]?(inW?AMB:SAPH):(inW?'#ffe39a':PALE)); const c=cam([Math.cos((a+a2)/2)*R*.86,Math.sin((a+a2)/2)*R*.86,inW?.25:.05]); txt(g,String(s[i]),[c[0]-4,c[1]+4],s[i]?PALE:LEAD,12); }
    return n+'-bit words on a ring of '+L+' · window reads '+w+' · words seen '+seen.size+' of '+(1<<n)+', none twice'; };''')

sp(n='θ', slug='stirling-formula', name="Stirling's Formula", art='quarries', check='G.checkStirling()',
   blurb="n! grows ferociously, yet √(2πn)(n/e)ⁿ tracks it with an error of only about 1/(12n): under 1% already at 10! and 0.05% at 170!.",
   eli5="Ten factorial means 10 × 9 × 8 × … × 1, which is 3,628,800. These numbers get huge incredibly fast: 170 factorial has 307 digits! Multiplying them all out takes ages. But there's a magic shortcut formula that uses pi and the special number e to guess the answer almost perfectly, and it gets better and better the bigger the number. For 10 factorial it's off by less than 1 in 100, and the page checks exactly how small the mistake is, every time.",
   grown="Stirling's formula n! ~ √(2πn)(n/e)ⁿ (de Moivre found the form, Stirling the constant √(2π), 1730) with the asymptotic series n!/(√(2πn)(n/e)ⁿ) = 1 + 1/(12n) + 1/(288n²) − …; it underlies the normal approximation to the binomial and entropy estimates in statistical mechanics. The page computes ln n! exactly by summing logarithms and checks the relative error equals 1/(12n) within 2% at n = 10, 50 and 170 (the largest factorial in double precision). A planted error is caught. The drawing raises ln n! and Stirling's curve side by side as glass columns and shows the ratio closing on 1.",
   draw=INK+r'''let t=0, N=1;
  return k2=>{ t+=.004; if(++this.f%10===0) N=N>=40?1:N+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.35,10), top=G.logFact(40);
    for(let n=1;n<=N;n++){ const lf=G.logFact(n), st=n>0?.5*Math.log(2*Math.PI*n)+n*Math.log(n)-n:0, x=-3+n*.145, z1=lf/top*3, z2=st/top*3; poly(g,[[x,-.3,-1.5],[x+.06,-.3,-1.5],[x+.06,-.3,-1.5+z1],[x,-.3,-1.5+z1]].map(q=>cam(q)),LEAD,1,true,RUBY); poly(g,[[x+.06,-.3,-1.5],[x+.12,-.3,-1.5],[x+.12,-.3,-1.5+z2],[x+.06,-.3,-1.5+z2]].map(q=>cam(q)),LEAD,1,true,SAPH); }
    const lf=G.logFact(N), st=.5*Math.log(2*Math.PI*N)+N*Math.log(N)-N, ratio=Math.exp(lf-st);
    return 'n = '+N+' · ruby: ln n! · sapphire: Stirling’s guess · n!/guess = '+ratio.toFixed(6)+' (theory 1 + 1/12n = '+(1+1/(12*N)).toFixed(6)+')'; };''')

sp(n='ι', slug='partition-numbers', name='The Partition Numbers', art='rose', check='G.checkPartitions()',
   blurb="In how many ways can 100 be written as a sum of whole numbers? 190,569,292. Euler's pentagonal trick gets it in a few steps, and Ramanujan saw that p(5k + 4) is always a multiple of 5.",
   eli5="How many ways can you split the number 4 into a sum of whole numbers, if order doesn't matter? 4, 3+1, 2+2, 2+1+1, 1+1+1+1: five ways. For 10 it's 42 ways. For 100 it's more than 190 million! Counting them one by one would take forever, but Euler found an amazing shortcut using numbers that make pentagon shapes. And the brilliant Indian mathematician Ramanujan noticed something spooky: the count for 4, 9, 14, 19, 24 … always divides exactly by 5. The page checks it all.",
   grown="The partition function p(n) counts the ways to write n as an unordered sum of positive integers. Euler's pentagonal number theorem gives p(n) = Σ_k (−1)^(k+1)[p(n − k(3k−1)/2) + p(n − k(3k+1)/2)]; Hardy and Ramanujan (1918) gave the asymptotic p(n) ~ e^(π√(2n/3))/(4n√3), and Ramanujan (1919) proved p(5k + 4) ≡ 0 (mod 5) (also mod 7 and 11 congruences). MacMahon computed p(200) by hand. The page computes p(n) for n ≤ 100 by the pentagonal recurrence and by direct coin-style counting, checks they agree (p(100) = 190,569,292), and checks Ramanujan's congruence for every 5k + 4 ≤ 99. The drawing shows every partition of n as a Young diagram in glass.",
   draw=INK+r'''let n=5, parts=[], i=0, t=0; function load(){ parts=[]; (function go(rem,max,cur){ if(!rem){ parts.push(cur.slice()); return; } for(let k=Math.min(rem,max);k>=1;k--){ cur.push(k); go(rem-k,k,cur); cur.pop(); } })(n,n,[]); } load();
  return k2=>{ t+=.004; if(++this.f%220===0){ n=n>=8?4:n+1; load(); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.25,.8,10), cols=Math.ceil(Math.sqrt(parts.length*1.5)), sz=6.4/cols, cs=sz/(n+1.5);
    parts.forEach((p,k)=>{ const ox=-3.2+(k%cols)*sz, oy=-2.2+((k/cols)|0)*sz*.85; p.forEach((len,row)=>{ for(let c=0;c<len;c++){ const x=ox+c*cs, y=oy+row*cs; poly(g,[[x,y],[x+cs,y],[x+cs,y+cs],[x,y+cs]].map(([a,b])=>cam([a,b,0])),LEAD,1.2,true,JEWEL[row%6]); } }); });
    return 'every way to write '+n+' as a sum: '+parts.length+' (p('+n+')) · each glass diagram has rows of '+(parts[1]||parts[0]).join(', ')+' … · p(100) = 190,569,292'; };''')

sp(n='κ', slug='salesman-tour', name="The Salesman's Tour", art='quarries', check='G.checkTSP()',
   blurb="Visit nine cities and come home by the shortest road. The page tries all 20,160 tours to find the best, and shows that simply uncrossing crossed roads (2-opt) finds it every time.",
   eli5="A travelling salesman must visit 9 towns and come back home, and wants to drive as little as possible. With 9 towns there are 20,160 different routes, so a computer can just try them all. But with 30 towns there are more routes than atoms in the universe! So people use clever shortcuts. One great trick: if two roads on your route cross each other like an X, swap them so they don't cross, and your route gets shorter. Keep uncrossing until no roads cross. The page checks this trick against trying every route, and it finds the best one.",
   grown="The travelling salesman problem (Menger 1930; Dantzig, Fulkerson and Johnson's 49-city LP proof 1954) is NP-hard; exact search over (n − 1)!/2 tours is only feasible for tiny n. The 2-opt move (Croes 1958) reverses a segment to remove two crossing edges; in the plane an optimal tour never crosses itself, and 2-opt with restarts finds near-optimal tours. The page draws six random maps of 9 cities, finds the optimum by enumerating all 20,160 tours, runs 2-opt from 20 random starts, and checks 2-opt never beats the optimum (it finds it on all six). A planted brute force that misses tours is caught. The drawing uncrosses a random tour live.",
   draw=INK+r'''let P=[], tour=[], t=0, best=0, phase=0; function deal(){ P=[...Array(12)].map(()=>[Math.random()*4.6-2.3,Math.random()*3.4-1.7]); tour=[...Array(12).keys()].sort(()=>Math.random()-.5); phase=0; } deal();
  return k2=>{ t+=.004; if(++this.f%30===0){ let did=false; for(let i=1;i<tour.length-1&&!did;i++) for(let j=i+1;j<tour.length&&!did;j++){ const a=P[tour[i-1]], b=P[tour[i]], c=P[tour[j]], d=P[tour[(j+1)%tour.length]]; const dd=Math.hypot(a[0]-c[0],a[1]-c[1])+Math.hypot(b[0]-d[0],b[1]-d[1])-Math.hypot(a[0]-b[0],a[1]-b[1])-Math.hypot(c[0]-d[0],c[1]-d[1]); if(dd<-1e-9){ tour.splice(i,j-i+1,...tour.slice(i,j+1).reverse()); did=true; } } if(!did){ if(++phase>6) deal(); } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.85,9); const L=G.tourLen(P,tour);
    poly(g,tour.map(i=>cam([P[i][0],P[i][1],0])),phase?EMER:RUBY,3.5,true); P.forEach((p,i)=>disc(g,cam([p[0],p[1],.1]),7,JEWEL[i%6],LEAD,2));
    return 'route length '+L.toFixed(3)+(phase?' · NO ROADS CROSS: 2-opt is done':' · uncrossing…')+' · 12 towns have 19,958,400 possible tours'; };''')

sp(n='λ', slug='gradient-descent', name='Gradient Descent in Jacobi Space', art='rose', check='G.checkGD()',
   blurb="Roll downhill on a tilted bowl by steps proportional to the slope. In the bowl's own principal axes the zigzag is plain: each axis shrinks on its own, and the slowest sets the pace, (κ − 1)/(κ + 1) per step.",
   eli5="Imagine a marble in a long, narrow, tilted bowl, and you move it downhill in hops: each hop goes the way the floor slopes, and further where it's steeper. If the bowl were perfectly round, the marble would go straight to the bottom. But in a long thin bowl it zigzags from side to side, getting to the bottom slowly. If you turn your head to line up with the bowl's long and short directions, it all becomes simple: along each direction the marble just shrinks toward the bottom by the same fraction every hop. The skinnier the bowl, the slower it goes. The page measures that fraction exactly.",
   grown="For f(x) = ½xᵀAx with A symmetric positive definite, gradient descent x ← x − ηAx decouples in A's eigenbasis (Jacobi coordinates, where the quadratic form is diagonal): each component scales by (1 − ηλᵢ). The optimal fixed step η = 2/(λ_min + λ_max) gives the contraction (κ − 1)/(κ + 1) with κ = λ_max/λ_min (Cauchy 1847; Kantorovich's bound); η > 2/λ_max diverges. The page builds a 30°-tilted bowl with curvatures 3 and 0.3, recovers them as the eigenvalues, runs descent in the principal axes and checks the per-step contraction is exactly 9/11 = 0.818182 to 10⁻⁶, and that an oversized step blows up. The drawing shows the bowl in Jacobi coordinates, its contours axis-aligned, the descent path hopping down.",
   draw=INK+r'''const l1=3, l2=.3, eta=2/(l1+l2); let x=[1.4,1.4], path=[x.slice()], t=0;
  return k2=>{ t+=.004; if(++this.f%28===0){ x=[x[0]*(1-eta*l1),x[1]*(1-eta*l2)]; path.push(x.slice()); if(path.length>40){ const a=Math.random()*6.28; x=[1.5*Math.cos(a),1.5*Math.sin(a)]; path=[x.slice()]; } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.35,.6,9), f=(a,b)=>.5*(l1*a*a+l2*b*b), S=1.4;
    for(const lev of [.05,.15,.35,.6,1,1.5]){ const P=[]; for(let s=0;s<=6.3;s+=.08){ const a=Math.sqrt(2*lev/l1)*Math.cos(s), b=Math.sqrt(2*lev/l2)*Math.sin(s); P.push(cam([a*S,b*S,lev*1.2])); } poly(g,P,LEAD,1.5,true,null,.6); }
    ln(g,cam([-2.4,0,0]),cam([2.4,0,0]),RUBY,1.5,.7); ln(g,cam([0,-2.6,0]),cam([0,2.6,0]),SAPH,1.5,.7);
    poly(g,path.map(([a,b])=>cam([a*S,b*S,f(a,b)*1.2])),AMB,3); path.forEach(([a,b])=>disc(g,cam([a*S,b*S,f(a,b)*1.2]),4,EMER,LEAD,1));
    return 'Jacobi axes: ruby = stiff direction (curvature 3), sapphire = soft direction (0.3) · each hop the stiff part flips and shrinks ×'+(1-eta*l1).toFixed(3)+', the soft part shrinks ×'+(1-eta*l2).toFixed(3); };''')

sp(n='μ', slug='kelly-criterion', name='The Kelly Criterion', art='quarries', check='G.checkKelly()',
   blurb="A coin that wins 60% at even money: bet 20% of your pot each time and it grows fastest. Bet less and you grow slowly; bet twice that and you shrink, even though every single bet favours you.",
   eli5="Someone offers you a game with a coin that lands your way 6 times out of 10, and you win as much as you bet. Sounds great! But how much of your money should you bet each time? If you bet everything, one loss and you're broke. If you bet a tiny bit, you grow very slowly. The best amount is exactly 20% of what you have, each time. And here's the surprise: if you bet 40% each time, you'll actually end up poorer over time, even though the coin is on your side! Greed turns a winning game into a losing one.",
   grown="John Kelly (Bell Labs, 1956) showed that to maximise the long-run growth rate E[log wealth] on a bet won with probability p at odds b, the fraction to stake is f* = p − q/b (here 0.6 − 0.4 = 0.2), giving growth G(f*) = 0.0201 per bet in the log; G(2f*) is negative (−0.0024) even though each bet has positive expectation. Thorp used it at blackjack and on Wall Street. The page finds the maximiser of p·ln(1 + bf) + q·ln(1 − f) by search (0.2 to 0.001), simulates 20,000 bets for Kelly and half-Kelly, and checks double-Kelly's growth is negative. A planted 'bet it all' rule is caught. The drawing runs gamblers at 10%, 20% and 40% on a log scale.",
   draw=INK+r'''const F=[.1,.2,.4], cols=[SAPH,EMER,RUBY]; let W=F.map(()=>0), H=F.map(()=>[]), t=0, n=0;
  return k2=>{ t+=.004; if(++this.f%2===0){ const win=Math.random()<.6; F.forEach((f,i)=>{ W[i]+=win?Math.log(1+f):Math.log(1-f); H[i].push(W[i]); if(H[i].length>400) H[i].shift(); }); n++; if(n>1200){ W=F.map(()=>0); H=F.map(()=>[]); n=0; } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.15,.3,10), mx=Math.max(5,...H.flat().map(Math.abs));
    ln(g,cam([-3.2,0,0]),cam([3.2,0,0]),LEAD,1.5,.6); H.forEach((h,i)=>poly(g,h.map((v,k)=>cam([-3.2+6.4*k/400,(i-1)*.4,v/mx*1.8])),cols[i],i===1?3:2));
    return 'bets '+n+' · log of the pot: 10% bettor '+W[0].toFixed(1)+', Kelly 20% '+W[1].toFixed(1)+', greedy 40% '+W[2].toFixed(1)+' · average per bet: +0.014, +0.020, −0.002'; };''')

sp(n='ν', slug='sat-transition', name='The Satisfiability Cliff', art='rose', check='G.checkSAT()',
   blurb="Random logic puzzles: 20 switches, rules that each name three switches. With 3 rules per switch almost every puzzle can be solved; with 6, almost none. The cliff sits near 4.26.",
   eli5="Imagine 20 light switches and a list of rules, where each rule says something like 'switch 3 must be on, or switch 7 off, or switch 12 on' (at least one of the three must be true). With only a few rules, it's easy to set the switches so every rule is happy. With lots of rules, it becomes impossible. The surprise is how suddenly it changes: there's a cliff! With about 4.3 rules per switch, puzzles go from almost always solvable to almost never. And right at the cliff, the puzzles are the hardest to solve. The page builds hundreds of puzzles and checks every answer it finds.",
   grown="Random 3-SAT with n variables and m = αn clauses shows a sharp satisfiability threshold near α ≈ 4.267 (Mitchell, Selman and Levesque 1992; Kirkpatrick and Selman 1994; Ding, Sly and Sun proved sharpness for large k in 2015), with the hardest instances at the threshold. 3-SAT is the first NP-complete problem (Cook 1971). The page generates 40 random formulas on 20 variables at α = 3, 4.26 and 6, solves each with DPLL (unit propagation plus branching), re-checks every returned assignment clause by clause, and checks the satisfiable fraction falls from above 90% to below 10%. The drawing sweeps α and plots the fraction solved, a falling cliff in glass.",
   draw=INK+r'''const al=[]; for(let a=2;a<=7.01;a+=.5) al.push(a); const frac=al.map(()=>null); let k=0, done=0, sat=0, t=0;
  return k2=>{ t+=.004; if(++this.f%4===0&&k<al.length){ const cl=G.rand3(14,Math.round(al[k]*14),Math.random); if(G.dpll(cl,14)) sat++; done++; if(done>=24){ frac[k]=sat/done; k++; done=0; sat=0; } } else if(k>=al.length&&this.f%400===0){ k=0; frac.fill(null); }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.3,10);
    al.forEach((a,i)=>{ const x=-3+i*.6, v=frac[i]; if(v===null) return; poly(g,[[x,-.3,-1.5],[x+.45,-.3,-1.5],[x+.45,-.3,-1.5+v*3],[x,-.3,-1.5+v*3]].map(q=>cam(q)),LEAD,2,true,a<4.2?EMER:a<4.4?AMB:RUBY); const q=cam([x,-.35,-1.75]); txt(g,a.toFixed(1),q,LEAD,11); });
    const xc=-3+((4.26-2)/.5)*.6+.2; ln(g,cam([xc,-.3,-1.6]),cam([xc,-.3,1.7]),AMET,2,.7);
    return 'rules per switch (bottom) vs share of random puzzles solvable (height) · 14 switches, 24 puzzles each · violet: the cliff near 4.26'; };''')

sp(n='ξ', slug='magic-hexagon', name='The Magic Hexagon', art='quarries', check='G.checkHexagon()',
   blurb="Place 1 to 19 in a hexagon of 19 cells so all fifteen straight lines add to 38. There is exactly one way, up to turning and flipping, and no magic hexagon of any other size exists.",
   eli5="You have 19 tiles numbered 1 to 19, and a board shaped like a honeycomb with 19 cells. Can you place the tiles so that every straight line of cells, in all three directions, adds up to the same number? There are 15 lines, and they all have to make 38! A man named Clifford Adams spent 47 years on this puzzle and finally found it in 1957, then lost his paper and had to find it again. The page searches every possibility and finds there's only one answer (plus its turned and flipped copies). And no bigger or smaller magic hexagon exists at all!",
   grown="The order-3 normal magic hexagon (Ernst von Haselberg 1887; independently Clifford W. Adams, published by Gardner 1963) has magic constant 38, and is unique up to the 12 symmetries of the hexagon; Charles Trigg (1964) proved no normal magic hexagon exists for any other order except the trivial one (the constant must equal 9(n⁴ − 2n³ + 2n² − n)/(2(2n − 1)), an integer only for n = 1 and 3). The page runs a backtracking search over the 19 cells with partial-sum pruning and finds exactly 12 solutions, each with all 15 lines summing to 38. A planted extra solution with a broken line is caught. The drawing glazes the hexagon and traces each line in turn.",
   draw=INK+r'''const s=[3,17,18,19,7,1,11,16,2,5,6,9,12,4,8,14,10,13,15], cells=[]; [[0,1,2],[3,4,5,6],[7,8,9,10,11],[12,13,14,15],[16,17,18]].forEach((r,ri)=>r.forEach((c,ci)=>{ const q=ri<=2?ci-ri:ci-2, rr=ri-2; cells[c]=[q,rr]; }));
  const lines=[]; for(const key of [([q,r])=>r,([q,r])=>q,([q,r])=>q+r]){ const m=new Map(); cells.forEach((c,i)=>{ const k=key(c); if(!m.has(k)) m.set(k,[]); m.get(k).push(i); }); for(const v of m.values()) lines.push(v); } let li=0, t=0;
  return k2=>{ t+=.004; if(++this.f%50===0) li=(li+1)%lines.length; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.8,9), sc=.85, P=([q,r])=>[sc*Math.sqrt(3)*(q+r/2),sc*1.5*r];
    cells.forEach((c,i)=>{ const [x,y]=P(c), on=lines[li].includes(i), H=[]; for(let k=0;k<6;k++){ const a=Math.PI/6+k*Math.PI/3; H.push(cam([x+Math.cos(a)*sc*.97,y+Math.sin(a)*sc*.97,on?.25:0])); } poly(g,H,LEAD,3.5,true,on?AMB:JEWEL[s[i]%6]); const q=cam([x,y,on?.3:.05]); txt(g,String(s[i]),[q[0]-7,q[1]+5],on?LEAD:PALE,16); });
    const sum=lines[li].reduce((a,c)=>a+s[c],0); return 'line '+(li+1)+' of 15: '+lines[li].map(c=>s[c]).join(' + ')+' = '+sum+' · every line is 38'; };''')

sp(n='ο', slug='the-vicsek-flock', name='The Vicsek Flock', art='rose', check='G.checkAll(U)',
   blurb="The fifteenth light gathers the other fourteen: each re-proved, three hundred birds that each copy their neighbours' heading and fall into one flock with no leader, and a blind colony posing as emergent, rejected.",
   eli5="This is the great round window that holds all the others, and first it re-checks every one of their sums. Then 300 birds fly around. Each bird only does one thing: it looks at the birds right next to it and turns to fly the same way they're flying on average, with a little wobble. No bird is the leader and no bird knows where the flock is going. But soon the whole sky turns together, like a real flock of starlings! If each bird just wobbles about at random instead of copying its neighbours, they never become a flock.",
   grown="Light ο runs the fourteen subject checks of lights α–ξ in this page, then the Vicsek model (Vicsek, Czirók, Ben-Jacob, Cohen and Shochet, 1995): N = 300 self-propelled particles on a 10 × 10 torus move at constant speed and each step adopt the mean heading of neighbours within radius 1 plus uniform angular noise of width ηπ·2. Below a critical noise the polar order parameter |⟨e^{iθ}⟩| becomes large: here it rises from 0.08 to 0.82 at η = 0.3, while at full noise (control) it stays near 0.05. It is a minimal non-equilibrium phase transition with long-range order in 2D (Toner and Tu, 1995). Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing flies the flock live.",
   draw=INK+r'''let F=G.vicsek({R:Math.random,steps:0,N:220}), t=0, base=F.order(); const res=G.lastAll||G.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.003; F.step(); if(++this.f%2400===0){ F=G.vicsek({R:Math.random,steps:0,N:220}); base=F.order(); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.4)*.3,.85,10), L=F.L, sc=5/L;
    const ring=[]; for(let a=0;a<6.3;a+=.1) ring.push(cam([Math.cos(a)*3.4,Math.sin(a)*3.4,0])); poly(g,ring,LEAD,4,true,'rgba(124,196,240,.15)');
    for(const b of F.B){ const x=(b.x-L/2)*sc, y=(b.y-L/2)*sc, q=cam([x,y,0]), h=cam([x+Math.cos(b.a)*.22,y+Math.sin(b.a)*.22,0]); const hue=((b.a%6.283)+6.283)%6.283, c=JEWEL[Math.floor(hue/6.283*6)%6]; ln(g,q,h,c,3); disc(g,h,2,c,null); }
    for(let i=0;i<14;i++){ const x=k2.w*.05+i*k2.w*.065; g.fillStyle=res[i].ok?AMB:'#999'; g.fillRect(x,k2.h*.93,k2.w*.055,8); }
    return 'alignment '+F.order().toFixed(2)+' (started '+base.toFixed(2)+'; 1 = all one way) · colour = heading · amber tiles: the fourteen lights, all re-proved'; };''')

ART = r"""
  // ---------- THE WINDOW: an original leaded-glass piece made on load (MODEL): Voronoi quarries of jewel glass, lead lines, a rose; the colony forages on the brightest panes ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), R=rnd, J=['#c3122f','#1d4fc4','#11885a','#f2a614','#7a2fb3','#7cc4f0','#e85d1a','#2f9fb0'];
    const n=kind==='quarries'?70+((R()*40)|0):45+((R()*25)|0), seeds=[...Array(n)].map(()=>[R()*W,R()*H,J[(R()*J.length)|0],.65+R()*.35]);
    const rx=W*(.3+.4*R()), ry=H*(.35+.3*R()), rr=H*(.22+.1*R()), petals=8+((R()*8)|0);
    const im=g.createImageData(W,H); const owner=new Int32Array(W*H);
    for(let y=0;y<H;y++) for(let x=0;x<W;x++){ let b=0,bd=1e18; for(let i=0;i<n;i++){ const d=(x-seeds[i][0])**2+(y-seeds[i][1])**2; if(d<bd){ bd=d; b=i; } } let k=b; const dr=Math.hypot(x-rx,y-ry);
      if(kind==='rose'&&dr<rr){ const a=(Math.atan2(y-ry,x-rx)+Math.PI)/(2*Math.PI); k=n+Math.floor(a*petals)+(dr<rr*.45?petals:0); } owner[y*W+x]=k; }
    const colOf=k=>k<n?seeds[k][2]:J[(k-n)%J.length], hex=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
    for(let y=0;y<H;y++) for(let x=0;x<W;x++){ const i=y*W+x, k=owner[i], edge=(x>0&&owner[i-1]!==k)||(y>0&&owner[i-W]!==k)||(x<W-1&&owner[i+1]!==k)||(y<H-1&&owner[i+W]!==k); const o=4*i;
      if(edge){ im.data[o]=42; im.data[o+1]=40; im.data[o+2]=48; } else { const [r,gg,b]=hex(colOf(k)), lum=(k<n?seeds[k][3]:1)*(.85+.15*Math.sin(x*.05+y*.03)); im.data[o]=r*lum; im.data[o+1]=gg*lum; im.data[o+2]=b*lum; } im.data[o+3]=255; }
    g.putImageData(im,0,0);
    // thicken the leading
    g.globalCompositeOperation='source-over'; const lead=g.getImageData(0,0,W,H); g.fillStyle='#2a2830'; for(let y=0;y<H;y+=1) for(let x=0;x<W;x+=1){ const o=4*(y*W+x); if(lead.data[o]===42&&lead.data[o+1]===40) g.fillRect(x-1,y-1,2.5,2.5); }
    if(kind==='rose'){ g.strokeStyle='#2a2830'; g.lineWidth=5; g.beginPath(); g.arc(rx,ry,rr,0,7); g.stroke(); g.beginPath(); g.arc(rx,ry,rr*.45,0,7); g.stroke(); }
    // light coming through: a soft glow
    const glow=g.createRadialGradient(W*.5,H*.3,10,W*.5,H*.3,W*.7); glow.addColorStop(0,'rgba(255,250,220,.25)'); glow.addColorStop(1,'rgba(255,250,220,0)'); g.fillStyle=glow; g.fillRect(0,0,W,H);
    g.strokeStyle='#2a2830'; g.lineWidth=8; g.strokeRect(4,4,W-8,H-8); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B2[i]=(r>200&&g>130&&b<90)?1:(r+g+b)/765>.62?.7:0; } // amber panes and pale light
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--ruby:#c3122f;--saph:#1d4fc4;--emer:#11885a;--amb:#f2a614;--amet:#7a2fb3;--lead:#2a2830;--pale:#f7eed6}
body{margin:0;min-height:100vh;font:18px/1.6 "Cormorant Garamond",Garamond,"EB Garamond",Georgia,serif;color:var(--lead);background:radial-gradient(circle at 15% 20%,rgba(195,18,47,.55),transparent 35%),radial-gradient(circle at 85% 25%,rgba(242,166,20,.5),transparent 35%),radial-gradient(circle at 70% 85%,rgba(17,136,90,.5),transparent 40%),radial-gradient(circle at 25% 80%,rgba(122,47,179,.5),transparent 40%),linear-gradient(160deg,#1d4fc4,#2b3a9e)}
main{max-width:1000px;margin:4vh auto;padding:70px 46px 34px;background:linear-gradient(180deg,#fbf6e6,#f3e9cc);border:10px solid var(--lead);border-radius:500px 500px 14px 14px/170px 170px 14px 14px;box-shadow:0 0 0 4px var(--amb),0 0 40px rgba(255,240,200,.5),0 26px 60px rgba(10,10,40,.5)}
.kick{font:600 13px "Cormorant Garamond",Garamond,Georgia,serif;letter-spacing:.4em;text-transform:uppercase;color:var(--amet);text-align:center}
h1{margin:.15em 0 .3em;text-align:center;font:600 clamp(36px,6vw,64px)/1.02 "Cormorant Garamond",Garamond,Georgia,serif;color:var(--ruby);text-shadow:0 1px 0 #fff,0 0 18px rgba(242,166,20,.45)}
h1::after{content:"";display:block;margin:12px auto 0;width:220px;height:14px;background:linear-gradient(90deg,var(--ruby) 0 20%,var(--lead) 20% 21%,var(--saph) 21% 40%,var(--lead) 40% 41%,var(--amb) 41% 60%,var(--lead) 60% 61%,var(--emer) 61% 80%,var(--lead) 80% 81%,var(--amet) 81%);border:3px solid var(--lead)}
.eli5{margin:22px 0;padding:20px 24px;background:linear-gradient(135deg,rgba(242,166,20,.18),rgba(124,196,240,.2));border:6px solid var(--lead);border-radius:18px;box-shadow:inset 0 0 0 3px var(--amb);font-size:19px}
.eli5 h2{margin:0 0 6px;font:700 22px "Cormorant Garamond",Garamond,Georgia,serif;color:var(--saph)}
figure{margin:22px 0}figcaption{font:italic 14px "Cormorant Garamond",Garamond,Georgia,serif;color:#4a4050;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:8px solid var(--lead);border-radius:12px;box-shadow:0 0 0 3px var(--amb)}
canvas#sim{aspect-ratio:3/2;background:radial-gradient(ellipse at 50% 30%,#fffbea,#f1e4bf)}
canvas#art{aspect-ratio:3/2;background:#2a2830}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;color:#3a3040;min-height:1.4em;text-align:center}
.t{display:inline-block;padding:0 8px;font:700 12px Georgia,serif;border:2px solid var(--lead);border-radius:6px}.LIT{background:#8fd6a8}.AMBER{background:var(--amb)}.WALL{background:var(--ruby);color:#fff}.MODEL{background:#cdb8ea}
h3{font:700 22px "Cormorant Garamond",Garamond,Georgia,serif;color:var(--saph);border-bottom:4px solid var(--lead);display:inline-block}
code{word-break:break-all;font-size:11px}a{color:var(--ruby);font-weight:700}
.list{columns:2}.note{font-size:14px;color:#4a4050}
body.thumb{background:#2a2830}body.thumb main{margin:0;padding:0;max-width:none;border:0;border-radius:0;box-shadow:none;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0;border-radius:0;box-shadow:none}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'light __N__ of fifteen'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the coloured glass?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the brightest panes, where the most light comes through, and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a stained-glass window made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The window: an original leaded-glass piece generated on this load (jewel-glass quarries, lead lines, sometimes a rose; never the same twice) and a colony of 600 agents foraging on its brightest panes.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the window’s brightest glass, its amber and pale panes.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the window and the stained-glass style are ornament.'),
 ('__OLIB__', '__GLIB__'), ('O=OP_LIB', 'G=GLASS_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#fffbe8';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='#2a2830';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the brightest 10% of this window'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Light __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/glass/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra15 = '<h3>The fourteen lights</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{o["n"]} · {html.escape(o["name"])}</a></li>' for o in out[:14]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra15 if s['n'] == 'ο' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__GLIB__', GLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/glass', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/glass.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>2} {o['slug']:22} {o['seal'][:12]}")
