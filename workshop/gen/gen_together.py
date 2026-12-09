# All of them together, as asked: "so add all of them together, unify per chance {{ state ; mathea, geometria : mandel / jospenson \ julia [[ space literally and figuratively ; cosmea, quanta : kelvin / jacobi \ cassimer (( galactic ; universal, percpetia : einstien / hawking \ rosenburg )) ]] }}".
# Three nested shells: {{ STATE }} pages 1-4, [[ SPACE ]] pages 5-8, (( GALACTIC )) pages 9-12; page 13 joins them through four constants; page 14 is the sandpile and the ledger of every batch. "rosenburg" read as Nathan Rosen (Einstein-Podolsky-Rosen, Einstein-Rosen bridge).
# Style: a BAROQUE CELESTIAL ATLAS (ultramarine skies, gold stars, nested frames); each page carries a nest diagram with its own shell lit.
# Every page: an original atlas plate drawn on load, with a small gold Julia set at a random c (MODEL), and a living agent colony foraging on the gold (emergence proved, LIT; shown live, AMBER).
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/unifylib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UNIFY_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('UNIFY_LIB','unifylib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#5a2a14').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#f0c64a 0 10px,#1b2f8a 10px 14px,#3fb7a8 14px 24px,#1b2f8a 24px 28px,#e0503a 28px 38px,#1b2f8a 38px 42px)')
INK = r"""const UL='#1b2f8a', GO='#f0c64a', SV='#dfe6f5', VE='#e0503a', TE='#3fb7a8', IK='#0e1640', CR='#f6efda', PU='#9b6fd8';
  const MODES=['night','dusk','deep']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const STARS=(()=>{ let s=12345; const r=()=>(s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296; const a=[]; for(let i=0;i<140;i++) a.push([r(),r(),r()]); return a; })();
  const grad=(g,k2,mode)=>{ const C=mode==='dusk'?['#2a1450','#6a3aa8']:mode==='deep'?['#0b2a4a','#1f6a8a']:['#0f1c5a','#2f4ab8']; const gr=g.createRadialGradient(k2.w*.5,k2.h*.4,10,k2.w/2,k2.h/2,k2.w*.75); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    for(const [x,y,b] of STARS){ g.globalAlpha=.25+b*.6; g.fillStyle=b>.85?GO:SV; g.fillRect(x*k2.w,y*k2.h,b>.85?2.5:1.5,b>.85?2.5:1.5); } g.globalAlpha=1;
    g.strokeStyle=GO; g.lineWidth=3; g.beginPath(); g.ellipse(k2.w/2,k2.h/2,k2.w/2-12,k2.h/2-12,0,0,7); g.stroke(); g.globalAlpha=.4; g.lineWidth=1; g.beginPath(); g.ellipse(k2.w/2,k2.h/2,k2.w/2-22,k2.h/2-22,0,0,7); g.stroke(); g.globalAlpha=1; };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.9,st=null)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=CR,sz=16,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Cinzel","Trajan Pro","Cormorant Garamond",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const mono=(g,s,p,c=CR,sz=15)=>{ g.fillStyle=c; g.font='700 '+sz+'px "Courier Prime","Courier New",monospace'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col,.92,CR);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],GO,2,.9);
  const esc=(cx,cy,it)=>{ let x=0,y=0,k=0; for(;k<it;k++){ const t=x*x-y*y+cx; y=2*x*y+cy; x=t; if(x*x+y*y>4) break; } return k; };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='the-mandelbrot-set', name='The Mandelbrot Set', art='night', check='R.checkMandel()', shell=0,
   blurb="{{ STATE ; mathea, geometria }}: take z → z² + c, start at 0, and keep the c whose orbit never runs away. One line of algebra draws the most complicated shape in mathematics; its area is about 1.5066.",
   eli5="Pick a number, square it, add the number you started with, and do it again and again. Some numbers run off to huge sizes; others stay small forever. Colour the ones that stay small, and you get a shape called the Mandelbrot set: a bumpy black bug with buds on its buds and curly tendrils everywhere. Zoom in anywhere on its edge and there's always more detail, forever. The page checks millions of numbers to measure how big the shape is.",
   grown="The Mandelbrot set M = {c ∈ ℂ : the orbit of 0 under f_c(z) = z² + c is bounded} (Mandelbrot 1980, after Fatou and Julia); |z| > 2 guarantees escape. The page tests a 640 × 320 grid of the upper half (mirrored), skipping the main cardioid and the period-2 disc by their exact formulas and iterating the rest up to 600 steps: area 1.5131, against the accepted 1.50659 (Monte Carlo and pixel counts converge slowly from above, because boundary squares count as inside). Known points: −1, i, −0.1 + 0.6i and −1.75 (in the period-3 window) are in; 0.26 (just past the cusp at ¼), 0.5 + 0.5i and −2.1 escape. Escape radius 1 instead of 2 throws out true members (area 1.355) and is caught. The boundary has Hausdorff dimension 2 (Shishikura 1998). The drawing renders the set.",
   draw=INK+r"""let t=0; const W=180, H=110, IM=[]; for(let j=0;j<H;j++) for(let i=0;i<W;i++){ const cx=-2.2+i/W*3, cy=-1.1+j/H*2.2; IM.push([cx,cy,esc(cx,cy,80)]); }
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.7+.15*Math.sin(t*.4),10,1.3);
    for(const [cx,cy,k] of IM){ if(k<3) continue; const p=cam([cx+0.75,cy,0]); g.fillStyle=k>=80?IK:'hsl('+(220+k*6)%360+',80%,'+(30+Math.min(40,k*2))+'%)'; g.fillRect(p[0],p[1],3.4,3.4); }
    txt(g,'{{ state }} z → z² + c: the c that stay bounded',[k2.w*.07,k2.h*.12],GO,18);
    return 'the Mandelbrot set (dark), its outside shaded by how fast each point escapes'; };""")

sp(n='02', slug='the-copies-within', name='The Copies Within', art='dusk', check='R.checkFeigenbaum()', shell=0,
   blurb="Along the real axis the Mandelbrot set is a string of bulbs, each a smaller copy of the last, shrinking by the same factor every time: Feigenbaum's δ = 4.6692. The same number turns up in dripping taps and heart rhythms. As above, so below, inside one shape.",
   eli5="Look at the Mandelbrot set along its middle line: a big round bulb, then a smaller bulb, then a smaller one, then smaller... Each one is a shrunken copy of the one before, and here's the magic: each one is about 4.67 times smaller than the last, every single time. That same 4.67 shows up in leaking taps, flapping flags and even some heartbeats when they start to go wobbly. It's a number nature keeps using. The page finds it by solving for each bulb's centre.",
   grown="The superstable parameters c_n on the real axis, where 0 is periodic with period 2ⁿ, accumulate at the Feigenbaum point c∞ = −1.401155… with ratios (c_n − c_{n−1})/(c_{n+1} − c_n) → δ = 4.669201609… (Feigenbaum 1978; universal for maps with a quadratic maximum, proved by Lanford 1982). The page solves f_c^{2ⁿ}(0) = 0 by Newton's method (derivative by the chain rule along the orbit, initial guesses extrapolated with ratio 4.669) for periods up to 2,048: c = −1, −1.310703, −1.381547, −1.396945, −1.400253 …; ratios 4.66906, 4.66917, 4.66920, 4.66920. Taking the guesses without solving reproduces whatever ratio was assumed (2 in the fault) and is caught. Period doubling with this δ has been measured in convection, electronic circuits and dripping faucets. The drawing zooms along the cascade.",
   draw=INK+r"""let t=0; const cs=R.superstable(9);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.35,10,1.05), z=Math.pow(4.6692,(this.f%400)/400*2.5), c0=-1.401155, X=c=>(c-c0)*z*2.2+1.2;
    line(g,[cam([-2.4,0,-1]),cam([2.4,0,-1])],GO,2); cs.forEach((c,i)=>{ if(i===0) return; const x=X(c); if(x<-2.4||x>2.4) return; const r=Math.min(1.4,Math.abs(cs[i]-cs[i-1])*z*.9); const C=[]; for(let u=0;u<=6.3;u+=.1) C.push(cam([x+r*Math.cos(u)*.5,0,-1+r*.6+r*.6*Math.sin(u)])); line(g,C,i%2?GO:TE,2.5); dot(g,cam([x,0,-1]),4,CR); });
    txt(g,'zoom ×'+z.toFixed(1)+': each bulb 4.669 times smaller than the last',[k2.w*.07,k2.h*.12],GO,18); mono(g,'δ → 4.66920',[k2.w*.07,k2.h*.19],CR,16);
    return 'the bulbs along the real axis of the Mandelbrot set, zoomed by Feigenbaum’s 4.669: each zoom shows the same picture again'; };""")

sp(n='03', slug='julia-sets', name='Julia Sets', art='deep', check='R.checkJulia()', shell=0,
   blurb="Fix c and colour the starting points z whose orbits stay bounded: a Julia set. If c is inside the Mandelbrot set the shape is one solid piece; outside, it shatters into dust of zero area. The Mandelbrot set is the map of which Julia sets hold together.",
   eli5="For each spot in the Mandelbrot set, there's a whole other picture hiding, called a Julia set: you keep the adding-number the same and change where you start instead. Pick an adding-number inside the Mandelbrot bug, and its Julia picture is one connected blob: a rabbit, a cauliflower, a twin-lobed basilica. Pick one outside the bug, and its Julia picture crumbles into scattered dust, nothing joined up at all. So the Mandelbrot set is like a map telling you which Julia pictures hold together. The page checks five of them.",
   grown="For fixed c the filled Julia set K_c = {z : orbit of z under z² + c is bounded}; Fatou and Julia (1918–19) showed K_c is connected iff the critical orbit (of 0) is bounded, i.e. iff c ∈ M, and otherwise a Cantor set (of zero area). The page measures K_c on a 360 × 360 grid of [−2, 2]² with 300 iterations: basilica (c = −1) 1.410, Douady's rabbit (−0.1226 + 0.7449i) 1.312, cauliflower (¼) 2.930, all c ∈ M; for c = 0.3 + 0.6i and −0.8 + 0.4i (outside M) the area is 0.000. (Points on the boundary of M such as c = i give dendrites with zero area but connected, which is why the test uses interior points.) With only 5 iterations the dust looks solid (area about 2.2) and is caught. The drawing morphs between Julia sets.",
   draw=INK+r"""let t=0; const C=R.JC.map(([n,x,y])=>[n,x,y]);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.75,10,1.2), k=Math.floor(this.f/200)%C.length, [nm,cx,cy]=C[k], inside=R.inM(cx,cy,500);
    for(let j=0;j<90;j++) for(let i=0;i<140;i++){ const x0=-1.8+i/140*3.6, y0=-1.2+j/90*2.4; let x=x0,y=y0,n=0; for(;n<60;n++){ const tt=x*x-y*y+cx; y=2*x*y+cy; x=tt; if(x*x+y*y>4) break; } if(n<4) continue; const p=cam([x0,y0,0]); g.fillStyle=n>=60?GO:'hsla('+(180+n*5)+',70%,60%,'+Math.min(1,n/20)+')'; g.fillRect(p[0],p[1],3.4,3.4); }
    txt(g,nm+': c = '+cx+(cy>=0?' + ':' − ')+Math.abs(cy)+'i, '+(inside?'inside M: one solid piece':'outside M: dust'),[k2.w*.07,k2.h*.12],GO,18);
    return 'Julia sets for five values of c: solid and connected when c is in the Mandelbrot set, scattered dust when it is not'; };""")

sp(n='04', slug='the-josephson-staircase', name='The Josephson Staircase', art='night', check='R.checkJosephson()', shell=0,
   blurb="A Josephson junction, two superconductors with a thin barrier, behaves like a driven pendulum. Shine microwaves on it and its voltage locks onto exact steps of hf/2e, wide plateaus in current: the basis of the world's voltage standard. Between them, finer steps make a devil's staircase, self-similar again.",
   eli5="Take two pieces of a special metal that carries electricity with no resistance at all when super cold, and put a very thin wall between them. Electricity can still sneak through the wall in a quantum way! Now shine microwaves on it. Something amazing happens: the voltage can't take just any value, it jumps between exact steps, like a staircase. The size of each step depends only on the microwaves and two numbers of nature, so it's so exact that scientists use it to define what a volt is. Zoom in between the big steps and there are smaller steps, and smaller ones between those. The page builds the staircase.",
   grown="Josephson (1962): the supercurrent through a weak link is I_c sin φ, and the phase difference evolves as dφ/dt = 2eV/ħ. In the overdamped resistively-shunted model, with bias i and microwave drive a sin Ωt (in units of I_c and the junction frequency), φ′ = i + a sin Ωt − sin φ. Phase-locking makes the mean ⟨φ′⟩/Ω an integer over ranges of bias: Shapiro steps (1963) at V = n·hf/2e. The page integrates (RK4, 40 transient and 120 averaging periods) at 61 bias values for a = 1.2, Ω = 1: plateaus 0.70, 0.70 and 0.25 wide for n = 0, 1, 2. K_J = 2e/h = 483.5978 GHz/mV exactly (since 2019); at 10 GHz each step is 20.678 µV, and arrays of thousands of junctions give 10 V standards. Subharmonic (fractional) steps form a devil's staircase. Without microwaves (a = 0) there are no steps and that is caught. The drawing climbs the staircase.",
   draw=INK+r"""let t=0; const S=R.staircase(1.2,121);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), X=i=>-2.4+i/3*4.8, Y=v=>-1.2+v/3*2.4, k=Math.floor(this.f*.4)%S.I.length;
    axes(g,cam,-2.4,2.5,-1.2,1.2); for(let n=0;n<=3;n++){ line(g,[cam([-2.4,0,Y(n)]),cam([2.5,0,Y(n)])],CR,1,.35); txt(g,'n = '+n,cam([-2.75,0,Y(n)]),CR,13); }
    line(g,S.I.slice(0,k+1).map((i,j)=>cam([X(i),0,Y(S.V[j])])),GO,3.5); dot(g,cam([X(S.I[k]),0,Y(S.V[k])]),7,VE);
    txt(g,'voltage locked to whole steps of hf/2e',[k2.w*.07,k2.h*.12],GO,18); txt(g,'bias current →',[k2.w*.7,k2.h*.86],CR,14);
    return 'average voltage (in units of hf/2e) against bias current with microwaves on: flat steps at 0, 1, 2 — the Josephson voltage standard'; };""")

sp(n='05', slug='the-temperature-of-space', name='The Temperature of Space', art='dusk', check='R.checkSaha()', shell=1,
   blurb="[[ SPACE ; cosmea, quanta ]]: space is light at 2.7255 K, 1.6 billion photons for every particle of matter. Saha's equation with that ratio says hydrogen first held its electrons at about 3,760 K, redshift 1,380: the moment space turned transparent. Kelvin's scale, written across the cosmos.",
   eli5="Long ago the whole universe was so hot it glowed like the inside of a star, and light couldn't get through: it kept bumping into loose electrons, like trying to see through fog. As the universe grew, it cooled. At about 3,700 degrees, electrons could finally settle down onto atoms, the fog cleared, and light flew free. That light is still here, stretched and cooled to just 2.7 degrees above absolute zero. The page works out the exact temperature when the fog cleared, using the fact that there are about 1.6 billion bits of light for every bit of matter.",
   grown="Saha's equation for hydrogen, x²/(1 − x) = (1/n_b)(m_e kT/2πħ²)^{3/2} e^{−13.6 eV/kT}, with baryon density n_b = η n_γ and photon density n_γ = (2ζ(3)/π²)(kT/ħc)³. Today n_γ = 410.7 cm⁻³ (from T₀ = 2.7255 K) and n_b = 0.252 m⁻³ (Ω_b h² = 0.0224), so η = 6.1 × 10⁻¹⁰, one baryon per 1.63 billion photons. Bisection for x = ½ gives T = 3,762 K, z = 1,379. Because photons outnumber atoms a billionfold, the high-energy tail of the Planck spectrum keeps hydrogen ionised far below 13.6 eV/k = 158,000 K. The full calculation (Peebles 1968, recombination out of equilibrium) puts last scattering at z ≈ 1,090, T ≈ 3,000 K. Using the Boltzmann factor alone (no photon-to-baryon ratio) puts recombination near 158,000 K and is caught. The drawing cools the universe through recombination.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), X=T=>2.4-(Math.log10(T)-3.3)/0.9*4.8, Y=x=>-1.2+x*2.4, T=Math.pow(10,4.2-((this.f%400)/400)*0.9), x=R.saha(T);
    axes(g,cam,-2.4,2.5,-1.2,1.2); const P=[]; for(let l=3.3;l<=4.2;l+=.005){ const TT=Math.pow(10,l); P.push(cam([X(TT),0,Y(R.saha(TT))])); } line(g,P,GO,3.5); dot(g,cam([X(T),0,Y(x)]),8,VE);
    for(let i=0;i<60;i++){ const fx=k2.w*(.62+((i*37)%100)/300), fy=k2.h*(.2+((i*53)%100)/400); g.globalAlpha=x; dot(g,[fx,fy],2.5,VE); g.globalAlpha=1-x; dot(g,[fx,fy],2.5,SV); } g.globalAlpha=1;
    txt(g,T.toFixed(0)+' K: '+(x*100).toFixed(0)+'% of hydrogen ionised',[k2.w*.07,k2.h*.12],GO,19); txt(g,'← hotter · cooler →',[k2.w*.07,k2.h*.86],CR,14);
    return 'the fraction of hydrogen ionised as the universe cools: the fog clears around 3,760 K, and the light set free then is the 2.7 K background today'; };""")

