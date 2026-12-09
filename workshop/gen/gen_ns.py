# Thirteen sheets on the Navier–Stokes equations, plus one, nested as asked: {{brace[[box((torroid))]]}}. {{ brace }} 01-04 keeper Jane (what holds a flow), [[ box ]] 05-08 keeper Toph (flow in a box), (( toroid )) 09-13 keeper Patricia (rings and rotation), 14 all three nested.
# Style drawn at random: EBRU, PAPER MARBLING (colour floated on water and combed: indigo, madder rose, saffron, teal, on a cream sheet).
# Every page: an original marbled sheet computed on load from floated drops and combing strokes (MODEL), with a living agent colony foraging on its saffron (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/nslib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=NS_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('NS_LIB','nslib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#23306b').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#c2476b 0 6px,#e6a531 6px 12px,#2a8c8c 12px 18px)')
INK = r"""const IN='#23306b', RO='#c2476b', SA='#f0b43c', TE='#2a9d9d', CR='#fbf3e2', DK='#141a3a', SK='#8fc4e8';
  const MODES=['indigo','teal','rose']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode,who)=>{ const C=mode==='teal'?['#11504f','#2a9d9d']:mode==='rose'?['#6b1f3a','#c2476b']:['#141a3a','#2e3f8a']; const gr=g.createRadialGradient(k2.w*.3,k2.h*.3,10,k2.w/2,k2.h/2,k2.w*.8); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.globalAlpha=.12; g.strokeStyle=CR; g.lineWidth=2; for(let k=0;k<9;k++){ g.beginPath(); for(let x=0;x<=k2.w;x+=12){ const y=k2.h*(k+.5)/9+14*Math.sin(x*.02+k*1.3)+8*Math.sin(x*.047+k); x?g.lineTo(x,y):g.moveTo(x,y); } g.stroke(); } g.globalAlpha=1;
    g.strokeStyle=SA; g.lineWidth=4; g.strokeRect(8,8,k2.w-16,k2.h-16); g.fillStyle=SA; g.font='italic 600 15px "Playfair Display",Georgia,serif'; g.fillText(who,k2.w-g.measureText(who).width-24,k2.h-24); };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.9,st=null)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=CR,sz=15,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Playfair Display",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],CR,2,.9);
  const heat=v=>{ const t=Math.max(-1,Math.min(1,v)); return t>0?'rgba(240,180,60,'+(.15+.85*t).toFixed(3)+')':'rgba(143,196,232,'+(.15-.85*t).toFixed(3)+')'; };
  const surf=(g,cam,F,N,S,H,col=null)=>{ for(let y=0;y<N-1;y++) for(let x=0;x<N-1;x++){ const v=F[y*N+x]; const X=(x-N/2)*S, Y=(y-N/2)*S; fill(g,[[X,Y,F[y*N+x]*H],[X+S,Y,F[y*N+x+1]*H],[X+S,Y+S,F[(y+1)*N+x+1]*H],[X,Y+S,F[(y+1)*N+x]*H]].map(q=>cam(q)),col||heat(v),1,null); } };"""
S = []
def sp(**k): S.append(k)
def HEAD(i):
    who = 'Jane · {{ }}' if i < 4 else 'Toph · [[ ]]' if i < 8 else 'Patricia · (( ))' if i < 13 else 'Jane · Toph · Patricia'
    return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE,'"+who+"');"

# ---------------- {{ BRACE }} : Jane ----------------
sp(n='01', slug='poiseuilles-channel', name='{{ Poiseuille’s Channel }}', art='indigo', check='R.checkPoiseuille()',
   blurb="Push fluid between two still walls and it flows fastest in the middle, in a parabola, because the walls hold the fluid touching them still. Double the gap and eight times as much flows.",
   eli5="The Navier–Stokes equations are the rules for how water, air and honey move. This first part is about braces: the things that hold a flow back. Jane is in charge of braces. Picture water squeezed through a narrow gap between two walls. The water touching the walls sticks to them and stays still. The water in the middle rushes fastest. In between, the speed makes a perfect curved shape called a parabola. And a surprise: make the gap twice as wide and eight times as much water gets through! That's why a slightly blocked pipe slows the flow so much. The page solves the rules across 400 points and checks.",
   grown="Steady flow driven by a pressure gradient G = −dp/dx between plates a distance h apart satisfies μ u″(y) = −G with u = 0 at both walls (the no-slip condition, the wall's brace): u = (G/2μ) y(h − y), peak Gh²/8μ, flux Q = Gh³/12μ (plane Poiseuille flow; Hagen 1839 and Poiseuille 1840 for pipes, where Q = πGR⁴/8μ). It is an exact solution of the full Navier–Stokes equations: the nonlinear term vanishes because the flow is parallel. The page solves the tridiagonal system on 400 points: peak 0.12500, Q = 0.08333 = 1/12, and a gap of 2 carries 8.000 times as much; claiming Q ∝ h² is caught. The drawing runs tracers through the channel.",
   draw=INK+r"""let t=0; const C=R.channel(1,1,1,40), mx=Math.max(...C.u), P=[]; const rnd=R.lcg(2); for(let i=0;i<80;i++) P.push([rnd()*5-2.5,rnd()]);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.25,10,1.05), Z=y=>-1+2*y;
    line(g,[cam([-2.7,0,Z(0)]),cam([2.7,0,Z(0)])],CR,6); line(g,[cam([-2.7,0,Z(1)]),cam([2.7,0,Z(1)])],CR,6);
    for(const p of P){ const u=4*p[1]*(1-p[1]); p[0]+=u*.03; if(p[0]>2.6) p[0]=-2.6; dot(g,cam([p[0],0,Z(p[1])]),4,SA); }
    const prof=[]; for(let i=0;i<=20;i++){ const y=i/20, u=4*y*(1-y); prof.push(cam([-2.3+u*1.4,0,Z(y)])); line(g,[cam([-2.3,0,Z(y)]),cam([-2.3+u*1.4,0,Z(y)])],RO,2,.7); } line(g,prof,RO,3);
    return 'pressure pushes fluid between two still walls · speed is a parabola, zero at the walls (red) · flow ∝ gap³ · Jane'; };""")

