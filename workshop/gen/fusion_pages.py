exec(open('/home/claude/mayhem/reactor_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("reactor:['#02081a','#1a4a9a']};","reactor:['#02081a','#1a4a9a'],fusion:['#14041a','#6a2a8a']};")
INK = INK.replace("} else if(mode==='reactor'){", "} else if(mode==='fusion'){ g.globalAlpha=.15; for(let i=0;i<30;i++){ const cx=k2.w*.5, cy=k2.h*.55, r=40+i*9; g.strokeStyle=i%3?'#c86aff':'#ff8ad8'; g.beginPath(); g.ellipse(cx,cy,r*1.6,r*.5,0,0,6.283); g.stroke(); } } else if(mode==='reactor'){",1)
assert INK!=_o and "mode==='fusion'" in INK
ART = ART.replace("const P={reactor:","const P={fusion:['#4a1a6a','#14041a','#08020c'],reactor:")
ART = ART.replace("||kind==='reactor'){","||kind==='reactor'||kind==='fusion'){")
assert "fusion:['#4a1a6a'" in ART and "kind==='fusion'" in ART
FX=r"""const TOR=(g,cam,R0,a,col,t)=>{ for(let j=0;j<24;j++){ const ph=j/24*6.283, P=[]; for(let i=0;i<=40;i++){ const th=i/40*6.283; P.push(cam([(R0+a*Math.cos(th))*Math.cos(ph),(R0+a*Math.cos(th))*Math.sin(ph)*.35,a*Math.sin(th)])); } line(g,P,col,1); } };
const SVF=T=>{ const C=[1.17302e-9,1.51361e-2,7.51886e-2,4.60643e-3,1.35e-2,-1.0675e-4,1.366e-5]; const th=T/(1-T*(C[1]+T*(C[3]+T*C[5]))/(1+T*(C[2]+T*(C[4]+T*C[6])))); const xi=Math.cbrt(34.3827*34.3827/(4*th)); return C[0]*th*Math.sqrt(xi/(1124656*T*T*T))*Math.exp(-3*xi)*1e-6; };"""
def DF(body):
    b0,b1=body
    return DN('fusion',[b0, DK+RX+FX+b1])
B_='(blurb from the check)'

sp(n='01', slot=1, when=1938, who='in 1 · the Gamow peak', mode='fusion', slug='gamow-peak-dt', name='Where the Fusing Happens', check='R.checkPeak()', zoom=1.35, blurb=B_,
   eli5="To fuse, two hydrogen nuclei have to tunnel through their electric wall, and faster ones tunnel much more easily. But in a hot gas, really fast ones are rare. Put those two facts together and you get a sweet spot: the nuclei that actually fuse are the ones carrying about twice the average energy. Not the slow crowd, not the super-rare speedsters, but a narrow band in between. The page draws the crowd, the tunnelling chance, and the bump where they overlap.",
   grown="Fusion rate ∝ e^(−E/kT) × e^(−√(E_G/E)); the product peaks at E₀ = (E_G(kT)²/4)^⅓. For D–T, reduced mass 1124.6 MeV, Gamow energy E_G = 1182 keV: at kT = 10 keV the peak sits at 30.92 keV (Gamow and Teller, 1938, for stars). kT = 1 keV moves it to 6.66 keV and is caught. The drawing multiplies a falling Maxwell tail by a rising tunnelling curve and lights up the narrow peak.",
   draw=DF(["",r"""
    const X=E=>-2.2+E/100*4.4, P=[], Q=[], M=[]; let mx=0; const f=E=>Math.exp(-E/10-Math.sqrt(1182/E)); for(let E=1;E<=100;E+=.5) mx=Math.max(mx,f(E));
    for(let E=1;E<=100;E+=.5){ P.push(cam([X(E),0,-1+Math.exp(-E/10)*2])); Q.push(cam([X(E),0,-1+Math.exp(-Math.sqrt(1182/E))/Math.exp(-Math.sqrt(11.82))*2])); M.push(cam([X(E),0,-1+f(E)/mx*1.6])); }
    line(g,P,'#8ad8ff',2.5); line(g,Q,'#ff8a5a',2.5); g.shadowColor='#ff8ad8'; g.shadowBlur=20; line(g,M,'#ff8ad8',4); g.shadowBlur=0;
    line(g,[cam([X(30.92),0,-1]),cam([X(30.92),0,.7])],'#ffd06a',1.5); mono(g,'peak 30.92 keV',cam([X(30.92)+.05,0,.75]),'#ffd06a',13);
    mono(g,'kT = 10 keV · E_G = 1182 keV',cam([-2.3,0,1.35]),A,15); mono(g,'blue: how many · orange: tunnelling chance · pink: fusing',cam([-2.3,0,-1.35]),B,12);
    """+TL('E₀ = (E_G (kT)²/4)^⅓ = 30.92 keV','the Maxwell tail (blue) times the tunnelling chance (orange) gives the Gamow peak (pink)')+r"""
    return 'a falling blue curve and a rising orange curve crossing, with a glowing pink bump where they overlap'; """]))

sp(n='02', slot=2, when=1992, who='in 2 · the best fuel', mode='fusion', slug='dt-reactivity', name='The Easiest Fire to Light', check='R.checkReact()', zoom=1.35, blurb=B_,
   eli5="Some fusion fuels are much easier to light than others. The champion is a mix of two heavy kinds of hydrogen, deuterium and tritium. At the temperatures we can reach, they fuse far more often than any other pair. And a little hotter makes a big difference: half again as hot means more than twice as much fusing. The page plots how fast the mix fuses as it heats up.",
   grown="Maxwell-averaged reactivity ⟨σv⟩ from the Bosch–Hale (1992) fit: 1.136×10⁻²² m³/s at 10 keV, 2.740×10⁻²² at 15 keV (2.41 times more for 1.5 times the temperature); D–T leads every other fuel below about 100 keV. A fit constant ten times high is caught. The drawing plots ⟨σv⟩ against temperature on log axes with the two points marked.",
   draw=DF(["",r"""
    const X=T=>-2.2+Math.log10(T)/2*4.4, Y=v=>-1+(Math.log10(v)+26)/5*2.2; const P=[]; for(let T=1;T<=100;T*=1.05) P.push(cam([X(T),0,Y(SVF(T))])); g.shadowColor='#ff8ad8'; g.shadowBlur=14; line(g,P,'#ff8ad8',4); g.shadowBlur=0;
    [[10,'1.136×10⁻²² at 10 keV'],[15,'2.740×10⁻²² at 15 keV']].forEach(([T,l],i)=>{ BALL(g,cam([X(T),0,Y(SVF(T))]),8,'#ffd06a'); mono(g,l,cam([X(T)+.1,0,Y(SVF(T))-.2-.2*i]),A,13); });
    const T=Math.pow(10,((t*.15)%1)*2); BALL(g,cam([X(T),0,Y(SVF(T))]),5,'#ffffff'); mono(g,'temperature (keV, log) →',cam([.8,0,-1.3]),B,12);
    """+TL('⟨σv⟩(10 keV) = 1.136×10⁻²² m³/s','D–T reactivity against temperature on log axes · gold: 10 and 15 keV')+r"""
    return 'a glowing pink curve climbing steeply from lower left and flattening at the top right, with two gold points'; """]))

sp(n='03', slot=3, when=1957, who='in 3 · the radiation floor', mode='fusion', slug='bremsstrahlung-floor', name='Too Cold to Keep Itself Hot', check='R.checkBrems()', zoom=1.35, blurb=B_,
   eli5="A hot plasma is always leaking light. Electrons zipping past the nuclei swerve and give off X-rays, and that carries heat away. Meanwhile each fusion makes a helium nucleus that stays inside and heats things up. Which wins? Below about 50 million degrees, the X-rays win every time, and the plasma cools down no matter how well you hold it. Above that, fusion heating can win. The page plots the leak and the heating to show where they cross.",
   grown="Bremsstrahlung P_br = 5.35×10⁻³⁷ n²√T W/m³ (T in keV) against alpha heating (n²/4)⟨σv⟩E_α with E_α = 3.5 MeV: they cross at 4.31 keV, about 50 million kelvin, the ideal ignition temperature, true for any density (Lawson's 1957 report sets this floor before confinement). Radiation ten times stronger moves the crossing to 10.31 keV and is caught. The drawing plots both powers per n² against temperature.",
   draw=DF(["",r"""
    const X=T=>-2.2+Math.log10(T)/2*4.4, Y=v=>-1+(Math.log10(v)+38)/4*2.2; const P=[], Q=[]; for(let T=1;T<=100;T*=1.05){ P.push(cam([X(T),0,Y(5.35e-37*Math.sqrt(T))])); Q.push(cam([X(T),0,Y(Math.max(1e-40,SVF(T)/4*3.5e3*1.602e-16))])); }
    line(g,P,'#8ad8ff',3); line(g,Q,'#ff8ad8',3.5); line(g,[cam([X(4.31),0,-1]),cam([X(4.31),0,1.1])],'#ffd06a',1.5); mono(g,'4.31 keV',cam([X(4.31)+.05,0,1.1]),'#ffd06a',13);
    mono(g,'blue: x-rays leaking · pink: alpha heating',cam([-2.3,0,1.35]),A,15); mono(g,'below 4.31 keV no plasma can hold its own heat',cam([-2.3,0,-1.35]),B,13);
    """+TL('alpha heating = bremsstrahlung at 4.31 keV','radiation loss (blue) against alpha heating (pink), per n², log axes · they cross at the ideal ignition temperature')+r"""
    return 'a gently rising blue line crossed by a steeply rising pink curve at a gold mark'; """]))

sp(n='04', slot=4, when=1951, who='in 4 · a magnetic bottle', mode='fusion', slug='larmor-orbit', name='Held in Circles', check='R.checkOrbit()', zoom=1.35, blurb=B_,
   eli5="Nothing can touch a gas at a hundred million degrees: it would melt any wall instantly. So how do you hold it? With magnets! Charged particles can't cross a magnetic field: they're forced to spiral around the field lines, in circles only a few millimetres across. Bend the field lines into a doughnut, and the particles go round and round without ever reaching the walls. That doughnut is called a tokamak. The page spirals particles around a doughnut of field lines.",
   grown="Larmor radius r = mv/(qB): a 10 keV deuteron (v = 979 km/s) in 5.3 T circles at 3.855 mm, 519 times smaller than a 2.0 m minor radius. Tokamak concept: Sakharov and Tamm, 1951 (and Spitzer's stellarator). A field of 0.53 T gives 38.547 mm and is caught. The drawing threads helical orbits around the field lines of a torus.",
   draw=DF(["",r"""
    TOR(g,cam,1.4,.5,'rgba(200,106,255,.25)',t); for(let k=0;k<4;k++){ const P=[]; for(let i=0;i<=400;i++){ const ph=i/400*6.283+t*.3+k*1.57, th=i*.9; const R=1.4+.3*Math.cos(k)+.05*Math.cos(th), z=.3*Math.sin(k)+.05*Math.sin(th); P.push(cam([R*Math.cos(ph),R*Math.sin(ph)*.35,z])); } line(g,P,['#ff8ad8','#8ad8ff','#ffd06a','#c8ffda'][k],1.6); }
    mono(g,'10 keV deuteron in 5.3 T: radius 3.855 mm',cam([-2.3,0,1.35]),A,15); mono(g,'519 times smaller than the plasma',cam([-2.3,0,-1.35]),B,13);
    """+TL('r = mv/(qB) = 3.855 mm','particles spiralling tightly around the field lines of a doughnut (spirals widened to be seen)')+r"""
    return 'a faint violet doughnut of field lines with four coloured coils spiralling around it'; """]))

sp(n='05', slot=5, when=1968, who='in 5 · pressure', mode='fusion', slug='plasma-beta', name='Thinner Than Air, Hotter Than the Sun', check='R.checkBeta()', zoom=1.35, blurb=B_,
   eli5="You might think a fusion plasma is thick and heavy. It's actually thinner than the air around you, about a million times less dense! It's so hot that, even that thin, it pushes outward like air at about three times normal pressure. The magnets push back far harder, over thirty times more. So the plasma is a wisp, and the magnet is doing almost all of the work. The page weighs the plasma's push against the magnet's.",
   grown="p = 2nkT = 320 kPa for n = 10²⁰ m⁻³ at 10 keV (3.2 atm); magnetic pressure B²/2μ₀ = 11.2 MPa at 5.3 T; β = 2.87%. Tokamaks run at a few percent (the Soviet T-3 results of 1968 made the tokamak the world's design). A density of 10²¹ gives 28.67% and is caught. The drawing balances a small plasma pressure bar against a tall magnetic one.",
   draw=DF(["",r"""
    const h=Math.min(1,(t*.3)%1.4); slab(g,cam,-1.4,-.8,-.3,.3,-1,-1+2.2*.0287*h*6,'#ff8ad8',.9); slab(g,cam,.8,1.4,-.3,.3,-1,-1+2.2*h,'#8ad8ff',.9);
    mono(g,'plasma 320 kPa',cam([-1.6,0,-1.25]),A,13); mono(g,'magnet 11.2 MPa',cam([.6,0,-1.25]),A,13); mono(g,'β = 2.87% (plasma bar drawn 6× taller)',cam([-2.3,0,1.35]),A,15);
    """+TL('β = 2nkT / (B²/2μ₀) = 2.87%','the plasma’s outward push (pink) against the magnet’s inward push (blue)')+r"""
    return 'a short pink bar beside a tall blue bar'; """]))

sp(n='06', slot=6, when=1950, who='in 6 · the split', mode='fusion', slug='neutron-energy-share', name='Four-Fifths Leave Through the Wall', check='R.checkShare()', zoom=1.35, blurb=B_,
   eli5="Each time deuterium and tritium fuse, they make a helium nucleus and a neutron, and share the energy. Like a big cannon and a small ball, the light one gets the fast kick: the neutron takes about four-fifths of the energy. And neutrons have no electric charge, so the magnets can't hold them: they fly straight out into the walls. Only the helium's one-fifth stays to keep the plasma hot. The walls catch the neutrons and turn their energy into heat for electricity. The page splits each fusion into its two shares.",
   grown="Two-body kinematics: E_n = 14.05 MeV (79.9%) and E_α = 3.5 MeV (20.1%) of 17.589 MeV, split inversely by mass. Neutrons cross the field and deposit in the blanket (which also breeds tritium); the alpha is confined and heats the plasma. Giving the neutron 3.5 MeV is caught. The drawing fires fusion events inside a torus: pink alphas circle inside, grey neutrons fly out through the wall.",
   draw=DF(["const r=R.lcg(6); const E=[]; for(let i=0;i<14;i++) E.push([r()*6.283,r(),r()*6.283]);",r"""
    TOR(g,cam,1.3,.5,'rgba(200,106,255,.2)',t); for(const e of E){ const u=((t*.4+e[1])%1), R0=1.3, p=[R0*Math.cos(e[0]),R0*Math.sin(e[0])*.35,0]; const ph=e[0]+u*1.5; BALL(g,cam([R0*Math.cos(ph),R0*Math.sin(ph)*.35,.1*Math.sin(u*20)]),5,'#ff8ad8'); const d=[Math.cos(e[2]),Math.sin(e[2])*.35,Math.sin(e[2]*1.3)*.6]; dot(g,cam([p[0]+d[0]*u*2.2,p[1]+d[1]*u*2.2,p[2]+d[2]*u*2.2]),4,'#bbbbbb'); }
    mono(g,'neutron 14.05 MeV = 79.9% → out',cam([-2.3,0,1.35]),A,15); mono(g,'alpha 3.5 MeV = 20.1% → stays and heats',cam([-2.3,0,-1.35]),'#ff8ad8',13);
    """+TL('E_n = 14.05 MeV (79.9%) · E_α = 3.5 MeV','fusions in a torus: pink alphas stay and circle, grey neutrons fly straight out')+r"""
    return 'a faint violet doughnut with pink dots circling inside it and grey dots flying outward through it'; """]))

sp(n='07', slot=7, when=1955, who='CENTRE · Lawson', mode='fusion', slug='lawson-triple-product', name='The Centre: Three Numbers at Once', check='R.checkLawson()', zoom=1.3, blurb=B_,
   eli5="This is the middle. For a fusion fire to keep itself burning, the heat made by fusion has to replace the heat leaking out. That needs three things at once: the plasma must be thick enough, hot enough, and held long enough. Multiply those three together and the answer must pass one special number. The surprise is that hotter isn't always better: the easiest spot is around 157 million degrees, and going much hotter makes it harder again. Every fusion machine in the world is a race to reach that number. The page draws the valley where ignition is easiest.",
   grown="Ignition: (n²/4)⟨σv⟩E_α ≥ 3nkT/τ_E ⇒ nTτ_E ≥ 12T²/(E_α⟨σv⟩). With the Bosch–Hale fit, the minimum is 2.79×10²¹ keV·s/m³ at 13.5 keV; at 100 keV it needs 14.5 times more (J. D. Lawson, 1955, published 1957). A reactivity ten times low or high moves the floor to 2.79×10²² or 2.79×10²⁰ and is caught. The drawing plots the required triple product against temperature, a valley with its floor marked, and a machine's dot climbing toward it.",
   draw=DF(["",r"""
    const X=T=>-2.2+Math.log10(T/2)/Math.log10(50)*4.4, Y=v=>-1+(Math.log10(v)-20.5)/3*2.2; const P=[]; for(let T=2;T<=100;T*=1.04) P.push(cam([X(T),0,Y(12*T*T/(3.5e3*SVF(T)))])); g.shadowColor='#ff8ad8'; g.shadowBlur=16; line(g,P,'#ff8ad8',4); g.shadowBlur=0;
    BALL(g,cam([X(13.5),0,Y(2.79e21)]),10,'#ffd06a'); mono(g,'floor: 2.79×10²¹ at 13.5 keV',cam([X(13.5)-.5,0,Y(2.79e21)-.3]),'#ffd06a',14);
    const u=(t*.12)%1, v=Math.pow(10,19.5+u*(Math.log10(2.79e21)-19.5)); BALL(g,cam([X(13.5),0,Math.max(-1,Y(v))]),6,'#ffffff'); mono(g,'ignition above the curve',cam([-2.3,0,1.35]),A,15); mono(g,'temperature (keV, log) →',cam([.8,0,-1.3]),B,12); mono(g,'100 keV: 14.5 × harder',cam([1.2,0,Y(4.06e22)+.1]),B,12);
    """+TL('n T τ_E ≥ 12 T²/(E_α⟨σv⟩) · minimum 2.79×10²¹ keV·s/m³','triple product needed against temperature · gold: the floor · white: a machine climbing')+r"""
    return 'a glowing pink valley-shaped curve with a gold point at its floor and a white dot rising toward it'; """]))

sp(n='08', slot=8, when=2022, who='out 1 · NIF', mode='fusion', slug='nif-ignition-2022', name='More Out Than In, Once', check='R.checkNIF()', zoom=1.35, blurb=B_,
   eli5="In December 2022, a giant laser lab in California fired 192 laser beams at a fuel pellet smaller than a peppercorn. The lasers delivered about 2 million units of energy, and the fusion gave back about 3 million: more out than in, for the very first time! But there's a catch: the lasers themselves used about a hundred times more electricity from the wall to make that flash. So it's a real milestone for the physics, and a long road for a power plant. The page fires the beams at the pellet.",
   grown="NIF, 5 December 2022: 2.05 MJ laser energy on target → 3.15 MJ fusion yield, target gain Q = 1.537 (inertial confinement: the pellet's own inertia holds it for about 10⁻¹⁰ s). Wall-plug energy about 300 MJ, so 1.05%. 20.5 MJ of laser gives 0.154 and is caught. The drawing converges beams on a pellet that flashes, with the energy in and out tallied.",
   draw=DF(["",r"""
    const u=(t*.3)%1; for(let i=0;i<24;i++){ const a=i/24*6.283, b=(i%3-1)*.5; const s=Math.min(1,u*2); const p0=[2*Math.cos(a)*Math.cos(b),2*Math.sin(a)*Math.cos(b)*.4,1.2*Math.sin(b)]; line(g,[cam(p0),cam([p0[0]*(1-s),p0[1]*(1-s),p0[2]*(1-s)])],'rgba(138,216,255,.7)',1.5); }
    if(u>.5){ g.shadowColor='#ffd06a'; g.shadowBlur=60*(1-u)*2; BALL(g,cam([0,0,0]),8+40*(u-.5),'rgba(255,208,106,'+(1.2-u).toFixed(2)+')'); g.shadowBlur=0; } else BALL(g,cam([0,0,0]),5,'#cccccc');
    mono(g,'in: 2.05 MJ of laser · out: 3.15 MJ of fusion',cam([-2.3,0,1.35]),A,15); mono(g,'Q = 1.537 · at the wall plug: 1.05%',cam([-2.3,0,-1.35]),B,13);
    """+TL('Q = 3.15 MJ / 2.05 MJ = 1.537','laser beams converging on a peppercorn of fuel, which flashes')+r"""
    return 'pale blue beams converging from every direction onto a tiny pellet that bursts into a gold flash'; """]))

sp(n='09', slot=9, when=2025, who='out 2 · ITER', mode='fusion', slug='iter-burning-plasma', name='A Fire That Heats Itself', check='R.checkITER()', zoom=1.35, blurb=B_,
   eli5="ITER is a huge international fusion machine being built in France, a doughnut-shaped magnetic bottle as tall as a ten-storey building. Its goal: put in 50 units of heating and get 500 units of fusion out, ten times more. At that point, most of the heat keeping the plasma hot comes from the fusion itself, about two-thirds of it. That's called a burning plasma: a fire that mostly feeds itself. The page shows the plasma's heating shift from outside to inside.",
   grown="Design point: P_fus = 500 MW, P_heat = 50 MW, Q = 10. Alpha power P_fus/5 = 100 MW, so alphas supply 66.7% of the heating (Q = 5 would make it 50%). First plasma is planned for the 2030s; D–T operation after. Heating of 500 MW (Q = 1) gives 16.7% and is caught. The drawing shows the tokamak's plasma, outside heating beams (blue) and inside alpha heating (pink) in their proportions.",
   draw=DF(["",r"""
    TOR(g,cam,1.3,.55,'rgba(255,138,216,.35)',t); g.shadowColor='#ff8ad8'; g.shadowBlur=25; for(let i=0;i<40;i++){ const ph=i/40*6.283+t*.4; dot(g,cam([1.3*Math.cos(ph),1.3*Math.sin(ph)*.35,.1*Math.sin(i+t)]),4,'#ff8ad8'); } g.shadowBlur=0;
    for(let i=0;i<2;i++){ const a=-.4+i*.8; line(g,[cam([2.4*Math.cos(a),2.4*Math.sin(a)*.35,0]),cam([1.3*Math.cos(a),1.3*Math.sin(a)*.35,0])],'#8ad8ff',3); }
    slab(g,cam,-2.3,-2.3+1.4*.333,-.1,.1,-1.2,-1.05,'#8ad8ff',.95); slab(g,cam,-2.3+1.4*.333,-.9,-.1,.1,-1.2,-1.05,'#ff8ad8',.95);
    mono(g,'500 MW from 50 MW: Q = 10',cam([-2.3,0,1.35]),A,15); mono(g,'heating: 66.7% from its own alphas',cam([-.8,0,-1.2]),B,13);
    """+TL('alpha heating share = 100 / (100 + 50) = 66.7%','a burning plasma ring with outside heating beams (blue) · bar: two-thirds of the heat from inside')+r"""
    return 'a glowing pink plasma ring inside a doughnut of field lines, two blue beams entering, and a bar split one-third blue, two-thirds pink'; """]))

sp(n='10', slot=10, when=1934, who='out 3 · tritium', mode='fusion', slug='tritium-breeding', name='Fuel That Must Be Grown', check='R.checkTritium()', zoom=1.35, blurb=B_,
   eli5="Deuterium is easy: there's plenty in seawater. But tritium is rare, because it falls apart in about 12 years, so nature has almost none. A big fusion power plant would burn through about 56 kilograms of it every year. Where will it come from? The plant has to make its own! The fast neutrons from fusion fly into a blanket of lithium around the plasma, and when a neutron hits lithium, it makes a new tritium atom. The page shows neutrons turning lithium into fresh fuel.",
   grown="One tritium per D–T fusion: 1 GW / 17.589 MeV × 1 yr × 3.016 u = 56.1 kg a year. Tritium half-life 12.3 years (first made by Oliphant, Harteck and Rutherford, 1934). Breeding: n + ⁶Li → T + ⁴He (+4.8 MeV); blankets must make slightly more than one per neutron to cover losses. Deuterium's mass gives 37.5 kg and is caught. The drawing sends neutrons into a lithium blanket where tritium appears.",
   draw=DF(["const r=R.lcg(10); const L=[]; for(let i=0;i<90;i++) L.push([.9+r()*1.2,(r()*2-1)*.3,(r()*2-1)*1.1,r()]);",r"""
    g.shadowColor='#ff8ad8'; g.shadowBlur=30; BALL(g,cam([-1.4,0,0]),26,'#ff8ad8'); g.shadowBlur=0; const u=(t*.25)%1;
    for(const p of L){ const bred=p[3]<u; dot(g,cam(p),bred?5:3.5,bred?'#ffd06a':'#aaaaaa'); } for(let i=0;i<6;i++){ const s=((t*.7+i*.17)%1); dot(g,cam([-1.2+s*2.4,0,(i-2.5)*.35*s]),4,'#ffffff'); }
    mono(g,'1 GW of fusion burns 56.1 kg of tritium a year',cam([-2.3,0,1.35]),A,15); mono(g,'n + Li-6 → T + He-4 in the blanket (grey → gold)',cam([-2.3,0,-1.35]),B,13);
    """+TL('1 GW·yr / 17.589 MeV × 3.016 u = 56.1 kg','neutrons (white) leave the plasma and turn lithium (grey) into tritium (gold)')+r"""
    return 'a glowing pink plasma on the left sending white dots into a field of grey dots that turn gold'; """]))

sp(n='11', slot=11, when=2025, who='out 4 · under a gram', mode='fusion', slug='under-a-gram', name='Less Fuel Than a Paperclip', check='R.checkGram()', zoom=1.35, blurb=B_,
   eli5="How much fuel is inside ITER's giant plasma at any moment? Less than half a gram, lighter than a paperclip, spread through a space bigger than a house. That's why a fusion machine can't run away the way a fission reactor can: if anything goes wrong, the thin, hot plasma touches the wall, cools in an instant, and simply goes out. There's no big pile of fuel waiting to keep burning. The page fills a huge vessel with a wisp of fuel.",
   grown="N = 840 m³ × 10²⁰ m⁻³ ions at 2.5 u average (50:50 D–T): 0.3487 g. Thermal energy 3nkTV = 323 MJ at 8 keV, about the energy in 8 litres of petrol; a disruption dumps it into the wall in milliseconds and the burn ends. An 84 m³ plasma gives 0.0349 g and is caught. The drawing scatters a few hundred dots through a large vessel, each standing for an enormous number of ions.",
   draw=DF(["const r=R.lcg(11); const Q=[]; for(let i=0;i<260;i++){ const ph=r()*6.283, th=r()*6.283, a=.55*Math.sqrt(r()); Q.push([ph,th,a]); }",r"""
    TOR(g,cam,1.3,.6,'rgba(200,200,220,.25)',t); for(const q of Q){ const ph=q[0]+t*.2, R=1.3+q[2]*Math.cos(q[1]); dot(g,cam([R*Math.cos(ph),R*Math.sin(ph)*.35,q[2]*Math.sin(q[1])]),2,'rgba(255,138,216,.8)'); }
    mono(g,'840 m³ of plasma holds 0.3487 g of fuel',cam([-2.3,0,1.35]),A,15); mono(g,'all of its heat: 323 MJ · an upset and it goes out',cam([-2.3,0,-1.35]),B,13);
    """+TL('840 m³ × 10²⁰ × 2.5 u = 0.3487 g','a vast vessel holding a sparse wisp of fuel (each dot stands for about 3×10²⁰ ions)')+r"""
    return 'a large grey doughnut outline with sparse pink dots drifting around inside'; """]))

sp(n='12', slot=12, when=1939, who='out 5 · the Sun', mode='fusion', slug='sun-vs-reactor', name='A Compost Heap That Shines', check='R.checkSun()', zoom=1.35, blurb=B_,
   eli5="Here's a surprise: the middle of the Sun makes heat very slowly. A cubic metre of the Sun's core makes about as much heat as a warm compost heap! The Sun shines so brightly only because it's unimaginably huge. A fusion machine on Earth is tiny by comparison, so it has to burn about two thousand times more fiercely per cubic metre, and get about seven times hotter than the Sun's core. Our fusion has to beat the Sun at its own game. The page sets a cubic metre of Sun beside a cubic metre of reactor.",
   grown="Solar core power density about 276.5 W/m³ (standard solar model; pp-chain, Bethe 1939) against ITER's 500 MW / 840 m³ = 0.595 MW/m³: 2153 times more. Temperature 10 keV against the Sun's 1.35 keV (15.7 million K): 7.4 times hotter, because the Sun relies on size and time, and on gravity for confinement. A solar core ten times more powerful is caught. The drawing sets two equal cubes, one barely glowing, one blazing.",
   draw=DF(["",r"""
    slab(g,cam,-1.9,-.9,-.5,.5,-.6,.4,'#ff9a3a',.25+.05*Math.sin(t)); slab(g,cam,.9,1.9,-.5,.5,-.6,.4,'#ff8ad8',.95); g.shadowColor='#ff8ad8'; g.shadowBlur=50; BALL(g,cam([1.4,0,-.1]),18,'#ffffff'); g.shadowBlur=0;
    mono(g,'Sun’s core: 276.5 W per m³',cam([-2.2,0,-.9]),A,13); mono(g,'reactor: 0.595 MW per m³',cam([.7,0,-.9]),A,13); mono(g,'2153 × the power · 7.4 × the temperature',cam([-2.3,0,1.35]),A,15);
    """+TL('0.595 MW/m³ ÷ 276.5 W/m³ = 2153','one cubic metre of the Sun’s core (dim) beside one cubic metre of a reactor plasma (blazing)')+r"""
    return 'two equal cubes side by side, the left a dim orange, the right a blazing pink with a white core'; """]))

sp(n='13', slot=13, when=2015, who='out 6 · proton–boron', mode='fusion', slug='proton-boron-road', name='The Fuel Without Neutrons', check='R.checkPB()', zoom=1.35, blurb=B_,
   eli5="Fusing deuterium and tritium makes lots of neutrons, which wear out the machine and make its walls radioactive. Some people dream of a cleaner fuel: hydrogen and boron, which make only harmless helium. The trouble is boron has five times the electric charge, so its wall is far, far higher: about nineteen times harder to tunnel through. It would have to be so hot that the plasma leaks light faster than it fuses. Nobody's sure yet whether that can be beaten, so this page is marked AMBER. The page compares the two walls.",
   grown="p + ¹¹B → 3 ⁴He (8.7 MeV, no neutrons). Gamow energy E_G = (παZ₁Z₂)²·2μc²: 22.59 MeV for p–B11 (reduced mass 859.6 MeV), 19.11 times D–T's 1182 keV. The required temperature rises to hundreds of keV, where bremsstrahlung (with relativistic corrections) rivals or beats the fusion power (AMBER: those corrections and the high-energy reactivity are still being measured). A boron charge of 1 gives 0.76 and is caught. The drawing raises the two Coulomb walls side by side.",
   draw=DF(["",r"""
    const W=(x0,h,col)=>{ const P=[]; for(let x=-.9;x<=.9;x+=.02){ const d=Math.abs(x); P.push(cam([x0+x,0,-1+Math.min(h,.12/Math.max(d,.05)*h/2.4)])); } line(g,P,col,3); };
    W(-1.2,.6,'#ff8ad8'); W(1.2,2.3,'#ffb03a'); mono(g,'D–T: 1182 keV',cam([-1.8,0,-1.25]),A,13); mono(g,'p–B11: 22.59 MeV',cam([.6,0,-1.25]),A,13);
    mono(g,'19.11 times the Gamow energy',cam([-2.3,0,1.35]),A,15); mono(g,'AMBER: the radiation at those temperatures is still being measured',cam([-2.3,0,1.08]),'#ffb03a',12);
    """+TL('E_G(p–B11)/E_G(D–T) = 19.11','two Coulomb walls (schematic heights): D–T (pink) and proton–boron (amber) · AMBER')+r"""
    return 'two spike-shaped walls, a small pink one on the left and a much taller amber one on the right'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='fusion', slug='critic-of-fusion', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because the science isn't settled. It throws out three ideas. 'A fusion machine is cooler than the Sun': no, it's about seven times hotter. 'Hotter is always better': no, past the sweet spot it gets harder again. And 'the Sun burns more fiercely': no, per cubic metre a reactor burns about two thousand times harder; the Sun is just enormous. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages' functions: accepted 'the D–T neutron carries most of the energy' (page 6 re-run) and 'a fusion plasma holds under a gram of fuel' (page 11 re-run); rejected 'cooler than the Sun' (10 keV against 1.35), 'hotter is always better' (100 keV needs 14.5 times the triple product, computed), 'the Sun burns more intensely' (2153 times, computed). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('fusion',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'hotter is not always better',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the Lawson triple product · weakest: proton–boron',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/fusion_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv15=slot_svg
def slot_svg(slot, when, who): return _sv15(slot,when,who).replace('the reactor','fusion')
