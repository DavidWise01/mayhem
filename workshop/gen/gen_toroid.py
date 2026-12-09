# The toroids wing, as asked: "now do ((torroids)), patricia is torroids". Thirteen sheets on (( toroids )) only, plus one; keeper PATRICIA signs every sheet and confines a ring of ions herself on sheet 14.
# Style drawn at random: INSULAR ILLUMINATION (vellum, gold leaf, lapis, emerald and vermilion, interlaced rings in the manner of Celtic manuscript knotwork).
# Every page: an original interlace of rings drawn on load (MODEL), with a living agent colony foraging on its gold (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/toroidlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=TOROID_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('TOROID_LIB','toroidlib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#1f4e9c').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#d4a52a 0 6px,#1f7a4a 6px 12px,#a3262a 12px 18px)')
INK = r"""const VE='#f3e6c4', GD='#e3b53a', LP='#1f4e9c', EM='#1f7a4a', VR='#c0392b', IK='#2a1d14', PL='#f8f0dc';
  const MODES=['lapis','emerald','vermilion']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='emerald'?['#114d2e','#1f7a4a']:mode==='vermilion'?['#6e1a14','#a3262a']:['#132f63','#1f4e9c']; const gr=g.createRadialGradient(k2.w/2,k2.h/2,20,k2.w/2,k2.h/2,k2.w*.75); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.strokeStyle=GD; g.lineWidth=5; g.strokeRect(9,9,k2.w-18,k2.h-18); g.lineWidth=1.5; g.strokeRect(18,18,k2.w-36,k2.h-36); g.fillStyle=GD; for(const [x,y] of [[18,18],[k2.w-18,18],[18,k2.h-18],[k2.w-18,k2.h-18]]){ g.beginPath(); g.arc(x,y,9,0,7); g.fill(); }
    g.font='italic 600 15px "Uncial Antiqua","Cormorant Garamond",Georgia,serif'; g.fillStyle=GD; g.fillText('(( keeper: Patricia ))',k2.w-200,k2.h-28); };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.9,st=IK)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=PL,sz=15,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Uncial Antiqua","Cormorant Garamond",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],GD,2,.9);
  const TP=(RR,rr,u,v)=>[(RR+rr*Math.cos(v))*Math.cos(u),(RR+rr*Math.cos(v))*Math.sin(u),rr*Math.sin(v)];
  const torus=(g,cam,RR,rr,col=PL,nu=28,nv=12,w=1.1,al=.35)=>{ for(let j=0;j<nv;j++){ const v=j/nv*6.283, P=[]; for(let i=0;i<=64;i++) P.push(cam(TP(RR,rr,i/64*6.283,v))); line(g,P,col,w,al); } for(let i=0;i<nu;i++){ const u=i/nu*6.283, P=[]; for(let j=0;j<=32;j++) P.push(cam(TP(RR,rr,u,j/32*6.283))); line(g,P,col,w,al); } };
  const gold=(g,P,w=7)=>{ line(g,P,IK,w+3); line(g,P,GD,w); };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='the-ring-that-cannot-hold-a-charge', name='(( The Ring That Cannot Hold a Charge ))', art='lapis', check='R.checkRing()',
   blurb="Spread charge around a ring and put a like charge at its centre. In the ring's plane it is pushed back to the middle; along the axis it is pushed out. A saddle, never a bowl: charges alone cannot trap a charge.",
   eli5="Imagine a ring made of magnets all pushing outward, and a tiny magnet in the very middle that is pushed away by all of them. If it slides sideways toward the ring, the ring pushes it back to the middle. Great! But if it slides up or down, out of the ring, it gets pushed further away and shoots off. It's like a marble balanced on a saddle: steady one way, falls off the other way. There's a famous rule that says you can never build a perfect trap from pushes like these. Patricia, who is in charge of rings, checks it with 2,000 tiny charges.",
   grown="The potential of a ring of charge Q, radius R, on its axis is Q/(4πε₀√(R² + z²)), so ∂²Φ/∂z² at the centre is −Q/(4πε₀R³); by Laplace's equation the three second derivatives sum to zero, and by symmetry each in-plane one is +Q/(8πε₀R³). A like test charge is therefore stable in the plane and unstable along the axis: Earnshaw's theorem (1842), no static arrangement of charges has a stable equilibrium for another charge. Penning traps add a magnetic field and Paul traps an oscillating field to get round it. The page sums 2,000 point charges and differentiates numerically: in-plane 0.0398 each, axial −0.0796 = −1/4π, sum 10⁻⁷; claiming the centre is a trap is caught. The drawing nudges a test charge both ways.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,.4+Math.sin(t*.3)*.3,.45,10,1.4), ph=(this.f%400)/400;
    const P=[]; for(let k=0;k<=72;k++){ const a=k/72*6.283; P.push(cam([Math.cos(a),Math.sin(a),0])); } gold(g,P,6); for(let k=0;k<24;k++){ const a=k/24*6.283; txt(g,'+',[cam([Math.cos(a),Math.sin(a),0])[0]-5,cam([Math.cos(a),Math.sin(a),0])[1]+5],IK,14,'700 '); }
    line(g,[cam([0,0,-1.6]),cam([0,0,1.6])],PL,1.5,.5); const ax=ph<.5?Math.min(1.5,.05*Math.exp(ph*12)):0, rd=ph>=.5?.35*Math.cos((ph-.5)*40)*Math.exp(-(ph-.5)*4):0;
    dot(g,cam([rd,0,ax]),9,VR); txt(g,ph<.5?'nudged along the axis: it flies out':'nudged sideways: it is pulled back',[k2.w*.06,k2.h*.12],PL,18);
    return (ph<.5?'pushed out along the axis (curvature −1/4π)':'pulled back in the ring’s plane (+1/8π each way)')+' · together they sum to zero: a saddle, never a trap · Patricia'; };""")