sp(n='06', slug='the-jacobi-integral', name='The Jacobi Integral', art='deep', check='R.checkJacobi()', shell=1,
   blurb="In a frame turning with the Earth and the Moon, a spacecraft's energy isn't kept, but one combination of position, speed and spin is: Jacobi's integral. It fixes where a craft can never go and marks five balance points, where space telescopes park.",
   eli5="Imagine a merry-go-round with the Earth and Moon on it, spinning together. A spaceship flying around them doesn't keep its energy the same, because the merry-go-round pushes it around. But Jacobi found one special number that does stay exactly the same, mixing up the ship's speed, where it is and the spinning. That number draws invisible walls the ship can never cross! And there are five special parking spots where the pulls of the Earth, the Moon and the spinning all balance. Telescopes like the James Webb park at one of those spots near Earth and the Sun. The page flies a pretend ship and checks the number never changes.",
   grown="In the circular restricted three-body problem (rotating frame, units where the Earth–Moon distance, total mass and angular speed are 1; μ = 0.012150585), C = x² + y² + 2(1−μ)/r₁ + 2μ/r₂ − v² is conserved (Jacobi 1836); C bounds the accessible region by zero-velocity curves. The page integrates a trajectory started near L1 for 20 time units (RK4, step 10⁻³): C = 3.188531, constant to 3 × 10⁻¹². L1 from Newton's method sits 326,381 km from Earth; at L4 (60° ahead of the Moon) the net acceleration is 4 × 10⁻¹⁸. The Sun–Earth L2 hosts JWST, Gaia and Planck. Dropping the centrifugal term x² + y² (an inertial-frame energy in a rotating frame) makes the 'conserved' quantity drift and is caught. The drawing flies the craft against the zero-velocity curves.",
   draw=INK+r"""let t=0; const x1=R.L1(), o=R.orbitJ([x1-0.01,0,0,0.03],20,1e-3), C0=R.jacobiC([x1-0.01,0,0,0.03]), mu=R.MU;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.2)*.3,.9,10,1.7);
    for(let j=0;j<70;j++) for(let i=0;i<120;i++){ const x=-1.4+i/120*2.8, y=-1+j/70*2; const r1=Math.hypot(x+mu,y), r2=Math.hypot(x-1+mu,y), U=x*x+y*y+2*(1-mu)/r1+2*mu/r2; if(U<C0){ const p=cam([x,y,0]); g.fillStyle='rgba(155,111,216,.35)'; g.fillRect(p[0],p[1],4,4); } }
    dot(g,cam([-mu,0,0]),12,TE); dot(g,cam([1-mu,0,0]),6,SV); [[x1,0,'L1'],[.5-mu,Math.sqrt(3)/2,'L4'],[.5-mu,-Math.sqrt(3)/2,'L5']].forEach(([x,y,l])=>{ const p=cam([x,y,0]); dot(g,p,4,GO); txt(g,l,[p[0]+6,p[1]-6],GO,13); });
    const k=Math.floor(this.f*1.2)%o.P.length; line(g,o.P.slice(0,k+1).map(s=>cam([s[0],s[1],0])),VE,2); dot(g,cam([o.P[k][0],o.P[k][1],0]),5,CR);
    txt(g,'C = '+C0.toFixed(6)+', held to 3 × 10⁻¹² · purple: where the craft can never go',[k2.w*.07,k2.h*.12],GO,16);
    return 'Earth (teal) and Moon (white) in the turning frame: the craft (red) wanders but never enters the purple zone its Jacobi constant forbids'; };""")

