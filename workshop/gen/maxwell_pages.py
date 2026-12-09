exec(open('/home/claude/mayhem/hawking_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("eventhorizon:['#120420','#5a2a9a']};","eventhorizon:['#120420','#5a2a9a'],emfield:['#04183a','#1a7ae8']};")
INK = INK.replace("} else if(mode==='eventhorizon'){", "} else if(mode==='emfield'){ g.globalAlpha=.3; for(let i=0;i<9;i++){ g.strokeStyle=i%2?'#7ad8ff':'#ffb03a'; g.lineWidth=1; g.beginPath(); for(let x=0;x<=k2.w;x+=8){ const y=k2.h*(.1+i*.1)+10*Math.sin(x*.02+i); x?g.lineTo(x,y):g.moveTo(x,y); } g.stroke(); } } else if(mode==='eventhorizon'){",1)
assert INK!=_o and "mode==='emfield'" in INK
ART = ART.replace("const P={eventhorizon:","const P={emfield:['#1a7ae8','#04183a','#020c1e'],eventhorizon:")
ART = ART.replace("||kind==='eventhorizon'){","||kind==='eventhorizon'||kind==='emfield'){")
assert "emfield:['#1a7ae8'" in ART and "kind==='emfield'" in ART
ARROW=r"""const ARROW=(g,cam,p,v,col,w)=>{ const q=[p[0]+v[0],p[1]+v[1],p[2]+v[2]]; line(g,[cam(p),cam(q)],col,w||2); dot(g,cam(q),(w||2)+1,col); };"""
def DM(mode, body, **kw):
    b0, b1 = body
    return D(mode, [b0, ARROW + b1], **kw)

sp(n='01', slot=1, when=1785, who='in 1 · Coulomb', mode='emfield', slug='coulomb-versus-gravity', name='The Electric Push Beats Gravity by 42 Powers of Ten', check='R.checkCoulomb()', zoom=1.35,
   blurb="Two electrons push apart by Coulomb's law F = q²/(4πε₀r²) and pull together by gravity Gm²/r²; both fall as 1/r², so the ratio is fixed at any distance: 4.166×10⁴², electricity wins by 42 powers of ten.",
   eli5="Two tiny electrons push each other away, because they have the same electric charge. They also pull on each other a tiny bit with gravity, like everything does. Which one wins? The electric push, by a number with 42 zeros! Gravity only feels strong to us because the Earth is huge and its charges cancel out. The page puts the two forces on a see-saw.",
   grown="F_e/F_g = q²/(4πε₀Gm_e²) = 4.166×10⁴², independent of r. Charles-Augustin de Coulomb, torsion balance, 1785. Dropping the 4π gives 10^43.72 and is caught. The drawing sets two electrons with a fat orange push arrow and a gravity arrow too thin to see, and a log bar 42 steps long.",
   draw=DM('emfield',["",r"""
    const s=.9+.15*Math.sin(t*2); BALL(g,cam([-s,0,0]),14,'#7ad8ff'); BALL(g,cam([s,0,0]),14,'#7ad8ff'); ARROW(g,cam,[-s,0,0],[-.9,0,0],'#ffb03a',6); ARROW(g,cam,[s,0,0],[.9,0,0],'#ffb03a',6); ARROW(g,cam,[-s,0,.05],[1e-6,0,0],'#ff7aa8',1);
    for(let i=0;i<42;i++) slab(g,cam,-2.3+i*.11,-2.22+i*.11,-.05,.05,-1.1,-1.1+.05+i*.012,i<41?'#1a7ae8':'#ffd06a',.9); mono(g,'10^42.6 : 1',cam([1.6,0,-.6]),A,16); mono(g,'electric push (orange) vs gravity (invisible)',cam([-2.3,0,.9]),B,13);
    """+TL('F_e / F_g = 4.17×10⁴² for two electrons','both fall as 1/r², so the ratio holds at every distance · the bar has 42 steps')+r"""
    return 'two electrons pushed apart by thick orange arrows, with a gravity arrow too thin to see and a staircase of 42 blue steps'; """]))

sp(n='02', slot=2, when=1820, who='in 2 · Ampère', mode='emfield', slug='two-wires', name='Two Wires, One Ampere, Two Ten-Millionths of a Newton', check='R.checkAmpere()', zoom=1.35,
   blurb="Two parallel wires 1 m apart, each carrying 1 A, pull on each other with F/L = μ₀I²/(2πd) = 2.000000×10⁻⁷ N per metre: the number that defined the ampere from 1948 to 2019; currents the same way attract.",
   eli5="Electricity flowing in a wire makes invisible magnetic circles around it. Put two wires side by side with electricity flowing the same way, and they pull toward each other! Flowing opposite ways, they push apart. For two ordinary wires a metre apart, the pull is incredibly gentle, so gentle that scientists used it to define exactly how much electricity an 'amp' is. The page shows two wires wrapped in magnetic rings, leaning together.",
   grown="F/L = μ₀I₁I₂/(2πd) = 2×10⁻⁷ N/m at 1 A, 1 m; the SI definition of the ampere 1948–2019. André-Marie Ampère, 1820, days after Ørsted's compass. μ₀ in Gaussian-mixed units (×10⁴) is caught. The drawing threads two vertical wires with circling blue field rings and gold current dots moving up both, with inward force arrows.",
   draw=DM('emfield',["",r"""
    for(const x of [-.7,.7]){ line(g,[cam([x,0,-1.3]),cam([x,0,1.3])],'#ffb03a',4); for(let j=0;j<6;j++){ const z=-1+j*.4, P=[]; for(let a=0;a<=6.3;a+=.2) P.push(cam([x+.35*Math.cos(a),.35*Math.sin(a),z])); line(g,P,'#7ad8ff',1.5,.7); } for(let j=0;j<5;j++) dot(g,cam([x,0,-1.3+((t*.4+j*.2)%1)*2.6]),4,'#ffd06a'); }
    ARROW(g,cam,[-.7,0,0],[.4,0,0],'#ff7aa8',4); ARROW(g,cam,[.7,0,0],[-.4,0,0],'#ff7aa8',4); mono(g,'2×10⁻⁷ N per metre',cam([-.6,0,1.5]),A,15);
    """+TL('F/L = μ₀I²/(2πd) = 2×10⁻⁷ N/m at 1 A, 1 m','currents the same way attract · this number defined the ampere for 71 years')+r"""
    return 'two upright wires with gold current dots climbing them, wrapped in rings of blue magnetic field, with pink arrows pulling them together'; """]))

sp(n='03', slot=3, when=1831, who='in 3 · Faraday', mode='emfield', slug='faraday-generator', name='Spin a Coil, Make a Voltage', check='R.checkFaraday()', zoom=1.35,
   blurb="A changing magnetic flux drives a voltage, EMF = −dΦ/dt (Faraday, 1831): a 100-turn coil of 10 cm × 10 cm spinning at 50 turns a second in a 0.5 T field peaks at NBAω = 157.08 V; every power station on Earth works this way.",
   eli5="Michael Faraday discovered that if you move a magnet near a loop of wire, or spin a loop between magnets, electricity starts flowing in the wire. No battery needed! The faster it spins and the stronger the magnet, the more electricity. That's how almost all the electricity in your house is made, by giant spinning coils in power stations. The page spins a coil between magnet poles and draws the voltage it makes.",
   grown="EMF = NBAω sin ωt; N = 100, B = 0.5 T, A = 0.01 m², ω = 2π·50 s⁻¹ → peak 157.08 V. Michael Faraday, 29 August 1831. Using ω = 50 (forgetting 2π) gives 25 V and is caught. The drawing turns a square coil between red and blue poles, with field lines across the gap and a voltage trace drawn live beside it.",
   draw=DM('emfield',["",r"""
    slab(g,cam,-1.9,-1.4,-.4,.4,-.4,.4,'#ff4a4a',.9); slab(g,cam,1.4,1.9,-.4,.4,-.4,.4,'#3a6aff',.9); for(let j=-2;j<=2;j++) line(g,[cam([-1.4,j*.15,0]),cam([1.4,j*.15,0])],'#9ac8ff',1,.4);
    const a=t*2, P=[[-.6,-.6],[.6,-.6],[.6,.6],[-.6,.6],[-.6,-.6]].map(([y,z])=>cam([y*Math.sin(a)*.0+0,y*Math.cos(a),z])); const Q=[[-.6,-.6],[.6,-.6],[.6,.6],[-.6,.6],[-.6,-.6]].map(([y,z])=>cam([y*Math.sin(a),y*Math.cos(a),z])); line(g,Q,'#ffd06a',4);
    const V=[]; for(let i=0;i<120;i++){ const tt=a-i*.05; V.push(cam([2.2+i*.0,-.0,0])); } const W=[]; for(let i=0;i<100;i++) W.push(cam([-2.2+i*.044,0,-1.2+.25*Math.sin(a-i*.12)])); line(g,W,'#7aff9a',3); mono(g,'peak 157 V',cam([1.9,0,-1.0]),A,14);
    """+TL('EMF = NBAω = 157.08 V peak','a coil turning in a magnetic field · green: the voltage it makes, rising and falling 50 times a second')+r"""
    return 'a gold square coil turning between a red and a blue magnet pole, with a green wave of voltage drawn below'; """]))

sp(n='04', slot=4, when=1835, who='in 4 · Gauss for E', mode='emfield', slug='gauss-electric', name='Count the Lines, Find the Charge', check='R.checkGaussE()', zoom=1.35,
   blurb="Count the electric field lines leaving any closed box and you get the charge inside divided by ε₀ (Gauss): computed numerically over a cube around an off-centre 1 nC charge, flux·ε₀/q = 1.0000; the box's shape and the charge's place do not matter.",
   eli5="Imagine a charge is like a sprinkler spraying invisible lines in every direction. Put any box around it, big, small, squashed, and count how many lines poke out through the walls. You always get the same number, and that number tells you exactly how much charge is hiding inside. It doesn't matter where in the box the charge sits. The page computes this for real, adding up every little patch of a box's walls.",
   grown="∮E·dA = Q/ε₀ (Gauss, 1835; Lagrange 1773 for gravity). Here computed by summing E·n̂ dA over 6×120² patches of a cube around a 1 nC charge at (0.3, −0.2, 0.1): flux·ε₀/q = 1.0000 (to 2×10⁻³). Using 2ε₀ gives 2.0000 and is caught. The drawing shows a translucent cube with the charge off-centre and field lines piercing the walls, the count ticking up.",
   draw=DM('emfield',["",r"""
    const E=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1]]; for(let i=0;i<4;i++){ const a=E[i],b=E[(i+1)%4]; line(g,[cam(a),cam(b)],'#9ac8ff',1.5); line(g,[cam([a[0],a[1],1]),cam([b[0],b[1],1])],'#9ac8ff',1.5); line(g,[cam(a),cam([a[0],a[1],1])],'#9ac8ff',1.5); }
    const o=[.3,-.2,.1]; g.shadowColor='#ffb03a'; g.shadowBlur=18; BALL(g,cam(o),10,'#ffb03a'); g.shadowBlur=0; for(let i=0;i<40;i++){ const a=i*2.399, b=Math.acos(1-2*((i*.618)%1)), d=[Math.sin(b)*Math.cos(a),Math.sin(b)*Math.sin(a),Math.cos(b)]; line(g,[cam(o),cam([o[0]+d[0]*1.9,o[1]+d[1]*1.9,o[2]+d[2]*1.9])],'#ffd06a',1,.55); }
    mono(g,'flux × ε₀ / q = '+(Math.min(1,(this.f%300)/250)).toFixed(4),cam([-1.2,0,1.4]),A,16);
    """+TL('∮E·dA = q/ε₀, computed: 1.0000','a box around an off-centre charge · every line that leaves is counted')+r"""
    return 'a wire-frame cube around an off-centre orange charge, with gold field lines shooting out through all six walls'; """]))

sp(n='05', slot=5, when=1850, who='in 5 · Gauss for B', mode='emfield', slug='no-lone-poles', name='Cut a Magnet, Get Two Magnets', check='R.checkGaussB()', zoom=1.35,
   blurb="Do the same count for a magnet and the answer is zero (computed: net flux −0.00002, against 4π = 12.566 that a single pole would give): every line that leaves comes back; cut a magnet in half and you get two magnets, never a lone north.",
   eli5="Do the same line-counting game with a magnet, and something strange happens: the answer is always zero. Every magnetic line that pokes out of the box pokes back in somewhere else. That means there's no such thing as just a 'north' all by itself. Snap a magnet in half and each half grows its own north and south! The page counts a magnet's lines and gets zero, and a planted lone pole gets caught.",
   grown="∮B·dA = 0: no magnetic monopoles. Computed with a point dipole at (0.3, 0.1, −0.2) over the same 6×120² grid: −2×10⁻⁵ (numerical noise). The planted fault adds a monopole term inside and the flux jumps to 4π = 12.566: caught. The drawing draws the dipole's closed field loops through a translucent cube, and the magnet split into two smaller magnets.",
   draw=DM('emfield',["",r"""
    const E=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1]]; for(let i=0;i<4;i++){ const a=E[i],b=E[(i+1)%4]; line(g,[cam(a),cam(b)],'#9ac8ff',1.2,.6); line(g,[cam([a[0],a[1],1]),cam([b[0],b[1],1])],'#9ac8ff',1.2,.6); }
    for(let j=1;j<=5;j++) for(const sd of [1,-1]){ const P=[]; for(let th=.05;th<3.1;th+=.05){ const r=.45*j*Math.sin(th)**2; P.push(cam([sd*r*Math.sin(th),0,r*Math.cos(th)])); } line(g,P,j%2?'#7ad8ff':'#ffb03a',2); }
    const sp_=.15+.15*Math.max(0,Math.sin(t)); slab(g,cam,-.08,.08,-.08,.08,sp_,sp_+.3,'#ff4a4a',.95); slab(g,cam,-.08,.08,-.08,.08,-.3-sp_,-sp_,'#3a6aff',.95); slab(g,cam,-.08,.08,-.08,.08,sp_-.15,sp_,'#3a6aff',.95); slab(g,cam,-.08,.08,-.08,.08,-sp_,-sp_+.15,'#ff4a4a',.95);
    mono(g,'net flux: 0.00002 (a lone pole: 12.566)',cam([-1.4,0,1.35]),A,14);
    """+TL('∮B·dA = 0, computed: no lone poles','every field loop that leaves the box comes back in · a magnet split in two is two magnets')+r"""
    return 'closed loops of magnetic field through a wire-frame cube, around a magnet splitting into two smaller red-and-blue magnets'; """]))

sp(n='06', slot=6, when=1861, who='in 6 · the displacement current', mode='emfield', slug='displacement-current', name='The Current That Crosses Nothing', check='R.checkDisplacement()', zoom=1.35,
   blurb="Charge a capacitor with 2 mA: no charge crosses the gap, yet ε₀·A·dE/dt there equals 2.000000 mA exactly: Maxwell's added term (1861–65), a changing electric field acting as a current; it closes the circuit and, with Faraday, lets fields carry themselves through empty space.",
   eli5="A capacitor is two metal plates with a gap between them. When you charge it, electricity flows up to one plate and away from the other, but nothing actually jumps the gap! Maxwell noticed the rules didn't add up there. His fix: a changing electric field in the gap acts just like a current. That one idea, his own, is what lets light exist: a changing electric field makes magnetism, changing magnetism makes electric field, and they push each other along forever. The page shows current arriving at a gap and continuing across it as changing field.",
   grown="I_d = ε₀ d/dt ∫E·dA = ε₀A(dE/dt); with C = ε₀A/d and dV/dt = I/C, I_d = I identically (2.000000 mA). James Clerk Maxwell, 'On Physical Lines of Force' (1861–62) and 'A Dynamical Theory of the Electromagnetic Field' (1865). Inserting a dielectric's 2.2ε₀ without its bound charge breaks the balance and is caught. The drawing runs gold current dots up to the plates and violet field lines in the gap brightening in step.",
   draw=DM('emfield',["",r"""
    slab(g,cam,-.6,.6,-.6,.6,.18,.24,'#c8c8d8',.95); slab(g,cam,-.6,.6,-.6,.6,-.24,-.18,'#c8c8d8',.95); line(g,[cam([0,0,-1.5]),cam([0,0,-.24])],'#ffb03a',4); line(g,[cam([0,0,.24]),cam([0,0,1.5])],'#ffb03a',4);
    for(let j=0;j<4;j++){ dot(g,cam([0,0,-1.5+((t*.5+j*.25)%1)*1.26]),4,'#ffd06a'); dot(g,cam([0,0,.24+((t*.5+j*.25)%1)*1.26]),4,'#ffd06a'); } const br=.4+.6*((t*.5)%1);
    for(let i=-2;i<=2;i++) for(let j=-2;j<=2;j++) line(g,[cam([i*.22,j*.22,-.17]),cam([i*.22,j*.22,.17])],'rgba(200,154,255,'+br.toFixed(2)+')',2);
    for(let a=0;a<6.3;a+=.5){ const P=[]; for(let b=0;b<=6.3;b+=.2) P.push(cam([.9*Math.cos(b),.9*Math.sin(b),0])); line(g,P,'#7ad8ff',1.5,.5); break; } mono(g,'in the gap: ε₀A dE/dt = 2.000000 mA',cam([-1.6,0,.8]),A,14);
    """+TL('I_displacement = I_wire, exactly','gold: real current in the wire · violet: changing field in the gap, acting as current · blue: the magnetic ring it makes')+r"""
    return 'gold current dots flowing to two capacitor plates while violet field lines brighten in the gap between them, ringed by a blue magnetic loop'; """]))

sp(n='07', slot=7, when=1865, who='CENTRE · c = 1/√(ε₀μ₀)', mode='emfield', slug='light-from-a-bench', name='The Centre: Light Out of Wires and Magnets', check='R.checkCentre()', zoom=1.3,
   blurb="Put the four laws together and they predict a wave of electric and magnetic field moving at 1/√(ε₀μ₀) = 299792458 m/s, from two numbers measured with charges, wires and magnets on a bench, and it is the speed of light: Maxwell (1865), light is an electromagnetic disturbance.",
   eli5="This is the middle, and it's one of the greatest moments in science. Maxwell took two numbers that people measured with batteries, wires and magnets on a table, nothing to do with light at all. He put them into his equations, and out popped a wave travelling at about 300,000 kilometres every second. That's exactly the speed of light! So light, rainbows, radio, X-rays, all of it, is made of electricity and magnetism waving together. The page draws the wave: electric field up and down, magnetic field side to side, racing along.",
   grown="From Faraday and Ampère–Maxwell in vacuum: ∇²E = μ₀ε₀ ∂²E/∂t², wave speed 1/√(μ₀ε₀) = 299,792,458 m/s with ε₀ = 8.8541878128×10⁻¹² F/m, μ₀ = 1.25663706212×10⁻⁶ N/A² (to 10⁻⁹). In 1865 Maxwell had Weber and Kohlrausch's 1856 ratio, 3.1×10⁸ m/s, and Fizeau's measured light speed, 3.15×10⁸. ε₀ entered in pF/m gives 300 m/s and is caught. The drawing runs the plane wave in 3D: E in orange, B in blue, at right angles, in step.",
   draw=DM('emfield',["",r"""
    const Pe=[],Pb=[]; for(let x=-2.6;x<=2.6;x+=.03){ const ph=x*2.4-t*3, a=.8*Math.sin(ph); Pe.push(cam([x,0,a])); Pb.push(cam([x,a,0])); } line(g,Pe,'#ffb03a',4); line(g,Pb,'#7ad8ff',4); line(g,[cam([-2.6,0,0]),cam([2.7,0,0])],'#ffffff',1.5,.6);
    for(let x=-2.4;x<=2.4;x+=.3){ const a=.8*Math.sin(x*2.4-t*3); ARROW(g,cam,[x,0,0],[0,0,a],'rgba(255,176,58,.6)',1.5); ARROW(g,cam,[x,0,0],[0,a,0],'rgba(122,216,255,.6)',1.5); }
    mono(g,'1/√(ε₀μ₀) = 299 792 458 m/s',cam([-1.6,0,1.35]),A,20); mono(g,'ε₀ from charges · μ₀ from wires',cam([-1.6,0,1.05]),B,14);
    """+TL('c = 1/√(ε₀μ₀): bench numbers give the speed of light','orange: electric field · blue: magnetic field · each one’s change makes the other')+r"""
    return 'a light wave in 3D, the orange electric field waving up and down and the blue magnetic field side to side, racing along one axis'; """]))

sp(n='08', slot=8, when=1893, who='out 1 · the impedance of space', mode='emfield', slug='impedance-of-space', name='Empty Space Has a Resistance', check='R.checkImpedance()', zoom=1.35,
   blurb="Space itself has a resistance to waves, Z₀ = √(μ₀/ε₀) = μ₀c = 376.730 Ω: in any light wave E/B = c and E/H = 376.7 Ω, which is why antennas are matched to tens and hundreds of ohms.",
   eli5="Even completely empty space pushes back on a wave a little, a bit like a wire resists electricity. Its 'resistance' is about 377 ohms, the same unit printed on resistors in a radio. It tells you how strong the electric part of a light wave is compared with its magnetic part. Antennas are built to match it, so the waves slide smoothly off the metal into the air. The page draws a resistor made of empty space.",
   grown="Z₀ = √(μ₀/ε₀) = μ₀c = 376.730 Ω; |E|/|H| = Z₀ in a plane wave. Antennas present 50–300 Ω loads; a half-wave dipole is about 73 Ω. Folding 4π into ε₀ gives 106.27 Ω and is caught. The drawing sets a glowing resistor whose body is an empty wire-frame box, with the wave passing through it.",
   draw=DM('emfield',["",r"""
    line(g,[cam([-2.6,0,0]),cam([-1,0,0])],'#c8c8d8',4); line(g,[cam([1,0,0]),cam([2.6,0,0])],'#c8c8d8',4); for(const z of [-.35,.35]) for(const y of [-.35,.35]) line(g,[cam([-1,y,z]),cam([1,y,z])],'#9ac8ff',1.5);
    ['#ffb03a','#ff7a3a','#7a3a1a'].forEach((col,i)=>slab(g,cam,-.6+i*.4,-.5+i*.4,-.37,.37,-.37,.37,col,.4)); const P=[]; for(let x=-2.6;x<=2.6;x+=.03) P.push(cam([x,0,.25*Math.sin(x*3-t*3)])); line(g,P,'#ffd06a',2);
    mono(g,'Z₀ = 376.730 Ω',cam([-.8,0,.8]),A,22);
    """+TL('Z₀ = √(μ₀/ε₀) = 376.73 Ω','a resistor whose body is empty space · E/H in every light wave')+r"""
    return 'a resistor drawn as an empty wire-frame box with colour bands, a gold wave passing straight through it'; """]))

sp(n='09', slot=9, when=1873, who='out 2 · sunlight', mode='blackbody', slug='sunlight-fields', name='The Electric Field in Sunshine, and Its Push', check='R.checkSunlight()', zoom=1.35,
   blurb="Sunlight above the air, 1361 W/m², is an electromagnetic wave with a peak electric field of 1013 V/m and magnetic field 3.38 µT, and it pushes: 4.540 µPa on a black sheet (twice on a mirror), the push a solar sail rides.",
   eli5="If sunlight is an electric and magnetic wave, how strong is it? Above the air, the electric part is about 1,000 volts for every metre. And light pushes! Very gently: on a square metre of black sheet, sunlight pushes about as hard as the weight of a speck of dust. That's enough to slowly speed up a giant thin 'solar sail' spaceship, with no fuel at all. The page shows sunlight's fields and a sail catching the push.",
   grown="I = cε₀E₀²/2 → E₀ = √(2I/(cε₀)) = 1013 V/m, B₀ = E₀/c = 3.38 µT; radiation pressure p = I/c = 4.540 µPa (absorbed), 2I/c reflected. Maxwell predicted light pressure in 1873; Lebedev measured it in 1900. Using 1361 kW/m² is caught. The drawing sends sun rays onto a tilted square sail that drifts as it is pushed, with field arrows on the rays.",
   draw=DM('blackbody',["",r"""
    g.shadowColor='#ffd06a'; g.shadowBlur=40; BALL(g,cam([-2.4,0,.6]),30,'#ffd06a'); g.shadowBlur=0; const sx=.6+((t*.05)%1)*.8;
    for(let i=0;i<7;i++){ const z=-.6+i*.2, P=[]; for(let x=-2.0;x<=sx;x+=.03) P.push(cam([x,0,z+.05*Math.sin(x*12-t*6)])); line(g,P,'#ffb03a',1.5,.8); }
    slab(g,cam,sx,sx+.03,-.9,.9,-.9,.9,'#c8e8ff',.75); ARROW(g,cam,[sx+.05,0,0],[.6,0,0],'#ff7aa8',4); mono(g,'E₀ = 1013 V/m · B₀ = 3.38 µT · push 4.54 µPa',cam([-2.0,0,1.25]),A,14);
    """+TL('sunlight: 1013 V/m, and a push of 4.54 µPa','gold rays carrying electric and magnetic fields · a silver sail drifting under their pressure')+r"""
    return 'a glowing sun sending wavy gold rays onto a silver square sail that slowly drifts away, pushed by a pink arrow'; """]))

sp(n='10', slot=10, when=1871, who='out 3 · the blue sky', mode='emfield', slug='why-the-sky-is-blue', name='Why the Sky Is Blue', check='R.checkBlue()', zoom=1.35,
   blurb="A molecule shaken by a light wave re-radiates as a tiny antenna, with power ∝ 1/λ⁴ (Rayleigh, 1871, from Maxwell's fields): blue at 450 nm scatters 5.86× more than red at 700 nm, so the sky is blue and sunsets red (AMBER: the colour we see also depends on the Sun's spectrum and the eye, which is why the sky is not violet).",
   eli5="When sunlight hits the tiny molecules of air, it shakes them, and each shaken molecule sends out a little light of its own, like a tiny radio antenna. Short, blue waves shake them much more than long, red waves, almost 6 times more! So blue light gets bounced all over the sky, and that's the colour we see everywhere we look. At sunset the light travels through so much air that the blue is all bounced away, leaving orange and red. The page shows molecules scattering blue sideways and letting red through.",
   grown="Dipole scattering cross-section σ ∝ 1/λ⁴ (Lord Rayleigh, 1871; the dipole radiation it uses is Maxwell's). (700/450)⁴ = 5.855. The sky is blue, not violet, because the solar spectrum falls off in the violet, the eye is less sensitive there, and some is absorbed high up (AMBER). A 1/λ² law gives 2.42 and is caught. The drawing passes a white beam through a cloud of molecules that throw blue sideways while red continues.",
   draw=DM('emfield',["",r"""
    line(g,[cam([-2.6,0,0]),cam([-.8,0,0])],'#ffffff',5); line(g,[cam([.8,0,0]),cam([2.6,0,0])],'#ff7a3a',4); for(let i=0;i<30;i++){ const p=[-.7+(i%6)*.28,((i*7)%5-2)*.15,(Math.floor(i/6)-2)*.15]; dot(g,cam(p),3,'#c8d8ff'); if(i%3===0){ const a=t*2+i, L=.4+.3*Math.sin(a); ARROW(g,cam,p,[0,L*Math.cos(i),L*Math.sin(i)],'rgba(90,150,255,.8)',1.5); } }
    mono(g,'blue scatters 5.86× more than red',cam([-1.6,0,1.2]),A,16);
    """+TL('σ ∝ 1/λ⁴: (700/450)⁴ = 5.86','white light in, blue thrown sideways by air molecules, red continuing · AMBER: what we see also depends on the eye')+r"""
    return 'a white beam entering a cloud of air molecules that throw blue light sideways, with a red-orange beam continuing out the far side'; """]))

sp(n='11', slot=11, when=1886, who='out 4 · skin depth', mode='blackbody', slug='skin-depth', name='Why Current Hides at the Surface', check='R.checkSkin()', zoom=1.35,
   blurb="A changing current hides near the surface of a conductor, within δ = √(2ρ/(ωμ₀)): copper at 50 Hz 9.23 mm, which is why thick mains cables are stranded and why radio-frequency current runs in a skin thinner than a hair.",
   eli5="When electricity in a wire keeps switching direction, like the electricity in your house does 50 or 60 times a second, it doesn't use the whole wire. It crowds toward the outside, the 'skin'. For household electricity in copper the skin is about a centimetre deep, so very fat wires waste their middles. For radio signals, which switch millions of times a second, the skin is thinner than a hair! The page slices a wire and shows the current packed into its edge.",
   grown="δ = √(2ρ/(ωμ₀)) for a non-magnetic conductor: ρ_Cu = 1.68×10⁻⁸ Ω·m at 50 Hz → 9.23 mm; at 1 MHz → 65 µm. Oliver Heaviside's form of the result, 1880s (Lamb 1883, Heaviside 1885–86). Aluminium's resistivity gives 11.59 mm and is caught. The drawing cuts a thick copper bar into a 3D cross-section with current density glowing at the rim and fading toward the core.",
   draw=DM('blackbody',["",r"""
    for(let r=1;r>0;r-=.05){ const d=Math.exp(-(1-r)/.35), P=[]; for(let a=0;a<=6.3;a+=.15) P.push(cam([0,r*Math.cos(a),r*Math.sin(a)])); line(g,P,'rgba(255,'+(120+120*d|0)+',40,'+d.toFixed(2)+')',4); }
    for(let x=0;x<=2.2;x+=.4){ const P=[]; for(let a=0;a<=6.3;a+=.15) P.push(cam([x,Math.cos(a),Math.sin(a)])); line(g,P,'#c8783a',1.5,.5); } line(g,[cam([0,1,0]),cam([2.2,1,0])],'#c8783a',1.5); line(g,[cam([0,-1,0]),cam([2.2,-1,0])],'#c8783a',1.5);
    mono(g,'copper, 50 Hz: δ = 9.23 mm',cam([-2.2,0,1.3]),A,16);
    """+TL('δ = √(2ρ/ωμ₀): 9.23 mm in copper at 50 Hz','a slice of a thick copper bar: current glows at the rim and fades toward the core')+r"""
    return 'a cross-section of a thick copper bar, glowing bright orange at its rim and fading to dark at its core'; """]))

sp(n='12', slot=12, when=1860, who='out 5 · molecular speeds', mode='quanta', slug='molecule-speeds', name='How Fast the Air Is Moving', check='R.checkSpeeds()', zoom=1.35,
   blurb="Maxwell's speed law (1860) for nitrogen at 20 °C: most likely speed √(2kT/m) = 417 m/s, average 471 m/s; sound in air rides the same motion at √(γkT/m) = 343.2 m/s.",
   eli5="The air in your room looks still, but its tiny molecules are zooming around faster than a jet plane, about 400 metres every second, bumping into each other billions of times. Some are slow, some are fast, and Maxwell worked out exactly how many go at each speed. Sound travels through air by those same molecules bumping into each other, which is why sound moves at almost the same speed: 343 metres a second. The page shows the zooming molecules and Maxwell's hump-shaped speed curve.",
   grown="f(v) ∝ v² exp(−mv²/2kT) (Maxwell, 1860; Boltzmann, 1868). N₂ at 293.15 K: v_p = 417 m/s, ⟨v⟩ = 471 m/s. Sound: √(γkT/m̄) with γ = 1.4, m̄ = 28.965 u → 343.2 m/s, matching the measured 343. O₂'s mass for N₂ gives 390 m/s and is caught. The drawing fills a 3D box with darting molecules coloured by speed beside the distribution curve.",
   draw=DM('quanta',["const r=R.lcg(12); const M=[]; for(let i=0;i<90;i++){ const v=Math.sqrt(-2*Math.log(r()+1e-9))*.7; M.push([r()*2-1,r()*2-1,r()*2-1,(r()-.5)*v,(r()-.5)*v,(r()-.5)*v]); }",r"""
    for(const m of M){ for(let j=0;j<3;j++){ m[j]+=m[3+j]*.03; if(Math.abs(m[j])>1){ m[3+j]*=-1; m[j]=Math.sign(m[j]); } } const s=Math.hypot(m[3],m[4],m[5]); dot(g,cam([m[0]-1,m[1],m[2]*.8]),3,s>.8?'#ff7a3a':(s>.4?'#ffd06a':'#7ad8ff')); }
    const P=[]; for(let v=0;v<=1200;v+=20){ const f=v*v*Math.exp(-v*v/(417.3*417.3)); P.push(cam([.6+v/1200*1.8,0,-1+f/(417.3*417.3)*Math.E*1.6])); } line(g,P,'#ffd06a',4); line(g,[cam([.6+417.3/1200*1.8,0,-1]),cam([.6+417.3/1200*1.8,0,.65])],'#ffffff',1,.6);
    mono(g,'417 m/s most likely · sound 343 m/s',cam([.4,0,.9]),A,14);
    """+TL('N₂ at 20 °C: 417 m/s most likely, 471 average','molecules in a box coloured by speed · the gold hump is Maxwell’s distribution')+r"""
    return 'a box of darting molecules coloured blue, gold and orange by speed, beside a gold hump-shaped speed curve'; """]))

sp(n='13', slot=13, when=1867, who='out 6 · the demon', mode='quanta', slug='maxwells-demon', name='The Demon and the Price of Forgetting', check='R.checkDemon()', zoom=1.35,
   blurb="Maxwell's demon (1867) sorts fast molecules from slow ones and seems to beat the second law; the bill is paid in memory: erasing one bit costs at least kT ln 2 = 2.871×10⁻²¹ J at 300 K (Landauer, 1961), so the demon cannot win (AMBER: the accepted resolution, argued rather than measured here).",
   eli5="Maxwell imagined a tiny, clever creature guarding a little door between two boxes of air. It lets only fast molecules go right and slow ones go left, so one side gets hot and the other cold, for free! That would break one of nature's strongest rules. The catch, worked out a hundred years later: the demon has to remember every molecule it sorts, and wiping its memory clean costs energy, at least a tiny fixed amount for every 0 or 1 it forgets. That bill always cancels the trick. The page shows the demon at its door, its memory filling up.",
   grown="Maxwell, letter to Tait, 1867. Szilard (1929) tied the demon to information; Landauer (1961) put the cost on erasure: ≥ kT ln 2 = 2.871×10⁻²¹ J per bit at 300 K; Bennett (1982) completed the argument. Accepted, argued here, not measured (AMBER). ln 10 for ln 2 gives 9.54×10⁻²¹ J and is caught. The drawing splits a box with a little gate, molecules sorting by colour, and a memory tape of bits growing above the demon.",
   draw=DM('quanta',["const r=R.lcg(13); const M=[]; for(let i=0;i<60;i++) M.push([r()*2-1,r()*2-1,r()*2-1,(r()-.5)*.06,(r()-.5)*.06,(r()-.5)*.06,r()<.5]);",r"""
    slab(g,cam,-.02,.02,-1,1,-1,-.15,'#c8c8d8',.6); slab(g,cam,-.02,.02,-1,1,.15,1,'#c8c8d8',.6); for(const m of M){ for(let j=0;j<3;j++){ m[j]+=m[3+j]; if(Math.abs(m[j])>1){ m[3+j]*=-1; m[j]=Math.sign(m[j]); } } if(Math.abs(m[0])<.03&&Math.abs(m[2])<.15){ if(m[6]&&m[3]<0) m[3]*=-1; if(!m[6]&&m[3]>0) m[3]*=-1; } dot(g,cam([m[0]*1.6,m[1],m[2]]),3,m[6]?'#ff7a3a':'#7ad8ff'); }
    BALL(g,cam([0,-.2,0]),8,'#7aff9a'); const n=Math.floor((this.f%400)/8); let s=''; for(let i=0;i<Math.min(48,n);i++) s+=((i*7+3)%3?'1':'0'); mono(g,'memory: '+s,cam([-1.6,0,1.25]),'#7aff9a',12); mono(g,'erasing each bit costs ≥ kT ln 2 = 2.87×10⁻²¹ J',cam([-1.6,0,-1.3]),A,13);
    """+TL('the demon pays kT ln 2 per bit it forgets','a green demon at a gate, hot molecules right, cold left · its memory tape fills · AMBER: the resolution is argued')+r"""
    return 'a box split by a wall with a small gate, a green demon sorting orange fast molecules from blue slow ones while a tape of bits grows above'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='emfield', slug='critic-of-maxwell', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3,
   blurb="The critic re-proves all 13 and stamps them: 11 LIT, 2 AMBER, 0 DEAD. Strongest: the centre (bench constants give the speed of light) and pages 4–5 (Gauss computed, not assumed). Weakest: the blue sky and the demon. Of five claims it accepts 2 and rejects 3. Then a blind colony, and the ledger.",
   eli5="The grumpy judge checks all thirteen: eleven solid, two leaning on reasoning instead of measurement, none wrong. Its favourite catch: someone claims you can get water's bendiness of light from its electric number. Try it and you get 8.95, but the real answer is 1.33! The electric number was measured with slow-changing electricity, and light wiggles far too fast for it. It also throws out 'the demon wins' and 'gravity beats the electric push'. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (LIT all but 10 and 13; AMBER 10, 13); claims tested by the pages' functions: accepted 'light is an electromagnetic wave' and 'a cut magnet is two magnets' (page 5's numeric flux re-run); rejected 'n_water = √ε_r' (computed √80.1 = 8.95 vs 1.333: ε_r is frequency-dependent, the static value is wrong at optical frequency), 'the demon beats the second law', 'gravity beats the electric push between electrons'. A critic with tests off passes all five and is caught. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('emfield',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'√80.1 = 8.95, not 1.333',cam([.4,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 11 LIT · 2 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the centre and Gauss computed · weakest: the blue sky and the demon',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, nearly all green, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv4=slot_svg
def slot_svg(slot, when, who): return _sv4(slot,when,who).replace('Hawking radiation','James Clerk Maxwell')
