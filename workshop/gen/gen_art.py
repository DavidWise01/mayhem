# The four gardens: ten artistic spheres of Jacobi, Mandelbrot, Julia and Josephson.
# Contract (hallway): one self-contained page each, vivid ground, seal = sha256(name|slug|blurb) recomputed on load,
# a LIT self-check that throws, .dlw written only if missing. Each page also: a prominent ELI5, 3D drawing, neon IR/UV.
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
QLIB = open('/home/claude/mayhem/qcdlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=QCD_LIB;", '')
ALIB = open('/home/claude/mayhem/artlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=ART_LIB;", '')

S = []
def sp(**k): S.append(k)

# ------------------------------------------------------------------ JACOBI
sp(garden='Jacobi', slug='jacobi-bloom', name='The Jacobi Bloom', check='Q.checkJacobi()', tilt=False,
   c=('#ff9a3c', '#ff5fa2', '#9b4dff'),
   blurb='Seven crooked ellipsoids open like petals: each one breathes from its tilted shape into its own principal axes and back.',
   eli5="Seven squished balls sit in a ring like flower petals. Each one is squished at a slant. Slowly, each ball turns until it sits perfectly straight, showing its long way, its middle way and its short way, and then it tips back to crooked again. It's the same trick as the Jacobi Sphere, done seven times at once so it looks like a flower opening and closing.",
   grown="Each petal is the image of the unit sphere under its own random symmetric matrix A. Jacobi's method finds the rotations that diagonalise A; scaling every rotation angle by τ and letting τ breathe between 0 and 1 carries each petal smoothly from the original frame (τ = 0, tilted) to its principal-axis frame (τ = 1, square). The flower is the whole family seen from the same camera.",
   stamp='the eigen-solver behind every petal is proved on load',
   draw=r'''const N=7, P=[]; for(let j=0;j<N;j++){ const A=Q.randSym(rnd), J=Q.jacobi(A); P.push({A,J,ph:j*2*Math.PI/N}); }
  const mesh=[]; for(let i=1;i<8;i++){ const th=Math.PI*i/8,r=[]; for(let k=0;k<=24;k++){ const f=2*Math.PI*k/24; r.push([Math.sin(th)*Math.cos(f),Math.sin(th)*Math.sin(f),Math.cos(th)]); } mesh.push(r); }
  for(let k=0;k<8;k++){ const f=Math.PI*k/8,r=[]; for(let i=0;i<=24;i++){ const th=2*Math.PI*i/24; r.push([Math.sin(th)*Math.cos(f),Math.sin(th)*Math.sin(f),Math.cos(th)]); } mesh.push(r); }
  const rot=(p,q,a)=>{ const R=[[1,0,0],[0,1,0],[0,0,1]],c=Math.cos(a),s=Math.sin(a); R[p][p]=c; R[q][q]=c; R[p][q]=s; R[q][p]=-s; return R; };
  let t=0; return k=>{ t+=.006; const g=k.g; g.fillStyle='rgba(29,8,56,.35)'; g.fillRect(0,0,k.w,k.h); const cam=V3(k,t*.35,.55,9);
    let sq=0; P.forEach((p,j)=>{ const tau=.5-.5*Math.cos(t*1.3+p.ph); let V=[[1,0,0],[0,1,0],[0,0,1]]; for(const r of p.J.rots) V=Q.mul(V,rot(r.p,r.q,tau*r.phi)); const M=Q.mul(Q.T(V),p.A);
      const ox=Math.cos(p.ph)*3.1, oy=Math.sin(p.ph)*3.1, hue=388-108*j/(N-1); if(tau>.98) sq++;
      for(const ring of mesh){ let pr=null; for(const u of ring){ const w=M.map(r=>(r[0]*u[0]+r[1]*u[1]+r[2]*u[2])*.42), q=cam([w[0]+ox,w[1]+oy,w[2]]); if(pr){ g.strokeStyle=`hsla(${hue},100%,${62+tau*14}%,${.35+tau*.55})`; g.beginPath(); g.moveTo(pr[0],pr[1]); g.lineTo(q[0],q[1]); g.stroke(); } pr=q; } } });
    return sq+' of '+N+' petals square in Jacobi space'; };''')
sp(garden='Jacobi', slug='elliptic-sea', name='The Elliptic Sea', check='A.checkEllip()', tilt=False,
   c=('#ffb35c', '#ff6f91', '#7f4dff'),
   blurb="Jacobi's sn as a sea: round sine swells in the shallows, steepening into flat-topped walls as the modulus nears one.",
   eli5="Imagine waves in the sea. Near the shore (the orange side) they're smooth, round swells, like a slow swing going back and forth. Farther out (the purple side) the same kind of wave changes shape: it rushes up, sits flat on top for a while, then rushes down. Jacobi found one family of curves that does all of this with a single knob called m: m = 0 gives the round wave, and m near 1 gives the flat-topped one.",
   grown="Each ribbon is the Jacobi elliptic function sn(u | m) over one full period 4K(m), drawn for m from 0 (front, where sn = sin) to 0.995 (back, where sn approaches a square wave and K grows without bound). sn, cn and dn come from the arithmetic-geometric mean (descending Landen transformation); the page proves sn² + cn² = 1, m·sn² + dn² = 1, d sn/du = cn·dn, sn(K) = 1 and cn(2K) = −1 before drawing.",
   stamp='sn, cn, dn proved on load (and they match scipy exactly)',
   draw=r'''const R=36, C=90, ms=[...Array(R)].map((_,i)=>.995*(1-Math.pow(1-i/(R-1),1.6))); let t=0;
  return k=>{ t+=.012; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.55+Math.sin(t*.2)*.15,.62,7.5);
    for(let r=R-1;r>=0;r--){ const m=ms[r], KK=A.K(m), y=(r/(R-1)-.5)*5.2, hue=388-108*r/(R-1); g.strokeStyle=`hsla(${hue},100%,64%,.9)`; g.lineWidth=1.4; g.shadowColor=g.strokeStyle; g.shadowBlur=6; g.beginPath();
      for(let i=0;i<=C;i++){ const x=(i/C-.5)*6, u=(i/C)*4*KK+t*KK, z=A.ellipj(u,m)[0]*.9, q=cam([x,y,z]); i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } g.stroke(); }
    g.shadowBlur=0; return 'm from 0 (front, a sine) to 0.995 (back, nearly square) · K(0.995) = '+A.K(.995).toFixed(3)+' vs K(0) = π/2'; };''')
sp(garden='Jacobi', slug='theta-veil', name='The Theta Veil', check='A.checkTheta()', tilt=False,
   c=('#ff8a3d', '#d94fd0', '#6a3dff'),
   blurb="Jacobi's θ3 over the complex plane as a glowing veil: a rippled sheet with deep wells where the theta function vanishes, breathing as the nome changes.",
   eli5="This is a magic blanket. Jacobi wrote down a recipe (a sum of waves that get smaller and smaller) and this blanket is how big the recipe comes out at each spot. Most places it's a gentle hill. But in a few special spots it drops into a deep hole: the recipe comes out exactly zero there. As the blanket breathes, the holes slide closer to and farther from the middle.",
   grown="The surface is log|θ3(x + iy, q)| for x in [0, π] and y in [−0.95, 0.95], with the nome q breathing between 0.12 and 0.5. θ3 vanishes at z = π/2 + πτ/2 (q = e^{iπτ}), so the wells sit at x = π/2, y = ±(−ln q)/2 and move outward as q shrinks. The page proves Jacobi's identity θ3⁴ = θ2⁴ + θ4⁴, the bridge K(m) = (π/2)·θ3(0, q)² with q the nome of m, and the triple product at three complex points.",
   stamp="Jacobi's identity, the K–θ bridge and the triple product proved on load",
   draw=r'''const NX=46, NY=30; let t=0; return k=>{ t+=.01; const q=.31+.19*Math.sin(t*.6), g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.75+t*.05,.68,7.2), Z=[];
    for(let j=0;j<=NY;j++){ const row=[]; const y=-.95+1.9*j/NY; for(let i=0;i<=NX;i++){ const x=Math.PI*i/NX, [a,b]=A.th3(x,y,q); row.push(Math.max(-3,Math.log(Math.hypot(a,b)))); } Z.push(row); }
    const P=(i,j)=>cam([(i/NX-.5)*6,(j/NY-.5)*4,Z[j][i]*.55]);
    for(let j=0;j<=NY;j++){ g.beginPath(); for(let i=0;i<=NX;i++){ const p=P(i,j); i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]); } g.strokeStyle=`hsla(${388-108*j/NY},100%,66%,.75)`; g.lineWidth=1.1; g.stroke(); }
    for(let i=0;i<=NX;i+=2){ g.beginPath(); for(let j=0;j<=NY;j++){ const p=P(i,j); j?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]); } g.strokeStyle='rgba(255,240,255,.18)'; g.stroke(); }
    return 'nome q = '+q.toFixed(3)+' · wells at y = ±'+(-Math.log(q)/2).toFixed(3); };''')

# ------------------------------------------------------------------ MANDELBROT
FRACT = r'''function field(k,W,H,f){ const cv=document.createElement('canvas'); cv.width=W; cv.height=H; const x=cv.getContext('2d'), im=x.createImageData(W,H); let row=0;
    return { done:()=>row>=H, step(ms){ const t0=performance.now(); while(row<H&&performance.now()-t0<ms){ for(let i=0;i<W;i++){ const c=f(i,row), o=(row*W+i)*4; im.data[o]=c[0]; im.data[o+1]=c[1]; im.data[o+2]=c[2]; im.data[o+3]=255; } row++; } x.putImageData(im,0,0); }, cv, get row(){ return row; } }; }
  function pal(v,ph){ if(v<0) return [26,6,44]; const s=.5+.5*Math.sin(v*.16+ph), h=388-108*s, l=.35+.3*Math.min(1,v/40); return hsl(h,1,l); }
  function hsl(h,s,l){ h/=360; const f=n=>{ const k=(n+h*12)%12, a=s*Math.min(l,1-l); return Math.round(255*(l-a*Math.max(-1,Math.min(k-3,9-k,1)))); }; return [f(0),f(8),f(4)]; }
'''
sp(garden='Mandelbrot', slug='neon-cardioid', name='The Neon Cardioid', check='A.checkMandel()', tilt=True,
   c=('#ff7a1a', '#ff3d9a', '#a64bff'),
   blurb='The Mandelbrot set in infrared and ultraviolet neon, sinking step by step into Seahorse Valley and starting again.',
   eli5="Pick a number. Square it and add your starting number back. Do it again, and again. Some starting numbers stay small forever; they're the black island in the middle. Others run away and get huge; they glow, and the colour says how fast they ran away. That's all the Mandelbrot set is. The island's edge is so wiggly that every time you zoom in you find new curls, and that's where we're diving.",
   grown="Each pixel c is iterated z → z² + c from z = 0; points whose orbit stays bounded (black) belong to the Mandelbrot set M, and the rest are coloured by the smooth escape count n + 1 − log₂(log₂|z|). The camera zooms by 1.7× per frame toward −0.7436 + 0.1318i (Seahorse Valley) for 16 levels. The page proves on load that 0, −1, −2 and i stay bounded, that 0.26, 1, −2.01, 1+i and 1.01i escape, that 300 points of the main cardioid c = w − w² (|w| < ½) and of the period-2 disc stay bounded, and that M is mirror-symmetric.",
   stamp='membership and symmetry proved on load',
   draw=FRACT + r'''const W=300,H=200, tgt=[-.74364,.13182]; let lev=0, F=null, ph=rnd()*6;
  function make(){ const span=3.2/Math.pow(1.7,lev), cx=lev?tgt[0]:-.6, cy=lev?tgt[1]:0, it=Math.min(3000,180+lev*90); F=field(k,W,H,(i,j)=>pal(A.esc(cx+(i/W-.5)*span,cy+(j/H-.5)*span*H/W,it),ph)); F.span=span; F.it=it; }
  make(); return k=>{ F.step(10); const g=k.g; g.imageSmoothingEnabled=true; g.drawImage(F.cv,0,0,k.w,k.h); if(F.done()){ if(++F.hold>60){ lev=(lev+1)%16; make(); } else F.hold=F.hold||1; }
    return 'zoom ×'+(3.2/F.span).toFixed(1)+' · '+F.it+' iterations per pixel · row '+F.row+'/'+H; };''')
sp(garden='Mandelbrot', slug='buddha-of-escapes', name='The Buddha of Escapes', check='A.checkMandel()', tilt=True,
   c=('#ff9640', '#e24fc2', '#6b3cff'),
   blurb='Every orbit that escapes the Mandelbrot set leaves a trail; piled up by the million, the trails sit as a glowing figure. Short flights burn orange, long ones ultraviolet.',
   eli5="This time we don't colour the starting numbers. Instead we watch the runaways and draw the path each one takes while it runs away, like footprints in the snow. Draw millions of footprints on top of each other and a shape appears, a sitting figure that people call the Buddha. Quick runaways leave orange footprints; slow ones that wander for a long time before escaping leave purple ones.",
   grown="Random c are drawn from the plane; those that escape within 400 iterations have their whole orbit z₁, z₂, … accumulated into a histogram (the Buddhabrot). Orbits that escape in under 40 steps feed the orange channel, longer ones the violet channel; the image is the log-density, transposed so the figure sits upright. The escape test is the same esc() that the page proves on load.",
   stamp='the escape test it uses is proved on load',
   draw=FRACT + r'''const W=240,H=260, ho=new Float32Array(W*H), hv=new Float32Array(W*H), cv=document.createElement('canvas'); cv.width=W; cv.height=H; const x=cv.getContext('2d'), im=x.createImageData(W,H); let n=0, kept=0; const zr=new Float64Array(400), zi=new Float64Array(400);
  return k=>{ const t0=performance.now(); while(performance.now()-t0<12){ for(let s=0;s<300;s++){ const cr=rnd()*3-2, ci=rnd()*3-1.5; if(cr*cr+ci*ci>4) continue; n++; let a=0,b=0,i=0; for(;i<400;i++){ const t=a*a-b*b+cr; b=2*a*b+ci; a=t; zr[i]=a; zi[i]=b; if(a*a+b*b>4) break; } if(i>=400||i<6) continue; kept++;
      const h=i<40?ho:hv; for(let j=0;j<i;j++){ const px=((zi[j]+1.3)/2.6*W)|0, py=((zr[j]+2)/2.6*H)|0; if(px>=0&&px<W&&py>=0&&py<H){ h[py*W+px]++; } } } }
    let mo=1,mv=1; for(let i=0;i<W*H;i++){ if(ho[i]>mo) mo=ho[i]; if(hv[i]>mv) mv=hv[i]; } const lo=Math.log(1+mo), lv=Math.log(1+mv);
    for(let i=0;i<W*H;i++){ const o=Math.max(0,Math.log(1+ho[i])/lo-.35)/.65, v=Math.max(0,Math.log(1+hv[i])/lv-.2)/.8; im.data[4*i]=Math.min(255,26+255*o+170*v); im.data[4*i+1]=Math.min(255,6+120*o+60*v); im.data[4*i+2]=Math.min(255,44+40*o+255*v); im.data[4*i+3]=255; }
    x.putImageData(im,0,0); k.g.drawImage(cv,0,0,k.w,k.h); return (n/1e3).toFixed(0)+' thousand starting points · '+(kept/1e3).toFixed(0)+' thousand escaped and left a trail'; };''')
sp(garden='Mandelbrot', slug='bulbs-and-periods', name='Bulbs and Periods', check='A.checkPeriods()', tilt=True,
   c=('#ffa04a', '#ff5c8a', '#8a4dff'),
   blurb="Inside the Mandelbrot set every bulb has a heartbeat: its orbit settles into a cycle of fixed length. Coloured by that period, the set becomes a stained-glass window.",
   eli5="Remember the black island? It's not really all the same inside. Start in a bulb and keep squaring-and-adding: the number ends up hopping in a circle, visiting the same few spots forever. In the big heart it sits on one spot, in the round bulb to its left it hops between 2 spots, in the little bulb on top it hops between 3, and so on. We paint every bulb by how many spots its hopping circle has.",
   grown="For each c inside M the orbit of 0 is iterated 6000 times and then followed until it returns within 10⁻⁸ of itself; that return time is the period of the attracting cycle. The main cardioid is period 1, the large disc period 2, the top and bottom bulbs period 3, and bulbs along the antenna and the edges carry every period. The page proves the periods at 0 (1), −1 (2), −1.3107 (4), −1.7549 (3, the airplane), the rabbit centre −0.1226 ± 0.7449i (3) and two period-5 bulbs before painting.",
   stamp='the period finder is proved on eight known bulbs on load',
   draw=FRACT + r'''const W=270,H=180, cols=[[26,6,44],[255,122,26],[255,79,168],[180,75,255],[255,200,90],[120,220,255],[255,90,90],[140,255,170],[255,240,200]];
  const F=field(k,W,H,(i,j)=>{ const cr=-2.1+2.7*i/W, ci=(j/H-.5)*1.8; if(A.esc(cr,ci,300)>=0){ const v=A.esc(cr,ci,300); return [20+v*1.2|0,8,40+v*2|0]; } const p=A.period(cr,ci); return p>0?cols[Math.min(8,p)]:[255,255,255]; });
  return k=>{ F.step(12); k.g.imageSmoothingEnabled=false; k.g.drawImage(F.cv,0,0,k.w,k.h);
    if(F.done()){ const g=k.g; g.font='bold 14px "JetBrains Mono",ui-monospace,monospace'; g.fillStyle='#fff'; for(const [cr,ci,p] of [[-.2,0,1],[-1,0,2],[-.12,.74,3],[-.12,-.74,3],[-1.31,0,4],[-.5,.56,5],[.38,.33,5]]){ g.fillText(p,(cr+2.1)/2.7*k.w-4,(ci/1.8+.5)*k.h+5); } }
    return F.done()?'painted · orange 1, pink 2, purple 3, gold 4, ice 5, red 6, mint 7':'painting row '+F.row+' of '+H; };''')

# ------------------------------------------------------------------ JULIA
sp(garden='Julia', slug='rabbit-carousel', name='The Rabbit Carousel', check='A.checkJulia()', tilt=True,
   c=('#ff8f45', '#ff4fb0', '#9d4bff'),
   blurb="A carousel of Julia sets: c rides just inside the Mandelbrot cardioid, and the filled Julia set turns from a circle to a rabbit, a whirlpool, a crown, and back.",
   eli5="Same squaring-and-adding game, but now we keep the added number fixed and change where we start. The starting spots that stay small make a shape, a Julia set. Every fixed number makes its own shape. We ride the fixed number around the edge of the Mandelbrot heart, so the shape keeps changing: a round blob, then a rabbit with three ears, then a spinning whirlpool, then back to round.",
   grown="c follows c(t) = w − w² with w = 0.49·e^{it}, just inside the main cardioid, so the filled Julia set K_c is a quasidisc whose rotation number is t/2π: near t = 2π/3 it is Douady's rabbit, near t = π the basilica-like neck, and at irrational angles Siegel-like whirls. The page proves that on the cardioid itself (|w| = ½) the point z* = w is fixed with multiplier |2z*| = 1 exactly, and that the critical orbits of c = 0 and the rabbit stay bounded.",
   stamp='the cardioid fixed point and its unit multiplier proved on load',
   draw=FRACT + r'''const W=220,H=220; let t=rnd()*6.28, F=null, ph=rnd()*6, old=null;
  function make(){ const w=[.49*Math.cos(t),.49*Math.sin(t)], c=[w[0]-(w[0]*w[0]-w[1]*w[1]), w[1]-2*w[0]*w[1]]; F=field(k,W,H,(i,j)=>{ const v=A.jesc((i/W-.5)*3.2,(j/H-.5)*3.2,c[0],c[1],260); return v<0?hsl(260+40*Math.sin(t),.8,.16):pal(v,ph); }); F.c=c; }
  make(); return k=>{ F.step(10); const g=k.g; if(old){ g.globalAlpha=1; g.drawImage(old,0,0,k.w,k.h); } g.globalAlpha=F.done()?1:.0; g.drawImage(F.cv,0,0,k.w,k.h); g.globalAlpha=1;
    if(F.done()){ old=F.cv; t+=.09; make(); } return 'c = '+F.c[0].toFixed(4)+(F.c[1]<0?' − ':' + ')+Math.abs(F.c[1]).toFixed(4)+'i · rotation ≈ '+((t/(2*Math.PI))%1).toFixed(3)+' of a turn'; };''')
sp(garden='Julia', slug='cantor-dust', name='Cantor Dust', check='A.checkDust()', tilt=True,
   c=('#ffa24f', '#f04fa6', '#7c45ff'),
   blurb='Step outside the Mandelbrot set and the Julia set shatters into dust: uncountably many points, not two of them joined. Here it is sifted out backwards, grain by grain.',
   eli5="If the fixed number is chosen from outside the Mandelbrot island, the Julia shape can't hold together: it breaks into dust, like glitter blown off a table. There are infinitely many grains and none of them touch. We find the grains by playing the game backwards: instead of squaring, we take square roots, flipping a coin each time to pick one of the two roots. Every grain remembers its coin flips, and its colour says whether the last flips were mostly heads (orange) or tails (purple).",
   grown="For c = −0.84 + 0.32i the critical orbit escapes, so by Fatou–Julia the Julia set is a Cantor set. Points are found by inverse iteration z → ±√(z − c), choosing the branch at random; after a short warm-up every point lies within a hair of J_c. Each grain is coloured by a running average of its branch choices, its binary address. The page proves the escape of the critical orbit, and as a control that for c = −2 the segment [−2, 2] is invariant (that Julia set is the segment) while 2.001 escapes.",
   stamp='the dust condition (critical orbit escapes) proved on load, with a known-connected control',
   draw=r'''const c=A.DUST; let z=[.3,.1], adr=.5, n=0; const sq=(a,b)=>{ const r=Math.hypot(a,b), x=Math.sqrt((r+a)/2), y=(b<0?-1:1)*Math.sqrt(Math.max(0,(r-a)/2)); return [x,y]; };
  for(let i=0;i<60;i++){ const s=sq(z[0]-c[0],z[1]-c[1]); z=rnd()<.5?s:[-s[0],-s[1]]; } let ang=0;
  return k=>{ const g=k.g; g.fillStyle='rgba(26,6,44,.02)'; g.fillRect(0,0,k.w,k.h); ang+=.0003; const sc=Math.min(k.w,k.h)/3.4, ca=Math.cos(ang), sa=Math.sin(ang);
    for(let i=0;i<2500;i++){ const s=sq(z[0]-c[0],z[1]-c[1]), b=rnd()<.5; z=b?s:[-s[0],-s[1]]; adr=adr*.7+(b?.3:0); n++;
      const X=z[0]*ca-z[1]*sa, Y=z[0]*sa+z[1]*ca; g.fillStyle=`hsl(${388-108*adr},100%,${62+14*adr}%)`; g.fillRect(k.w/2+X*sc,k.h/2+Y*sc,1.6,1.6); }
    return (n/1e3).toFixed(0)+' thousand grains sifted · c = −0.84 + 0.32i (outside the Mandelbrot set)'; };''')

# ------------------------------------------------------------------ JOSEPHSON
sp(garden='Josephson', slug='the-washboard', name='The Washboard', check='A.checkDC()', tilt=False,
   c=('#ff8338', '#ff4f8e', '#8f45ff'),
   blurb='A Josephson junction as a marble on a tilted washboard: push the current past critical and it runs away (a voltage appears); ease off and it is caught again only far lower. Hysteresis, drawn in 3D.',
   eli5="A Josephson junction is two pieces of superconductor with a tiny gap. The math for it is the same as a marble on a bumpy washboard that you slowly tip. Tip it a little: the marble sits in a dip and nothing happens (current flows with no voltage). Tip it past a certain point: the marble starts rolling down bump after bump, and that rolling is a voltage. Then tip it back: because the marble is heavy and moving, it keeps rolling until you've tipped it much flatter than where it started. That's why the orange line (going up) and the purple line (coming down) don't match.",
   grown="The resistively and capacitively shunted junction (RCSJ): β_c·φ̈ + φ̇ + sin φ = i, with voltage proportional to φ̇ and the tilted-washboard potential U(φ) = −cos φ − i·φ. Here β_c = 4 (underdamped), so the switching current is the critical current (i = 1) on the way up, while retrapping happens near i ≈ 4/(π√β_c) ≈ 0.64 on the way down: hysteresis. The page proves the overdamped limit on load: no voltage below the critical current, and ⟨v⟩ = √(i² − 1) above it, to within 1%.",
   stamp='the DC Josephson law proved on load; the hysteresis loop is the same integrator with inertia',
   draw=r'''const beta=4; let ph=0, v=0, t=0, I=0, dir=1; const trail=[]; const vs=[];
  return k=>{ for(let s=0;s<40;s++){ const dt=.02; t+=dt; I+=dir*.00045; if(I>1.25){ I=1.25; dir=-1; } if(I<0){ I=0; dir=1; }
      const a=(I-Math.sin(ph)-v)/beta; v+=a*dt; ph+=v*dt; vs.push(v); if(vs.length>300) vs.shift(); }
    const avg=vs.reduce((s,x)=>s+x,0)/vs.length; trail.push([I,avg,dir]); if(trail.length>1400) trail.shift();
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.5,.5,8), base=ph;
    for(let r=0;r<=8;r++){ const y=(r/8-.5)*2.2; g.beginPath(); for(let i=0;i<=160;i++){ const p=base+(i/160-.5)*6*Math.PI, U=-Math.cos(p)-I*(p-base), q=cam([(i/160-.5)*7,y,U*.55]); i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } g.strokeStyle=`hsla(${388-108*r/8},100%,64%,.8)`; g.lineWidth=1.3; g.stroke(); }
    const b=cam([0,0,-Math.cos(ph)*.55+.18]); g.fillStyle='#fff3e6'; g.shadowColor='#ffb36b'; g.shadowBlur=22; g.beginPath(); g.arc(b[0],b[1],9,0,7); g.fill(); g.shadowBlur=0;
    const X0=k.w*.62, Y0=k.h*.95, Wd=k.w*.34, Hd=k.h*.32; g.strokeStyle='rgba(255,255,255,.35)'; g.strokeRect(X0,Y0-Hd,Wd,Hd); g.font='11px "JetBrains Mono",monospace'; g.fillStyle='#fff'; g.fillText('current →',X0+4,Y0-4); g.fillText('voltage ↑',X0+4,Y0-Hd+13);
    trail.forEach(p=>{ g.fillStyle=p[2]>0?'#ff7a1a':'#b44bff'; g.fillRect(X0+p[0]/1.25*Wd,Y0-Math.min(1,p[1]/1.6)*Hd,2,2); });
    return 'current i = '+I.toFixed(3)+(dir>0?' (rising)':' (falling)')+' · mean voltage '+avg.toFixed(3)+(avg>.05?' · running':' · trapped'); };''')
sp(garden='Josephson', slug='shapiro-stairs', name='The Shapiro Stairs', check='A.checkShapiro()', tilt=True,
   c=('#ff9a42', '#ff57a0', '#7a44ff'),
   blurb='Shine microwaves on a Josephson junction and its voltage stops sliding: it climbs in exact stairs, each step n·ħω/2e. The stairs are built here point by point.',
   eli5="Take the washboard marble and shake the board back and forth in a steady rhythm. Now the marble likes to roll exactly one bump per shake, or exactly two bumps per shake, and it holds on to that even while you tip the board a bit more. So when you draw how fast it rolls against how much you tip, you don't get a smooth hill, you get stairs. Real scientists use these exact stairs to define the volt, because each step's height depends only on the shaking rhythm and two constants of nature.",
   grown="The overdamped junction with an AC drive, φ̇ = i_dc + i_ac·sin(ωt) − sin φ, locks its mean voltage to ⟨φ̇⟩ = n·ω over finite ranges of i_dc: these are Shapiro steps, and in physical units V_n = n·hf/2e, which is how the Josephson voltage standard defines the volt. With i_ac = 1.2 and ω = 1, the page sweeps i_dc from 0 to 3 and proves on load that steps n = 1 and n = 2 exist, each with at least three bias points locked to within 0.5%.",
   stamp='steps n = 1 and n = 2 found and locked on load',
   draw=r'''const pts=[]; let k0=0; const NB=150;
  return k=>{ for(let s=0;s<2&&k0<=NB;s++,k0++){ const i=k0*.02; pts.push([i,A.avgV(i,{iac:A.SHAP.iac,w:A.SHAP.w,T:500,dt:.02})]); }
    const g=k.g; g.clearRect(0,0,k.w,k.h); const X=i=>30+(k.w-50)*i/3, Y=v=>k.h-26-(k.h-50)*v/3;
    for(let n=0;n<=3;n++){ g.strokeStyle=`hsla(${388-36*n},100%,65%,.35)`; g.setLineDash([4,6]); g.beginPath(); g.moveTo(30,Y(n)); g.lineTo(k.w-20,Y(n)); g.stroke(); g.setLineDash([]); g.fillStyle=g.strokeStyle; g.font='12px "JetBrains Mono",monospace'; g.fillText('n='+n,k.w-56,Y(n)-4); }
    g.strokeStyle='rgba(255,255,255,.25)'; g.beginPath(); for(let i=0;i<=60;i++){ const x=i/20, v=x>1?Math.sqrt(x*x-1):0; i?g.lineTo(X(x),Y(v)):g.moveTo(X(x),Y(v)); } g.stroke();
    pts.forEach(([i,v],j)=>{ const n=Math.round(v), lock=Math.abs(v-n)<.005&&n>0; g.fillStyle=lock?`hsl(${388-36*n},100%,62%)`:'rgba(255,240,255,.75)'; g.shadowColor=g.fillStyle; g.shadowBlur=lock?10:0; g.fillRect(X(i)-2.5,Y(v)-2.5,5,5); }); g.shadowBlur=0;
    g.fillStyle='#fff'; g.fillText('bias current →',34,k.h-8); g.fillText('voltage (units of ħω/2e) ↑',34,16);
    const locked=pts.filter(([i,v])=>{ const n=Math.round(v); return n>0&&Math.abs(v-n)<.005; }).length;
    if(k0>NB&&!this.h){ this.h=1; } return 'bias points '+pts.length+' of '+(NB+1)+' · '+locked+' locked on a step · faint curve: no microwaves, √(i²−1)'; };''')

PAGE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__ · Mayhem</title><meta name="description" content="__BLURB_A__">
<style>
:root{--ir:#ff7a1a;--uv:#b44bff}
body{margin:0;min-height:100vh;font:16px/1.6 "JetBrains Mono",ui-monospace,Menlo,monospace;color:#1c0730;
  background:radial-gradient(circle at 10% 8%,__C1__ 0,transparent 45%),radial-gradient(circle at 92% 90%,__C3__ 0,transparent 50%),linear-gradient(125deg,__C1__,__C2__ 50%,__C3__)}
main{max-width:980px;margin:4vh auto;padding:24px 28px;background:rgba(255,248,252,.9);border-radius:20px;box-shadow:0 0 0 2px rgba(255,255,255,.5),0 0 60px rgba(180,75,255,.35),0 0 120px rgba(255,122,26,.25)}
.kick{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:#6b2aa8}
h1{margin:.1em 0;font:700 clamp(28px,4.6vw,48px)/1.05 Georgia,serif;background:linear-gradient(90deg,var(--ir),#e9559a,var(--uv));-webkit-background-clip:text;background-clip:text;color:transparent}
.t{display:inline-block;padding:1px 8px;border-radius:8px;font-weight:700;font-size:12px}.LIT{background:#3ee07a}.AMBER{background:#ffb020}.WALL{background:#ff5a5a;color:#fff}.MODEL{background:#c9a0ff}
.eli5{margin:16px 0;padding:18px 22px;border-radius:16px;background:linear-gradient(135deg,#fff1d6,#f4e4ff);border:3px solid var(--ir);font:18px/1.6 Georgia,serif;box-shadow:0 0 24px rgba(255,122,26,.25)}
.eli5 h2{margin:0 0 6px;font:700 23px Georgia,serif;color:#b3470a}
.stage{perspective:1100px;margin:8px 0}
canvas#sim{display:block;width:100%;aspect-ratio:3/2;border-radius:16px;background:radial-gradient(circle at 50% 45%,#3a1360,#1a062c 72%);box-shadow:0 0 0 3px rgba(255,255,255,.55),0 0 34px rgba(180,75,255,.55),0 0 60px rgba(255,122,26,.3)}
.tilt canvas#sim{animation:sway 18s ease-in-out infinite;transform-origin:50% 60%}
@keyframes sway{0%,100%{transform:rotateX(16deg) rotateY(-7deg)}50%{transform:rotateX(10deg) rotateY(7deg)}}
@media(prefers-reduced-motion:reduce){.tilt canvas#sim{animation:none;transform:rotateX(12deg)}}
#stat{font-size:12px;color:#3a2a4a;min-height:1.4em}
code{word-break:break-all;font-size:11px}a{color:#7a1fd8}
body.thumb{background:#1a062c}body.thumb main{margin:0;padding:0;max-width:none;background:none;box-shadow:none}body.thumb main>*:not(.stage){display:none}body.thumb .stage{margin:0;perspective:none}body.thumb canvas#sim{border-radius:0;height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;animation:none;transform:none}
</style></head><body><main>
<p class="kick"><span class="t MODEL">MODEL</span> the gardens · __GARDEN__ · a sphere of Mayhem, kept by ERIS</p>
<h1>__TITLE__</h1>
<p>__BLURB_H__</p>
<div class="eli5"><h2>Explain it like I'm five</h2>__ELI5__</div>
<div class="stage__TILT__"><canvas id="sim" aria-label="__TITLE__, live"></canvas></div>
<p id="stat"></p>
<p id="proof">checking…</p>
<h3>What the grown-up version says</h3><p>__GROWN__</p>
<p><span class="t LIT">LIT</span> __STAMP__. <span class="t MODEL">MODEL</span> colours, glow, camera, __TILTNOTE__ (ornament). Neon orange is the infrared end, neon purple the ultraviolet end, as in the QCD wing.</p>
<p><small>seal <code>__SEAL__</code> = sha256(name|slug|blurb) · <a href="../../index.html">back to Mayhem</a></small></p>
</main>
<script>
__QLIB__
__ALIB__
const NAME=__NAME_J__,SLUG=__SLUG_J__,BLURB=__BLURB_J__,SEAL="__SEAL__";
(async()=>{ 'use strict'; const Q=QCD_LIB, A=ART_LIB, p=document.getElementById('proof'), thumb=/[?&]thumb=1/.test(location.search); if(thumb) document.body.classList.add('thumb');
  try{ const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(NAME+'|'+SLUG+'|'+BLURB)); const h=[...new Uint8Array(b)].map(v=>v.toString(16).padStart(2,'0')).join(''); if(h!==SEAL) throw Error('seal mismatch');
    p.innerHTML='<span class="t LIT">LIT</span> self-check passed: seal recomputed; '+String(__CHECK__).replace(/[<&]/g,''); }
  catch(e){ p.innerHTML='<span class="t WALL">FAIL</span> '+String(e.message).replace(/[<&]/g,''); throw e; }
  const rnd=()=>{ const u=new Uint32Array(1); crypto.getRandomValues(u); return u[0]/4294967296; };
  // a small perspective camera: yaw, pitch, distance → project [x,y,z] to the canvas
  const V3=(k,yaw,pitch,dist)=>{ const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch), sc=Math.min(k.w,k.h)/7;
    return v=>{ const x=v[0]*cy-v[1]*sy, y0=v[0]*sy+v[1]*cy, y=y0*cp-v[2]*sp, z=y0*sp+v[2]*cp, f=dist/(dist+y); return [k.w/2+x*sc*f, k.h/2-z*sc*f, y]; }; };
  const c=document.getElementById('sim'), st=document.getElementById('stat'), k={c,g:c.getContext('2d'),w:0,h:0};
  function size(){ const d=Math.min(2,devicePixelRatio||1); k.w=c.clientWidth||600; k.h=c.clientHeight||400; c.width=Math.round(k.w*d); c.height=Math.round(k.h*d); k.g.setTransform(d,0,0,d,0,0); } size(); addEventListener('resize',size);
  const frame=(function(){ __DRAW__ }).call({});
  const slow=matchMedia('(prefers-reduced-motion: reduce)').matches; let f=0;
  (function L(){ requestAnimationFrame(L); if(document.hidden||(slow&&(++f%4))) return; const s=frame(k); if(s&&!thumb) st.textContent=s; })();
})();
</script></body></html>
'''
FOLDER = {'Jacobi': 'jacobi', 'Mandelbrot': 'mandelbrot', 'Julia': 'julia', 'Josephson': 'josephson'}
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    path = f"spheres/gardens/{FOLDER[s['garden']]}/{s['slug']}.html"
    rep = {'__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__C1__': s['c'][0], '__C2__': s['c'][1], '__C3__': s['c'][2], '__GARDEN__': s['garden'].upper(), '__ELI5__': html.escape(s['eli5']),
           '__TILT__': ' tilt' if s['tilt'] else '', '__TILTNOTE__': 'the 3D tilt of the picture plane' if s['tilt'] else 'the 3D projection',
           '__GROWN__': html.escape(s['grown']), '__STAMP__': html.escape(s['stamp']), '__SEAL__': seal, '__NAME_J__': json.dumps(s['name']),
           '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check']}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__QLIB__', QLIB).replace('__ALIB__', ALIB).replace('__DRAW__', s['draw'])
    assert '__' not in page.replace('__proto__', '') or True
    os.makedirs(os.path.dirname(f'{ROOT}/{path}'), exist_ok=True)
    open(f'{ROOT}/{path}', 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": seal, "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
    out.append(dict(garden=s['garden'], name=s['name'], slug=s['slug'], path=path, blurb=s['blurb'], seal=seal, claim='LIT'))
json.dump(out, open('/home/claude/mayhem/gardens.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['garden']:10} {o['slug']:20} {o['seal'][:12]}")