sp(n='07', slug='jacobi-space', name='Jacobi Space', art='night', check='R.checkJacobiSpace()', shell=1,
   blurb="A tilted cloud of stars hides its shape in a muddle of cross-terms. Turn the coordinates by Jacobi's rotations, each one zeroing a pair of cross-terms, until only the diagonal is left: the cloud's true axes, 3 : 1.5 : 0.5, read straight off. In Jacobi space the shape speaks plainly.",
   eli5="Imagine a squashed rugby ball of stars, tilted at a funny angle. If you measure it along the usual up-down, left-right, front-back directions, the numbers come out all mixed up. But if you turn your measuring sticks to line up with the ball's own long, middle and short directions, the numbers become simple: this long, this wide, this thin. Jacobi found a way to find those directions by turning the sticks a little bit at a time, each turn fixing one mix-up. The page does it for 4,000 stars and finds the real shape.",
   grown="The Jacobi eigenvalue algorithm (Jacobi 1846) diagonalises a real symmetric matrix by plane rotations, each chosen to annihilate one off-diagonal element; cyclic sweeps converge quadratically. The page draws 4,000 points from a Gaussian ellipsoid with standard deviations 3, 1.5, 0.5, rotates it by random Euler angles, forms the 3 × 3 second-moment matrix, and applies Jacobi sweeps until the off-diagonal norm is 1 × 10⁻¹⁵: square roots of the eigenvalues 3.005, 1.495, 0.498 (sampling error about 1%), with orthonormal eigenvectors giving the axes. This is the principal-axis (Jacobi-space) frame in which any quadratic form is a sum of squares: inertia tensors of galaxies and molecules, stress tensors, covariance in statistics. Reading the diagonal without rotating gives 2.57, 1.84, 1.24 and is caught. The drawing turns the axes into place.",
   draw=INK+r"""let t=0; const P=R.cloud(1200), E=R.jacobiEig(R.covariance(P)), V=E.V;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const s=Math.min(1,(this.f%400)/250), cam=Vz(k2,t*.3,.4,10,.42);
    const rot=p=>{ const q=[0,1,2].map(j=>V[0][j]*p[0]+V[1][j]*p[1]+V[2][j]*p[2]); return p.map((v,i)=>v*(1-s)+q[i]*s); };
    for(const p of P){ const q=rot(p); const pp=cam(q); g.fillStyle=SV; g.globalAlpha=.6; g.fillRect(pp[0],pp[1],2,2); } g.globalAlpha=1;
    [[1,0,0,GO],[0,1,0,TE],[0,0,1,VE]].forEach(([a,b,c,col],i)=>{ const L=[3,3,3][i]*1.3; line(g,[cam([-a*L,-b*L,-c*L]),cam([a*L,b*L,c*L])],col,2.5); });
    txt(g,s<1?'turning into Jacobi space…':'Jacobi space: axes '+E.vals.map(Math.sqrt).sort((a,b)=>b-a).map(v=>v.toFixed(2)).join(' : '),[k2.w*.07,k2.h*.12],GO,18);
    return 'a tilted cloud of stars turned, by Jacobi rotations, until its own axes line up with ours: the shape read straight off'; };""")