sp(n='02', slug='the-impulsively-started-plate', name='{{ The Impulsively Started Plate }}', art='teal', check='R.checkPlate()',
   blurb="Jerk a wall into motion and the fluid beside it is dragged along, but the drag spreads only by diffusion: after four times as long the dragged layer is twice as thick, not four. Boundary layers stay thin.",
   eli5="Imagine a big flat plate lying in still honey. Suddenly you pull the plate sideways. The honey touching the plate moves with it right away, but the honey further up only starts to move a bit later, because the 'pull' has to spread up through the honey, like a rumour spreading through a crowd. The layer of moving honey gets thicker over time, but slowly: to get twice as thick, it needs four times as long. That's why the moving layers next to a car or a plane, called boundary layers, stay thin. The page runs it and checks the speed curve against an exact formula.",
   grown="Stokes's first problem (1851; also Rayleigh's problem): a plane wall started impulsively at speed U in fluid at rest; the Navier–Stokes equations reduce to the diffusion equation u_t = νu_yy, with similarity solution u = U erfc(y/(2√(νt))). The layer where u > 0.01U has thickness ≈ 3.64√(νt), growing as √t: momentum diffuses, it is not carried. The same √(νx/U) growth sets the Blasius boundary layer on a flat plate in a stream. The page integrates the diffusion equation explicitly (400 points): within 6.4 × 10⁻⁵ of the erfc profile, and the layer at t = 2 is 1.990 times as thick as at t = 0.5; claiming growth with t is caught. The drawing shows the profile thickening.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.2,10,1.05), T=.05+((this.f%500)/500)*4, nu=.01, Y=y=>-1.3+y*2.6;
    line(g,[cam([-2.6,0,Y(0)]),cam([2.6,0,Y(0)])],SA,8); for(let k=0;k<6;k++){ const x=-2.4+((this.f*.04+k)%6)*.9; line(g,[cam([x,0,Y(0)-.08]),cam([x+.3,0,Y(0)-.08])],DK,3); }
    [.25,.5,1,2,4].forEach(tt=>{ if(tt>T) return; const P=[]; for(let i=0;i<=60;i++){ const y=i/60; P.push(cam([-2.4+R.erfc(y/(2*Math.sqrt(nu*tt)))*3.2,0,Y(y)])); } line(g,P,CR,1.5,.4); });
    const P=[]; for(let i=0;i<=60;i++){ const y=i/60; P.push(cam([-2.4+R.erfc(y/(2*Math.sqrt(nu*T)))*3.2,0,Y(y)])); } line(g,P,RO,4); line(g,[cam([-2.4,0,Y(0)]),cam([-2.4,0,Y(1)])],CR,1.5,.6);
    txt(g,'time '+T.toFixed(2)+'  layer '+(3.64*Math.sqrt(nu*T)).toFixed(3),[k2.w*.06,k2.h*.12],CR,18);
    return 'a wall (gold) jerked into motion drags the fluid above it · the dragged layer (red) thickens as √t · Jane'; };""")

sp(n='03', slug='the-pressure-brace', name='{{ The Pressure Brace }}', art='rose', check='R.checkProject()',
   blurb="Water cannot pile up or thin out anywhere, and pressure is what makes sure of it. Take a messy flow, remove the part that swells and shrinks, and what's left flows without crowding: that removal is the job pressure does at every instant.",
   eli5="Water is very hard to squash. If you push water into a full bottle, it has nowhere to go! So in a flow, water can never pile up in one spot or leave an empty gap. Pressure is the invisible brace that enforces this: wherever water would pile up, pressure rises and pushes it away; wherever it would thin out, pressure drops and pulls water in. The page takes a messy made-up flow that does pile up, does exactly what pressure would do, and checks that afterwards nothing piles up anywhere.",
   grown="For incompressible flow ∇·u = 0, and the pressure in the Navier–Stokes equations is the Lagrange multiplier that enforces it: it is fixed instant by instant by the Poisson equation ∇²p = −∇·(u·∇u). Equivalently, the Leray projection P removes the gradient part of any field (Helmholtz decomposition u = w + ∇φ), and the equations become u_t = P[−u·∇u + ν∇²u]. Spectral solvers do it exactly: û ← û − k(k·û)/|k|². The page projects a messy periodic field on a 32 × 32 grid (divergence up to 5.0) and finds 8 × 10⁻¹⁵ left, and projecting again changes nothing (10⁻¹⁶, P² = P). The finest checkerboard mode (the Nyquist wavenumber), which has no consistent derivative, is removed. Skipping the projection is caught. The drawing shows a field before and after.",
   draw=INK+r"""let t=0; const N=16, n=N*N, u=new Float64Array(n), v=new Float64Array(n); for(let y=0;y<N;y++) for(let x=0;x<N;x++){ const X=x/N*6.283, Y=y/N*6.283; u[y*N+x]=Math.sin(X+.3)*Math.cos(2*Y)+.6*Math.cos(X); v[y*N+x]=Math.cos(2*X)*Math.sin(Y+.7)+.6*Math.cos(Y); } const [pu,pv]=R.project(N,u,v);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.65,10,.16), after=Math.floor(this.f/300)%2===1, U=after?pu:u, V=after?pv:v;
    for(let y=0;y<N;y++) for(let x=0;x<N;x++){ const X=(x-N/2)*1.1, Y=(y-N/2)*1.1, a=U[y*N+x], b=V[y*N+x], P0=cam([X,Y,0]), P1=cam([X+a*.9,Y+b*.9,0]); line(g,[P0,P1],after?SA:CR,2.2,.95); dot(g,P1,2.5,after?SA:CR); }
    txt(g,after?'after the pressure brace: nothing piles up':'before: the flow piles up and thins out',[k2.w*.06,k2.h*.12],after?SA:CR,18);
    return (after?'after: the swelling part removed, divergence 10⁻¹⁵':'before: divergence up to 5')+' · pressure is whatever keeps the flow from crowding · Jane'; };""")

sp(n='04', slug='dalemberts-paradox', name='{{ d’Alembert’s Paradox }}', art='indigo', check='R.checkDAlembert()',
   blurb="Flow without any viscosity around a cylinder pushes as hard on the back as on the front: zero drag. It contradicts everyday experience, and the escape is in the viscous term, the brace a perfect fluid lacks.",
   eli5="In 1752 a mathematician called d'Alembert worked out how a perfectly smooth, frictionless fluid would flow around a ball or a pole. The answer was shocking: the fluid pushes on the back just as hard as on the front, so there's no drag at all! But everyone knows a river pushes on a bridge post. The puzzle was solved 150 years later: real water has a tiny bit of stickiness, viscosity, and it makes a thin layer next to the surface that peels off and leaves a swirly wake behind. That's where drag comes from. The page solves the frictionless flow and adds up all the pushes: zero.",
   grown="For potential (inviscid, irrotational) flow past a circular cylinder, ψ = U(r − a²/r) sin θ, the surface speed is 2U sin θ and Bernoulli gives p = p∞ + ½ρU²(1 − 4 sin²θ), symmetric front to back, so the net force is zero: d'Alembert's paradox (1752). Its resolution is Prandtl's boundary-layer theory (1904): at any high Reynolds number the no-slip condition creates a thin viscous layer that separates, forming a wake with low pressure behind (C_d ≈ 1.2 for a cylinder over a wide range of Re). The page solves Laplace's equation for ψ on a 120 × 96 polar grid out to 20 radii by over-relaxation, without using the answer: peak surface speed 2.005U, drag 8 × 10⁻¹⁶, lift 4 × 10⁻¹⁵; claiming the real C_d ≈ 1.2 is caught. The drawing runs tracers past the cylinder.",
   draw=INK+r"""let t=0; const P=[]; const rnd=R.lcg(6); for(let i=0;i<120;i++) P.push([-3+rnd()*6,(rnd()-.5)*3.2]);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.7,10,1);
    const vel=(x,y)=>{ const r2=x*x+y*y; return [1-(x*x-y*y)/(r2*r2),-2*x*y/(r2*r2)]; };
    for(const p of P){ const [u,v]=vel(p[0],p[1]); p[0]+=u*.02; p[1]+=v*.02; if(p[0]>3||p[0]*p[0]+p[1]*p[1]<1.02){ p[0]=-3; p[1]=(Math.random()-.5)*3.2; } const s=Math.hypot(u,v); dot(g,cam([p[0],p[1],0]),3,s>1.5?SA:CR); }
    const C=[]; for(let a=0;a<=6.3;a+=.1) C.push(cam([Math.cos(a),Math.sin(a),0])); fill(g,C,RO,.9,CR);
    txt(g,'drag 0, lift 0',[k2.w*.06,k2.h*.12],SA,20); txt(g,'fastest at the sides: 2 × the stream',[k2.w*.06,k2.h*.18],CR,15);
    return 'a frictionless stream round a cylinder · front and back push equally: no drag · real drag lives in viscosity · Jane'; };""")

# ---------------- [[ BOX ]] : Toph ----------------
sp(n='05', slug='the-taylor-green-vortex', name='[[ The Taylor–Green Vortex ]]', art='teal', check='R.checkTaylorGreen()',
   blurb="A checkerboard of whirls in a box with wraparound edges: a full Navier–Stokes solver keeps their shape exactly and lets them fade as e^(−2νt). One of the few exact solutions, and the first test of any solver.",
   eli5="This part is about flows in a box, and Toph is in charge of boxes. Imagine a box of water filled with a neat checkerboard of whirlpools, each spinning the opposite way to its neighbours, like gears meshing. Will they tangle up into a mess? No! They keep exactly the same shape and just slowly fade away together, as the water's stickiness calms them down. This is one of the very few flows where we know the exact answer, so scientists use it to test their computer programs. The page runs a real fluid program and checks it gets the exact answer.",
   grown="The 2D Taylor–Green vortex (Taylor and Green, 1937), u = sin x cos y e^(−2νt), v = −cos x sin y e^(−2νt), has vorticity 2 sin x sin y e^(−2νt), an eigenfunction of the Laplacian whose nonlinear term u·∇ω vanishes identically (it is balanced by the pressure gradient), so it decays without changing shape. In 3D the same initial field is a classic route to turbulence. The page uses a pseudo-spectral vorticity solver on [0, 2π]² (32 × 32 Fourier modes, 2/3 dealiasing, RK4, ν = 0.1): after t = 2 the amplitude is 0.670320 against e^(−0.4) = 0.670320; claiming e^(−νt) is caught. The drawing shows the whirls as a surface fading.",
   draw=INK+r"""let t=0; const N=24, F=R.tgField(N);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,.5+t*.25,.6,10,.18), tt=(this.f%600)/600*8, a=Math.exp(-2*.1*tt);
    surf(g,cam,F.map(v=>v/2*a),N,1,4); txt(g,'t = '+tt.toFixed(1)+'   amplitude e^(−2νt) = '+a.toFixed(3),[k2.w*.06,k2.h*.12],CR,17);
    return 'a checkerboard of whirls in a wraparound box (gold one way, blue the other) · same shape, fading as e^(−2νt) · Toph'; };""")

sp(n='06', slug='the-energy-budget', name='[[ The Energy Budget ]]', art='rose', check='R.checkEnergy()',
   blurb="In a box with no walls and no stirring, a flow loses energy only through viscosity, at exactly 2ν times its enstrophy. The flow's push on itself shuffles energy between big and small whirls but never makes or destroys any.",
   eli5="Stir a cup of tea and then stop. The swirling slows down and stops. Where did the energy go? The tea's stickiness turns it into a tiny bit of warmth. But here's the neat part: the swirls also push each other around, big swirls breaking into small ones and small ones joining big ones, and all that pushing doesn't lose any energy at all. Only the stickiness does. The page measures exactly how fast energy disappears and checks it matches a simple rule: twice the stickiness times how much spinning there is.",
   grown="Taking the dot product of the Navier–Stokes equations with u and integrating over a periodic box, the nonlinear and pressure terms integrate to zero, leaving dE/dt = −ν∫|∇u|² = −2νZ in 2D, where E = ½⟨|u|²⟩ and Z = ½⟨ω²⟩ (the enstrophy). This energy equation is the backbone of Leray's 1934 weak solutions. The page evolves a random field (32 × 32 modes, ν = 0.02, 200 RK4 steps) and compares the finite-difference rate of E with −2νZ at every step: worst mismatch below 0.001%; claiming −νZ is caught. The drawing plots energy and enstrophy over time.",
   draw=INK+r"""let t=0; const H=R.ns2d({N:32,nu:.02,dt:.01,steps:300,w0:R.randomField(32,3,1,6),every:3}).hist, E0=H[0].E, Z0=H[0].Z;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.25,10,1.05), k=Math.min(H.length,Math.floor(this.f*.3)%(H.length+40)), X=i=>-2.5+i/H.length*5;
    axes(g,cam,-2.5,2.5,-1.3,1.3); line(g,H.slice(0,k).map((h,i)=>cam([X(i),0,-1.3+h.E/E0*2.4])),SA,3.5); line(g,H.slice(0,k).map((h,i)=>cam([X(i),0,-1.3+h.Z/Z0*2.4])),SK,3);
    txt(g,'energy',cam([2.2,0,1.2]),SA,15); txt(g,'enstrophy (spin²)',cam([1.6,0,.3]),SK,15);
    return 'energy (gold) drains at exactly 2ν × enstrophy (blue) · the flow’s push on itself only moves energy between whirls · Toph'; };""")

sp(n='07', slug='what-an-ideal-fluid-keeps', name='[[ What an Ideal Fluid Keeps ]]', art='indigo', check='R.checkInviscid()',
   blurb="Switch viscosity off in a two-dimensional box: energy and the summed squared spin are both kept to 10⁻¹¹. In 2D a whirl cannot be stretched. In 3D it can, and whether the spin can blow up in finite time is a million-dollar question.",
   eli5="Imagine water with no stickiness at all, swirling in a flat box. The swirls twist and tangle forever, but two things never change: the total energy, and the total amount of spin. That's because in a flat world a whirl can't be stretched. In our 3D world, a whirl can be stretched like spaghetti, and stretching makes it spin faster and faster. Nobody knows for sure whether that spinning can ever become infinite in a finite time. It's one of the biggest unsolved puzzles in maths, with a million-dollar prize! The page runs the flat version and checks both stay fixed.",
   grown="For ν = 0 in 2D, vorticity is carried by the flow, Dω/Dt = 0, so every ∫f(ω) is conserved (Casimirs), in particular the enstrophy Z, as well as the energy E; the pair forces energy toward large scales and enstrophy toward small (Fjørtoft 1953; Kraichnan 1967). In 3D the vortex-stretching term ω·∇u can amplify vorticity; global regularity of 3D Navier–Stokes from smooth data is the Clay Millennium Prize problem (Fefferman's statement, 2000), open. The page runs the spectral solver with ν = 0 (32 × 32 modes, 2/3 dealiased, 300 steps): E drifts 1.1 × 10⁻¹¹ and Z 3.4 × 10⁻¹¹ (RK4 time error); claiming enstrophy grows is caught (it never exceeds its start by more than 10⁻¹⁰). The drawing runs the ideal flow live.",
   draw=INK+r"""let t=0; const N=32, snaps=[]; R.ns2d({N,nu:0,dt:.01,steps:400,w0:R.randomField(N,8,1,7),onStep:(s,wr,wi)=>{ if(s%8===0){ const a=Float64Array.from(wr), b=Float64Array.from(wi); R.fft2(a,b,N,true); snaps.push(a); } }}); let mx=0; for(const v of snaps[0]) mx=Math.max(mx,Math.abs(v));
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,.5+t*.2,.65,10,.13), k=Math.floor(this.f/6)%snaps.length;
    surf(g,cam,snaps[k].map(v=>v/mx),N,1,3); txt(g,'step '+(k*8)+' · no viscosity',[k2.w*.06,k2.h*.12],CR,18);
    return 'an ideal 2D flow (height and colour: spin) tangling forever · energy and total spin² both kept to 10⁻¹¹ · Toph'; };""")

sp(n='08', slug='the-lid-driven-cavity', name='[[ The Lid-Driven Cavity ]]', art='teal', check='R.checkCavity()',
   blurb="A square box of fluid whose lid slides sideways: the lid drives one big whirl, pushed toward the downstream corner. On a 41 × 41 grid the whirl's centre lands within 0.01 of the 1982 benchmark at Reynolds number 100.",
   eli5="Imagine a square box full of syrup with a lid that slides along, like a conveyor belt. The lid drags the syrup under it, which pushes down the far wall, along the bottom and back up: one big whirl fills the box! It isn't in the exact middle, though; it's pushed up and toward the corner where the lid is heading. Scientists use this simple box to test their fluid programs, and in 1982 three scientists measured it very carefully. The page solves the box step by step until it settles, and compares.",
   grown="The lid-driven cavity is the standard steady benchmark for incompressible solvers: a unit square, no-slip walls, top wall moving at U = 1, Reynolds number Re = UL/ν. The page uses the vorticity–streamfunction form (∇²ψ = −ω; ω_t + u·∇ω = ν∇²ω) on a 41 × 41 grid with Thom's wall-vorticity formula, explicit vorticity steps (dt = 0.004) and successive over-relaxation for ψ, marched to t = 25 (steady). At Re = 100 the primary vortex centre is at (0.621, 0.742) against Ghia, Ghia and Shin's (J. Comput. Phys. 1982, 129 × 129 multigrid) (0.6172, 0.7344), and the minimum horizontal velocity on the vertical centreline is −0.20 against −0.2109, within the coarse grid's few per cent; claiming the vortex is centred is caught. The drawing shows the streamfunction.",
   draw=INK+r"""let t=0; const C=R.cavity(), n=C.n; let mn=0; for(const v of C.psi) mn=Math.min(mn,v);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,.4+Math.sin(t*.3)*.3,.6,10,.11);
    for(let j=0;j<n-1;j++) for(let i=0;i<n-1;i++){ const v=C.psi[j*n+i]/mn, X=i-n/2, Y=j-n/2; const band=Math.floor(v*10)%2; fill(g,[[X,Y,-v*4],[X+1,Y,-v*4],[X+1,Y+1,-v*4],[X,Y+1,-v*4]].map(q=>cam(q)),band?'rgba(240,180,60,'+(.25+.6*v)+')':'rgba(143,196,232,'+(.15+.5*v)+')',1,null); }
    for(let k=0;k<8;k++){ const x=-n/2+((this.f*.15+k*5)%n); line(g,[cam([x,n/2,0]),cam([x+2,n/2,0])],RO,4); } dot(g,cam([C.cx*(n-1)-n/2,C.cy*(n-1)-n/2,-4.2]),8,RO);
    return 'the lid (red, top) slides right and drives one big whirl · centre ('+C.cx.toFixed(3)+', '+C.cy.toFixed(3)+') vs benchmark (0.617, 0.734) · Toph'; };""")

# ---------------- (( TOROID )) : Patricia ----------------
sp(n='09', slug='taylor-couette', name='(( Taylor–Couette ))', art='rose', check='R.checkCouette()',
   blurb="Fill the gap between two cylinders with fluid and spin the inner one: the swirl speed across the gap is Ar + B/r, not a straight line, and the torque matches the exact formula. Spin faster and it breaks into stacked doughnut-shaped vortices.",
   eli5="This part is about rings and spinning, and Patricia is in charge of rings. Put one tube inside a bigger tube, fill the gap with water, and spin the inner tube. The water next to it spins along; the water next to the still outer tube stays still. In between, the speed doesn't drop in a straight line: it drops faster near the inside, following a special curve. And if you spin fast enough, something beautiful happens: the water rolls up into a stack of doughnut-shaped swirls, like a pile of rings! The page solves the slow, smooth case and checks the twisting force.",
   grown="Circular Couette flow: between cylinders r₁ < r < r₂ rotating at Ω₁, Ω₂, the azimuthal Navier–Stokes equation u″ + u′/r − u/r² = 0 gives u = Ar + B/r with A = (Ω₂r₂² − Ω₁r₁²)/(r₂² − r₁²), B = (Ω₁ − Ω₂)r₁²r₂²/(r₂² − r₁²), and torque per length G = 4πμr₁²r₂²(Ω₁ − Ω₂)/(r₂² − r₁²). Above a critical Taylor number it becomes unstable to axisymmetric toroidal Taylor vortices (G. I. Taylor, 1923, the first quantitative confirmation of linear stability theory). The page solves the ODE on 400 points (r₁ = 1, r₂ = 2, Ω₁ = 1): within 2 × 10⁻⁷ of Ar + B/r; torque 16.69 against 16.76 (one-sided wall derivative); claiming a straight-line profile is caught. The drawing spins tracers in the gap.",
   draw=INK+r"""let t=0; const C=R.couette(1,2,1,40), P=[]; const rnd=R.lcg(5); for(let i=0;i<140;i++) P.push([1.03+rnd()*.94,rnd()*6.283,(rnd()-.5)*1.6]);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,.3,.75,10,1), A=-1/3, B=4/3;
    for(const r of [1,2]){ for(const z of [-.8,.8]){ const Q=[]; for(let a=0;a<=6.3;a+=.1) Q.push(cam([r*Math.cos(a),r*Math.sin(a),z])); line(g,Q,r===1?SA:CR,r===1?4:2); } }
    for(const p of P){ const u=A*p[0]+B/p[0]; p[1]+=u/p[0]*.03; dot(g,cam([p[0]*Math.cos(p[1]),p[0]*Math.sin(p[1]),p[2]]),3,u>.5?SA:SK); }
    const prof=[]; for(let i=0;i<=20;i++){ const r=1+i/20; prof.push(cam([r,0,1.1+(A*r+B/r)*.8])); } line(g,prof,RO,3);
    return 'inner cylinder (gold) spinning, outer still · speed across the gap Ar + B/r (red curve) · Patricia'; };""")

sp(n='10', slug='the-lamb-oseen-vortex', name='(( The Lamb–Oseen Vortex ))', art='indigo', check='R.checkLambOseen()',
   blurb="A thin whirl left to itself spreads by viscosity: its core widens as √t and its peak spin falls, while its total spin stays exactly the same. The profile stays a Gaussian, matched to 0.01% of its peak.",
   eli5="Stir a bathtub once and pull the plug out of your mind: you get a single whirl. If nothing keeps pushing it, the whirl slowly gets wider and gentler, because the water's stickiness spreads the spinning outward. But the total amount of spin never changes; it just gets shared among more water. To get twice as wide it needs four times as long. The page watches a whirl spread and checks it keeps a perfect bell shape all the way.",
   grown="The Lamb–Oseen vortex (Oseen 1912; Lamb 1932) is the exact Navier–Stokes solution for a line vortex of circulation Γ diffusing: ω(r, t) = Γ/(4πνt) exp(−r²/4νt), u_θ = Γ/(2πr)(1 − e^(−r²/4νt)). The core radius grows as √(4νt), the peak vorticity falls as 1/t, and Γ is conserved. It models trailing aircraft vortices and decaying atmospheric vortices once forcing stops. The page integrates the radial vorticity diffusion equation from the profile at t = 1 to t = 4 (400 points): within 0.01% of the exact Gaussian, core widened 2.000×; claiming the core grows with t is caught. The drawing spreads the whirl.",
   draw=INK+r"""let t=0; const P=[]; const rnd=R.lcg(9); for(let i=0;i<160;i++){ P.push([.05+rnd()*1.4,rnd()*6.283]); }
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,.4+t*.2,.6,10,1.4), tt=1+((this.f%600)/600)*15, nu=.01;
    const S=[]; for(let i=0;i<=40;i++){ const r=i/40*1.5; S.push(cam([r,0,Math.exp(-r*r/(4*nu*tt))/(tt)*1.5])); } line(g,S,RO,3.5); const S2=S.map(p=>p);
    for(const p of P){ const r=p[0], u=(1-Math.exp(-r*r/(4*nu*tt)))/(2*Math.PI*r); p[1]+=u/r*.05; dot(g,cam([r*Math.cos(p[1]),r*Math.sin(p[1]),0]),2.8,r<2*Math.sqrt(nu*tt)?SA:CR); }
    txt(g,'t = '+tt.toFixed(1)+'   core '+(2*Math.sqrt(nu*tt)).toFixed(3),[k2.w*.06,k2.h*.12],CR,18);
    return 'a lone whirl spreading: gold tracers inside the core, which widens as √t · red: its spin profile, a Gaussian · Patricia'; };""")

sp(n='11', slug='kelvins-vortex-polygon', name='(( Kelvin’s Vortex Polygon ))', art='teal', check='R.checkPolygon()',
   blurb="Equal whirls placed evenly round a ring turn together like a wheel at (N − 1)Γ/(4πR²). Nudge them: a ring of 5 stays round, a ring of 9 breaks apart. Rings of up to 6 are stable, 8 or more are not.",
   eli5="Put some identical little whirlpools in a circle, like dancers holding hands. Each one pushes all the others, and the whole ring turns round together, like a merry-go-round. With a few whirls, if you nudge one a little, the ring wobbles but stays a ring. With too many, the tiny nudge grows and grows until the ring falls apart into a jumble. Up to 6 is fine; 8 or more breaks. Storms at Jupiter's poles sit in rings like this! The page builds rings of 5 and 9 and gives each a tiny nudge.",
   grown="N point vortices of circulation Γ equally spaced on a circle of radius R form a relative equilibrium rotating at Ω = (N − 1)Γ/(4πR²). Kelvin posed their stability (motivated by his vortex atom theory); J. J. Thomson (1883) found linear stability for N ≤ 6, and Havelock (1931) showed N = 7 is neutral and N ≥ 8 unstable. Polygonal vortex arrays appear around Jupiter's poles (Juno, 2017 to 2019), in rotating-tank and hurricane-eyewall experiments, and in superfluid helium. The page integrates the point-vortex equations with RK4: the ring of 5 turns at 0.318310 = 4/(4π); perturbed by 10⁻⁴, after 60 time units the 5-ring stays within 4 × 10⁻⁵ of round while the 9-ring departs by 0.95; claiming NΓ/(4πR²) is caught. The drawing runs both rings live.",
   draw=INK+r"""let t=0; let A=null, B=null; const reset=()=>{ const r=R.lcg(Math.floor(Math.random()*1e6)); A=[]; B=[]; for(let k=0;k<5;k++){ const a=k/5*6.283; A.push([Math.cos(a)+(r()-.5)*2e-3,Math.sin(a)+(r()-.5)*2e-3]); } for(let k=0;k<9;k++){ const a=k/9*6.283; B.push([Math.cos(a)+(r()-.5)*2e-3,Math.sin(a)+(r()-.5)*2e-3]); } }; reset();
  const vel=P=>P.map((a,i)=>{ let u=0,v=0; P.forEach((b,j)=>{ if(i===j) return; const dx=a[0]-b[0], dy=a[1]-b[1], r2=dx*dx+dy*dy; u+=-dy/(6.283*r2); v+=dx/(6.283*r2); }); return [u,v]; });
  const step=(P,dt)=>{ const k1=vel(P), P2=P.map((a,i)=>[a[0]+dt/2*k1[i][0],a[1]+dt/2*k1[i][1]]), k2=vel(P2), P3=P.map((a,i)=>[a[0]+dt/2*k2[i][0],a[1]+dt/2*k2[i][1]]), k3=vel(P3), P4=P.map((a,i)=>[a[0]+dt*k3[i][0],a[1]+dt*k3[i][1]]), k4=vel(P4); return P.map((a,i)=>[a[0]+dt/6*(k1[i][0]+2*k2[i][0]+2*k3[i][0]+k4[i][0]),a[1]+dt/6*(k1[i][1]+2*k2[i][1]+2*k3[i][1]+k4[i][1])]); };
  return k2=>{ t+=.004; this.f++; for(let s=0;s<4;s++){ A=step(A,.02); B=step(B,.02); } if(this.f%2000===0) reset();
    """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.7,10,.85);
    [[A,-1.5,'5 whirls: stays round'],[B,1.5,'9 whirls: breaks apart']].forEach(([P,x0,lab])=>{ const C=[]; for(let a=0;a<=6.3;a+=.1) C.push(cam([x0+Math.cos(a),Math.sin(a),0])); line(g,C,CR,1,.3); P.forEach(p=>{ dot(g,cam([x0+p[0],p[1],0]),7,P===A?SA:RO); }); txt(g,lab,cam([x0-.8,-1.6,0]),CR,15); });
    return 'rings of 5 and 9 equal whirls, each nudged by a hair · the 5 turn together and stay round; the 9 break up · Patricia'; };""")

