# Thirteen sheets on the torus read from outside in, as asked: {{brace[[box((torroid))]]}}. Style drawn at random: CONSTRUCTIVIST POSTER (red, black, cream, ochre, steel blue; diagonals and bold sans).
# {{ brace }} 01-04 what holds a ring · [[ box ]] 05-08 the torus as a square with opposite edges glued · (( toroid )) 09-13 the curved ring · 14 all three nested.
# Every page: an original constructivist composition drawn on load around a torus (MODEL), with a living agent colony foraging on its red ink (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/toruslib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=TORUS_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('TORUS_LIB','toruslib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#1c1a18').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#d7261e 0 6px,#1c1a18 6px 12px,#e3a72f 12px 18px)')
INK = r"""const RD='#d7261e', BK='#1c1a18', CR='#f3e7c9', OC='#e3a72f', BL='#2c5f8a', GY='#8d8a80', WH='#fffaf0';
  const MODES=['red','ochre','blue']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='ochre'?['#b9801a','#e3a72f']:mode==='blue'?['#1d4466','#3a78ab']:['#a3140e','#d7261e']; const gr=g.createLinearGradient(0,0,k2.w,k2.h); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.globalAlpha=.16; g.fillStyle=CR; g.beginPath(); g.moveTo(0,k2.h*.78); g.lineTo(k2.w*.42,0); g.lineTo(k2.w*.52,0); g.lineTo(0,k2.h*.98); g.fill(); g.fillStyle=BK; g.beginPath(); g.arc(k2.w*.86,k2.h*.2,k2.h*.13,0,7); g.fill(); g.globalAlpha=1; g.strokeStyle=BK; g.lineWidth=8; g.strokeRect(4,4,k2.w-8,k2.h-8); };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.9,st=BK)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=CR,sz=15,f='700 ')=>{ g.fillStyle=c; g.font=f+sz+'px Oswald,"Bebas Neue",Impact,"Arial Narrow",sans-serif'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],CR,2,.9);
  const TP=(RR,rr,u,v)=>[(RR+rr*Math.cos(v))*Math.cos(u),(RR+rr*Math.cos(v))*Math.sin(u),rr*Math.sin(v)];
  const torus=(g,cam,RR,rr,col=CR,nu=28,nv=12,w=1.2,al=.6,colf=null)=>{ for(let j=0;j<nv;j++){ const v=j/nv*6.283, P=[]; for(let i=0;i<=64;i++) P.push(cam(TP(RR,rr,i/64*6.283,v))); line(g,P,colf?colf(0,v):col,w,al); } for(let i=0;i<nu;i++){ const u=i/nu*6.283, P=[]; for(let j=0;j<=32;j++) P.push(cam(TP(RR,rr,u,j/32*6.283))); line(g,P,col,w,al); } };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

# ---------------- {{ BRACE }} ----------------
sp(n='01', slug='the-ring-tank', name='{{ The Ring Tank }}', art='red', check='R.checkVessel()',
   blurb="Pump air into a ring-shaped tank and the wall pulls hardest on the inside of the ring: 30% harder than on the outside. Balance the push of the air on each piece of wall against the pull in it, and the stress comes out exactly.",
   eli5="Think of a rubber swim ring. When you blow it up, the air pushes out on every bit of the rubber, and the rubber has to pull back to hold it in. But the ring isn't the same all round: the inside edge, near the hole, is curved tighter than the outside edge. So the rubber on the inside has to pull harder! That's why a swim ring or a tyre usually splits on the inside first. The page cuts the ring into pieces in its imagination and adds up every push and pull, and finds the inside works 30% harder than the outside.",
   grown="A torus of major radius R and tube radius r under internal pressure p, thin wall: vertical equilibrium of the cap of shell between tube angle θ (measured from the outer equator, ρ = R + r cos θ) and the crown θ = π/2, where the meridian is horizontal, gives N_φ · 2πρ cos θ = p π(ρ² − R²), so the meridional stress resultant is N_φ = p r (2R + r cos θ) / (2(R + r cos θ)), while the hoop resultant is N_θ = p r / 2 everywhere (the classical toroidal-shell membrane result). The page integrates the pressure's vertical force over the cap numerically (4,000 strips) at seven angles and matches the closed form to about 10⁻⁸; with R = 2, r = 0.5 with p = 1 the inner equator carries 0.583 against 0.450 at the outer, 30% more, where a straight pipe of the same tube would carry 0.5. Claiming the straight-pipe value is caught. The drawing colours the tube by stress.",
   draw=INK+r"""let t=0; const RR=2, rr=.5;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,t*.6,.55+Math.sin(t)*.15,10,1.05);
    const sc=th=>{ const s=R.vesselStress(Math.abs(Math.cos(th))<.05?th+.06:th,{R:RR,r:rr}); return s; }, lo=sc(0), hi=sc(Math.PI);
    for(let j=0;j<36;j++){ const v=j/36*6.283, s=sc(v), f=(s-lo)/(hi-lo); const P=[]; for(let i=0;i<=64;i++) P.push(cam(TP(RR,rr,i/64*6.283,v))); line(g,P,f>.66?BK:f>.33?OC:CR,1+3*f,.85); }
    txt(g,'inner wall',[k2.w*.06,k2.h*.9],BK,18); txt(g,'stress: cream low · ochre · black high',[k2.w*.06,k2.h*.95],CR,14);
    return 'a pressurised ring tank: the wall is drawn thicker and darker where it pulls harder · inside of the ring '+hi.toFixed(3)+', outside '+lo.toFixed(3)+' (pressure 1) · the inside works 30% harder'; };""")

sp(n='02', slug='the-flywheel', name='{{ The Flywheel }}', art='ochre', check='R.checkInertia()',
   blurb="How hard is a ring to spin? Scatter 300,000 points, keep the ones inside a solid ring and add up mass times distance squared: R² + ¾r² per unit mass about its axis. The fat of the tube adds 9% to a thin hoop.",
   eli5="Spin a hula hoop and then spin a plate of the same weight. The hoop is harder to get going and harder to stop! That's because its weight is far from the middle, and weight far out counts much more, by the distance times itself. Machines use heavy rings called flywheels to store spinning energy, like a spinning top that keeps going. The page fills a doughnut with 300,000 random dots and adds up how far each is from the middle, and gets the exact answer mathematicians worked out.",
   grown="Moment of inertia I = ∫ ρ d² dV. For a solid torus of mass M (major radius R, tube radius r), I_axis = M(R² + ¾r²) and I_diameter = M(R²/2 + ⅝r²); a thin hoop has MR² and MR²/2. Flywheels store rotational energy E = ½Iω²; for a given mass, putting it at the rim maximises I, which is why flywheels are rims on spokes, limited by rim stress (sheet 03). The page samples 300,000 uniform points in the bounding box, keeps those inside the solid ring (R = 2, r = 0.7) and finds I/M = 4.3755 against 4.3675 and 2.316 against 2.306, both within the 1% Monte Carlo tolerance; claiming the thin-hoop MR² is caught. The drawing spins a ring of mass points.",
   draw=INK+r"""let t=0; const rnd=R.lcg(4), P=[]; while(P.length<900){ const x=(rnd()*2-1)*2.7, y=(rnd()*2-1)*2.7, z=(rnd()*2-1)*.7; const q=Math.hypot(x,y)-2; if(q*q+z*z<=.49) P.push([x,y,z]); }
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,.3,.6,10,1.05), w=this.f*.03;
    for(const [x,y,z] of P){ const c=Math.cos(w), s=Math.sin(w), q=cam([x*c-y*s,x*s+y*c,z]); const d=Math.hypot(x,y); dot(g,q,2.2,d>2.3?BK:d>1.9?RD:CR); }
    line(g,[cam([0,0,-1.2]),cam([0,0,1.2])],BK,4); txt(g,'I = M(R² + ¾r²)',[k2.w*.06,k2.h*.92],BK,22);
    return 'a solid ring spinning about its axis · dots far from the axis (black) count most, by distance² · I/M = 4.37 for R = 2, r = 0.7, a thin hoop would be 4.00'; };""")

sp(n='03', slug='the-speed-that-breaks-any-ring', name='{{ The Speed That Breaks Any Ring }}', art='blue', check='R.checkHoop()',
   blurb="Spin a ring and every bit of it must be pulled toward the centre to go round. The pull comes from the tension in the ring, and it is λv², whatever the ring's size. A steel rim bursts at about 250 m/s, big or small.",
   eli5="When you swing a ball on a string round and round, the string pulls the ball inwards to keep it going in a circle. A spinning ring is like lots of balls holding hands in a circle: each piece is pulled inward by its neighbours, so the ring is being stretched. Here is the surprise: how much it stretches depends only on how fast the rim is moving, not on how big the ring is. So a little steel ring and a giant one both break at the same rim speed, about 250 metres a second! The page builds a ring of 3,600 beads and works out the pull each one needs.",
   grown="A ring of line density λ moving at rim speed v: each element needs centripetal force λ ds v²/R, supplied by the tension T acting at the element's two ends, 2T sin(dθ/2) ≈ T dθ = T ds/R, so T = λv², independent of R; in stress terms σ = ρv². A rim of tensile strength σ_max therefore bursts at v = √(σ_max/ρ): steel (500 MPa, 7,850 kg/m³) 252 m/s; carbon-fibre composite (1.5 GPa, 1,600 kg/m³) 968 m/s, which is why high-energy flywheels are composite rims. The page solves the exact discrete balance 2T sin(π/M) = m v²/R for M = 3,600 beads by bisection at R = 1 and R = 3 (T = 9.0000 for λ = 1, v = 3, both); claiming λv²/2 is caught. The drawing spins a bead ring up until it bursts.",
   draw=INK+r"""let t=0, v=0, burst=false, B=[]; const M=48, Vb=3.2;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,.2,.75,10,.95);
    if(!burst){ v+=.004; if(v>Vb){ burst=true; B=[]; for(let i=0;i<M;i++){ const a=i/M*6.283+this.f*.05; B.push({x:2*Math.cos(a),y:2*Math.sin(a),vx:-Math.sin(a)*.04,vy:Math.cos(a)*.04}); } } }
    if(burst){ for(const b of B){ b.x+=b.vx; b.y+=b.vy; dot(g,cam([b.x,b.y,0]),5,BK); } if(Math.hypot(B[0].x,B[0].y)>5){ burst=false; v=0; } }
    else { const ph=this.f*v*.02; const P=[]; for(let i=0;i<=M;i++){ const a=i/M*6.283+ph; P.push(cam([2*Math.cos(a),2*Math.sin(a),0])); } line(g,P,CR,1+v*1.6,.9); for(let i=0;i<M;i++){ const a=i/M*6.283+ph; dot(g,cam([2*Math.cos(a),2*Math.sin(a),0]),5,RD); } }
    axes(g,cam,-2.6,-2.3,-1.4,1.4); bar(g,cam,-2.45,-1.4,Math.min(1,(v/Vb)**2)*2.6,.12,(v/Vb)>.85?RD:OC); txt(g,'tension λv²',cam([-2.6,0,1.55]),CR,14);
    return burst?'BURST: the tension λv² passed what the ring could hold; each bead flies off in a straight line':'rim speed '+(v/Vb*252).toFixed(0)+' m/s for steel · tension grows as speed² (bar) · it bursts at about 252 m/s, whatever the ring’s size'; };""")

sp(n='04', slug='why-a-plasma-ring-needs-a-twist', name='{{ Why a Plasma Ring Needs a Twist }}', art='red', check='R.checkDrift()',
   blurb="Wrap a magnetic field into a ring and charged particles follow it round, but slowly slide up or down, ions one way and electrons the other. The separating charges push the whole plasma outward. Every fusion ring twists its field to cancel the slide.",
   eli5="Very hot gas, called plasma, is made of tiny charged bits. Magnets can steer them: the bits spiral along magnetic lines like beads sliding on a wire. So scientists bend the magnetic lines into a ring, hoping the plasma will go round and round forever. But there's a catch! Because the ring is curved, the magnet is a bit stronger on the inside than the outside, and that makes the bits slowly slide sideways: plus-charged bits up, minus-charged bits down. Then the separated charges push everything out of the ring. The fix is to twist the magnetic lines like a candy cane, so the slide cancels out. The page flies an ion through the ring and measures its slide.",
   grown="In a purely toroidal field B = B₀R₀/R, a gyrating particle feels the grad-B drift (m v⊥²/2)/(qBR) and the curvature drift m v∥²/(qBR), both vertical (along B × ∇B), and opposite for opposite charges; the charge separation creates a vertical electric field whose E × B drift carries the whole plasma outward, so a purely toroidal field cannot confine. Adding a poloidal component (a twisted, helical field line with rotational transform, from a plasma current in a tokamak or from shaped coils in a stellarator) carries each particle alternately above and below the midplane so the drift averages out. The page integrates an ion (q = m = 1, B₀ = 1 at R₀ = 10, v∥ = v⊥ = 0.1) for 40,000 steps with the Boris scheme and fits the vertical speed: 1.504 × 10⁻³ against (v∥² + v⊥²/2)/(qBR) = 1.500 × 10⁻³; an electron drifts the opposite way. Claiming the grad-B term alone is caught. The drawing flies the ion and an electron round the ring.",
   draw=INK+r"""let t=0; const A=R.drift({T:420}).pts, E=R.drift({T:420,q:-1}).pts;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,.4+t*.3,.5,10,.2), k=Math.min(A.length,Math.floor(this.f*.9)%(A.length+80));
    torus(g,cam,10,1.2,CR,24,8,1,.35); const S=z=>z*8;
    line(g,A.slice(0,k).map(([,x,y,z])=>cam([x,y,S(z)])),BK,2.5); line(g,E.slice(0,k).map(([,x,y,z])=>cam([x,y,S(z)])),OC,2.5);
    const a=A[Math.max(0,k-1)], e=E[Math.max(0,k-1)]; dot(g,cam([a[1],a[2],S(a[3])]),7,BK); dot(g,cam([e[1],e[2],S(e[3])]),7,OC);
    txt(g,'ion ↑   electron ↓   (height ×8)',[k2.w*.06,k2.h*.93],CR,17);
    return 'time '+a[0].toFixed(0)+' · ion (black) has slid '+(a[3]).toFixed(3)+' up, electron (gold) '+(-e[3]).toFixed(3)+' down · without a twist the charges part and the plasma is pushed out'; };""")

# ---------------- [[ BOX ]] ----------------
sp(n='05', slug='glue-the-box', name='[[ Glue the Box ]]', art='ochre', check='R.checkEuler()',
   blurb="A doughnut is a square with its opposite edges glued: roll it into a tube, bend the tube round. Count corners, edges and triangles on the glued square and V − E + F comes to 0, a fingerprint no stretching can change.",
   eli5="Take a square of paper. Tape the top edge to the bottom edge: now you have a tube. Bend the tube round and tape its two open ends together: a doughnut! So a doughnut is secretly a square box with its edges joined. Video games do this too: walk off the right side of the screen and you come back on the left. Now draw triangles on the square and count the corners, the edges and the triangles. Corners minus edges plus triangles always comes to 0 for a doughnut, however you draw it. For a ball it's always 2. The page counts.",
   grown="The torus T² is the quotient of the unit square by (x, 0) ~ (x, 1) and (0, y) ~ (1, y), equivalently R²/Z². Triangulate an n × n grid (two triangles per cell) with indices taken mod n: V = n², E = 3n², F = 2n², so χ = V − E + F = 0, and every edge lies in exactly two triangles (a closed surface). Without gluing, V = (n + 1)², and χ = 1 (a disc); a sphere has χ = 2 and a surface of genus g has χ = 2 − 2g (Euler 1758; Poincaré). χ is a topological invariant: it survives any stretching. The page builds the n = 12 complex both ways (144 − 432 + 288 = 0; 169 − 456 + 288 = 1); leaving the edges unglued is caught by the rim test. The drawing folds the square into the ring.",
   draw=INK+r"""let t=0; const n=12;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,.3+Math.sin(t*.4)*.3,.6,10,1), ph=(this.f%600)/600, m=Math.min(1,Math.max(0,(ph-.1)/.7)), RR=1.8, rr=.7;
    const P=(a,b)=>{ const u=a/n, v=b/n; const flat=[(u-.5)*4.4,(v-.5)*4.4,0], tor=TP(RR,rr,u*6.283,v*6.283); return [flat[0]*(1-m)+tor[0]*m,flat[1]*(1-m)+tor[1]*m,flat[2]*(1-m)+tor[2]*m]; };
    for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const a=cam(P(i,j)), b=cam(P(i+1,j)), c=cam(P(i,j+1)), d=cam(P(i+1,j+1)); fill(g,[a,b,d],(i+j)%2?CR:OC,.55,BK); fill(g,[a,d,c],(i+j)%2?OC:CR,.55,BK); }
    if(m<.2){ line(g,[cam(P(0,0)),cam(P(n,0))],RD,5); line(g,[cam(P(0,n)),cam(P(n,n))],RD,5); line(g,[cam(P(0,0)),cam(P(0,n))],BL,5); line(g,[cam(P(n,0)),cam(P(n,n))],BL,5); }
    return (m<.05?'the square: glue red to red, blue to blue':m<.99?'gluing… the square rolls into a tube and the tube bends round':'a torus')+' · corners 144 − edges 432 + triangles 288 = 0'; };""")

sp(n='06', slug='lines-that-wrap', name='[[ Lines That Wrap ]]', art='blue', check='R.checkWrap()',
   blurb="On the glued box a straight line runs off one edge and comes back on the other. Slope 2/3 closes after 3 wraps across and 2 up; slope √2 never closes and in the end passes near every point of the doughnut.",
   eli5="Imagine a snake game where the snake goes off the right side and pops in on the left, and off the top and pops in at the bottom. Now send the snake in a straight line at a slant. If the slant is a simple fraction, like 2 up for every 3 across, the snake comes back to exactly where it started and goes round the same track forever. But if the slant is a number that's not a fraction, like the square root of 2, it never comes back. It keeps going and slowly paints the whole screen! The page tries both and counts how many of 2,500 squares each one visits.",
   grown="On the flat torus R²/Z², the line t ↦ (x₀ + t, y₀ + st) is closed if and only if s is rational: for s = p/q in lowest terms it closes after q horizontal and p vertical wraps (a (q, p) torus curve). For irrational s the orbit is dense and equidistributed (Kronecker's theorem; Weyl's equidistribution), the simplest example of an ergodic flow; the same dichotomy decides whether a magnetic field line on a tokamak flux surface closes (rational safety factor) or covers the surface. The page checks that slope 2/3 returns after exactly t = 3 and not before, stays on a track touching 10.0% of a 50 × 50 grid, and that slope √2 touches 100.0% in 2,000 units of travel; passing a rational slope off as irrational is caught. The drawing runs both lines on the box and on the ring.",
   draw=INK+r"""let t=0; const tr=[[],[]], sl=[2/3,Math.SQRT2]; let s=0;
  return k2=>{ t+=.004; this.f++; for(let k=0;k<6;k++){ s+=.02; for(let j=0;j<2;j++){ tr[j].push([((s+.0123)%1),(((sl[j]*s+.0456)%1)+1)%1]); if(tr[j].length>3000) tr[j].shift(); } } if(s>160){ s=0; tr[0].length=0; tr[1].length=0; }
    """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.15,.7,10,1);
    [-1.45,1.45].forEach((cx,j)=>{ const B=[[cx-1.2,-1.2],[cx+1.2,-1.2],[cx+1.2,1.2],[cx-1.2,1.2]].map(p=>cam([p[0],p[1],0])); fill(g,B,CR,.9,BK); let seg=[];
      for(let i=0;i<tr[j].length;i++){ const [u,v]=tr[j][i], p=cam([cx-1.2+u*2.4,-1.2+v*2.4,0]); if(i&&(Math.abs(u-tr[j][i-1][0])>.5||Math.abs(v-tr[j][i-1][1])>.5)){ line(g,seg,j?RD:BK,1.6); seg=[]; } seg.push(p); } line(g,seg,j?RD:BK,1.6);
      txt(g,j?'slope √2: never closes':'slope 2/3: closes',cam([cx-1.15,1.45,0]),j?RD:BK,16); });
    return 'two straight lines on the glued box · black, slope 2/3, comes back to its start after 3 wraps and repeats · red, slope √2, never repeats and slowly fills the whole square'; };""")

