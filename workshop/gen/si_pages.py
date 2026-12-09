exec(open('/home/claude/mayhem/qh_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("qh:['#0c0a16','#5a3a7a']};","qh:['#0c0a16','#5a3a7a'],si:['#0a0e0c','#3a6a4a']};")
INK = INK.replace("} else if(mode==='qh'){", "} else if(mode==='si'){ g.globalAlpha=.16; g.strokeStyle='#e8d8a0'; for(let i=0;i<7;i++){ const x=k2.w*(.08+i*.14), y=k2.h*(.9-(i%2)*.05); g.beginPath(); g.arc(x,y,10,0,6.283); g.stroke(); g.beginPath(); g.moveTo(x-7,y); g.lineTo(x+7,y); g.stroke(); } } else if(mode==='qh'){",1)
assert INK!=_o and "mode==='si'" in INK
ART = ART.replace("const P={qh:","const P={si:['#1a3a2a','#0a0e0c','#040605'],qh:")
ART = ART.replace("||kind==='qh'){","||kind==='qh'||kind==='si'){")
assert "si:['#1a3a2a'" in ART and "kind==='si'" in ART
# fix 30.2: the caption records where its last line ends (g._tlb, window.ERIS_TLB); TOPL places a top label below it.
_FT='\'700 \'+_s+\'px "Cinzel","Trajan Pro","Cormorant Garamond",Georgia,serif\''
def TL(a,b): return r"""{ const _w=k2.w*.86; let _s=20; g.font="""+_FT+r"""; while(g.measureText('"""+a+r"""').width>_w&&_s>11){ _s--; g.font="""+_FT+r"""; } txt(g,'"""+a+r"""',[k2.w*.07,k2.h*.12],A,_s); g.font='700 14px "Courier Prime","Courier New",monospace'; let _l='', _y=k2.h*.19, _n=1; for(const _x of '"""+b+r"""'.split(' ')){ const _t=_l?_l+' '+_x:_x; if(g.measureText(_t).width>_w&&_l){ mono(g,_l,[k2.w*.07,_y],B,14); _l=_x; _y+=18; _n++; } else _l=_t; } if(_l) mono(g,_l,[k2.w*.07,_y],B,14); g._tlb=_y; window.ERIS_TLW=Math.max(window.ERIS_TLW||0,_n); window.ERIS_TLB=_y; }"""
SIX=r"""const TOPL=(g,tx,pt,col,sz)=>{ const s=sz||13, y=Math.max(pt[1],(g._tlb||k2.h*.19)+s+12); mono(g,tx,[pt[0],y],col,s); window.ERIS_TOPL=Math.max(window.ERIS_TOPL||0,y); };"""
def DSI(body, flat=False):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('si',[b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1967, who='in 1 · the second', mode='si', slug='caesium-second', name='Nine Billion Ticks', check='R.checkSecond()', zoom=1.35, blurb=B_,
   eli5="How long is a second? People used to say: one part of a day. But the Earth wobbles and slows down, so days aren't all the same length. Since 1967, a second is defined by an atom called caesium. Its outermost electron can flip between two states, and when it does, it gives off a tiny wave of radio light. Count 9,192,631,770 of those waves and that's exactly one second, anywhere in the universe. The page shows the caesium wave ticking past a counter.",
   grown="Since 1967 (restated in 2019 as a fixed Δν_Cs): one second = 9192631770 periods of the caesium-133 ground-state hyperfine radiation; each period is 108.783 ps and the wavelength is 32.6123 mm. The 21 cm hydrogen line put in caesium’s place gives a wavelength of {F:checkSecond(1420405751.768):wavelength} mm, against Essen and Parry’s 1955 caesium measurement, and is caught. The drawing runs the caesium wave past a counter.",
   draw=DSI(["",r"""
    const P=[]; for(let x=-2.2;x<=2.2;x+=.01) P.push(cam([x,0,.1+.35*Math.sin(x*9-t*6)])); line(g,P,'#e8d8a0',2.5);
    const n=Math.floor((t*1e8)%9192631770); BALL(g,cam([1.9,0,-.6]),10,'#3a8a5a'); mono(g,String(n).padStart(10,'0')+' / 9192631770',cam([-1.6,0,-.65]),A,15);
    TOPL(g,'one period: 108.783 ps · wavelength 32.6123 mm',cam([-2.3,0,1.35]),A,14);
    """+TL('1 s = 9192631770 periods of Δν_Cs','the caesium hyperfine wave (cream) running past a counter that reaches a second at 9192631770')+r"""
    return 'a cream wave running across the canvas above a ticking ten-digit counter and a green dot'; """],flat=True))

sp(n='02', slot=2, when=1983, who='in 2 · the metre', mode='si', slug='speed-of-light-metre', name='A Metre Made of Light', check='R.checkMetre()', zoom=1.35, blurb=B_,
   eli5="A metre used to be a mark on a metal bar kept in France. But bars can bend, rust, and grow in the heat. In 1983 scientists decided instead: light always travels at the same speed, so let's make that speed exact, 299,792,458 metres every second, with no rounding and no error, ever. Then a metre is simply how far light goes in a tiny slice of a second. The speed of light isn't measured anymore; it's the ruler. The page sends a pulse of light along a metre stick.",
   grown="Since 1983 c = 299792458 m/s exactly; the metre is the path of light in 1/299792458 s, 30.663319 caesium periods of light travel. Rounding c to 3×10⁸ shifts every metre by {F:checkMetre(3e8):by} relative, against the 1972 laser measurement of 299792456.2 m/s, and is caught. The drawing sends a light pulse down a metre stick against a clock.",
   draw=DSI(["",r"""
    slab(g,cam,-2,2,-.05,.05,-.3,-.2,'#e8d8a0',.9); for(let i=0;i<=10;i++) line(g,[cam([-2+i*.4,0,-.2]),cam([-2+i*.4,0,-.1])],'#0a0e0c',2);
    const u=(t*.4)%1; g.shadowColor='#ffffff'; g.shadowBlur=20; BALL(g,cam([-2+u*4,0,.05]),7,'#ffffff'); g.shadowBlur=0; mono(g,(u*3.33564).toFixed(3)+' ns',cam([-2+u*4-.2,0,.25]),A,12);
    TOPL(g,'1 m = light’s path in 1/299792458 s = 3.33564 ns',cam([-2.3,0,1.35]),A,14);
    """+TL('c = 299792458 m/s, exact since 1983','a pulse of light (white) crossing a metre stick (cream) in 3.33564 nanoseconds')+r"""
    return 'a cream bar with tick marks and a bright white dot crossing it with a running time label'; """],flat=True))

sp(n='03', slot=3, when=2019, who='in 3 · the kilogram', mode='si', slug='planck-kilogram', name='A Kilogram Made of Frequency', check='R.checkKilogram()', zoom=1.35, blurb=B_,
   eli5="This is the strangest one. How can you define a weight using light? Einstein showed mass is a kind of energy, and Planck showed energy comes in little packets whose size depends on how fast a wave wiggles. Put those together and a mass is the same as a very, very fast wiggle. So in 2019, scientists fixed Planck's constant exactly, and now a kilogram is defined through it, the caesium tick and the speed of light. The page shows a kilogram turning into a frequency.",
   grown="With h = 6.62607015×10⁻³⁴ J s exact, 1 kg = 1.4755214×10⁴⁰ hΔν_Cs/c², the energy of a 1.3564×10⁵⁰ Hz photon. Using ħ = h/2π in place of h gives {F:checkKilogram(1.0545718176461565e-34):kilogram} hΔν/c², against the Kibble-balance measurement of h, and is caught. The drawing turns a weight into a wave.",
   draw=DSI(["",r"""
    slab(g,cam,-1.9,-1.3,-.3,.3,-.6,0,'#e8d8a0',.95); mono(g,'1 kg',cam([-1.8,0,-.3]),'#0a0e0c',14); mono(g,'= mc² = hν',cam([-1.15,0,-.3]),A,15);
    const P=[]; for(let x=-.3;x<=2.2;x+=.004) P.push(cam([x,0,-.3+.3*Math.sin(x*60-t*10)*Math.exp(-((x-.9)**2))])); line(g,P,'#3a8a5a',1.6);
    TOPL(g,'1 kg = 1.4755214×10⁴⁰ hΔν_Cs/c²',cam([-2.3,0,1.35]),A,15);
    """+TL('m = hν/c²: the kilogram fixed through h','a kilogram (cream) set equal to a wave of frequency 1.3564×10⁵⁰ Hz (green, drawn slowed)')+r"""
    return 'a cream block on the left labelled 1 kg, with a tight green wave packet running to the right'; """],flat=True))

sp(n='04', slot=4, when=2019, who='in 4 · the ampere', mode='si', slug='elementary-charge-ampere', name='Counting Charges', check='R.checkAmpere()', zoom=1.35, blurb=B_,
   eli5="Electric current is lots of tiny charges flowing along a wire, like cars on a road. The ampere used to be defined by how hard two wires push on each other, which is very hard to measure well. Since 2019, the charge of one electron is fixed exactly, so one ampere is simply a count: about 6.2 billion billion electron charges passing every second. Current became something you count, not something you weigh. The page counts charges flowing past a gate.",
   grown="With e = 1.602176634×10⁻¹⁹ C exact, 1 A = 6.2415090745×10¹⁸ elementary charges per second; before 2019 the ampere was the current producing 2×10⁻⁷ N per metre between parallel wires. e rounded to 1.6×10⁻¹⁹ gives {F:checkAmpere(1.6e-19):second} charges per second, off by far more than e’s measured uncertainty, and is caught. The drawing streams charges through a counting gate.",
   draw=DSI(["",r"""
    slab(g,cam,-2.2,2.2,-.15,.15,-.2,-.1,'#3a6a4a',.9); for(let k=0;k<26;k++){ const x=-2.2+((t*.5+k/26)%1)*4.4; BALL(g,cam([x,0,-.05]),4,'#e8d8a0'); }
    line(g,[cam([0,0,-.4]),cam([0,0,.4])],'#ffffff',2); mono(g,'gate',cam([-.12,0,.48]),B,12);
    TOPL(g,'1 A = 6.2415090745×10¹⁸ charges per second',cam([-2.3,0,1.35]),A,15);
    """+TL('1 A = 1/e charges per second, e exact since 2019','charges (cream) flowing along a wire past a counting gate')+r"""
    return 'a green bar with cream dots streaming along it through a white vertical gate'; """],flat=True))

sp(n='05', slot=5, when=2019, who='in 5 · the kelvin', mode='si', slug='boltzmann-kelvin', name='Temperature as Jiggling', check='R.checkKelvin()', zoom=1.35, blurb=B_,
   eli5="What is temperature really? It's how hard the atoms are jiggling. Hot things jiggle a lot; cold things jiggle a little. The kelvin used to be defined by the exact point where ice, water and steam can all exist together. Since 2019, it's defined by fixing the link between temperature and jiggling energy, called Boltzmann's constant. Now that special water point is something we measure, not something we decree. The page shows atoms jiggling harder as the thermometer rises.",
   grown="With k = 1.380649×10⁻²³ J/K exact, kT at the water triple point (273.16 K, now measured) is 23.5391 meV; the molar gas constant R = kN_A = 8.314462618 J/(mol K) is exact. Putting R in place of k gives a thermal energy of {F:checkKelvin(8.314):point} meV, against acoustic gas thermometry’s k = R/N_A, and is caught. The drawing jiggles atoms harder as temperature rises.",
   draw=DSI(["",r"""
    const T=.3+.7*(.5+.5*Math.sin(t*.4)); for(let i=0;i<20;i++){ const x0=-1.8+(i%5)*.45, z0=-.8+Math.floor(i/5)*.35; BALL(g,cam([x0+.12*T*Math.sin(t*9+i*3),0,z0+.12*T*Math.cos(t*7+i*5)]),6,'#e8d8a0'); }
    slab(g,cam,1.4,1.6,-.1,.1,-1,.6,'rgba(232,216,160,.25)',1); slab(g,cam,1.43,1.57,-.07,.07,-1,-1+T*1.6,'#c84a3a',.9); mono(g,(T*400).toFixed(0)+' K',cam([1.7,0,-1+T*1.6]),A,13);
    TOPL(g,'water triple point: kT = 23.5391 meV · R = kN_A exact',cam([-2.3,0,1.35]),A,14);
    """+TL('k = 1.380649×10⁻²³ J/K: temperature as energy','atoms (cream) jiggling harder as the thermometer (red) rises')+r"""
    return 'a grid of cream balls jiggling, more as a red thermometer column rises'; """],flat=True))

sp(n='06', slot=6, when=2019, who='in 6 · the mole', mode='si', slug='avogadro-mole', name='A Number, Not a Weight', check='R.checkMole()', zoom=1.35, blurb=B_,
   eli5="Chemists count atoms in bunches, the way bakers count eggs by the dozen. Their bunch is called a mole, and it's a giant number: about 602 thousand billion billion. It used to mean 'however many atoms are in 12 grams of carbon'. Since 2019 it's just the number itself, fixed exactly. Funny result: 12 grams of carbon-12 is now very slightly not exactly one mole, off by a few billionths of a gram. The page piles atoms onto a scale.",
   grown="With N_A = 6.02214076×10²³ mol⁻¹ exact, a mole of carbon-12 weighs 11.9999999959 g, no longer exactly 12 g. N_A rounded to 6.022×10²³ gives {F:checkMole(6.022e23):carbon} g, a deviation far beyond the silicon-sphere count’s 1.2×10⁻⁸, and is caught. The drawing piles atoms onto a balance until it reads 12 g.",
   draw=DSI(["",r"""
    line(g,[cam([-1.4,0,-.4]),cam([1.4,0,-.4])],'#ffffff',3); line(g,[cam([0,0,-.4]),cam([0,0,-1])],'#ffffff',2.5);
    const n=Math.min(40,Math.floor((t*6)%60)); for(let i=0;i<n;i++) BALL(g,cam([-1.3+(i%8)*.12,0,-.3+Math.floor(i/8)*.11]),5,'#e8d8a0'); mono(g,(12*n/40).toFixed(1)+' g',cam([.6,0,-.25]),A,15);
    TOPL(g,'N_A = 6.02214076×10²³ · carbon-12 mole = 11.9999999959 g',cam([-2.3,0,1.35]),A,14);
    """+TL('a mole is N_A entities, counted','atoms (cream) piling onto a balance toward 12 grams of carbon-12')+r"""
    return 'a white balance beam with cream balls piling onto its left side and a gram reading on the right'; """],flat=True))

sp(n='07', slot=7, when=2019, who='CENTRE · seven numbers', mode='si', slug='seven-constants-2019', name='The Centre: Seven Numbers, Fixed Forever', check='R.checkSI()', zoom=1.3, blurb=B_,
   eli5="This is the middle. On 20 May 2019, the whole world's system of measurement changed at once. Instead of metal lumps and marks on bars, every unit was rebuilt from seven numbers of nature, fixed exactly, never to be measured again: the caesium tick, the speed of light, Planck's constant, the electron's charge, Boltzmann's constant, Avogadro's number, and a number for how bright green light looks. Anybody, anywhere, even aliens, could rebuild our units from them. The quantum volt and ohm from the last two shelves became exact too. The page shows the seven numbers holding up all the units.",
   grown="20 May 2019: Δν_Cs = 9192631770 Hz, c = 299792458 m/s, h = 6.62607015×10⁻³⁴ J s, e = 1.602176634×10⁻¹⁹ C, k = 1.380649×10⁻²³ J/K, N_A = 6.02214076×10²³ mol⁻¹, K_cd = 683 lm/W. With them K_J = 483597.8484 GHz/V and R_K = 25812.80745 Ω became exact, moving the practical volt by 1.0667×10⁻⁷ and the ohm by −1.7794×10⁻⁸ from their 1990 conventions; the Faraday constant eN_A = 96485.33212 C/mol is exact. Keeping the 1990 Josephson value as exact, or rounding N_A in the Faraday constant to give {F:checkSI(undefined,6.022e23):constant} C/mol, is caught. The drawing sets seven constants as pillars under seven units.",
   draw=DSI(["",r"""
    const CN=['Δν_Cs','c','h','e','k','N_A','K_cd'], UN=['s','m','kg','A','K','mol','cd'];
    for(let i=0;i<7;i++){ const x=-1.95+i*.65, hh=.9+.05*Math.sin(t+i); slab(g,cam,x-.18,x+.18,-.18,.18,-1,-1+hh,'#3a6a4a',.95); mono(g,CN[i],cam([x-.15,0,-1.15]),A,12); BALL(g,cam([x,0,-1+hh+.12]),12,'#e8d8a0'); mono(g,UN[i],cam([x-.06,0,-1+hh+.08]),'#0a0e0c',13); }
    line(g,[cam([-2.2,0,.15]),cam([2.2,0,.15])],'#e8d8a0',2);
    TOPL(g,'20 May 2019 · seven constants exact · volt moved 1.0667×10⁻⁷, ohm −1.7794×10⁻⁸',cam([-2.3,0,1.35]),A,13);
    """+TL('seven exact constants, seven units','seven constants (green pillars) each holding up one base unit (cream)')+r"""
    return 'seven green pillars in a row, each topped with a cream disc labelled with a unit symbol, a cream line resting across them'; """],flat=True))

sp(n='08', slot=8, when=1979, who='out 1 · the candela', mode='si', slug='candela-green-light', name='The Unit Built on Your Eye', check='R.checkCandela()', zoom=1.35, blurb=B_,
   eli5="One unit is special because it's about people: the candela, which measures how bright light looks to a human eye. Our eyes are most sensitive to green light, the colour of leaves in the sun. So the definition picks one exact green, light that wiggles 540 trillion times a second, and says how bright a certain amount of it looks. Every lamp and screen brightness label goes back to this. The page draws the rainbow with the eye's sensitivity curve peaking at green.",
   grown="Since 1979 (a fixed K_cd in 2019): the luminous efficacy of 540×10¹² Hz radiation is exactly 683 lm/W; that frequency is 555.171 nm, near the daylight eye’s peak (CIE V(λ), 1924). 600 THz as the defining light sits at {F:checkCandela(600e12):at} nm, far from the peak, and is caught. The drawing spreads a spectrum under an approximate eye-sensitivity curve.",
   draw=DSI(["",r"""
    for(let i=0;i<90;i++){ const nm=380+i*4, x=-2.1+i*.047, hue=270-(nm-380)/320*270; slab(g,cam,x,x+.047,-.05,.05,-1,-.85,'hsl('+hue+',85%,55%)',1); }
    const P=[]; for(let nm=380;nm<=740;nm+=4){ const x=-2.1+(nm-380)/4*.047, v=Math.exp(-.5*((nm-555)/42)**2); P.push(cam([x,0,-.8+v*1.4])); } line(g,P,'#ffffff',2.5);
    const x555=-2.1+(555.171-380)/4*.047; line(g,[cam([x555,0,-.85]),cam([x555,0,.7])],'#e8d8a0',1.5); mono(g,'540 THz = 555.171 nm · 683 lm/W',cam([x555+.08,0,.6]),A,13);
    TOPL(g,'the eye’s daylight peak (curve approximate)',cam([-2.3,0,1.35]),B,13);
    """+TL('K_cd = 683 lm/W at 540 THz (555.171 nm)','the visible spectrum with the eye’s daylight sensitivity (white, approximate), peaking at the defining green')+r"""
    return 'a rainbow strip along the bottom with a white bell curve rising over the green and a cream vertical line at its peak'; """],flat=True))

sp(n='09', slot=9, when=1889, who='out 2 · Le Grand K', mode='si', slug='le-grand-k', name='The Cylinder in the Vault', check='R.checkGrandK()', zoom=1.35, blurb=B_,
   eli5="For 130 years, the kilogram was one small metal cylinder, about the size of a golf ball, kept under three glass jars in a vault near Paris. Everyone's kilograms were compared to it. But when scientists checked it against its official copies over the years, they had drifted apart by about 50 millionths of a gram: an eyelash's worth! Nobody could say whether the original had lost weight or the copies had gained. By 2017, new instruments were five times more precise than that drift, so the cylinder retired. The page shows it under its jars.",
   grown="The International Prototype Kilogram (1889), platinum–iridium, kept under three bell jars at Sèvres; its official copies drifted from it by about 50 μg per century at the periodic verifications, 50 parts per billion, 5.5 times the 9.1 parts per billion of the NRC Kibble balance (2017). A drift of 5 μg would sit inside the Kibble balance’s reach and is caught, against the measured 50 μg. The drawing sets the cylinder under its bell jars.",
   draw=DSI(["",r"""
    slab(g,cam,-.25,.25,-.25,.25,-.9,-.42,'#c8c0a8',.98); for(let j=0;j<3;j++){ const r=.5+j*.18, top=-.1+j*.25, P=[]; for(let k=0;k<=40;k++){ const a=Math.PI*k/40; P.push(cam([r*Math.cos(a),0,-.9+(top+.9)*Math.sin(a)])); } line(g,P,'rgba(232,216,160,'+(.6-j*.15)+')',2); }
    const d=.5+.5*Math.sin(t*.3); mono(g,'copies drift: '+(d*50).toFixed(0)+' μg',cam([.95,0,-.6]),'#c84a3a',13);
    TOPL(g,'drift ~50 μg per century = 50 ppb · Kibble 2017: 9.1 ppb',cam([-2.3,0,1.35]),A,14);
    """+TL('Le Grand K, 1889–2019','the platinum–iridium cylinder under its three bell jars · the copies drift around it')+r"""
    return 'a small pale cylinder under three nested cream arches, with a red drift label beside it'; """],flat=True))

sp(n='10', slot=10, when=2017, who='out 3 · the sphere', mode='si', slug='silicon-sphere-avogadro', name='The Roundest Thing Ever Made', check='R.checkSphere()', zoom=1.35, blurb=B_,
   eli5="Another way to make a perfect kilogram: count its atoms! Scientists made a ball of super-pure silicon, almost every atom the same kind, about the size of a grapefruit, so round that if it were blown up to the size of the Earth, its tallest bump would be only a few metres high. They measured exactly how far apart its atoms sit, worked out how many there are, about 21 million billion billion, and that gave Avogadro's number. The page spins the shiny sphere.",
   grown="A 1 kg sphere of silicon enriched to 99.99% ²⁸Si (density 2329 kg/m³) is 93.60 mm across and holds 2.15254×10²⁵ atoms; X-ray crystal density measurements on such spheres (Avogadro project, 2017) fixed N_A to 1.2×10⁻⁸. Natural silicon’s molar mass gives {F:checkSphere(0.0280855):sphere} atoms and is caught. The drawing spins the sphere with its lattice glinting.",
   draw=DSI(["",r"""
    const c0=cam([0,0,-.1]); const gr=g.createRadialGradient(c0[0]-40,c0[1]-40,10,c0[0],c0[1],150); gr.addColorStop(0,'#ffffff'); gr.addColorStop(.4,'#9aa8a0'); gr.addColorStop(1,'#1a2a22'); g.fillStyle=gr; g.beginPath(); g.arc(c0[0],c0[1],140,0,6.283); g.fill();
    for(let i=0;i<8;i++){ const a=t*.4+i*.785, x=c0[0]+110*Math.cos(a), y=c0[1]+30*Math.sin(a*2); dot(g,[x,y],2,'rgba(232,216,160,.7)'); }
    mono(g,'93.60 mm · 2.15254×10²⁵ atoms of ²⁸Si',cam([-1.2,0,-1.25]),A,14);
    TOPL(g,'counting atoms gave N_A to 1.2×10⁻⁸',cam([-2.3,0,1.35]),B,13);
    """+TL('1 kg of ²⁸Si: 93.60 mm, 2.15254×10²⁵ atoms','a polished silicon-28 sphere, its atoms glinting as it turns')+r"""
    return 'a large shaded grey sphere with a bright highlight and small cream glints moving around it'; """],flat=True))

sp(n='11', slot=11, when=1978, who='out 4 · GPS', mode='si', slug='gps-relativity', name='Your Phone Knows Einstein', check='R.checkGPS()', zoom=1.35, blurb=B_,
   eli5="Your phone finds where you are by listening to clocks on satellites and timing how long their signals take to arrive. Light goes about 30 centimetres in a billionth of a second, so the clocks must be amazingly good. But here's the twist: Einstein says clocks run faster where gravity is weaker, up in space, and slower when they move fast. Add both up and the satellite clocks gain about 38 millionths of a second every day. Ignore that, and your map would be wrong by over 11 kilometres a day! So the satellites are built ticking slightly slow on purpose. The page shows a satellite and its clock.",
   grown="GPS (first satellite 1978): 1 ns is 29.98 cm of range; at orbit radius 26561.75 km the satellite clocks gain 45.72 μs/day from weaker gravity and lose 7.21 μs/day from speed, net 38.51 μs/day, 11.54 km/day if ignored; the computed rate 4.4567×10⁻¹⁰ is within 0.3% of the 4.4673×10⁻¹⁰ offset (10.22999999543 MHz for 10.23 MHz) the clocks are built with. Special relativity alone gives a rate of {F:checkGPS(false):rate} and is caught. The drawing circles a satellite around the Earth with its clock gaining.",
   draw=DSI(["",r"""
    const E0=cam([0,0,-.2]); g.fillStyle='#1a3a5a'; g.beginPath(); g.arc(E0[0],E0[1],70,0,6.283); g.fill(); const P=[]; for(let k=0;k<=60;k++){ const a=k/60*6.283; P.push(cam([1.5*Math.cos(a),0,-.2+1.0*Math.sin(a)])); } line(g,P,'rgba(232,216,160,.4)',1.2);
    const a=t*.3; const s=cam([1.5*Math.cos(a),0,-.2+1.0*Math.sin(a)]); g.fillStyle='#e8d8a0'; g.fillRect(s[0]-8,s[1]-5,16,10); line(g,[[s[0]-22,s[1]],[s[0]+22,s[1]]],'#3a8a5a',3);
    mono(g,'+'+((t*5)%100*0.3851).toFixed(2)+' μs',[s[0]+14,s[1]-12],A,12);
    TOPL(g,'gravity +45.72, speed −7.21: net +38.51 μs/day = 11.54 km/day',cam([-2.3,0,1.35]),A,14);
    """+TL('Δf/f = 4.4567×10⁻¹⁰, built into every GPS clock','a GPS satellite (cream, green panels) on its orbit around the Earth, its clock gaining')+r"""
    return 'a dark blue Earth with a faint elliptical orbit and a small cream satellite with green panels moving along it'; """],flat=True))

sp(n='12', slot=12, when=2024, who='out 5 · optical clocks', mode='si', slug='optical-lattice-clocks', name='Clocks That Tick With Light', check='R.checkOptical()', zoom=1.35, blurb=B_,
   eli5="Caesium clocks tick about 9 billion times a second. Newer clocks use atoms like strontium that tick with visible light, almost 47 thousand times faster, about 429 trillion ticks a second. More ticks means finer slices of time, like a ruler with more marks. The best of them are so steady that if one had started at the Big Bang, it would be off by less than half a second today! They're so sensitive they can feel the difference in time if you lift them just a few centimetres. The page compares the slow caesium wave with the fast light wave.",
   grown="Strontium’s lattice clock transition: 429228004229873 Hz, 46692.61 ticks per caesium tick, each 2.3298 fs; the best optical clocks reach uncertainties near 10⁻¹⁸, 0.436 s over 13.8 billion years. A caesium-level 10⁻¹⁶ claimed for optical clocks would drift {F:checkOptical(1e-16):drift} s over that time and is caught. The drawing runs a slow caesium wave beside a fast optical one.",
   draw=DSI(["",r"""
    const P=[],Q=[]; for(let x=-2.2;x<=2.2;x+=.004){ P.push(cam([x,0,.35+.25*Math.sin(x*3-t*2)])); Q.push(cam([x,0,-.45+.25*Math.sin(x*90-t*30)])); } line(g,P,'#e8d8a0',2.5); line(g,Q,'#3a8a5a',1);
    mono(g,'caesium: 9.19 GHz',cam([-2.2,0,.75]),A,13); mono(g,'strontium: 429228004229873 Hz (drawn slowed)',cam([-2.2,0,-.9]),A,13);
    TOPL(g,'46692.61 Sr ticks per Cs tick · 10⁻¹⁸: 0.436 s since the Big Bang',cam([-2.3,0,1.35]),A,14);
    """+TL('ν_Sr / Δν_Cs = 46692.61','a caesium wave (cream) beside the far faster optical wave of strontium (green)')+r"""
    return 'a slow cream wave above a densely packed green wave'; """],flat=True))

sp(n='13', slot=13, when=2030, who='out 6 · a new second?', mode='si', slug='redefining-the-second', name='The Second, Rewritten?', check='R.checkRedefine()', zoom=1.35, blurb=B_,
   eli5="Since light clocks are about a hundred times better than caesium clocks, scientists want to rewrite the definition of the second. But it's tricky: which atom do you pick, strontium, ytterbium, or one of several others? Or do you use a team of them together? Every country's timekeeping must agree, and old caesium clocks must still work. The plan had the world's measurement meeting in 2026 look at the progress, and the big decision is planned for 2030, only if everyone agrees and the rules are met. That's why this page is AMBER: it's proposed, not decided. The page shows the candidates waiting.",
   grown="Caesium fountains realise the second to about 10⁻¹⁶ (8.64 ps/day); optical clocks to about 10⁻¹⁸ (0.0864 ps/day). The CCTF roadmap: the October 2026 General Conference to review progress; a decision, if the criteria are met and there is consensus, is set for the 2030 Conference, between a single optical transition and an ensemble. AMBER: proposed, not decided. Declaring the decision taken in 2026 is caught. The drawing sets candidate clocks before an empty definition.",
   draw=DSI(["",r"""
    const C=[['Cs (now)','#e8d8a0'],['Sr','#3a8a5a'],['Yb','#3a8a5a'],['Yb⁺','#3a8a5a'],['Al⁺','#3a8a5a'],['ensemble','#7ae0ff']];
    C.forEach(([l,c],i)=>{ const x=-1.9+i*.76, hh=i===0?.4:.75+.05*Math.sin(t+i); slab(g,cam,x-.2,x+.2,-.2,.2,-1,-1+hh,c,.9); mono(g,l,cam([x-.22,0,-1.2]),A,12); });
    slab(g,cam,-1,1,-.05,.05,.25,.65,'rgba(255,176,58,.15)',1); mono(g,'1 s = ?',cam([-.25,0,.43]),'#ffb03a',18);
    mono(g,'AMBER: decision set for 2030, not before',cam([-2.3,0,-1.4]),'#ffb03a',14);
    TOPL(g,'Cs: 10⁻¹⁶ (8.64 ps/day) · optical: 10⁻¹⁸ (0.0864 ps/day)',cam([-2.3,0,1.35]),A,14);
    """+TL('a new definition of the second: proposed for 2030','candidate optical clocks (green), an ensemble (cyan) and today’s caesium (cream) before an empty definition · AMBER')+r"""
    return 'six bars of different heights, the first short and cream, four green, one cyan, below an amber box reading 1 s = ?'; """],flat=True))

sp(n='14', slot=None, when=None, who='the critic of all', mode='si', slug='critic-of-the-si', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because the new second isn't decided yet. It throws out three ideas. 'The speed of light is something we measure': no, since 1983 it's fixed exactly; it's the ruler. '12 grams of carbon is exactly one mole': not anymore, it's off by a few billionths of a gram. 'The second has already been rewritten with light clocks': not yet, the decision is set for 2030. Then it re-checks every page ever built here, and every planted mistake was first held up against real measurements to prove it's truly wrong.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'every SI unit rests on fixed constants' and 'the kilogram no longer depends on a cylinder'; rejected 'the speed of light is measured' (exact since 1983), '12 g of carbon-12 is exactly a mole' (11.9999999959 g), 'the second is already redefined' (decision set for 2030). A critic with tests off passes all five and is caught. Every planted fault carries a probe against measured data; arrows are checked as directions before build. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('si',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'fixed, not measured',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the seven exact numbers · weakest: a new second',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/si_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv24=slot_svg
def slot_svg(slot, when, who): return _sv24(slot,when,who).replace('the quantum Hall effect','the 2019 SI')