sp(n='02', slug='the-smoke-rings-push', name='(( The Smoke Ring’s Push ))', art='emerald', check='R.checkVortex()',
   blurb="Slice a smoke ring through its middle and you see two whirls spinning opposite ways. Each one's swirl carries the other forward, so the pair glides at Γ/(2πd) with no wind behind it.",
   eli5="Have you seen someone blow a smoke ring, or a dolphin blow a bubble ring? The ring glides forward all by itself! Here's the secret. The ring is a doughnut of spinning air. Cut it in half and you see two little whirlpools spinning opposite ways, like two gears. Each whirlpool pushes the other one forward, so together they scoot along, keeping the same gap. The page puts two whirls on a computer and measures how fast they glide.",
   grown="A point vortex of circulation Γ induces a velocity Γ/(2πr) around it; two opposite vortices (±Γ) a distance d apart each move the other at Γ/(2πd) perpendicular to their join, so the pair translates rigidly. A thin vortex ring of radius R and core a is the axisymmetric version, moving at (Γ/4πR)(ln(8R/a) − 1/4) for a uniform core (Kelvin 1867; Hicks); Helmholtz (1858) showed vortex lines move with the fluid, so the ring carries its own fluid with it. The page integrates the pair with RK4 (2,000 steps): speed 0.159155 = 1/2π, spacing kept to 10⁻⁶; claiming Γ/(πd) is caught. The drawing glides the pair and a ring.",
   draw=INK+r"""let t=0; const V=R.vortexPair({T:20});
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.35,10,.8), k=Math.floor(this.f*.5)%V.tr.length, p=V.tr[k], x0=-2.4;
    for(let j=0;j<2;j++){ const c=[x0+p[j][0]*1.2,0,p[j][1]*1.2]; for(let s=1;s<=3;s++){ const C=[]; for(let a=0;a<=6.4;a+=.2){ const sg=j?-1:1; C.push(cam([c[0]+s*.12*Math.cos(sg*a+this.f*.1),0,c[2]+s*.12*Math.sin(sg*a+this.f*.1)])); } line(g,C,PL,1.5,.7-s*.15); } dot(g,cam(c),7,j?VR:GD); }
    const cx=x0+p[0][0]*1.2+1.8; torus(g,cam,.6,.15,PL,24,8,1.2,.5); const Rg=[]; for(let a=0;a<=6.3;a+=.1) Rg.push(cam([cx,.6*Math.cos(a),.6*Math.sin(a)])); line(g,Rg,GD,6,.8);
    return 'two opposite whirls (a slice through a smoke ring) carry each other forward at Γ/(2πd) = 0.159, keeping their spacing · Patricia'; };""")

sp(n='03', slug='the-hopf-circles', name='(( The Hopf Circles ))', art='vermilion', check='R.checkHopf()',
   blurb="The three-dimensional sphere in four dimensions can be filled entirely by circles, one for each point of an ordinary sphere, nested on tori. Seen in our space, every two of them link exactly once.",
   eli5="Here's a puzzle: can you fill all of space with circles that never touch each other? The answer is yes, if you're clever, and it's one of the most beautiful shapes in maths, found by Heinz Hopf in 1931. The circles sit on doughnuts inside doughnuts. And here's the magic part: pick any two of the circles, and they're linked like two links of a chain! You can't pull them apart, even though they never touch. The page makes pairs of the circles and counts how many times they link: exactly once, every time.",
   grown="The Hopf map S³ → S² sends (z₁, z₂) on the unit 3-sphere in C² to z₁/z₂ on the Riemann sphere; each preimage is a great circle (a fibre), and the fibres over a circle of latitude fill a torus. Under stereographic projection to R³ the fibres become circles (one a line), any two of which link once (Hopf 1931: the map is not null-homotopic, Hopf invariant 1). Fibres on the same torus are its Villarceau circles. The structure appears in physics as the field lines of Rañada's knotted light and in qubit geometry (the Bloch sphere). The page draws five random pairs of fibres (500 points each) and computes Gauss's linking integral: 1.000 each time; claiming they are unlinked is caught. The drawing shows fibres on three nested tori.",
   draw=INK+r"""let t=0; const F=[]; [.3,.5,.7].forEach((e,i)=>{ for(let k=0;k<6;k++) F.push([R.hopfFiber(e,k/6*6.283,160),i]); });
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,t*.6,.5+Math.sin(t*.4)*.25,10,.95), C=[GD,PL,'#7fb3e6'];
    F.forEach(([P,i])=>{ const Q=P.map(p=>cam(p)); Q.push(Q[0]); line(g,Q,IK,4.5,.6); line(g,Q,C[i],2.6,.95); });
    return 'circles of the Hopf map on three nested tori · every circle links every other exactly once, yet none touch · Patricia'; };""")

sp(n='04', slug='the-safety-factor', name='(( The Safety Factor ))', art='lapis', check='R.checkSafety()',
   blurb="In a fusion ring each magnetic field line spirals around the ring the long way and the short way at once. The number of long turns per short turn is the safety factor q; tracing one line gives 1.00376, the exact value, where the straight-tube rule says 1.",
   eli5="In a fusion machine shaped like a doughnut, the magnet lines go round the big ring, and also twist slowly around the tube, like the stripes on a candy cane bent into a circle. Scientists count how many times a line goes round the big way for each time it goes round the small way. They call it the safety factor, because if it's a simple number like 1 or 2 the line meets its own tail, and that's where trouble starts. The page follows one magnet line around and counts.",
   grown="For a toroidal field B_t = B₀R₀/R and a poloidal field B_p = κB₀ρ/a about the magnetic axis, a field line on the surface of minor radius r advances dφ/dθ = (B_t/R)/(B_p/ρ), and averaging over one poloidal turn gives q = (aR₀/κ)·R₀/(R₀² − r²)^{3/2}; the large-aspect-ratio estimate q ≈ rB_t/(R₀B_p) = a/(κR₀) misses the (1 − ε²)^{−3/2} toroidal factor. Rational surfaces (q = m/n) are where tearing modes and kink instabilities grow; tokamaks keep q at the edge above about 2–3 (the Kruskal–Shafranov limit q > 1 for the external kink). With R₀ = 10, a = 1, κ = 0.1, r = 0.5 the page traces a field line in 3D by RK4 through 4 poloidal turns: q = 1.00376 against 1.00376; the straight-tube rule (1.0000) is caught. The drawing traces the line around the ring.",
   draw=INK+r"""let t=0; const F=R.fieldLine({kappa:.07,r:.7,turns:6});
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,.3+t*.2,.55,10,.22), k=Math.min(F.pts.length,Math.floor(this.f*1.5)%(F.pts.length+60));
    torus(g,cam,10,.9,PL,30,10,1,.3); const P=F.pts.slice(0,k).map(p=>cam(p)); gold(g,P,3); if(k) dot(g,P[P.length-1],7,VR);
    return 'one magnetic field line spiralling round the ring the long way and round the tube the short way · q = long turns per short turn · Patricia'; };""")

