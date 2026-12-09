exec(open('/home/claude/mayhem/qc_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("qc:['#0a0c10','#3a4a5a']};","qc:['#0a0c10','#3a4a5a'],sc:['#06101a','#2a5a7a']};")
INK = INK.replace("} else if(mode==='qc'){", "} else if(mode==='sc'){ g.globalAlpha=.2; for(let i=0;i<50;i++){ const x=(i*61.7)%k2.w, y=(i*89.3)%k2.h; g.strokeStyle=i%3?'#c8f0ff':'#a88aff'; g.beginPath(); g.moveTo(x-6,y); g.lineTo(x+6,y); g.moveTo(x,y-6); g.lineTo(x,y+6); g.moveTo(x-4,y-4); g.lineTo(x+4,y+4); g.moveTo(x+4,y-4); g.lineTo(x-4,y+4); g.stroke(); } } else if(mode==='qc'){",1)
assert INK!=_o and "mode==='sc'" in INK
ART = ART.replace("const P={qc:","const P={sc:['#1a3a5a','#06101a','#02060a'],qc:")
ART = ART.replace("||kind==='qc'){","||kind==='qc'||kind==='sc'){")
assert "sc:['#1a3a5a'" in ART and "kind==='sc'" in ART
SCX=r"""const FIELDLINES=(g,cam,expel,t)=>{ for(let k=-5;k<=5;k++){ const P=[]; for(let x=-2.2;x<=2.2;x+=.04){ const z0=k*.18; let z=z0; if(expel){ const r=Math.hypot(x,z0); if(r<.75) z=z0+(z0>=0?1:-1)*(.75-r)*1.2; } P.push(cam([x,0,z])); } line(g,P,'rgba(168,138,255,.75)',1.6); } };"""
def DS2(body, flat=False):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('sc',[b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1933, who='in 1 · Meissner', mode='sc', slug='meissner-london-depth', name='The Metal That Pushes Magnets Away', check='R.checkLondon()', zoom=1.35, blurb=B_,
   eli5="When some metals get extremely cold, they become superconductors: electricity flows through them with no resistance at all. But they do something even stranger: they push magnetic fields out of themselves! The field can only sneak in a tiny distance, a few hundredths of a millionth of a metre, then it's gone. That's why a magnet can float above a superconductor. The page shows field lines bending around the cold metal instead of going through.",
   grown="Meissner and Ochsenfeld (1933): a sample cooled in a field expels it. London (1935): B(x) = B₀e^(−x/λ), λ = √(m/μ₀ne²) = 16.80 nm for n = 10²⁹ m⁻³; 0.26% remains at 100 nm (measured: Nb 39 nm, Pb 37 nm). A density of 10²⁵ gives λ = {F:checkLondon(1e25):lambda} nm, far from any measured metal, and is caught. The drawing bends field lines around a superconducting sphere as it cools.",
   draw=DS2(["",r"""
    const cold=((t*.2)%2)>1; FIELDLINES(g,cam,cold,t); const P=[]; for(let k=0;k<=60;k++){ const a=k/60*6.283; P.push(cam([.6*Math.cos(a),0,.6*Math.sin(a)])); } line(g,P,cold?'#c8f0ff':'#7a8a9a',3);
    mono(g,cold?'cold: field pushed out':'warm: field passes through',cam([-2.3,0,1.35]),A,15); mono(g,'λ = 16.80 nm · 0.26% left at 100 nm',cam([-2.3,0,-1.35]),B,13);
    """+TL('B = B₀ e^(−x/λ), λ = √(m/μ₀ne²) = 16.80 nm','field lines (violet) passing through a warm metal, then bending around it when it superconducts')+r"""
    return 'violet horizontal field lines that pass straight through a circle, then bow around it when the circle turns icy white'; """]))

sp(n='02', slot=2, when=1956, who='in 2 · the gap', mode='sc', slug='bcs-energy-gap', name='Partners Who Won’t Split', check='R.checkGap()', zoom=1.35, blurb=B_,
   eli5="Why does electricity flow with no resistance? In a superconductor, electrons team up in pairs, called Cooper pairs, and pairs move together like dancers holding hands. To knock one off course, you'd have to break a pair apart, and that costs a little chunk of energy called the gap. When things are cold enough, nothing has that much energy to spare, so nothing can slow the pairs down. The page shows pairs gliding past bumps that can't break them.",
   grown="Cooper (1956): any attraction binds electron pairs near the Fermi surface. BCS: Δ(0) = (π/e^γ)kT_c = 1.764 kT_c; niobium (T_c = 9.25 K): 1.406 meV, against about 1.5 measured. A niobium T_c read as 92.5 K gives a gap of {F:checkGap(92.5):gap} meV and is caught. The drawing glides paired electrons through a lattice whose jiggles carry less than the gap.",
   draw=DS2(["",r"""
    for(let i=-4;i<=4;i++) for(let j=-2;j<=2;j++) dot(g,cam([i*.5+.03*Math.sin(t*5+i*j),0,j*.45]),4,'rgba(200,240,255,.5)');
    for(let k=0;k<4;k++){ const x=-2.2+((t*.4+k*.27)%1)*4.4, z=-.7+k*.45; BALL(g,cam([x,0,z]),5,'#a88aff'); BALL(g,cam([x+.15,0,z+.05]),5,'#a88aff'); line(g,[cam([x,0,z]),cam([x+.15,0,z+.05])],'#ffffff',1.5); }
    mono(g,'niobium: Δ = 1.764 kT_c = 1.406 meV',cam([-2.3,0,1.35]),A,15); mono(g,'pairs (violet) glide; nothing has the energy to split them',cam([-2.3,0,-1.35]),B,13);
    """+TL('Δ(0) = 1.764 kT_c = 1.406 meV (Nb)','electron pairs gliding through a vibrating lattice without breaking')+r"""
    return 'pairs of violet balls linked by short white lines gliding left to right through a grid of faintly jiggling dots'; """]))

sp(n='03', slot=3, when=1957, who='in 3 · 3.53', mode='sc', slug='bcs-ratio', name='One Number for Every Superconductor', check='R.checkBCS()', zoom=1.35, blurb=B_,
   eli5="The theory that explained superconductors, named BCS after the three scientists who found it, made a bold prediction: one special number should be the same for every ordinary superconductor, no matter which metal. Measure how much energy it takes to break a pair, divide by the temperature where superconducting starts, and you should always get about 3.53. Experiments on aluminium and tin got just that. It won a Nobel Prize. The page compares the theory's number with measured metals.",
   grown="2Δ/kT_c = 2π e^{−γ} = 3.5278 (Euler's γ = 0.5772156649), for weak coupling (BCS, 1957; Nobel 1972); aluminium and tin measure near 3.5, lead and mercury higher (strong coupling, about 4.3–4.6). Dropping Euler's constant gives {F:checkBCS(0):ratio} and is caught. The drawing sets the BCS line against measured ratios as bars.",
   draw=DS2(["",r"""
    const Y=v=>-1+v/5*2.2; line(g,[cam([-2.2,0,Y(3.5278)]),cam([2.2,0,Y(3.5278)])],'#ffffff',2); mono(g,'BCS 3.5278',cam([1.2,0,Y(3.5278)+.1]),A,13);
    [['Al',3.53,'#c8f0ff'],['Sn',3.5,'#c8f0ff'],['Nb',3.8,'#a88aff'],['Pb',4.38,'#ff9aaa']].forEach(([l,v,c],i)=>{ const x=-1.8+i*1.0; slab(g,cam,x-.2,x+.2,-.2,.2,-1,Y(v),c,.9); mono(g,l,cam([x-.08,0,-1.25]),A,13); });
    mono(g,'2Δ/kT_c = 2π e^{−γ}',cam([-2.3,0,1.35]),A,15); mono(g,'weak coupling near the line; lead couples strongly',cam([-2.3,0,1.08]),B,12);
    """+TL('2Δ/kT_c = 2π e^{−γ} = 3.5278','the BCS prediction (white) against measured ratios for four metals (approximate)')+r"""
    return 'a white horizontal line with four bars, the first two reaching it, the last two rising above it'; """],flat=True))

sp(n='04', slot=4, when=1950, who='in 4 · isotopes', mode='sc', slug='isotope-effect', name='Heavier Atoms, Colder Start', check='R.checkIsotope()', zoom=1.35, blurb=B_,
   eli5="Here's the clue that cracked the mystery. Scientists made mercury from slightly heavier atoms, and it only started superconducting at a slightly colder temperature. Why would the weight of the atoms matter for electrons? Because the atoms' wiggling is what glues the electrons into pairs! Heavier atoms wiggle more slowly, the glue is weaker, and you need it colder. The page compares two kinds of mercury and their starting temperatures.",
   grown="T_c ∝ M^−α with α = ½: mercury at mass 199.5 (4.185 K) and 203.4 gives 4.1447 K, a 40.3 mK drop, as measured (Maxwell; Reynolds, Serin, Wright and Nesbitt, 1950), pointing to phonon-mediated pairing. With no isotope effect (exponent 0) the heavier sample would stay at {F:checkIsotope(0):Tc} K, contradicting the measured drop, and is caught. The drawing vibrates two lattices of different mass, the heavier one slower.",
   draw=DS2(["",r"""
    for(let s=0;s<2;s++){ const x0=s?.8:-1.6, w=s?5.3:6; for(let i=0;i<4;i++) for(let j=0;j<4;j++) BALL(g,cam([x0+i*.25+.04*Math.sin(t*w+i+j),0,-.5+j*.3]),s?7:6,s?'#a88aff':'#c8f0ff'); }
    mono(g,'199.5: 4.185 K',cam([-1.8,0,.9]),A,13); mono(g,'203.4: 4.1447 K',cam([.6,0,.9]),A,13); mono(g,'T_c ∝ M^−½: 40.3 mK colder',cam([-2.3,0,1.35]),A,15);
    """+TL('T_c ∝ M^−½: 4.185 K → 4.1447 K','two mercury lattices: lighter atoms (left) vibrate faster than heavier ones (right)')+r"""
    return 'two small grids of balls jiggling, the left pale and quicker, the right violet and slower'; """]))

sp(n='05', slot=5, when=1961, who='in 5 · pairs', mode='sc', slug='flux-quantum-pairs', name='Magnetism Counted in Pairs', check='R.checkFlux()', zoom=1.35, blurb=B_,
   eli5="If you make a ring out of superconductor, the magnetism trapped inside it can't be any amount: it comes in tiny fixed steps, like stairs instead of a ramp. When scientists measured the size of one step in 1961, it was exactly what you'd expect if the electricity were carried by pairs of electrons, not single ones. It was the direct proof of the pairs. The page fills a ring with magnetism one step at a time.",
   grown="Flux quantisation Φ = nΦ₀, Φ₀ = h/2e = 2.0678×10⁻¹⁵ Wb (Deaver and Fairbank; Doll and Näbauer, 1961; London had guessed h/e). Single electrons as carriers give {F:checkFlux(1):quantum} Wb, twice the measured step, and are caught. The drawing threads a superconducting ring with flux in whole quanta.",
   draw=DS2(["",r"""
    const n=Math.floor((t*.8)%6); const P=[]; for(let k=0;k<=60;k++){ const a=k/60*6.283; P.push(cam([1.0*Math.cos(a),1.0*Math.sin(a)*.35,0])); } line(g,P,'#c8f0ff',6);
    for(let i=0;i<n;i++){ const x=-.4+i*.2; line(g,[cam([x,0,-1.1]),cam([x,0,1.1])],'#a88aff',2.5); } mono(g,'Φ = '+n+' Φ₀',cam([1.2,0,.4]),A,15);
    mono(g,'Φ₀ = h/2e = 2.0678×10⁻¹⁵ Wb',cam([-2.3,0,1.35]),A,15); mono(g,'the 2 is the pair',cam([-2.3,0,-1.35]),B,13);
    """+TL('Φ₀ = h/2e = 2.0678×10⁻¹⁵ Wb','a superconducting ring threaded by flux lines that arrive one whole quantum at a time')+r"""
    return 'a white ring with violet vertical lines threading it, one more appearing at a time'; """]))

sp(n='06', slot=6, when=1911, who='in 6 · the limit', mode='sc', slug='critical-field-lead', name='A Field Too Strong', check='R.checkCritical()', zoom=1.35, blurb=B_,
   eli5="Superconductors aren't invincible. Put them in a strong enough magnetic field, or warm them a bit too much, and they suddenly turn back into ordinary metal. There's a boundary, like a dome on a map of temperature and field: inside the dome, superconducting; outside, normal. For lead at the temperature of liquid helium, the field can't go past about 53 thousandths of a tesla. Engineers must always stay inside the dome. The page draws the dome and a point that wanders out of it.",
   grown="H_c(T) = H_c(0)[1 − (T/T_c)²] for type-I lead: H_c(0) = 80.3 mT, T_c = 7.19 K, so 52.90 mT at 4.2 K (Kamerlingh Onnes found superconductivity in mercury in 1911 and soon saw fields destroy it). Lead at 8 K is above T_c and not superconducting at all, and is caught. The drawing plots the H–T phase boundary with a probe point crossing it.",
   draw=DS2(["",r"""
    const X=T=>-2.2+T/8*4.4, Y=H=>-1+H/90*2.2; const P=[]; for(let T=0;T<=7.19;T+=.05) P.push(cam([X(T),0,Y(80.3*(1-(T/7.19)**2))])); line(g,P,'#c8f0ff',3.5); mono(g,'superconducting',cam([X(1.2),0,Y(25)]),'#c8f0ff',13); mono(g,'normal metal',cam([X(5.5),0,Y(70)]),'#ff9aaa',13);
    BALL(g,cam([X(4.2),0,Y(52.9)]),7,'#ffffff'); mono(g,'4.2 K: 52.90 mT',cam([X(4.2)+.1,0,Y(52.9)+.1]),A,13); const u=(t*.2)%1, Hp=20+u*60, inside=Hp<80.3*(1-(4.2/7.19)**2); BALL(g,cam([X(4.2),0,Y(Hp)]),5,inside?'#a88aff':'#ff9aaa');
    mono(g,'lead: H_c(0) = 80.3 mT, T_c = 7.19 K',cam([-2.3,0,1.35]),A,15); mono(g,'temperature →',cam([1.2,0,-1.25]),B,12);
    """+TL('H_c = 80.3 mT [1 − (4.2/7.19)²] = 52.90 mT','the dome where lead superconducts, in temperature and field · a probe point leaves it')+r"""
    return 'a pale dome-shaped curve with a white point on it and a small dot rising through it, changing colour as it leaves'; """],flat=True))

sp(n='07', slot=7, when=1962, who='CENTRE · Josephson', mode='sc', slug='josephson-volt', name='The Centre: A Volt Made of Frequency', check='R.checkJosephson()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Put two superconductors very close, with a whisper-thin wall between them, and the electron pairs can tunnel straight through. Now here's the amazing part: put a voltage across the wall, and the current starts to wiggle, at a speed set only by nature's own numbers: about 484 trillion wiggles per second for each volt. It works in reverse too: shine microwaves at the junction and it makes an exact voltage. Today, every precise volt meter in the world is checked against a frequency this way. The page shows a junction and its wiggling current.",
   grown="AC Josephson effect: f = (2e/h)V, K_J = 483597.848 GHz/V (Josephson, 1962; Nobel 1973). Inverse: microwaves at f lock each junction to V = f/K_J; a 10 V standard at 70 GHz needs 69085 junctions in series (programmable arrays since the 1990s); since 2019 e and h, and so K_J, are exact. Carriers of charge e or 4e give K_J = {F:checkJosephson(1):K_J} or {F:checkJosephson(4):K_J} GHz/V, half or double the measured value, and are caught. The drawing oscillates the supercurrent across a junction as the voltage dial turns.",
   draw=DS2(["",r"""
    slab(g,cam,-1.4,-.08,-.4,.4,-.5,.5,'#2a5a7a',.95); slab(g,cam,.08,1.4,-.4,.4,-.5,.5,'#2a5a7a',.95); slab(g,cam,-.06,.06,-.4,.4,-.5,.5,'#ffd06a',.6);
    const V=.5+.5*Math.sin(t*.3), P=[]; for(let x=-2.2;x<=2.2;x+=.01) P.push(cam([x,0,.85+.2*Math.sin(x*(6+20*V)-t*8)])); line(g,P,'#a88aff',2.5);
    mono(g,'f = 2eV/h = 483597.848 GHz per volt',cam([-2.3,0,1.35]),A,15); mono(g,'10 V at 70 GHz: 69085 junctions',cam([-2.3,0,-1.35]),B,13); mono(g,'V '+(V*10).toFixed(1)+' μV → '+(V*10*483.598).toFixed(0)+' MHz',cam([.5,0,-.85]),A,12);
    """+TL('K_J = 2e/h = 483597.848 GHz/V (exact since 2019)','two superconductors and a thin gold barrier · the supercurrent oscillates faster as the voltage rises')+r"""
    return 'two blue blocks separated by a thin gold layer, with a violet wave above them that tightens and loosens'; """]))

sp(n='08', slot=8, when=1964, who='out 1 · SQUIDs', mode='sc', slug='squid-magnetometer', name='Reading the Brain’s Magnetism', check='R.checkSQUID()', zoom=1.35, blurb=B_,
   eli5="Put two of those whisper-thin walls into a superconducting ring and you get a SQUID, the most sensitive magnetism detector ever made. It can sense magnetic fields billions of times weaker than a fridge magnet's, so sensitive that it can feel the tiny magnetism made by the electricity in your brain when you think! Doctors use it to find where seizures start. The page shows a ring of sensors around a head picking up faint signals.",
   grown="A dc SQUID (1964) reads flux in units of Φ₀; one quantum through 1 mm² is 2.068 nT; resolving 10⁻⁶ Φ₀ gives 2.068 fT, below the roughly 100 fT of neural currents outside the skull (magnetoencephalography). Resolving only a thousandth of a quantum gives {F:checkSQUID(1e-3):resolution} fT, too coarse for the brain, and is caught. The drawing rings a head with sensors catching faint field loops.",
   draw=DS2(["",r"""
    const P=[]; for(let k=0;k<=60;k++){ const a=k/60*6.283; P.push(cam([.7*Math.cos(a),0,.8*Math.sin(a)])); } line(g,P,'#c8f0ff',2.5); for(let k=0;k<12;k++){ const a=k/12*6.283; BALL(g,cam([1.0*Math.cos(a),0,1.1*Math.sin(a)]),5,'#a88aff'); }
    for(let r=1;r<4;r++){ const rr=r*.12+((t*.3)%.12), Q=[]; for(let k=0;k<=40;k++){ const a=k/40*6.283; Q.push(cam([.2+rr*Math.cos(a),0,.3+rr*Math.sin(a)])); } line(g,Q,'rgba(255,208,106,'+(.8-r*.2).toFixed(2)+')',1.5); }
    mono(g,'resolution 2.068 fT · the brain makes ~100 fT',cam([-2.3,0,1.35]),A,15); mono(g,'one flux quantum in 1 mm²: 2.068 nT',cam([-2.3,0,-1.35]),B,13);
    """+TL('Φ₀/1 mm² × 10⁻⁶ = 2.068 fT','a helmet of SQUID sensors (violet) catching the faint magnetic ripples of brain activity (gold)')+r"""
    return 'an oval outline of a head ringed by violet sensor dots, with faint gold ripples spreading inside'; """]))

sp(n='09', slot=9, when=1977, who='out 2 · MRI', mode='sc', slug='mri-superconducting-magnet', name='A Magnet That Never Needs Plugging In', check='R.checkMRI()', zoom=1.35, blurb=B_,
   eli5="Hospital MRI scanners use a giant superconducting magnet. Once the electricity is started flowing around its super-cold coils, it just keeps going, for years, with no power needed, because there's no resistance to slow it down! The strong magnetic field makes the hydrogen in your body hum at a radio note, about 64 million times a second, and the scanner listens to that hum to build a picture of your insides. The page shows the coil and the humming protons.",
   grown="Typical clinical MRI: 1.5 T from a persistent-mode NbTi coil at 4.2 K; proton Larmor frequency 42.577478 MHz/T × 1.5 = 63.866 MHz (first human MRI scan, 1977). The electron's gyromagnetic ratio used for protons gives {F:checkMRI(28024.95):Larmor} MHz, a microwave, and is caught. The drawing shows a coil with a persistent current and precessing proton spins inside.",
   draw=DS2(["",r"""
    for(let k=0;k<8;k++){ const x=-1.4+k*.4, P=[]; for(let j=0;j<=40;j++){ const a=j/40*6.283; P.push(cam([x,.9*Math.cos(a)*.4,.9*Math.sin(a)])); } line(g,P,'#c8f0ff',2.5); } const u=(t*.5)%1; dot(g,cam([-1.4+u*2.8,0,.9]),4,'#ffd06a');
    for(let i=0;i<6;i++){ const p=[-1+i*.4,0,-.1], a=t*4+i; ARROW(g,cam,p,[p[0]+.15*Math.cos(a),.15*Math.sin(a),p[2]+.25],'#a88aff',2); }
    mono(g,'1.5 T: protons sing at 63.866 MHz',cam([-2.3,0,1.35]),A,15); mono(g,'persistent current, no power supply',cam([-2.3,0,-1.35]),B,13);
    """+TL('f = 42.577478 MHz/T × 1.5 T = 63.866 MHz','a superconducting coil carrying a current that never stops (gold), with proton spins precessing inside (violet)')+r"""
    return 'a row of pale coil loops with a gold dot circling, and small violet arrows spinning inside'; """]))

sp(n='10', slot=10, when=1987, who='out 3 · levitation', mode='sc', slug='superconducting-levitation', name='Ten Tonnes on a Square Metre', check='R.checkMaglev()', zoom=1.35, blurb=B_,
   eli5="A magnetic field pushes like an invisible cushion of air. Superconducting magnets make fields so strong that half a tesla pushes hard enough to hold up about ten tonnes on every square metre, which is why some trains float above their tracks, gliding without touching. And a little magnet over a cooled superconductor doesn't just float: it gets locked in place, as if held by invisible strings. The page floats a magnet above a frosty disc.",
   grown="Magnetic pressure B²/2μ₀: 0.5 T gives 99.47 kPa, 10.14 t per m². Flux pinning in type-II superconductors locks a magnet's position (the levitating-magnet demonstration became famous with YBCO in 1987); Japan's SCMaglev uses superconducting coils. μ₀ ten times too large gives {F:checkMaglev(1.25663706e-5):pressure} kPa and is caught. The drawing floats a magnet, pinned, above a cooled disc.",
   draw=DS2(["",r"""
    slab(g,cam,-1,1,-.6,.6,-1,-.8,'#c8f0ff',.9); for(let i=0;i<12;i++) dot(g,cam([-1+((i*.37+t*.05)%1)*2,0,-.75+.05*Math.sin(t+i)]),3,'rgba(255,255,255,.6)');
    const z=-.1+.03*Math.sin(t*2); slab(g,cam,-.35,.35,-.35,.35,z,z+.25,'#a88aff',.95); for(let k=-2;k<=2;k++) line(g,[cam([k*.15,0,z]),cam([k*.18,0,-.8])],'rgba(168,138,255,.5)',1.5);
    mono(g,'0.5 T pushes 99.47 kPa: 10.14 t per m²',cam([-2.3,0,1.35]),A,15); mono(g,'pinned flux holds it in place',cam([-2.3,0,-1.35]),B,13);
    """+TL('B²/2μ₀ = 99.47 kPa at 0.5 T','a magnet (violet) hovering, pinned, above a frosty superconducting disc')+r"""
    return 'a violet block hovering above a pale frosty slab with faint violet field lines between them'; """]))

sp(n='11', slot=11, when=1987, who='out 4 · the cuprates', mode='sc', slug='cuprate-liquid-nitrogen', name='Above the Boiling Point of Nitrogen', check='R.checkCuprate()', zoom=1.35, blurb=B_,
   eli5="For seventy-five years, superconductors had to be cooled with liquid helium, which is rare and expensive. Then in 1986 and 1987, scientists found special ceramics made with copper that superconduct at much warmer temperatures, warm enough to use liquid nitrogen, which is cheap and plentiful, made from the air itself. It caused a frenzy! But here's the funny part: nearly forty years later, nobody fully understands why they work. The page compares the temperatures on a thermometer.",
   grown="Bednorz and Müller (1986, Nobel 1987): La–Ba–Cu–O at about 35 K. YBa₂Cu₃O₇ (Wu, Chu and colleagues, 1987): 93 K, 15.64 K above liquid nitrogen's 77.36 K (liquid helium boils at 4.22 K). Their pairing mechanism is still debated. MgB₂'s 39 K taken for YBCO gives a margin of {F:checkCuprate(39):margin} K, below nitrogen's boiling point, and is caught. The drawing marks the temperatures on a thermometer.",
   draw=DS2(["",r"""
    slab(g,cam,-.15,.15,-.15,.15,-1,1,'rgba(200,240,255,.3)',1); const Y=T=>-1+T/100*2; [[4.22,'liquid helium 4.22 K','#c8f0ff'],[77.36,'liquid nitrogen 77.36 K','#a88aff'],[93,'YBCO 93 K','#ffd06a']].forEach(([T,l,c])=>{ line(g,[cam([-.4,0,Y(T)]),cam([.4,0,Y(T)])],c,3); mono(g,l,cam([.5,0,Y(T)-.03]),c,13); });
    const fill=Math.min(1,(t*.25)%1.3); slab(g,cam,-.12,.12,-.12,.12,-1,-1+fill*93/100*2,'#ffd06a',.6);
    mono(g,'15.64 K of margin above liquid nitrogen',cam([-2.3,0,1.35]),A,15);
    """+TL('93 K − 77.36 K = 15.64 K','a thermometer: liquid helium, liquid nitrogen, and YBCO’s critical temperature above it')+r"""
    return 'a vertical glass thermometer filling gold, with three marks labelled helium, nitrogen and YBCO'; """]))

sp(n='12', slot=12, when=2015, who='out 5 · the hydrides', mode='sc', slug='hydride-high-pressure', name='Two Hundred Kelvin, Under a Diamond', check='R.checkHydride()', zoom=1.35, blurb=B_,
   eli5="Hydrogen is the lightest atom, so it wiggles the fastest, and fast wiggles make strong glue for electron pairs. In 2015, scientists squeezed a hydrogen-and-sulphur compound between two diamonds with a pressure one and a half million times that of the air, and it superconducted at 203 degrees above absolute zero, about minus 70 Celsius, a record for its time, confirmed by other labs. The catch: you can't build a power line inside a diamond anvil. The page squeezes the sample between two diamonds.",
   grown="H₃S at 155 GPa (1.530×10⁶ atm): T_c = 203 K (Drozdov, Eremets et al., 2015), replicated; light hydrogen gives high phonon frequencies, as the isotope page predicts. 15.5 GPa gives {F:checkHydride(15.5)} atm, a tenth of the pressure, and is caught. The drawing presses a tiny sample between two diamond anvils.",
   draw=DS2(["",r"""
    const s=.05*Math.sin(t*2); const D=(sign)=>{ const z0=sign*(.15+s), P=[[-.9,0,z0+sign*.9],[.9,0,z0+sign*.9],[.2,0,z0],[-.2,0,z0],[-.9,0,z0+sign*.9]]; line(g,P.map(cam),'#c8f0ff',2.5); }; D(1); D(-1);
    g.shadowColor='#a88aff'; g.shadowBlur=20; BALL(g,cam([0,0,0]),6,'#a88aff'); g.shadowBlur=0;
    mono(g,'155 GPa = 1.530×10⁶ atmospheres → 203 K',cam([-2.3,0,1.35]),A,15); mono(g,'replicated, but only inside a diamond anvil',cam([-2.3,0,-1.35]),B,13);
    """+TL('155 GPa / 101325 Pa = 1.530×10⁶ atm','two diamond anvils (pale outlines) squeezing a tiny glowing sample')+r"""
    return 'two pale diamond outlines pointing at each other, squeezing a small glowing violet dot'; """]))

sp(n='13', slot=13, when=2023, who='out 6 · room temperature?', mode='sc', slug='room-temperature-claims', name='The Claims That Didn’t Hold', check='R.checkRoomTemp()', zoom=1.35, blurb=B_,
   eli5="The dream is a superconductor that works at room temperature and normal air pressure: power lines with no loss, cheap levitating trains, and much more. Every few years someone announces it. In 2020 a famous journal published a claim, then took it back two years later. In 2023, a material called LK-99 went viral, but labs around the world tested it and found it wasn't a superconductor. The best confirmed record at normal pressure is still about 160 degrees colder than a room. This page is marked AMBER because the race is wide open. It shows the gap still to close.",
   grown="Confirmed ambient-pressure record: about 133 K (HgBa₂Ca₂Cu₃O₈), 160.15 K below 293.15 K. A 2020 Nature claim of 288 K at 267 GPa in a carbonaceous sulphur hydride was retracted in 2022; LK-99 (2023) did not superconduct in replications (its jumps traced to Cu₂S impurities). AMBER: claims keep arriving and none is confirmed. A claimed ambient record of 293 K gives a gap of {F:checkRoomTemp(293):temperature} K, against the confirmed 133 K, and is caught. The drawing plots the record climbing over time, with retracted claims as hollow points.",
   draw=DS2(["",r"""
    const X=y=>-2.2+(y-1910)/115*4.4, Y=T=>-1+T/300*2.2; const pts=[[1911,4.2],[1941,16],[1973,23],[1986,35],[1987,93],[1993,133]]; const P=pts.map(([y,T])=>cam([X(y),0,Y(T)])); line(g,P,'#c8f0ff',3); pts.forEach(([y,T])=>BALL(g,cam([X(y),0,Y(T)]),5,'#c8f0ff'));
    line(g,[cam([-2.2,0,Y(293.15)]),cam([2.2,0,Y(293.15)])],'#ffd06a',1.5); mono(g,'room 293.15 K',cam([1.2,0,Y(293.15)+.08]),'#ffd06a',12);
    [[2020,288,'retracted 2022'],[2023,300,'LK-99: not replicated']].forEach(([y,T,l])=>{ const c=cam([X(y),0,Y(T)]); g.strokeStyle='#ff9aaa'; g.lineWidth=2; g.beginPath(); g.arc(c[0],c[1],7,0,6.283); g.stroke(); mono(g,l,cam([X(y)-.9,0,Y(T)-.18]),'#ff9aaa',11); });
    mono(g,'ambient record 133 K · 160.15 K to go',cam([-2.3,0,1.35]),A,15); mono(g,'AMBER: no claim confirmed',cam([-2.3,0,1.08]),'#ffb03a',13);
    """+TL('293.15 K − 133 K = 160.15 K','the confirmed ambient-pressure record over time (pale) against room temperature (gold) · hollow: claims that failed · AMBER')+r"""
    return 'a pale stepped line rising across a century below a gold line, with two hollow pink circles near the gold line at the right'; """],flat=True))

sp(n='14', slot=None, when=None, who='the critic of all', mode='sc', slug='critic-of-superconductivity', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because the room-temperature race isn't settled. It throws out three ideas. 'Room-temperature superconductors already work at normal pressure': no, the confirmed record is far colder. 'A superconductor can carry any current in any field': no, a strong field breaks it. And 'a superconductor is just a perfect conductor': no, it pushes magnetic fields out, which a perfect conductor wouldn't do. Then it re-checks every page ever built here, and this time every planted fault was checked against real measurements first.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages' functions: accepted 'a superconductor pushes fields out' (page 1 re-run) and 'the current is carried by pairs' (h/2e against the measured quantum); rejected 'room temperature at ordinary pressure' (133 K record), 'any current in any field' (52.90 mT for lead at 4.2 K), 'just a perfect conductor' (Meissner expulsion). A critic with tests off passes all five and is caught. Every planted fault on this shelf carries a probe against independent measured data, and all 16 confirm a real break. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('sc',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'expels, not just conducts',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the Josephson frequency · weakest: room temperature',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/sc_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv22=slot_svg
def slot_svg(slot, when, who): return _sv22(slot,when,who).replace('quantum computing','superconductivity')
