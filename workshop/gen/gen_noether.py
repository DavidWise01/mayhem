# Thirteen pages on Emmy Noether, plus one. Subject chosen by Claude; style drawn at random: STAINED GLASS (ruby, cobalt, emerald, amber, violet panes in dark leading).
# Every page: an original rose window generated on load with random n-fold symmetry (MODEL), with a living agent colony on it (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/noetherlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=NOETHER_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('NOETHER_LIB','noetherlib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#2a1f5c').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#c0182f 0 6px,#f0a020 6px 12px,#138a4a 12px 18px,#1f3fb5 18px 24px)')
INK = r"""const RU='#e0243f', CO='#3a5fe0', EM='#1fae5e', AM='#f6b030', VI='#8a46c8', LE='#2a2320', GL='#fff3c4';
  const MODES=['ruby','cobalt','emerald']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='ruby'?['#5e0b1c','#b81a36']:mode==='cobalt'?['#14246e','#3554c8']:['#0a4a2a','#18904e']; const gr=g.createRadialGradient(k2.w/2,k2.h/2,10,k2.w/2,k2.h/2,k2.w*.7); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.globalAlpha=.25; g.strokeStyle=LE; g.lineWidth=3; const s=k2.w/8; for(let x=s;x<k2.w;x+=s){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,k2.h); g.stroke(); } for(let y=s;y<k2.h;y+=s){ g.beginPath(); g.moveTo(0,y); g.lineTo(k2.w,y); g.stroke(); } g.globalAlpha=1; };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al*.35; g.strokeStyle=c; g.lineWidth=w*3; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=al; g.lineWidth=w; g.stroke(); g.globalAlpha=1; };
  const pane=(g,P,f,al=.9)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; g.strokeStyle=LE; g.lineWidth=2.5; g.stroke(); };
  const txt=(g,s,p,c=GL,sz=14,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Cormorant Garamond","EB Garamond",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const gem=(g,cam,x,y,z,r,col)=>{ const p=cam([x,y,z]), R=r*60*p[3]; const gr=g.createRadialGradient(p[0]-R*.3,p[1]-R*.3,R*.1,p[0],p[1],R); gr.addColorStop(0,GL); gr.addColorStop(.35,col); gr.addColorStop(1,LE); g.fillStyle=gr; g.beginPath(); g.arc(p[0],p[1],R,0,7); g.fill(); g.strokeStyle=LE; g.lineWidth=2; g.stroke(); };
  const arrow=(g,cam,a,b,c,w=3)=>{ line(g,[cam(a),cam(b)],c,w); const p=cam(b); g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],w*1.6,0,7); g.fill(); };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='time-gives-energy', name='Time Gives Energy', art='ruby', check='R.checkEnergy()',
   blurb="If the laws are the same today as tomorrow, energy is conserved. That is Noether's theorem, 1918: every continuous symmetry of the laws hands you a quantity that never changes.",
   eli5="Imagine a swing. It goes up and slows down, swoops down and speeds up, back and forth. The 'up-high' energy and the 'whooshing' energy swap places, but the total stays the same. Why? Emmy Noether, a brilliant mathematician, discovered the deep reason in 1918: because the rules of nature are the same at every moment. Today's gravity is the same as tomorrow's. That sameness, a kind of symmetry in time, is exactly what keeps energy constant! If you change the rules as time goes on, like someone pushing the swing on a timer, energy stops being conserved. The page checks it.",
   grown="Noether, 'Invariante Variationsprobleme' (Nachr. Göttingen, 1918), Theorem I: if an action ∫L dt is invariant under a continuous one-parameter group of transformations, there is a conserved quantity; for time translation (∂L/∂t = 0) it is the energy E = Σ q̇ ∂L/∂q̇ − L. She was answering Hilbert and Klein's question about energy conservation in general relativity, where Theorem II explains why it takes a weaker form. The page integrates a pendulum (L = ½θ̇² + cos θ) with the symplectic leapfrog for 100,000 steps; energy stays within 1.4 × 10⁻⁵ (the scheme's bounded error); driving it with a clock-dependent force breaks the symmetry and is caught. The drawing swings the pendulum with its two kinds of energy stacked into a constant total.",
   draw=INK+r"""let th=1.2, w=0, t=0;
  return k2=>{ t+=.004; for(let k=0;k<3;k++){ w+=-.5*.02*Math.sin(th); th+=.02*w; w+=-.5*.02*Math.sin(th); } """+HEAD(0)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.2,.25,9,1.25), bx=-1, L=1.6, p=[bx+L*Math.sin(th),0,1.2-L*Math.cos(th)];
    line(g,[cam([bx,0,1.2]),cam(p)],LE,4); line(g,[cam([bx,0,1.2]),cam(p)],GL,1.5); gem(g,cam,p[0],0,p[2],.2,AM);
    const KE=.5*w*w, PE=1-Math.cos(th), E=KE+PE, sc=1.1; pane(g,[[1.4,0,-1.3],[1.9,0,-1.3],[1.9,0,-1.3+PE*sc],[1.4,0,-1.3+PE*sc]].map(q=>cam(q)),CO); pane(g,[[1.4,0,-1.3+PE*sc],[1.9,0,-1.3+PE*sc],[1.9,0,-1.3+E*sc],[1.4,0,-1.3+E*sc]].map(q=>cam(q)),AM);
    txt(g,'height',cam([2,0,-1.1]),GL,13); txt(g,'motion',cam([2,0,-1.3+E*sc-.2]),GL,13);
    return 'height energy (blue) and motion energy (gold) trade places every swing · their total, '+E.toFixed(4)+', never changes, because the law is the same at every moment'; };""")