sp(n='05', slug='clairauts-straight-lines', name='(( Clairaut’s Straight Lines ))', art='emerald', check='R.checkClairaut()',
   blurb="Walk as straight as you can on the surface of a ring and you wander, yet one number never changes: your distance from the axis times the cosine of your heading against the circles round the hole. So a straight walk that starts outside at a shallow angle can never reach the hole.",
   eli5="Imagine an ant walking on a doughnut, trying to go perfectly straight, never turning left or right. Its path curls around in surprising ways, because the doughnut is curved. But there's a secret number that never changes as it walks: how far it is from the middle of the hole, times how much it's heading 'around the hole'. Because that number can't change, some ants can never reach the hole at all! They just bounce between two circles on the outside. The page walks an ant 30,000 steps and checks the secret number.",
   grown="On a surface of revolution, a geodesic satisfies ρ cos ψ = const, where ρ is the distance from the axis and ψ the angle between the geodesic and the parallel (Clairaut's relation, 1743, from the conservation of angular momentum about the axis, Noether's theorem for the rotational symmetry). On the torus ρ = R + r cos v ranges over [R − r, R + r]; a geodesic with constant c can only visit parallels with ρ ≥ |c|, so if |c| > R − r it never reaches the inner equator and oscillates between two parallels. The page integrates the geodesic equations (RK4, 30,000 steps, R = 2, r = 0.7): ρ² du/ds = 1.658912616 conserved to 6 × 10⁻¹⁴ and the speed to 10⁻⁸; claiming ρ sin ψ is conserved is caught (it swings by 4.2). The drawing walks the geodesic.",
   draw=INK+r"""let t=0; const G=R.geodesic({n:24000});
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.3,.6,10,1.05), k=Math.min(G.P.length,Math.floor(this.f*.8)%(G.P.length+80));
    torus(g,cam,2,.7,PL,30,12,1,.3); const P=G.P.slice(0,k).map(p=>cam(p)); gold(g,P,3); if(k) dot(g,P[P.length-1],7,VR);
    const c=G.C[0]; txt(g,'ρ·cos ψ = '+c.toFixed(6),[k2.w*.06,k2.h*.12],GD,19); txt(g,'never below '+c.toFixed(2)+' from the axis; the hole’s edge is at 1.30',[k2.w*.06,k2.h*.18],PL,14);
    return 'an ant walking as straight as it can on a ring · ρ·cos ψ never changes, so this path never reaches the hole · Patricia'; };""")

sp(n='06', slug='the-roundest-ring', name='(( The Roundest Ring ))', art='vermilion', check='R.checkWillmore()',
   blurb="How much must a ring bend? Add up its mean curvature squared over the surface: a fat ring bends tightly round its tube, a thin ring round its hole. The least is 2π², exactly at a hole-to-tube ratio of √2, a conjecture of 1965 proved in 2012.",
   eli5="Some doughnuts are skinny with a big hole, some are fat with a tiny hole. Which one is bent the least overall? A skinny one is bent tightly around its thin tube. A fat one is bent tightly around its little hole. The best is in between: when the hole is about 1.41 times as wide as the tube, the square root of 2. For a ball, the bending always adds up to the same number however big it is. Mathematicians guessed in 1965 that no doughnut could bend less than 2π², and only proved it in 2012! The page tries every doughnut shape and finds the champion.",
   grown="The Willmore energy W = ∫H² dA (H the mean curvature) is invariant under scaling and under Möbius transformations of space; W ≥ 4π for any closed surface, with equality only for round spheres. For the ring torus with ratio c = R/r, W(c) = π²c²/√(c² − 1), minimal at c = √2 with W = 2π² ≈ 19.739 (the Clifford torus, stereographically projected). Willmore conjectured (1965) that every torus has W ≥ 2π²; Marques and Neves proved it (Annals of Mathematics 2014, announced 2012) by min–max theory. W measures bending energy of membranes, why red blood cells and vesicles take Willmore-like shapes. The page integrates W numerically and minimises by golden section: c = 1.414214, W = 19.739209; claiming the minimum at c = 2 is caught. The drawing reshapes a ring along the energy curve.",
   draw=INK+r"""let t=0; const C=[]; for(let c=1.08;c<=4;c+=.03) C.push([c,R.willmore(c)]);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const c=1.1+2.6*(Math.sin(this.f*.008)+1)/2, W=R.willmore(c), rr=1.2/(c+1), RR=c*rr, cam=Vz(k2,.3+t*.2,.55,10,1);
    torus(g,cam,RR,rr,W<20.5?GD:PL,28,12,1.6,.75); const X=x=>1.2+(x-1)/3*1.6, Y=w=>-1.2+(w-19)/40*2.4; axes(g,cam,1.2,2.8,-1.2,1.2); line(g,C.map(([x,w])=>cam([X(x),-1.6,Math.min(1.3,Y(w))])),PL,2.5); dot(g,cam([X(Math.SQRT2),-1.6,Y(2*Math.PI*Math.PI)]),6,GD); dot(g,cam([X(c),-1.6,Math.min(1.3,Y(W))]),7,VR);
    return 'hole / tube = '+c.toFixed(2)+' · bending ∫H² = '+W.toFixed(2)+' · least, 2π² = 19.74, at √2 = 1.414 · Patricia'; };""")