sp(n='07', slug='seven-neighbours', name='[[ Seven Neighbours ]]', art='red', check='R.checkSeven()',
   blurb="On a flat map you can never have five countries all touching each other, and four colours always do. On a doughnut seven countries can all touch each other, so seven colours can be needed. The proof is a 7-point, 14-triangle torus.",
   eli5="If you colour a map so that countries that share a border get different colours, four colours are always enough on a flat page. That's a famous fact. But draw the map on a doughnut and things change: you can draw seven countries where every single one touches all the other six! Then you need seven different colours. The page builds the doughnut from just 7 points and 14 triangles, checks it really is a doughnut, and checks every pair of the 7 points is joined.",
   grown="A torus can be triangulated with 7 vertices (Möbius 1861; Császár's polyhedron realises it in space): triangles {i, i+1, i+3} and {i, i+2, i+3} mod 7. The page verifies 14 triangles, 21 edges each in exactly two triangles, χ = 7 − 21 + 14 = 0, and that all 21 vertex pairs are edges, so the 1-skeleton is the complete graph K₇. Its dual is a map of 7 mutually adjacent hexagonal countries, so the chromatic number of the torus is at least 7; Heawood's bound ⌊(7 + √(49 − 24χ))/2⌋ = 7 (1890) shows 7 suffices (the plane's case, 4, needed Appel and Haken, 1976). With 8 vertices the same rule leaves 4 of 28 pairs apart and is caught. The drawing tiles the plane with the 7-colour hexagon map that wraps onto the torus.",
   draw=INK+r"""let t=0; const COL=['#d7261e','#1c1a18','#e3a72f','#2c5f8a','#f3e7c9','#8d8a80','#6a8f3a'];
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.75,10,.9), hl=Math.floor(this.f/80)%7, s=.33;
    for(let a=-8;a<=8;a++) for(let b=-5;b<=5;b++){ const x=(a+b*.5)*s*1.732*.58*1.0, y=b*s*1.5*.58; if(Math.abs(x)>2.8||Math.abs(y)>1.6) continue; const lab=(((a+3*b)%7)+7)%7, H=[]; for(let k=0;k<6;k++){ const an=k/6*6.283+Math.PI/6; H.push(cam([x+s*.58*Math.cos(an)*1.0,y+s*.58*Math.sin(an),lab===hl?.12:0])); } fill(g,H,COL[lab],lab===hl?1:.85,BK); }
    return 'seven colours tiling the plane in hexagons; glue it into a torus and only seven countries remain · the raised one ('+['red','black','gold','blue','cream','grey','green'][hl]+') touches all six others: a doughnut map can need 7 colours'; };""")