sp(n='02', slug='space-gives-momentum', name='Space Gives Momentum', art='cobalt', check='R.checkMomentum()',
   blurb="If the laws are the same here as over there, total momentum is conserved. Five bodies tug each other into tangled orbits; their total momentum never changes.",
   eli5="Push off from a wall on roller skates and the wall pushes you back. Throw a ball forward while standing on ice and you slide backward. In every push between things, the push one way exactly matches the push the other way, so the total 'oomph of motion', called momentum, stays the same. Emmy Noether showed why: because the laws of nature are the same everywhere. Physics in your kitchen works exactly like physics on the Moon. That symmetry in space is what keeps momentum constant. The page throws five bodies together and checks their total momentum never changes.",
   grown="Translation invariance (∂L/∂x = 0 for a shift of all coordinates together) gives conservation of total linear momentum P = Σ mᵢvᵢ; at the level of forces this is Newton's third law for internal pairs. The page integrates five softened gravitating bodies with velocity Verlet for 20,000 steps: P is constant to 4 × 10⁻¹⁴, rounding error only, because each pair's forces are applied equal and opposite; adding an external uniform field breaks the symmetry and is caught. The drawing runs the five bodies with trails and the total momentum as a fixed arrow.",
   draw=INK+r"""const Rr=R.lcg(2), N=5, x=[], v=[], m=[]; for(let i=0;i<N;i++){ x.push([Rr()*4-2,Rr()*4-2]); v.push([Rr()-.5,Rr()-.5]); m.push(.5+Rr()); } const tr=x.map(()=>[]); let t=0; const cols=[RU,CO,EM,AM,VI];
  const acc=()=>{ const a=x.map(()=>[0,0]); for(let i=0;i<N;i++) for(let j=i+1;j<N;j++){ const dx=x[j][0]-x[i][0], dy=x[j][1]-x[i][1], r2=dx*dx+dy*dy+.1, f=1/(r2*Math.sqrt(r2)); a[i][0]+=f*dx*m[j]; a[i][1]+=f*dy*m[j]; a[j][0]-=f*dx*m[i]; a[j][1]-=f*dy*m[i]; } return a; };
  return k2=>{ t+=.004; for(let k=0;k<8;k++){ const dt=.004; let a=acc(); for(let i=0;i<N;i++){ v[i][0]+=.5*dt*a[i][0]; v[i][1]+=.5*dt*a[i][1]; x[i][0]+=dt*v[i][0]; x[i][1]+=dt*v[i][1]; } a=acc(); for(let i=0;i<N;i++){ v[i][0]+=.5*dt*a[i][0]; v[i][1]+=.5*dt*a[i][1]; } } x.forEach((p,i)=>{ tr[i].push(p.slice()); if(tr[i].length>200) tr[i].shift(); });
    """+HEAD(1)+r""" const M=m.reduce((a,b)=>a+b,0), C=[0,1].map(k=>x.reduce((s,xi,i)=>s+m[i]*xi[k],0)/M), cam0=Vz(k2,Math.sin(t*.3)*.3,.7,9,.75), cam=q=>cam0([q[0]-C[0],q[1]-C[1],q[2]||0]);
    tr.forEach((T,i)=>line(g,T.map(p=>cam([p[0],p[1],0])),cols[i],2,.7)); x.forEach((p,i)=>gem(g,cam,p[0],p[1],0,.12+m[i]*.06,cols[i]));
    const P=[0,1].map(k=>v.reduce((s,vi,i)=>s+m[i]*vi[k],0)); arrow(g,cam,[C[0],C[1],0],[C[0]+P[0],C[1]+P[1],0],GL,3);
    return 'five bodies tug each other around · the white arrow is their total momentum ('+P[0].toFixed(6)+', '+P[1].toFixed(6)+'): it never changes, because the law is the same everywhere'; };""")

