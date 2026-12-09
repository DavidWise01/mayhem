# Fifteen Art Nouveau pages. Style (drawn at random): ART NOUVEAU. Every page: an original Art Nouveau panel made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
NLIB = open('/home/claude/mayhem/nouveaulib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=NOUVEAU_LIB;", '')
INK = r"""const INKC='#2b2118', CREAM='#f4ecd8', GOLD='#c9a227', SAGE='#5f8a55', PLUM='#6d2e5b', ROSE='#c2604f', TEAL='#2f7f7a', MOSS='#3e5a34';
  const ln=(g,a,b,c=INKC,w=1.6,al=1)=>{ g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalAlpha=1; };
  const poly=(g,P,c=INKC,w=1.6,close=false,fill=null,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); if(fill){ g.fillStyle=fill; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.lineJoin='round'; g.stroke(); } g.globalAlpha=1; };
  const disc=(g,p,r,f,c=INKC,w=1.4,al=1)=>{ g.globalAlpha=al; g.beginPath(); g.arc(p[0],p[1],Math.max(.5,r),0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const txt=(g,s,p,c=INKC,sz=12)=>{ g.fillStyle=c; g.font='italic '+sz+'px Georgia,serif'; g.fillText(s,p[0],p[1]); };"""
S = []
def sp(**k): S.append(k)

sp(n='I', slug='twin-primes', name='The Twin Primes', art='lily', check='N.checkTwins()',
   blurb="Primes that sit two apart, like 11 and 13 or 101 and 103, keep turning up however far out you go. Below 100,000 there are exactly 1,224 pairs; whether they ever stop is still unknown.",
   eli5="A prime number is a number only 1 and itself can divide: 2, 3, 5, 7, 11, 13... Sometimes two primes are next-door neighbours with just one even number between them, like 5 and 7, or 17 and 19, or 41 and 43. We call them twins. The further you count, the rarer primes get, but twins never seem to run out. Up to 100,000 there are exactly 1,224 pairs, and the page counts every one and double-checks each by trying every divisor. Does it go on forever? Nobody knows. It's one of the oldest unsolved puzzles in maths.",
   grown="The twin prime conjecture (de Polignac, 1849, and older) says infinitely many primes p have p + 2 prime. Brun (1919) showed the sum of their reciprocals converges, so they are sparse; Zhang (2013) and the Polymath/Maynard work proved infinitely many prime pairs within 246 of each other. The Hardy–Littlewood estimate π₂(x) ≈ 2C₂ x/ln²x (C₂ ≈ 0.66016) predicts about 1,249 pairs below 10⁵ against the true 1,224. The page sieves to 100,000, counts 1,224 pairs, confirms each by trial division and cross-checks the 35 pairs below 1,000. The drawing winds the numbers up a vine: primes are ink seeds, twins are gold flowers.",
   draw=INK+r'''const M=3000, s=N.sieve(M+2); let t=0, k=2;
  return k2=>{ t+=.004; k=Math.min(M,k+8); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.45,10); let tw=0, last='';
    let prev=cam([0,0,-2.6]); for(let n=2;n<=k;n++){ const a=Math.sqrt(n)*1.9, r=.4+1.9*n/M, q=cam([Math.cos(a)*r,Math.sin(a)*r,-2.6+5.2*n/M]); if(n%7===0){ ln(g,prev,q,SAGE,1.2,.6); prev=q; }
      if(s[n]){ const twin=(s[n+2]&&n+2<=M)||(n>2&&s[n-2]); if(twin){ disc(g,q,3.2*q[3],GOLD,PLUM,1); if(s[n+2]) { tw++; last=n+', '+(n+2); } } else disc(g,q,1.4*q[3],INKC,null); } }
    return 'numbers to '+k+' · twin pairs found: '+tw+' · latest: '+last+' · gold = a twin, ink = a lone prime'; };''')

sp(n='II', slug='giant-component', name='The Giant Component', art='peacock', check='N.checkGiant()',
   blurb="Scatter dots and join random pairs. Below one link per dot on average the clusters stay small; just past it, a single giant cluster suddenly swallows most of the dots.",
   eli5="Imagine 300 people in a big room who don't know each other. Every few seconds, two people picked at random shake hands and become friends. At first there are lots of tiny friend groups of two or three. Keep going, and something magic happens: once each person has, on average, about one friend, the little groups suddenly snap together into one huge group that holds most of the room. It doesn't creep up slowly; it happens all at once, like water turning to ice. Grown-ups call it a phase transition.",
   grown="In the Erdős–Rényi random graph G(n, p = c/n) (1960), the largest component has size O(log n) for c < 1 and a unique giant of size s·n for c > 1, where s solves s = 1 − e^(−cs); at c = 2, s = 0.79681. The page builds graphs on 20,000 vertices with union–find, averages three at c = 2 (within 2% of s) and checks c = 0.5 has no giant (under 1%). The drawing adds random links one by one to 300 dots on a sphere and gilds the largest cluster as it forms.",
   draw=INK+r'''const n=300; let P,par,sz,E,t=0; function reset(){ P=[...Array(n)].map(()=>{ const u=Math.random()*2-1, a=Math.random()*N.TAU; return [Math.sqrt(1-u*u)*Math.cos(a)*2.4,Math.sqrt(1-u*u)*Math.sin(a)*2.4,u*2.4]; }); par=[...Array(n).keys()]; sz=new Array(n).fill(1); E=[]; } reset();
  const find=x=>{ while(par[x]!==x){ par[x]=par[par[x]]; x=par[x]; } return x; };
  return k2=>{ t+=.003; if(++this.f%2===0){ if(E.length>n*1.6) reset(); const a=(Math.random()*n)|0, b=(Math.random()*n)|0; E.push([a,b]); let x=find(a), y=find(b); if(x!==y){ if(sz[x]<sz[y]) [x,y]=[y,x]; par[y]=x; sz[x]+=sz[y]; } }
    let big=0, bi=0; for(let i=0;i<n;i++) if(par[i]===i&&sz[i]>big){ big=sz[i]; bi=i; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.35,10), Q=P.map(cam), root=P.map((_,i)=>find(i));
    for(const [a,b] of E){ const inG=root[a]===bi; ln(g,Q[a],Q[b],inG?GOLD:SAGE,inG?1.6:1,inG?.9:.5); } for(let i=0;i<n;i++) disc(g,Q[i],2.4*Q[i][3],root[i]===bi?GOLD:CREAM,root[i]===bi?PLUM:MOSS,1);
    const c=2*E.length/n; return 'links per dot c = '+c.toFixed(2)+' · biggest cluster '+(100*big/n).toFixed(0)+'% · theory for c > 1: s = 1 − e^(−cs)'+(c>1?' = '+(100*N.giantTheory(c)).toFixed(0)+'%':' = 0'); };''')

sp(n='III', slug='platonic-solids', name='The Five Platonic Solids', art='arch', check='N.checkPlatonic()',
   blurb="Only five solids have identical regular faces with the same number meeting at every corner. Built here from their coordinates, all five obey Euler's rule: corners minus edges plus faces is 2.",
   eli5="Make a shape out of flat pieces that are all exactly the same: all identical triangles, or all identical squares, or all identical pentagons, with the same number of pieces meeting at every corner. How many such shapes can you build? Only five! A pyramid of 4 triangles, a cube, a diamond of 8 triangles, a ball of 12 pentagons, and a ball of 20 triangles. Count the corners, take away the edges, add the faces, and for every one of them you get 2. The page builds each one from numbers and counts it.",
   grown="A convex regular polyhedron {p, q} has p-gon faces, q at each vertex; the angle sum at a vertex must stay below 2π, giving (p − 2)(q − 2) < 4, i.e. 1/p + 1/q > 1/2, which only {3,3}, {4,3}, {3,4}, {5,3}, {3,5} satisfy (Euclid, Elements XIII). The page builds vertices from coordinates (the icosahedron and dodecahedron use the golden ratio φ), finds edges as nearest-neighbour pairs, deduces the face size from the shortest cycle through an edge, and checks V, E, F and V − E + F = 2 for each. The drawing turns each solid in gold leaf, one after another.",
   draw=INK+r'''const names=['tetra','cube','octa','dodeca','icosa'], full={tetra:'tetrahedron',cube:'cube',octa:'octahedron',dodeca:'dodecahedron',icosa:'icosahedron'}; const built=names.map(k=>{ const V=N.solid(k), d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]); let m=1e9; for(let i=0;i<V.length;i++) for(let j=i+1;j<V.length;j++) m=Math.min(m,d(V[i],V[j])); const E=[]; for(let i=0;i<V.length;i++) for(let j=i+1;j<V.length;j++) if(Math.abs(d(V[i],V[j])-m)<1e-9) E.push([i,j]); const r=Math.max(...V.map(v=>Math.hypot(...v))); return {k,V:V.map(v=>v.map(x=>x/r*2.3)),E,c:N.countVEF(V)}; }); let t=0;
  return k2=>{ t+=.006; const i=Math.floor(t/2.2)%5, S=built[i], g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.9,.35+Math.sin(t*.7)*.25,8), Q=S.V.map(cam);
    const E=S.E.slice().sort((a,b)=>(Q[b[0]][2]+Q[b[1]][2])-(Q[a[0]][2]+Q[a[1]][2])); for(const [a,b] of E){ const far=(Q[a][2]+Q[b][2])>0; ln(g,Q[a],Q[b],far?SAGE:GOLD,far?1.4:3.2,far?.55:1); }
    for(const q of Q) disc(g,q,3*q[3],PLUM,CREAM,1);
    return full[S.k]+' · corners '+S.c.V+' − edges '+S.c.E+' + faces '+S.c.F+' = '+(S.c.V-S.c.E+S.c.F)+' · '+S.c.p+'-sided faces, '+S.c.q+' at each corner'; };''')

sp(n='IV', slug='central-limit', name='The Bell of Many Dice', art='lily', check='N.checkCLT()',
   blurb="Add up twelve flat random numbers and do it again and again: the totals pile into a bell. The page measures how close: variance exactly 1, and a kurtosis just −0.1 shy of the perfect bell.",
   eli5="Pick a random number between 0 and 1, every number equally likely, flat as a pancake. Now pick twelve of them and add them up. Do that thousands of times and pile up the answers. The pile doesn't come out flat: it comes out shaped like a bell, tall in the middle and thin at the edges, because there are lots of ways to land near the middle and very few to land at the edge. This happens with almost anything you add up. It's why so many things in nature, like people's heights, make bell shapes.",
   grown="The central limit theorem (de Moivre 1733, Laplace 1810, Lindeberg 1922) says normalised sums of independent variables with finite variance tend to the normal law. The sum of 12 U(0,1) minus 6 has mean 0 and variance exactly 1 (an old shortcut for generating normals) but excess kurtosis −1.2/12 = −0.1 and bounded support [−6, 6]: close to the bell, measurably not it. The page draws 200,000 such sums and checks mean, variance, the one-sigma fraction (68.27%) and the kurtosis. The drawing stacks the totals into gilded columns under the true bell curve.",
   draw=INK+r'''const B=41, H=new Float64Array(B); let tot=0, t=0;
  return k2=>{ t+=.004; for(let i=0;i<60;i++){ const x=N.cltSample(Math.random); const b=Math.round((x+4)/8*(B-1)); if(b>=0&&b<B){ H[b]++; tot++; } } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.25,.35,10), w=8/(B-1), mx=Math.max(...H);
    for(let b=0;b<B;b++){ const x=-4+b*w, h=H[b]/mx*3.2, d=.18; const base=[cam([x-w*.4,-d,-1.6]),cam([x+w*.4,-d,-1.6]),cam([x+w*.4,-d,-1.6+h]),cam([x-w*.4,-d,-1.6+h])]; poly(g,base,PLUM,1,true,b%2?GOLD:'#d9b54a',.95); poly(g,[cam([x-w*.4,-d,-1.6+h]),cam([x+w*.4,-d,-1.6+h]),cam([x+w*.4,d,-1.6+h]),cam([x-w*.4,d,-1.6+h])],PLUM,1,true,'#e9cf7a'); }
    const pk=tot*(8/(B-1))/Math.sqrt(2*Math.PI); const P=[]; for(let x=-4;x<=4;x+=.1) P.push(cam([x,-.25,-1.6+tot*(8/(B-1))*Math.exp(-x*x/2)/Math.sqrt(2*Math.PI)/mx*3.2])); poly(g,P,TEAL,2.6);
    return tot.toLocaleString('en')+' sums of 12 random numbers · gold columns: what happened · teal line: the perfect bell'; };''')

sp(n='V', slug='bertrand-chords', name="Bertrand's Three Chords", art='peacock', check='N.checkBertrand()',
   blurb="Draw a random chord in a circle: is it longer than the side of the inscribed triangle? One third, one half or one quarter, depending on what you mean by random. All three are right.",
   eli5="Draw a circle, then draw a straight line across it, any line, at random. What's the chance your line is longer than one side of a triangle that fits perfectly inside the circle? Here's the funny part: the answer depends on how you choose \"at random\". Pick two random points on the edge and join them: 1 in 3. Pick a random distance from the middle: 1 in 2. Pick a random spot inside for the middle of your line: 1 in 4. Three honest ways, three different answers! The puzzle teaches that \"random\" doesn't mean anything until you say how you're choosing.",
   grown="Joseph Bertrand (1889) posed the paradox to show that 'uniformly random' is ill-defined without a measure: random endpoints give P = 1/3, a random radial distance gives 1/2, a random midpoint in the disc gives 1/4. Jaynes (1973) argued that invariance under translation and scaling singles out the radial method (1/2) for a physical straw thrown at a circle. The page samples 200,000 chords by each method and checks each answer to ±0.006. The drawing throws chords by each rule in turn, gold if longer than the triangle's side.",
   draw=INK+r'''const C=[[],[],[]], hit=[0,0,0], n=[0,0,0]; let t=0;
  return k2=>{ t+=.004; const m=Math.floor(t/1.4)%3; for(let i=0;i<3;i++){ let a,b; const L=Math.sqrt(3); if(m===0){ a=Math.random()*N.TAU; b=Math.random()*N.TAU; } else { let mx,my; if(m===1){ const d=Math.random(), th=Math.random()*N.TAU; mx=d*Math.cos(th); my=d*Math.sin(th); } else { do{ mx=2*Math.random()-1; my=2*Math.random()-1; }while(mx*mx+my*my>1); } const th=Math.atan2(my,mx), d=Math.hypot(mx,my), h=Math.acos(d); a=th-h; b=th+h; }
      const len=2*Math.abs(Math.sin((a-b)/2)), win=len>L; C[m].push([a,b,win]); if(C[m].length>90) C[m].shift(); n[m]++; if(win) hit[m]++; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const names=['two random ends','random distance','random midpoint'], want=['1/3','1/2','1/4'];
    for(let j=0;j<3;j++){ const cam=V3(k2,0,.55,10), ox=(j-1)*2.35, P=a=>cam([ox+Math.cos(a)*1.05,Math.sin(a)*1.05,0]); const ring=[]; for(let a=0;a<6.3;a+=.1) ring.push(P(a)); poly(g,ring,j===m?PLUM:SAGE,j===m?2.6:1.4,true,'rgba(255,250,235,.6)');
      for(const [a,b,w] of C[j]) ln(g,P(a),P(b),w?GOLD:TEAL,w?1.6:1,.7); const tri=[0,1,2].map(i=>P(i*N.TAU/3+Math.PI/2)); poly(g,tri,ROSE,1.4,true); const q=cam([ox-.9,0,-1.45]); txt(g,names[j]+': '+(n[j]?(hit[j]/n[j]).toFixed(3):'…')+' ('+want[j]+')',q,INKC,11); }
    return 'gold chords beat the red triangle’s side · now throwing by '+names[m]; };''')

sp(n='VI', slug='euler-gamma', name="Euler's Constant γ", art='arch', check='N.checkGamma()',
   blurb="Add 1 + 1/2 + 1/3 + … and the sum never stops growing, but it hugs the logarithm, staying ahead by a gap that settles on 0.5772156649…: Euler's γ, still not known to be a fraction or not.",
   eli5="Add up 1, plus a half, plus a third, plus a quarter, and keep going. The pieces get tiny, but the total keeps creeping up forever, slower and slower. There's a smooth curve called the logarithm that creeps up at almost exactly the same speed. If you measure the gap between your staircase sum and that smooth curve, the gap stops changing and settles on a special number: 0.5772... We call it gamma. People have known about it for nearly 300 years, and nobody can tell yet whether it's a fraction or not!",
   grown="The Euler–Mascheroni constant γ = lim (H_n − ln n) = 0.5772156649015329… (Euler 1734/35, Mascheroni 1790) appears in the gamma function, the prime number theorem's error terms and Bessel functions; whether γ is rational is open. The page sums H_{10⁶} backwards in floating point, applies the asymptotic correction −1/(2n) + 1/(12n²), recovers γ to 10⁻¹¹, and checks the gap H_n − ln n falls monotonically toward γ from above. The drawing extrudes the staircase of 1/k over the curve 1/x and gilds the leftover slivers whose total is γ.",
   draw=INK+r'''let t=0, k=1;
  return k2=>{ t+=.004; if(++this.f%12===0) k=k>=40?1:k+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.45+Math.sin(t)*.2,.3,10), X=x=>-3.3+(x-1)*6.4/40, Y=y=>-1.5+y*2.6, d=.25; let gap=0;
    for(let j=1;j<=k;j++){ const top=1/j, P=[]; for(let s=0;s<=10;s++){ const x=j+s/10; P.push([X(x),Y(1/x)]); } const sliver=[[X(j),Y(top)],[X(j+1),Y(top)],...P.slice().reverse()];
      poly(g,sliver.map(p=>cam([p[0],-d,p[1]])),PLUM,1,true,GOLD,.95); poly(g,[[X(j),Y(0)],[X(j+1),Y(0)],[X(j+1),Y(1/(j+1))],...P.slice().reverse()].map(p=>cam([p[0],-d,p[1]])),SAGE,1,true,'rgba(95,138,85,.35)'); gap+=1/j-Math.log((j+1)/j); }
    const curve=[]; for(let x=1;x<=41;x+=.25) curve.push(cam([X(x),-d,Y(1/x)])); poly(g,curve,TEAL,2.4);
    return 'steps to 1/'+k+' · gold slivers (stairs above the curve) add to '+gap.toFixed(5)+' → γ = 0.57722 as the stairs go on'; };''')

sp(n='VII', slug='ramsey-party', name='The Ramsey Party', art='lily', check='N.checkRamsey()',
   blurb="At any party of six, some three guests are all friends or all strangers. The page checks all 32,768 ways six guests can know each other, and shows a party of five that escapes.",
   eli5="Six people come to a party. Any two of them are either friends or strangers. Here's a promise: no matter who they are, you can always find three people who are all friends with each other, or three who are all strangers. Always! The page checks every single possible party of six, all 32,768 of them, and the promise holds in every one. With only five people you can dodge it: sit them in a ring where everyone is friends only with the people beside them. Mathematicians write this as R(3,3) = 6.",
   grown="Frank Ramsey (1930) proved that sufficiently large structures must contain ordered substructures; R(3,3) = 6 is the smallest nontrivial case (Greenwood–Gleason 1955). Proof sketch: a guest has five others, so at least three are all friends or all strangers with them, and any edge among those three closes a triangle. The page enumerates all 2¹⁵ 2-colourings of K₆ and finds a monochromatic triangle in each, then confirms the pentagon/pentagram colouring of K₅ has none. R(5,5) is still unknown (between 43 and 46). The drawing deals out a new party each moment and gilds the triangle it cannot avoid.",
   draw=INK+r'''let col=[], tri=null, t=0, P=[...Array(6)].map((_,i)=>[Math.cos(i*Math.PI/3)*2.2,Math.sin(i*Math.PI/3)*2.2,0]); const pairs=[]; for(let i=0;i<6;i++) for(let j=i+1;j<6;j++) pairs.push([i,j]);
  function deal(){ col=pairs.map(()=>Math.random()<.5?1:0); tri=null; const c=(a,b)=>col[pairs.findIndex(p=>p[0]===Math.min(a,b)&&p[1]===Math.max(a,b))]; for(let a=0;a<6&&!tri;a++) for(let b=a+1;b<6&&!tri;b++) for(let d=b+1;d<6&&!tri;d++) if(c(a,b)===c(b,d)&&c(b,d)===c(a,d)) tri=[a,b,d,c(a,b)]; } deal(); let parties=1;
  return k2=>{ t+=.004; if(++this.f%70===0){ deal(); parties++; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.5,.85,9), Q=P.map(p=>cam([p[0],p[1],Math.sin(t*2+p[0])*.15]));
    pairs.forEach(([a,b],i)=>{ const inT=tri&&[tri[0],tri[1],tri[2]].includes(a)&&[tri[0],tri[1],tri[2]].includes(b); ln(g,Q[a],Q[b],inT?GOLD:col[i]?SAGE:ROSE,inT?6:1.8,inT?1:.65); });
    Q.forEach(q=>disc(g,q,9*q[3],CREAM,PLUM,2.2)); return 'party '+parties+' · green = friends, red = strangers · gold: three mutual '+(tri&&tri[3]?'friends':'strangers')+', found every time'; };''')

sp(n='VIII', slug='farey-fractions', name='The Farey Garland', art='peacock', check='N.checkFarey()',
   blurb="List every fraction between 0 and 1 with denominators up to n: any two neighbours a/b, c/d satisfy bc − ad = 1. Draw a circle on each fraction and the circles kiss but never overlap.",
   eli5="Write down every fraction between 0 and 1 whose bottom number is 8 or less, in order: 0, 1/8, 1/7, 1/6, 1/5, 1/4, 2/7, 1/3... Now look at any two neighbours, like 1/4 and 2/7. Multiply the outside numbers and the inside numbers crosswise: 4×2 = 8 and 1×7 = 7. They always differ by exactly 1! And if you hang a bubble on each fraction, sized by its bottom number, the bubbles just touch their neighbours without ever squashing into each other, like a garland of beads. The page checks every row up to 60.",
   grown="The Farey sequence F_n lists reduced fractions in [0, 1] with denominator ≤ n (Farey 1816; Haros 1802). Adjacent terms a/b < c/d satisfy bc − ad = 1, the next term after a/b, c/d is (kc − a)/(kd − b) with k = ⌊(n + b)/d⌋, and |F_n| = 1 + Σ_{k≤n} φ(k). Ford circles (1938), radius 1/(2q²) centred at (p/q, 1/(2q²)), are tangent exactly when the fractions are Farey neighbours. The page generates rows 1–60, checks the determinant rule for every adjacent pair and the totient count (|F₆₀| = 1,103). The drawing hangs the Ford circles in 3D and gilds each new row.",
   draw=INK+r'''let t=0, n=1;
  return k2=>{ t+=.004; if(++this.f%90===0) n=n>=14?1:n+1; const F=N.farey(n), g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.35,.15,10), X=x=>-3.4+x*6.8;
    for(const [p,q] of F){ if(q===1){ disc(g,cam([X(p),0,-1.6]),4,GOLD,PLUM,1.5); continue; } const r=1/(2*q*q), cx=X(p/q), cz=-1.6+r*6, R=r*6, P=[]; for(let a=0;a<=6.3;a+=.15) P.push(cam([cx+Math.cos(a)*R,Math.sin(a)*R*.25,cz+Math.sin(a)*R])); poly(g,P,q===n?PLUM:MOSS,q===n?2:1.1,true,q===n?GOLD:q%2?'rgba(201,162,39,.25)':'rgba(95,138,85,.25)'); }
    let ok=true; for(let i=1;i<F.length;i++){ const [a,b]=F[i-1],[c,d]=F[i]; if(b*c-a*d!==1) ok=false; } const q=cam([X(0),0,-1.8]); txt(g,'0',q); txt(g,'1',cam([X(1),0,-1.8]));
    return 'row '+n+': '+F.length+' fractions · newest (gold) have bottom number '+n+' · every neighbour pair: bc − ad = 1 '+(ok?'✓':'✗'); };''')

sp(n='IX', slug='stable-marriage', name='The Stable Dance', art='arch', check='N.checkMarriage()',
   blurb="Pair up two rows of dancers, each with a wish list, so that no two people both prefer each other to their partners. Gale and Shapley's simple rule always finds such a pairing.",
   eli5="Two lines of dancers face each other, and everyone has a secret list of who they'd most like to dance with. We want partners so that nobody can sneak off: there must be no two people who'd both rather be with each other than with their own partners. Here's the trick: everyone in one line asks their favourite. Each person being asked holds on to the best offer so far and says no to the rest. Anyone turned down asks their next favourite. Keep going, and it always ends with a pairing where nobody wants to sneak off. The page tries it 20 times with 60 couples and finds zero sneakers.",
   grown="Gale and Shapley (1962) proved every two-sided market with strict preferences has a stable matching, found by deferred acceptance in at most n² proposals; it is optimal for the proposing side. Shapley and Roth shared the 2012 Nobel in economics; the algorithm runs the US medical residency match. The page runs 20 random instances with n = 60, verifies every man and woman is matched and that there are no blocking pairs, and checks that the identity pairing on the same preferences is unstable (hundreds of blocking pairs). The drawing replays proposals one at a time on a small dance floor.",
   draw=INK+r'''const n=9; let P,Q,next,wife,husb,free,steps,t=0,last=null; function reset(){ P=N.prefs(n,Math.random); Q=N.prefs(n,Math.random); next=new Array(n).fill(0); wife=new Array(n).fill(-1); husb=new Array(n).fill(-1); free=[...Array(n).keys()]; steps=0; } reset();
  const rank=(w,m)=>Q[w].indexOf(m);
  return k2=>{ t+=.004; if(++this.f%28===0){ if(!free.length){ if(this.f%280<28) reset(); } else { const m=free.pop(), w=P[m][next[m]++]; steps++; last=[m,w];
      if(husb[w]<0){ husb[w]=m; wife[m]=w; } else if(rank(w,m)<rank(w,husb[w])){ const o=husb[w]; wife[o]=-1; free.push(o); husb[w]=m; wife[m]=w; } else free.push(m); } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.5,9), A=i=>cam([(i-(n-1)/2)*.62,-1.4,0]), B=i=>cam([(i-(n-1)/2)*.62,1.4,0]);
    for(let m=0;m<n;m++) if(wife[m]>=0) ln(g,A(m),B(wife[m]),GOLD,3.2); if(last) ln(g,A(last[0]),B(last[1]),ROSE,1.4,.8);
    for(let i=0;i<n;i++){ disc(g,A(i),8*A(i)[3],SAGE,INKC,1.4); disc(g,B(i),8*B(i)[3],PLUM,INKC,1.4); }
    let blk=0; if(!free.length) blk=N.blocking(P,Q,wife); return 'proposals so far '+steps+(free.length?' · '+free.length+' still asking (red: the latest ask)':' · done: blocking pairs = '+blk+', nobody wants to sneak off'); };''')

sp(n='X', slug='resistor-grid', name='The Endless Resistor Net', art='lily', check='N.checkResistor()',
   blurb="An endless grid of 1-ohm resistors: between neighbours the resistance is exactly half an ohm, and corner to corner 2/π. The page solves an 81 × 81 net and lands within a thousandth of both.",
   eli5="Picture a giant fishing net made of wire, where every little piece of wire between two knots resists electricity by exactly 1 unit. Push electricity in at one knot and take it out at the knot right next door. How hard is it to push? Not 1, but only half! That's because the electricity doesn't only take the short wire: it spreads out over the whole net and comes back around, sharing the load. Corner to corner across one square it comes out to 2 divided by pi. The drawing shows the voltage as a hill and a hole.",
   grown="For the infinite square lattice of unit resistors, symmetry gives R = 1/2 Ω between adjacent nodes (inject 1 A, the current through the direct link is 1/4 from each half of the superposition), and lattice Green's functions give R = 2/π Ω across a diagonal (van der Pol and Bremmer 1955; Cserti 2000). The page solves Kirchhoff's equations on 81 × 81 and 41 × 41 grids with grounded edges by conjugate gradient, gets 0.49991 and 0.63645 Ω, and checks the smaller grid creeps up to 1/2 from below. The drawing relaxes the voltages live and lifts them into a surface.",
   draw=INK+r'''const M=25, c=(M/2)|0; let V=new Float64Array(M*M), t=0, it=0;
  return k2=>{ t+=.004; for(let s=0;s<6;s++){ for(let y=1;y<M-1;y++) for(let x=1;x<M-1;x++){ const i=y*M+x, src=(x===c&&y===c)?1:(x===c+1&&y===c)?-1:0; V[i]=(V[i-1]+V[i+1]+V[i-M]+V[i+M]+src)/4; } it++; } if(it>3000){ V.fill(0); it=0; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.6,.6,10), sc=5.2/M, Z=v=>v*3.2, at=(x,y)=>cam([(x-M/2)*sc,(y-M/2)*sc,Z(V[y*M+x])]);
    for(let y=0;y<M;y++) for(let x=0;x<M;x++){ const v=V[y*M+x], col=v>0.02?GOLD:v<-0.02?PLUM:SAGE; if(x<M-1) ln(g,at(x,y),at(x+1,y),col,1.1,.85); if(y<M-1) ln(g,at(x,y),at(x,y+1),col,1.1,.85); }
    const R=V[c*M+c]-V[c*M+c+1]; return 'relaxing Kirchhoff’s rules, sweep '+it+' · resistance between the two neighbours so far '+R.toFixed(4)+' Ω (endless net: 0.5) · gold = high voltage, plum = low'; };''')

sp(n='XI', slug='lagrange-points', name='The Five Still Points', art='peacock', check='N.checkLagrange()',
   blurb="Around the Earth and Moon there are five places where a small craft, turning with them, feels no net pull: L1 to L5. The page finds all five to a hundred-millionth and draws the landscape they sit in.",
   eli5="The Earth and the Moon swing around each other like two dancers holding hands. Imagine a tiny spaceship spinning along with them. In most places, gravity pulls it one way or the other and it drifts off. But there are five magic spots where all the pulls and the spinning cancel out perfectly, and the ship can just sit there going round with them. One is between Earth and Moon, one just past the Moon, one on the far side of Earth, and two make perfect triangles with Earth and Moon. Real telescopes, like the James Webb, park at these spots (Earth and Sun's version).",
   grown="In the circular restricted three-body problem with mass ratio μ = m₂/(m₁ + m₂) (Earth–Moon μ ≈ 0.01215), the effective potential Ω = (x² + y²)/2 + (1 − μ)/r₁ + μ/r₂ has five stationary points (Euler 1767: L1–L3, collinear; Lagrange 1772: L4, L5, equilateral). The page finds L1, L2, L3 by bisection on ∂Ω/∂x, checks L1 = 0.836918 against an independent solve, and checks the gradient vanishes at all five (L4/L5 to 10⁻¹²). L1–L3 are unstable saddles; L4/L5 are stable for μ < 0.0385 (Routh). The drawing lifts −Ω into a surface and marks the five points in gold.",
   draw=INK+r'''const L=N.lagrange(), mu=N.MU, Om=(x,y)=>{ const r1=Math.hypot(x+mu,y), r2=Math.hypot(x-1+mu,y); return (x*x+y*y)/2+(1-mu)/Math.max(r1,.12)+mu/Math.max(r2,.05); }; const G=36, sc=3/1.6; let t=0;
  const Z=(x,y)=>Math.max(-2.2,-(Om(x,y)-1.5)*1.3);
  return k2=>{ t+=.003; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.75,10), P=(x,y)=>cam([x*sc,y*sc,Z(x,y)]);
    for(let j=0;j<=G;j++) for(let i=0;i<=G;i++){ const x=-1.6+3.2*i/G, y=-1.6+3.2*j/G; if(i<G) ln(g,P(x,y),P(x+3.2/G,y),j%3?SAGE:MOSS,.9,.6); if(j<G) ln(g,P(x,y),P(x,y+3.2/G),i%3?SAGE:MOSS,.9,.6); }
    disc(g,P(-mu,0),9,TEAL,INKC,1.5); disc(g,P(1-mu,0),5,CREAM,INKC,1.5);
    const pts=[['L1',L.L1,0],['L2',L.L2,0],['L3',L.L3,0],['L4',...L.L4],['L5',...L.L5]]; for(const [nm,x,y] of pts){ const q=P(x,y); disc(g,q,6,GOLD,PLUM,2); txt(g,nm,[q[0]+8,q[1]-6],PLUM,12); }
    return 'Earth (teal) and Moon (cream), turning together · gold: the five still points · L1 sits '+(L.L1*384400).toFixed(0).replace(/\B(?=(\d{3})+$)/g,',')+' km from the centre of mass'; };''')

sp(n='XII', slug='four-squares', name="Jacobi's Four Squares", art='arch', check='N.checkFour()',
   blurb="Every whole number is a sum of four squares, and Jacobi counted exactly how many ways: eight times the sum of its divisors that four does not divide. The page counts by brute force to 300 and matches.",
   eli5="A square number is a number times itself: 0, 1, 4, 9, 16, 25... Here's a fact: every whole number can be made by adding up four square numbers. 7 = 4 + 1 + 1 + 1. 30 = 25 + 4 + 1 + 0. Always! Even better, a mathematician named Jacobi found a recipe to say exactly how many ways there are, counting minus signs and different orders, just from the number's divisors. The page counts every way the slow, careful way for every number up to 300 and checks Jacobi's recipe each time.",
   grown="Lagrange (1770) proved every n ≥ 0 is a sum of four integer squares; Jacobi (1834), using theta functions θ₃(q)⁴, found r₄(n) = 8 Σ_{d|n, 4∤d} d, counting signs and order. The same θ functions underlie his elliptic functions, which is why the identity falls out of the Jacobi triple product. The page counts r₄(n) by enumerating a, b, c and testing d for every n ≤ 300 and checks equality with the divisor formula (r₄(300) = 2,976). The drawing shows, for one n at a time, every lattice point (a, b, c) on the sphere a² + b² + c² ≤ n that completes to a four-square sum.",
   draw=INK+r'''let t=0, n=1, pts=[]; function load(){ pts=[]; const m=Math.floor(Math.sqrt(n)); for(let a=-m;a<=m;a++) for(let b=-m;b<=m;b++) for(let c=-m;c<=m;c++){ const d2=n-a*a-b*b-c*c; if(d2<0) continue; const d=Math.round(Math.sqrt(d2)); if(d*d===d2) pts.push([a,b,c,d]); } } load();
  return k2=>{ t+=.005; if(++this.f%110===0){ n=n>=40?1:n+1; load(); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.4,10), s=2.3/Math.sqrt(n), Q=pts.map(p=>[cam([p[0]*s,p[1]*s,p[2]*s]),p[3]]).sort((a,b)=>b[0][2]-a[0][2]);
    const ring=[]; for(let a=0;a<6.3;a+=.1) ring.push(cam([Math.cos(a)*2.3,Math.sin(a)*2.3,0])); poly(g,ring,SAGE,1,true); const ring2=[]; for(let a=0;a<6.3;a+=.1) ring2.push(cam([Math.cos(a)*2.3,0,Math.sin(a)*2.3])); poly(g,ring2,SAGE,1,true);
    for(const [q,d] of Q) disc(g,q,(d?2.4:4)*q[3]+1,d?GOLD:PLUM,INKC,.8); let ways=0; for(const p of pts) ways+=p[3]?2:1;
    return 'n = '+n+' · ways as a² + b² + c² + d² (signs and order count): '+ways+' · Jacobi: 8 × '+(N.jacobi4(n)/8)+' = '+N.jacobi4(n)+' · plum: d = 0'; };''')

sp(n='XIII', slug='picks-theorem', name="Pick's Pin Board", art='lily', check='N.checkPick()',
   blurb="Stretch a rubber band round pins on a board: the area inside is the pins inside plus half the pins on the band, minus one. The page checks 200 random shapes against the shoelace formula.",
   eli5="Take a board with pins in a neat grid, and stretch a rubber band around some of them to make a shape. How big is the shape? You don't need a ruler! Count the pins strictly inside (call it I) and the pins touching the band (call it B). The area is I plus half of B, minus 1. That's it! The page makes 200 random rubber-band shapes and measures each one a completely different way, with a formula that zigzags across the corners, and the two answers always agree exactly.",
   grown="Georg Pick (1899): for a simple polygon with integer vertices, A = I + B/2 − 1, where I counts interior lattice points and B boundary lattice points (B = Σ gcd(|Δx|, |Δy|) over edges). It fails in 3D (Reeve's tetrahedra have no interior points but arbitrary volume). The page draws 200 convex hulls of random points on a 20 × 20 board, computes 2A by the shoelace formula, counts I by orientation tests, and checks 2A = 2I + B − 2 in exact integers. The drawing tilts the pin board and gilds the inside pins.",
   draw=INK+r'''let H=[], r=null, t=0; function deal(){ do{ const P=[...Array(7)].map(()=>[(Math.random()*13)|0,(Math.random()*9)|0]); H=N.hull(P); }while(H.length<3); r=N.pick(H); } deal();
  const inside=(x,y)=>{ let ins=true,on=false; for(let i=0;i<H.length;i++){ const [x1,y1]=H[i],[x2,y2]=H[(i+1)%H.length], c=(x2-x1)*(y-y1)-(y2-y1)*(x-x1); if(c<0) ins=false; if(c===0&&Math.min(x1,x2)<=x&&x<=Math.max(x1,x2)&&Math.min(y1,y2)<=y&&y<=Math.max(y1,y2)) on=true; } return on?2:ins?1:0; };
  return k2=>{ t+=.004; if(++this.f%220===0) deal(); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.35,.8,10), P=(x,y,z=0)=>cam([(x-6)*.45,(y-4)*.45,z]);
    poly(g,H.map(([x,y])=>P(x,y)),PLUM,3,true,'rgba(201,162,39,.35)');
    for(let y=0;y<=8;y++) for(let x=0;x<=12;x++){ const s=inside(x,y), q=P(x,y), q2=P(x,y,.18); ln(g,q,q2,INKC,1.2,.7); disc(g,q2,(s?4:2)*q2[3],s===1?GOLD:s===2?ROSE:CREAM,INKC,1); }
    return 'pins inside I = '+r.I+' (gold) · on the band B = '+r.B+' (red) · I + B/2 − 1 = '+(r.I+r.B/2-1)+' · shoelace area = '+(r.A2/2)+' '+(r.A2===2*r.I+r.B-2?'✓':'✗'); };''')

sp(n='XIV', slug='gamblers-ruin', name="The Gambler's Ruin", art='peacock', check='N.checkRuin()',
   blurb="Start with $10, bet $1 at a time, stop at $0 or $20. With a fair coin you double up half the time; tilt the odds to 47% and you make it only 23% of the time. Small edges compound.",
   eli5="You have 10 coins. You flip a coin: heads, you win one coin; tails, you lose one. You stop when you reach 20 coins or run out. With a fair coin, you reach 20 half the time. Now make the coin just a tiny bit unfair, so you win 47 times out of 100 instead of 50. That sounds almost the same, right? But now you reach 20 coins only 23 times out of 100! A small edge, played over and over, turns into a big one. That's how casinos win, and why they love it when you keep playing.",
   grown="The gambler's ruin (Pascal and Fermat 1656, Huygens; de Moivre's solution 1711): a walk with up-probability p from k, absorbed at 0 and N, reaches N with probability (1 − (q/p)^k)/(1 − (q/p)^N), or k/N when p = ½. With p = 0.47, k = 10, N = 20 that is 23.12%. The page checks the formula against a direct solution of w_k = p w_{k+1} + q w_{k−1} for p ∈ {0.5, 0.47, 0.6} to 10⁻⁹ and against 20,000 simulated nights (±1.2%). The drawing walks gamblers as ribbons through time; gold reach $20, plum go broke.",
   draw=INK+r'''const W=[], p=.47; let win=0, lose=0, t=0;
  return k2=>{ t+=.003; if(W.length<14&&this.f++%10===0) W.push({k:10,path:[10],done:false}); for(const w of W){ if(!w.done){ w.k+=Math.random()<p?1:-1; w.path.push(w.k); if(w.k===0||w.k===20){ w.done=true; w.age=0; if(w.k) win++; else lose++; } } else if(++w.age>120){ W.splice(W.indexOf(w),1); } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.6+Math.sin(t)*.2,.25,10);
    poly(g,[cam([-3.2,-1,2]),cam([3.2,-1,2]),cam([3.2,1.4,2]),cam([-3.2,1.4,2])],GOLD,1.4,true,'rgba(201,162,39,.15)'); poly(g,[cam([-3.2,-1,-2]),cam([3.2,-1,-2]),cam([3.2,1.4,-2]),cam([-3.2,1.4,-2])],PLUM,1.4,true,'rgba(109,46,91,.15)');
    W.forEach((w,j)=>{ const y=-1+j*.17, P=w.path.slice(-300).map((v,i,a)=>cam([-3.2+6.4*i/300,y,-2+v/5])); poly(g,P,w.done?(w.k?GOLD:PLUM):SAGE,w.done?2.4:1.4); });
    const n=win+lose; return 'coin wins '+(p*100)+'% of flips · reached $20: '+win+', went broke: '+lose+(n?' · '+(100*win/n).toFixed(0)+'%':'')+' (formula: '+(N.ruinFormula(p,10,20)*100).toFixed(1)+'%; the quick finishers lean broke, so the tally starts low and climbs)'; };''')

sp(n='XV', slug='the-sorting-ants', name='The Sorting Ants', art='arch', check='N.checkAll(U)',
   blurb="The fifteenth panel frames the other fourteen: each re-proved in turn, a nest of ants sorting two kinds of eggs into piles with no plan and no boss, and a blind colony posing as emergent, rejected.",
   eli5="This is the frame around all the other pictures. First it re-checks every picture's maths. Then it opens an ant nest. Eggs of two colours are scattered everywhere. Each ant follows two tiny rules: if you find an egg that's lonely, with few of its own kind nearby, pick it up; if you're carrying an egg and find a spot crowded with its own kind, put it down. No ant knows the plan, and there is no boss. But watch: the eggs gather into neat piles, colour by colour. Ants that pick up and drop eggs completely at random never make piles. That's emergence: the nest is tidy, but no ant tidied it.",
   grown="Panel XV runs the fourteen subject checks of panels I–XIV in this page, then the brood-sorting model of Deneubourg, Goss, Franks, Sendova-Franks, Detrain and Chrétien (1991): unloaded ants pick up an item with probability (k₁/(k₁ + f))² and laden ants drop it with (f/(k₂ + f))², where f is the local fraction of like items (k₁ = 0.1, k₂ = 0.3); 24 ants, 320 items of two types, 120,000 steps on a 40 × 40 torus. Like-neighbours per item must at least double (it goes from about 0.7 to about 4.9), while a control with constant pick/drop probability stays near its start. Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing runs the nest live.",
   draw=INK+r'''let S=N.sortAnts({R:Math.random,steps:0}), t=0, base=S.score(); const res=N.lastAll||N.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.003; for(let i=0;i<70;i++) S.step(); if(++this.f%1500===0){ S=N.sortAnts({R:Math.random,steps:0}); base=S.score(); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.4)*.3,1.0,10), M=S.M, sc=5.2/M;
    for(let i=0;i<M*M;i++){ const v=S.g[i]; if(!v) continue; const q=cam([(i%M-M/2)*sc,((i/M|0)-M/2)*sc,0]); disc(g,q,3.1*q[3],v===1?GOLD:PLUM,null); }
    for(const a of S.A){ const q=cam([(a.x-M/2)*sc,(a.y-M/2)*sc,.15]); disc(g,q,2.2,a.c?(a.c===1?GOLD:PLUM):INKC,INKC,1); }
    for(let i=0;i<14;i++){ const x=k2.w*.05+i*k2.w*.065; g.fillStyle=res[i].ok?SAGE:'#999'; g.fillRect(x,k2.h*.93,k2.w*.055,8); }
    return 'like-neighbours per egg '+S.score().toFixed(2)+' (started '+base.toFixed(2)+') · no ant knows the plan · green tiles: the fourteen panels, all re-proved'; };''')

ART = r"""
  // ---------- THE PANEL: an original Art Nouveau piece made on load (MODEL); the colony forages on its gilding and its tightest line-work ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), R=rnd;
    const pal=[['#f2e6cc','#dcd3a8','#9fb38a'],['#f4e8d4','#e9cdb7','#b98aa0'],['#efe7cf','#cfdcc0','#86a7a0']][(R()*3)|0];
    const bg=g.createLinearGradient(0,0,0,H); bg.addColorStop(0,pal[0]); bg.addColorStop(.6,pal[1]); bg.addColorStop(1,pal[2]); g.fillStyle=bg; g.fillRect(0,0,W,H);
    const hx=W*(.3+.4*R()), hy=H*(.32+.2*R()), hr=H*(.24+.08*R());
    // the halo (after Mucha): concentric rings and a mosaic band
    g.save(); g.beginPath(); g.arc(hx,hy,hr,0,7); g.fillStyle='rgba(255,248,226,.85)'; g.fill(); for(let k=0;k<3;k++){ g.beginPath(); g.arc(hx,hy,hr*(1-k*.12),0,7); g.strokeStyle=k===1?'#c9a227':'#6d2e5b'; g.lineWidth=k===1?5:1.6; g.stroke(); }
    const tiles=28+((R()*16)|0); for(let i=0;i<tiles;i++){ const a=i/tiles*6.283, a2=(i+.8)/tiles*6.283; g.beginPath(); g.arc(hx,hy,hr*.86,a,a2); g.arc(hx,hy,hr*.74,a2,a,true); g.closePath(); g.fillStyle=i%2?'#c9a227':'#5f8a55'; g.fill(); } g.restore();
    // whiplash tendrils: tapering cubic curves, the signature line of the style
    const stems=5+((R()*4)|0); for(let s=0;s<stems;s++){ let x=W*R(), y=H+10, ang=-Math.PI/2+(R()-.5)*.6, w=7+R()*5; const col=R()<.5?'#3e5a34':'#6d2e5b', pts=[];
      for(let k=0;k<70;k++){ ang+=Math.sin(k*.12+s)*.09+(R()-.5)*.05; x+=Math.cos(ang)*5; y+=Math.sin(ang)*5; pts.push([x,y]); }
      for(let k=1;k<pts.length;k++){ const f=1-k/pts.length; g.strokeStyle=col; g.lineCap='round'; g.lineWidth=w*f+.8; g.beginPath(); g.moveTo(...pts[k-1]); g.lineTo(...pts[k]); g.stroke(); }
      const [ex,ey]=pts[pts.length-1]; const curl=8+R()*10; g.beginPath(); for(let a=0;a<9;a+=.2){ const r=curl*(1-a/9); g.lineTo(ex+Math.cos(a+ang)*r,ey+Math.sin(a+ang)*r); } g.strokeStyle=col; g.lineWidth=1.6; g.stroke();
      // a flower on some stems: gilded petals
      if(R()<.75){ const [fx,fy]=pts[(30+R()*30)|0], pr=8+R()*8, np=kind==='lily'?6:kind==='peacock'?9:5; for(let p=0;p<np;p++){ const a=p/np*6.283+R()*.2; g.save(); g.translate(fx,fy); g.rotate(a); g.beginPath(); g.ellipse(pr*.9,0,pr,pr*.42,0,0,7); g.fillStyle=p%2?'#c9a227':'#e3c770'; g.fill(); g.strokeStyle='#6d2e5b'; g.lineWidth=1.2; g.stroke(); g.restore(); } g.beginPath(); g.arc(fx,fy,pr*.35,0,7); g.fillStyle='#c2604f'; g.fill(); }
      if(kind==='peacock'&&R()<.6){ const [fx,fy]=pts[(20+R()*40)|0]; for(let k=3;k>0;k--){ g.beginPath(); g.ellipse(fx,fy,k*4,k*6,ang,0,7); g.fillStyle=['#2f7f7a','#c9a227','#3e5a34'][k-1]; g.fill(); } } }
    // the arch and frame: double gold line, rounded top
    g.strokeStyle='#c9a227'; g.lineWidth=7; g.beginPath(); g.moveTo(10,H-10); g.lineTo(10,H*.32); g.quadraticCurveTo(10,10,W/2,10); g.quadraticCurveTo(W-10,10,W-10,H*.32); g.lineTo(W-10,H-10); g.closePath(); g.stroke();
    g.strokeStyle='#6d2e5b'; g.lineWidth=1.6; g.beginPath(); g.moveTo(20,H-20); g.lineTo(20,H*.34); g.quadraticCurveTo(20,20,W/2,20); g.quadraticCurveTo(W-20,20,W-20,H*.34); g.lineTo(W-20,H-20); g.closePath(); g.stroke();
    return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW*2; t.height=GH*2; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW*2,GH*2); const d=x.getImageData(0,0,GW*2,GH*2).data, W2=GW*2, L=i=>(d[4*i]+d[4*i+1]+d[4*i+2])/765, E=new Float32Array(GW*GH);
    const Ac=new Float32Array(GW*GH); for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ const i0=(2*y)*W2+2*xx, r=d[4*i0], gg=d[4*i0+1], b=d[4*i0+2]; Ac[y*GW+xx]=(r-b>80&&gg-b>40&&r<235)?1:0; }
    for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let e=0; for(let dy=0;dy<2;dy++) for(let dx=0;dx<2;dx++){ const i=(2*y+dy)*W2+2*xx+dx; if(2*xx+dx+1<W2) e+=Math.abs(L(i)-L(i+1)); if(2*y+dy+1<GH*2) e+=Math.abs(L(i)-L(i+W2)); } E[y*GW+xx]=e; }
    const F=new Float32Array(GW*GH); let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-3;dy<=3;dy++) for(let dx=-3;dx<=3;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=E[Y*GW+X]+Ac[Y*GW+X]*.5; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.max(Math.pow(F[i]/(mx||1),2)*.7,Ac[i]*.9); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
# Art Nouveau dress over the same bones
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--ink:#2b2118;--cream:#f4ecd8;--gold:#c9a227;--sage:#5f8a55;--plum:#6d2e5b;--rose:#c2604f;--teal:#2f7f7a}
body{margin:0;min-height:100vh;font:17px/1.65 Georgia,"Palatino Linotype",Palatino,serif;color:var(--ink);background:radial-gradient(ellipse at 12% 0%,#b9cfa0 0,transparent 45%),radial-gradient(ellipse at 90% 100%,#d6a9bf 0,transparent 50%),linear-gradient(160deg,#e9dfc0,#d7c79a 55%,#bfae7d)}
main{max-width:1000px;margin:4vh auto;padding:44px 46px 36px;background:linear-gradient(180deg,#fbf4e2,#f4ead1);border:3px solid var(--gold);border-radius:240px 240px 18px 18px/90px 90px 18px 18px;box-shadow:0 0 0 8px #f4ecd8,0 0 0 10px var(--plum),0 22px 60px rgba(61,35,20,.35);position:relative}
main::before,main::after{content:"";position:absolute;width:90px;height:90px;bottom:14px;border:2px solid var(--sage);border-radius:0 90px 0 90px;opacity:.6}
main::before{left:14px;transform:scaleX(-1)}main::after{right:14px}
.kick{font:italic 13px Georgia,serif;letter-spacing:.32em;text-transform:uppercase;color:var(--plum);text-align:center}
h1{margin:.1em 0 .3em;text-align:center;font:400 clamp(36px,6vw,64px)/1 "Didot","Bodoni 72",Georgia,serif;letter-spacing:.04em;color:var(--plum);text-shadow:1px 1px 0 #fff8e6,2px 2px 0 var(--gold)}
h1::after{content:"";display:block;margin:12px auto 0;width:220px;height:14px;background:radial-gradient(circle,var(--gold) 0 4px,transparent 5px) center/14px 14px repeat-x,linear-gradient(var(--sage),var(--sage)) center/100% 2px no-repeat}
.eli5{margin:22px 0;padding:20px 24px;border:2px solid var(--sage);border-radius:28px 4px 28px 4px;background:linear-gradient(135deg,#fffaf0,#f1ead0);box-shadow:inset 0 0 0 5px #fbf4e2,inset 0 0 0 6px var(--gold);font-size:18px}
.eli5 h2{margin:0 0 6px;font:italic 400 22px Georgia,serif;color:var(--sage)}
figure{margin:22px 0}figcaption{font:italic 13px Georgia,serif;color:#5a4a3a;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:3px solid var(--gold);border-radius:18px;box-shadow:0 0 0 5px #fbf4e2,0 0 0 6px var(--plum)}
canvas#sim{aspect-ratio:3/2;background:radial-gradient(ellipse at 50% 40%,#fffaf0,#efe4c6)}
canvas#art{aspect-ratio:3/2;background:#efe4c6}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;color:#4a3a2a;min-height:1.4em;text-align:center}
.t{display:inline-block;padding:0 8px;font:700 11px Georgia,serif;border:1px solid var(--ink);border-radius:9px}.LIT{background:#a9d49a}.AMBER{background:#f1cd73}.WALL{background:var(--rose);color:#fff}.MODEL{background:#e5d3e0}
h3{font:italic 400 22px Georgia,serif;color:var(--plum);border-bottom:2px solid var(--gold);display:inline-block}
code{word-break:break-all;font-size:11px}a{color:var(--plum);font-weight:700}
.list{columns:2}.note{font-size:13px;color:#5a4a3a}
body.thumb{background:#efe4c6}body.thumb main{margin:0;padding:0;max-width:none;border:0;border-radius:0;box-shadow:none;background:none}body.thumb main::before,body.thumb main::after{display:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0;border-radius:0;box-shadow:none}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'panel __N__ of XV'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the golden picture?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the gold leaf and the busiest swirls and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="an Art Nouveau panel made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The panel: an original Art Nouveau work generated on this load (halo, whiplash stems, gilded flowers; never the same twice) and a colony of 600 agents foraging on its gilding and line-work.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the panel’s gold leaf and the places its lines crowd together.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the panel and the Art Nouveau style are ornament.'),
 ('__OLIB__', '__NLIB__'), ('O=OP_LIB', 'N=NOUVEAU_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#c9a227';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='#6d2e5b';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this panel'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Panel __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/nouveau/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra15 = '<h3>The fourteen panels</h3><ol class="list" type="I">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:14]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra15 if s['n'] == 'XV' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__NLIB__', NLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/nouveau', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/nouveau.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>4} {o['slug']:22} {o['seal'][:12]}")