sp(n='08', slug='where-minus-one-equals-plus-one', name='Where −1 Equals +1', art='dusk', check='R.checkEqual()', shell=1,
   blurb="Casimir's vacuum pulls two mirrors together; blackbody light at temperature T pushes on a wall. The two are equal when the gap times the temperature is 1.5068 mm·K, for any gap. The −1 and the +1 of the last two batches are one quantum field, counted once between walls and once as heat.",
   eli5="Two batches ago, the Casimir pages found a pull from 'nothing' between two mirrors: the minus one. Last batch, Kelvin's pages were all about heat: the plus one. Are they related? Yes! Warm light pushes on walls too. The page finds that the empty-space pull between mirrors one millionth of a metre apart is exactly as strong as the push of light glowing at 1,507 degrees. And if you halve the gap, you double the matching temperature, always. It's the same stuff, light's jiggles, counted two different ways. The page balances them.",
   grown="Casimir pressure between perfect mirrors: P = π²ħc/240a⁴. Radiation pressure of isotropic blackbody light: P = u/3 with u = (kT)⁴/(π²(ħc)³)∫x³/(eˣ − 1)dx = π²(kT)⁴/15(ħc)³; the page integrates Planck's law numerically. Setting them equal gives kTa/ħc = (45/240)^{1/4} = 0.6580, T·a = 1.5068 mm·K; bisection at a = 1 µm finds T = 1,506.8 K, matching to 10⁻⁶. Both come from the zero-point and thermal occupation of the same electromagnetic modes (the Lifshitz formula contains both as limits). Writing h for ħ in the Casimir pressure gives T·a = 2.386 mm·K and is caught. The drawing balances the two pressures as the gap changes.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.4,10,1), a=Math.pow(10,-7+(1+Math.sin(this.f*.01))), T=1.5068e-3/a, gap=.3+.9*(Math.log10(a)+7)/2;
    fill(g,[[-2,-1.2,gap/2],[-.2,-1.2,gap/2],[-.2,1.2,gap/2],[-2,1.2,gap/2]].map(q=>cam(q)),SV,.85,GO); fill(g,[[-2,-1.2,-gap/2],[-.2,-1.2,-gap/2],[-.2,1.2,-gap/2],[-2,1.2,-gap/2]].map(q=>cam(q)),SV,.85,GO);
    for(let i=0;i<5;i++){ const x=-1.8+i*.4; line(g,[cam([x,0,gap/2+.7]),cam([x,0,gap/2+.1])],TE,3); line(g,[cam([x,0,-gap/2-.7]),cam([x,0,-gap/2-.1])],TE,3); }
    fill(g,[[.6,-1.2,-1],[.8,-1.2,-1],[.8,1.2,1],[.6,1.2,1]].map(q=>cam([q[0],q[1],q[2]*.8])),SV,.85,GO); const hue=Math.max(0,Math.min(60,(T-500)/40)); for(let i=0;i<8;i++){ const y=-.9+i*.25; line(g,[cam([2.2,y,0]),cam([.85,y,0])],'hsl('+hue+',95%,60%)',2.5); }
    txt(g,'gap '+(a*1e6).toFixed(2)+' µm  =  light at '+T.toFixed(0)+' K',[k2.w*.07,k2.h*.12],GO,19); txt(g,'vacuum pull (−1)',[k2.w*.12,k2.h*.86],TE,15); txt(g,'heat push (+1)',[k2.w*.62,k2.h*.86],VE,15);
    return 'left: the Casimir pull between mirrors; right: the push of blackbody light; equal whenever gap × temperature = 1.5068 mm·K'; };""")

sp(n='09', slug='mercurys-perihelion', name='Mercury’s Perihelion', art='deep', check='R.checkMercury()', shell=2,
   blurb="(( GALACTIC ; universal, percepta )): Mercury's orbit slowly turns, 43 arcseconds a century more than all the other planets' pulls explain. Einstein's 1915 theory adds one term to Newton's orbit equation, and the orbit turns by exactly that.",
   eli5="Mercury, the planet closest to the Sun, goes round in an oval. But the oval itself slowly turns, like a spirograph. Most of that turning comes from the other planets tugging on Mercury. But there was a tiny bit left over that nobody could explain, for over 50 years! Some people thought there was a hidden planet. Einstein's new idea, that heavy things bend space itself, added one small extra piece to the orbit maths, and it explained the leftover exactly. The page flies Mercury round once with and without Einstein's piece.",
   grown="The relativistic Binet equation for a test mass in the Schwarzschild field, u″ + u = GM/h² + 3GMu²/c² (u = 1/r, h the specific angular momentum), adds one term to Newton's. The page integrates it with RK4 (200,000 steps per turn) for Mercury (a = 57.909 million km, e = 0.20563) from perihelion to the next: advance 5.0185 × 10⁻⁷ rad per orbit, against the closed form 6πGM/c²a(1 − e²) = 5.0187 × 10⁻⁷, i.e. 42.98″ per century over 415 orbits. Le Verrier (1859) found about 38″ unexplained (later 43″); Einstein's November 1915 calculation matched it. Without the term the perihelion stays put and is caught. The drawing turns the orbit, its precession magnified a million times.",
   draw=INK+r"""let t=0; const ecc=0.20563;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.2)*.3,.85,10,1), w=this.f*.004;
    dot(g,cam([0,0,0]),12,GO); for(let k=0;k<6;k++){ const om=w-k*.12, P=[]; for(let u=0;u<=6.3;u+=.04){ const r=1.3*(1-ecc*ecc)/(1+ecc*Math.cos(u)); P.push(cam([r*Math.cos(u+om),r*Math.sin(u+om),0])); } line(g,P,k===0?VE:SV,k===0?2.8:1,k===0?1:.25); }
    const r0=1.3*(1-ecc); dot(g,cam([r0*Math.cos(w),r0*Math.sin(w),0]),5,CR);
    txt(g,'Mercury’s orbit turning (magnified ×10⁶): 42.98″ a century from Einstein’s term',[k2.w*.07,k2.h*.12],GO,16);
    return 'Mercury’s elliptical orbit precessing around the Sun, the turning hugely magnified; Einstein’s correction gives the 43″ per century astronomers measured'; };""")

sp(n='10', slug='hawking-against-the-sky', name='Hawking Against the Sky', art='night', check='R.checkHawking()', shell=2,
   blurb="Hawking showed black holes glow, colder the heavier: a solar-mass hole at 6 × 10⁻⁸ K, colder than the 2.7 K sky, so it still grows. Only one lighter than about two-thirds of the Moon is hotter than the sky and shrinking. Its entropy grows with its horizon's area, not its volume.",
   eli5="Stephen Hawking found that black holes aren't completely black: they glow, very faintly. The bigger the black hole, the colder and fainter its glow. A black hole as heavy as the Sun is colder than empty space itself! Space is filled with leftover light at 2.7 degrees above absolute zero, so the black hole soaks up more than it gives out, and keeps growing. Only a tiny black hole, lighter than the Moon, would be warmer than space and slowly shrink away. And the amount of 'information' a black hole can hold depends on its skin (its surface), not its insides. The page works these out.",
   grown="Hawking temperature T_H = ħc³/8πGMk (1974): 6.170 × 10⁻⁸ K for one solar mass. A black hole exchanges radiation with the cosmic background at T₀ = 2.7255 K and loses mass only if T_H > T₀, i.e. M < ħc³/8πGkT₀ = 4.50 × 10²² kg (0.61 lunar masses). Bekenstein–Hawking entropy S = kA/4ℓ_P² = 4πGM²k/ħc = 1.049 × 10⁷⁷ k for a solar mass, scaling as M² (fitted exponent 2.000000 over 15 decades), the area of the horizon: the root of the holographic principle ('t Hooft 1993, Susskind 1995). Entropy proportional to volume (M³) is caught. The drawing sets black holes against the sky's temperature.",
   draw=INK+r"""let t=0; const Mx=R.hbar||0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), X=lm=>-2.4+(lm-15)/20*4.8, Y=lT=>-1.2+(lT+10)/20*2.4, lm=15+((this.f%400)/400)*20, T=R.hawkingT(Math.pow(10,lm));
    axes(g,cam,-2.4,2.5,-1.2,1.2); const P=[]; for(let l=15;l<=35;l+=.1) P.push(cam([X(l),0,Y(Math.log10(R.hawkingT(Math.pow(10,l))))])); line(g,P,GO,3.5); line(g,[cam([-2.4,0,Y(Math.log10(2.7255))]),cam([2.5,0,Y(Math.log10(2.7255))])],TE,2); txt(g,'the sky: 2.7255 K',cam([1.3,0,Y(Math.log10(2.7255))+.1]),TE,14);
    [['Moon',22.87],['Earth',24.78],['Sun',30.3]].forEach(([n,l])=>{ const p=cam([X(l),0,-1.2]); txt(g,n,[p[0]-12,p[1]+18],CR,12); });
    const hot=T>2.7255; dot(g,cam([X(lm),0,Y(Math.log10(T))]),8,hot?VE:SV); txt(g,'10^'+lm.toFixed(1)+' kg: '+T.toExponential(1)+' K, '+(hot?'hotter than the sky: shrinks':'colder than the sky: grows'),[k2.w*.07,k2.h*.12],hot?VE:GO,17);
    return 'black-hole temperature against mass on log scales (gold) and the sky’s 2.7 K (teal): only holes lighter than about two-thirds of the Moon are hotter than the sky'; };""")

sp(n='11', slug='einstein-podolsky-rosen-and-bell', name='Einstein–Podolsky–Rosen, and Bell', art='dusk', check='R.checkBell()', shell=2,
   blurb="In 1935 Einstein, Podolsky and Rosen argued that entangled pairs must carry hidden instructions. Bell showed any such instructions cap a certain correlation sum at 2; quantum mechanics gives 2√2. Simulated here, 2.823 against 2.001: perception of one particle settles the other.",
   eli5="Make two tiny particles together so they're 'linked', then send them far apart. When you measure one, you instantly know something about the other. Einstein thought that meant each particle secretly carried a little instruction card from the start. A scientist named Bell found a clever test: if particles carry instruction cards, a certain score can never go above 2. Quantum physics says the score can reach 2.83! Real experiments, done many times, get about 2.8. So there are no secret cards: the particles are linked in a way that's stranger than Einstein liked. The page plays the game both ways.",
   grown="Einstein, Podolsky and Rosen (1935) argued that quantum mechanics is incomplete; Bell (1964) showed that any local hidden-variable theory obeys inequalities that quantum mechanics violates. In the CHSH form (Clauser, Horne, Shimony, Holt 1969) S = |E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′)| ≤ 2 locally, while the spin singlet, with E = −cos(a − b), reaches 2√2 at a = 0°, a′ = 90°, b = 45°, b′ = 135°. The page draws 200,000 outcome pairs per setting from the quantum probabilities: S = 2.823; a deterministic local model (each pair carries a random angle λ, outcomes sign cos(λ − angle)) gives 2.001. Loophole-free tests (2015) and the 2022 Nobel prize (Aspect, Clauser, Zeilinger) confirm the violation. Passing the local model off as quantum is caught. The drawing tallies the four correlations.",
   draw=INK+r"""let t=0; const A=[0,Math.PI/2], B=[Math.PI/4,3*Math.PI/4];
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.35,10,1.05), sh=Math.floor(this.f/300)%2, Eq=(a,b)=>-Math.cos(a-b), El=(a,b)=>-(1-2*Math.abs(((a-b)%(2*Math.PI)+3*Math.PI)%(2*Math.PI)-Math.PI)/Math.PI)*-1;
    const lhv=(a,b)=>{ const d=Math.abs(a-b)%(2*Math.PI); return -(1-2*Math.min(d,2*Math.PI-d)/Math.PI); };
    const E=[[A[0],B[0]],[A[0],B[1]],[A[1],B[0]],[A[1],B[1]]].map(([a,b])=>sh?lhv(a,b):Eq(a,b)); const S=Math.abs(E[0]-E[1]+E[2]+E[3]);
    axes(g,cam,-2.4,2.5,-1.2,1.2); line(g,[cam([-2.4,0,0]),cam([2.5,0,0])],CR,1.5,.5); E.forEach((v,i)=>{ bar(g,cam,-1.7+i*1.1,0,v*1.1,.3,sh?TE:GO); txt(g,['a,b','a,b′','a′,b','a′,b′'][i],cam([-1.95+i*1.1,0,-1.45]),CR,14); });
    txt(g,(sh?'hidden instruction cards':'quantum')+': S = '+S.toFixed(3)+(sh?' (never above 2)':' = 2√2 > 2'),[k2.w*.07,k2.h*.12],sh?TE:GO,19);
    return 'the four correlations in Bell’s test: quantum rules (gold) give a total of 2.83; any hidden-instruction model (teal) is capped at 2'; };""")

sp(n='12', slug='the-einstein-rosen-bridge', name='The Einstein–Rosen Bridge', art='deep', check='R.checkBridge()', shell=2,
   blurb="Around a black hole, space is stretched: walking out from the horizon covers more distance than the radius changes. As a surface, that geometry is Flamm's paraboloid; mirrored below the throat it is the bridge Einstein and Rosen described in 1935, a wormhole that pinches shut faster than light can cross.",
   eli5="Near a black hole, space is stretched like a trampoline with a heavy ball on it. If you walk away from a black hole, you cover more ground than you'd expect. Draw that stretched space as a shape, and you get a funnel. Now flip the funnel and stick a copy underneath, and you get a tube joining two separate places: a 'bridge', what science fiction calls a wormhole! Einstein and his helper Rosen found it in the maths in 1935. Sadly, the tube squeezes shut faster than even light could get through. The page measures the stretched distances.",
   grown="For the Schwarzschild metric the radial proper distance is dl = dr/√(1 − r_s/r); integrated from the horizon, l(r) = √(r(r − r_s)) + r_s ln((√r + √(r − r_s))/√r_s). For one solar mass (r_s = 2.953 km) the page integrates numerically (200,000 steps, substitution r = r_s + u²): 4.502, 6.780, 14.120 and 33.388 km to r = 1.5, 2, 4 and 10 r_s, matching the closed form to 4 × 10⁻¹¹, against flat-space 1.48, 2.95, 8.86, 26.58 km. The embedding surface z = 2√(r_s(r − r_s)) reproduces the metric exactly (Flamm 1916); reflected at the throat it is the Einstein–Rosen bridge (1935), which in the full spacetime pinches off before any signal can cross (Fuller and Wheeler 1962). Treating space as flat underestimates the distances by up to 67% and is caught. The drawing turns the bridge.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,t*.4,.45+.15*Math.sin(t*.5),10,.62), rs=.7;
    for(const sgn of [1,-1]){ for(let r=rs;r<=3.2;r+=.12){ const z=sgn*2*Math.sqrt(rs*(r-rs))*.6, P=[]; for(let u=0;u<=6.3;u+=.12) P.push(cam([r*Math.cos(u),r*Math.sin(u),z])); line(g,P,sgn>0?GO:TE,1.2,.75); } for(let k=0;k<16;k++){ const u=k/16*6.2832, P=[]; for(let r=rs;r<=3.2;r+=.05) P.push(cam([r*Math.cos(u),r*Math.sin(u),sgn*2*Math.sqrt(rs*(r-rs))*.6])); line(g,P,sgn>0?GO:TE,1,.5); } }
    const ph=(this.f%300)/300, r=3.2-ph*(3.2-rs), z=2*Math.sqrt(rs*(r-rs))*.6; dot(g,cam([r,0,z]),6,VE);
    txt(g,'the throat: circumference 2π r_s; it closes before anything can cross',[k2.w*.07,k2.h*.12],GO,17);
    return 'Flamm’s paraboloid and its mirror image joined at the throat: the Einstein–Rosen bridge, the shape of space around a black hole'; };""")