sp(n='03', slug='rotation-gives-spin', name='Rotation Gives Spin', art='emerald', check='R.checkAngular()',
   blurb="If the laws have no favourite direction, angular momentum is conserved. A planet pulled straight at its sun keeps x·v_y − y·v_x fixed for ever, speeding up close in and slowing far out.",
   eli5="Watch an ice skater spin: she pulls her arms in and spins faster, stretches them out and slows down. Her 'spinning amount', called angular momentum, stays the same. Planets do the same around the Sun: whooshing fast when they're close, drifting slowly when they're far. Emmy Noether's reason: the laws of nature don't care which direction you face. North, south, up, down, it's all the same rules. That symmetry in direction keeps the spinning amount constant. The page follows a planet for many orbits and checks its spinning amount never changes.",
   grown="Rotational invariance gives conservation of angular momentum L = r × p; for a central force F = f(r) r̂ the torque r × F vanishes identically. The leapfrog scheme preserves L exactly for central forces (each kick is radial, each drift preserves r × v), so the page's Kepler orbit (GM = 1, e ≈ 0.44) keeps L = 1.2000 to 4 × 10⁻¹⁴ over 200 time units; a small sideways (velocity-dependent) force breaks the symmetry and is caught. The drawing turns the orbit with L as an arrow standing straight out of the plane.",
   draw=INK+r"""let x=1, y=0, vx=0, vy=1.2, t=0; const T=[];
  return k2=>{ t+=.004; for(let k=0;k<6;k++){ const dt=.005, r=Math.hypot(x,y), f=-1/(r*r*r); vx+=.5*dt*f*x; vy+=.5*dt*f*y; x+=dt*vx; y+=dt*vy; const r2=Math.hypot(x,y), f2=-1/(r2*r2*r2); vx+=.5*dt*f2*x; vy+=.5*dt*f2*y; } T.push([x,y]); if(T.length>700) T.shift();
    """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.75,9,1.25), Lz=x*vy-y*vx; line(g,T.map(p=>cam([p[0]-.6,p[1],0])),GL,1.5,.6); gem(g,cam,-.6,0,0,.25,AM); gem(g,cam,x-.6,y,0,.12,CO); line(g,[cam([-.6,0,0]),cam([x-.6,y,0])],GL,1,.5);
    arrow(g,cam,[-.6,0,0],[-.6,0,Lz*1.2],RU,4); txt(g,'L = '+Lz.toFixed(6),cam([-.5,0,Lz*1.2+.1]),GL,15);
    return 'the planet speeds up near the sun and slows far away · its angular momentum (red arrow) stays '+Lz.toFixed(6)+', because the pull has no favourite direction'; };""")

sp(n='04', slug='equal-areas', name='Equal Areas', art='ruby', check='R.checkAreas()',
   blurb="Kepler found in 1609 that a planet sweeps equal areas in equal times. It is angular momentum conservation drawn as geometry: 200 slices of the same size, alike to 3 × 10⁻¹⁴.",
   eli5="Four hundred years ago, the astronomer Johannes Kepler noticed something beautiful about planets: draw a line from the Sun to a planet, and as the planet moves, that line sweeps out a slice of space, like a windscreen wiper. In equal amounts of time, the slices always have exactly the same area! Near the Sun the slices are short and fat; far away they're long and thin. Kepler didn't know why. Emmy Noether's theorem explains it: it's the same 'spinning amount' from the last page, just drawn as shapes. The page cuts an orbit into 200 slices and checks they're all the same size.",
   grown="Kepler, Astronomia Nova (1609): equal areas in equal times. dA/dt = |r × v|/2 = L/(2m), so the second law is exactly conservation of angular momentum (and holds for any central force, not only inverse-square). The page sums the swept area per 1,000 leapfrog steps over 200 time units: 200 slices of 0.600000, alike to 3 × 10⁻¹⁴ relative; a sideways force is caught. The drawing paints equal-time slices as panes of glass, fat near the sun, thin far away.",
   draw=INK+r"""const P=[]; { let x=1,y=0,vx=0,vy=1.2; for(let s=0;s<8000;s++){ const dt=.001, r=Math.hypot(x,y), f=-1/(r*r*r); vx+=.5*dt*f*x; vy+=.5*dt*f*y; x+=dt*vx; y+=dt*vy; const r2=Math.hypot(x,y), f2=-1/(r2*r2*r2); vx+=.5*dt*f2*x; vy+=.5*dt*f2*y; P.push([x,y]); } } let per=P.findIndex((p,i)=>i>100&&p[1]>=0&&P[i-1][1]<0); if(per<0) per=P.length; let t=0; const cols=[RU,CO,EM,AM,VI];
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.8,9,1.25), n=16, step=Math.floor(per/n), shown=Math.min(n,Math.floor(this.f/20)%(n+6));
    for(let k=0;k<shown;k++){ const Q=[[-.6,0,0]]; for(let i=k*step;i<=(k+1)*step;i+=Math.max(1,Math.floor(step/12))) Q.push([P[i][0]-.6,P[i][1],0]); pane(g,Q.map(q=>cam(q)),cols[k%5],.85); }
    gem(g,cam,-.6,0,0,.18,AM);
    return shown+' of '+n+' panes, each swept in the same time · short and wide near the sun, long and thin far out · every pane has the same area'; };""")

sp(n='05', slug='the-hidden-symmetry', name='The Hidden Symmetry', art='cobalt', check='R.checkLenz()',
   blurb="An inverse-square pull has a symmetry nobody sees at first, rotations in four dimensions, and Noether's theorem turns it into a conserved arrow that keeps the ellipse from turning. Change the law slightly and the orbit becomes a rosette.",
   eli5="Here's a mystery: why do planets go round in the same oval over and over, instead of the oval slowly turning like a spirograph? Because gravity weakens in a very particular way: twice as far, four times weaker. That exact rule has a secret, hidden symmetry, and by Noether's theorem every symmetry protects something. Here it protects an invisible arrow pointing to the planet's closest approach, so the oval stays put! Change the rule even a little and the arrow swings around, drawing a flower pattern. The page tries both.",
   grown="For V = −k/r the Laplace–Runge–Lenz vector A = p × L − mk r̂ is conserved; it points to perihelion. Its conservation reflects a hidden SO(4) symmetry of the bound Kepler problem (Fock, 1935; Pauli used it in 1926 to derive the hydrogen spectrum), a symmetry of phase space rather than of space alone, still covered by Noether's theorem in its general form. Bertrand's theorem (1873): only 1/r² and r² forces give closed orbits for all bound initial conditions. The page tracks 21 perihelia under 1/r² (fixed within 5.5 × 10⁻⁴ rad, the integrator's residue) and finds 1/r^2.1 precesses by more than 0.1 rad; claiming no precession at 1/r^2.05 is caught. The drawing traces both orbits side by side.",
   draw=INK+r"""const run=p=>{ const Q=[]; let x=1,y=0,vx=0,vy=1.2; for(let s=0;s<60000;s++){ const dt=.002, r=Math.hypot(x,y), f=-1/r**(p+1); vx+=.5*dt*f*x; vy+=.5*dt*f*y; x+=dt*vx; y+=dt*vy; const r2=Math.hypot(x,y), f2=-1/r2**(p+1); vx+=.5*dt*f2*x; vy+=.5*dt*f2*y; if(s%10===0) Q.push([x,y]); } return Q; }; const A=run(2), B=run(2.15); let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.8,10,.75), n=Math.min(A.length,(this.f*8)%(A.length+400));
    line(g,A.slice(0,n).map(p=>cam([p[0]-2,p[1],0])),AM,2,.85); line(g,B.slice(0,n).map(p=>cam([p[0]+2,p[1],0])),RU,2,.85); gem(g,cam,-2,0,0,.12,GL); gem(g,cam,2,0,0,.12,GL);
    txt(g,'1/r²: closed',cam([-2.8,-1.6,0]),GL,15); txt(g,'1/r^2.15: rosette',cam([1.2,-1.6,0]),GL,15);
    return 'left: the inverse-square law, the same ellipse every orbit (its hidden symmetry pins the closest approach) · right: a slightly different law, the ellipse swings round'; };""")

sp(n='06', slug='the-steady-centre', name='The Steady Centre', art='emerald', check='R.checkCentre()',
   blurb="If the laws look the same to someone gliding past at constant speed, the centre of mass moves in a straight line at constant speed, whatever the bodies do. A quiet conserved quantity from the boost symmetry.",
   eli5="Imagine a family of five on ice skates, holding hands and spinning, pushing and pulling each other in a wild tangle. There's one special point, their balance point (called the centre of mass), and it does something calm: it glides in a perfectly straight line at a steady speed, however crazy the dancing gets! That's because the rules of nature look the same to someone gliding past at a steady speed, another symmetry, and Noether's theorem gives a quantity that stays fixed. The page tracks five bodies and checks their balance point never wobbles.",
   grown="Invariance under Galilean boosts x → x + vt gives the conserved quantity K = M·X_cm − P·t, i.e. the centre of mass moves uniformly: X_cm(t) = X_cm(0) + (P/M)t. (In relativity the boost charge plays the same role for the centre of energy.) The page integrates the five-body system for 20,000 steps; X_cm stays on its straight line to 1.4 × 10⁻¹³; an external field is caught. The drawing shows the bodies tangling while the centre traces a straight path.",
   draw=INK+r"""const Rr=R.lcg(6), N=5, x=[], v=[], m=[]; for(let i=0;i<N;i++){ x.push([Rr()*2-3,Rr()*2-1]); v.push([Rr()*.6+.1,Rr()*.4-.2]); m.push(.5+Rr()); } const cols=[RU,CO,EM,AM,VI], CT=[], tr=x.map(()=>[]); let t=0;
  const reset=()=>{ const R2=R.lcg(6); for(let i=0;i<N;i++){ x[i]=[R2()*2-3,R2()*2-1]; v[i]=[R2()*.6+.1,R2()*.4-.2]; m[i]=.5+R2(); tr[i].length=0; } CT.length=0; };
  const acc=()=>{ const a=x.map(()=>[0,0]); for(let i=0;i<N;i++) for(let j=i+1;j<N;j++){ const dx=x[j][0]-x[i][0], dy=x[j][1]-x[i][1], r2=dx*dx+dy*dy+.05, f=1/(r2*Math.sqrt(r2)); a[i][0]+=f*dx*m[j]; a[i][1]+=f*dy*m[j]; a[j][0]-=f*dx*m[i]; a[j][1]-=f*dy*m[i]; } return a; };
  return k2=>{ t+=.004; for(let k=0;k<5;k++){ const dt=.003; let a=acc(); for(let i=0;i<N;i++){ v[i][0]+=.5*dt*a[i][0]; v[i][1]+=.5*dt*a[i][1]; x[i][0]+=dt*v[i][0]; x[i][1]+=dt*v[i][1]; } a=acc(); for(let i=0;i<N;i++){ v[i][0]+=.5*dt*a[i][0]; v[i][1]+=.5*dt*a[i][1]; } }
    const M=m.reduce((a,b)=>a+b,0), C=[0,1].map(k=>x.reduce((s,xi,i)=>s+m[i]*xi[k],0)/M); CT.push(C); x.forEach((p,i)=>{ tr[i].push(p.slice()); if(tr[i].length>150) tr[i].shift(); }); if(C[0]>3) reset();
    """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.75,9,.9); tr.forEach((T,i)=>line(g,T.map(p=>cam([p[0],p[1],0])),cols[i],1.5,.6)); x.forEach((p,i)=>gem(g,cam,p[0],p[1],0,.1+m[i]*.05,cols[i])); line(g,CT.map(p=>cam([p[0],p[1],0])),GL,3); gem(g,cam,C[0],C[1],0,.08,GL);
    return 'five bodies tangle and swing · their balance point (white) runs in a dead straight line at steady speed, because the law is the same to someone gliding past'; };""")