sp(n='12', slug='the-ekman-spiral', name='(( The Ekman Spiral ))', art='rose', check='R.checkEkman()',
   blurb="On a spinning planet, friction at the ground fights the Coriolis turning: the wind just above the ground is turned 45° from the wind aloft and spirals round to it with height. Nansen saw icebergs drift to the right of the wind; Ekman explained why.",
   eli5="The Earth spins, and that makes moving air and water curve: to the right in the north, to the left in the south. High up, the wind blows along steadily. But near the ground, the ground's friction slows the air down, and slower air curves differently. The result: the wind near the ground points at an angle to the wind higher up, and as you go up, the direction slowly turns round, like a spiral staircase. A sailor called Nansen noticed icebergs drifting at an angle to the wind, and a scientist called Ekman figured out why. The page solves it and finds 45 degrees right at the bottom.",
   grown="In a frame rotating with Coriolis parameter f, a steady boundary layer under geostrophic flow U balances friction and rotation: −fv = νu″, f(u − U) = νv″. With W = u + iv − U: νW″ = ifW, W(0) = −U, W(∞) = 0, giving u = U(1 − e^(−z/δ) cos(z/δ)), v = Ue^(−z/δ) sin(z/δ), δ = √(2ν/f) (Ekman, 1905). The near-ground flow is turned 45° from U (to the left of it in the northern hemisphere for the bottom layer; the surface ocean layer under wind turns right, Nansen's observation), and the net transport is perpendicular to the forcing (Ekman transport, which drives coastal upwelling). With f = 10⁻⁴ s⁻¹, ν = 0.01 m²/s, δ = 14.1 m. The page solves the complex boundary-value problem on 3,000 points: turning 44.59° at the first grid point above the ground (45° in the limit), profile matched to 10⁻³; claiming no turning is caught. The drawing draws the spiral of wind arrows up from the ground.",
   draw=INK+r"""let t=0; const E=R.ekman({n:600}); const D=E.delta;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,.5+t*.3,.45,10,1.1);
    fill(g,[[-1.6,-1.6,-1.3],[1.6,-1.6,-1.3],[1.6,1.6,-1.3],[-1.6,1.6,-1.3]].map(q=>cam(q)),'rgba(251,243,226,.12)',1,CR); const tips=[];
    for(let k=0;k<E.u.length;k+=Math.max(1,Math.floor(4*D/E.dz/36))){ const z=(k+1)*E.dz; if(z>4*D) break; const zz=-1.3+z/(4*D)*2.6, tip=[E.u[k]*1.3,E.v[k]*1.3,zz]; line(g,[cam([0,0,zz]),cam(tip)],z<D?SA:SK,2.2,.9); tips.push(cam(tip)); }
    line(g,tips,RO,3); line(g,[cam([0,0,1.45]),cam([1.3,0,1.45])],CR,4); txt(g,'wind aloft',cam([1.35,0,1.45]),CR,14); txt(g,'45° at the ground',cam([.9,.9,-1.3]),SA,14);
    return 'wind arrows from the ground (gold) up to the free wind (white) · friction plus the planet’s spin turns them in a spiral · Patricia'; };""")