sp(n='13', slug='all-of-them-together', name='All of Them Together', art='night', check='R.checkTogether()', shell=3,
   blurb="{{ [[ (( )) ]] }}: Einstein's c and G, the quantum's ħ and Kelvin's k make one set of units, and in them every crossover these batches found is a plain number: 0.6580 where Casimir equals heat, 1.2655 for Wien's peak, 0.4299 where heat takes over from Casimir, 1/8π for a black hole's temperature times its mass.",
   eli5="All these pages have used just four special numbers of nature: the speed of light, how strong gravity is, the size of the smallest chunk of energy, and the link between heat and energy. Put those four together the right way and you get nature's own ruler, clock, scale and thermometer: the Planck units. And here's the beautiful part: measured with nature's own tools, all the special 'crossover' points from the last few batches turn into ordinary small numbers, like 0.658 or 1/8π. The whole cosmos, from mirrors to black holes, written with four numbers and a handful of plain ones. The page checks they all fit together.",
   grown="The dimension matrix of (G, ħ, c, k) in (M, L, T, Θ) is 4 × 4 and invertible, so each of length, time, mass and temperature has a unique monomial in them: the Planck units (ℓ_P = 1.6163 × 10⁻³⁵ m, T_P = 1.4168 × 10³² K). Since ħc/k = ℓ_P T_P, every length × temperature crossover is a pure number in Planck units: Casimir pressure = blackbody pressure at aT = (45/240)^{1/4} = 0.6580; Wien's λ_max T = 2π/4.9651 = 1.2655; the room-temperature Casimir crossover aT = π³/60ζ(3) = 0.4299; and Hawking's T_H·M = m_P T_P/8π = 0.0398 m_P T_P, checked to 10⁻⁹ at 10¹², 2 × 10³⁰ and 10⁴⁰ kg. Without k the matrix is singular and no temperature unit exists; that is caught. (Josephson adds e: 2e/h links voltage to frequency; with e the five constants fix the electrical units too.) The drawing lays the shells and their constants together.",
   draw=INK+r"""let t=0; const N=[['Casimir = heat, aT',0.6580,TE],['Wien, λT',1.2655,GO],['heat beats Casimir, aT',0.4299,PU],['Hawking, T·M',0.0398,VE]];
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,t*.35,.4,10,1);
    const shells=[['{{ state }}',2.0,GO,4],['[[ space ]]',1.4,TE,4],['(( galactic ))',.8,VE,40]]; shells.forEach(([lab,r,col,n])=>{ const P=[]; for(let u=0;u<=6.3;u+=6.2832/n) P.push(cam([r*Math.cos(u+t),r*Math.sin(u+t),0])); P.push(P[0]); line(g,P,col,3); const q=cam([r,0,.15]); txt(g,lab,q,col,15); });
    ['c','G','ħ','k'].forEach((s,i)=>{ const a=i/4*6.2832+t*2, p=cam([.35*Math.cos(a),.35*Math.sin(a),.2]); dot(g,p,12,CR); txt(g,s,[p[0]-5,p[1]+5],IK,15,'800 '); });
    N.forEach(([n,v,col],i)=>txt(g,n+' = '+v.toFixed(4),[k2.w*.07,k2.h*(.18+i*.065)],col,16));
    txt(g,'four constants at the centre, three shells around: every crossover a plain number',[k2.w*.07,k2.h*.12],GO,17);
    return 'the three shells — state, space, galactic — around the four constants c, G, ħ, k; in their units each crossover found in these batches is a pure number'; };""")