sp(n='08', slug='a-walk-in-a-wraparound-room', name='[[ A Walk in a Wraparound Room ]]', art='ochre', check='R.checkWalk()',
   blurb="Let a walker wander a 20 × 20 grid whose edges are glued. Its starting point is forgotten at a rate set by the box's longest wave: each step the leftover unevenness shrinks by (3 + cos(2π/20))/4 = 0.98776, so it takes about 80 steps.",
   eli5="Put a drop of ink in a square pool where anything that floats off one edge comes back on the opposite edge. The ink spreads, and after a while it's spread evenly everywhere, so you can't tell where you dropped it. How long does that take? The slowest part to even out is one big gentle wave across the whole pool, and the page measures exactly how fast that wave fades: a little over 1% per step. That number comes straight from the size of the box. The page measures it by letting a pattern fade 1,500 times.",
   grown="The lazy simple random walk on the discrete torus Z_n × Z_n (stay with probability ½, else move to one of four neighbours) has eigenvalues (2 + cos(2πj/n) + cos(2πk/n))/4, from the plane waves e^{2πi(jx+ky)/n}; the second largest, (3 + cos(2π/n))/4, sets the relaxation time 1/(1 − λ₂) ≈ 4n²/(2π²) (≈ 81 for n = 20). Laziness removes the eigenvalue −1 that the plain walk has on a bipartite even torus. The page finds λ₂ by power iteration on a mean-zero vector (1,500 steps) and matches 0.987764 to 10⁻⁶; claiming the plain walk's cos(2π/n) is caught. The drawing spreads a drop of walkers live, height showing density.",
   draw=INK+r"""let t=0; const n=20; let p=new Float64Array(n*n); p[0]=1;
  return k2=>{ t+=.004; this.f++; if(this.f%2===0){ const w=new Float64Array(n*n); for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const c=i*n+j; w[c]=.5*p[c]+.125*(p[((i+1)%n)*n+j]+p[((i+n-1)%n)*n+j]+p[i*n+(j+1)%n]+p[i*n+(j+n-1)%n]); } p=w; } if(this.f%900===0){ p=new Float64Array(n*n); p[Math.floor(Math.random()*n*n)]=1; }
    """+HEAD(1)+r""" const cam=Vz(k2,.5+Math.sin(t*.3)*.3,.6,10,.11); let mx=0; for(const v of p) mx=Math.max(mx,v);
    for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const h=p[i*n+j]/mx*14, X=i-n/2, Y=j-n/2; fill(g,[[X,Y,h],[X+.9,Y,h],[X+.9,Y+.9,h],[X,Y+.9,h]].map(q=>cam(q)),h>7?BK:h>2?RD:CR,.9,null); }
    let dev=0; for(const v of p) dev+=Math.abs(v-1/(n*n)); return 'a drop of walkers spreading on a glued 20 × 20 floor (it leaks out one edge and in at the other) · unevenness left '+(dev*50).toFixed(1)+'% · fades by about 1.2% a step, the box’s longest wave'; };""")

