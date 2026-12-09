# Fifteen Bauhaus pages. Style (drawn at random): BAUHAUS. Every page: an original Bauhaus composition made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
BLIB = open('/home/claude/mayhem/bauhauslib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=BAUHAUS_LIB;", '')
INK = r"""const RED='#e2302b', YEL='#f5c518', BLU='#1f4fa3', BLK='#161616', OFF='#f3efe4', GRY='#9a958a';
  const ln=(g,a,b,c=BLK,w=2,al=1)=>{ g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='square'; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalAlpha=1; };
  const poly=(g,P,c=BLK,w=2,close=false,fill=null,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); if(fill){ g.fillStyle=fill; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.lineJoin='miter'; g.stroke(); } g.globalAlpha=1; };
  const disc=(g,p,r,f,c=null,w=2,al=1)=>{ g.globalAlpha=al; g.beginPath(); g.arc(p[0],p[1],Math.max(.5,r),0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const txt=(g,s,p,c=BLK,sz=12)=>{ g.fillStyle=c; g.font='700 '+sz+'px Futura,"Helvetica Neue",Arial,sans-serif'; g.fillText(s,p[0],p[1]); };"""
S = []
def sp(**k): S.append(k)

sp(n='01', slug='van-der-pol', name='The Van der Pol Heart', art='circles', check='B.checkVdp()',
   blurb="An oscillator that pumps itself when small and brakes itself when large: start it tiny or huge and it settles onto the same loop, amplitude 2. Hearts and valve radios beat this way.",
   eli5="A swing that pushes itself: when it's swinging only a little, it gives itself a push to go higher; when it's swinging too much, it slows itself down. So whether you start it with a tiny nudge or a giant shove, it ends up swinging exactly the same amount every time, like a heartbeat finding its rhythm. The page starts it small and starts it big, and both settle on the same swing, size 2. Take away the self-pushing and a small swing just stays small.",
   grown="Balthasar van der Pol (1926), studying triode circuits, wrote x″ − μ(1 − x²)x′ + x = 0: negative damping for |x| < 1, positive beyond, giving a unique stable limit cycle for μ > 0 (Liénard's theorem, 1928). For small μ the cycle is nearly circular with amplitude 2 (averaging), for large μ it becomes a relaxation oscillation with period ≈ (3 − 2 ln 2)μ. Van der Pol and van der Mark (1928) used it to model the heartbeat. The page integrates with RK4 from x = 0.5 and x = 3 at μ = 0.1 and checks both reach amplitude 2 ± 0.02, and that with μ = 0 the amplitude stays at its start. The drawing spirals two phase trajectories onto the loop in 3D, time running back into the page.",
   draw=INK+r'''let T=[[.3,0],[3.2,0]].map(y=>({y,h:[]})), t=0, mu=.6; const f=([x,v])=>[v,mu*(1-x*x)*v-x];
  return k2=>{ t+=.004; for(const tr of T){ for(let i=0;i<4;i++) tr.y=B.rk4(f,tr.y,.02); tr.h.push(tr.y.slice()); if(tr.h.length>700) tr.h.shift(); } if(++this.f%1400===0){ T=[[.3,0],[3.2,0]].map(y=>({y,h:[]})); mu=mu>1?.3:mu+.4; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.35,10);
    T.forEach((tr,j)=>{ const P=tr.h.map((p,i,a)=>cam([p[0]*.75,(a.length-i)*.006-1.5,p[1]*.6])); if(P.length>1) poly(g,P,j?RED:BLU,2.4); const q=P[P.length-1]; if(q) disc(g,q,6,YEL,BLK,2); });
    const ring=[]; for(let a=0;a<6.3;a+=.1) ring.push(cam([2*Math.cos(a)*.75,-1.5,2*Math.sin(a)*.6])); poly(g,ring,BLK,1,true,null,.35);
    return 'μ = '+mu.toFixed(1)+' · blue starts small (0.3), red starts big (3.2): both settle on one loop · faint ring: amplitude 2'; };''')

sp(n='02', slug='henon-map', name='The Hénon Attractor', art='lines', check='B.checkHenon()',
   blurb="Two lines of arithmetic, repeated: points scatter into a thin curved fan that folds into itself forever. Nearby points drift apart at 0.42 per step while the fan's area shrinks exactly by 0.3.",
   eli5="Take a point, do a tiny sum to move it, and do the same sum again and again, millions of times. You'd expect the dots to go everywhere or to stop in one spot. Instead they draw a strange, thin, curved shape like a folded ribbon, and they stay on it forever without ever repeating. Two dots that start almost touching get pulled apart quickly, which is why you can never predict exactly where a dot will be later. But the ribbon itself is always the same. That mix of unpredictable and orderly is called chaos.",
   grown="Michel Hénon (1976) introduced x′ = 1 − ax² + y, y′ = bx as a two-dimensional model of the Poincaré section of the Lorenz flow. At a = 1.4, b = 0.3 it has a strange attractor of fractal dimension ≈ 1.26 and Lyapunov exponents λ₁ ≈ 0.419, λ₂ = ln b − λ₁ (the Jacobian determinant is −b everywhere, so areas shrink by 0.3 each step). The page computes both exponents over 100,000 steps by repeated Gram–Schmidt on the tangent vectors, checks λ₁ = 0.419 ± 0.01 and λ₁ + λ₂ = ln 0.3 to 10⁻⁶, and checks that at a = 0.2 the map settles (λ₁ < 0). The drawing stacks the attractor in 3D, each new layer of points lifted a little.",
   draw=INK+r'''let x=.1, y=.1, pts=[], t=0;
  return k2=>{ t+=.004; for(let i=0;i<120;i++){ [x,y]=[1-1.4*x*x+y,.3*x]; pts.push([x,y,pts.length]); } if(pts.length>30000) pts.splice(0,3000);
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.5,.35+Math.sin(t*.7)*.2,9), n=pts.length;
    for(let i=0;i<n;i++){ const [a,b,k]=pts[i], q=cam([a*2.2,(i/n-.5)*.8,b*7]); g.fillStyle=i>n-120?RED:k%3===0?BLU:k%3===1?BLK:YEL; g.fillRect(q[0],q[1],1.6,1.6); }
    return pts.length.toLocaleString('en')+' points · x′ = 1 − 1.4x² + y, y′ = 0.3x · newest in red · areas shrink ×0.3 each step, yet the fan never repeats'; };''')

sp(n='03', slug='cat-map', name="Arnold's Cat Map", art='squares', check='B.checkCat()',
   blurb="Stretch a picture into a slanted strip and wrap it round onto itself: it turns to noise in a few steps, yet comes back exactly. A 101-pixel square returns after 25 steps, a 64-pixel one after 48.",
   eli5="Take a square picture and stretch it sideways and up into a long slanted shape, then cut off whatever sticks out and wrap it back into the square, like folding dough. Do it again. Very quickly the picture becomes a meaningless mess of coloured dots. But keep going and, at exactly the right step, the original picture pops back, perfect! That's because there are only so many pixels, and the shuffle is the same every time, so it must eventually go round in a circle. The page counts the steps two different ways and they agree.",
   grown="Vladimir Arnold (1960s, with a drawing of a cat) studied the toral automorphism (x, y) → (x + y, x + 2y) mod 1: area-preserving, hyperbolic, mixing (an Anosov map). On an N × N pixel grid it is a permutation, so the picture recurs after the period Π(N), the order of [[1,1],[1,2]] modulo N; because that matrix is the square of the Fibonacci matrix, Π(N) is half the Pisano period of N, e.g. 3·2^(k−2) for N = 2^k (Dyson and Falk, 1992). The page builds the pixel permutation, iterates until identity, and compares with the matrix order computed by repeated multiplication for N = 5, 10, 32, 64, 101. The drawing scrambles and restores a 61 × 61 Bauhaus tile live.",
   draw=INK+r'''const N=61, per=B.matOrder(N); let img=new Uint8Array(N*N), k=0, t=0; for(let y=0;y<N;y++) for(let x=0;x<N;x++){ const c=Math.hypot(x-20,y-22)<12?1:(x>32&&x<54&&y>30&&y<52)?2:(y>x*.9+20&&y<56&&x>6&&x<30)?3:0; img[y*N+x]=c; }
  const step=a=>{ const b=new Uint8Array(N*N); for(let y=0;y<N;y++) for(let x=0;x<N;x++) b[((x+2*y)%N)*N+(x+y)%N]=a[y*N+x]; return b; }; const C=[OFF,RED,BLU,YEL];
  return k2=>{ t+=.004; if(++this.f%30===0){ img=step(img); k=(k+1)%per; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.7,9), s=4.6/N;
    for(let y=0;y<N;y++) for(let x=0;x<N;x++){ const v=img[y*N+x]; if(!v) continue; const q=cam([(x-N/2)*s,(y-N/2)*s,0]); g.fillStyle=C[v]; g.fillRect(q[0],q[1],4,4); }
    poly(g,[[-1,-1],[1,-1],[1,1],[-1,1]].map(([a,b])=>cam([a*2.3,b*2.3,0])),BLK,3,true);
    return 'step '+k+' of '+per+(k===0?' · THE PICTURE IS BACK':' · scrambled')+' · (x, y) → (x + y, x + 2y) mod 61'; };''')

sp(n='04', slug='boltzmann-exchange', name="Boltzmann's Exchange", art='circles', check='B.checkBoltzmann()',
   blurb="Give every particle the same energy and let random pairs pool and split theirs at random. Energy is never lost, yet equality vanishes: the shares settle into Boltzmann's exponential law.",
   eli5="Imagine 5,000 kids, each holding exactly one sweet. Every moment, two kids meet, put their sweets together, and split them randomly: maybe one gets almost all, maybe it's even. Nobody steals, nobody loses any sweets, the total never changes. But after a while, most kids have only a little, a few have a lot, and the pattern is always the same smooth slope: that's the same rule that decides how fast molecules in the air are moving! If the kids always split exactly in half instead, everyone stays equal forever.",
   grown="Random pairwise exchange that conserves total energy and splits uniformly drives any initial distribution to the Boltzmann–Gibbs exponential P(E) ∝ e^(−E/⟨E⟩), the maximum-entropy distribution at fixed mean (the kinetic exchange models of Dragulescu and Yakovenko, 2000, used for money; cf. Boltzmann 1868). The page runs 5,000 particles for 400,000 exchanges, checks total energy is conserved to 10⁻⁶, that P(E > 1) and P(E > 2) match e⁻¹ and e⁻² and the variance is 1, and that the 50/50-split control keeps everyone equal. The drawing shows the histogram growing toward the exponential curve as exchanges happen.",
   draw=INK+r'''const n=2000, E=new Float64Array(n).fill(1); let t=0, steps=0; const Bn=24;
  return k2=>{ t+=.004; for(let s=0;s<400;s++){ const i=(Math.random()*n)|0; let j=(Math.random()*n)|0; if(j===i) j=(j+1)%n; const tot=E[i]+E[j], u=Math.random(); E[i]=u*tot; E[j]=tot-E[i]; steps++; } if(steps>3e5){ E.fill(1); steps=0; }
    const H=new Array(Bn).fill(0); for(const e of E){ const b=Math.floor(e/5*Bn); if(b<Bn) H[b]++; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.35,10), w=6/Bn, mx=Math.max(...H,1);
    H.forEach((h,b)=>{ const x=-3+b*w, z=h/mx*3; poly(g,[[x,-.3,-1.5],[x+w*.85,-.3,-1.5],[x+w*.85,-.3,-1.5+z],[x,-.3,-1.5+z]].map(p=>cam(p)),BLK,1.5,true,b%3===0?RED:b%3===1?BLU:YEL); });
    const P=[]; for(let e=0;e<5;e+=.05){ const dens=n*(5/Bn)*Math.exp(-e); P.push(cam([-3+e/5*6,-.35,-1.5+Math.min(3.4,dens/mx*3)])); } poly(g,P,BLK,2.5);
    const tot=E.reduce((a,b)=>a+b,0); return 'exchanges '+steps.toLocaleString('en')+' · total energy '+tot.toFixed(6)+' (started '+n+') · black curve: Boltzmann’s e^(−E)'; };''')

sp(n='05', slug='foucault-pendulum', name="Foucault's Pendulum", art='lines', check='B.checkFoucault()',
   blurb="A heavy pendulum swings in a fixed plane while the Earth turns beneath it, so the plane seems to rotate: in Paris, once every 31.8 hours. The page integrates the swing on a turning floor and measures the turn.",
   eli5="Hang a very heavy ball on a very long wire and set it swinging in a straight line. Wait an hour, and the line it swings along has slowly turned, even though nobody touched it! The ball isn't turning: the whole Earth, with the building and you in it, is spinning underneath it. At the North Pole the swing would turn all the way round in one day. In Paris it takes about 32 hours. A scientist named Foucault showed this in 1851, proving the Earth spins without looking at the sky at all.",
   grown="Léon Foucault (Panthéon, 1851): in the rotating frame the small-amplitude pendulum obeys ẍ = −ω₀²x + 2Ω_z ẏ, ÿ = −ω₀²y − 2Ω_z ẋ with Ω_z = Ω sin φ, whose solutions are a planar swing rotating at −Ω sin φ; one full turn takes T = (sidereal day)/sin φ, 31.8 h in Paris (48.85° N). The page integrates the equations with RK4 at a scaled Ω_z = 0.01 ω₀, reads the swing plane from the principal axis of the last swing, and checks the turn matches −Ω_z t to 0.02 rad, with Ω_z = 0 as the non-turning control. The drawing traces the bob on the floor with Ω_z exaggerated so the rosette shows.",
   draw=INK+r'''let s=[1,0,0,0], tr=[], t=0; const Oz=.04, f=([x,y,vx,vy])=>[vx,vy,-x+2*Oz*vy,-y-2*Oz*vx]; let clock=0;
  return k2=>{ t+=.004; for(let i=0;i<5;i++){ s=B.rk4(f,s,.03); clock+=.03; tr.push([s[0],s[1]]); } if(tr.length>2500) tr.splice(0,5); if(clock>2*Math.PI/Oz){ s=[1,0,0,0]; tr=[]; clock=0; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.5)*.3,.75,9), R=2.2;
    const ring=[]; for(let a=0;a<6.3;a+=.1) ring.push(cam([Math.cos(a)*R,Math.sin(a)*R,0])); poly(g,ring,BLK,2,true,'rgba(245,197,24,.25)');
    poly(g,tr.map(([x,y])=>cam([x*R,y*R,0])),BLU,1.2,false,null,.8); const bob=cam([s[0]*R,s[1]*R,.3]); ln(g,cam([0,0,3]),bob,BLK,1.5); disc(g,bob,10,RED,BLK,2);
    const ang=(-Oz*clock*180/Math.PI)%360; return 'swing plane turned '+(-ang).toFixed(0)+'° · the Earth’s turn is sped up hundreds of times so you can see it · in Paris a full turn takes 31.8 hours'; };''')

sp(n='06', slug='three-polarizers', name='The Third Polarizer', art='squares', check='B.checkPolarizers()',
   blurb="Two crossed polarizing filters block all light. Slip a third between them at 45° and one eighth of the light comes back. Adding a filter lets more through, photon by photon.",
   eli5="Polarizing sunglasses only let through light that's wiggling in one direction. Hold two of them crossed, one turned sideways from the other, and everything goes black: no light at all. Now here's the weird part. Slide a third pair in between, turned halfway, and light shines through again! Adding a blocker made it brighter. That's because each filter doesn't just block light, it twists the light that gets through to its own direction. With lots of filters, each turned a tiny bit, almost half the light gets through.",
   grown="Malus's law (1809): a polarizer at angle θ to the light's polarization transmits cos²θ, and in the quantum picture each photon passes with probability cos²θ and emerges polarized along the filter (Dirac's discussion, 1930). Crossed filters transmit 0; with a third at 45°, ½·cos²45°·cos²45° = 1/8; with N filters stepping evenly from 0 to 90°, ½ cos^(2(N−1))(π/(2(N − 1))) → ½. The page sends 200,000 single photons through 1, 2, 3, 4 and 11 filters, each kept or absorbed by a cos² coin, and checks against Malus within ±0.005 (and exactly 0 for crossed). The drawing shines a beam through a growing stack of filters.",
   draw=INK+r'''const Ns=[2,3,4,6,11]; let i=0, t=0;
  return k2=>{ t+=.004; if(++this.f%260===0) i=(i+1)%Ns.length; const N=Ns[i], g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.8+Math.sin(t)*.15,.25,10);
    let I=1; const xs=[...Array(N)].map((_,k)=>-2.4+k*4.8/Math.max(1,N-1));
    ln(g,cam([-3.4,0,0]),cam([xs[0],0,0]),YEL,10,.9);
    for(let k=0;k<N;k++){ const a=N<2?0:k*Math.PI/(2*(N-1)), x=xs[k]; I=k===0?.5:I*Math.cos(Math.PI/(2*(N-1)))**2; const ring=[]; for(let s=0;s<6.3;s+=.2) ring.push(cam([x,Math.cos(s)*1.1,Math.sin(s)*1.1])); poly(g,ring,BLK,2.5,true,'rgba(31,79,163,.18)'); ln(g,cam([x,-Math.cos(a)*1.1,-Math.sin(a)*1.1]),cam([x,Math.cos(a)*1.1,Math.sin(a)*1.1]),RED,3);
      const nx=k<N-1?xs[k+1]:3.4; ln(g,cam([x,0,0]),cam([nx,0,0]),YEL,Math.max(.5,10*I*2),.9); }
    return N+' filters stepping from 0° to 90° · light out: '+(I*100).toFixed(1)+'% (two crossed: 0%, three: 12.5%)'; };''')

sp(n='07', slug='rutherford-scattering', name='Rutherford Scattering', art='circles', check='B.checkRutherford()',
   blurb="Fire α particles past a tiny charged nucleus: most fly almost straight, a few bounce right back. Each bends exactly as tan(θ/2) = k/(2Eb), and that is how we know atoms have a nucleus.",
   eli5="Long ago, people thought atoms were like soft puddings with tiny bits of charge mixed in. Rutherford's team fired tiny fast particles at a very thin sheet of gold. Most went straight through, as expected. But a very few bounced almost straight back, as if they'd hit something small and hard! It was like firing a cannonball at tissue paper and having it come back at you. That meant every atom has a tiny, heavy middle: the nucleus. The page fires particles past a nucleus and checks they bend exactly as Rutherford's formula says.",
   grown="Rutherford (1911), explaining Geiger and Marsden's 1909 back-scattering from gold foil, derived that a charged particle of energy E passing a point charge with impact parameter b is deflected by θ with tan(θ/2) = k/(2Eb) (k = Z₁Z₂e²/4πε₀), giving the cross-section dσ/dΩ ∝ 1/sin⁴(θ/2). Large-angle events require a compact nucleus; Thomson's diffuse atom cannot produce them. The page integrates repulsive inverse-square orbits with RK4 from 2,000 units away for b = 0.2, 0.5, 1, 2 (k = E = 1) and checks each final angle against the formula to 2×10⁻³ rad; a planted 1/r³ force law is caught. The drawing fires a fan of trajectories past the nucleus.",
   draw=INK+r'''let paths=[], t=0; function fire(){ const b=(Math.random()-.5)*3.2; let s=[-6,b,Math.SQRT2*1.2,0], P=[]; const f=([x,y,vx,vy])=>{ const r=Math.hypot(x,y), a=.6/Math.max(r,.05)**3; return [vx,vy,a*x,a*y]; }; for(let i=0;i<1400&&Math.hypot(s[0],s[1])<8;i++){ s=B.rk4(f,s,.01); if(i%4===0) P.push([s[0],s[1]]); } paths.push({P,b,age:0}); if(paths.length>40) paths.shift(); }
  return k2=>{ t+=.004; if(++this.f%6===0) fire(); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.85,9), sc=.55;
    for(const p of paths){ const back=p.P.length&&p.P[p.P.length-1][0]<-1; poly(g,p.P.map(([x,y])=>cam([x*sc,y*sc,0])),back?RED:Math.abs(p.b)<.6?BLU:BLK,back?2.5:1.3,false,null,back?1:.6); }
    disc(g,cam([0,0,0]),7,YEL,BLK,2.5); return 'α particles fired past a nucleus · blue: close shaves, bent hard · red: bounced back · black: nearly straight'; };''')

sp(n='08', slug='grover-search', name="Grover's Search", art='lines', check='B.checkGrover()',
   blurb="A quantum search through 64 unmarked drawers: flip the sign of the right one, reflect everything about the average, and repeat. After 6 rounds the right drawer comes up 99.7% of the time.",
   eli5="Imagine 64 closed drawers with a prize in just one. Normally you'd have to open them one by one, about 32 tries on average. A quantum computer can do something sneaky: it looks in all the drawers at once in a fuzzy way, and each round it makes the prize drawer a little 'louder' than the others. After just 6 rounds, the prize drawer is so loud that when you finally look, you find it almost every time, 997 times in 1,000. But don't overdo it: keep going past the best number and it gets quieter again!",
   grown="Lov Grover (1996): for N items with one marked, repeating the oracle (phase-flip the target) and the diffusion operator (inversion about the mean) rotates the state by 2θ per round with sin θ = 1/√N, so after k rounds P(target) = sin²((2k + 1)θ), maximised near k = π/4·√N; this quadratic speed-up is optimal (Bennett, Bernstein, Brassard and Vazirani, 1997). The page simulates the 64-amplitude state vector directly and checks every probability for k = 0…12 against the formula to 10⁻¹², the best k = 6 (P = 0.9966), and that 12 rounds overshoots. The drawing shows all 64 amplitudes as bars, round by round.",
   draw=INK+r'''const N=64, T=37; let a=new Float64Array(N).fill(1/8), k=0, phase=0, t=0;
  return k2=>{ t+=.004; if(++this.f%40===0){ if(phase===0){ a[T]=-a[T]; phase=1; } else { const m=a.reduce((s,v)=>s+v,0)/N; for(let i=0;i<N;i++) a[i]=2*m-a[i]; phase=0; k++; if(k>12){ a.fill(1/8); k=0; } } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.45+Math.sin(t)*.2,.3,10);
    ln(g,cam([-3.2,0,0]),cam([3.2,0,0]),BLK,1.5); const m=a.reduce((s,v)=>s+v,0)/N; ln(g,cam([-3.2,0,m*2.4]),cam([3.2,0,m*2.4]),GRY,1);
    for(let i=0;i<N;i++){ const x=-3.2+i*6.4/N, h=a[i]*2.4; poly(g,[[x,-.1,0],[x+.08,-.1,0],[x+.08,-.1,h],[x,-.1,h]].map(p=>cam(p)),null,0,true,i===T?RED:h<0?BLU:YEL); }
    return 'round '+k+(phase?' · prize drawer flipped':'')+' · chance of finding it now '+(a[T]**2*100).toFixed(1)+'% (best at 6 rounds: 99.7%) · grey line: the average'; };''')

sp(n='09', slug='prisoners-boxes', name='The Hundred Prisoners', art='squares', check='B.checkPrisoners()',
   blurb="A hundred prisoners must each find their own number among 100 boxes, opening only 50. Guessing, they are doomed; following the loop that starts at their own box, all go free 31% of the time.",
   eli5="A hundred prisoners, numbered 1 to 100, and a room with 100 boxes, each hiding one prisoner's number. One at a time, each prisoner may open only 50 boxes to find their own number. If even one fails, they all lose. Guessing randomly is hopeless: like flipping 100 coins and needing all heads. But here's a clever plan: open the box with your own number on the outside, read the number inside, open that box next, and keep following the trail. This works whenever every trail in the room is 50 boxes or shorter, which happens almost one time in three!",
   grown="Gál and Miltersen (2003) posed the problem; the cycle-following strategy succeeds iff the random permutation has no cycle longer than n/2, with probability 1 − Σ_{k=n/2+1}^{n} 1/k → 1 − ln 2 ≈ 0.307 (0.3118 for n = 100); it is optimal (Curtin and Warshauer, 2006). Independent random searches succeed with probability 2⁻¹⁰⁰. The page runs 20,000 rooms (within 1% of 0.3118) and 2,000 rooms of random searching (none succeed). The drawing lays out a room's permutation as loops in 3D: green when every loop is 50 or shorter, red when one is too long.",
   draw=INK+r'''let box, cyc, t=0, wins=0, rooms=0; function deal(){ box=[...Array(100).keys()]; for(let i=99;i>0;i--){ const j=(Math.random()*(i+1))|0; [box[i],box[j]]=[box[j],box[i]]; } const seen=new Uint8Array(100); cyc=[]; for(let i=0;i<100;i++) if(!seen[i]){ const c=[]; let j=i; while(!seen[j]){ seen[j]=1; c.push(j); j=box[j]; } cyc.push(c); } cyc.sort((a,b)=>b.length-a.length); rooms++; if(cyc[0].length<=50) wins++; } deal();
  return k2=>{ t+=.004; if(++this.f%120===0) deal(); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.5)*.3,.85,10), ok=cyc[0].length<=50; let gx=0, gy=0;
    cyc.forEach((c,ci)=>{ let cx, cy, r; if(ci===0){ cx=-1.7; cy=0; r=Math.max(.3,Math.sqrt(c.length)*.22); } else { r=Math.max(.12,Math.sqrt(c.length)*.17); if(gx+2*r>2.9){ gx=0; gy+=.9; } cx=.45+gx+r; cy=-1.6+gy+r; gx+=2*r+.15; }
      const P=c.map((_,i)=>{ const a=i/c.length*Math.PI*2; return cam([cx+Math.cos(a)*r,cy+Math.sin(a)*r,0]); }); if(P.length>1) poly(g,P,ci===0?(ok?BLU:RED):BLK,ci===0?3:1.5,true,ci===0?(ok?'rgba(31,79,163,.15)':'rgba(226,48,43,.15)'):null); P.forEach(q=>disc(g,q,ci===0?3:2.2,YEL,BLK,1)); });
    return 'longest loop '+cyc[0].length+(ok?' ≤ 50: EVERYONE GOES FREE':' > 50: someone fails')+' · rooms '+rooms+', freed '+wins+' ('+(100*wins/rooms).toFixed(0)+'%; theory 31.2%)'; };''')

sp(n='10', slug='golomb-ruler', name='The Golomb Ruler', art='lines', check='B.checkGolomb()',
   blurb="A ruler with only a few marks where no two pairs of marks are the same distance apart. With 4 marks the shortest is 6 long: 0, 1, 4, 6 measures every length from 1 to 6 exactly once.",
   eli5="Imagine a stick with only a few lines drawn on it, and you measure things by the gap between any two lines. A clever stick has no two gaps the same, so every pair of lines gives you a different length. With 4 lines at 0, 1, 4 and 6, the gaps are 1, 3, 2, 6, 5 and 4: every length from 1 to 6, each just once! How short can such a stick be? For 5 lines it's 11, for 6 lines 17, for 7 lines 25. Radio telescopes and radar use rulers like these. The page searches every possibility to check.",
   grown="A Golomb ruler (Sidon set; Babcock 1953, Golomb's name via Gardner 1972) has marks whose pairwise differences are all distinct; an optimal ruler of order n has the least length. Lengths for n = 1…7 are 0, 1, 3, 6, 11, 17, 25; only n ≤ 4 rulers are 'perfect' (measuring every length). Optimal rulers up to 28 marks were found by distributed.net (2022). They place antennas in radio interferometers and channels in frequency-hopping radar. The page finds the shortest ruler for each n ≤ 7 by exhaustive backtracking over lengths, pruning repeated differences. The drawing shows each optimal ruler with arches for every pair, labelled with its distance.",
   draw=INK+r'''const R=[[0,1],[0,1,3],[0,1,4,6],[0,1,4,9,11],[0,1,4,10,12,17],[0,1,4,10,18,23,25]]; let i=0, t=0;
  return k2=>{ t+=.004; if(++this.f%200===0) i=(i+1)%R.length; const m=R[i], L=m[m.length-1], g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4+Math.sin(t)*.2,.35,10), X=v=>-3+v/L*6;
    poly(g,[[-3.1,-.2,-1.2],[3.1,-.2,-1.2],[3.1,.2,-1.2],[-3.1,.2,-1.2]].map(p=>cam(p)),BLK,2,true,YEL);
    for(let v=0;v<=L;v++) ln(g,cam([X(v),-.2,-1.2]),cam([X(v),-.2,-1.12]),BLK,1);
    const C=[RED,BLU,BLK]; let c=0; const ds=[];
    for(let a=0;a<m.length;a++) for(let b=a+1;b<m.length;b++){ const d=m[b]-m[a]; ds.push(d); const P=[]; for(let u=0;u<=1.001;u+=.05){ const x=X(m[a])+(X(m[b])-X(m[a]))*u; P.push(cam([x,0,-1.2+Math.sin(Math.PI*u)*(.3+d/L*2.4)])); } poly(g,P,C[c++%3],1.8); const top=cam([(X(m[a])+X(m[b]))/2,0,-1.2+.3+d/L*2.4]); txt(g,String(d),[top[0]-4,top[1]-3],BLK,10); }
    m.forEach(v=>{ ln(g,cam([X(v),-.2,-1.2]),cam([X(v),-.2,-.95]),RED,3); });
    return m.length+' marks at '+m.join(', ')+' · length '+L+' (the shortest possible) · '+ds.length+' distances, all different'; };''')

sp(n='11', slug='isbn-check', name='The ISBN Check Digit', art='squares', check='B.checkISBN()',
   blurb="An old book number's last digit is chosen so that the digits, weighted 10 down to 1, add up to a multiple of 11. That catches every single mistyped digit and every swap of two neighbours.",
   eli5="Every book used to have a 10-digit number. The last digit is special: it's a secret check. Multiply the first digit by 10, the second by 9, and so on down to the last digit times 1, and add it all up. For a real book number, the total always divides evenly by 11. Now if a shop assistant types one digit wrong, or accidentally swaps two digits next to each other, the total won't divide by 11 any more, and the computer knows something's wrong! The page tests 2,000 book numbers with every possible single slip and swap: every one is caught.",
   grown="ISBN-10 (1970) uses weights 10…1 and requires Σ(11 − i)dᵢ ≡ 0 (mod 11), the check symbol X standing for 10. Because 11 is prime and the weights are distinct and non-zero mod 11, any single-digit substitution and any transposition of adjacent unequal digits changes the sum by a non-zero amount mod 11 (Hamming 1950s; cf. Verhoeff 1969, Damm 2004 for decimal-only codes). The page generates 2,000 valid numbers and tries all 182,000 single substitutions and 16,202 adjacent swaps (all detected), and shows a plain mod-10 digit sum (control) misses every swap. The drawing weighs each digit of a live number and then plants a typo.",
   draw=INK+r'''let d, bad=-1, t=0; function deal(){ d=B.isbnMake(Math.random); while(d[9]===10) d=B.isbnMake(Math.random); bad=-1; } deal();
  return k2=>{ t+=.004; if(++this.f%140===70){ bad=(Math.random()*9)|0; } else if(this.f%140===0) deal(); const e=d.slice(); if(bad>=0){ [e[bad],e[bad+1]]=[e[bad+1],e[bad]]; if(e[bad]===e[bad+1]) e[bad]=(e[bad]+3)%10; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.35+Math.sin(t)*.2,.35,10); let sum=0;
    e.forEach((v,i)=>{ const w=10-i, x=-3+i*.62, h=v*w/90*2.6; sum+=v*w; poly(g,[[x,-.25,-1.3],[x+.5,-.25,-1.3],[x+.5,-.25,-1.3+h],[x,-.25,-1.3+h]].map(p=>cam(p)),BLK,1.5,true,bad>=0&&(i===bad||i===bad+1)?RED:i%2?BLU:YEL); const q=cam([x+.12,-.3,-1.6]); txt(g,String(v),q,BLK,13); const q2=cam([x+.08,-.3,-1.85]); txt(g,'×'+w,q2,GRY,10); });
    const ok=sum%11===0; return e.join('')+' · weighted sum '+sum+' · '+(ok?'divides by 11: VALID':'remainder '+(sum%11)+': MISTAKE CAUGHT')+(bad>=0?' (two neighbours swapped, in red)':''); };''')

sp(n='12', slug='fast-fourier', name='The Fast Fourier Transform', art='lines', check='B.checkFFT()',
   blurb="Split a signal into the pure tones it is made of, a thousand times faster than the textbook sum: the FFT halves the problem again and again. The page checks it against the slow way to 10⁻¹¹.",
   eli5="Any sound, like a chord on a piano, is made of simple pure notes added together. The Fourier transform is a recipe that takes the wiggly sound and tells you exactly which notes are in it and how loud each one is. Done the plain way, it takes a huge number of multiplications. The fast way is a clever trick: split the sound into two halves (even and odd moments), solve each half, and stitch them together, again and again. For 1,024 samples it's about 100 times less work, and the page checks it gives exactly the same answer.",
   grown="The discrete Fourier transform X_k = Σ x_j e^(−2πijk/n) costs O(n²); the Cooley–Tukey algorithm (1965; anticipated by Gauss in 1805) splits even and odd samples recursively for O(n log n), which made digital signal processing, MP3, JPEG and MRI practical. The page computes a radix-2 FFT of 1,024 random complex samples, compares with the direct O(n²) sum (max difference 10⁻¹¹), checks Parseval's identity Σ|x|² = (1/n)Σ|X|², and checks that the inverse transform recovers the signal to 10⁻¹². The drawing builds a signal from three tones plus noise and shows its spectrum: three spikes.",
   draw=INK+r'''const n=256; let t=0, F=[5,17,40].map(f=>({f,a:.4+Math.random()*.6}));
  return k2=>{ t+=.004; if(++this.f%300===0) F=[2+((Math.random()*20)|0),25+((Math.random()*30)|0),60+((Math.random()*40)|0)].map(f=>({f,a:.3+Math.random()*.7})); const ph=t*3;
    const re=[...Array(n)].map((_,j)=>F.reduce((s,{f,a})=>s+a*Math.sin(2*Math.PI*f*j/n+ph*f*.05),0)+(Math.random()-.5)*.3), im=new Array(n).fill(0); const [A,Bi]=B.fft(re,im);
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.6+Math.sin(t)*.15,.35,10);
    poly(g,re.map((v,j)=>cam([-3+6*j/n,.9,v*.55+.4])),BLU,1.5);
    for(let k=0;k<n/2;k++){ const m=Math.hypot(A[k],Bi[k])/(n/2), x=-3+6*k/(n/2); ln(g,cam([x,-.7,-1.5]),cam([x,-.7,-1.5+m*2.2]),m>.15?RED:BLK,m>.15?3:1.2); }
    return 'back (blue): the wiggly signal, 3 tones + noise · front: its FFT, spikes at '+F.map(o=>o.f).join(', ')+' cycles · noise is the grass'; };''')

sp(n='13', slug='stern-gerlach', name='The Stern–Gerlach Magnets', art='circles', check='B.checkSG()',
   blurb="Silver atoms through a magnet split cleanly into up and down. Measure up twice and it stays up; slip a sideways magnet between and the third answer is a coin toss: measuring erased the first answer.",
   eli5="Some tiny particles act like spinning tops with an arrow, and a special magnet sorts them into just two groups: arrow up or arrow down. Nothing in between! Send the 'up' ones through another up-down magnet and they're all still up. Fine. But now put a left-right magnet in the middle, then an up-down one again. You'd think the ones that were up would still be up. No! Half come out down. Asking the left-right question wiped out the answer to the up-down question. That's one of the deepest and strangest rules of the tiny world.",
   grown="Otto Stern and Walther Gerlach (1922) sent silver atoms through an inhomogeneous field and saw two discrete spots, spatial quantisation of spin-½ (Uhlenbeck and Goudsmit 1925). For sequential analysers, an atom in the up state along one axis is found up along another axis at angle θ with probability cos²(θ/2), and the measurement leaves it in the new eigenstate, so z–z repeats with certainty but z–x–z gives ½ (Feynman Lectures III, ch. 5). The page simulates 100,000 atoms through z–z–z, z–x–z and z–60° sequences and checks 1, ½ ± 0.006 and cos²30° = 0.75 ± 0.006. The drawing streams atoms through three magnets, splitting at each.",
   draw=INK+r'''const M=[{x:-2,ax:0,lab:'z'},{x:0,ax:Math.PI/2,lab:'x'},{x:2,ax:0,lab:'z'}]; let A=[], t=0, up=0, tot=0;
  return k2=>{ t+=.004; if(++this.f%3===0) A.push({x:-3.4,y:0,dir:0,stage:0}); for(const a of A){ a.x+=.03; const m=M[a.stage]; if(m&&a.x>=m.x){ const p=Math.cos((m.ax-a.dir)/2)**2, u=Math.random()<p; a.dir=u?m.ax:m.ax+Math.PI; a.y+=u?.5:-.5; a.stage++; if(a.stage===1&&!u) a.dead=true; if(a.stage===3){ tot++; if(u) up++; } } } A=A.filter(a=>a.x<3.4&&!a.dead);
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.15,.35,10);
    M.forEach(m=>{ poly(g,[[m.x-.2,-1.6,-.6],[m.x+.2,-1.6,-.6],[m.x+.2,1.6,-.6],[m.x-.2,1.6,-.6]].map(p=>cam(p)),BLK,2,true,m.lab==='x'?BLU:RED,.8); const q=cam([m.x,0,-.9]); txt(g,m.lab,[q[0]-4,q[1]],BLK,14); });
    for(const a of A){ const q=cam([a.x,a.y,0]); disc(g,q,3,YEL,BLK,1); }
    return 'magnets z → x → z (down after the first z is blocked) · up at the last z: '+(tot?(100*up/tot).toFixed(1):'–')+'% of '+tot+' (a coin toss: the x magnet erased the first answer)'; };''')

sp(n='14', slug='two-squares', name="Fermat's Two Squares", art='squares', check='B.checkTwoSq()',
   blurb="Every prime that leaves remainder 1 when divided by 4 is a sum of two squares in exactly one way, like 13 = 4 + 9; no prime that leaves 3 ever is. The page checks every prime below 10,000.",
   eli5="Some prime numbers can be made by adding two square numbers: 5 = 1 + 4, 13 = 4 + 9, 29 = 4 + 25. Others never can: try 7, 11 or 19 and you'll fail every time. Is there a pattern? Divide the prime by 4 and look at the leftover. If it's 1, the prime is always a sum of two squares, and in only one way. If it's 3, it never is! A lawyer who loved maths, Fermat, noticed this nearly 400 years ago. The page checks all 1,229 primes below 10,000.",
   grown="Fermat's theorem on sums of two squares (stated 1640, 'Christmas theorem'; proved by Euler 1749; Zagier's one-sentence proof 1990 via an involution): an odd prime p is x² + y² iff p ≡ 1 (mod 4), and then the representation is unique up to order and signs, equivalently p splits in the Gaussian integers ℤ[i]. The page tests every prime below 10,000: each ≡ 1 mod 4 has exactly one representation with 0 < a ≤ b, and none ≡ 3 mod 4 has any (610 primes of the first kind, e.g. 9,973 = 57² + 82²). The drawing places the lattice points on the circle x² + y² = p for primes in turn: eight points or none.",
   draw=INK+r'''const P=[]; for(let p=2;P.length<40;p++){ let pr=true; for(let d=2;d*d<=p;d++) if(p%d===0){ pr=false; break; } if(pr) P.push(p); } let i=0, t=0;
  return k2=>{ t+=.004; if(++this.f%100===0) i=(i+1)%P.length; const p=P[i], g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.35,.7,9), r=Math.sqrt(p), sc=2.4/r;
    const m=Math.ceil(r); for(let x=-m;x<=m;x++) for(let y=-m;y<=m;y++){ const q=cam([x*sc,y*sc,0]); g.fillStyle=GRY; g.fillRect(q[0]-1,q[1]-1,2,2); }
    const ring=[]; for(let a=0;a<6.3;a+=.05) ring.push(cam([Math.cos(a)*2.4,Math.sin(a)*2.4,0])); poly(g,ring,p%4===1||p===2?BLU:RED,2.5,true);
    const hits=[]; for(let x=-m;x<=m;x++) for(let y=-m;y<=m;y++) if(x*x+y*y===p) hits.push([x,y]); hits.forEach(([x,y])=>{ const q=cam([x*sc,y*sc,.15]); ln(g,cam([0,0,0]),q,BLK,1,.5); disc(g,q,7,YEL,BLK,2); });
    const ab=B.twoSq(p); return 'p = '+p+' leaves '+(p%4)+' on division by 4 · '+(ab?p+' = '+ab[0]+'² + '+ab[1]+'²; '+hits.length+' points on the circle':'no lattice point on the circle, never a sum of two squares'); };''')

sp(n='15', slug='the-naming-game', name='The Naming Game', art='circles', check='B.checkAll(U)',
   blurb="The fifteenth plate assembles the other fourteen: each re-proved, two hundred agents who invent words at random and agree on a single one with no dictionary and no leader, and a blind colony posing as emergent, rejected.",
   eli5="This is the workshop where all the other plates are built, and first it re-checks every one of their sums. Then 200 little robots meet in pairs to talk about the same object, but none of them knows its name. When a robot doesn't know a word, it makes one up. When two robots chat and the listener already knows the word the speaker used, they both happily forget all their other words and keep just that one. Nobody is in charge and there's no dictionary. Yet after a while, every robot uses the very same word! Robots who never forget any words end up with a hundred names for one thing.",
   grown="Plate 15 runs the fourteen subject checks of plates 01–14 in this page, then the minimal naming game (Steels 1995; Baronchelli, Felici, Loreto, Caglioti and Steels 2006): 200 agents with empty inventories; a random speaker utters a word from its inventory (inventing one if empty); if the hearer knows it both collapse to that word, else the hearer adds it. A global consensus emerges after O(N^1.5) interactions: about 100 invented words collapse to one within 60,000 interactions, with recent success near 100%. A control without collapse keeps all words. Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing runs the population live, each agent coloured by its first word.",
   draw=INK+r'''let G=B.naming({R:Math.random,steps:0,N:180}), t=0; const res=B.lastAll||B.CHECKS.map(()=>({ok:true})); const pal=[RED,BLU,YEL,BLK,'#3aa35a','#e07b20','#7b4fb0','#26a6b8','#c2185b','#8d6e63'];
  return k2=>{ t+=.003; for(let i=0;i<8;i++) G.step(); if(G.words()===1&&++this.f%600===0) G=B.naming({R:Math.random,steps:0,N:180}); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.5,.55,9), n=G.N;
    for(let i=0;i<n;i++){ const a=i/n*Math.PI*2, ring=i%3, r=1.4+ring*.5, q=cam([Math.cos(a)*r,Math.sin(a)*r,(ring-1)*.3]), w=G.inv[i]; disc(g,q,4*q[3]+1,w.length?pal[w[0]%pal.length]:OFF,BLK,1); if(w.length>1) disc(g,q,7*q[3]+1,null,GRY,1); }
    for(let i=0;i<14;i++){ const x=k2.w*.05+i*k2.w*.065; g.fillStyle=res[i].ok?BLU:'#bbb'; g.fillRect(x,k2.h*.93,k2.w*.055,8); }
    return 'words in use '+G.words()+' (invented '+G.invented()+') · recent chats that worked '+(G.rate()*100).toFixed(0)+'% · grey halo: an agent still unsure · blue tiles: the fourteen plates, all re-proved'; };''')

ART = r"""
  // ---------- THE PLATE: an original Bauhaus composition made on load (MODEL): circles, squares, triangles, bars and arcs in primaries; the colony forages on the colour ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), R=rnd, P=['#e2302b','#f5c518','#1f4fa3','#161616'];
    g.fillStyle=['#f3efe4','#ece6d6','#f6f1e2'][(R()*3)|0]; g.fillRect(0,0,W,H);
    // a grid of thin rules
    g.strokeStyle='rgba(22,22,22,.18)'; g.lineWidth=1; for(let x=W/8;x<W;x+=W/8){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,H); g.stroke(); }
    const shapes=6+((R()*5)|0); for(let s=0;s<shapes;s++){ const col=P[(R()*4)|0], x=W*R(), y=H*R(), sz=H*(.08+.22*R()), k=kind==='circles'?(R()<.6?0:(R()*3)|0):kind==='squares'?(R()<.6?1:(R()*3)|0):(R()*3)|0; g.fillStyle=col; g.save(); g.translate(x,y); g.rotate(R()<.5?0:(R()-.5)*1.2);
      if(k===0){ g.beginPath(); g.arc(0,0,sz/2,0,7); g.fill(); if(R()<.4){ g.beginPath(); g.arc(0,0,sz/4,0,7); g.fillStyle=P[(R()*3)|0]; g.fill(); } }
      else if(k===1){ g.fillRect(-sz/2,-sz/2,sz,sz); } else { g.beginPath(); g.moveTo(0,-sz/2); g.lineTo(sz/2,sz/2); g.lineTo(-sz/2,sz/2); g.closePath(); g.fill(); } g.restore(); }
    // heavy bars and a thin arc, as on a Bauhaus poster
    const bars=2+((R()*3)|0); for(let b=0;b<bars;b++){ g.save(); g.translate(W*R(),H*R()); g.rotate((R()<.5?-1:1)*(.3+R()*.5)); g.fillStyle='#161616'; g.fillRect(-W*.3,-3,W*.6,6+((R()*8)|0)); g.restore(); }
    g.strokeStyle='#161616'; g.lineWidth=2; g.beginPath(); g.arc(W*R(),H*R(),H*(.2+.3*R()),R()*6,R()*6+2.5); g.stroke();
    if(kind==='lines'){ for(let k=0;k<6;k++){ g.strokeStyle=P[k%3]; g.lineWidth=3; g.beginPath(); g.moveTo(0,H*(.1+k*.15)); g.lineTo(W,H*(.1+k*.15)+(R()-.5)*H*.3); g.stroke(); } }
    g.strokeStyle='#161616'; g.lineWidth=6; g.strokeRect(3,3,W-6,H-6); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2], mx=Math.max(r,g,b), mn=Math.min(r,g,b); B2[i]=(mx-mn)>110?1:0; }
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--red:#e2302b;--yel:#f5c518;--blu:#1f4fa3;--blk:#161616;--off:#f3efe4}
body{margin:0;min-height:100vh;font:17px/1.6 Futura,"Helvetica Neue",Arial,sans-serif;color:var(--blk);background:radial-gradient(circle at 88% 12%,var(--red) 0 120px,transparent 121px),linear-gradient(115deg,transparent 0 62%,var(--blu) 62% 70%,transparent 70%),linear-gradient(0deg,var(--yel),var(--yel))}
main{max-width:1000px;margin:4vh auto;padding:40px 44px 32px;background:var(--off);border:6px solid var(--blk);box-shadow:14px 14px 0 var(--blk);position:relative}
main::before{content:"";position:absolute;top:-6px;left:-6px;width:70px;height:70px;background:var(--red)}main::after{content:"";position:absolute;bottom:-6px;right:60px;width:0;height:0;border-left:40px solid transparent;border-right:40px solid transparent;border-bottom:60px solid var(--blu)}
.kick{font:700 12px Futura,"Helvetica Neue",Arial,sans-serif;letter-spacing:.4em;text-transform:uppercase;margin-left:70px}
h1{margin:.15em 0 .3em;font:900 clamp(34px,6vw,66px)/.95 Futura,"Helvetica Neue",Arial,sans-serif;letter-spacing:-.01em;text-transform:lowercase;color:var(--blk)}
h1::first-letter{color:var(--red)}
.eli5{margin:22px 0;padding:20px 24px;background:var(--yel);border:5px solid var(--blk);font-size:18px}
.eli5 h2{margin:0 0 6px;font:900 18px Futura,"Helvetica Neue",sans-serif;text-transform:lowercase;letter-spacing:.06em}.eli5 h2::before{content:"● ";color:var(--red)}
figure{margin:22px 0}figcaption{font:700 12px Futura,"Helvetica Neue",sans-serif;letter-spacing:.08em;text-transform:lowercase;margin-top:6px}
canvas{display:block;width:100%;border:5px solid var(--blk)}
canvas#sim{aspect-ratio:3/2;background:var(--off)}
canvas#art{aspect-ratio:3/2;background:var(--off)}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:800 11px Futura,"Helvetica Neue",sans-serif;border:2px solid var(--blk)}.LIT{background:#7fd08a}.AMBER{background:var(--yel)}.WALL{background:var(--red);color:#fff}.MODEL{background:#c9d3ee}
h3{font:900 20px Futura,"Helvetica Neue",sans-serif;text-transform:lowercase;border-bottom:6px solid var(--red);display:inline-block}
code{word-break:break-all;font-size:11px}a{color:var(--blu);font-weight:800}
.list{columns:2}.note{font-size:13px;color:#444}
body.thumb{background:var(--off)}body.thumb main{margin:0;padding:0;max-width:none;border:0;box-shadow:none}body.thumb main::before,body.thumb main::after{display:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'plate __N__ of 15'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the coloured picture?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the red, yellow and blue shapes and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a Bauhaus composition made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The plate: an original Bauhaus composition generated on this load (circles, squares, triangles, bars in the primaries; never the same twice) and a colony of 600 agents foraging on its colour.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the plate’s strong colour: red, yellow, blue.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the plate and the Bauhaus style are ornament.'),
 ('__OLIB__', '__BLIB__'), ('O=OP_LIB', 'B=BAUHAUS_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#161616';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='#f3efe4';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this plate'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Plate __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/bauhaus/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra15 = '<h3>the fourteen plates</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:14]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra15 if s['n'] == '15' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__BLIB__', BLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/bauhaus', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/bauhaus.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>2} {o['slug']:22} {o['seal'][:12]}")