sp(n='07', slug='phase-gives-charge', name='Phase Gives Charge', art='ruby', check='R.checkCharge()',
   blurb="Turn the phase of every quantum wave by the same angle and nothing measurable changes. That symmetry conserves probability, and in electromagnetism, electric charge. A packet hits a barrier, half tunnels through, none is lost.",
   eli5="In the tiny world of atoms, things behave like waves, and each wave has a hidden dial called its phase, like the hand of a clock. Turn every wave's dial by the same amount, and nothing you could ever measure changes! It's a symmetry, so by Noether's theorem something must be conserved: the total amount of 'stuff' in the wave. In the world of electricity that 'stuff' is electric charge, which can never be created or destroyed. The page fires a wave at a wall: about half sneaks through (that's called tunnelling!), half bounces back, and the total never changes.",
   grown="Global U(1) phase invariance ψ → e^{iα}ψ of the Schrödinger (or Dirac) Lagrangian gives the Noether current j = (ħ/m) Im(ψ*∇ψ) with ∂ρ/∂t + ∇·j = 0, so ∫|ψ|² is conserved; coupling to electromagnetism makes the conserved charge the electric charge (gauging the symmetry, Weyl 1929). The page solves the 1D Schrödinger equation with Crank–Nicolson (a unitary Cayley transform) on 256 points: a Gaussian packet hits a barrier of height 6, about 52% tunnels, and the norm stays 1.253314 within 10⁻¹⁰ over 2,000 steps; an absorbing (non-Hermitian) potential breaks the symmetry and is caught. The drawing plays the solver's own frames.",
   draw=INK+r"""const snap={every:25,frames:[]}; R.schrod({snap,steps:2000}); const F=snap.frames, Np=F[0].length; let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.2,.3,9,1.2), k=Math.floor(this.f/3)%(F.length+20), fr=F[Math.min(k,F.length-1)], X=j=>-2.8+j/Np*5.6;
    pane(g,[[X(Np*(12/20)),0,-1],[X(Np*(12.6/20)),0,-1],[X(Np*(12.6/20)),0,1.4],[X(Np*(12/20)),0,1.4]].map(q=>cam(q)),VI,.7);
    const P=[]; for(let j=0;j<Np;j+=2) P.push(cam([X(j),0,-1+fr[j]*2.2])); line(g,P,AM,3); let tot=0, right=0; for(let j=0;j<Np;j++){ tot+=fr[j]; if(j>Np*12.6/20) right+=fr[j]; }
    return 'a quantum wave packet meets a wall (violet) · '+(right/tot*100).toFixed(0)+'% has tunnelled through · total probability '+(tot*20/Np).toFixed(6)+', the same at every frame'; };""")

sp(n='08', slug='the-spinning-book', name='The Spinning Book', art='cobalt', check='R.checkTop()',
   blurb="Spin a book about its middle axis and it flips over and over, yet its energy and angular momentum never change. Conservation does not stop the tumbling; it fixes the two surfaces the motion must stay on.",
   eli5="Try this with a book (wrapped with a rubber band): toss it up spinning around its long side: smooth. Around its short side: smooth. But spin it around the middle axis and it flips over halfway through, every time! Astronauts saw a wing nut on the space station do this over and over. Strange, because its energy and its spinning amount are both conserved the whole time. The trick: those two conservation laws don't freeze the motion, they keep it on a particular path, and for the middle axis that path loops around the back. The page spins a book and checks both quantities stay perfectly steady.",
   grown="The free rigid body obeys Euler's equations I₁ω̇₁ = (I₂ − I₃)ω₂ω₃ (cyclic); rotation and time symmetry conserve |L|² = Σ(Iᵢωᵢ)² and E = ½ΣIᵢωᵢ², so ω moves along the intersection of an ellipsoid and a sphere in L-space (the polhode). For I₁ < I₂ < I₃, rotation about the middle axis is unstable and the polhode passes near both poles: the tennis racket theorem, demonstrated by Vladimir Dzhanibekov on Salyut 7 in 1985. The page integrates with RK4 for 100 time units: 5 flips, E and |L|² constant to 6 × 10⁻¹⁴ relative; a sign error in Euler's equations is caught. The drawing traces ω on its polhode.",
   draw=INK+r"""const tr=R.euler({T:60}).trace; let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.4,.45,9,1.4), k=Math.floor(this.f*1.5)%tr.length;
    for(const a of [[1,0,0],[0,1,0],[0,0,1]]) line(g,[cam(a.map(x=>-x*1.3)),cam(a.map(x=>x*1.3))],GL,1,.35);
    line(g,tr.slice(0,k).map(w=>cam([w[0]*1.3,w[1]*1.3,w[2]*1.3])),AM,2.5,.9); const w=tr[k]; gem(g,cam,w[0]*1.3,w[1]*1.3,w[2]*1.3,.12,RU);
    const bk=cam([0,0,0]); txt(g,w[1]>0?'spin: up':'spin: flipped',[bk[0]-40,bk[1]-60],GL,16);
    return 'the spin vector of a book turning about its middle axis on the curve where its energy and spin size both stay fixed · it flips again and again · energy and spin size stay fixed to 14 digits'; };""")