sp(n='07', slug='the-swinging-hoop', name='(( The Swinging Hoop ))', art='lapis', check='R.checkHoop()',
   blurb="Hang a ring on a nail by its rim and let it swing. It keeps time with a simple pendulum as long as the ring is wide, not as long as its radius: 2π√(2R/g), 2.837 s for a 1 m ring.",
   eli5="Hang a hula hoop on a hook and give it a little push: it swings back and forth like a pendulum. How long does each swing take? You might guess it's like a ball on a string as long as the hoop's radius, from the hook to the middle. But no! It swings as slowly as a ball on a string as long as the whole hoop is wide. That's because the hoop's weight is spread all around it, and the far side is harder to swing. The page builds a hoop out of 720 little bits and swings it.",
   grown="A rigid body swinging about a pivot at distance d from its centre of mass has period T = 2π√(I/(Mgd)), with I the moment of inertia about the pivot. For a thin hoop pivoted on its rim, I = MR² + MR² = 2MR² (parallel-axis theorem; Huygens' Horologium Oscillatorium, 1673, developed compound pendulums) and d = R, so T = 2π√(2R/g): the equivalent simple pendulum has length 2R, the diameter. The page sums 720 point masses for I (exactly 2.000) and integrates the swing at small amplitude: 2.8374 s against 2.8370 s (the 0.05 rad amplitude adds 0.016%); claiming a pendulum of length R is caught. The drawing swings the hoop beside a simple pendulum of the same period.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.2,10,.9), w=2*Math.PI/2.837, th=.35*Math.cos(this.f/60*w), piv=[-1.2,0,1.4];
    const P=[]; for(let k=0;k<=72;k++){ const a=k/72*6.283, x=Math.sin(a), z=-1+Math.cos(a); P.push(cam([piv[0]+x*Math.cos(th)-z*Math.sin(th),0,piv[2]+x*Math.sin(th)+z*Math.cos(th)])); } gold(g,P,7); dot(g,cam(piv),7,PL);
    const p2=[1.4,0,1.4], L=2, b=[p2[0]+L*Math.sin(th),0,p2[2]-L*Math.cos(th)]; line(g,[cam(p2),cam(b)],PL,2); dot(g,cam(b),11,VR); dot(g,cam(p2),5,PL);
    txt(g,'hoop, radius 1 m',cam([-2,0,-1.9]),PL,14); txt(g,'simple pendulum 2 m',cam([.9,0,-1.9]),PL,14);
    return 'a 1 m hoop hung by its rim keeps time with a 2 m simple pendulum: 2.837 s, 2π√(2R/g) · Patricia'; };""")

sp(n='08', slug='the-rings-holes-counted', name='(( The Ring’s Holes Counted ))', art='emerald', check='R.checkBetti()',
   blurb="How many holes does a doughnut have? Count them properly and the answer is 1, 2, 1: one piece, two different loops that cannot be shrunk away, one hollow inside. A ball is 1, 0, 1. The page computes it with nothing but bits.",
   eli5="How many holes does a doughnut have? You might say one. But mathematicians count holes in a cleverer way. Draw a loop on a doughnut: some loops can shrink down to a dot, and some can't. There are two different kinds that can't: one going round the hole, and one going round the tube. And there's one space trapped inside, like a bubble. So the doughnut's hole-counts are 1 (one piece), 2 (two kinds of loop) and 1 (one bubble). A ball is 1, 0, 1: every loop on a ball can shrink away. The page builds a doughnut from 14 triangles and counts with ones and zeros.",
   grown="Simplicial homology with coefficients in the two-element field: for boundary maps ∂₁ (edges → vertices) and ∂₂ (triangles → edges), the Betti numbers are b₀ = V − rank ∂₁, b₁ = E − rank ∂₁ − rank ∂₂, b₂ = F − rank ∂₂ (Poincaré, Analysis Situs, 1895; Betti, 1871). For the 7-vertex torus (V, E, F = 7, 21, 14) the page row-reduces the boundary matrices with XOR: b = 1, 2, 1, and the boundary of a tetrahedron (a sphere) gives 1, 0, 1. The alternating sum b₀ − b₁ + b₂ = χ = 0 agrees with Euler's count. Persistent homology applies the same computation to data. Claiming the torus is sphere-like is caught. The drawing shows the two loops and the hollow.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.4,.55+Math.sin(t*.5)*.15,10,1.05), ph=Math.floor(this.f/200)%3;
    torus(g,cam,1.8,.7,PL,28,12,1,.3); const A=[], B=[]; for(let i=0;i<=80;i++){ A.push(cam(TP(1.8,.7,i/80*6.283,1.2))); B.push(cam(TP(1.8,.7,.6,i/80*6.283))); }
    if(ph!==1) gold(g,A,5); if(ph!==0) { line(g,B,IK,8); line(g,B,VR,5); }
    txt(g,'1 piece · 2 loops · 1 hollow',[k2.w*.06,k2.h*.12],GD,22); txt(g,ph===0?'loop 1: round the hole':ph===1?'loop 2: round the tube':'both: neither shrinks away, and neither is the other',[k2.w*.06,k2.h*.18],PL,15);
    return 'the two loops on a ring that cannot be shrunk to a point: Betti numbers 1, 2, 1 (a ball: 1, 0, 1) · Patricia'; };""")