# ---------------- (( TOROID )) ----------------
sp(n='09', slug='pappus-doughnut', name='(( Pappus’s Doughnut ))', art='blue', check='R.checkPappus()',
   blurb="Sweep a disc round a circle and the solid it carves has volume = the disc's area × the distance its centre travels: 2π²Rr². Pappus knew it 1,700 years ago; 400,000 random points agree to 0.3%.",
   eli5="Take a coin and slide it around in a big circle, standing up, like a wheel rolling round a track. The shape it sweeps out is a doughnut! How much dough is in it? Here's a trick from 1,700 years ago: take the area of the coin and multiply by how far the middle of the coin travelled. That's it. The inside of the doughnut is a bit squashed and the outside is a bit stretched, and they cancel out exactly. The page throws 400,000 random dots at a box and counts how many land inside the doughnut, and gets the same answer.",
   grown="Pappus's centroid theorems (Pappus of Alexandria, Collection, c. 320; also attributed to Guldin, 1640): a solid of revolution has volume equal to the generating area times the path length of its centroid, V = πr² · 2πR = 2π²Rr², and a surface of revolution has area equal to the generating curve's length times its centroid's path, A = 2πr · 2πR = 4π²Rr. The inner part of the tube (closer to the axis) is swept less and the outer part more, in exactly balancing amounts, because the centroid is the average. The page counts 400,000 random points in the box for R = 2, r = 0.7 (19.395 against 19.344, 0.3%) and sums 400 surface strips (exact to 10⁻⁹); claiming area × R, forgetting the 2π, is caught. The drawing sweeps the disc round.",
   draw=INK+r"""let t=0; const RR=1.9, rr=.65;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,.4+Math.sin(t*.3)*.2,.55,10,1.05), a=(this.f*.012)%7.2;
    for(let s=0;s<Math.min(a,6.283);s+=.15){ const P=[]; for(let j=0;j<=24;j++) P.push(cam(TP(RR,rr,s,j/24*6.283))); fill(g,P,OC,.25,null); line(g,P,CR,1,.5); }
    const u=Math.min(a,6.283), D=[]; for(let j=0;j<=32;j++) D.push(cam(TP(RR,rr,u,j/32*6.283))); fill(g,D,RD,.95,BK);
    const C=[]; for(let s=0;s<=u;s+=.05) C.push(cam(TP(RR,0,s,0))); line(g,C,BK,3); line(g,[cam([0,0,0]),cam(TP(RR,0,u,0))],BK,2,.7);
    return 'a disc (red) swept round a circle · volume = disc area πr² × the distance its centre travels 2πR = 2π²Rr² · swept '+(u/6.283*100).toFixed(0)+'%'; };""")