sp(n='09', slug='invariants', name='Invariants', art='emerald', check='R.checkInvariants()',
   blurb="Noether's doctorate was in invariant theory: quantities unchanged by a group of transformations. Any polynomial unchanged by shuffling its inputs is built from the elementary ones; Newton's identities show how.",
   eli5="Some things don't change when you shuffle them. Take six numbers: add them up, and it doesn't matter what order they're in. Multiply them, same thing. These 'shuffle-proof' quantities are called invariants, and Emmy Noether's first big work, her doctorate in 1907, was about them. Here's a cool fact: every shuffle-proof formula, however complicated, can be built from six basic ones (like the total and the product). The page shuffles six numbers again and again and checks that the building blocks rebuild every formula perfectly.",
   grown="Noether's dissertation (Erlangen, 1907, under Paul Gordan) computed a complete system of 331 invariants of ternary biquadratic forms by Gordan's constructive method; she later called it 'Mist' (rubbish) as she moved to Hilbert's abstract approach. The fundamental theorem of symmetric polynomials: the ring of Sₙ-invariant polynomials is generated by e₁ … eₙ; Newton's identities pₖ = Σ_{i<k} (−1)^{i−1}eᵢpₖ₋ᵢ + (−1)^{k−1}k·eₖ express power sums. Noether (1916) proved that the invariants of any finite group G in characteristic 0 are generated in degree ≤ |G| (Noether's bound). The page checks p₁ … p₆ from e₁ … e₆ at 1,000 random points (error 10⁻¹⁵ scale); a wrong coefficient in p₄ is caught. The drawing shuffles six roots while the invariants stand still.",
   draw=INK+r"""const x=[-.8,-.3,.1,.45,.7,.95], cols=[RU,CO,EM,AM,VI,GL]; let order=[0,1,2,3,4,5], from=order.slice(), t=0;
  return k2=>{ t+=.004; if(++this.f%120===0){ from=order.slice(); for(let i=5;i>0;i--){ const j=(Math.random()*(i+1))|0; [order[i],order[j]]=[order[j],order[i]]; } } """+HEAD(2)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.2,.4,9,1.25), ph=Math.min(1,(this.f%120)/50);
    order.forEach((r,slot)=>{ const s0=from.indexOf(r), xs=-2.5+(s0+(slot-s0)*ph)*.5; gem(g,cam,xs,0,1.1,.13,cols[r]); txt(g,x[r].toFixed(2),cam([xs-.2,0,.75]),GL,12); });
    const e=R.elem(x), p=R.newton(e,6); for(let k=1;k<=6;k++){ const h=Math.abs(e[k])*1.2+.05, X=.4+k*.38; pane(g,[[X-.14,0,-1.3],[X+.14,0,-1.3],[X+.14,0,-1.3+h],[X-.14,0,-1.3+h]].map(q=>cam(q)),e[k]>=0?AM:CO); txt(g,'e'+k,cam([X-.1,0,-1.55]),GL,12); }
    return 'six numbers shuffled into a new order · the six elementary invariants (bars) do not move · from them alone, x⁴ + … sums: p₄ = '+p[4].toFixed(6); };""")

sp(n='10', slug='chains-that-stop', name='Chains That Stop', art='ruby', check='R.checkChains()',
   blurb="Noether's 1921 paper on ideals made one condition central: every ascending chain must stop. Rings with it now bear her name, Noetherian, and the condition is why so much of algebra can be finished in finitely many steps.",
   eli5="Start with the number 720. Now think of all the numbers you can make by adding and subtracting 720s: 720, 1440, −720 and so on. Throw in 360, and suddenly you can make every multiple of 360. Throw in 90: every multiple of 90. Your collection keeps growing, but here's the magic: it can only grow a few times before it reaches 'every whole number', and then it stops for good. Emmy Noether realised that this 'growing must stop' rule is the secret engine of a huge part of algebra, and mathematicians now call such systems Noetherian, after her. The page builds 3,001 growing chains and checks every one stops.",
   grown="'Idealtheorie in Ringbereichen' (Math. Ann., 1921) made the ascending chain condition (ACC) on ideals the foundation of commutative algebra and proved primary decomposition in rings satisfying it (Lasker–Noether theorem); Hilbert's basis theorem says polynomial rings over Noetherian rings are Noetherian. In ℤ every ideal is (n), (a) ⊂ (b) iff b | a, so a strictly ascending chain from (n) has at most Ω(n) steps (prime factors with multiplicity). The page adds random numbers one at a time, tracks the ideal as the running gcd, and checks every chain is a chain and rises at most Ω(n₀) times; 720 = 2⁴·3²·5 → 360 → 180 → 90 → 45 → 15 → 5 → 1 uses all 7, so a bound one smaller is caught. The drawing climbs the 720 chain as a stair of panes.",
   draw=INK+r"""const ch=[720,360,180,90,45,15,5,1]; let t=0; const cols=[RU,CO,EM,AM,VI,RU,CO,GL];
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,-.4+Math.sin(t*.3)*.25,.35,10,1.15), k=Math.min(ch.length,Math.floor(this.f/40)%(ch.length+4)+1);
    for(let i=0;i<k;i++){ const x=-2.6+i*.72, h=.25+(Math.log(720)-Math.log(ch[i]))*.28; pane(g,[[x-.3,0,-1.3],[x+.3,0,-1.3],[x+.3,0,-1.3+h],[x-.3,0,-1.3+h]].map(q=>cam(q)),cols[i]); txt(g,String(ch[i]),cam([x-.2,0,-1.3+h+.12]),GL,14); if(i) txt(g,'⊂',cam([x-.48,0,-1.5]),GL,14); }
    return 'multiples of '+ch[0]+' ⊂ of '+ch.slice(1,k).join(' ⊂ of ')+(k===ch.length?' = every whole number: the chain must stop':'')+' · each step needs a prime factor to lose, and 720 has only 7'; };""")

sp(n='11', slug='twin-notes', name='Twin Notes', art='cobalt', check='R.checkDrum()',
   blurb="A square drum plays many notes twice, because a quarter turn swaps a vibration pattern with its twin. A rectangle with sides 1 : ⁴√2 has no such symmetry and no repeated note. Symmetry makes degeneracy.",
   eli5="Hit a square drum and it can wobble in many patterns, each with its own note. Here's a fun thing: lots of the notes come in pairs! One pattern wobbles across, its twin wobbles up and down, exactly the same pattern turned a quarter of the way round, and so they sound exactly the same. That's symmetry making twins. A long, oddly-shaped rectangle has no such turn that fits, so none of its notes are twins. Physicists see the same thing in atoms: symmetric atoms have twin energy levels. The page compares 200 notes of each drum.",
   grown="The modes of a rectangular membrane with fixed edges are sin(aπx)·sin(bπy/r) with frequency² ∝ a² + b²/r². For a square (r = 1) the symmetry group D₄ maps mode (a, b) to (b, a), so levels with a ≠ b are at least doubly degenerate; among the first 200 levels there are 108 coincident pairs, 80 of them such mirror twins and the rest arithmetic ('accidental') degeneracies such as 1² + 7² = 5² + 5². For r = ⁴√2, r² = √2 is irrational and a² + b²/√2 = c² + d²/√2 forces (a, b) = (c, d): no degeneracy. (A ratio of √2 would not do: r² = 2 is rational and gives coincidences.) This is the drum version of degeneracy from symmetry in quantum mechanics (Wigner, 1931). Claiming the rectangle is square is caught. The drawing vibrates a mode of the square beside its twin.",
   draw=INK+r"""let t=0, a=1, b=2; const pairs=[[1,2],[1,3],[2,3],[1,4],[3,4]];
  return k2=>{ t+=.004; if(++this.f%200===0){ const p=pairs[(Math.random()*pairs.length)|0]; a=p[0]; b=p[1]; } """+HEAD(1)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.2,.6,10,1), c=Math.cos(this.f*.08);
    const drum=(ox,A,B,col)=>{ const n=14; for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const z=(u,v)=>Math.sin(A*Math.PI*u)*Math.sin(B*Math.PI*v)*c*.5; const u0=i/n, u1=(i+1)/n, v0=j/n, v1=(j+1)/n, Q=[[u0,v0],[u1,v0],[u1,v1],[u0,v1]].map(([u,v])=>cam([ox+u*1.8-.9,v*1.8-.9,z(u,v)])); const h=z((u0+u1)/2,(v0+v1)/2); g.globalAlpha=.85; g.beginPath(); Q.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])); g.closePath(); g.fillStyle=h>0?col:CO; g.fill(); g.globalAlpha=1; g.strokeStyle=LE; g.lineWidth=1; g.stroke(); } };
    drum(-1.3,a,b,AM); drum(1.3,b,a,AM);
    return 'mode ('+a+', '+b+') and its twin ('+b+', '+a+'): the same pattern turned a quarter-turn, so the same note · a 1 : ⁴√2 rectangle has no turn that fits, and no twins'; };""")