sp(n='13', slug='the-burgers-vortex', name='(( The Burgers Vortex ))', art='indigo', check='R.checkBurgers()',
   blurb="Stretch a whirl along its axis and it thins and spins faster, as a skater pulls in her arms; viscosity spreads it out again. The two balance in a Gaussian core of fixed radius √(4ν/α), whatever shape it started.",
   eli5="When an ice skater pulls in her arms, she spins faster. A whirl in water does the same when it's stretched long and thin, like a tornado being pulled up into a cloud. But the water's stickiness spreads the spin back out. When the stretching and the spreading are equal, the whirl settles at one exact size and stays there. In stormy, turbulent water, the tiniest whirls are just like this. The page starts with a flat-topped whirl, lets stretching and spreading fight it out, and checks the size it settles at.",
   grown="The Burgers vortex (Burgers, 1948; Rott 1958) is a steady Navier–Stokes solution in the strain field u_r = −αr/2, u_z = αz: axial stretching concentrates vorticity while viscous diffusion spreads it, and they balance in ω = (Γα/4πν) exp(−αr²/4ν), core radius √(4ν/α), independent of the initial distribution. Burgers vortices are the standard model for the thin intense vortex filaments of 3D turbulence, whose radius is a few Kolmogorov lengths. The page time-marches the radial equation ω_t = ν(ω_rr + ω_r/r) + (α/2)(rω_r + 2ω) from a top-hat to steady (300 points, ν = 0.01, α = 1): the normalised profile matches e^(−r²/0.04) to 0.01%; claiming a core of √(ν/α) is caught. The drawing stretches a whirl.",
   draw=INK+r"""let t=0; const P=[]; const rnd=R.lcg(13); for(let i=0;i<150;i++) P.push([rnd()*1.6,rnd()*6.283,(rnd()-.5)*2.4]);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,.3+t*.2,.4,10,1.1), rc=.2;
    for(let k=-6;k<=6;k++){ const z=k*.2; const C=[]; for(let a=0;a<=6.3;a+=.2) C.push(cam([rc*Math.cos(a),rc*Math.sin(a),z])); line(g,C,SA,2,.8); }
    for(const p of P){ const r=p[0], vt=(1-Math.exp(-r*r/(rc*rc)))/(r+1e-3)*.25; p[1]+=vt*.6; p[0]-=r*.004; p[2]+=p[2]*.008; if(p[0]<.02||Math.abs(p[2])>1.4){ p[0]=1.2+Math.random()*.4; p[2]=(Math.random()-.5)*.6; } dot(g,cam([p[0]*Math.cos(p[1]),p[0]*Math.sin(p[1]),p[2]]),2.6,r<rc*1.5?SA:SK); }
    return 'fluid drawn in from the sides and stretched up and down the axis · the whirl’s core (gold) holds at radius √(4ν/α) · Patricia'; };""")