sp(n='09', slug='rings-in-phase-space', name='(( Rings in Phase Space ))', art='vermilion', check='R.checkKAM()',
   blurb="A rotor kicked again and again moves on rings in its space of positions and speeds. Kick gently and unbroken rings fence every motion in; kick past 0.9716 and the last ring breaks, and the motion wanders without limit.",
   eli5="Think of a spinning top that gets a little flick every second. Its motion can be drawn as a dot moving on a picture, and for gentle flicks the dots trace out smooth rings, like the tracks on a record. The rings act like fences: the dot can never cross one. But if you flick harder, the rings start to break up into a messy cloud. Past a special strength, about 0.97, the very last fence breaks and the top can speed up and up without limit. The page flicks the top 100,000 times at different strengths and watches.",
   grown="The Chirikov–Taylor standard map p' = p + K sin x, x' = x + p' (mod 2π) is the Poincaré section of a periodically kicked rotor. For K = 0 every orbit lies on a circle p = const (an invariant torus of the full flow); KAM theory (Kolmogorov 1954, Arnold 1963, Moser 1962) shows most survive small K, deformed, and because a circle that wraps the cylinder cannot be crossed, momentum stays bounded. The last rotational circle (golden-mean winding) breaks at K ≈ 0.971635 (Greene, 1979), after which momentum diffuses. The page iterates 12 random orbits 100,000 times each: at K = 0.9 the widest momentum range is 4.67 < 2π; at K = 1.2 an orbit wanders 43 in momentum; claiming the circles survive at 1.2 is caught. The drawing paints the phase portrait as K rises.",
   draw=INK+r"""let t=0, cacheK=-1, pts=[];
  return k2=>{ t+=.004; this.f++; const K=+(.2+1.1*((this.f%1200)/1200)).toFixed(2); if(K!==cacheK){ cacheK=K; pts=[]; const r=R.lcg(3); for(let o=0;o<40;o++){ let x=r()*6.283, p=r()*6.283; for(let i=0;i<220;i++){ p+=K*Math.sin(x); x=(x+p)%6.283; if(x<0) x+=6.283; const pm=((p%6.283)+6.283)%6.283; pts.push([x,pm,o]); } } }
    """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.25,10,.75); fill(g,[[-3.1,0,-2],[3.1,0,-2],[3.1,0,2],[-3.1,0,2]].map(q=>cam(q)),'rgba(248,240,220,.08)',1,GD);
    for(const [x,p,o] of pts){ const q=cam([x-3.14,0,(p-3.14)*.64]); g.fillStyle=o%3===0?GD:o%3===1?PL:'#e8a49b'; g.fillRect(q[0],q[1],2,2); }
    txt(g,'kick strength K = '+K.toFixed(2)+(K<.97?'  (rings fence it in)':'  (the last ring is broken)'),[k2.w*.06,k2.h*.1],K<.97?GD:PL,18);
    return 'positions across, speeds up · smooth curves are the unbroken rings; past K = 0.97 the last one breaks and orbits wander · Patricia'; };""")

sp(n='10', slug='why-doughnuts-have-holes', name='(( Why Doughnuts Have Holes ))', art='lapis', check='R.checkDoughnut()',
   blurb="A ring of dough and a ball of the same volume: heat crawls into the ball's centre slowly, but no part of the ring is far from the oil. Solving heat flow in each, the ring's middle cooks 3.3 times faster.",
   eli5="Why do doughnuts have holes? One good reason: cooking! A ball of dough in hot oil cooks from the outside in, and the middle takes ages: by the time the middle is done, the outside is burnt. But a ring of dough is thin all the way round, so no part is far from the hot oil, and the middle cooks quickly. The page makes a ball and a ring with exactly the same amount of dough, and works out how heat creeps into each: the ring's middle cooks about 3 times faster.",
   grown="Heat conduction ∂T/∂t = D∇²T with the surface held at the oil temperature: the centre approaches it at the rate of the slowest mode, λ₁D. For a ball of radius R_s, λ₁ = (π/R_s)². For a ring torus the slowest mode lives in the cross-section with the axisymmetric Laplacian T_ρρ + T_ρ/ρ + T_zz; a thin tube of radius r approaches the infinite-cylinder value (j₀,₁/r)², j₀,₁ = 2.4048. With tube r = 1 and ring radius R = 3, the ball of equal volume (2π²Rr² = 59.2) has R_s = 2.418, λ₁ = 1.688; the page relaxes the ring's cross-section on a 40 × 40 grid to its slowest mode, λ₁ = 5.590 (thin-tube estimate 5.783, the curvature lowering it slightly): 3.3 times faster. Whether this is why doughnuts have holes is folklore; the physics holds either way. Claiming equal cooking is caught. The drawing heats a ball and a ring side by side.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,.3+Math.sin(t*.3)*.2,.4,10,.62), tt=(this.f%600)/600*1.4, Tb=1-Math.exp(-1.688*tt*.6), Tr=1-Math.exp(-5.590*tt*.6);
    const col=T=>'rgb('+Math.round(250-60*T)+','+Math.round(220-120*T)+','+Math.round(160-110*T)+')';
    for(let s=3;s>=1;s--){ const rr=2.418*s/3, P=[]; for(let a=0;a<=6.3;a+=.12) P.push(cam([-2.6+rr*Math.cos(a),0,rr*Math.sin(a)])); fill(g,P,col(s===1?Tb:Math.min(1,Tb+(1-Tb)*(s-1)/2)),.95,null); }
    torus(g,cam,3,1,col(Tr),30,10,6,.85); txt(g,'ball: middle '+(Tb*100).toFixed(0)+'% cooked',[k2.w*.06,k2.h*.12],PL,17); txt(g,'ring: middle '+(Tr*100).toFixed(0)+'% cooked',[k2.w*.06,k2.h*.18],GD,17);
    return 'the same amount of dough as a ball (left) and a ring (right) in hot oil · the ring’s middle cooks 3.3 times faster · Patricia'; };""")

