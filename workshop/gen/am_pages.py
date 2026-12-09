exec(open('/home/claude/mayhem/hy_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("hy:['#100606','#7a2a2a']};","hy:['#100606','#7a2a2a'],am:['#0a0612','#5a2a6a']};")
INK = INK.replace("} else if(mode==='hy'){", "} else if(mode==='am'){ g.globalAlpha=.15; for(let i=0;i<12;i++){ const x=(i*113.3)%k2.w, y=(i*71.7)%k2.h; g.strokeStyle=i%2?'#ff7ad0':'#7affd0'; g.beginPath(); g.moveTo(x-8,y); g.lineTo(x+8,y); if(i%2){ g.moveTo(x,y-8); g.lineTo(x,y+8); } g.stroke(); } } else if(mode==='hy'){",1)
assert INK!=_o and "mode==='am'" in INK
ART = ART.replace("const P={hy:","const P={am:['#2a1438','#0a0612','#040208'],hy:")
ART = ART.replace("||kind==='hy'){","||kind==='hy'||kind==='am'){")
assert "am:['#2a1438'" in ART and "kind==='am'" in ART
def DM(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('am',["const PK='#ff7ad0',MT='#7affd0';"+b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+GX+b1], **kw)
B_='(blurb from the check)'
PK='#ff7ad0'; MT='#7affd0'

sp(n='01', slot=1, when=1928, who='in 1 · Dirac', mode='am', slug='dirac-negative-energy', name='The Equation With Two Answers', check='R.checkDirac()', zoom=1.35, blurb=B_,
   eli5="In 1928 Paul Dirac wrote an equation for the electron that worked beautifully, except for one strange thing: like the square root of 4 being both 2 and minus 2, it always gave two answers, one with positive energy and one with negative energy. Instead of throwing the weird answer away, Dirac took it seriously and predicted a new particle: an anti-electron, exactly like the electron but with the opposite charge. Light with enough energy should be able to make one of each. The page shows the two branches of energy and the gap between them.",
   grown="Dirac (1928): E = ±√(p²c² + m²c⁴); by 1931 the negative-energy branch was read as an antielectron of equal mass and opposite charge. Creating a pair from light needs 2mₑc² = 1.021998 MeV. One electron mass as the threshold is caught. The drawing plots both energy branches against momentum with the 2mc² gap.",
   draw=DM(["",r"""
    const X=p=>p*.9, Y=E=>E*.45; const P=[],Q=[]; for(let p=-2.3;p<=2.3;p+=.03){ const E=Math.sqrt(p*p+1); P.push(cam([X(p),0,Y(E)])); Q.push(cam([X(p),0,-Y(E)])); } line(g,P,MT,3); line(g,Q,PK,3);
    line(g,[cam([0,0,-Y(1)]),cam([0,0,Y(1)])],'#ffffff',1.5); mono(g,'2mₑc² = 1.021998 MeV',cam([.08,0,0]),A,13); const u=(t*.3)%1; BALL(g,cam([X(-2+u*4),0,Y(Math.sqrt((-2+u*4)**2+1))]),5,MT); BALL(g,cam([X(2-u*4),0,-Y(Math.sqrt((2-u*4)**2+1))]),5,PK);
    mono(g,'E > 0: electron',cam([1.2,0,1.0]),MT,12); mono(g,'E < 0 → antielectron',cam([1.0,0,-1.05]),PK,12); TOPL(g,'E = ±√(p²c² + m²c⁴)',cam([-2.3,0,1.35]),A,15);
    """+TL('Dirac 1928: E = ±√(p²c² + m²c⁴)','the positive-energy branch (teal) and the negative-energy branch (pink), separated by a gap of 2mₑc² (white)')+r"""
    return 'two mirror-image curves, a teal one bowing up and a pink one bowing down, with a white vertical gap between their tips'; """]))

sp(n='02', slot=2, when=1932, who='in 2 · the positron', mode='am', slug='anderson-positron-track', name='A Track That Bent the Wrong Way', check='R.checkAnderson()', zoom=1.35, blurb=B_,
   eli5="In 1932 Carl Anderson was photographing tracks left by cosmic rays in a cloud chamber, a box of mist where fast particles leave trails like airplane contrails. A magnet bends the trails: negative particles one way, positive ones the other. He put a lead plate in the middle so particles would slow down as they crossed it and bend more sharply afterwards, which showed which way they were going. One track bent like a positive particle, but it was far too light to be a proton. It was Dirac's anti-electron: the positron! The page shows the track crossing the plate and curling tighter.",
   grown="Anderson (1932): a track crossed a 6 mm lead plate and curved more tightly below it (63 → 23 MeV/c; radii 0.1401 → 0.0511 m at about 1.5 T, field illustrative), so it moved upward and was positive. A proton with that curvature would carry only 281.9 keV and stop within millimetres, yet the track ran on: a positive electron (Nobel 1936). Reading the track as a proton is caught. The drawing bends a track through a plate.",
   draw=DM(["",r"""
    slab(g,cam,-2,2,-.05,.05,-.03,.03,'#b0b0c0',.95); mono(g,'lead plate 6 mm',cam([1.3,0,.08]),B,11);
    const u=Math.min(1,.55+(t*.4)%1.2), P=[]; for(let s=0;s<=u;s+=.004){ let x,z; if(s<.45){ const th=-0.75+s/.45*0.75; x=.4-1.4+1.4*Math.cos(th); z=1.4*Math.sin(th); } else { const th=(s-.45)/.55*2.6; x=.4-.511+.511*Math.cos(th); z=.511*Math.sin(th)*1.0; } P.push(cam([x,0,z])); } line(g,P,PK,2.5); mono(g,'r = 0.1401 m',cam([.45,0,-.6]),PK,11); mono(g,'r = 0.0511 m',cam([.55,0,.3]),PK,11);
    mono(g,'63 MeV/c below → 23 MeV/c above: it lost energy going up',cam([-2.1,0,-1.25]),A,12); mono(g,'B (into page)',cam([1.5,0,1.0]),B,11);
    TOPL(g,'a proton bending so would carry 281.9 keV and stop in millimetres',cam([-2.3,0,1.35]),A,13);
    """+TL('Anderson 1932: a positive track too light for a proton','a cosmic-ray track (pink) crossing a lead plate and curving more tightly after it (schematic)')+r"""
    return 'a grey horizontal plate with a pink curve rising through it, gently below and tightly curled above'; """]))

sp(n='03', slot=3, when=1933, who='in 3 · 511 keV', mode='am', slug='annihilation-511-kev', name='Two Flashes, Back to Back', check='R.checkAnnihilation()', zoom=1.35, blurb=B_,
   eli5="When an electron meets a positron, they don't bounce off each other: they both vanish, and in their place appear two flashes of light, called gamma rays, each with exactly the same energy, 511 thousand electron-volts, flying away in exactly opposite directions. Why two? Because the pair was sitting still, so the light must fly off evenly in opposite directions to keep everything balanced, like two skaters pushing off each other. The page shows a pair vanishing into two flashes.",
   grown="e⁺e⁻ at rest → 2γ, each 510.99895 keV, back to back: one photon cannot carry zero total momentum. A single 1022 keV photon is caught. The drawing annihilates a pair into two opposite flashes.",
   draw=DM(["",r"""
    const u=(t*.4)%1; if(u<.5){ const d=1.2*(1-u*2); BALL(g,cam([-d,0,0]),7,MT); BALL(g,cam([d,0,0]),7,PK); mono(g,'e⁻',cam([-d-.1,0,.2]),MT,13); mono(g,'e⁺',cam([d-.1,0,.2]),PK,13); }
    else { const r=(u-.5)*2*2; g.shadowColor='#ffffff'; g.shadowBlur=20; for(const s of [-1,1]){ const P=[]; for(let k=0;k<=30;k++){ const q=k/30*r; P.push(cam([s*q*.7,0,s*q*.45+.05*Math.sin(q*30)])); } line(g,P,'#ffffff',2.5); } g.shadowBlur=0; mono(g,'γ 510.99895 keV',cam([.9,0,.85]),A,12); mono(g,'γ 510.99895 keV',cam([-1.9,0,-.85]),A,12); }
    TOPL(g,'e⁺ + e⁻ → γ + γ, back to back',cam([-2.3,0,1.35]),A,15);
    """+TL('annihilation at rest: two photons of 510.99895 keV','an electron (teal) and positron (pink) meeting, then two gamma rays (white) leaving in opposite directions')+r"""
    return 'a teal and a pink ball moving together, then two white wavy lines shooting out in opposite directions'; """]))

sp(n='04', slot=4, when=1951, who='in 4 · positronium', mode='am', slug='positronium-atom', name='The Atom That Eats Itself', check='R.checkPositronium()', zoom=1.35, blurb=B_,
   eli5="Before they vanish, an electron and a positron can sometimes circle each other for a tiny moment, like a tiny atom with no nucleus: it's called positronium. Because both partners are equally light, they swing around their middle, and that makes it half as tightly bound as hydrogen. It doesn't last: one kind vanishes after about 125 trillionths of a second, the other lasts about a thousand times longer before turning into flashes of light. The page shows the two partners circling their shared centre.",
   grown="Positronium (Deutsch, 1951): reduced mass mₑ/2 halves hydrogen’s binding, 6.8028 eV; para-positronium (spin 0) lives 125 ps and decays to two photons, ortho-positronium (spin 1) 142 ns and three. Using hydrogen’s reduced mass is caught. The drawing circles the pair about their common centre.",
   draw=DM(["",r"""
    const a=t*2; BALL(g,cam([.6*Math.cos(a),0,.6*Math.sin(a)]),8,MT); BALL(g,cam([-.6*Math.cos(a),0,-.6*Math.sin(a)]),8,PK); dot(g,cam([0,0,0]),3,'#ffffff'); const P=[]; for(let k=0;k<=40;k++){ const b=k/40*6.283; P.push(cam([.6*Math.cos(b),0,.6*Math.sin(b)])); } line(g,P,'rgba(255,255,255,.25)',1);
    mono(g,'binding 6.8028 eV = hydrogen’s ÷ 2',cam([-2.1,0,-1.0]),A,13); mono(g,'spin 0: 125 ps · spin 1: 142 ns',cam([-2.1,0,-1.25]),B,12); TOPL(g,'positronium: reduced mass mₑ/2',cam([-2.3,0,1.35]),A,15);
    """+TL('positronium: binding 6.8028 eV, half of hydrogen’s','an electron (teal) and positron (pink) circling their shared centre (white)')+r"""
    return 'a teal ball and a pink ball circling opposite each other around a small white centre dot'; """]))

sp(n='05', slot=5, when=1955, who='in 5 · antiproton', mode='am', slug='bevatron-antiproton', name='A Machine Built for One Particle', check='R.checkAntiproton()', zoom=1.35, blurb=B_,
   eli5="If the electron has an antimatter twin, surely the proton does too? But it's nearly two thousand times heavier, so making one takes enormous energy. Worse, when you smash a fast proton into one sitting still, much of the energy goes into pushing everything forward instead of making new particles, so you need six times the proton's mass-energy. Scientists in Berkeley built a giant machine, the Bevatron, just big enough, and in 1955 they found the antiproton. The page shows the collision and what comes out.",
   grown="Fixed-target p + p → p + p + p + p̄ needs kinetic energy 6mₚc² = 5629.6 MeV; the Bevatron was built for 6.2 GeV, and Chamberlain, Segrè, Wiegand and Ypsilantis found the antiproton in 1955 (Nobel 1959 to Chamberlain and Segrè). Using the collider threshold 2mₚc² for a fixed target is caught. The drawing sends a proton into a resting one and out come four.",
   draw=DM(["",r"""
    const u=(t*.35)%1; if(u<.4){ BALL(g,cam([-2+u*5,0,0]),8,MT); BALL(g,cam([0,0,0]),8,MT); } else { const s=(u-.4)*3; [[.9,.5,MT],[1,.1,MT],[.9,-.3,MT],[1.1,-.6,PK]].forEach(([dx,dz,col])=>BALL(g,cam([s*dx,0,s*dz]),8,col)); mono(g,'p̄',cam([s*1.1+.1,0,s*-.6]),PK,14); }
    mono(g,'threshold 6mₚc² = 5629.6 MeV · Bevatron 6.2 GeV',cam([-2.1,0,-1.25]),A,13); TOPL(g,'p + p → p + p + p + p̄ (1955)',cam([-2.3,0,1.35]),A,15);
    """+TL('antiproton threshold: 6mₚc² = 5629.6 MeV','a fast proton (teal) striking one at rest; three protons and an antiproton (pink) fly forward')+r"""
    return 'a teal ball flying into another, then four balls spraying forward, one of them pink'; """]))

sp(n='06', slot=6, when=2022, who='in 6 · twins', mode='am', slug='base-antiproton-twins', name='Perfect Twins', check='R.checkTwins()', zoom=1.35, blurb=B_,
   eli5="Is the antiproton really an exact mirror of the proton, just with opposite charge? Scientists at CERN trapped them, one at a time, in a magnetic trap where charged particles spin in circles at a speed set by their charge and mass. They compared the spinning speeds of protons and antiprotons over a year and a half and found them identical to 16 parts in a trillion, like weighing two elephants and finding them the same to less than a grain of sand. The page spins the two twins side by side.",
   grown="BASE (2022) compared antiproton and proton cyclotron frequencies in one Penning trap (using a negative hydrogen ion for the proton) and found the charge-to-mass ratios equal to 16 parts per trillion, as CPT symmetry requires; it also served as a clock-based test of the weak equivalence principle. Reading 16 ppb is caught. The drawing circles a proton and antiproton in lockstep, opposite ways.",
   draw=DM(["",r"""
    for(const [cx,col,dir,l] of [[-1,MT,1,'p'],[1,PK,-1,'p̄']]){ const a=dir*t*3; const P=[]; for(let k=0;k<=40;k++){ const b=k/40*6.283; P.push(cam([cx+.55*Math.cos(b),0,.55*Math.sin(b)])); } line(g,P,'rgba(255,255,255,.25)',1); BALL(g,cam([cx+.55*Math.cos(a),0,.55*Math.sin(a)]),8,col); mono(g,l,cam([cx-.05,0,-.8]),col,15); }
    mono(g,'equal q/m to 16 parts per trillion',cam([-1.4,0,-1.2]),A,14); TOPL(g,'BASE, CERN, 2022',cam([-2.3,0,1.35]),B,13);
    """+TL('antiproton/proton q/m: equal to 16 ppt','a proton (teal) and antiproton (pink) circling at the same cyclotron rate, in opposite senses')+r"""
    return 'two circles side by side with a teal ball and a pink ball travelling around them in opposite directions at the same speed'; """]))

sp(n='07', slot=7, when=1905, who='CENTRE · E = 2mc²', mode='am', slug='annihilation-energy-2mc2', name='The Centre: All of the Mass', check='R.checkAnnihilationEnergy()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Einstein's famous E = mc² says mass is a kind of stored energy. Burning wood or even splitting uranium only releases a tiny scrap of that stored energy: splitting uranium uses less than a tenth of a percent of the mass. But when matter meets antimatter, every last bit of both turns into energy. One gram of antimatter meeting one gram of matter, about the weight of a paperclip each, would release as much energy as 43 thousand tonnes of explosive. That's why antimatter is so rare, so precious, and so hard to keep. The page compares how much of the mass each reaction turns into energy.",
   grown="E = 2mc² for 1 g + 1 g: 1.7975×10¹⁴ J, 42.96 kt of TNT. Fission releases about 200 MeV per 235 nucleons, 0.091% of the mass; annihilation converts 100%. Counting only the antimatter gram, or letting fission convert all its mass, is caught. The drawing fills bars by the fraction of mass turned to energy.",
   draw=DM(["",r"""
    const X=f=>-1.9+f*3.8, fill=Math.min(1,.6+(t*.5)%1.2); [['chemical (wood): ~10⁻⁸ %',1e-10,'#b0b0c0',.5],['fission (uranium): 0.091%',.00091,'#ffd06a',.1],['annihilation: 100%',1,PK,-.3]].forEach(([l,f,col,z])=>{ slab(g,cam,-1.9,X(Math.max(.004,f*fill)),-.1,.1,z-.12,z+.12,col,.95); mono(g,l,cam([-1.9,0,z+.2]),col,12); });
    mono(g,'1 g + 1 g → 1.7975×10¹⁴ J = 42.96 kt TNT',cam([-1.9,0,-.85]),A,14); TOPL(g,'E = 2mc²: every gram of both',cam([-2.3,0,1.35]),A,15);
    """+TL('E = 2mc²: 1 g + 1 g = 42.96 kilotons','the fraction of mass turned into energy: chemistry (grey), fission (gold), annihilation (pink, all of it)')+r"""
    return 'three horizontal bars filling from the left, a grey one too small to see, a gold one barely visible, and a pink one filling all the way across'; """]))

sp(n='08', slot=8, when=1975, who='out 1 · PET', mode='am', slug='pet-scan-annihilation', name='Antimatter in the Hospital', check='R.checkPET()', zoom=1.35, blurb=B_,
   eli5="Antimatter is used in hospitals every day! In a PET scan, a patient gets a tiny dose of a sugar-like medicine that gives off positrons. Busy parts of the body, like a working brain or a growing tumour, soak up more sugar. Each positron quickly meets an electron and makes two flashes flying in opposite directions, and a ring of detectors around the patient catches both, drawing a line between them. Millions of lines cross where the medicine gathered, making a picture. Clever timing even tells where along the line it happened. The page shows the ring catching flashes.",
   grown="PET: a positron emitter (often fluorine-18 in a glucose analogue) annihilates within millimetres; the two 511 keV photons hit a detector ring back to back, defining a line of response; a timing difference Δt places the point cΔt/2 from the centre, 7.49 cm for 500 ps. Dropping the factor ½ is caught. The drawing fires back-to-back pairs to a ring of detectors.",
   draw=DM(["",r"""
    const c0=cam([0,0,0]); for(let k=0;k<36;k++){ const a=k/36*6.283; g.fillStyle='#b0b0c0'; g.fillRect(c0[0]+160*Math.cos(a)-4,c0[1]+90*Math.sin(a)-4,8,8); }
    for(let i=0;i<4;i++){ const a=(i*1.3+Math.floor(t*.8)*.7)%6.283, ox=20*Math.sin(i*2.1), oy=10*Math.cos(i*1.7); g.strokeStyle='rgba(255,255,255,.7)'; g.lineWidth=1.5; g.beginPath(); g.moveTo(c0[0]+ox-160*Math.cos(a),c0[1]+oy-90*Math.sin(a)); g.lineTo(c0[0]+ox+160*Math.cos(a),c0[1]+oy+90*Math.sin(a)); g.stroke(); g.fillStyle=PK; g.beginPath(); g.arc(c0[0]+ox,c0[1]+oy,4,0,6.283); g.fill(); }
    mono(g,'500 ps of timing → 7.49 cm along the line',cam([-2.1,0,-1.25]),A,13); TOPL(g,'two 511 keV photons per annihilation',cam([-2.3,0,1.35]),A,14);
    """+TL('PET: lines of response, Δx = cΔt/2','a ring of detectors (grey) catching back-to-back photon pairs (white lines) from annihilations (pink) in the body')+r"""
    return 'an oval ring of small grey squares with several white lines crossing it, each through a pink dot near the middle'; """]))

sp(n='09', slot=9, when=2023, who='out 2 · falling', mode='am', slug='alpha-g-antimatter-falls', name='Does Antimatter Fall Up?', check='R.checkFall()', zoom=1.35, blurb=B_,
   eli5="For decades people wondered: does antimatter fall down like everything else, or could it fall up? Nobody had ever checked, because antimatter is so hard to hold and so easily pushed around by electric fields. In 2023 scientists at CERN held antihydrogen atoms in a tall magnetic bottle, slowly let them go, and counted how many escaped out of the bottom and how many out of the top. More fell out of the bottom: antimatter falls down, just like your apple. The page drops antihydrogen in a tall tube.",
   grown="ALPHA-g (2023): antihydrogen released from a 3 m vertical magnetic trap escaped preferentially downward; the fit gives (0.75 ± 0.13 ± 0.16) g, 1.21σ from 1 g and 8.49σ from antigravity (−1 g). Antigravity is caught. The drawing releases atoms in a vertical trap and counts exits.",
   draw=DM(["",r"""
    slab(g,cam,-.4,.4,-.15,.15,-1.1,1.1,'rgba(176,176,192,.15)',1); line(g,[cam([-.4,0,-1.1]),cam([-.4,0,1.1])],'#b0b0c0',2); line(g,[cam([.4,0,-1.1]),cam([.4,0,1.1])],'#b0b0c0',2);
    for(let i=0;i<14;i++){ const ph=((t*.25+i*.071)%1), up=(i%5===0), z=up?ph*1.1:-ph*ph*1.1, x=-.3+(i*.6/14); BALL(g,cam([x,0,z]),4,PK); }
    mono(g,'down: most · up: few',cam([.55,0,-.2]),A,13); mono(g,'(0.75 ± 0.13 ± 0.16) g · antigravity out at 8.49σ',cam([-2.1,0,-1.3]),A,13); TOPL(g,'ALPHA-g, CERN, 2023',cam([-2.3,0,1.35]),B,13);
    """+TL('antihydrogen falls: (0.75 ± 0.13 ± 0.16) g','antihydrogen atoms (pink) released in a tall trap: most leave through the bottom')+r"""
    return 'a tall faint tube with many pink dots falling toward the bottom and a few rising toward the top'; """]))

sp(n='10', slot=10, when=2018, who='out 3 · the imbalance', mode='am', slug='baryon-to-photon-ratio', name='A Billion and One', check='R.checkEta()', zoom=1.35, blurb=B_,
   eli5="Here's the biggest mystery. In the first instant of the universe, matter and antimatter should have been made in equal amounts, and they should have destroyed each other, leaving nothing but light. But we're here! Counting the light left over from the Big Bang and the atoms around us, scientists find about one atom for every 1.6 billion particles of light. That means for every billion antimatter particles at the start, there were a billion and one matter particles, and that tiny one extra is everything: stars, planets, you. Two completely different measurements agree. The page shows the billion pairs vanishing and the one survivor.",
   grown="The baryon-to-photon ratio: (6.12 ± 0.04)×10⁻¹⁰ from the cosmic background (Planck) and (6.143 ± 0.190)×10⁻¹⁰ from primordial nucleosynthesis, 0.12σ apart; one baryon per 1.634×10⁹ photons, so about a billion and one quarks for every billion antiquarks in the hot early universe. A symmetric universe (η = 0) is caught. The drawing annihilates pairs and leaves one survivor.",
   draw=DM(["",r"""
    const u=(t*.2)%1; for(let i=0;i<40;i++){ const x=-1.9+(i%10)*.42, z=-.6+Math.floor(i/10)*.4; if(u<.5){ BALL(g,cam([x-.06,0,z]),4,MT); BALL(g,cam([x+.06,0,z]),4,PK); } else dot(g,cam([x,0,z]),2,'rgba(255,255,255,'+(1-(u-.5)*2).toFixed(2)+')'); }
    if(u>=.5){ g.shadowColor=MT; g.shadowBlur=20; BALL(g,cam([1.9,0,.6]),7,MT); g.shadowBlur=0; mono(g,'the one extra',cam([1.3,0,.85]),MT,12); }
    mono(g,'η = 6.12×10⁻¹⁰ (CMB) · 6.143×10⁻¹⁰ (BBN)',cam([-2.1,0,-1.25]),A,13); TOPL(g,'one baryon per 1.634×10⁹ photons',cam([-2.3,0,1.35]),A,14);
    """+TL('the baryon asymmetry: η = 6.12×10⁻¹⁰','matter–antimatter pairs (teal, pink) annihilating into light, and one extra particle of matter surviving')+r"""
    return 'a grid of teal and pink pairs that fade into white dots, leaving a single glowing teal ball'; """]))

sp(n='11', slot=11, when=1967, who='out 4 · Sakharov', mode='am', slug='sakharov-cp-violation', name='Three Ingredients', check='R.checkSakharov()', zoom=1.35, blurb=B_,
   eli5="In 1967 Andrei Sakharov wrote down a recipe: to end up with more matter than antimatter, the universe needs three ingredients. First, some process that can change the number of matter particles. Second, matter and antimatter must behave slightly differently, a lopsidedness called CP violation. Third, things must be happening too fast to balance out. We've seen the lopsidedness, in particles called kaons in 1964, but the amount we've found is far too small to make all the matter we see. Something is still missing. The page shows the three ingredients, one still half-empty.",
   grown="Sakharov (1967): baryon-number violation, C and CP violation, and a departure from thermal equilibrium. CP violation in neutral kaons (Cronin and Fitch, 1964; Nobel 1980): |ε| = 2.228×10⁻³; the Standard Model’s CP violation is commonly estimated far too small to produce η. CP conservation is caught. The drawing fills three jars, the CP jar short.",
   draw=DM(["",r"""
    const J=[['baryon number changes',.7,'#b0b0c0'],['C and CP violation',.25,PK],['out of equilibrium',.8,MT]]; J.forEach(([l,f,col],i)=>{ const x=-1.4+i*1.4; slab(g,cam,x-.35,x+.35,-.2,.2,-.9,.4,'rgba(255,255,255,.08)',1); line(g,[cam([x-.35,0,-.9]),cam([x-.35,0,.4])],'#ffffff',1.5); line(g,[cam([x+.35,0,-.9]),cam([x+.35,0,.4])],'#ffffff',1.5); slab(g,cam,x-.33,x+.33,-.18,.18,-.88,-.88+1.26*f*(.9+.1*Math.sin(t+i)),col,.85); mono(g,l,cam([x-.5,0,-1.1]),col,11); });
    mono(g,'kaons 1964: |ε| = 2.228×10⁻³ · too little',cam([-2.1,0,.7]),A,13); TOPL(g,'Sakharov 1967: three conditions',cam([-2.3,0,1.35]),A,15);
    """+TL('Sakharov’s three conditions; CP violation measured, but short','three jars for the three conditions; the CP-violation jar (pink) sits well below what the universe needed')+r"""
    return 'three glass jars in a row, the left grey one mostly full, the middle pink one low, the right teal one mostly full'; """]))

sp(n='12', slot=12, when=2025, who='out 5 · neutrinos', mode='am', slug='neutrino-cp-t2k-nova', name='Do Neutrinos Take Sides?', check='R.checkNeutrinoCP()', zoom=1.35, blurb=B_,
   eli5="Maybe the missing lopsidedness hides in neutrinos, ghostly particles that barely touch anything. Two giant experiments, one in Japan and one in the United States, fire beams of neutrinos and antineutrinos hundreds of kilometres through the Earth and watch how they change on the way. In 2025 they combined their data. The answer depends on a fact nobody knows yet, which order the neutrino masses come in. One way, the data allow no lopsidedness at all. The other way, they'd be evidence for it. The page shows the two possible answers.",
   grown="T2K and NOvA, first joint analysis (Nature, October 2025): 3σ intervals for δ_CP of [−1.38π, 0.30π] in the normal mass ordering (includes CP conservation) and [−0.92π, −0.04π] in the inverted ordering (would be evidence of CP violation); the ordering is not yet known. Claiming the normal-ordering interval excludes zero is caught. The drawing marks both intervals on the phase circle.",
   draw=DM(["",r"""
    const c0=cam([0,0,-.05]), R=110; g.strokeStyle='rgba(255,255,255,.3)'; g.lineWidth=2; g.beginPath(); g.arc(c0[0],c0[1],R,0,6.283); g.stroke();
    const arc=(a0,a1,col,r)=>{ g.strokeStyle=col; g.lineWidth=7; g.beginPath(); g.arc(c0[0],c0[1],r,-a1*Math.PI,-a0*Math.PI); g.stroke(); }; arc(-1.38,.30,MT,R); arc(-.92,-.04,PK,R-14);
    for(const [a,l] of [[0,'0 (CP conserved)'],[1,'π (CP conserved)']]){ const x=c0[0]+(R+18)*Math.cos(-a*Math.PI), y=c0[1]+(R+18)*Math.sin(-a*Math.PI); g.fillStyle='#ffffff'; g.beginPath(); g.arc(c0[0]+R*Math.cos(-a*Math.PI),c0[1]+R*Math.sin(-a*Math.PI),5,0,6.283); g.fill(); mono(g,l,[x-(a?110:0),y+4],A,11); }
    mono(g,'normal ordering (teal) · inverted (pink)',cam([-2.1,0,-1.25]),A,13); TOPL(g,'T2K + NOvA, 2025: 3σ intervals for δ_CP',cam([-2.3,0,1.35]),A,14);
    """+TL('neutrino CP phase: depends on the mass ordering','the 3σ allowed ranges of δ_CP on a circle: normal ordering (teal) covers 0, inverted ordering (pink) avoids 0 and π')+r"""
    return 'a faint circle with a long teal arc that passes through the right-hand white dot and a shorter pink arc inside it that avoids both white dots'; """]))

sp(n='13', slot=13, when=2026, who='out 6 · why matter?', mode='am', slug='why-matter-won', name='Why Is There Anything?', check='R.checkWhyMatter()', zoom=1.35, blurb=B_,
   eli5="So here's where we are. We know exactly how much more matter than antimatter there was: one extra in a billion. We know the recipe needs three ingredients. But we don't know what actually did it. Maybe very heavy cousins of the neutrino, long gone, decayed a little more into matter than antimatter. Maybe something happened when the forces of nature split apart in the first instant. Lots of good ideas, but none confirmed by any experiment. It's one of the biggest unanswered questions in all of science. That's why this page is AMBER. It shows the candidates waiting.",
   grown="η is measured to about 1% (6.12×10⁻¹⁰), but no mechanism is established; leading candidates include leptogenesis (CP-violating decays of heavy neutrinos, converted to baryons) and electroweak baryogenesis, which needs physics beyond the Standard Model; the neutrino CP phase and mass ordering are among the next tests. AMBER: unknown. Declaring it resolved is caught. The drawing sets the candidates before an empty answer.",
   draw=DM(["",r"""
    const C=[['leptogenesis',MT],['electroweak baryogenesis',PK],['something else','#b0b0c0']]; C.forEach(([l,col],i)=>{ const x=-1.5+i*1.5, hh=.5+.1*Math.sin(t+i); slab(g,cam,x-.3,x+.3,-.2,.2,-1,-1+hh,col,.85); mono(g,l,cam([x-.6,0,-1.2]),col,12); });
    slab(g,cam,-1,1,-.05,.05,.3,.7,'rgba(255,176,58,.15)',1); mono(g,'why matter won = ?',cam([-.7,0,.45]),'#ffb03a',17);
    mono(g,'AMBER: no mechanism confirmed',cam([-2.1,0,-1.4]),'#ffb03a',14); TOPL(g,'η known to ~1% · its cause unknown',cam([-2.3,0,1.35]),A,14);
    """+TL('the origin of the matter–antimatter asymmetry: unknown','candidate mechanisms (bars) beneath an unanswered question · AMBER')+r"""
    return 'three coloured bars, teal, pink and grey, below an amber box reading why matter won = ?'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='am', slug='critic-of-antimatter', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because nobody knows why matter won. It throws out three ideas. 'Antimatter falls up': no, the 2023 experiment watched it fall down. 'The universe has equal matter and antimatter': no, there's one extra matter particle per billion, and that's us. 'We know why matter won': not yet. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'antiprotons and protons share one charge-to-mass ratio to parts in 10¹¹' and 'antimatter falls down'; rejected 'antimatter falls up' (8.49σ), 'equal matter and antimatter' (η = 6.12×10⁻¹⁰), 'we know why matter won'. A critic with tests off passes all five and is caught. Every probe reads a declared measurement. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('am',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'one in a billion',[k2.w*.62,k2.h*.25],'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: E = 2mc² · weakest: why matter won',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/am_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv28=slot_svg
def slot_svg(slot, when, who): return _sv28(slot,when,who).replace('hydrogen','antimatter')