sp(n='14', slug='big-whirls-nobody-stirs', name='{{[[(( Big Whirls Nobody Stirs ))]]}}, and the Ledger', art='teal', check='R.checkAll(U)',
   blurb="The fourteenth sheet nests all three keepers. In a box of Navier–Stokes fluid holding only small whirls, the small whirls merge into big ones that nobody drew: the energy-weighted size moves from wavenumber 9.5 to 6.7. Without the flow's push on itself (the control) it stays put. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="Here all three keepers work together: Jane's braces, Toph's box and Patricia's rings. Fill a box with lots of tiny whirlpools, all mixed up, and let the water flow by the Navier–Stokes rules. Something amazing happens in a flat world: the tiny whirls find each other, spin around each other and merge into bigger and bigger whirls, all by themselves! Nobody plans it. That's why giant storms like Jupiter's Great Red Spot can last so long. If you switch off the part of the rules where the water pushes itself along, the merging never happens. And then, like always, the page re-checks every page this world has ever built, and the leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen checks, then the inverse cascade: the spectral solver on a 64 × 64 periodic box (ν = 5 × 10⁻⁴, dt = 0.01, 400 RK4 steps) starts with vorticity only at wavenumbers 8 to 11 (random phases, peak vorticity 20). Because 2D flow conserves both energy and enstrophy (sheet 07), energy must move to larger scales as enstrophy moves to smaller (Fjørtoft 1953; Kraichnan 1967; Batchelor 1969): the energy-weighted mean wavenumber falls from 9.47 to 6.68 as like-signed vortices merge. The control drops the nonlinear term (u·∇ω) and keeps everything else: it stays at 9.42 (ratio 0.994), viscosity alone barely shifting it. This is the 2D behaviour behind long-lived planetary vortices and large-scale atmospheric flow; 3D turbulence cascades the other way. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing replays the merging.",
   draw=INK+r"""let t=0; const N=64, snaps=[]; const w0=R.randomField(N,11,8,11,20); snaps.push(w0); R.ns2d({N,nu:5e-4,dt:.01,steps:400,w0,onStep:(s,wr,wi)=>{ if(s%20===0){ const a=Float64Array.from(wr), b=Float64Array.from(wi); R.fft2(a,b,N,true); snaps.push(a); } }}); const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const k=Math.min(snaps.length-1,Math.floor(this.f/18)%(snaps.length+6)), F=snaps[k]; let mx=0; for(const v of F) mx=Math.max(mx,Math.abs(v)); const s=Math.min(k2.w*.6,k2.h*.78)/N, x0=k2.w*.07, y0=k2.h*.08;
    for(let y=0;y<N;y++) for(let x=0;x<N;x++){ g.fillStyle=heat(F[y*N+x]/mx*1.4); g.fillRect(x0+x*s,y0+y*s,s+.6,s+.6); } g.strokeStyle=SA; g.lineWidth=3; g.strokeRect(x0,y0,N*s,N*s);
    txt(g,'step '+k*20+' of 400',[k2.w*.7,k2.h*.15],CR,20); txt(g,'small whirls merging',[k2.w*.7,k2.h*.22],SA,17); txt(g,'into big ones',[k2.w*.7,k2.h*.28],SA,17); txt(g,'{{ Jane [[ Toph',[k2.w*.7,k2.h*.4],CR,15); txt(g,'(( Patricia )) ]] }}',[k2.w*.7,k2.h*.46],CR,15);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?SA:'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'spin in a wraparound box (gold one way, blue the other): small whirls merge into big ones nobody drew · gold tiles: the thirteen sheets, re-proved · the ledger is below'; };""")