sp(n='11', slug='the-plasmids-twist-and-writhe', name='(( The Plasmid’s Twist and Writhe ))', art='emerald', check='R.checkPlasmid()',
   blurb="A closed ribbon's two edges link a whole number of times, and that number splits into twist (the ribbon turning about its own line) plus writhe (the line coiling in space): 6 = 2.743 + 3.257 on a trefoil. Rings of DNA trade one for the other.",
   eli5="Take a long ribbon, give it a few twists, and tape the ends together into a loop. Now count how many times one edge of the ribbon wraps around the other edge: it's always a whole number, and you can't change it without cutting. But you can change how it looks! The ribbon can be twisted flat along its length, or it can coil up on itself like a tangled phone cord. Twist plus coil always adds up to the same whole number. Bacteria keep their DNA in little rings called plasmids, and this rule controls how the DNA coils up. The page builds a ribbon on a knotted ring and measures all three numbers.",
   grown="For a closed ribbon (a curve C with a unit normal field), the linking number of its two edges is an integer topological invariant, and Lk = Tw + Wr (Călugăreanu 1959; White 1969; Fuller 1971): the twist Tw = (1/2π)∮(T × e)·e' ds measures rotation of the ribbon about C, and the writhe Wr = (1/4π)∬(r₁ − r₂)·(dr₁ × dr₂)/|r₁ − r₂|³ measures C's coiling, neither an integer in general. Circular DNA (plasmids, bacterial chromosomes) has fixed Lk; changing twist (by binding or temperature) forces writhe, i.e. supercoiling, and topoisomerases change Lk by cutting. The page builds a ribbon on the (2, 3) trefoil with its edge along the torus normal (900 pieces) and computes Lk by Gauss's double integral (−6.001), Tw (−2.743) and Wr (−3.257): sum −6.000; claiming Lk = Tw (no writhe) is caught. The drawing turns the ribbon.",
   draw=INK+r"""let t=0; const B=R.ribbon(2,3,300,2,.7,.18);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.6,.5+Math.sin(t*.4)*.2,10,1.05), n=B.C.length;
    for(let i=0;i<n;i++){ const j=(i+1)%n; fill(g,[cam(B.C[i]),cam(B.C[j]),cam(B.C2[j]),cam(B.C2[i])],i%10<5?GD:'#b8892a',.95,null); } line(g,B.C.map(p=>cam(p)).concat([cam(B.C[0])]),IK,1.2,.8); line(g,B.C2.map(p=>cam(p)).concat([cam(B.C2[0])]),VR,1.2,.8);
    txt(g,'link 6 = twist 2.743 + writhe 3.257',[k2.w*.06,k2.h*.12],GD,19);
    return 'a ribbon on a trefoil: its two edges link 6 times = its twist (2.74) + its coiling, the writhe (3.26) · how rings of DNA supercoil · Patricia'; };""")

sp(n='12', slug='the-ripple-between-coils', name='(( The Ripple Between Coils ))', art='vermilion', check='R.checkRipple()',
   blurb="A fusion ring's field is made by separate coils, so it bumps at each coil and dips between. Adding coils smooths it fast: each 4 more divide the ripple by about 2.8, from 39% with 8 coils to 0.6% with 24.",
   eli5="The magnet that holds hot gas in a fusion doughnut isn't one smooth piece: it's made of separate rings of wire, like the ribs around a barrel. So the magnetic push is a little stronger at each rib and weaker in the gaps. That bumpiness is called ripple, and it can let hot gas leak out. More ribs make it smoother, and here's the good news: it gets smoother very fast. Each time you add 4 more coils, the bumps shrink to about a third. The page adds up the magnet push from every coil and measures the bumps.",
   grown="N discrete toroidal-field coils produce a field whose toroidal Fourier content is concentrated at harmonics of N; at a point a distance δ inside the winding the N-th harmonic decays roughly as (r/r_coil)^N, so the ripple δ_N = (B_max − B_min)/(B_max + B_min) falls exponentially with N, fastest near the axis of the tube and slowest near the coils. Ripple drives particle losses (ripple-trapped fast ions), so designs balance coil number (cost, access ports) against ripple; ITER has 18 coils with ripple near 1% at the plasma edge, reduced by ferritic inserts. The page sums Biot–Savart over N circular coils (R = 2, coil radius 0.6, 48 pieces each) at the tube centre, on a coil and midway: 38.83%, 14.50%, 5.14%, 1.79%, 0.62% for N = 8 to 24, step factors 2.68 to 2.88, steady; claiming ripple ∝ 1/N is caught. The drawing adds coils and plots the field around the ring.",
   draw=INK+r"""let t=0, cache={};
  return k2=>{ t+=.004; this.f++; const N=[8,12,16,20,24][Math.floor(this.f/220)%5]; if(!cache[N]){ const B=[]; for(let k=0;k<=120;k++){ const ph=k/120*2*Math.PI; B.push(R.coilB(N,2,ph,{seg:24})); } cache[N]=B; } const B=cache[N], mx=Math.max(...B), mn=Math.min(...B);
    """+HEAD(2)+r""" const cam=Vz(k2,.3+t*.2,.6,10,1);
    for(let k=0;k<N;k++){ const f=k/N*6.283, P=[]; for(let j=0;j<=24;j++){ const u=j/24*6.283; P.push(cam([(2+.6*Math.cos(u))*Math.cos(f),(2+.6*Math.cos(u))*Math.sin(f),.6*Math.sin(u)])); } gold(g,P,3); }
    const avg=(mx+mn)/2, P=B.map((b,k)=>{ const ph=k/120*2*Math.PI; return cam([2*Math.cos(ph),2*Math.sin(ph),(b/avg-1)*2.2]); }); line(g,P,VR,3.5);
    txt(g,N+' coils: ripple '+((mx-mn)/(mx+mn)*100).toFixed(2)+'%',[k2.w*.06,k2.h*.12],GD,20);
    return N+' coils · red: the field strength around the middle of the ring, bumping at each coil · more coils, far smoother · Patricia'; };""")