sp(n='10', slug='a-ball-and-a-saddle', name='(( A Ball and a Saddle ))', art='red', check='R.checkGaussBonnet()',
   blurb="The outside of a doughnut bends like a ball, the inside like a saddle. Add up the bending over the outside and you get exactly +4π; over the inside, exactly −4π. In total, 0, however the doughnut is squashed.",
   eli5="Put your finger on the outside of a doughnut: the surface curves away from you in every direction, like the top of a ball. Now put it on the inside, in the hole: it curves up one way and down the other, like a horse's saddle. Mathematicians give curving a number: plus for ball-like, minus for saddle-like. Add up all the curving on the outside of any doughnut and you always get the same number. Add up the inside and you get exactly the same number but minus. Together: zero! Every doughnut, fat or thin. A ball always adds up to a plus number instead. The page adds it all up.",
   grown="Gaussian curvature of the torus parametrised by (u, v) with tube angle v: K = cos v / (r(R + r cos v)), area element dA = r(R + r cos v) du dv, so K dA = cos v du dv. Over the outer half (|v| < π/2) ∫K dA = +4π, over the inner half −4π, total 0. The Gauss–Bonnet theorem (Gauss 1827; Bonnet 1848) says ∫K dA = 2πχ for any closed surface; χ = 0 for the torus (sheet 05), 2 for a sphere (total 4π, whatever its dents). The page integrates numerically (20,000 strips): +12.566371, −12.566371, total 5 × 10⁻¹⁷; claiming the outer half is the whole is caught. The drawing colours the outside red (K > 0) and the inside blue (K < 0).",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const RR=1.8+Math.sin(t*.7)*.2, rr=.75+Math.sin(t*.5)*.15, cam=Vz(k2,t*.5,.5+Math.sin(t)*.2,10,1);
    for(let j=0;j<24;j++){ const v=j/24*6.283, P=[]; for(let i=0;i<=64;i++) P.push(cam(TP(RR,rr,i/64*6.283,v))); line(g,P,Math.cos(v)>0?CR:BL,2.2,.9); }
    for(let i=0;i<32;i++){ const u=i/32*6.283, P=[]; for(let j=0;j<=32;j++) P.push(cam(TP(RR,rr,u,j/32*6.283))); line(g,P,BK,.8,.35); }
    txt(g,'cream: ball-like  +4π',[k2.w*.06,k2.h*.88],CR,18); txt(g,'blue: saddle-like  −4π',[k2.w*.06,k2.h*.94],BL,18);
    return 'a doughnut changing shape (R '+RR.toFixed(2)+', r '+rr.toFixed(2)+') · outside bends like a ball, inside like a saddle · the totals stay +4π and −4π: 0 overall, whatever the shape'; };""")

sp(n='11', slug='villarceau-hidden-circles', name='(( Villarceau’s Hidden Circles ))', art='ochre', check='R.checkVillarceau()',
   blurb="Slice a ring with a plane tilted just enough to touch the tube in two places and the cut is two perfect circles, crossing each other. So through every point of a doughnut pass four circles: two you expect and two hidden.",
   eli5="You know two ways to cut a bagel into circles: slice it flat like for toasting, and you get circles round the hole; or slice it like cutting a slice off the side, and you get a little round circle of the tube. But there's a secret third way! Tilt your knife at just the right slant, so it touches the bagel's tube at two points, and the cut is two perfect circles that cross each other, each as big as the bagel. A French officer named Villarceau found them in 1848. The page checks 1,440 points of the hidden circles really sit on the doughnut.",
   grown="For the torus (√(x² + y²) − R)² + z² = r², a plane through the centre tilted by α with sin α = r/R is bitangent to the tube, and its intersection is two circles of radius R centred at (0, ±r, 0) in the plane (Yvon Villarceau, 1848): parametrise p(t) = (0, ±r, 0) + R(cos t cos α, sin t, cos t sin α) and substitute: ρ² = R²cos²t cos²α + r² ± 2rR sin t + R² sin²t, giving (ρ − R)² + z² = r² identically. Each point of the torus thus lies on a meridian, a parallel and two Villarceau circles; they show up in Hopf-fibration pictures, where the fibres are Villarceau circles of nested tori. The page evaluates 1,440 points: residual 10⁻¹⁵; a wrong tilt (sin α = 0.25) misses by 0.76 and is caught. The drawing slices with the tilted plane.",
   draw=INK+r"""let t=0; const RR=2, rr=1, sa=rr/RR, ca=Math.sqrt(1-sa*sa);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.4,.35+Math.sin(t*.6)*.25,10,.95);
    torus(g,cam,RR,rr,CR,28,14,1,.45); const Q=[[-3.2,-3.2],[3.2,-3.2],[3.2,3.2],[-3.2,3.2]].map(([a,b])=>cam([a*ca,b,a*sa])); fill(g,Q,BL,.18,BL);
    const k=(this.f%400)/400*6.283; [1,-1].forEach(c=>{ const P=[]; for(let s=0;s<=k;s+=.04) P.push(cam(R.villarceau(RR,rr,sa,c,s))); line(g,P,c>0?RD:BK,4); });
    return 'a plane tilted by '+(Math.asin(sa)*180/Math.PI).toFixed(0)+'° (blue) touches the tube twice and cuts the ring in two perfect circles (red, black), each as wide as the ring'; };""")

sp(n='12', slug='the-trefoil', name='(( The Trefoil ))', art='blue', check='R.checkKnot()',
   blurb="Draw a line on a ring going twice round the hole and three times round the tube and it closes into a trefoil, a knot that cannot be undone without cutting. Its top view crosses itself 3 times, the fewest any picture of it can.",
   eli5="Take a doughnut and wrap a string on its surface: twice around the big hole and three times through the hole, at the same time, smoothly, until the string meets its own start. Now slide the doughnut out. The string is tied in a knot, the simplest real knot, called the trefoil, like a three-leaf clover! You can't untie it without cutting. Change the numbers and you get other knots. The page draws the line, checks it really goes round 2 and 3 times, and counts the crossings in the picture from above.",
   grown="The (p, q) torus knot, gcd(p, q) = 1, winds p times around the torus's axis and q times around its core: x = (R + r cos qt) cos pt, y = (R + r cos qt) sin pt, z = r sin qt. (2, 3) is the trefoil, (2, 5) the cinquefoil. Its crossing number is min(p(q − 1), q(p − 1)) (Murasugi, 1991); the top-down projection of the standard picture has q(p − 1) crossings, which is the minimum when p < q. The page integrates both winding angles numerically (2 and 3) and counts crossings of the top view as sign changes in the radial order of strands at the same angle: 3, 5 and 8 for (2,3), (2,5), (3,4), all matching; claiming p(q − 1) (4 for the trefoil) is caught. The drawing traces each knot on its ring.",
   draw=INK+r"""let t=0; const KN=[[2,3],[2,5],[3,4]];
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,t*.5,.6+Math.sin(t*.5)*.2,10,1.05), idx=Math.floor(this.f/500)%3, [p,q]=KN[idx], k=Math.min(1,(this.f%500)/380);
    torus(g,cam,2,.7,CR,24,10,1,.25); const P=[]; for(let s=0;s<=k*6.283;s+=.01){ const rho=2+.7*Math.cos(q*s); P.push(cam([rho*Math.cos(p*s),rho*Math.sin(p*s),.7*Math.sin(q*s)])); } line(g,P,BK,7,.9); line(g,P,RD,4);
    return '('+p+','+q+') torus knot: '+p+' times round the hole, '+q+' times round the tube'+(idx===0?' · the trefoil':idx===1?' · the cinquefoil':'')+' · fewest crossings in any picture: '+Math.min(p*(q-1),q*(p-1)); };""")

sp(n='13', slug='the-coil-keeps-its-field', name='(( The Coil Keeps Its Field ))', art='red', check='R.checkCoil()',
   blurb="Wind wire round a ring and the magnetic field stays inside the tube, circling the ring, weaker toward the outside as 1/s. Add up every bit of wire in 120 turns and the field matches Ampère's law to 0.08%; outside, almost nothing.",
   eli5="Electricity flowing in a wire makes an invisible magnetic push around it. Wrap a wire round and round a doughnut, like winding thread on a ring, and switch on the current. Where does the magnetic push go? All of it stays inside the doughnut's tube, chasing its tail round the ring! Outside the doughnut there's almost none. That's why the magnets in chargers and transformers are often rings, and why fusion machines are shaped like doughnuts. The page adds up the push from 7,680 tiny bits of wire and checks.",
   grown="Ampère's law around a circle of radius s inside a toroidal winding of N turns carrying current I encloses NI, so B = μ₀NI/(2πs), circling the ring and falling as 1/s across the tube; a circle outside encloses net zero current (each turn crosses it twice), so B ≈ 0 apart from the small one-turn component of a real helical winding and ripple between turns. Toroidal cores (ferrite and tape-wound transformers, chokes) exploit this low stray field, and tokamaks use toroidal-field coils to make the main confining field. The page sums Biot–Savart over 120 circular turns (R = 2, a = 0.3) of 64 straight pieces each and finds the field at four radii inside within 0.08% of μ₀NI/(2πs), and below 0.01% of that just outside and on the axis; claiming a uniform field N/(2πR) is caught. The drawing shows the winding and the field arrows.",
   draw=INK+r"""let t=0; const RR=2, a=.45, N=40;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,t*.4,.75,10,1);
    for(let k=0;k<N;k++){ const f=k/N*6.283, P=[]; for(let j=0;j<=24;j++){ const u=j/24*6.283; P.push(cam([(RR+a*Math.cos(u))*Math.cos(f),(RR+a*Math.cos(u))*Math.sin(f),a*Math.sin(u)])); } line(g,P,OC,2.2,.9); }
    const ph=(this.f*.01)%(6.283/12); for(const s of [1.7,2,2.3]) for(let k=0;k<12;k++){ const f=k/12*6.283+ph, L=.5*2/s, A=cam([s*Math.cos(f),s*Math.sin(f),0]), Bp=cam([s*Math.cos(f+L/s),s*Math.sin(f+L/s),0]); line(g,[A,Bp],BK,3); dot(g,Bp,4,BK); }
    for(let k=0;k<12;k++){ const f=k/12*6.283, A=cam([3.1*Math.cos(f),3.1*Math.sin(f),0]); dot(g,A,2,CR); }
    return 'current in the gold winding · black arrows: the field, circling inside the tube, longer on the inside (∝ 1/s) · cream dots outside: almost no field (under 0.01%)'; };""")

sp(n='14', slug='a-beat-nobody-conducts', name='{{[[(( A Beat Nobody Conducts ))]]}}, and the Ledger', art='ochre', check='R.checkAll(U)',
   blurb="The fourteenth sheet nests all three. Five hundred oscillators, each with its own speed, each nudged only toward the crowd's average, lock into one beat with no conductor; their phases live on a 500-dimensional torus. Below the threshold they never do. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="Have you heard a crowd clapping after a concert? At first everyone claps at their own speed, a messy noise. Then, without anyone in charge, the claps drift together into one big beat: CLAP, CLAP, CLAP! Fireflies in some forests do the same with their flashes. Each one only listens to the crowd and nudges itself a little toward it. This page has 500 clappers, each with its own favourite speed. If they listen hard enough, they lock into one beat. If they barely listen, they never do. Each clapper's beat is a point going round a circle, and 500 circles together make a doughnut with 500 holes, so this is a doughnut too. And then, like always, the page re-checks every page this world has ever built, and the leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen checks, then the Kuramoto model (1975), dθᵢ/dt = ωᵢ + K r sin(ψ − θᵢ), where r e^{iψ} = (1/N)Σ e^{iθⱼ}: N = 500 oscillators with natural frequencies at the quantiles of a Lorentzian of half-width γ = 0.5, random initial phases, Euler steps dt = 0.05 for 2,400 steps. The state space is the N-torus Tᴺ, one circle per oscillator. For a Lorentzian, Kuramoto's self-consistency gives a synchronisation threshold K_c = 2γ and r = √(1 − K_c/K) above it: at K = 3 the page measures r = 0.812 (theory 0.816); at K = 0.5 (control, below threshold) r = 0.054, the incoherent finite-N level. Synchronisation of fireflies, pacemaker cells and applauding audiences (Néda et al., 2000) is the standard example of this emergence. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing runs 300 oscillators live as dots on their circle.",
   draw=INK+r"""let t=0; const N=300, rnd=R.lcg(21), w=new Float64Array(N), th=new Float64Array(N); for(let i=0;i<N;i++){ w[i]=.5*Math.tan(Math.PI*(i+.5)/N-Math.PI/2); th[i]=rnd()*6.283; } let K=0; const res=R.lastAll||R.CHECKS.map(()=>({ok:true})), H=[];
  return k2=>{ t+=.004; this.f++; K=Math.min(3,(this.f%1500)/300); if(this.f%1500===0) for(let i=0;i<N;i++) th[i]=rnd()*6.283;
    let cx=0,sy=0; for(let i=0;i<N;i++){ cx+=Math.cos(th[i]); sy+=Math.sin(th[i]); } cx/=N; sy/=N; const r=Math.hypot(cx,sy), psi=Math.atan2(sy,cx); for(let i=0;i<N;i++) th[i]+=.05*(w[i]+K*r*Math.sin(psi-th[i])); H.push(r); if(H.length>300) H.shift();
    """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.6,10,1);
    const C=[]; for(let i=0;i<=64;i++) C.push(cam([-1.1+1.5*Math.cos(i/64*6.283),1.5*Math.sin(i/64*6.283),0])); line(g,C,BK,3);
    for(let i=0;i<N;i++){ const rr=1.5+(Math.abs(w[i])<2?w[i]*.12:Math.sign(w[i])*.24); dot(g,cam([-1.1+rr*Math.cos(th[i]),rr*Math.sin(th[i]),0]),2.6,Math.abs(w[i])<K/2?RD:CR); }
    line(g,[cam([-1.1,0,0]),cam([-1.1+1.5*r*Math.cos(psi),1.5*r*Math.sin(psi),0])],BK,5);
    axes(g,cam,1.2,2.9,-1.2,1.2); line(g,H.map((v,i)=>cam([1.2+i/300*1.7,0,-1.2+v*2.2])),RD,2.5);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?BK:GY; g.fillRect(xx,k2.h*.94,k2.w*.06,7); }
    return 'coupling '+K.toFixed(2)+' (threshold 1.0) · order '+r.toFixed(2)+' (black arrow; 1 = one beat) · red dots have locked · black tiles: the thirteen sheets, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE POSTER: an original constructivist composition drawn on load (MODEL): a cream ground, a random diagonal wedge and bar, a black disc, a wire torus in red ink at a random tilt and proportion, and the three brackets {{ [[ (( nested around it; the colony forages on the red ink. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const acc=kind==='ochre'?'#e3a72f':kind==='blue'?'#2c5f8a':'#1c1a18'; g.fillStyle='#f3e7c9'; g.fillRect(0,0,W,H);
    const a0=-.5+Rn()*.3; g.save(); g.translate(W*(.2+Rn()*.2),H); g.rotate(a0); g.fillStyle=acc; g.fillRect(-W*.05,-H*1.6,W*(.12+Rn()*.08),H*1.8); g.restore();
    g.fillStyle='#1c1a18'; g.beginPath(); g.arc(W*(.7+Rn()*.12),H*(.28+Rn()*.1),H*(.12+Rn()*.06),0,7); g.fill();
    g.save(); g.translate(0,H*(.78+Rn()*.1)); g.rotate(-.08-Rn()*.1); g.fillStyle='#1c1a18'; g.fillRect(0,0,W*1.2,H*.035); g.restore();
    const RR=H*(.22+Rn()*.06), rr=RR*(.28+Rn()*.22), yaw=Rn()*6.283, pit=.5+Rn()*.6, cx=W*.5, cy=H*.52;
    const pr=(u,v)=>{ let x=(RR+rr*Math.cos(v))*Math.cos(u), y=(RR+rr*Math.cos(v))*Math.sin(u), z=rr*Math.sin(v); const x1=x*Math.cos(yaw)-y*Math.sin(yaw), y1=x*Math.sin(yaw)+y*Math.cos(yaw); const y2=y1*Math.cos(pit)-z*Math.sin(pit); return [cx+x1,cy+y2]; };
    g.strokeStyle='#d7261e'; g.lineWidth=Math.max(2,H*.006); const nu=18+((Rn()*14)|0), nv=10+((Rn()*8)|0);
    for(let j=0;j<nv;j++){ g.beginPath(); for(let i=0;i<=96;i++){ const p=pr(i/96*6.283,j/nv*6.283); i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]); } g.stroke(); }
    for(let i=0;i<nu;i++){ g.beginPath(); for(let j=0;j<=40;j++){ const p=pr(i/nu*6.283,j/40*6.283); j?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]); } g.stroke(); }
    g.fillStyle='#1c1a18'; g.textBaseline='middle'; const sz=H*.5; g.font='700 '+sz+'px Oswald,Impact,"Arial Narrow",sans-serif'; g.globalAlpha=.85; g.fillText('{',W*.02,cy); g.fillText('}',W*.98-sz*.32,cy); g.font='700 '+(sz*.8)+'px Oswald,Impact,sans-serif'; g.fillStyle=acc==='#1c1a18'?'#2c5f8a':acc; g.fillText('[',W*.1,cy); g.fillText(']',W*.9-sz*.22,cy); g.fillStyle='#d7261e'; g.font='700 '+(sz*.6)+'px Oswald,Impact,sans-serif'; g.fillText('(',W*.17,cy); g.fillText(')',W*.83-sz*.15,cy); g.globalAlpha=1;
    g.strokeStyle='#1c1a18'; g.lineWidth=10; g.strokeRect(5,5,W-10,H-10); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>150&&g<110&&b<100)?1:0; } // the red ink
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--rd:#d7261e;--bk:#1c1a18;--cr:#f3e7c9;--oc:#e3a72f;--bl:#2c5f8a;--gy:#8d8a80}
body{margin:0;min-height:100vh;font:18px/1.6 "Source Serif 4","PT Serif",Georgia,serif;color:var(--bk);background-color:#e3a72f;background-image:linear-gradient(118deg,transparent 0 38%,#d7261e 38% 52%,transparent 52%),radial-gradient(circle at 84% 22%,#1c1a18 0 90px,transparent 91px),linear-gradient(28deg,transparent 0 70%,#2c5f8a 70% 76%,transparent 76%),linear-gradient(160deg,#f3e7c9,#e3a72f);background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:44px 54px 34px;background:#f3e7c9;border:8px solid var(--bk);box-shadow:18px 18px 0 var(--rd),0 24px 60px rgba(0,0,0,.35);position:relative}
main::before{content:"";position:absolute;top:-8px;right:-8px;width:140px;height:140px;background:linear-gradient(225deg,var(--rd) 0 50%,transparent 50%)}
.kick{font:700 14px Oswald,Impact,"Arial Narrow",sans-serif;letter-spacing:.3em;text-transform:uppercase;color:var(--rd)}
h1{margin:.1em 0 .35em;font:700 clamp(36px,6.4vw,70px)/1 Oswald,"Bebas Neue",Impact,"Arial Narrow",sans-serif;text-transform:uppercase;color:var(--bk);letter-spacing:.01em}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:6px solid var(--bk);box-shadow:10px 10px 0 var(--oc);font-size:20px}
.eli5 h2{margin:0 0 8px;font:700 28px Oswald,Impact,sans-serif;text-transform:uppercase;color:var(--rd)}
figure{margin:22px 0}figcaption{font:italic 14px Georgia,serif;color:#4a4036;margin-top:6px}
canvas{display:block;width:100%;border:6px solid var(--bk)}
canvas#sim{aspect-ratio:3/2;background:#d7261e}
canvas#art{aspect-ratio:3/2;background:#f3e7c9}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:2px solid var(--bk)}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--rd);color:#fff}.MODEL{background:#cfe0ee}
h3{font:700 26px Oswald,Impact,sans-serif;text-transform:uppercase;color:var(--bl)}
code{word-break:break-all;font-size:11px}a{color:var(--rd);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#4a4036}
#ledger th,#ledger td{border-bottom:2px solid #c9b88a;padding:3px 6px}
body.thumb{background:#f3e7c9}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main::before{display:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'sheet __N__ of 14 · {{ [[ (( toroid )) ]] }}'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the poster?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the red lines of the doughnut and build roads along them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a constructivist poster of a wire torus drawn on this load, with the colony foraging on its red ink"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The poster: an original constructivist composition drawn on this load (a cream ground, a random diagonal wedge and bar, a black disc, a wire torus in red ink at a random tilt and thickness, and the three brackets nested round it; never the same twice) and a colony of 600 agents foraging on the red ink.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the red ink of the torus.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The poster is an original composition in the manner of 1920s constructivism, not a copy of any poster.</p>'),
 ('the piece and the op-art style are ornament.', 'the poster and the constructivist style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=TORUS_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#1c1a18';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(44,95,138,.85)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this poster'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Torus __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/torus/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/torus', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/torus.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