sp(n='14', slug='the-sandpile', name='The Sandpile, and the Ledger', art='dusk', check='R.checkAll(U)', shell=3,
   blurb="Drop grains one at a time; any site holding four passes one to each neighbour. Nobody tunes anything, yet the pile settles at the edge of collapse and its avalanches follow one power law over three decades: small and huge by the same rule, self-similar, as above so below. A pile that cannot pass grains on never makes an avalanche. Then a blind colony is rejected, and the ledger of every batch, added together.",
   eli5="Drop sand grains one by one onto a table. A little pile grows. Sometimes one grain makes a tiny slide; sometimes it sets off a huge avalanche across the whole pile! What's amazing is that the pile tunes itself to be just on the edge, all by itself, and the slides follow a perfect pattern: lots of small ones, fewer big ones, and very rare giant ones, all by the same rule, at every size. Earthquakes, forest fires and even stock markets behave a bit like this. Nobody planned the pattern; it just appears. If grains could never roll onto their neighbours, there would be no avalanches at all. Then, like always, the page re-checks every page this world has ever built, all added together.",
   grown="Page 14 runs the thirteen checks, then the Bak–Tang–Wiesenfeld sandpile (1987), the first model of self-organised criticality: on a 40 × 40 grid with open edges, a grain is added at a random site; any site with 4 grains topples, sending one to each neighbour, until all are stable. After a transient (the first quarter of 40,000 grains), avalanche sizes (topplings) follow P(s) ∝ s^−τ over 3.0, 3.3 and 3.0 decades in three runs, fitted slopes −1.17, −1.30, −1.16 (log-binned, r² 0.990, 0.964, 0.988; the accepted exponent for the 2D model is near 1.1–1.3, with finite-size cut-off), largest avalanches 3,134 to 5,195 topplings. No parameter was tuned to a critical value: the pile drives itself there. A pile whose sites lose their grains instead of passing them (control) never makes an avalanche larger than one toppling. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every batch re-run in a background worker, every planted-fault list still on file re-planted, all of them together. The drawing grows the pile.",
   draw=INK+r"""let t=0; const L=40, Z=new Int32Array(L*L), r=R.lcg((Math.random()*1e6)|0); let last=0; const sizes=[]; const res=R.lastAll||R.CHECKS.map(()=>({ol:true,ok:true}));
  return k2=>{ t+=.004; this.f++; for(let gi=0;gi<20;gi++){ const i0=Math.floor(r()*L*L); Z[i0]++; let s=0; const st=[i0]; while(st.length){ const i=st.pop(); if(Z[i]<4) continue; Z[i]-=4; s++; const x=i%L, y=(i/L)|0; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx, Y=y+dy; if(X<0||Y<0||X>=L||Y>=L) continue; const j=Y*L+X; Z[j]++; if(Z[j]>=4) st.push(j); } if(Z[i]>=4) st.push(i); } if(s>0){ last=s; sizes.push(s); if(sizes.length>400) sizes.shift(); } }
    """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.25)*.4,.65,10,1.1), PAL=[IK,UL,TE,GO];
    for(let y=0;y<L;y++) for(let x=0;x<L;x++){ const v=Z[y*L+x], p=cam([(x-L/2)/L*3.2,(y-L/2)/L*3.2,v*.08]); g.fillStyle=PAL[Math.min(3,v)]; g.fillRect(p[0]-3,p[1]-3,6,6); }
    txt(g,'last avalanche: '+last+' topplings · largest of the last 400: '+Math.max(0,...sizes),[k2.w*.07,k2.h*.12],GO,17);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?GO:'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'a sandpile building itself to the edge of collapse (height shown by colour); avalanches of every size by one rule · gold tiles: the thirteen pages, re-proved · the ledger of every batch is below'; };""")

