# The bone wing: ten spheres on bone grounds with neon orange and purple. Same contract as every sphere:
# self-contained page, seal = sha256(name|slug|blurb) recomputed on load, a LIT check that throws, .dlw written if missing.
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
BLIB = open('/home/claude/mayhem/bonelib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=BONE_LIB;", '')
PAGE = open('/home/claude/mayhem/bone_page.tmpl', encoding='utf-8').read()
NEON = r"const neon=(s,a=1,l=50)=>`hsla(${388-108*Math.max(0,Math.min(1,s))},100%,${l}%,${a})`; const glow=(g,c,b)=>{ g.shadowColor=c; g.shadowBlur=b; };"
S = []
def sp(**k): S.append(k)

sp(slug='lissajous-lantern', name='The Lissajous Lantern', theme='Knots', check='B.checkLissajous()', tilt=False,
   blurb='Three pendulums swinging 3, 4 and 7 times per beat trace a closed knot in space; a bead of light runs the lantern wire forever.',
   eli5="Hang three swings that each go back and forth at a different speed: one swings 3 times, one 4 times, one 7 times in the same moment. Tie a pen to all three at once and it draws a loop in the air that comes back exactly to where it started, but tangled up like a knot. It never bumps into itself, so if it were string you couldn't untangle it without cutting. The glowing bead is the pen.",
   grown="The curve is (cos(3t + 0.7), cos(4t + 0.2), cos 7t) for t in [0, 2π]. Because 3, 4 and 7 are pairwise coprime it closes exactly at 2π and at no shorter period, and with these phases it never meets itself, so it is a Lissajous knot. The page proves closure, the absence of an early return at 2π/2, 2π/3, 2π/4 and 2π/7, and the minimum gap between non-neighbouring points.",
   stamp='closure and the no-touching gap proved on load',
   draw=NEON+r'''const N=900, P=[...Array(N+1)].map((_,i)=>B.lis(B.TAU*i/N)); let t=0;
  return k=>{ t+=.004; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t*.6,.45+Math.sin(t*.4)*.2,7.5), Q=P.map(p=>cam([p[0]*2.4,p[1]*2.4,p[2]*2.4]));
    const seg=[]; for(let i=0;i<N;i++) seg.push([ (Q[i][2]+Q[i+1][2])/2, i]); seg.sort((a,b)=>b[0]-a[0]);
    for(const [d,i] of seg){ const s=i/N, w=2.2+3*(1-(d+3)/6); g.strokeStyle=neon(s,.9); g.lineWidth=Math.max(1,w); glow(g,neon(s,.8),8); g.beginPath(); g.moveTo(Q[i][0],Q[i][1]); g.lineTo(Q[i+1][0],Q[i+1][1]); g.stroke(); }
    const b=(t*90)%N|0, q=Q[b]; glow(g,'#ff6a00',26); g.fillStyle='#fff7e8'; g.beginPath(); g.arc(q[0],q[1],7,0,7); g.fill(); g.shadowBlur=0;
    return 'bead at t = '+(B.TAU*b/N).toFixed(2)+' of 2π · frequencies 3 : 4 : 7'; };''')

sp(slug='hopf-rings', name='The Hopf Fibration', theme='Knots', check='B.checkHopf()', tilt=False,
   blurb='Every point of a sphere becomes a circle in four dimensions; projected back into ours, the circles nest into linked rings, any two of them linked exactly once.',
   eli5="Imagine a ball, like a globe. Now imagine every single dot on the globe is secretly a hula hoop in a bigger, invisible world. When we squash that invisible world down so we can see it, the hoops show up as rings all threaded through each other, like a magic chain. The rule is amazing: pick any two hoops and they're always hooked together exactly once. Hoops from dots near the top of the globe are orange; hoops from near the bottom are purple.",
   grown="The Hopf map S³ → S² sends (z₀, z₁) to (2 z₀ z̄₁, |z₀|² − |z₁|²). The preimage of each point of S² is a great circle in S³, and stereographic projection into R³ turns those circles into round circles filling nested tori. The page proves that every drawn fiber stays on S³, maps back to its own point of S² (to 10⁻¹²), and that the Gauss linking integral of every pair of fibers is ±1.",
   stamp='fibers on S³, the Hopf map, and linking number 1 proved on load',
   draw=NEON+r'''const lat=[.45,.85,1.25,1.65,2.0], F=[]; lat.forEach((th,li)=>{ const n=li===0?6:10; for(let j=0;j<n;j++){ const ph=B.TAU*j/n+li*.3; F.push({s:li/(lat.length-1),pts:B.fiber(th,ph,140).map(B.stereo)}); } }); let t=0;
  return k=>{ t+=.003; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t,.5+.25*Math.sin(t*.7),9);
    const lines=[]; for(const f of F){ const Q=f.pts.map(p=>cam([p[0]*.7,p[1]*.7,p[2]*.7])); for(let i=0;i<Q.length-1;i++) lines.push([(Q[i][2]+Q[i+1][2])/2,Q[i],Q[i+1],f.s]); }
    lines.sort((a,b)=>b[0]-a[0]); for(const [d,a,b,s] of lines){ const near=Math.max(0,Math.min(1,(3-d)/6)); g.strokeStyle=neon(s,.35+.6*near); g.lineWidth=.8+2.2*near; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); }
    return F.length+' fibers from 5 latitudes · any two link exactly once'; };''')

sp(slug='chladni-plate', name='The Chladni Plate', theme='Waves', check='B.checkChladni()', tilt=False,
   blurb='A square plate rings in one of its pure tones; sand dances off the moving parts and settles along the still lines, drawing the tone.',
   eli5="Sprinkle sand on a thin metal plate and play a note on it with a violin bow. The plate wobbles, but not everywhere: some lines across it stay perfectly still. The sand bounces off the wobbly parts and piles up on the still lines, making a pattern. Each note makes its own pattern. Here the plate (purple and orange) is shown wobbling in 3D, and the dark grains are the sand finding the still lines.",
   grown="The surface is u(x, y) = cos nπx · cos mπy − cos mπx · cos nπy, a standing-wave mode of the square with free edges (zero slope at the boundary), oscillating as u·cos ωt. The nodal set u = 0 is where Chladni's sand collects; the diagonal is always part of it because u is antisymmetric. The page proves ∇²u = −π²(n² + m²)u, the free-edge condition and the antisymmetry for three modes before drawing.",
   stamp='Helmholtz equation, free edges and antisymmetry proved on load',
   draw=NEON+r'''const modes=[[1,4],[2,5],[3,7],[1,6],[4,7]]; let mi=0, t=0, sand=[]; const G=34;
  function newSand(){ const [n,m]=modes[mi]; sand=[]; for(let i=0;i<9000&&sand.length<1400;i++){ const x=rnd(), y=rnd(); if(Math.abs(B.chl(x,y,n,m))<.05) sand.push([x,y]); } } newSand();
  return k=>{ t+=.05; if(t>40){ t=0; mi=(mi+1)%modes.length; newSand(); } const [n,m]=modes[mi], A=Math.cos(t*2.2)*.55, g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.7+Math.sin(t*.02)*.2,.75,7.5);
    const P=(x,y)=>cam([(x-.5)*5.2,(y-.5)*5.2,B.chl(x,y,n,m)*A]);
    for(let j=0;j<=G;j++){ g.beginPath(); for(let i=0;i<=G;i++){ const p=P(i/G,j/G); i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]); } g.strokeStyle=neon(j/G,.75); g.lineWidth=1.1; g.stroke(); }
    for(let i=0;i<=G;i+=2){ g.beginPath(); for(let j=0;j<=G;j++){ const p=P(i/G,j/G); j?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]); } g.strokeStyle='rgba(120,70,40,.16)'; g.stroke(); }
    g.fillStyle='#4a2e14'; for(const [x,y] of sand){ const p=cam([(x-.5)*5.2,(y-.5)*5.2,0]); g.fillRect(p[0]-.9,p[1]-.9,1.8,1.8); }
    return 'mode ('+n+', '+m+') · sand grains on the still lines: '+sand.length; };''')

sp(slug='fourier-heart', name="Fourier's Heart", theme='Waves', check='B.checkFourier()', tilt=True,
   blurb='A chain of spinning circles, each turning a whole number of times, hands its pen to the next; together they draw a heart exactly.',
   eli5="Take a wheel with a stick on it, and put a smaller wheel on the end of the stick, and a smaller one on that, like a chain of spinning tops. Each wheel spins at its own speed. The pen is tied to the very last one. Choose the sizes just right and the pen draws a heart! Fourier showed that ANY closed drawing can be made this way, if you have enough wheels.",
   grown="The heart is sampled at 128 points z_n; its discrete Fourier transform gives 128 coefficients c_k, each a circle of radius |c_k| turning k times per loop with phase arg c_k. Chained from largest to smallest, their tip retraces z(t) = Σ c_k e^{ikt} exactly at the sample points. The page proves the reconstruction (to 10⁻⁹) and Parseval's theorem, energy in the curve equals energy in the circles.",
   stamp='exact reconstruction and Parseval proved on load',
   draw=NEON+r'''const X=B.dft(B.heart(128)).sort((a,b)=>b.amp-a.amp); let t=0; const trail=[];
  return k=>{ t+=.012; const g=k.g; g.clearRect(0,0,k.w,k.h); const sc=Math.min(k.w,k.h)*.36, ox=k.w/2, oy=k.h/2-sc*.05; let x=0,y=0; const lim=64;
    for(let i=0;i<lim;i++){ const c=X[i], a=c.k*t+c.ph, nx=x+c.amp*Math.cos(a), ny=y+c.amp*Math.sin(a); g.strokeStyle=neon(.85,.28); g.lineWidth=1; g.beginPath(); g.arc(ox+x*sc,oy+y*sc,c.amp*sc,0,7); g.stroke(); g.strokeStyle=neon(.85,.75); g.beginPath(); g.moveTo(ox+x*sc,oy+y*sc); g.lineTo(ox+nx*sc,oy+ny*sc); g.stroke(); x=nx; y=ny; }
    trail.push([x,y]); if(trail.length>540) trail.shift(); glow(g,'#ff6a00',12); g.strokeStyle='#ff6a00'; g.lineWidth=3; g.beginPath(); trail.forEach((p,i)=>i?g.lineTo(ox+p[0]*sc,oy+p[1]*sc):g.moveTo(ox+p[0]*sc,oy+p[1]*sc)); g.stroke(); g.shadowBlur=0;
    g.fillStyle='#fff7e8'; g.beginPath(); g.arc(ox+x*sc,oy+y*sc,4,0,7); g.fill(); return lim+' of 128 circles drawn · loop '+(t/B.TAU).toFixed(2); };''')

sp(slug='keplers-ellipses', name="Kepler's Ellipses", theme='Orbits', check='B.checkKepler()', tilt=False,
   blurb='Three planets on tilted ellipses, each sweeping equal areas in equal times, each year as long as its orbit size to the power three-halves.',
   eli5="Planets don't go around the sun in perfect circles; they go in stretched circles called ellipses. When a planet is close to the sun it zooms; when it's far away it dawdles. Kepler noticed a magic rule: the slice of 'pie' a planet sweeps in one second is always the same size, a thin long slice when it's far, a short fat slice when it's close. The coloured wedges show those equal slices. Bigger orbits also take longer for one lap, by an exact rule.",
   grown="Positions come from Kepler's equation E − e sin E = M with M = 2πt/T and T = 2π a^{3/2} (GM = 1), solved by Newton's method; the wedges are drawn over equal time steps, so their equal areas are Kepler's second law made visible. The page proves the solver on 300 random orbits up to e = 0.95, and integrates an e = 0.6 orbit with a symplectic leapfrog to show it returns after exactly 2π a^{3/2} with angular momentum conserved.",
   stamp="Kepler's equation, the third law and equal areas proved on load",
   draw=NEON+r'''const PL=[{a:1.1,e:.2,s:0},{a:1.75,e:.55,s:.5},{a:2.6,e:.82,s:1}]; let t=0; const tilt=.42;
  return k=>{ t+=.01; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,.4+t*.03,tilt,9.5);
    const sun=cam([.9,0,0]); const rg=g.createRadialGradient(sun[0],sun[1],0,sun[0],sun[1],38); rg.addColorStop(0,'#fff3d0'); rg.addColorStop(.4,'rgba(255,140,40,.8)'); rg.addColorStop(1,'rgba(255,106,0,0)'); g.fillStyle=rg; g.beginPath(); g.arc(sun[0],sun[1],38,0,7); g.fill();
    let msg=[]; for(const p of PL){ const T=B.TAU*Math.pow(p.a,1.5), b=p.a*Math.sqrt(1-p.e*p.e), pos=M=>{ const E=B.kepE(((M%B.TAU)+B.TAU)%B.TAU,p.e); return [p.a*(Math.cos(E)-p.e)*.95+.9,b*Math.sin(E)*.95,0]; };
      g.strokeStyle=neon(p.s,.5); g.lineWidth=1.2; g.beginPath(); for(let i=0;i<=120;i++){ const q=cam(pos(B.TAU*i/120)); i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } g.stroke();
      const M0=B.TAU*t/T; for(let w=0;w<6;w++){ const Ma=M0-w*.35*B.TAU/T*T/6, Mb=Ma-.06*B.TAU; g.fillStyle=neon(p.s,.22-w*.03); g.beginPath(); g.moveTo(sun[0],sun[1]); for(let i=0;i<=8;i++){ const q=cam(pos(Mb+(Ma-Mb)*i/8)); g.lineTo(q[0],q[1]); } g.closePath(); g.fill(); }
      const q=cam(pos(M0)); glow(g,neon(p.s),18); g.fillStyle=neon(p.s,1,45); g.beginPath(); g.arc(q[0],q[1],6,0,7); g.fill(); g.shadowBlur=0; msg.push('a='+p.a+' year '+T.toFixed(1)); }
    return msg.join(' · ')+' (year = 2π·a^1.5)'; };''')

sp(slug='sunflower', name="The Sunflower's Count", theme='Growth', check='B.checkPhyllo()', tilt=False,
   blurb='Each new seed turns 137.5° from the last, the golden angle; the seeds pack without gaps and the spirals you count come out as Fibonacci numbers.',
   eli5="A sunflower grows its seeds one at a time from the middle. Each new seed is placed a little turn away from the one before, always the same turn: 137.5 degrees, the golden angle. Because that turn never lines up with itself, the seeds fill the flower perfectly with no gaps. Look closely and you'll see spirals going both ways, and if you count them you always get numbers like 21, 34, 55, 89: Fibonacci numbers, where each one is the two before added together.",
   grown="Seed n sits at radius √n and angle n·θ with θ = 360°·(2 − φ) ≈ 137.50776°, Vogel's model. Because φ is the most irrational number, the angles never cluster, so the packing is uniform; neighbouring seeds differ in index by consecutive Fibonacci numbers, which appear as the counted parastichies. The page proves the angle to 10⁻⁶ degrees and that the outer seeds' nearest neighbours lie Fibonacci-many seeds away. Here the flower is a shallow dome in 3D; colour follows the seed's index modulo 34.",
   stamp='the golden angle and the Fibonacci neighbour gaps proved on load',
   draw=NEON+r'''let n=0, t=0, hold=0; const NMAX=1400, S=B.seeds(NMAX);
  return k=>{ t+=.004; if(n<NMAX) n=Math.min(NMAX,n+6); else if(++hold>600){ hold=0; n=0; } const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t,.9,9), sc=2.9/Math.sqrt(NMAX);
    const P=[]; for(let i=0;i<n;i++){ const x=S[i][0]*sc, y=S[i][1]*sc, r2=x*x+y*y; P.push([cam([x,y,1.1-r2*.12]),i]); } P.sort((a,b)=>b[0][2]-a[0][2]);
    for(const [q,i] of P){ const s=(i%34)/33, r=3.2; g.fillStyle=neon(s,.9); g.beginPath(); g.arc(q[0],q[1],r,0,7); g.fill(); }
    return n+' seeds · each turned 137.508° from the last'; };''')

sp(slug='brachistochrone-race', name='The Brachistochrone Race', theme='Orbits', check='B.checkBrach()', tilt=False,
   blurb='Three beads race down a straight ramp, a circular arc and a cycloid. The shortest path loses; the cycloid, steep then gentle, wins every time.',
   eli5="Three marbles roll from the same start to the same finish. One goes down a straight ramp, the shortest way. One goes down a curved slide. One goes down a special curve that dives steeply at first and then swoops. Which one wins? Not the straight one! The swooping curve wins, because diving first makes the marble fast early, and it keeps that speed. That winning curve is called the cycloid, the path a dot on a rolling wheel draws.",
   grown="A bead sliding without friction from rest takes t = ∫ ds / √(2g·depth). For the cycloid x = r(θ − sin θ), y = −r(1 − cos θ) from θ = 0 to π the time is exactly π√(r/g), the minimum over all curves (Johann Bernoulli, 1696). The page integrates all three paths numerically and proves the cycloid matches π√(r/g) to 0.2% and beats the circular arc, which beats the straight line. The beads below move on those same computed clocks.",
   stamp='descent times computed and the cycloid proved fastest on load',
   draw=NEON+r'''const curves=[[B.line,0,'straight'],[B.arc,.5,'circle'],[B.cyc,1,'cycloid']].map(([c,s,n])=>{ const N=3000, tt=[0]; let T=0; for(let i=0;i<N;i++){ const a=c(i/N), b=c((i+1)/N), m=c((i+.5)/N); T+=Math.hypot(b[0]-a[0],b[1]-a[1])/Math.sqrt(2*9.81*Math.max(1e-12,-m[1])); tt.push(T); } return {c,s,n,tt,T}; });
  let t=0; const Tmax=Math.max(...curves.map(c=>c.T));
  return k=>{ t+=1/60*.45; if(t>Tmax+1.2) t=0; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.35,.32,8);
    curves.forEach((cv,ci)=>{ const z=(ci-1)*1.1, P=s=>{ const p=cv.c(s); return cam([(p[0]-B.X1/2)*1.7,z,(p[1]+1)*1.7]); };
      g.strokeStyle=neon(cv.s,.85); g.lineWidth=4; glow(g,neon(cv.s,.6),10); g.beginPath(); for(let i=0;i<=80;i++){ const q=P(i/80); i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } g.stroke(); g.shadowBlur=0;
      let lo=0, hi=cv.tt.length-1; const tc=Math.min(t,cv.T); while(hi-lo>1){ const m=(lo+hi)>>1; if(cv.tt[m]<tc) lo=m; else hi=m; } const q=P(lo/(cv.tt.length-1));
      g.fillStyle='#fff7e8'; glow(g,neon(cv.s),20); g.beginPath(); g.arc(q[0],q[1],8,0,7); g.fill(); g.shadowBlur=0; g.fillStyle=neon(cv.s,1,35); g.font='12px "JetBrains Mono",monospace'; g.fillText(cv.n+' '+cv.T.toFixed(3)+' s'+(t>=cv.T?'  ✓':''),q[0]+12,q[1]-8); });
    return 'race clock '+Math.min(t,Tmax).toFixed(2)+' s (real seconds, g = 9.81, drop 2 m, run π m), shown at 0.45× speed'; };''')

sp(slug='two-slits', name='The Two Slits', theme='Waves', check='B.checkSlit()', tilt=False,
   blurb='Light through two narrow slits spreads as two sets of ripples; where crest meets crest the screen glows, where crest meets trough it goes dark.',
   eli5="Drop two pebbles in a pond at the same time and watch the ripples. Where two bumps meet they make a bigger bump; where a bump meets a dip, they cancel out and the water goes flat. Light does the same thing! Shine it through two tiny slits and the ripples cross each other, so on the wall behind you see bright stripes and dark stripes, never just two bright spots.",
   grown="The sheet shows the field cos(k r₁ − ωt) + cos(k r₂ − ωt) from two point slits, as a 3D height field; the bright curve at the far edge is the time-averaged intensity on the screen. The page proves that a Huygens sum of 120 wavelets across two slits of finite width matches the Fraunhofer formula I = cos²(πd sin θ/λ)·sinc²(πa sin θ/λ) everywhere on the screen, and that the bright fringes are spaced λL/d.",
   stamp='Huygens sum = two-slit formula, and fringe spacing λL/d, proved on load',
   draw=NEON+r'''const NX=56, NY=40, kw=2.6; let t=0; const screen=[...Array(121)].map((_,i)=>B.huygens(-600+10*i));
  return k=>{ t+=.06; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.9,.62,8);
    for(let j=0;j<=NY;j++){ g.beginPath(); for(let i=0;i<=NX;i++){ const x=i/NX*6, y=(j/NY-.5)*5, r1=Math.hypot(x,y-.7), r2=Math.hypot(x,y+.7), z=(Math.cos(kw*r1*3-t)+Math.cos(kw*r2*3-t))*.22/(1+.15*x); const p=cam([x-3,y,z]); i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]); } g.strokeStyle=neon(j/NY,.6); g.lineWidth=1; g.stroke(); }
    g.strokeStyle='#ff6a00'; glow(g,'#ff6a00',14); g.lineWidth=3; g.beginPath(); screen.forEach((I,i)=>{ const p=cam([3.2,(i/120-.5)*5,I*1.6]); i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]); }); g.stroke(); g.shadowBlur=0;
    g.fillStyle='#3a2a1a'; for(const y of [-.7,.7]){ const p=cam([-3,y,0]); g.beginPath(); g.arc(p[0],p[1],5,0,7); g.fill(); }
    return 'two slits (dark dots) · ripples crossing · glowing curve: brightness on the screen'; };''')

sp(slug='sierpinski-tetrahedron', name='The Sierpinski Tetrahedron', theme='Growth', check='B.checkSierp()', tilt=False,
   blurb='Jump halfway to a random corner of a pyramid, again and again: the dots never fill it, they settle into a lattice of pyramids within pyramids, exactly two-dimensional.',
   eli5="Play a game with a pyramid that has 4 corners. Put a dot anywhere. Roll a 4-sided die, jump halfway toward that corner, and draw a dot. Do it again, and again, thousands of times. You'd think the dots would fill the pyramid like sand, but they don't! They make a pyramid full of holes, built out of smaller pyramids full of holes, forever. It's so full of holes that, in a funny way, it's only as 'thick' as a flat sheet of paper.",
   grown="The chaos game iterates p ← (p + v)/2 with v a random vertex of a regular tetrahedron; its attractor is the Sierpinski tetrahedron, four copies of itself at scale ½, so its similarity dimension is log 4 / log 2 = 2. The page measures the box-counting dimension of 200,000 chaos-game points (≈ 2.000), and as a control measures uniformly random points in a cube (≈ 3).",
   stamp='box-counting dimension 2, with a 3-dimensional control, measured on load',
   draw=NEON+r'''const R=rnd, P=[]; let p=[0,0,0], t=0;
  return k=>{ for(let i=0;i<700&&P.length<45000;i++){ const vi=(R()*4)|0, v=B.TET[vi]; p=[(p[0]+v[0])/2,(p[1]+v[1])/2,(p[2]+v[2])/2]; P.push([p[0],p[1],p[2],vi]); }
    t+=.004; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t,.35+.2*Math.sin(t*.8),8);
    for(const q of P){ const r=cam([q[0]*2.3,q[1]*2.3,q[2]*2.3]); g.fillStyle=neon(q[3]/3,.75); g.fillRect(r[0],r[1],1.6,1.6); }
    return P.length+' dots · each halfway to a random corner'; };''')

sp(slug='heat-ring', name='The Heat Ring', theme='Waves', check='B.checkHeat()', tilt=False,
   blurb='Hot spots on a ring of metal spread and fade; the fine wrinkles vanish first, the broad swell last, until the ring is one even warmth.',
   eli5="Imagine a metal bracelet and you touch it in a few places with something hot. The heat spreads out along the bracelet. Little sharp bumps of heat disappear really fast, and big gentle humps of heat take longer, until the whole bracelet is the same temperature. The heat doesn't vanish, it just spreads out evenly. Orange is hot, purple is cool, and the height shows how hot.",
   grown="The heat equation u_t = D·u_xx on a ring, stepped with explicit finite differences. Each Fourier ripple cos(kx) decays like e^{−Dk²t}, so a ripple 7 times finer dies 49 times faster, and the total heat ∫u dx never changes. The page proves both before drawing: a mixture of ripples 3 and 7 decays at exactly those rates (within 0.3%), and the sum is conserved to 10⁻⁹.",
   stamp='mode decay e^(−k²t) and heat conservation proved on load',
   draw=NEON+r'''const n=240, dx=B.TAU/n, dt=.2*dx*dx; let u, steps=0; function reset(){ u=new Float64Array(n); for(let h=0;h<5;h++){ const c=rnd()*n|0, w=2+rnd()*10, a=.5+rnd(); for(let i=0;i<n;i++){ const d=Math.min(Math.abs(i-c),n-Math.abs(i-c)); u[i]+=a*Math.exp(-d*d/(w*w)); } } steps=0; } reset(); let t=0;
  return k=>{ for(let s=0;s<6;s++) u=B.heatStep(u,1,dt,dx); steps+=6; t+=.004; let mn=9,mx=-9,sum=0; for(const v of u){ mn=Math.min(mn,v); mx=Math.max(mx,v); sum+=v; } if(mx-mn<.03&&steps>2000) reset();
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t,.6,8.5), avg=sum/n;
    for(let i=0;i<n;i++){ const a=B.TAU*i/n, b=B.TAU*(i+1)/n, h0=u[i]*2.2, h1=u[(i+1)%n]*2.2, s=Math.max(0,Math.min(1,(u[i]-avg)/(1e-9+mx-avg)));
      const p=cam([2.6*Math.cos(a),2.6*Math.sin(a),h0]), q=cam([2.6*Math.cos(b),2.6*Math.sin(b),h1]), p0=cam([2.6*Math.cos(a),2.6*Math.sin(a),0]);
      g.strokeStyle=neon(1-s,.18); g.beginPath(); g.moveTo(p0[0],p0[1]); g.lineTo(p[0],p[1]); g.stroke(); g.strokeStyle=neon(1-s,.95); g.lineWidth=3; g.beginPath(); g.moveTo(p[0],p[1]); g.lineTo(q[0],q[1]); g.stroke(); g.lineWidth=1; }
    return 'spread '+(mx-mn).toFixed(3)+' · total heat '+(sum*dx).toFixed(4)+' (constant)'; };''')

out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    path = f"spheres/bone/{s['slug']}.html"
    rep = {'__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__GARDEN__': s['theme'].upper(), '__ELI5__': html.escape(s['eli5']), '__TILT__': ' tilt' if s['tilt'] else '',
           '__TILTNOTE__': 'the 3D tilt of the picture plane' if s['tilt'] else 'the 3D projection', '__GROWN__': html.escape(s['grown']),
           '__STAMP__': html.escape(s['stamp']), '__SEAL__': seal, '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']),
           '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check']}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__BLIB__', BLIB).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/bone', exist_ok=True)
    open(f'{ROOT}/{path}', 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": seal, "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
    out.append(dict(theme=s['theme'], name=s['name'], slug=s['slug'], path=path, blurb=s['blurb'], seal=seal, claim='LIT'))
json.dump(out, open('/home/claude/mayhem/bone.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['theme']:7} {o['slug']:24} {o['seal'][:12]}")