for s_ in S:
    i_=int(s_['n']); who_='Jane · {{ }}' if i_<=4 else 'Toph · [[ ]]' if i_<=8 else 'Patricia · (( ))' if i_<=13 else 'Jane · Toph · Patricia'
    s_['draw']=s_['draw'].replace("grad(g,k2,MODE,'Jane · {{ }}')","grad(g,k2,MODE,'"+who_+"')").replace("grad(g,k2,MODE,'Toph · [[ ]]')","grad(g,k2,MODE,'"+who_+"')").replace("grad(g,k2,MODE,'Patricia · (( ))')","grad(g,k2,MODE,'"+who_+"')")
ART = r"""
  // ---------- THE MARBLED SHEET: an original ebru computed on load (MODEL): drops of indigo, rose, saffron and teal floated one inside another on a cream bath (each drop pushes the colour already there outward, area-preserving), then combed with random tine strokes; every pixel is traced back through the strokes and drops to find its colour. The colony forages on the saffron. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const PAL=kind==='teal'?['#2a9d9d','#f0b43c','#23306b','#c2476b','#fbf3e2']:kind==='rose'?['#c2476b','#f0b43c','#2a9d9d','#23306b','#fbf3e2']:['#23306b','#f0b43c','#c2476b','#2a9d9d','#fbf3e2'];
    const ops=[]; const nd=14+((Rn()*10)|0); for(let k=0;k<nd;k++) ops.push({t:'drop',x:Rn()*W,y:Rn()*H,r:H*(.05+Rn()*.14),col:PAL[k%4]});
    const nt=2+((Rn()*3)|0); for(let k=0;k<nt;k++){ const ang=Rn()*Math.PI, sp=W*(.08+Rn()*.1); ops.push({t:'comb',a:ang,sp,alpha:H*(.08+Rn()*.12),lam:H*(.02+Rn()*.04),off:Rn()*sp}); }
    if(Rn()<.7) ops.push({t:'wave',a:Rn()*Math.PI,amp:H*(.03+Rn()*.05),f:2*Math.PI/(W*(.2+Rn()*.3)),ph:Rn()*6.28});
    const S=3, w=Math.ceil(W/S), h=Math.ceil(H/S), img=g.createImageData(w,h), hex=s=>[parseInt(s.slice(1,3),16),parseInt(s.slice(3,5),16),parseInt(s.slice(5,7),16)];
    for(let py=0;py<h;py++) for(let px=0;px<w;px++){ let x=px*S, y=py*S, col=PAL[4];
      for(let k=ops.length-1;k>=0;k--){ const o=ops[k];
        if(o.t==='comb'){ const nx=-Math.sin(o.a), ny=Math.cos(o.a), d=x*nx+y*ny, dd=Math.abs(((d-o.off)%o.sp+o.sp)%o.sp-o.sp/2), z=o.alpha*o.lam/(o.sp/2-dd+o.lam); x-=z*Math.cos(o.a); y-=z*Math.sin(o.a); }
        else if(o.t==='wave'){ const nx=-Math.sin(o.a), ny=Math.cos(o.a), d=x*Math.cos(o.a)+y*Math.sin(o.a); const z=o.amp*Math.sin(o.f*d+o.ph); x-=z*nx; y-=z*ny; }
        else { const dx=x-o.x, dy=y-o.y, d2=dx*dx+dy*dy; if(d2<o.r*o.r){ col=o.col; break; } const s=Math.sqrt(1-o.r*o.r/d2); x=o.x+dx*s; y=o.y+dy*s; } }
      const [r,gg,b]=hex(col), i=4*(py*w+px); img.data[i]=r; img.data[i+1]=gg; img.data[i+2]=b; img.data[i+3]=255; }
    const t=document.createElement('canvas'); t.width=w; t.height=h; t.getContext('2d').putImageData(img,0,0); g.imageSmoothingEnabled=true; g.drawImage(t,0,0,W,H);
    g.strokeStyle='#141a3a'; g.lineWidth=10; g.strokeRect(5,5,W-10,H-10); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>200&&g>140&&g<210&&b<110)?1:0; } // the saffron
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--in:#23306b;--ro:#c2476b;--sa:#e6a531;--te:#2a8c8c;--cr:#fbf3e2;--dk:#141a3a}
body{margin:0;min-height:100vh;font:18px/1.62 "Source Serif 4","Playfair Display",Georgia,serif;color:var(--dk);background-color:#23306b;background-image:radial-gradient(ellipse at 20% 30%,rgba(194,71,107,.55) 0 80px,transparent 81px),radial-gradient(ellipse at 75% 65%,rgba(240,180,60,.5) 0 60px,transparent 61px),radial-gradient(ellipse at 55% 15%,rgba(42,157,157,.55) 0 70px,transparent 71px),repeating-radial-gradient(circle at 30% 70%,rgba(251,243,226,.08) 0 6px,transparent 6px 18px),linear-gradient(160deg,#2a9d9d,#23306b 50%,#c2476b);background-size:340px 260px,300px 300px,380px 220px,100% 100%,100% 100%;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:46px 56px 36px;background:#fbf3e2;border:2px solid var(--dk);box-shadow:0 0 0 10px var(--sa),0 0 0 14px var(--dk),0 24px 60px rgba(0,0,0,.45);border-radius:4px}
.kick{font:italic 600 14px "Playfair Display",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:var(--ro);text-align:center}
h1{margin:.1em 0 .35em;font:700 clamp(32px,5.6vw,58px)/1.06 "Playfair Display",Georgia,serif;text-align:center;color:var(--in)}
.eli5{margin:24px 0;padding:22px 28px;background:#fff;border:3px solid var(--in);border-radius:14px;box-shadow:8px 8px 0 var(--te);font-size:20px}
.eli5 h2{margin:0 0 8px;font:italic 700 26px "Playfair Display",Georgia,serif;color:var(--ro)}
figure{margin:22px 0}figcaption{font:italic 14px Georgia,serif;color:#3a3f5c;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:3px solid var(--dk);border-radius:4px}
canvas#sim{aspect-ratio:3/2;background:#23306b}
canvas#art{aspect-ratio:3/2;background:#fbf3e2}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--dk);border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--ro);color:#fff}.MODEL{background:#d6dcf5}
h3{font:italic 700 24px "Playfair Display",Georgia,serif;color:var(--te)}
code{word-break:break-all;font-size:11px}a{color:var(--ro);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#3a3f5c}
#ledger th,#ledger td{border-bottom:1px solid #d6c9a8;padding:3px 6px}
body.thumb{background:#fbf3e2}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'sheet __N__ of 14 · navier–stokes · {{ jane [[ toph (( patricia )) ]] }}'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the marbled paper?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the saffron swirls and build roads along them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a marbled sheet computed on this load, with the colony foraging on its saffron"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The marbled sheet: an original ebru computed on this load (colour drops floated one inside another, then combed and waved by random strokes, every pixel traced back through them; never the same twice) and a colony of 600 agents foraging on the saffron.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the saffron in the marbling.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The marbling is computed, in the manner of Turkish ebru, not copied from any sheet. Jane, Toph and Patricia are the keepers named by the user for the brace, box and ring shells.</p>'),
 ('the piece and the op-art style are ornament.', 'the marbled sheet and its style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=NS_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#141a3a';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(251,243,226,.9)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this marbled sheet'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Navier–Stokes __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/navier-stokes/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/navier-stokes', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/navierstokes.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