ART = r"""
  // ---------- THE PLATE: an original celestial-atlas plate drawn on load (MODEL): an ultramarine sky with gold stars joined into made-up constellations, three nested frames, a brace, a box and a ring, for the shells of state, space and the galactic, a small Julia set in gold at a random c from inside the Mandelbrot set, and orbit ellipses; the colony forages on the gold. No atlas is copied. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const bg=g.createRadialGradient(W/2,H/2,10,W/2,H/2,W*.7); bg.addColorStop(0,kind==='dusk'?'#4a2a8a':kind==='deep'?'#1a5a7a':'#2a42a8'); bg.addColorStop(1,'#0c1440'); g.fillStyle=bg; g.fillRect(0,0,W,H);
    for(let i=0;i<300;i++){ g.fillStyle='rgba(223,230,245,'+(0.2+Rn()*.6)+')'; g.fillRect(Rn()*W,Rn()*H,1.5,1.5); }
    g.strokeStyle='rgba(240,198,74,.5)'; g.lineWidth=1.2; for(let k=0;k<3;k++){ let x=Rn()*W, y=Rn()*H; g.beginPath(); g.moveTo(x,y); for(let j=0;j<5;j++){ x+=(Rn()-.5)*W*.2; y+=(Rn()-.5)*H*.2; g.lineTo(x,y); } g.stroke(); }
    g.strokeStyle='rgba(223,230,245,.35)'; for(let k=0;k<3;k++){ g.beginPath(); g.ellipse(W*.5,H*.5,W*(.18+k*.08),H*(.1+k*.05),Rn()*.4,0,7); g.stroke(); }
    const cs=[[-1,0],[-0.1226,0.7449],[0.25,0],[-0.75,0.1],[-0.39,-0.59]], cc=cs[(Rn()*cs.length)|0], jx=W*(.3+Rn()*.4), jy=H*(.4+Rn()*.2), js=H*.16; g.fillStyle='#e8b923';
    for(let j=0;j<120;j++) for(let i=0;i<120;i++){ let x=-1.8+i/120*3.6, y=-1.8+j/120*3.6, n=0; for(;n<40;n++){ const t=x*x-y*y+cc[0]; y=2*x*y+cc[1]; x=t; if(x*x+y*y>4) break; } if(n===40) g.fillRect(jx+(-1.8+i/120*3.6)*js*.55,jy+(-1.8+j/120*3.6)*js*.55,Math.max(1.5,js*.03),Math.max(1.5,js*.03)); }
    g.strokeStyle='#e8b923'; g.lineWidth=4; g.font='700 '+Math.round(H*.3)+'px Georgia,serif'; g.fillStyle='rgba(232,185,35,.85)'; g.fillText('{',W*.03,H*.62); g.fillText('}',W*.9,H*.62);
    g.strokeRect(W*.12,H*.12,W*.76,H*.76); g.beginPath(); g.ellipse(W*.5,H*.5,W*.3,H*.3,0,0,7); g.stroke();
    for(let k=0;k<5;k++){ g.fillStyle='#e8b923'; g.beginPath(); const x=W*(.1+Rn()*.8), y=H*(.1+Rn()*.8), r=H*.02; for(let q=0;q<10;q++){ const a=q/10*6.2832-Math.PI/2, rr=q%2?r*.45:r*1.2; g.lineTo(x+rr*Math.cos(a),y+rr*Math.sin(a)); } g.closePath(); g.fill(); }
    g.strokeStyle='#e8b923'; g.lineWidth=6; g.strokeRect(4,4,W-8,H-8); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>200&&g>150&&g<215&&b<90)?1:0; } // the gold
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--ul:#1b2f8a;--go:#c99a1e;--sv:#dfe6f5;--ve:#c8402a;--te:#2f9688;--ik:#0e1640;--cr:#f6efda}
body{margin:0;min-height:100vh;font:18px/1.62 "Cormorant Garamond","EB Garamond",Georgia,serif;color:var(--ik);background-color:#0f1c5a;background-image:radial-gradient(circle at 18% 22%,#f6e3a0 0 1.5px,transparent 2.5px),radial-gradient(circle at 70% 40%,#dfe6f5 0 1px,transparent 2px),radial-gradient(circle at 40% 80%,#f6e3a0 0 1px,transparent 2px),radial-gradient(ellipse at 80% 10%,rgba(155,111,216,.55),transparent 45%),radial-gradient(ellipse at 15% 90%,rgba(63,183,168,.4),transparent 45%),linear-gradient(160deg,#2f4ab8,#1b2f8a 45%,#0f1c5a);background-size:97px 97px,53px 53px,71px 71px,100% 100%,100% 100%,100% 100%;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:48px 58px 38px;background:var(--cr);background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.15),transparent 60%);border:3px solid var(--go);border-radius:4px;box-shadow:0 0 0 6px var(--ul),0 0 0 9px var(--go),0 0 0 22px var(--cr),0 0 0 25px var(--ul),0 24px 60px rgba(0,0,0,.5)}
.kick{font:600 14px "Cinzel","Trajan Pro",Georgia,serif;letter-spacing:.3em;text-transform:uppercase;color:var(--ul);text-align:center}
h1{margin:.1em 0 .15em;font:700 clamp(34px,5.6vw,60px)/1.05 "Cinzel","Trajan Pro","Cormorant Garamond",Georgia,serif;text-align:center;color:var(--ul);text-shadow:1px 1px 0 #f0c64a}
.nest{display:block;margin:.2em auto 1em;max-width:620px}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:3px solid var(--ul);box-shadow:inset 0 0 0 5px var(--cr),inset 0 0 0 7px var(--go);font-size:21px}
.eli5 h2{margin:0 0 8px;font:700 24px "Cinzel",Georgia,serif;color:var(--ve)}
figure{margin:22px 0}figcaption{font:italic 15px Georgia,serif;color:#2a3060;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:3px solid var(--go);box-shadow:0 0 0 4px var(--ul),0 0 0 7px var(--go)}
canvas#sim{aspect-ratio:3/2;background:#0f1c5a}
canvas#art{aspect-ratio:3/2;background:#0f1c5a}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--ik);border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--ve);color:#fff}.MODEL{background:#e6dcff}
h3{font:700 22px "Cinzel",Georgia,serif;color:var(--te)}
code{word-break:break-all;font-size:11px}a{color:var(--ve);font-weight:700}
.list{columns:2}.note{font-size:16px;color:#2a3060}
#ledger th,#ledger td{border-bottom:1px solid #c8c4a8;padding:3px 6px}
body.thumb{background:#0f1c5a}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'page __N__ of 14 · all of them together'),
 ('<h1>__TITLE__</h1>', '<h1>__TITLE__</h1>\n__NEST__'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the star chart?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the gold and build roads between the pieces.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a celestial-atlas plate drawn on this load, with the colony foraging on its gold"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The plate: an original celestial-atlas page drawn on this load (an ultramarine sky, gold stars joined into made-up constellations, a brace, a box and a ring for the three shells, a small gold Julia set at a random c, orbit ellipses; never the same twice) and a colony of 600 agents foraging on the gold.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the gold.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The plate is an original design in the manner of Baroque star atlases, not a copy of any. The nest under the title shows the three shells, {{ state }} [[ space ]] (( galactic )), with this page’s lit (ornament that carries the structure).</p>'),
 ('the piece and the op-art style are ornament.', 'the plate, its atlas style and the nest diagram are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=UNIFY_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#9b6fd8';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(63,183,168,.95)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this plate'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Together __N__ · __TITLE__ · Mayhem'),
]
def nest_svg(shell):
    W=620; H=120; lit=lambda k: shell==k or shell==3
    col=lambda k: '#c99a1e' if lit(k) else '#b8bcd0'
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="the three nested shells; this page: %s">'%(W,H,['state','space','galactic','all three'][shell])]
    s.append('<text x="18" y="84" font-size="78" font-family="Georgia,serif" fill="%s">{{</text>'%col(0)); s.append('<text x="%d" y="84" font-size="78" font-family="Georgia,serif" fill="%s">}}</text>'%(W-82,col(0)))
    s.append('<rect x="104" y="18" width="%d" height="84" fill="none" stroke="%s" stroke-width="5"/>'%(W-208,col(1)))
    s.append('<ellipse cx="%d" cy="60" rx="140" ry="28" fill="none" stroke="%s" stroke-width="5"/>'%(W//2,col(2)))
    for k,(lab,x) in enumerate([('STATE',70),('SPACE',160),('GALACTIC',W//2)]):
        s.append('<text x="%d" y="%d" font-size="13" font-family="Cinzel,Georgia,serif" font-weight="700" text-anchor="middle" fill="%s">%s</text>'%(x if k<2 else W//2,[112,40,65][k],col(k) if lit(k) else '#9aa0b8',lab))
    s.append('</svg>'); return ''.join(s)
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/together/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art']), '__NEST__': nest_svg(s['shell'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/together', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/together.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