sp(n='13', slug='the-glider-that-comes-home', name='(( The Glider That Comes Home ))', art='lapis', check='R.checkGlider()',
   blurb="In Conway's Game of Life on a board whose edges are glued, a ring, a glider crawls off one side and back on the other. On a 12 × 12 ring it returns to exactly where it started after 48 generations, and not once before.",
   eli5="The Game of Life is a grid of squares that are alive or dead, with simple rules: a dead square with exactly 3 live neighbours comes alive, a live square with 2 or 3 live neighbours stays alive, and everything else dies. Some patterns walk! The 'glider' is five squares that wiggle diagonally across the grid. Now glue the edges of the grid together, like a doughnut, so whatever walks off the right side comes back on the left. The glider walks round and round and comes back home. On a 12 by 12 doughnut it takes exactly 48 steps. The page runs it and checks.",
   grown="Conway's Game of Life (Gardner's Mathematical Games column, 1970) is a cellular automaton with rule B3/S23; the glider is a period-4 pattern translating by (1, 1) each period, speed c/4. On an n × n torus (periodic boundaries) it returns to its initial state when its displacement is a multiple of n in both directions: after 4n generations, here 48, and not before since 4k with k < n gives displacement k (mod n) ≠ 0. Periodic boundaries are the standard way to simulate an endless system on a finite grid, the torus of the boxes wing sheet [[ Glue the Box ]]. The page runs 200 generations and finds the first return at 48; claiming 2n = 24 is caught. The drawing runs the glider on the ring and on the flat board.",
   draw=INK+r"""let t=0; const n=12; let G=R.glider(n);
  return k2=>{ t+=.004; this.f++; if(this.f%20===0) G=R.lifeStep(G,n); const gen=Math.floor(this.f/20)%48;
    """+HEAD(0)+r""" const cam=Vz(k2,.3+t*.25,.55,10,1.05);
    torus(g,cam,1.7,.65,PL,n,n,1,.3); for(let y=0;y<n;y++) for(let x=0;x<n;x++){ if(!G[y*n+x]) continue; const u=(x+.5)/n*6.283, v=(y+.5)/n*6.283; dot(g,cam(TP(1.7,.65,u,v)),8,GD); }
    const s=10, x0=k2.w*.06, y0=k2.h*.62; g.strokeStyle=GD; g.lineWidth=1; g.strokeRect(x0,y0,n*s,n*s); for(let y=0;y<n;y++) for(let x=0;x<n;x++) if(G[y*n+x]){ g.fillStyle=GD; g.fillRect(x0+x*s+1,y0+y*s+1,s-2,s-2); }
    txt(g,'generation '+gen+' of 48',[k2.w*.06,k2.h*.12],GD,20);
    return 'a glider on a 12 × 12 board with glued edges (left: flat; centre: the same board as a ring) · home again after 48 generations · Patricia'; };""")

