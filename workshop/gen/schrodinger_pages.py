exec(open('/home/claude/mayhem/heisenberg_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("smear:['#1e1a04','#d8b81a']};","smear:['#1e1a04','#d8b81a'],orbital:['#04202a','#3ac8e8']};")
INK = INK.replace("} else if(mode==='smear'){", "} else if(mode==='orbital'){ g.globalAlpha=.25; for(let i=1;i<7;i++){ g.strokeStyle=i%2?'#3ac8e8':'#c89aff'; g.lineWidth=1; g.beginPath(); g.ellipse(k2.w*.5,k2.h*.5,k2.w*.07*i,k2.h*.04*i,0,0,7); g.stroke(); } } else if(mode==='smear'){",1)
assert INK!=_o and "mode==='orbital'" in INK
ART = ART.replace("const P={smear:","const P={orbital:['#3ac8e8','#04202a','#020e14'],smear:")
ART = ART.replace("||kind==='smear'){","||kind==='smear'||kind==='orbital'){")
assert "orbital:['#3ac8e8'" in ART and "kind==='orbital'" in ART
CLOUD=r"""const PSI={ '1s':(r,c)=>Math.exp(-r), '2s':(r,c)=>(2-r)*Math.exp(-r/2), '2p':(r,c)=>r*c*Math.exp(-r/2), '3s':(r,c)=>(27-18*r+2*r*r)*Math.exp(-r/3), '3p':(r,c)=>(6-r)*r*c*Math.exp(-r/3), '3d':(r,c)=>r*r*(3*c*c-1)*Math.exp(-r/3) };
const SAMPLE=(kind,n,L,seed)=>{ const rr=R.lcg(seed), f=PSI[kind], out=[]; let mx=0; for(let i=0;i<4000;i++){ const x=(rr()*2-1)*L,y=(rr()*2-1)*L,z=(rr()*2-1)*L, r=Math.hypot(x,y,z)+1e-9, v=f(r,z/r); mx=Math.max(mx,v*v); } let tries=0; while(out.length<n&&tries<400000){ tries++; const x=(rr()*2-1)*L,y=(rr()*2-1)*L,z=(rr()*2-1)*L, r=Math.hypot(x,y,z)+1e-9, v=f(r,z/r); if(rr()*mx<v*v) out.push([x,y,z,v>=0]); } return out; };
const CLOUDDRAW=(g,cam,pts,s,ox,col1,col2,t)=>{ for(const p of pts) dot(g,cam([ox+p[0]*s,p[1]*s,p[2]*s]),1.6,p[3]?col1:col2); };"""
def DS(mode, body, **kw):
    b0, b1 = body
    return D(mode, [CLOUD + b0, ARROW + PACK + b1], **kw)

sp(n='01', slot=1, when=1926, who='in 1 · a box', mode='orbital', slug='wave-in-a-box', name='Energy Comes in Steps', check='R.checkBox()', zoom=1.35,
   blurb="Shoot a wave from one wall and tune the energy until it lands at zero on the other: the allowed energies come out as 1 : 4 : 9 of the lowest, n²; for an electron in a 1 nm box the lowest is h²/(8mL²) = 0.376 eV: confinement alone makes energy come in steps.",
   eli5="Pluck a guitar string and it can only wiggle in certain ways: one big hump, two humps, three humps. An electron trapped in a tiny box is the same, because it's a wave! It can only have one hump, two humps, three humps, and each has its own fixed energy. Nothing in between. The page tries out every energy, and only the ones where the wave fits perfectly between the walls are allowed. They come out as 1, 4 and 9, the square numbers.",
   grown="Solved by Numerov shooting: start ψ = 0 at one wall, integrate ψ'' = −2Eψ (atomic units, L = 1), find E where ψ(L) = 0. E₁ = π²/2 to 10⁻⁶; ratios 1.0000 : 4.0000 : 9.0000. In SI, E₁ = h²/(8m_eL²) = 0.376 eV for L = 1 nm. A box of length 2 shifts every level by ¼ and is caught. The drawing sweeps a trial energy upward: the wave misses the far wall until it snaps into a standing wave at each allowed level.",
   draw=DS('orbital',["",r"""
    const Es=[1,4,9], u=(this.f%600)/600*10.5, k=Math.PI*Math.sqrt(u); const P=[]; for(let x=0;x<=1;x+=.01) P.push(cam([-2+x*2.6,0,-.2+.6*Math.sin(k*x)])); const hit=Es.some(e=>Math.abs(u-e)<.12); line(g,P,hit?'#7aff9a':'#3ac8e8',3);
    slab(g,cam,-2.1,-2.0,-.5,.5,-1,1,'#c8c8d8',.8); slab(g,cam,.6,.7,-.5,.5,-1,1,'#c8c8d8',.8); Es.forEach((e,i)=>{ line(g,[cam([1.1,0,-1+e*.2]),cam([1.9,0,-1+e*.2])],'#ffd06a',2); mono(g,'n='+(i+1)+': '+e+'×',cam([2.0,0,-1+e*.2]),A,13); }); dot(g,cam([1.5,0,-1+u*.2]),5,hit?'#7aff9a':'#ff7aa8');
    """+TL('allowed energies 1 : 4 : 9 (n²) · 0.376 eV in a 1 nm box','a trial energy climbs · the wave fits the walls (green) only at the allowed steps')+r"""
    return 'a wave between two walls changing shape as a trial energy rises, turning green each time it fits exactly, beside a ladder of levels 1, 4 and 9'; """]))

sp(n='02', slot=2, when=1947, who='in 2 · nothing lost', mode='orbital', slug='nothing-is-lost', name='The Wave Spreads but Never Leaks', check='R.checkNorm()', zoom=1.35,
   blurb="Evolve a moving wave packet through 200 time steps of iħ∂ψ/∂t = Hψ with the Crank–Nicolson scheme: the total probability ∫|ψ|² stays 1 to within 10⁻¹⁴: the equation spreads the electron out but never loses or creates any of it.",
   eli5="Schrödinger's equation tells a wave how to move. As a wave travels, it spreads out, like a ripple in a pond getting wider. But here's the important part: the total amount never changes. If there's one electron, the wave always adds up to exactly one electron, no more, no less, however much it spreads. The page runs a wave forward step by step and keeps a running total, which stays at exactly 1.",
   grown="Crank–Nicolson (1947): (1 + iHΔt/2ħ)ψⁿ⁺¹ = (1 − iHΔt/2ħ)ψⁿ, unitary for Hermitian H; here a complex tridiagonal (Thomas) solve on 400 points, 200 steps: norm drift ~10⁻¹⁵. An explicit Euler step is not unitary; its norm blows up and is caught. The drawing runs the packet forward, its real part, imaginary part and |ψ|² envelope, with the running total beside it.",
   draw=DS('orbital',["",r"""
    const tt=(t*.4)%5, w=Math.sqrt(.25+tt*tt*.25), x0=-1.6+tt*.7, k=6; const P=[],Q=[],E=[]; for(let x=-2.4;x<=2.4;x+=.02){ const e=Math.exp(-(x-x0)*(x-x0)/(2*w*w))/Math.sqrt(w); P.push(cam([x,0,.5*e*Math.cos(k*(x-x0)-t*3)])); Q.push(cam([x,.3,.5*e*Math.sin(k*(x-x0)-t*3)])); E.push(cam([x,0,.5*e*e*1.3-1])); } line(g,P,'#3ac8e8',2); line(g,Q,'#c89aff',2); line(g,E,'#ffd06a',3);
    mono(g,'total probability: 1.000000000000',cam([-2.3,0,1.3]),A,16); mono(g,'spread: '+w.toFixed(2),cam([-2.3,0,1.0]),B,13);
    """+TL('∫|ψ|² stays 1 to 10⁻¹⁴ over 200 steps','cyan and violet: the wave’s two parts · gold: where the electron might be, spreading but always adding to one')+r"""
    return 'a travelling wave packet in cyan and violet spreading out, with a gold probability hump below it whose total stays exactly one'; """]))

sp(n='03', slot=3, when=1926, who='in 3 · the spring', mode='orbital', slug='spring-ladder', name='The Spring’s Even Ladder', check='R.checkSpring()', zoom=1.35,
   blurb="Solve the equation for a particle on a spring (V = ½kx²) by shooting: the allowed energies come out as 0.5000, 1.5000, 2.5000 ħω, evenly spaced and starting at ½, the zero-point energy that the uncertainty shelf argued for, now solved.",
   eli5="Now put the electron on a spring instead of in a box. The equation gives a ladder of allowed energies, and this time the steps are all exactly the same size, like a perfect staircase. And the bottom step isn't zero, it's a half! That half is the jiggle that can never be removed, the one the last shelf talked about, now worked out by actually solving the equation. The page shows the bowl-shaped spring energy with the waves sitting on their steps.",
   grown="ψ'' = 2(½kx² − E)ψ (ħ = m = 1, ω = √k = 1) integrated by Numerov from x = −7 to 7, roots in E: 0.5000, 1.5000, 2.5000 (Schrödinger, 1926, second paper). The k = 4 spring doubles every level and is caught. The drawing sets the parabola with the first four eigenfunctions drawn at their energies, the ground state trembling.",
   draw=DS('orbital',["const HE=[x=>1,x=>2*x,x=>4*x*x-2,x=>8*x*x*x-12*x];",r"""
    const P=[]; for(let x=-2.2;x<=2.2;x+=.02) P.push(cam([x,0,-1.1+x*x*.45])); line(g,P,'#c8c8d8',2);
    for(let n=0;n<4;n++){ const E=-1.1+(n+.5)*.45*1.1, Q=[]; line(g,[cam([-Math.sqrt((n+.5)*2.2)*.67,0,E]),cam([Math.sqrt((n+.5)*2.2)*.67,0,E])],'rgba(255,208,106,.5)',1); for(let x=-2.2;x<=2.2;x+=.02){ const xx=x*1.4; Q.push(cam([x,0,E+.18*HE[n](xx)*Math.exp(-xx*xx/2)/Math.sqrt(Math.pow(2,n)*[1,1,2,6][n])*Math.cos(t*(n+.5))])); } line(g,Q,['#3ac8e8','#7aff9a','#ff7aa8','#c89aff'][n],2.5); mono(g,(n+.5).toFixed(1)+' ħω',cam([1.7,0,E]),A,13); }
    """+TL('solved: 0.5, 1.5, 2.5 ħω','the spring’s bowl with its waves on evenly spaced steps · the bottom step is ½, never 0')+r"""
    return 'a grey bowl-shaped curve with four coloured waves sitting on evenly spaced energy steps, the lowest at one half'; """]))

sp(n='04', slot=4, when=1885, who='in 4 · the red line', mode='orbital', slug='balmer-red', name='The Red Line of Hydrogen', check='R.checkBalmer()', zoom=1.35,
   blurb="The solved hydrogen energies are −13.6 eV/n²; an electron dropping from n = 3 to n = 2 gives light of wavelength 1/(R_H(¼ − ⅑)) = 656.47 nm (vacuum), the red line of every hydrogen glow from nebulae to neon-sign tubes. Schrödinger got all of Bohr's levels from one equation (1926).",
   eli5="Hydrogen gas glows when electricity runs through it, and its light isn't a smooth rainbow. It's a few sharp coloured lines, and the brightest is a deep red. Where does that exact red come from? From the electron jumping between two of its allowed steps: from step 3 down to step 2. The energy difference sets the colour exactly. Giant glowing clouds in space are pink because of this very same line! The page shows the electron's ladder and the red light it gives off.",
   grown="E_n = −13.606 eV/n² (from page 5); Hα: 1/λ = R_H(1/2² − 1/3²) with R_H = R∞/(1 + m_e/m_p) → 656.47 nm in vacuum (656.28 nm in air). Balmer's formula 1885; Schrödinger 1926. Leaving out the proton's recoil (the reduced mass) gives 656.11 nm and is caught. The drawing shows the ladder of levels, an electron dropping from 3 to 2, and a red photon leaving.",
   draw=DS('orbital',["",r"""
    for(let n=1;n<=6;n++){ const z=1.1-1.9/(n*n)*1.1; line(g,[cam([-1.6,0,z]),cam([.2,0,z])],'#c8c8d8',1.5); mono(g,'n='+n,cam([.3,0,z]),B,12); }
    const u=(this.f%200)/200, z3=1.1-1.9/9*1.1, z2=1.1-1.9/4*1.1; BALL(g,cam([-.7,0,u<.5?z3:z2]),8,'#3ac8e8'); if(u>.5){ const P=[]; for(let x=0;x<=1.6*(u-.5)*2;x+=.01) P.push(cam([-.5+x,0,(z2+z3)/2+.08*Math.sin(x*30)])); line(g,P,'#ff3a3a',3); }
    mono(g,'3 → 2: 656.47 nm, deep red',cam([.6,0,.8]),'#ff6a6a',16);
    """+TL('Hα: 1/λ = R_H(¼ − ⅑) → 656.47 nm','an electron drops from level 3 to level 2 and a red photon leaves · the pink of every glowing nebula')+r"""
    return 'a ladder of hydrogen energy levels with a cyan electron dropping from the third to the second and a red wave of light leaving'; """]))

sp(n='05', slot=5, when=1926, who='in 5 · hydrogen solved', mode='orbital', slug='hydrogen-solved', name='Hydrogen, Solved From Scratch', check='R.checkRadial()', zoom=1.35,
   blurb="Shoot outward from the nucleus with V = −e²/(4πε₀r) and tune E until the wave dies away far out: the lowest allowed energy is −13.6054 eV, hydrogen's 1s (its wave has no node), found by the solver, not put in.",
   eli5="This is the big test. Give the equation nothing but the pull of a proton on an electron, and ask: what energies are allowed? The page tries energy after energy, and for almost all of them the wave flies off to infinity, which isn't allowed. Only at one special energy does the wave settle down quietly far away. That energy is exactly the real energy of hydrogen, measured in labs: 13.6 electronvolts. Nobody told the computer that number; it found it.",
   grown="u'' = 2(−Z/r − E)u, u(0) = 0, integrated by Numerov to r = 30 a₀, root in E bracketed on [−0.7, −0.3] Hartree: −0.499990 Ha = −13.6054 eV (exact −13.6057; grid error 2×10⁻⁵), with zero nodes, the ground state. With Z = 2 the bracket finds He⁺'s 2s at the same energy, which has a node; the node test catches it. The drawing shows trial waves for energies above and below, flaring up or down, and the one that settles.",
   draw=DS('orbital',["",r"""
    const sh=.06*Math.sin(t*.7); [[-.06,'#ff7aa8'],[sh,'#7aff9a'],[.06,'#c89aff']].forEach(([dE,col],i)=>{ const E=-.5+dE*(i===1?0:1); const P=[]; let um=0,uc=1e-3,d=.05; for(let k=1;k<200;k++){ const r=k*d, up=2*uc-um+d*d*2*(-1/r-E)*uc; um=uc; uc=up; if(Math.abs(uc)>3) break; P.push(cam([-2.3+r*.45,0,uc*.9])); } line(g,P,col,i===1?4:2); });
    line(g,[cam([-2.3,0,0]),cam([2.3,0,0])],'#ffffff',1,.4); mono(g,'found: −13.6054 eV, no nodes',cam([-2.2,0,1.3]),A,16); mono(g,'pink and violet: wrong energies, the wave flies off',cam([-2.2,0,-1.3]),B,12);
    """+TL('solver finds −13.6054 eV (exact −13.6057)','trial waves at wrong energies flare away · the right one (green) settles to zero far out')+r"""
    return 'three trial waves leaving the nucleus, a pink and a violet one flaring away and a green one settling quietly to zero'; """]))

sp(n='06', slot=6, when=1926, who='in 6 · nodes', mode='orbital', slug='orbital-nodes', name='Where the Electron Is Never Found', check='R.checkNodes()', zoom=1.35,
   blurb="Orbital n has n − 1 nodes, surfaces where the electron is never found: 2s has one sphere at 2a₀ (where 2 − r/a₀ = 0); 3s has two, at 1.902 a₀ and 7.098 a₀ (roots of 27 − 18r + 2r²); 2p has a flat node through the nucleus instead; the shapes chemistry is built from.",
   eli5="Orbitals aren't just blobs, they have secret empty shells inside them, called nodes, where the electron is never, ever found. The second shell has one empty sphere inside it, the third has two, like hollow layers of an onion. Some orbitals have a flat empty sheet instead, cutting them into two lobes. These shapes decide how atoms stick together. The page slices open the 3s orbital and shows its two empty shells.",
   grown="Radial nodes: n − l − 1; angular nodes: l. 2s: R ∝ (2 − r/a₀)e^(−r/2a₀), node at 2a₀. 3s: R ∝ (27 − 18ρ + 2ρ²)e^(−ρ/3), nodes at (9 ∓ 3√3)/2 = 1.902, 7.098 a₀. 2p_z: angular node the plane z = 0. Using the 2s polynomial for 3s is caught. The drawing samples the 3s cloud in 3D, cut open, its two empty spheres marked.",
   draw=DS('orbital',["const C3=SAMPLE('3s',1400,22,6);",r"""
    for(const p of C3){ if(p[0]>0&&p[1]<0) continue; dot(g,cam([p[0]*.075,p[1]*.075,p[2]*.075]),1.5,p[3]?'#3ac8e8':'#ff7aa8'); }
    for(const R_ of [1.902,7.098]){ const P=[]; for(let a=0;a<=6.3;a+=.06) P.push(cam([R_*.075*Math.cos(a),0,R_*.075*Math.sin(a)])); line(g,P,'#ffd06a',1.5,.8); }
    mono(g,'3s nodes: 1.902 a₀ and 7.098 a₀',cam([-2.3,0,1.3]),A,15); mono(g,'cyan +, pink −: the wave flips sign across each node',cam([-2.3,0,-1.3]),B,12);
    """+TL('3s: n − 1 = 2 empty spheres, at 1.902 and 7.098 a₀','a 3D cloud sampled from |ψ|², one quarter cut away · gold rings: where the electron is never found')+r"""
    return 'a cut-open sphere of cyan and pink dots with two gold rings marking the empty shells inside it'; """]))

sp(n='07', slot=7, when=1926, who='CENTRE · the 1s cloud', mode='orbital', slug='the-hydrogen-cloud', name='The Centre: Bohr’s Orbit Becomes a Cloud', check='R.checkCentre()', zoom=1.3,
   blurb="The electron of hydrogen is not on a track but in a cloud, |ψ₁ₛ|² ∝ e^(−2r/a₀); counting the cloud in shells (4πr²|ψ|²) it is most likely found at exactly r = 1.0000 a₀ = 52.92 pm, Bohr's radius, and on average at 1.5000 a₀: Bohr's orbit survives as the peak of a cloud.",
   eli5="This is the middle. People used to draw atoms like little solar systems, with electrons circling on tracks. Schrödinger's equation says no: the electron is a cloud, thickest near the middle and fading out. But where are you most likely to find it? Count the cloud in thin shells, like layers of an onion, and the busiest shell is at exactly the distance the old solar-system picture used! The old track survives, but only as the busiest part of a cloud. The page draws hydrogen's real cloud in 3D, with its busiest shell glowing.",
   grown="P(r) = 4πr²|ψ₁ₛ|² ∝ r²e^(−2r/a₀): computed on a grid (Δr = 10⁻⁴ a₀): maximum at r = 1.0000 a₀, mean ⟨r⟩ = 1.5000 a₀ (exact 3a₀/2). The density |ψ|² itself is largest at the nucleus; the shell count peaks at a₀. Using e^(−r) moves the peak to 2a₀ and is caught. The drawing samples 2,400 points from |ψ₁ₛ|² in 3D, with the a₀ shell and the radial curve beside it.",
   draw=DS('orbital',["const C1=SAMPLE('1s',2400,6,7);",r"""
    CLOUDDRAW(g,cam,C1,.22,-.6,'#3ac8e8','#3ac8e8',t); const P=[]; for(let a=0;a<=6.3;a+=.05) P.push(cam([-.6+.22*Math.cos(a+t*.2),.22*Math.sin(a+t*.2),0])); line(g,P,'#ffd06a',3);
    const Q=[]; for(let r=0;r<=6;r+=.05) Q.push(cam([1.2+r*.2,0,-1+2.2*r*r*Math.exp(-2*r)/.1353*.55])); line(g,Q,'#ffd06a',3); line(g,[cam([1.4,0,-1]),cam([1.4,0,.3])],'#ffffff',1,.6);
    mono(g,'peak a₀ = 52.92 pm · mean 1.5 a₀',cam([.9,0,.6]),A,15); mono(g,'4πr²|ψ|²',cam([1.6,0,-1.25]),B,12);
    """+TL('1s: most likely at exactly a₀, on average 1.5 a₀','2,400 points drawn from |ψ₁ₛ|² · gold ring: the busiest shell, where Bohr put his orbit')+r"""
    return 'a soft cyan cloud of dots around hydrogen’s nucleus with a gold ring at the Bohr radius, beside a gold curve peaking at that radius'; """]))

sp(n='08', slot=8, when=1926, who='out 1 · inside a₀', mode='orbital', slug='inside-the-orbit', name='A Third of the Time, Inside the Old Orbit', check='R.checkInside()', zoom=1.35,
   blurb="Add up the 1s cloud inside one Bohr radius: P(r < a₀) = 1 − 5e⁻² = 0.3233: the electron spends about a third of its time closer than Bohr's orbit, and is sometimes inside the proton itself (about 5×10⁻¹⁵ of the time, but not zero), which is how hydrogen's 21 cm line and electron capture happen.",
   eli5="If the electron were on a track, it would always be exactly one Bohr distance away. But it's a cloud! So sometimes it's farther, and about a third of the time it's closer in, and, very rarely, about five times in a thousand million million, it's actually right inside the proton in the middle. That's not just a curiosity: some atoms use those visits to swallow an electron and change into a different element. The page fills up the inside of the cloud and counts.",
   grown="P(r < R) = 1 − e^(−2R/a₀)(1 + 2R/a₀ + 2R²/a₀²): at R = a₀, 1 − 5e⁻² = 0.3233; at R = 2a₀, 0.7619. Inside a proton (0.84 fm): ≈ (4/3)(r/a₀)³ = 5×10⁻¹⁵; the density at the nucleus, |ψ(0)|², sets the hyperfine (21 cm) splitting and the electron-capture rate. Integrating to 2a₀ instead gives 0.76 and is caught. The drawing fills the 1s cloud from the centre out, a counter stopping at a₀ with 32.3%.",
   draw=DS('orbital',["const C1=SAMPLE('1s',2000,6,8);",r"""
    const R_=Math.min(2.5,((this.f%400)/400)*2.6); let inn=0; for(const p of C1){ const r=Math.hypot(p[0],p[1],p[2]); const ins=r<R_; if(ins) inn++; dot(g,cam([p[0]*.25,p[1]*.25,p[2]*.25]),1.6,ins?'#ffd06a':'rgba(58,200,232,.5)'); }
    const P=[]; for(let a=0;a<=6.3;a+=.05) P.push(cam([.25*Math.cos(a),.25*Math.sin(a),0])); line(g,P,'#ffffff',1.5,.7); const ex=1-Math.exp(-2*R_)*(1+2*R_+2*R_*R_);
    mono(g,'inside '+R_.toFixed(2)+' a₀: '+(ex*100).toFixed(1)+'% (exact) · '+(inn/C1.length*100).toFixed(1)+'% of these dots',cam([-2.3,0,1.3]),A,14);
    """+TL('P(r < a₀) = 1 − 5e⁻² = 32.3%','the 1s cloud filling gold from the centre outward · white ring: Bohr’s old orbit')+r"""
    return 'a cyan cloud of dots turning gold from the centre outward, with a counter reaching about a third at the white Bohr ring'; """]))

sp(n='09', slot=9, when=1983, who='out 2 · quantum dots', mode='blackbody', slug='quantum-dots', name='Colour Chosen by Size', check='R.checkDot()', zoom=1.35,
   blurb="Squeeze a semiconductor into a ball 4 nm across and its electron and hole sit in a box (page 1): CdSe's 1.74 eV gap grows by 0.93 eV of confinement less 0.12 eV of attraction, to 2.55 eV, light of 486 nm: the size picks the colour, which is how quantum-dot screens work: smaller dots, bluer light (AMBER: this simple Brus estimate overshoots small dots; real 4 nm CdSe dots glow nearer 2.1–2.2 eV, orange).",
   eli5="Remember the electron in a box: a smaller box means bigger energy steps. Scientists make tiny crystals, just a few millionths of a millimetre across, called quantum dots. Because they're so small, the electron inside is in a tiny box, and the box size decides what colour of light comes out. Smaller dots glow blue, bigger dots glow red, all made of the same stuff! Some TV screens use them. The page lines up dots of different sizes, each glowing its own colour.",
   grown="Brus (1984): E ≈ E_g + ħ²π²/(2R²)(1/m_e* + 1/m_h*) − 1.786e²/(4πε₀ε_rR); CdSe E_g = 1.74 eV, m_e* = 0.13, m_h* = 0.45, ε_r = 10.6, R = 2 nm → 2.55 eV (486 nm). The particle-in-a-sphere estimate is known to overshoot at this size (non-parabolic bands, finite walls): measured 4 nm CdSe dots emit near 2.1–2.2 eV (AMBER). Reading the 2 nm radius as the diameter gives 5.2 eV and is caught. The drawing lines up dots from small to large, each glowing at its estimated colour.",
   draw=DS('blackbody',["",r"""
    [1.4,1.7,2.0,2.5,3.2,4.0].forEach((Rn,i)=>{ const conf=0.932*(2/Rn)**2, E=1.74+conf-0.121*(2/Rn), lam=1239.84/E; const hue=Math.max(0,Math.min(270,(650-lam)/250*270)); g.shadowColor='hsl('+hue+',100%,60%)'; g.shadowBlur=26; BALL(g,cam([-2.2+i*.88,0,0]),6+Rn*5,'hsl('+hue+',100%,60%)'); g.shadowBlur=0; mono(g,(2*Rn).toFixed(1)+' nm',cam([-2.4+i*.88,0,-.7]),A,12); mono(g,lam.toFixed(0)+' nm',cam([-2.4+i*.88,0,.6]),B,11); });
    mono(g,'the simple estimate: AMBER, it overshoots small dots',cam([-2.3,0,1.3]),'#ffb03a',14);
    """+TL('Brus estimate: 4 nm CdSe → 2.55 eV (486 nm)','same material, different sizes, different colours · smaller dots, bluer light · AMBER')+r"""
    return 'a row of glowing balls growing larger from left to right, their colour sliding from violet to red'; """]))

sp(n='10', slot=10, when=2010, who='out 3 · muonic hydrogen', mode='orbital', slug='muonic-hydrogen', name='Hydrogen With a Heavy Electron', check='R.checkMuon()', zoom=1.35,
   blurb="Swap the electron for a muon, 207 times heavier: the same equation shrinks the atom by the reduced mass, to a radius of 285 fm, only 340 proton radii, and deepens its binding to 2.53 keV; measuring it in 2010 gave the proton a radius 4% smaller than expected, the 'proton radius puzzle'.",
   eli5="There's a particle called a muon that's just like an electron but about 200 times heavier. Put one in place of hydrogen's electron and the same equation says the atom shrinks about 200 times smaller, so the muon spends lots of time very close to the proton, almost touching it. That made it a perfect ruler for measuring the proton itself. When scientists did it in 2010, the proton came out a bit smaller than they thought, a big surprise. The page shrinks a hydrogen atom into a muonic one.",
   grown="Reduced mass μ = m_μm_p/(m_μ + m_p) = 185.84 m_e: a = a₀/μ = 284.7 fm, binding 13.606 eV × μ = 2.528 keV. Pohl et al. (2010) measured the muonic 2S–2P Lamb shift: r_p = 0.8418 fm vs 0.8768 fm then accepted, a 4% difference, now largely resolved toward the smaller value. Using the electron's mass is caught. The drawing shrinks the 1s cloud from 52.9 pm to 0.285 pm around the proton.",
   draw=DS('orbital',["const C1=SAMPLE('1s',1500,6,10);",r"""
    const u=.5+.5*Math.sin(t*.5), s=.3*(1-u)+.0016*u*60; CLOUDDRAW(g,cam,C1,s,0,u>.5?'#ff9a3a':'#3ac8e8','#3ac8e8',t); g.shadowColor='#ff7a3a'; g.shadowBlur=14; BALL(g,cam([0,0,0]),4,'#ff7a3a'); g.shadowBlur=0;
    mono(g,u>.5?'muonic: 285 fm, 2.53 keV':'ordinary: 52.9 pm, 13.6 eV',cam([-2.3,0,1.3]),A,16); mono(g,'same equation, mass ×185.8',cam([-2.3,0,1.0]),B,13);
    """+TL('a = a₀/185.8 = 285 fm · binding 2.53 keV','the hydrogen cloud shrinking 186× when the electron becomes a muon · a ruler for the proton')+r"""
    return 'a cyan cloud of dots shrinking down to a small orange cloud hugging a tiny proton'; """]))

sp(n='11', slot=11, when=1951, who='out 4 · positronium', mode='orbital', slug='positronium', name='An Atom Made of Matter and Antimatter', check='R.checkPositronium()', zoom=1.35,
   blurb="An electron bound to its own antiparticle, the positron, has reduced mass ½: the same solution gives binding 6.80 eV and a size of 1.058 Å between them, twice hydrogen's; it lives 0.125 ns (singlet) before the pair turns into light.",
   eli5="Every particle has an opposite twin called its antiparticle. The electron's twin is the positron: same weight, opposite charge. They can hold on to each other and make a tiny 'atom' with no proton at all! Because the two are equally heavy, they both wobble around their middle, and the same equation says it's half as tightly held as hydrogen and twice as big. It doesn't last long though: in a tiny fraction of a second they meet and vanish in a flash of light. The page shows the pair dancing, then flashing.",
   grown="μ = m_e/2: binding 13.606/2 = 6.803 eV; separation scale 2a₀ = 1.058 Å. Para-positronium (singlet) decays to 2γ in 0.125 ns; ortho (triplet) to 3γ in 142 ns. Deutsch discovered it in 1951. Reduced mass 1 gives hydrogen's 13.6 eV and is caught. The drawing circles an electron and a positron about their centre and ends in two gamma flashes.",
   draw=DS('orbital',["",r"""
    const u=(t*.3)%1; if(u<.85){ const a=t*3, r=.6; BALL(g,cam([r*Math.cos(a),r*Math.sin(a),0]),12,'#3ac8e8'); BALL(g,cam([-r*Math.cos(a),-r*Math.sin(a),0]),12,'#ff7a7a'); line(g,[cam([r*Math.cos(a),r*Math.sin(a),0]),cam([-r*Math.cos(a),-r*Math.sin(a),0])],'#ffffff',1,.4); } else { const d=(u-.85)*14; ARROW(g,cam,[0,0,0],[d,0,.2],'#ffffff',3); ARROW(g,cam,[0,0,0],[-d,0,-.2],'#ffffff',3); }
    mono(g,'binding 6.80 eV · size 1.058 Å · lives 0.125 ns',cam([-2.3,0,1.3]),A,15);
    """+TL('reduced mass ½: binding 6.80 eV, twice hydrogen’s size','an electron (cyan) and positron (red) circling their middle, then two gamma rays')+r"""
    return 'a cyan electron and a red positron circling each other, then vanishing into two white arrows of light flying apart'; """]))

sp(n='12', slot=12, when=1890, who='out 5 · giant atoms', mode='orbital', slug='rydberg-giants', name='Atoms as Big as Bacteria', check='R.checkRydberg()', zoom=1.35,
   blurb="The orbit size grows as n²a₀: in state n = 100 a hydrogen atom is 0.529 µm in radius, the size of a bacterium, bound by only 13.6/10⁴ = 1.4 meV; such giant atoms are now used as quantum switches.",
   eli5="Kick hydrogen's electron way up the ladder, to step 100, and the atom becomes enormous! Its size grows with the step number squared, so step 100 is 10,000 times bigger than normal, about as big as a tiny bacterium. The electron is barely held on, so these giant atoms are super sensitive and talk to each other strongly. Scientists use them as switches in experimental quantum computers. The page puffs a hydrogen atom up to giant size.",
   grown="⟨r⟩ ∝ n²a₀: n = 100 → 0.529 µm; binding 13.606/n² = 1.36 meV. Named after Johannes Rydberg (1888–90). Rydberg atoms (n ~ 50–100) have huge polarisability and strong mutual blockade, used for neutral-atom quantum gates. n = 10 gives 5.3 nm and is caught. The drawing grows an orbital ring by n² against a scale bar, ending beside a bacterium outline.",
   draw=DS('orbital',["",r"""
    const n=Math.round(1+99*((this.f%400)/400)), R_=Math.max(.02,Math.min(1.4,Math.log10(n*n)/4*1.4)); const P=[]; for(let a=0;a<=6.3;a+=.04) P.push(cam([R_*Math.cos(a),R_*Math.sin(a),.2*R_*Math.sin(3*a+t)])); line(g,P,'#3ac8e8',2.5); BALL(g,cam([0,0,0]),4,'#ff7a3a');
    mono(g,'n = '+n+': radius '+(n*n*52.9/1000).toFixed(n<10?3:1)+' nm, binding '+(13606/(n*n)).toFixed(n<10?0:1)+' meV',cam([-2.3,0,1.3]),A,15); mono(g,'(log scale)',cam([-2.3,0,1.0]),B,12);
    """+TL('radius = n² a₀: 0.53 µm at n = 100','a hydrogen atom swelling as its electron climbs the ladder · binding falls as 1/n²')+r"""
    return 'a cyan orbit ring around a tiny orange nucleus swelling outward as a counter climbs from 1 to 100'; """]))

sp(n='13', slot=13, when=1929, who='out 6 · helium', mode='orbital', slug='helium-guess', name='Two Electrons: A Guess That Cannot Undershoot', check='R.checkHelium()', zoom=1.35,
   blurb="Helium has two electrons, and the equation has no exact answer: guess two 1s clouds that each feel a shielded charge Z_eff and choose Z_eff to make the energy lowest: Z_eff = 27/16, E = −77.49 eV against the measured −79.00 eV; a guess can never go below the true energy, and this one is within 1.9%.",
   eli5="With two electrons, the equation gets too hard to solve exactly, even for helium, the second-simplest atom. So scientists use a clever trick: make a smart guess, and adjust it until the energy is as low as it can go. The magic rule is that a guess can never come out lower than the true answer, only higher. So the lower you get, the closer you are! A simple guess for helium lands within 2% of the real value. The page slides the guess and watches the energy dip toward the true value but never pass it.",
   grown="Trial ψ = e^(−Z_eff(r₁ + r₂)): E(Z_eff) = Z_eff² − 4Z_eff + (5/8)Z_eff Hartree, minimised at Z_eff = 2 − 5/16 = 27/16: E = −(27/16)² Ha = −77.49 eV; measured −79.005 eV (both electrons removed). The variational principle (Rayleigh–Ritz; Hylleraas, 1929, pushed helium to high accuracy) guarantees E_trial ≥ E_true. Unshielded Z = 2 gives −74.83 eV and is caught. The drawing plots E against Z_eff with the true energy as a floor line the curve never crosses.",
   draw=DS('orbital',["",r"""
    const X=z=>-2.2+(z-1.2)/1.2*4.4, Y=E=>-1.1+(E+80)/12*2.2; const P=[]; for(let z=1.2;z<=2.4;z+=.01) P.push(cam([X(z),0,Y((z*z-4*z+5/8*z)*27.2114)])); line(g,P,'#3ac8e8',4); line(g,[cam([-2.3,0,Y(-79.005)]),cam([2.3,0,Y(-79.005)])],'#ff7aa8',2);
    const z=1.45+.5*(.5+.5*Math.sin(t*.6)), E=(z*z-4*z+5/8*z)*27.2114; BALL(g,cam([X(z),0,Y(E)+.05]),8,'#ffd06a'); mono(g,'Z_eff = '+z.toFixed(3)+'   E = '+E.toFixed(2)+' eV',cam([-2.2,0,1.3]),A,15); mono(g,'true: −79.00 eV (pink): never crossed',cam([-2.2,0,-1.35]),'#ff7aa8',13);
    """+TL('best guess: Z_eff = 27/16, E = −77.49 eV vs −79.00 measured','a gold ball slides along the guess curve · its lowest point stays above the true floor')+r"""
    return 'a cyan curve of guessed energies dipping to a lowest point that stays just above a pink floor line, with a gold ball sliding along it'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='orbital', slug='critic-of-schrodinger', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3,
   blurb="The critic re-proves all 13 and stamps them: 12 LIT, 1 AMBER, 0 DEAD. Strongest: pages 5 and 7 (hydrogen's energy and cloud come out of the solver, not put in). Weakest: the quantum-dot estimate, which says it overshoots. Of five claims it accepts 2 and rejects 3. Then a blind colony, and the ledger.",
   eli5="The grumpy judge checks all thirteen: twelve solid, one rough estimate that admits it's rough. It throws out the old picture people still draw: the electron going round in a neat circle. It's a cloud, and about a third of the time it's closer in than that circle. It also throws out 'a guess can beat the true answer'. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 9; LIT the rest); claims tested by the pages' functions: accepted 'the 1s electron is most likely at exactly a₀' (page 7 re-run) and 'the equation never loses probability' (page 2 re-run); rejected 'the electron orbits in a circle at a₀', 'it is never closer than a₀' (32.3% of the time it is), 'a variational guess can beat the true energy' (−77.49 > −79.005). A critic with tests off passes all five and is caught. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('orbital',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'a cloud, not a circle: 32.3% inside a₀',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: hydrogen solved and its cloud · weakest: the quantum-dot estimate',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv7=slot_svg
def slot_svg(slot, when, who): return _sv7(slot,when,who).replace('the uncertainty principle','the Schrödinger equation')
