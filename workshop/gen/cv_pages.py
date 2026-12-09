exec(open('/home/claude/mayhem/si_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("si:['#0a0e0c','#3a6a4a']};","si:['#0a0e0c','#3a6a4a'],cv:['#120a0a','#6a3a2a']};")
INK = INK.replace("} else if(mode==='si'){", "} else if(mode==='cv'){ g.globalAlpha=.14; g.strokeStyle='#f0c890'; g.font='16px Georgia'; for(let i=0;i<14;i++){ g.fillStyle='rgba(240,200,144,.5)'; g.fillText(i%2?'α':'G',(i*97.3)%k2.w,(i*61.7)%k2.h); } } else if(mode==='si'){",1)
assert INK!=_o and "mode==='cv'" in INK
ART = ART.replace("const P={si:","const P={cv:['#3a1a12','#120a0a','#060303'],si:")
ART = ART.replace("||kind==='si'){","||kind==='si'||kind==='cv'){")
assert "cv:['#3a1a12'" in ART and "kind==='cv'" in ART
def DCV(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('cv',[b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+b1], **kw)
B_='(blurb from the check)'
GO='#f0c890'; RD='#e0604a'; CY='#7ae0ff'

sp(n='01', slot=1, when=1937, who='in 1 · Dirac', mode='cv', slug='dirac-large-numbers', name='A Suspicious Coincidence', check='R.checkDirac()', zoom=1.35, blurb=B_,
   eli5="Between a proton and an electron there are two pulls: electricity and gravity. Electricity wins by an enormous number, about 2 with 39 zeros after it. In 1937 the physicist Paul Dirac noticed that the age of the universe, measured in tiny atomic ticks, is a similarly huge number. He wondered: what if that's not a coincidence? Then, as the universe gets older, gravity would have to get weaker. That's a bold guess you can actually check, and this shelf checks it. The page compares the two pulls on a giant scale.",
   grown="Coulomb over Newton for a proton and an electron: ke²/(Gm_pm_e) = 2.2687×10³⁹, near the age of the universe in atomic time units. Dirac’s large-numbers hypothesis (1937) proposed G ∝ 1/t, a fall of 1/t₀ = 7.246×10⁻¹¹ per year. G in cgs units typed as SI gives a ratio of {F:checkDirac(6.6743e-8):force} and is caught. The drawing sets the two forces on a logarithmic scale.",
   draw=DCV(["",r"""
    const X=lg=>-2.1+lg/40*4.2; line(g,[cam([X(0),0,-.6]),cam([X(40),0,-.6])],'#ffffff',1.5); for(let k=0;k<=40;k+=10){ line(g,[cam([X(k),0,-.65]),cam([X(k),0,-.55])],'#ffffff',1.5); mono(g,'10^'+k,cam([X(k)-.1,0,-.8]),B,11); }
    const p=Math.min(1,(t*.15)%1.3); slab(g,cam,X(0),X(39.356*p),-.1,.1,-.4,-.2,'#f0c890',.95); mono(g,'electric ÷ gravity',cam([X(0),0,-.1]),A,12); slab(g,cam,X(0),X(40.1*p),-.1,.1,.0,.2,'#e0604a',.9); mono(g,'age of the universe in atomic ticks (~10⁴⁰)',cam([X(0),0,.3]),A,12);
    TOPL(g,'ke²/(G m_p m_e) = 2.2687×10³⁹ · Dirac: G ∝ 1/t',cam([-2.3,0,1.35]),A,14);
    """+TL('Dirac 1937: if G ∝ 1/t, Ġ/G = −7.246×10⁻¹¹ per year','two huge numbers on a logarithmic scale: the electric-to-gravity ratio (gold) and the universe’s age in atomic ticks (red, approximate)')+r"""
    return 'a logarithmic axis with a gold bar and a red bar growing to nearly the same length'; """]))

sp(n='02', slot=2, when=1916, who='in 2 · α in atoms', mode='cv', slug='alpha-fine-structure', name='The Number Hidden in Every Atom', check='R.checkFine()', zoom=1.35, blurb=B_,
   eli5="Look closely at the light from hydrogen and some colours you thought were one line turn out to be two, very close together. How far apart they sit is set by a special number called the fine-structure constant, alpha, about 1 divided by 137. If alpha changed, the lines would move, and different lines would move by different amounts. That makes atoms into tiny rulers for checking whether nature's numbers ever change. The page splits one hydrogen line in two.",
   grown="Sommerfeld’s α (1916) sets fine structure: hydrogen’s n = 2 levels 2P₃/₂ and 2P₁/₂ split by α²Ry/16 = 10.949 GHz (measured 10.969 GHz including QED shifts). Taking α to the first power gives {F:checkFine(1):splitting} GHz and is caught. The drawing splits a spectral line as α grows.",
   draw=DCV(["",r"""
    const s=.5+.5*Math.sin(t*.5); for(let i=0;i<60;i++){ const x=-2.1+i*.07, hue=270-i*4.5; slab(g,cam,x,x+.07,-.05,.05,-.9,-.75,'hsl('+hue+',70%,40%)',1); }
    const x0=.1; line(g,[cam([x0-.12*s,0,-.7]),cam([x0-.12*s,0,.5])],'#ffffff',2.5); line(g,[cam([x0+.12*s,0,-.7]),cam([x0+.12*s,0,.5])],'#ffffff',2.5); mono(g,'split ∝ α²',cam([x0+.3,0,.3]),A,13);
    TOPL(g,'hydrogen 2P: α²Ry/16 = 10.949 GHz (measured 10.969)',cam([-2.3,0,1.35]),A,14);
    """+TL('fine structure ∝ α², α ≈ 1/137','one hydrogen line (white) splitting in two; the gap grows as α² (the split is exaggerated)')+r"""
    return 'a rainbow strip with two white vertical lines separating and closing again'; """]))

sp(n='03', slot=3, when=1972, who='in 3 · Oklo', mode='cv', slug='oklo-natural-reactor', name='The Reactor Nobody Built', check='R.checkOklo()', zoom=1.35, blurb=B_,
   eli5="In 1972, workers at a uranium mine in Gabon, in Africa, found that some of their uranium was missing its usual share of the special kind that burns in reactors. The reason was astonishing: two billion years ago, that rock was a natural nuclear reactor! Back then, natural uranium had as much of the burnable kind as fuel in a modern reactor, and groundwater made it work. The ashes it left behind still show exactly how atoms behaved back then, and they behaved just like today, so alpha hasn't changed by more than about one part in a hundred million. The page shows uranium fuel slowly fading over time.",
   grown="Uranium-235 (half-life 0.7038 Gyr) decays faster than uranium-238 (4.468 Gyr); 2.0 Gyr ago natural uranium was 3.67% U-235, enough to go critical with water as moderator; Oklo’s reactors ran about 1.8–2 Gyr ago. Their samarium-149 neutron resonance has not shifted: |Δα/α| < 1.1×10⁻⁸ over 1.8 Gyr (95%), 6.111×10⁻¹⁸ per year. Taking 1.8 million years for billion leaves U-235 at {F:checkOklo(0.0018):at} percent, too little to run, and is caught. The drawing runs the U-235 fraction back in time.",
   draw=DCV(["",r"""
    const X=tg=>-2.1+tg/2.5*4.2, Y=p=>-1+p/6.5*2.0, l5=Math.LN2/.7038, l8=Math.LN2/4.468, R0=.0072/.9928; const P=[]; for(let tg=0;tg<=2.5;tg+=.02){ const R=R0*Math.exp((l5-l8)*tg); P.push(cam([X(tg),0,Y(R/(1+R)*100)])); } line(g,P,'#f0c890',3);
    line(g,[cam([X(0),0,Y(3)]),cam([X(2.5),0,Y(3)])],'#e0604a',1.2); mono(g,'~3%: reactor fuel',cam([X(.05),0,Y(3)+.06]),RD,11); BALL(g,cam([X(2),0,Y(3.672)]),6,'#ffffff'); mono(g,'Oklo, 2 Gyr ago: 3.67%',cam([X(2)-.9,0,Y(3.672)+.12]),A,12);
    mono(g,'billions of years ago →',cam([1,0,-1.2]),B,12); TOPL(g,'|Δα/α| < 1.1×10⁻⁸ over 1.8 Gyr',cam([-2.3,0,1.35]),A,14);
    """+TL('U-235 then: 3.67% · α then = α now to 1.1×10⁻⁸','the U-235 share of natural uranium, rising as we look back in time (gold), past the reactor-fuel line (red)')+r"""
    return 'a gold curve rising to the right past a red horizontal line, with a white dot marking two billion years'; """]))

sp(n='04', slot=4, when=2021, who='in 4 · clocks', mode='cv', slug='atomic-clock-alpha-drift', name='Two Clocks in One Atom', check='R.checkClocks()', zoom=1.35, blurb=B_,
   eli5="Here's a clever trick. Inside one single ytterbium atom, there are two different clock ticks, and if alpha changed, the two would drift apart at different speeds, like two runners who get tired differently. Scientists in Germany compared them for years. They found no drift at all: alpha changes, if at all, by less than about one part in a billion billion per year. Amazingly, that agrees with the two-billion-year-old natural reactor, two methods a whole geological age apart. The page shows two clock hands staying in step.",
   grown="PTB (Lange et al., 2021) compared the E3 and E2 optical transitions of one ¹⁷¹Yb⁺ ion over years: α̇/α = (1.0 ± 1.1)×10⁻¹⁸ per year. At two standard deviations that is 5.760×10⁻⁹ over Oklo’s 1.8 Gyr, inside Oklo’s 1.1×10⁻⁸. A detected drift of 10⁻¹⁶ per year would add up beyond Oklo’s bound and is caught. The drawing turns two clock hands that never part.",
   draw=DCV(["",r"""
    for(const [cx,col,lab] of [[-1,'#f0c890','E3'],[1,'#7ae0ff','E2']]){ const c0=cam([cx,0,-.15]); g.strokeStyle=col; g.lineWidth=2.5; g.beginPath(); g.arc(c0[0],c0[1],85,0,6.283); g.stroke(); const a=t*1.2; g.beginPath(); g.moveTo(c0[0],c0[1]); g.lineTo(c0[0]+70*Math.cos(a-1.57),c0[1]+70*Math.sin(a-1.57)); g.stroke(); mono(g,lab,[c0[0]-10,c0[1]+110],col,14); }
    mono(g,'ratio steady: α̇/α = (1.0 ± 1.1)×10⁻¹⁸ per year',cam([-1.6,0,-1.3]),A,13); TOPL(g,'over Oklo’s 1.8 Gyr: ≤ 5.760×10⁻⁹, inside 1.1×10⁻⁸',cam([-2.3,0,1.35]),A,14);
    """+TL('two clocks in one Yb⁺ ion: α̇/α = (1.0 ± 1.1)×10⁻¹⁸ per year','two optical clocks in one ion (gold, cyan), whose hands would part if α drifted')+r"""
    return 'two circular clock faces, gold and cyan, their hands turning in step'; """]))

sp(n='05', slot=5, when=1969, who='in 5 · the Moon', mode='cv', slug='lunar-laser-ranging-g', name='Mirrors on the Moon', check='R.checkLLR()', zoom=1.35, blurb=B_,
   eli5="Astronauts left mirrors on the Moon in 1969. Ever since, observatories have fired laser flashes at them and timed how long the light takes to bounce back, measuring the Moon's distance to within millimetres. If gravity were slowly weakening, as Dirac guessed, the Moon's orbit would slowly change in a way those measurements would catch. Fifty years of flashes say: gravity hasn't changed. Dirac's guess misses by almost a thousand times the measurement error. The page bounces a laser pulse off the Moon.",
   grown="Apollo 11 left the first retroreflector in 1969; ranging now reaches millimetres. Lunar laser ranging gives Ġ/G = (7.1 ± 7.6)×10⁻¹⁴ per year (2018), consistent with zero; Dirac’s 1/t₀ = 7.246×10⁻¹¹ per year is excluded by 953 standard deviations. Dirac’s shrinking G put in as the drift is caught. The drawing fires a pulse from Earth to the Moon and back.",
   draw=DCV(["",r"""
    const E0=cam([-1.8,0,-.4]), M0=cam([1.7,0,.4]); g.fillStyle='#1a3a5a'; g.beginPath(); g.arc(E0[0],E0[1],45,0,6.283); g.fill(); g.fillStyle='#c8c0b0'; g.beginPath(); g.arc(M0[0],M0[1],22,0,6.283); g.fill();
    const u=(t*.35)%2, f=u<1?u:2-u; const x=-1.8+f*3.5, z=-.4+f*.8; g.shadowColor='#ff4a3a'; g.shadowBlur=15; BALL(g,cam([x,0,z]),5,'#ff6a5a'); g.shadowBlur=0; line(g,[cam([-1.8,0,-.4]),cam([1.7,0,.4])],'rgba(255,106,90,.25)',1);
    mono(g,'round trip ~2.5 s · timed to picoseconds',cam([-1.2,0,-1.2]),A,13); TOPL(g,'Ġ/G = (7.1 ± 7.6)×10⁻¹⁴ /yr · Dirac out by 953σ',cam([-2.3,0,1.35]),A,14);
    """+TL('lunar laser ranging: Ġ/G = (7.1 ± 7.6)×10⁻¹⁴ per year','a laser pulse (red) bouncing between the Earth (blue) and a reflector on the Moon (grey)')+r"""
    return 'a blue Earth at lower left and a grey Moon at upper right with a red dot travelling back and forth between them'; """]))

sp(n='06', slot=6, when=1948, who='in 6 · the first minutes', mode='cv', slug='first-minutes-helium', name='The First Three Minutes', check='R.checkHelium()', zoom=1.35, blurb=B_,
   eli5="In the first few minutes after the Big Bang, the universe was a hot soup of protons and neutrons. As it cooled, about one neutron was left for every seven protons, and almost all those neutrons got locked inside helium. Do the sums and a quarter of all the ordinary matter should be helium, and when astronomers look at the oldest gas in the universe, that's what they find! If gravity or alpha had been different back then, the soup would have cooled at a different speed and made a different amount of helium. The page cooks the first helium.",
   grown="Neutron–proton freeze-out near 0.8 MeV gives n/p ≈ e^(−1.293/0.8) = 0.1986; by the time deuterium survives, n/p ≈ 1/7, and nearly every neutron ends in helium-4: Y = 2(n/p)/(1+n/p) = 0.2500 by mass, against about 0.245 measured in the most pristine gas (Gamow, Alpher and Herman from 1948). With no neutron–proton mass difference (n/p = 1) everything would be helium, which is caught. The drawing pairs neutrons with protons into helium as the universe cools.",
   draw=DCV(["",r"""
    const T=(t*.12)%1; for(let i=0;i<32;i++){ const x=-1.9+(i%8)*.5, z=-.8+Math.floor(i/8)*.4, isN=i%8===0; const j=.06*(1-T)*Math.sin(t*9+i*2); BALL(g,cam([x+j,0,z+j]),isN?6:5,isN?'#7ae0ff':'#e0604a'); if(T>.6&&isN){ g.strokeStyle='#f0c890'; g.lineWidth=2; const c0=cam([x+.1,0,z]); g.beginPath(); g.arc(c0[0],c0[1],22,0,6.283); g.stroke(); } }
    mono(g,(1-T)>.4?'hot: freeze-out n/p = 0.1986':'cool: ~1 n per 7 p → helium (gold rings)',cam([-1.9,0,.9]),A,13);
    TOPL(g,'Y = 2(n/p)/(1+n/p) = 0.2500 · measured about 0.245',cam([-2.3,0,1.35]),A,14);
    """+TL('primordial helium: Y = 0.2500 with n/p = 1/7','protons (red) and neutrons (cyan) cooling; the neutrons end up bound in helium (gold rings)')+r"""
    return 'a grid of red dots with every eighth dot cyan, jiggling, then gold rings forming around the cyan ones'; """]))

sp(n='07', slot=7, when=2019, who='CENTRE · α', mode='cv', slug='alpha-pure-number', name='The Centre: A Number With No Units', check='R.checkAlpha()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Since 2019, the speed of light, Planck's number and the electron's charge are fixed exactly by definition, so asking 'did the speed of light change?' doesn't mean anything anymore: it's the ruler. The question that still makes sense is about pure numbers with no units, numbers that come out the same whether you use metres or miles. The most famous is alpha, about 1 divided by 137.036, which sets how strongly light and electrons grab each other. Every test on this shelf is really asking: has alpha, or a number like it, ever changed? The page writes alpha and shows the units cancelling away.",
   grown="α = e²/(4πε₀ħc) = μ₀ce²/2h is dimensionless: 1/α = 137.035999. With e, h and c exact since 2019, the magnetic constant is measured, μ₀ = 4π×10⁻⁷ × (1 + 5.44×10⁻¹⁰). Only dimensionless combinations such as α and m_p/m_e can be tested for variation. Putting ħ for h gives 1/α = {F:checkAlpha(1.0545718176461565e-34):α =}, and keeping μ₀ exactly 4π×10⁻⁷ moves α by 5.5×10⁻¹⁰, beyond its measured precision; both are caught. The drawing cancels the units out of α.",
   draw=DCV(["",r"""
    const u=(t*.3)%3; mono(g,'α = μ₀ c e² / 2h',cam([-1.7,0,.5]),A,26);
    const U=[['μ₀','N/A²'],['c','m/s'],['e²','C²'],['h','J s']]; U.forEach(([s,un],i)=>{ const x=-1.7+i*.95, z=-.1; mono(g,s,cam([x,0,z]),'#f0c890',18); mono(g,un,cam([x,0,z-.3]),u>1+i*.4?'rgba(224,96,74,.25)':'#e0604a',14); if(u>1+i*.4) line(g,[cam([x-.05,0,z-.25]),cam([x+.5,0,z-.35])],'#e0604a',2); });
    mono(g,u>2.7?'units: none · 1/α = 137.035999':'',cam([-1.7,0,-.9]),'#ffffff',18);
    TOPL(g,'since 2019 μ₀ is measured: 4π×10⁻⁷ × (1 + 5.44×10⁻¹⁰)',cam([-2.3,0,1.35]),A,14);
    """+TL('1/α = 137.035999, a pure number','α written out, its units (red) crossed out one by one until a bare number is left')+r"""
    return 'a formula for alpha with four symbols and their units beneath, the units struck out one after another, then 137.035999 appearing'; """]))

sp(n='08', slot=8, when=2015, who='out 1 · the background', mode='cv', slug='cmb-alpha-recombination', name='α When the Universe Was Young', check='R.checkCMB()', zoom=1.35, blurb=B_,
   eli5="When the universe was 380,000 years old, it cooled enough for electrons to settle onto protons and make the first atoms, and light could suddenly travel freely. That light is still around us as the faint glow of the cosmic background. The moment it happened depended on alpha. The Planck satellite mapped that glow so precisely that it tells us alpha back then was the same as today to within about one percent. The page shows the glow and when it was released.",
   grown="Recombination at z ≈ 1090 happens at a temperature set by α²; Planck (2015) gives α/α₀ = 0.9934 ± 0.0042, within about 1.1% (Planck intermediate results XXIV); such a ratio would move recombination by Δz = 14.3. α at recombination 10% low is caught. The drawing releases the background light at recombination and marks how far α could shift it.",
   draw=DCV(["",r"""
    for(let i=0;i<300;i++){ const x=-2.1+((i*37)%100)/100*4.2, z=-1+((i*53)%100)/100*1.9, v=Math.sin(i*1.7+t*.3); dot(g,cam([x,0,z]),2.2,v>0?'rgba(240,120,90,.55)':'rgba(120,170,240,.55)'); }
    const X=z=>-2.1+(1300-z)/400*4.2; line(g,[cam([X(1090),0,-1]),cam([X(1090),0,.9])],'#ffffff',2); line(g,[cam([X(1090-14.3),0,-1]),cam([X(1090-14.3),0,.9])],'rgba(240,200,144,.8)',1.5); mono(g,'z = 1090',cam([X(1090)-.35,0,.95]),A,12);
    TOPL(g,'Planck: α then / α now = 0.9934 ± 0.0042 · Δz = 14.3',cam([-2.3,0,1.35]),A,14);
    """+TL('α at recombination: 0.9934 ± 0.0042 of today','the cosmic background’s hot and cold spots, the recombination line (white) and where a 0.66% change in α would move it (gold)')+r"""
    return 'a speckled field of reddish and bluish dots with a white vertical line and a faint gold line just beside it'; """]))

sp(n='09', slot=9, when=1999, who='out 2 · quasar lines', mode='cv', slug='many-multiplet-method', name='Fingerprints in Quasar Light', check='R.checkMultiplet()', zoom=1.35, blurb=B_,
   eli5="Quasars are blazing cores of galaxies so far away their light left billions of years ago. On its way, the light passes through clouds of gas, and each kind of atom in the cloud removes a few exact colours, leaving dark lines like a barcode. If alpha was different back then, some lines would shift one way and others a different way, a pattern no moving cloud could fake. Scientists compare many lines at once, the many-multiplet method. The page shows lines shifting by different amounts.",
   grown="The many-multiplet method (Dzuba, Flambaum and Webb, 1999): each transition shifts by Δv = −2c(q/ω)Δα/α, with q from many-body calculations; lines with different q move differently, so a velocity shift of the whole cloud can be told apart. An iron II line with q/ω = 0.0359 moves 0.215 km/s for Δα/α = 10⁻⁵, about half a 0.4 km/s ESPRESSO pixel (illustrative q). Using a line with q = 0 as the probe sees nothing and is caught. The drawing shifts absorption lines in proportion to their q.",
   draw=DCV(["",r"""
    slab(g,cam,-2.1,2.1,-.05,.05,-.5,.4,'rgba(240,200,144,.15)',1); const d=.5+.5*Math.sin(t*.6); const L=[[-1.6,.1],[-.9,.6],[-.2,1],[.5,.2],[1.3,.8]];
    L.forEach(([x,q])=>{ line(g,[cam([x,0,-.5]),cam([x,0,.4])],'rgba(255,255,255,.25)',1); line(g,[cam([x+q*.25*d,0,-.5]),cam([x+q*.25*d,0,.4])],q>.5?'#7ae0ff':'#f0c890',3); mono(g,'q '+(q>.5?'large':'small'),cam([x-.15,0,-.7]),B,11); });
    TOPL(g,'Δv = 2c(q/ω)Δα/α · Fe II: 0.215 km/s per 10⁻⁵',cam([-2.3,0,1.35]),A,14);
    """+TL('many multiplets: Δv = −2c(q/ω)Δα/α','absorption lines from one cloud; if α differed, high-q lines (cyan) shift more than low-q lines (gold); shifts exaggerated')+r"""
    return 'a pale band with five dark lines, each sliding sideways by a different amount from a faint original position'; """]))

sp(n='10', slot=10, when=2022, who='out 3 · ESPRESSO', mode='cv', slug='espresso-quasar-alpha', name='The Most Careful Look', check='R.checkESPRESSO()', zoom=1.35, blurb=B_,
   eli5="Older telescopes found hints that alpha might have been different far away, but their colour rulers were wobbly. A newer instrument in Chile, called ESPRESSO, uses a laser comb as its ruler, a row of laser colours spaced perfectly evenly, like the marks on a perfect tape measure. In 2022 it stared for 16 hours at one bright quasar and measured alpha in a cloud billions of light-years away. The answer: the same as here, to about one part in a million. The page lines the quasar's lines up against the comb.",
   grown="Murphy et al. (2022), ESPRESSO on the VLT with laser-frequency-comb calibration: 16.1 h on HE 0515−4414, absorber at z = 1.15, Δα/α = 1.3 ± 1.3 (stat) ± 0.4 (sys) ppm, ± 1.36 ppm total, consistent with no change; analysis blinded. Reading the result as 13 ppm is caught. The drawing sets absorption lines against the comb’s evenly spaced teeth.",
   draw=DCV(["",r"""
    for(let i=0;i<=42;i++){ const x=-2.1+i*.1; line(g,[cam([x,0,.1]),cam([x,0,.5])],'rgba(122,224,255,.7)',1.2); }
    const P=[]; for(let x=-2.1;x<=2.1;x+=.005){ let y=0; for(const c0 of [-1.5,-.4,.3,1.4]) y+=.5*Math.exp(-(((x-c0)/.05)**2)); P.push(cam([x,0,-.2-y*.8])); } line(g,P,'#f0c890',2);
    mono(g,'laser comb (cyan) · quasar spectrum (gold)',cam([-2.1,0,.7]),B,12);
    TOPL(g,'HE 0515−4414, z = 1.15: Δα/α = 1.3 ± 1.36 ppm',cam([-2.3,0,1.35]),A,14);
    """+TL('ESPRESSO 2022: Δα/α = 1.3 ± 1.3 ± 0.4 ppm','a laser frequency comb (cyan teeth) calibrating a quasar spectrum with absorption dips (gold)')+r"""
    return 'evenly spaced cyan vertical ticks along the top and a gold line below with four downward dips'; """]))

sp(n='11', slot=11, when=1953, who='out 4 · carbon', mode='cv', slug='hoyle-state-carbon', name='Why There Is Carbon', check='R.checkHoyle()', zoom=1.35, blurb=B_,
   eli5="Every carbon atom in your body was made inside a star by squeezing three helium atoms together. But that's very hard to do, almost impossible, unless carbon has a special 'landing spot', an energy level at just the right height. In 1953 Fred Hoyle said: since we exist, that landing spot must be there! Experimenters looked and found it, at almost exactly where he predicted. If alpha were a bit different, the landing spot would move and stars would make almost no carbon. The page shows three heliums joining at the landing spot.",
   grown="Three ⁴He nuclei sit 7.2747 MeV above the ground state of ¹²C (from atomic masses). Hoyle (1953) predicted a resonance just above that threshold; it was found at 7.654 MeV (Cook, Fowler, Lauritsen and Lauritsen, 1957), 0.3795 MeV above. A level at the bare threshold, no resonance, is caught. The drawing joins three helium nuclei at the Hoyle level of carbon’s energy ladder.",
   draw=DCV(["",r"""
    const Y=E=>-1+E/9*2; [[0,'ground'],[4.44,'4.44'],[7.6542,'Hoyle 7.654']].forEach(([E,l])=>{ line(g,[cam([.6,0,Y(E)]),cam([1.8,0,Y(E)])],E>7?'#f0c890':'#ffffff',E>7?3:2); mono(g,l,cam([1.85,0,Y(E)-.03]),A,12); }); line(g,[cam([.6,0,Y(7.2747)]),cam([1.8,0,Y(7.2747)])],'rgba(224,96,74,.8)',1.2); mono(g,'3 × ⁴He 7.2747',cam([-.5,0,Y(7.2747)-.03]),RD,12);
    const u=(t*.3)%1; for(let k=0;k<3;k++){ const a=k*2.094+t; BALL(g,cam([-1.3+(1-u)*.6*Math.cos(a)+u*2.5,0,Y(7.6542)+(1-u)*.5*Math.sin(a)]),7,'#7ae0ff'); }
    TOPL(g,'the Hoyle level sits 0.3795 MeV above three heliums',cam([-2.3,0,1.35]),A,14);
    """+TL('3 ⁴He → ¹²C* at 7.654 MeV (Hoyle state)','three helium nuclei (cyan) joining at carbon’s Hoyle level (gold), just above their threshold (red)')+r"""
    return 'a short ladder of energy levels on the right, a gold top rung, and three cyan balls spiralling in to land on it'; """]))

sp(n='12', slot=12, when=2024, who='out 5 · thorium', mode='cv', slug='thorium-229-alpha-sensitivity', name='A Clock Made of a Nucleus', check='R.checkThorium()', zoom=1.35, blurb=B_,
   eli5="Atomic clocks tick with electrons. But one special kind of atom, thorium-229, has a tick inside its nucleus that's low enough for a laser to reach. In 2024 scientists finally hit it, with ultraviolet light of a colour too deep for our eyes. A clock made from it would be inside the nucleus, where electric and nuclear forces balance, so it's expected to notice a change in alpha far more easily than any clock we have now. It's the next way to ask whether nature's numbers stay put. The page shines a laser into a nucleus.",
   grown="Thorium-229’s isomer transition was counted in 2024 against an optical clock: 2020407384335 kHz, 8.355734 eV, 148.382 nm in the vacuum ultraviolet. Its energy balances large nuclear and Coulomb terms, so it is expected to be far more sensitive to α than electronic transitions. The frequency read in hertz as kilohertz puts the line at {F:checkThorium(2020407384335):at} nm and is caught. The drawing excites a nucleus with a VUV laser.",
   draw=DCV(["",r"""
    const c0=cam([.6,0,-.1]); for(let i=0;i<14;i++){ const a=i*.45+t*.2, r=22+8*Math.sin(i*1.3); g.fillStyle=i%2?'#e0604a':'#7ae0ff'; g.beginPath(); g.arc(c0[0]+r*Math.cos(a)*.6,c0[1]+r*Math.sin(a)*.6,9,0,6.283); g.fill(); }
    const on=(t*.4)%2<1; if(on){ g.shadowColor='#b48aff'; g.shadowBlur=18; line(g,[cam([-2.1,0,-.1]),cam([.35,0,-.1])],'#b48aff',3); g.shadowBlur=0; g.strokeStyle='#b48aff'; g.lineWidth=2; g.beginPath(); g.arc(c0[0],c0[1],50,0,6.283); g.stroke(); }
    mono(g,'148.382 nm (vacuum ultraviolet)',cam([-2,0,.1]),'#b48aff',13); TOPL(g,'²²⁹Th: 8.355734 eV · counted 2024',cam([-2.3,0,1.35]),A,14);
    """+TL('thorium-229 nuclear clock: 8.355734 eV, 148.382 nm','a vacuum-ultraviolet laser (violet) driving the thorium-229 nucleus (red and cyan nucleons)')+r"""
    return 'a cluster of red and cyan balls with a violet laser beam reaching it from the left and a violet ring pulsing around it'; """]))

sp(n='13', slot=13, when=2012, who='out 6 · the dipole?', mode='cv', slug='quasar-alpha-dipole', name='Does α Change Across the Sky?', check='R.checkDipole()', zoom=1.35, blurb=B_,
   eli5="Some astronomers looked at quasars all over the sky with two big telescopes, one in Hawaii and one in Chile, and found something startling: alpha seemed a tiny bit bigger in one direction of the sky and a tiny bit smaller in the opposite direction, by about ten parts in a million. If true, nature's rules would differ across the universe! But the evidence was strong-ish, not overwhelming, the old instruments had ruler problems, and the newer, more careful measurement in one direction found no change. Nobody has confirmed it. That's why this page is AMBER. It shows the claimed pattern on the sky.",
   grown="King, Webb et al. (2012), Keck plus VLT: an angular dipole in Δα/α of amplitude 0.97 (+0.22 −0.20)×10⁻⁵ toward RA 17.3 h, dec −61°, required at 4.1σ over a monopole. Calibration problems in slit spectrographs were later found; ESPRESSO’s ± 1.36 ppm on one sightline (7.13 times finer than the amplitude) saw no change; the CMB cannot test a dipole at those redshifts. AMBER: claimed, disputed, not confirmed. Declaring it a 5σ discovery is caught. The drawing paints the claimed dipole on a sky map.",
   draw=DCV(["",r"""
    const c0=cam([0,0,-.05]); for(let i=0;i<1400;i++){ const u=((i*.7548776662)%1)*2-1, v=((i*.5698402910+.13)%1)*2-1; if(u*u+v*v>1) continue; const val=Math.cos(Math.atan2(v,u)-.8+.05*Math.sin(t*.3))*Math.hypot(u,v); g.fillStyle=val>0?'rgba(224,96,74,'+(.2+.6*val).toFixed(2)+')':'rgba(122,224,255,'+(.2-.6*val).toFixed(2)+')'; g.beginPath(); g.arc(c0[0]+u*200,c0[1]+v*100,4,0,6.283); g.fill(); }
    g.strokeStyle='#f0c890'; g.lineWidth=2; g.beginPath(); g.ellipse(c0[0],c0[1],205,105,0,0,6.283); g.stroke();
    mono(g,'claimed: 0.97×10⁻⁵ at 4.1σ',cam([-2.1,0,-1.25]),A,13); mono(g,'AMBER: not confirmed',cam([.9,0,-1.25]),'#ffb03a',14);
    TOPL(g,'ESPRESSO, one sightline: ± 1.36 ppm, no change',cam([-2.3,0,1.35]),A,14);
    """+TL('the quasar α dipole: claimed 4.1σ, disputed','a sky map of the claimed dipole: α higher toward one side (red) and lower opposite (cyan) · AMBER')+r"""
    return 'an oval sky map shaded red on one side fading to cyan on the other, outlined in gold'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='cv', slug='critic-of-the-constants', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because the sky pattern isn't confirmed. It throws out three ideas. 'The numbers were fixed in 2019, so they can't change': no, fixing them sets our rulers, but nature's pure numbers like alpha could still change, and that's exactly what these tests check. 'The sky pattern is a proven discovery': not yet. 'Gravity has been weakening': no, the Moon mirrors rule it out by a mile. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'α has not changed measurably in two billion years' (Oklo and the clocks agree) and 'Dirac’s shrinking G is ruled out' (953σ); rejected 'fixed in 2019, so they cannot change', 'the dipole is established', 'G has been shrinking'. A critic with tests off passes all five and is caught. Every planted fault carries a probe against measured data; drawings are syntax-checked and arrows checked before anything is written. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('cv',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'pure numbers, tested',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: α itself · weakest: the quasar dipole',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/cv_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv25=slot_svg
def slot_svg(slot, when, who): return _sv25(slot,when,who).replace('the 2019 SI','the constancy of the constants')