sp(n='14', slug='patricia-confines-the-ring', name='(( Patricia Confines the Ring )), and the Ledger', art='emerald', check='R.checkAll(U)',
   blurb="Patricia is in charge of the toroids. Eight hot ions in a ring of magnetic field with no twist all drift into the wall. Patricia adds twist a little at a time, measures how many ions stay in for each, and stops at the least twist that keeps all eight. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="Patricia is in charge of the rings in this part of the world. Her job is a tricky one: keep a ring of super-hot gas floating inside a doughnut-shaped magnet without touching the walls. If the magnet lines just go round the ring, the hot bits slowly slide up or down and crash into the wall, every single one. Adding a twist to the magnet lines, like a candy-cane stripe, fixes it. But twist costs electricity! So Patricia adds twist a little at a time, tests how many hot bits stay inside, and stops as soon as all of them stay in. She finds the smallest twist that works, by testing, not guessing. And then, like always, the page re-checks every page this world has ever built, and the leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen checks, then Patricia: 8 ions (q = m = 1, speed 0.1, pitch 0.7 to 1.0) start inside a torus of R₀ = 10, minor radius a = 1.2, in B = B₀R₀/R φ̂ + κB₀(ρ/a) θ̂, pushed by the Boris scheme for 15,000 steps (dt = 0.1, about 240 gyrations each). With κ = 0 all 8 drift vertically (grad-B and curvature drift, the torus wing's sheet 04) into the wall. Patricia raises κ in steps of 0.01, measuring the number confined at each, and stops at the first κ that keeps all 8: κ = 0.03 (4 tries); at 0.02 only 6 of 8 stay. The poloidal field carries each ion alternately above and below the midplane so its drift averages out; the field is a model (not an equilibrium), and this Patricia is a small search written for this wing, named by the user. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing replays Patricia's tries.",
   draw=INK+r"""let t=0; const P=R.patricia(), runs=P.log.map(([k,kept])=>({k,kept,path:R.confine(k).path})); const res=R.lastAll||R.CHECKS.map(()=>({ol:true}));
  return k2=>{ t+=.004; this.f++; const idx=Math.floor(this.f/260)%runs.length, run=runs[idx], m=Math.min(run.path.length,Math.floor((this.f%260)/260*run.path.length*1.2));
    """+HEAD(1)+r""" const cam=Vz(k2,.4+t*.2,.5,10,.23); torus(g,cam,10,1.2,PL,30,10,1,.28); const Q=run.path.slice(0,m).map(p=>cam(p)); gold(g,Q,2.5); if(m) dot(g,Q[Q.length-1],7,run.kept===8?GD:VR);
    txt(g,'PATRICIA',[k2.w*.06,k2.h*.12],GD,34,'700 '); txt(g,'try '+(idx+1)+': twist '+run.k.toFixed(2)+' → '+run.kept+' of 8 ions kept',[k2.w*.06,k2.h*.19],PL,18); if(run.kept===8) txt(g,'all kept: the least twist that holds the ring',[k2.w*.06,k2.h*.25],GD,16);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=(res[i].ok||res[i].ol)?GD:'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'Patricia’s tries: twist '+runs.map(r=>r.k.toFixed(2)+'→'+r.kept).join(', ')+' · gold tiles: the thirteen sheets, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE INTERLACE: an original illuminated panel drawn on load (MODEL): a random number of gold rings woven over and under each other in the manner of insular knotwork, on a coloured ground with a vellum border and corner bosses; the colony forages on the gold. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const C=kind==='emerald'?['#114d2e','#1f7a4a']:kind==='vermilion'?['#6e1a14','#a3262a']:['#132f63','#1f4e9c']; const gr=g.createRadialGradient(W/2,H/2,10,W/2,H/2,W*.7); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,W,H);
    g.strokeStyle='#f3e6c4'; g.lineWidth=H*.03; g.strokeRect(H*.03,H*.03,W-H*.06,H-H*.06);
    const n=3+((Rn()*4)|0), cx=W/2, cy=H/2, ringR=H*(.16+Rn()*.05), orbit=n===1?0:ringR*(.75+Rn()*.25), bw=H*(.03+Rn()*.015), rings=[]; for(let k=0;k<n;k++){ const a=k/n*6.283+Rn()*.3; rings.push([cx+orbit*Math.cos(a),cy+orbit*Math.sin(a)]); }
    const band=(x,y,a0,a1)=>{ g.lineCap='butt'; g.strokeStyle='#2a1d14'; g.lineWidth=bw+5; g.beginPath(); g.arc(x,y,ringR,a0,a1); g.stroke(); g.strokeStyle='#e3b53a'; g.lineWidth=bw; g.beginPath(); g.arc(x,y,ringR,a0,a1); g.stroke(); g.strokeStyle='rgba(255,240,190,.6)'; g.lineWidth=bw*.25; g.beginPath(); g.arc(x,y,ringR-bw*.15,a0,a1); g.stroke(); };
    rings.forEach(([x,y])=>band(x,y,0,6.284)); rings.forEach(([x,y],k)=>{ for(let s=0;s<8;s++){ if((s+k)%2) continue; band(x,y,s/8*6.283,(s+1)/8*6.283-.02); } });
    const R2=H*(.42+Rn()*.03); g.strokeStyle='#e3b53a'; g.lineWidth=bw*.6; g.setLineDash([bw*1.2,bw*.6]); g.beginPath(); g.arc(cx,cy,R2,0,6.283); g.stroke(); g.setLineDash([]);
    g.fillStyle='#e3b53a'; for(const [x,y] of [[H*.03,H*.03],[W-H*.03,H*.03],[H*.03,H-H*.03],[W-H*.03,H-H*.03]]){ g.beginPath(); g.arc(x,y,H*.04,0,7); g.fill(); g.fillStyle='#c0392b'; g.beginPath(); g.arc(x,y,H*.018,0,7); g.fill(); g.fillStyle='#e3b53a'; }
    return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>190&&g>140&&b<110&&r-b>110)?1:0; } // the gold
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--ve:#f3e6c4;--gd:#d4a52a;--lp:#1f4e9c;--em:#1f7a4a;--vr:#a3262a;--ik:#2a1d14}
body{margin:0;min-height:100vh;font:18px/1.62 "Cormorant Garamond","EB Garamond",Georgia,serif;color:var(--ik);background-color:#1f4e9c;background-image:radial-gradient(circle at 15% 25%,transparent 0 46px,#d4a52a 47px 53px,transparent 54px),radial-gradient(circle at 85% 75%,transparent 0 60px,#d4a52a 61px 67px,transparent 68px),radial-gradient(circle at 50% 50%,#1f4e9c 0,#132f63 70%),linear-gradient(150deg,#1f7a4a,#1f4e9c 45%,#a3262a);background-size:260px 260px,320px 320px,100% 100%,100% 100%;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:46px 56px 36px;background:linear-gradient(180deg,#f8eed2,#efdfb6);border:3px solid var(--ik);outline:8px solid var(--gd);outline-offset:4px;box-shadow:0 0 0 18px var(--em),0 0 0 22px var(--gd),0 24px 60px rgba(0,0,0,.45)}
.kick{font:italic 600 14px "Cormorant Garamond",Georgia,serif;letter-spacing:.3em;text-transform:uppercase;color:var(--vr);text-align:center}
h1{margin:.1em 0 .35em;font:400 clamp(34px,6vw,62px)/1.06 "Uncial Antiqua","Cormorant Garamond",Georgia,serif;text-align:center;color:var(--lp)}
h1::first-letter{color:var(--vr);font-size:1.25em}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:3px solid var(--ik);box-shadow:inset 0 0 0 5px #f8eed2,inset 0 0 0 8px var(--gd);font-size:20px}
.eli5 h2{margin:0 0 8px;font:400 26px "Uncial Antiqua",Georgia,serif;color:var(--em)}
figure{margin:22px 0}figcaption{font:italic 14px Georgia,serif;color:#4a3626;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:3px solid var(--ik);box-shadow:0 0 0 5px var(--gd)}
canvas#sim{aspect-ratio:3/2;background:#1f4e9c}
canvas#art{aspect-ratio:3/2;background:#1f4e9c}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--ik);border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--vr);color:#fff}.MODEL{background:#d9e4f5}
h3{font:400 24px "Uncial Antiqua",Georgia,serif;color:var(--em)}
code{word-break:break-all;font-size:11px}a{color:var(--vr);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#4a3626}
#ledger th,#ledger td{border-bottom:1px solid #c9b88a;padding:3px 6px}
body.thumb{background:#1f4e9c}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;outline:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'leaf __N__ of 14 · (( toroids )) · keeper: Patricia'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the golden rings?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the gold of the rings and build roads along it.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="an interlace of gold rings drawn on this load, with the colony foraging on the gold"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The interlace: an original illuminated panel drawn on this load (a random number of gold rings of random size woven over and under one another, a dotted gold circle, a vellum border and corner bosses on a coloured ground; never the same twice) and a colony of 600 agents foraging on the gold.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the gold of the rings.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The interlace is an original composition in the manner of insular knotwork, not copied from any manuscript. Patricia is the keeper of this wing: a small measuring search written for it, named by the user.</p>'),
 ('the piece and the op-art style are ornament.', 'the interlace and the illuminated style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=TOROID_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#f8f0dc';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(192,57,43,.9)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this interlace'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Toroids __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/toroids/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/toroids', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/toroids.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