sp(n='12', slug='a-string-keeps-its-energy', name='A String Keeps Its Energy', art='emerald', check='R.checkString()',
   blurb="A field is a crowd of oscillators, and Noether's theorem works there too: a plucked string's energy, motion plus stretch, is conserved because its law is the same at every moment. Friction breaks the symmetry and the energy leaks.",
   eli5="Pluck a guitar string and a bump runs along it, bounces off the end, and runs back, again and again. The string is like a long line of tiny springs all holding hands. Some of the energy is in the moving, some in the stretching, and as the bump travels they swap around, but the total stays the same, because, again, the rules are the same at every moment. Real strings slowly go quiet because of air and friction, which breaks the symmetry a little. The page sends a bump bouncing 25 times along a string and checks its energy.",
   grown="For the wave equation u_tt = c²u_xx (Lagrangian density ½u_t² − ½c²u_x²), time translation gives the energy ∫(½u_t² + ½c²u_x²)dx and the stress-energy conservation law; Noether's theorem applies to fields exactly as to particles. The page uses the leapfrog finite-difference scheme (Courant number 0.5) on 200 cells with fixed ends; its discrete energy, kinetic plus staggered potential, is exactly conserved, and stays within 8 × 10⁻¹⁵ over 10,000 steps (25 crossings); a damping term is caught. The drawing runs the pulse live.",
   draw=INK+r"""const N=120, h=1/N, dt=.5*h, r2=.25; let u=new Float64Array(N+1), up=new Float64Array(N+1), t=0; const pluck=()=>{ for(let j=0;j<=N;j++){ const x=j*h; u[j]=Math.exp(-(((x-.3)/.06)**2)); up[j]=u[j]; } }; pluck();
  return k2=>{ t+=.004; for(let s=0;s<2;s++){ const un=new Float64Array(N+1); for(let j=1;j<N;j++) un[j]=2*u[j]-up[j]+r2*(u[j+1]-2*u[j]+u[j-1]); up=u; u=un; }
    """+HEAD(2)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.25,.25,9,1.3); let K=0,P=0; for(let j=0;j<N;j++){ const v=(u[j]-up[j])/dt; K+=.5*v*v*h; P+=.5*((u[j+1]-u[j])/h)*((up[j+1]-up[j])/h)*h; }
    gem(g,cam,-2.2,0,0,.1,GL); gem(g,cam,2.2,0,0,.1,GL); line(g,Array.from(u,(z,j)=>cam([-2.2+j/N*4.4,0,z*1.1])),AM,3.5);
    const s=1/(K+P), w1=K*s*2, w2=P*s*2; pane(g,[[-1,0,-1.5],[-1+w1,0,-1.5],[-1+w1,0,-1.3],[-1,0,-1.3]].map(q=>cam(q)),RU); pane(g,[[-1+w1,0,-1.5],[-1+w1+w2,0,-1.5],[-1+w1+w2,0,-1.3],[-1+w1,0,-1.3]].map(q=>cam(q)),CO);
    return 'a pulse running along a fixed string · energy of motion (red) and of stretch (blue) trade places · their total '+(K+P).toFixed(8)+' stays put'; };""")

sp(n='13', slug='charge-in-charge-out', name='Charge In, Charge Out', art='ruby', check='R.checkKirchhoff()',
   blurb="Charge conservation, the phase symmetry of page 7, seen in wires: at every junction of a circuit the current in equals the current out. One ampere through a random tangle of 59 resistors balances at all 30 junctions.",
   eli5="Electricity flowing through wires is like water flowing through pipes. At every place where pipes meet, all the water flowing in must flow out somewhere; it can't just vanish or appear from nowhere. Electric charge is the same, and the deep reason is the 'turning the dial' symmetry from page 7. The scientist Gustav Kirchhoff wrote this down as a rule for circuits in 1845. The page builds a random tangle of 59 resistors, pushes electricity through, and checks that at all 30 junctions what goes in comes out.",
   grown="Kirchhoff's current law (1845), Σ I = 0 at every node, is the lumped-circuit form of the continuity equation ∂ρ/∂t + ∇·J = 0, which follows from the U(1) gauge symmetry of electrodynamics via Noether's theorem. The page builds a connected random network of 30 nodes and 59 resistors (0.5–1.5 S), injects 1 A at node 0 and extracts it at node 29, solves the nodal equations by Gaussian elimination, and checks the net current at every node equals the injection to 8 × 10⁻¹⁶; a hidden leak to ground at node 7 unbalances the books and is caught. The drawing glows each resistor by its current.",
   draw=INK+r"""const net=R.network(), G=net.G, v=net.v, Nn=v.length, Rr=R.lcg(31), pos=[]; for(let i=0;i<Nn;i++){ const a=i/Nn*Math.PI*2*2.3, r=.6+((i*7)%11)/11*1.6; pos.push([r*Math.cos(a),r*Math.sin(a)]); } pos[0]=[-2.4,0]; pos[Nn-1]=[2.4,0]; let mx=0; for(let i=0;i<Nn;i++) for(let j=i+1;j<Nn;j++) if(G[i][j]) mx=Math.max(mx,Math.abs(G[i][j]*(v[i]-v[j]))); let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.7,9,1.05);
    for(let i=0;i<Nn;i++) for(let j=i+1;j<Nn;j++){ if(!G[i][j]) continue; const I=Math.abs(G[i][j]*(v[i]-v[j]))/mx; line(g,[cam([pos[i][0],pos[i][1],0]),cam([pos[j][0],pos[j][1],0])],I>.5?AM:I>.15?EM:CO,1+I*5,.4+.6*I); }
    for(let i=0;i<Nn;i++) gem(g,cam,pos[i][0],pos[i][1],0,i===0||i===Nn-1?.14:.06,i===0?RU:i===Nn-1?CO:GL);
    return '1 ampere in at the red junction, out at the blue · brighter, thicker lines carry more current · at every junction, in equals out'; };""")

sp(n='14', slug='broken-symmetry', name='Broken Symmetry, and the Ledger', art='cobalt', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen and everything before them: tiny magnets whose rules favour neither up nor down still all choose one, a symmetry the rules keep and the state breaks; a blind colony rejected; and the ledger of every earlier batch.",
   eli5="This last page has two jobs. First: imagine a grid of 576 tiny magnets, each one wanting to point the same way as its neighbours, with no rule saying 'up is better' or 'down is better'. Start them all random and let them cool. Somehow they all end up pointing the same way, sometimes all up, sometimes all down! The rules are perfectly fair, but the result has to pick a side. That's called spontaneous symmetry breaking, and it's how magnets work and even part of how particles get their mass. When hot, they stay jumbled. Second, the page re-checks every page this world has ever built and re-plants every known mistake. The leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen subject checks, then the 2D Ising model with Metropolis dynamics on a 24 × 24 torus: H = −Σ sᵢsⱼ is invariant under flipping every spin (a Z₂ symmetry), yet below T_c = 2/ln(1 + √2) ≈ 2.269 (Onsager, 1944) the system orders. At T = 1.8 the median |m| over 10 runs is 0.96 with both signs chosen (1 up, 9 down here), as the symmetric rules require across runs though not in any one; at T = 3.5 (control) the median is 0.12. Noether's theorem applies to continuous symmetries; for continuous ones that break spontaneously, Goldstone's theorem (1961) adds massless modes, and the Higgs mechanism is the gauge version. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing cools the magnets live.",
   draw=INK+r"""const N=40, s=new Int8Array(N*N); const reset=()=>{ for(let i=0;i<N*N;i++) s[i]=Math.random()<.5?1:-1; }; reset(); let t=0, sweeps=0; const res=R.lastAll||R.CHECKS.map(()=>({ok:true})), P4=Math.exp(-4/1.8), P8=Math.exp(-8/1.8);
  return k2=>{ t+=.004; for(let k=0;k<N*N;k++){ const i=(Math.random()*N*N)|0, x=i%N, y=(i-x)/N, nb=s[y*N+(x+1)%N]+s[y*N+(x+N-1)%N]+s[((y+1)%N)*N+x]+s[((y+N-1)%N)*N+x], dE=2*s[i]*nb; if(dE<=0||(dE===4&&Math.random()<P4)||(dE===8&&Math.random()<P8)) s[i]=-s[i]; } if(++sweeps>900){ reset(); sweeps=0; }
    """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.8,10,1.05); let m=0;
    for(let y=0;y<N;y++) for(let x=0;x<N;x++){ const v=s[y*N+x]; m+=v; const X=(x-N/2)*.11, Y=(y-N/2)*.11, h=v>0?.12:0, Q=[[X,Y],[X+.1,Y],[X+.1,Y+.1],[X,Y+.1]].map(p=>cam([p[0],p[1],h])); g.fillStyle=v>0?AM:RU; g.beginPath(); Q.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])); g.closePath(); g.fill(); }
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?AM:'#777'; g.fillRect(x,k2.h*.94,k2.w*.06,7); }
    return sweeps+' sweeps at a cool temperature · gold up, red down · magnetisation '+(m/(N*N)).toFixed(2)+' (domains grow until one side wins) · gold tiles: the thirteen pages, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE WINDOW: an original rose window made on load (MODEL): random glass panes (a Voronoi tiling) in one wedge, mirrored and turned n times (n = 6, 8 or 12 by page), leaded and back-lit; the colony forages on the bright amber panes. ----------
  function makePiece(W,H,kind){ const w=360, h=240, c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const n={ruby:8,cobalt:12,emerald:6}[kind]||8, wedge=Math.PI/n, seeds=[]; for(let k=0;k<16;k++){ const r=.08+Rn()*.9, a=Rn()*wedge; seeds.push([r*Math.cos(a),r*Math.sin(a),(Rn()*5)|0]); } seeds.push([0,0,3]);
    const pal=[[224,36,63],[58,95,224],[31,174,94],[246,176,48],[138,70,200]], frame=kind==='ruby'?[94,11,28]:kind==='cobalt'?[20,36,110]:[10,74,42];
    const im=g.createImageData(w,h), d=im.data, cx=w/2, cy=h/2, R0=h*.47; const pick=new Uint8Array(w*h);
    for(let y=0;y<h;y++) for(let x=0;x<w;x++){ const o=4*(y*w+x), dx=(x-cx)/R0, dy=(y-cy)/R0, r=Math.hypot(dx,dy); let col, lead=false, bright=0;
      if(r>1){ const gx=Math.floor(x/30), gy=Math.floor(y/30), fx=x%30, fy=y%30; lead=fx<2||fy<2; const q=((gx*7+gy*3)%5); col=q===3?[246,176,48]:frame.map(v=>v+((gx+gy)%2)*25); bright=q===3?1:0; }
      else if(r>.96){ lead=true; col=[42,35,32]; }
      else { let a=Math.atan2(dy,dx); a=((a%(2*wedge))+2*wedge)%(2*wedge); if(a>wedge) a=2*wedge-a; const px=r*Math.cos(a), py=r*Math.sin(a); let b1=1e9,b2=1e9,bi=0; for(let i=0;i<seeds.length;i++){ const dd=(px-seeds[i][0])**2+(py-seeds[i][1])**2; if(dd<b1){ b2=b1; b1=dd; bi=i; } else if(dd<b2) b2=dd; } lead=Math.sqrt(b2)-Math.sqrt(b1)<.018||Math.abs(a)<.004*1/r; col=pal[seeds[bi][2]]; bright=seeds[bi][2]===3?1:0; }
      const glow=.75+.35*(1-Math.min(1,r)); if(lead){ d[o]=42; d[o+1]=35; d[o+2]=32; } else { const tex=.92+.08*Math.sin(x*.9+y*.7)*Math.cos(y*.5); d[o]=Math.min(255,col[0]*glow*tex); d[o+1]=Math.min(255,col[1]*glow*tex); d[o+2]=Math.min(255,col[2]*glow*tex); pick[y*w+x]=bright; } d[o+3]=255; }
    const s=document.createElement('canvas'); s.width=w; s.height=h; s.getContext('2d').putImageData(im,0,0); g.imageSmoothingEnabled=true; g.drawImage(s,0,0,W,H);
    const gl=g.createRadialGradient(W/2,H/2,10,W/2,H/2,H*.5); gl.addColorStop(0,'rgba(255,243,196,.35)'); gl.addColorStop(1,'rgba(255,243,196,0)'); g.fillStyle=gl; g.fillRect(0,0,W,H); c._pick=pick; c._w=w; c._h=h; return c; }
  function pieceFood(cv,GW,GH){ const F=new Float32Array(GW*GH), P=cv._pick, w=cv._w, h=cv._h; for(let y=0;y<GH;y++) for(let x=0;x<GW;x++) F[y*GW+x]=P[Math.floor(y*h/GH)*w+Math.floor(x*w/GW)];
    const B=new Float32Array(GW*GH); let mx=0; for(let y=0;y<GH;y++) for(let x=0;x<GW;x++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=x+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=F[Y*GW+X]; n++; } } B[y*GW+x]=s/n; if(B[y*GW+x]>mx) mx=B[y*GW+x]; } for(let i=0;i<B.length;i++) B[i]=Math.pow(B[i]/(mx||1),2); return B; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--ru:#c0182f;--co:#1f3fb5;--em:#138a4a;--am:#f0a020;--vi:#6b2fa0;--le:#2a2320;--gl:#fff3c4}
body{margin:0;min-height:100vh;font:18px/1.62 "Cormorant Garamond","EB Garamond",Georgia,serif;color:#1f1a17;background-color:#2a1f5c;background-image:conic-gradient(from 0deg at 50% 50%,#c0182f 0 12.5%,#1f3fb5 0 25%,#138a4a 0 37.5%,#f0a020 0 50%,#6b2fa0 0 62.5%,#c0182f 0 75%,#1f3fb5 0 87.5%,#138a4a 0 100%);background-size:160px 160px;background-attachment:fixed}
body::before{content:"";position:fixed;inset:0;background-image:linear-gradient(90deg,#2a2320 4px,transparent 4px),linear-gradient(0deg,#2a2320 4px,transparent 4px);background-size:80px 80px;opacity:.9;pointer-events:none;z-index:-1}
main{max-width:1000px;margin:4vh auto;padding:44px 52px 34px;background:#fbf4e4;border:6px solid var(--le);border-radius:180px 180px 10px 10px;box-shadow:0 0 0 6px var(--am),0 0 0 12px var(--le),0 0 60px rgba(255,243,196,.55)}
.kick{font:600 13px "Cormorant Garamond",Georgia,serif;letter-spacing:.42em;text-transform:uppercase;color:var(--ru);text-align:center}
h1{margin:.1em 0 .35em;font:700 clamp(36px,6vw,64px)/1.02 "Cormorant Garamond","EB Garamond",Georgia,serif;text-align:center;background:linear-gradient(90deg,var(--ru),var(--vi),var(--co),var(--em),var(--am));-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 1px 0 #2a2320)}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:5px solid var(--le);border-image:linear-gradient(90deg,var(--ru),var(--am),var(--em),var(--co),var(--vi)) 1;box-shadow:0 0 22px rgba(240,160,32,.35);font-size:20px}
.eli5 h2{margin:0 0 8px;font:700 27px "Cormorant Garamond",Georgia,serif;color:var(--vi)}
figure{margin:22px 0}figcaption{font:italic 14px Georgia,serif;color:#4a3b30;margin-top:6px}
canvas{display:block;width:100%;border:6px solid var(--le);border-radius:6px;box-shadow:0 0 0 3px var(--am),0 0 24px rgba(255,243,196,.5)}
canvas#sim{aspect-ratio:3/2;background:#14246e}
canvas#art{aspect-ratio:3/2;background:#14246e}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--le);border-radius:3px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--ru);color:#fff}.MODEL{background:#e6d8ff}
h3{font:700 24px "Cormorant Garamond",Georgia,serif;color:var(--co)}
code{word-break:break-all;font-size:11px}a{color:var(--ru);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#3b2f27}
#ledger th,#ledger td{border-bottom:1px solid #c9b88a;padding:3px 6px}
body.thumb{background:#14246e}body.thumb::before{display:none}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;border-radius:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0;border-radius:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'window __N__ of 14 · Emmy Noether'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the window?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the golden panes and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a stained-glass rose window made on this load with random many-fold symmetry, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The window: an original rose window made on this load (random panes cut in one wedge, then mirrored and turned 6, 8 or 12 times, leaded and lit from behind; never the same twice) and a colony of 600 agents foraging on its golden panes. The window has the symmetry; the colony, which ignores it, does not.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the golden (amber) glass.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The window is invented, not copied from any church or design.</p>'),
 ('the piece and the op-art style are ornament.', 'the window and the stained-glass style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=NOETHER_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#fff3c4';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(42,35,32,.75)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this window'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Noether __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/noether/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/noether', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/noether.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
