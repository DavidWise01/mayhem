exec(open('/home/claude/mayhem/dm_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("dm:['#06040c','#3a2a5a']};","dm:['#06040c','#3a2a5a'],de:['#030a0a','#1f5a50']};")
INK = INK.replace("} else if(mode==='dm'){", "} else if(mode==='de'){ g.globalAlpha=.07; g.strokeStyle='#7affd0'; const sp=60+20*Math.sin(this.f*.002); for(let x=(k2.w/2)%sp;x<k2.w;x+=sp){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,k2.h); g.stroke(); } for(let y=(k2.h/2)%sp;y<k2.h;y+=sp){ g.beginPath(); g.moveTo(0,y); g.lineTo(k2.w,y); g.stroke(); } } else if(mode==='dm'){",1)
assert INK!=_o and "mode==='de'" in INK
ART = ART.replace("const P={dm:","const P={de:['#0f2a28','#030a0a','#010404'],dm:")
ART = ART.replace("||kind==='dm'){","||kind==='dm'||kind==='de'){")
assert "de:['#0f2a28'" in ART and "kind==='de'" in ART
def DE(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('de',["const LAM='#7affd0',MAT='#9a7aff',SNG='#ffd27a';"+b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+GX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1929, who='in 1 · Hubble', mode='de', slug='hubble-law-expansion', name='Everything Is Moving Apart', check='R.checkHubble()', zoom=1.35, blurb=B_,
   eli5="In 1929 Edwin Hubble noticed that almost every galaxy is rushing away from us, and the farther away it is, the faster it goes. That's exactly what you'd see if space itself were stretching, like dots drawn on a balloon being blown up: every dot sees every other dot moving away, faster the farther it is. If you run the movie backwards at today's speed, everything comes together about fourteen and a half billion years ago. The page shows galaxies moving apart, the far ones fastest.",
   grown="Hubble (1929): v = H₀d; with H₀ ≈ 67.4 km/s/Mpc the Hubble time 1/H₀ = 14.51 billion years. H₀ in the wrong unit (per kiloparsec) is caught. The drawing spreads a grid of galaxies, distant ones fastest.",
   draw=DE(["",r"""
    const s=1+.35*((t*.25)%1); for(let i=-3;i<=3;i++) for(let j=-2;j<=2;j++){ const x=i*.55*s, z=j*.4*s; if(Math.abs(x)<2.3&&Math.abs(z)<1.1) BALL(g,cam([x,0,z]),4,(i===0&&j===0)?'#ffffff':SNG); }
    for(const [i,j] of [[1,0],[3,1],[-2,-2]]){ const x=i*.55*s, z=j*.4*s; line(g,[cam([x,0,z]),cam([x*1.15,0,z*1.15])],LAM,2); }
    mono(g,'v = H₀ d · H₀ ≈ 67.4 km/s/Mpc',cam([-2.1,0,-1.25]),A,13); mono(g,'1/H₀ = 14.51 billion years',cam([.5,0,-1.25]),LAM,12); TOPL(g,'Hubble, 1929',cam([-2.3,0,1.35]),B,13);
    """+TL('Hubble’s law: v = H₀d, 1/H₀ = 14.51 Gyr','a grid of galaxies (gold) spreading from ours (white); arrows (teal) are longer for farther galaxies')+r"""
    return 'a grid of gold dots spreading outward from a white dot, with teal arrows longer at the edges'; """]))

sp(n='02', slot=2, when=1980, who='in 2 · slowing', mode='de', slug='expected-deceleration', name='It Should Be Slowing Down', check='R.checkSlowing()', zoom=1.35, blurb=B_,
   eli5="Throw a ball up in the air and gravity slows it down. Everyone expected the universe to work the same way: all the matter pulling on all the other matter should gradually slow the expansion. But that idea had an embarrassing problem. If the universe were full of matter and slowing down, it would be under ten billion years old, younger than some of the stars inside it! Like a child being older than its mother. Something was wrong. The page shows a ball slowing as it rises.",
   grown="Matter only (Ω_m = 1): q₀ = Ω_m/2 = 0.50 and the age is 9.67 billion years, younger than the oldest stars (about 12). Matter that pushes (Ω_m < 0) is caught. The drawing slows a rising ball and marks the age conflict.",
   draw=DE(["",r"""
    const u=(t*.3)%1, h=1.6*(1-(1-u)*(1-u)); BALL(g,cam([0,0,-1+h]),7,MAT); line(g,[cam([-1.5,0,-1]),cam([1.5,0,-1])],'#b0b0c0',2);
    slab(g,cam,1.2,1.4,-.1,.1,-1,-1+9.67/14*1.6,MAT,.9); slab(g,cam,1.6,1.8,-.1,.1,-1,-1+12/14*1.6,SNG,.9); mono(g,'universe 9.67',cam([.75,0,-1.2]),MAT,11); mono(g,'oldest stars ~12',cam([1.5,0,-1.2]),SNG,11);
    mono(g,'matter only: q₀ = 0.50, slowing',cam([-2.1,0,.9]),A,13); TOPL(g,'gravity should brake the expansion',cam([-2.3,0,1.35]),A,14);
    """+TL('matter only: q₀ = 0.50, age 9.67 Gyr < oldest stars','a ball (violet) slowing as it rises; bars compare that universe’s age (violet) with the oldest stars (gold)')+r"""
    return 'a violet ball rising and slowing above a grey line, beside a short violet bar and a taller gold bar'; """]))

sp(n='03', slot=3, when=1998, who='in 3 · supernovae', mode='de', slug='supernovae-accelerating', name='The Candles Were Too Dim', check='R.checkSupernovae()', zoom=1.35, blurb=B_,
   eli5="Some exploding stars always blow up with the same brightness, so how bright they look tells you how far away they are, like knowing how bright a 100-watt bulb is. In 1998 two teams measured very distant ones and found them dimmer than expected, meaning farther away than they should be if the expansion were slowing. The only explanation: the expansion is speeding up. It was such a shock that both teams spent months checking for mistakes before announcing it. The page compares the expected candle with the dimmer one seen.",
   grown="At z = 0.5 today’s accelerating model delivers 70.0% of the light of a matter-only universe (0.388 mag fainter) and 82.8% of an Ω_m = 0.3 universe with no dark energy; the 1998 teams reported the distant supernovae about 25% fainter than expected. No dark energy, or half of it, is caught. The drawing dims a candle against the expectation.",
   draw=DE(["",r"""
    const p=.6+.4*Math.sin(t*2); g.shadowColor=SNG; g.shadowBlur=30*p; BALL(g,cam([-1,0,.1]),16,SNG); g.shadowBlur=0; g.globalAlpha=.70; g.shadowColor=SNG; g.shadowBlur=18*p; BALL(g,cam([1,0,.1]),13,SNG); g.shadowBlur=0; g.globalAlpha=1;
    mono(g,'expected (slowing)',cam([-1.5,0,-.4]),A,12); mono(g,'seen: about 25% fainter',cam([.5,0,-.4]),SNG,12);
    mono(g,'model: 70.0% of matter-only flux at z = 0.5',cam([-2.1,0,-1.1]),A,13); mono(g,'82.8% of Ω_m = 0.3 with no dark energy',cam([-2.1,0,-1.32]),LAM,12); TOPL(g,'1998: the expansion is speeding up',cam([-2.3,0,1.35]),A,14);
    """+TL('supernovae at z = 0.5: dimmer than a slowing universe allows','the brightness a supernova should have if the expansion were slowing (left) and the dimmer one measured (right)')+r"""
    return 'two glowing gold stars, the right one smaller and dimmer'; """]))

sp(n='04', slot=4, when=2000, who='in 4 · flat', mode='de', slug='flat-universe-missing-energy', name='Flat, With Something Missing', check='R.checkFlat()', zoom=1.35, blurb=B_,
   eli5="Space itself can be curved, like a ball or a saddle, or flat like a tabletop. You can tell by measuring the size of the spots in the oldest light: on a curved surface they'd look bigger or smaller. They're exactly the size flat space predicts. But flat space needs a certain total amount of stuff, and when we add up all the matter, ordinary and dark, we only get about a third of it. Two-thirds is missing, and it isn't matter. The page shows the three shapes and the measured spot size.",
   grown="The first acoustic peak at ℓ ≈ 220 means a flat universe, total density critical; matter supplies 0.315, leaving 0.685. A curved universe is caught. The drawing compares spot sizes in curved and flat geometries and fills the missing part.",
   draw=DE(["",r"""
    for(const [x,r,l,col] of [[-1.5,26,'closed: spots look big','rgba(255,255,255,.6)'],[0,18,'flat: ℓ ≈ 220 (measured)',LAM],[1.5,11,'open: spots look small','rgba(255,255,255,.6)']]){ const c0=cam([x,0,.3]); g.strokeStyle=col; g.lineWidth=2; g.beginPath(); g.arc(c0[0],c0[1],r*(1+.05*Math.sin(t*2)),0,6.283); g.stroke(); mono(g,l,cam([x-.55,0,-.15]),col,11); }
    slab(g,cam,-1.9,-1.9+3.8*.315,-.1,.1,-.75,-.6,MAT,.9); slab(g,cam,-1.9+3.8*.315,1.9,-.1,.1,-.75,-.6,LAM,.5); mono(g,'matter 0.315',cam([-1.9,0,-.95]),MAT,12); mono(g,'missing 0.685',cam([0,0,-.95]),LAM,12);
    TOPL(g,'flat: total = critical density',cam([-2.3,0,1.35]),A,14);
    """+TL('flatness: matter 0.315 of the needed 1, missing 0.685','spot sizes in closed, flat and open geometries, and the total density bar: matter (violet) and the missing part (teal)')+r"""
    return 'three circles of different sizes, the middle teal one measured, above a bar a third violet and two-thirds teal'; """]))

sp(n='05', slot=5, when=2025, who='in 5 · the ruler', mode='de', slug='bao-standard-ruler', name='A Ruler Written by Sound', check='R.checkRuler()', zoom=1.35, blurb=B_,
   eli5="In the baby universe, sound waves rippled through the hot gas, and when the gas cooled they froze in place, leaving a faint favourite distance between galaxies: about 480 million light-years, or 147 megaparsecs. It's like a ruler printed across the whole sky. Measure how big that ruler looks at different distances, and you learn how the universe has stretched over time. In 2025 a survey called DESI measured it using more than fourteen million galaxies and quasars. The page lays the ruler out at different distances.",
   grown="Baryon acoustic oscillations: a preferred separation of about 147 Mpc; measured at many redshifts it maps the expansion history; DESI DR2 (2025) used more than 14 million galaxies and quasars. A ruler in kiloparsecs is caught. The drawing shows rings of the same true size at three distances.",
   draw=DE(["",r"""
    for(const [x,r,l] of [[-1.5,44,'near'],[0,28,'farther'],[1.4,17,'farthest']]){ const c0=cam([x,0,.2]); g.strokeStyle=LAM; g.lineWidth=2; g.beginPath(); g.arc(c0[0],c0[1],r,0,6.283); g.stroke(); for(let k=0;k<10;k++){ const a=k/10*6.283+t*.2; dot(g,[c0[0]+r*Math.cos(a),c0[1]+r*Math.sin(a)],2.5,SNG); } dot(g,c0,3,SNG); mono(g,l,cam([x-.2,0,-.45]),A,11); }
    mono(g,'the same 147 Mpc, looking smaller with distance',cam([-2.1,0,-1.05]),A,13); mono(g,'DESI 2025: more than 14 million galaxies and quasars',cam([-2.1,0,-1.3]),LAM,12); TOPL(g,'the sound horizon as a ruler',cam([-2.3,0,1.35]),A,14);
    """+TL('BAO: a 147 Mpc ruler seen at many distances','rings of galaxies (gold) at the same true size, appearing smaller farther away (teal rings)')+r"""
    return 'three teal rings dotted with gold, shrinking from left to right'; """]))

sp(n='06', slot=6, when=2003, who='in 6 · the turnover', mode='de', slug='acceleration-turnover', name='When the Braking Stopped', check='R.checkTurnover()', zoom=1.35, blurb=B_,
   eli5="Matter thins out as the universe grows, like guests spreading out in a bigger and bigger room. But dark energy, if it's a property of empty space itself, doesn't thin out: every new bit of space comes with its own. So early on, matter won and the expansion slowed. Billions of years later the matter had thinned so much that dark energy took over, and the expansion started speeding up. We know when the switch happened. The page plots the two densities crossing.",
   grown="Matter dilutes as (1+z)³, a cosmological constant does not: slowing turned to speeding up at z = 0.632 (Ω_m(1+z)³ = 2Ω_Λ) and dark energy overtook matter at z = 0.296. No dark energy (no turnover) is caught. The drawing crosses the two density curves.",
   draw=DE(["",r"""
    const X=z=>1.9-z/3*3.8, Y=l=>-1+(l+1)/2.4*1.9; const P=[],Q=[]; for(let z=0;z<=3;z+=.03){ P.push(cam([X(z),0,Y(Math.log10(0.315*(1+z)**3))])); Q.push(cam([X(z),0,Y(Math.log10(0.685))])); } line(g,P,MAT,3); line(g,Q,LAM,3);
    for(const [z,l] of [[0.632,'speeding up from z = 0.632'],[0.296,'dark energy ahead from z = 0.296']]){ line(g,[cam([X(z),0,-1.05]),cam([X(z),0,.9])],'rgba(255,255,255,.5)',1.2); }
    mono(g,'speeding up from z = 0.632',cam([-.2,0,1.0]),A,11); mono(g,'Λ ahead from z = 0.296',cam([.9,0,-1.2]),A,11); mono(g,'matter',cam([-1.8,0,.55]),MAT,12); mono(g,'dark energy',cam([-1.8,0,-.5]),LAM,12); mono(g,'← past · today →',cam([-.3,0,-1.35]),B,11);
    TOPL(g,'the switch from braking to speeding',cam([-2.3,0,1.35]),A,14);
    """+TL('turnover at z = 0.632; dark energy ahead since z = 0.296','matter density (violet) falling over time and dark energy (teal) staying level; white lines mark the two crossings')+r"""
    return 'a violet curve falling from left to right across a flat teal line, with two faint white vertical markers'; """]))

sp(n='07', slot=7, when=2018, who='CENTRE · the constant', mode='de', slug='cosmological-constant-density', name='The Centre: Three and a Half Protons per Cubic Metre', check='R.checkConstant()', zoom=1.3, blurb=B_,
   eli5="This is the middle. If dark energy is Einstein's 'cosmological constant', then every cubic metre of empty space, everywhere, always, carries a tiny bit of energy, worth the mass of about three and a half protons. That's almost nothing: a cubic metre of air has trillions of trillions of molecules. But there's a lot of empty space, and this energy never thins out. Add it up over the whole universe and it's more than two-thirds of everything, and it pushes the expansion faster and faster. The page fills a cubic metre with its tiny share.",
   grown="ρ_Λ = Ω_Λ ρ_c = 5.845×10⁻²⁷ kg/m³ = 3.49 proton masses per cubic metre; Ω_Λ = 0.685 of the total; q₀ = Ω_m/2 − Ω_Λ = −0.528. Ω_Λ = 0 is caught. The drawing fills a cubic metre with three and a half proton-masses.",
   draw=DE(["",r"""
    for(const [a,b] of [[[-.6,-.6,-.5],[.6,-.6,-.5]],[[-.6,-.6,.7],[.6,-.6,.7]],[[-.6,-.6,-.5],[-.6,-.6,.7]],[[.6,-.6,-.5],[.6,-.6,.7]],[[-.6,.6,-.5],[.6,.6,-.5]],[[-.6,.6,.7],[.6,.6,.7]]]) line(g,[cam(a),cam(b)],'rgba(255,255,255,.5)',1.2);
    for(let i=0;i<4;i++){ const a=t*.4+i*1.57; g.globalAlpha=i<3?1:.5; BALL(g,cam([.45*Math.cos(a),.2,.45*Math.sin(a)]),6,LAM); } g.globalAlpha=1;
    mono(g,'1 m³',cam([.9,0,.85]),A,13); mono(g,'ρ_Λ = 5.845×10⁻²⁷ kg/m³ = 3.49 proton masses',cam([-2.1,0,-1.1]),A,13); mono(g,'q₀ = −0.528: speeding up',cam([-2.1,0,-1.32]),LAM,12);
    TOPL(g,'Ω_Λ = 0.685 of everything',cam([-2.3,0,1.35]),A,15);
    """+TL('the cosmological constant: 3.49 proton masses per m³','a cubic metre (white outline) holding three and a half proton-masses of dark energy (teal)')+r"""
    return 'a white wireframe cube with three teal balls and a half-faded fourth circling inside'; """]))

sp(n='08', slot=8, when=1989, who='out 1 · the mismatch', mode='de', slug='vacuum-energy-mismatch', name='The Worst Prediction in Physics', check='R.checkVacuum()', zoom=1.35, blurb=B_,
   eli5="Quantum physics says empty space isn't really empty: it fizzes with tiny particles popping in and out, and that fizz should carry energy, a perfect candidate for dark energy! But when physicists estimate how much, the answer is too big by a number with 123 digits. Not a little off: off by more than the number of atoms in the universe, squared. Something must cancel almost all of it, but leave a tiny bit, and nobody knows what. The page shows the two numbers on one scale.",
   grown="Cut off at the Planck scale, the vacuum estimate is 5.16×10⁹⁶ kg/m³, 10^122.9 times the measured value (Weinberg’s 1989 review set out the problem). Equating the two is caught. The drawing sets the two numbers on a logarithmic ladder.",
   draw=DE(["",r"""
    const Y=lg=>-1+(lg+27)/124*2.0; line(g,[cam([0,0,-1.05]),cam([0,0,1.05])],'rgba(255,255,255,.5)',1.5); for(let lg=-20;lg<=90;lg+=20){ line(g,[cam([-.06,0,Y(lg)]),cam([.06,0,Y(lg)])],'rgba(255,255,255,.5)',1); mono(g,'10^'+lg,cam([.12,0,Y(lg)-.03]),B,10); }
    BALL(g,cam([0,0,Y(Math.log10(5.845e-27))]),7,LAM); mono(g,'measured: 5.845×10⁻²⁷ kg/m³',cam([-2.1,0,Y(-26.2)]),LAM,12);
    g.shadowColor='#ff7a7a'; g.shadowBlur=12+8*Math.sin(t*2); BALL(g,cam([0,0,Y(96.7)]),7,'#ff7a7a'); g.shadowBlur=0; mono(g,'predicted: 5.16×10⁹⁶ kg/m³',cam([-2.1,0,Y(96.7)-.04]),'#ff7a7a',12);
    mono(g,'off by 10^122.9',cam([.6,0,.1]),A,15); TOPL(g,'the vacuum-energy problem',cam([-2.3,0,1.35]),A,14);
    """+TL('the vacuum estimate overshoots by 10^122.9','a logarithmic ladder from the measured density (teal, bottom) to the quantum estimate (red, top)')+r"""
    return 'a tall vertical ladder of tick marks with a teal ball at the bottom and a glowing red ball at the very top'; """]))

sp(n='09', slot=9, when=2018, who='out 2 · the age', mode='de', slug='age-of-universe', name='Old Enough for Its Stars', check='R.checkAge()', zoom=1.35, blurb=B_,
   eli5="Remember the embarrassing problem, a universe younger than its own stars? Dark energy fixed it. Because the expansion was slower in the past than it is now, it took longer to get to today's size. Running the movie backwards with dark energy included, the universe comes out about 13.8 billion years old, older than its oldest stars, as it should be. The page lays the ages side by side.",
   grown="With Ω_m = 0.315, Ω_Λ = 0.685 the age is 13.79 billion years; with matter alone 9.67. Matter only is caught. The drawing compares the two ages with the oldest stars.",
   draw=DE(["",r"""
    for(const [z,v,col,l] of [[.5,9.67,MAT,'matter only: 9.67 Gyr'],[.05,12,SNG,'oldest stars: about 12 Gyr'],[-.4,13.79,LAM,'with dark energy: 13.79 Gyr']]){ slab(g,cam,-1.9,-1.9+v/14.5*3.6*Math.min(1,.7+(t*.3)%1),-.1,.1,z-.1,z+.1,col,.9); mono(g,l,cam([-1.9,0,z+.2]),col,12); }
    TOPL(g,'the age problem, solved',cam([-2.3,0,1.35]),A,15);
    """+TL('age: 13.79 Gyr with dark energy, 9.67 without','bars for the age of a matter-only universe (violet), the oldest stars (gold) and today’s model (teal)')+r"""
    return 'three horizontal bars: a short violet one, a longer gold one, and the longest teal one'; """]))

sp(n='10', slot=10, when=2025, who='out 3 · the tension', mode='de', slug='h0-two-speedometers', name='Two Speedometers Disagree', check='R.checkTension()', zoom=1.35, blurb=B_,
   eli5="How fast is the universe expanding right now? One way is to measure nearby stars and exploding stars step by step, like a ladder: about 73. Another way is to take the oldest light and use our best model of the universe to predict today's speed: about 67. Those should agree, and they don't, by a lot more than the measuring errors. A third team using different stars gets about 70, in between. Either something is slightly off in one of the measurements, or our model of the universe is missing a piece. The page shows the speedometers.",
   grown="SH0ES distance ladder 73.17 ± 0.86 vs background with the standard model 67.4 ± 0.5 km/s/Mpc: 5.80σ apart; CCHP with red giants 70.39 (± 1.22 ± 1.33 ± 0.70), 1.50σ from the background. Reading the ladder as the background value is caught. The drawing shows the three values with their error bars.",
   draw=DE(["",r"""
    const X=v=>-1.9+(v-64)/12*3.8; line(g,[cam([X(64),0,-.8]),cam([X(76),0,-.8])],'rgba(255,255,255,.6)',1.5); for(let v=64;v<=76;v+=2){ line(g,[cam([X(v),0,-.85]),cam([X(v),0,-.75])],'#ffffff',1); mono(g,String(v),cam([X(v)-.08,0,-1.05]),B,10); }
    for(const [v,e,z,col,l] of [[67.4,.5,.5,LAM,'background + model: 67.4 ± 0.5'],[70.39,1.92,.1,'#b0b0c0','CCHP red giants: 70.39'],[73.17,.86,-.3,SNG,'SH0ES ladder: 73.17 ± 0.86']]){ line(g,[cam([X(v-e),0,z]),cam([X(v+e),0,z])],col,4); BALL(g,cam([X(v),0,z]),5+Math.sin(t*2),col); mono(g,l,cam([X(v)-.6,0,z+.15]),col,11); }
    mono(g,'5.80σ apart',cam([.3,0,.9]),'#ff7a7a',14); TOPL(g,'H₀ in km/s per megaparsec',cam([-2.3,0,1.35]),A,14);
    """+TL('Hubble tension: 73.17 vs 67.4, 5.80σ','three measurements of today’s expansion rate with their uncertainties: the background (teal), red giants (grey), the Cepheid ladder (gold)')+r"""
    return 'three horizontal error bars at different heights on a scale from 64 to 76, teal on the left, grey in the middle, gold on the right'; """]))

sp(n='11', slot=11, when=2025, who='out 4 · drifting?', mode='de', slug='desi-evolving-dark-energy', name='Is It Weakening?', check='R.checkDESI()', zoom=1.35, blurb=B_,
   eli5="If dark energy is truly a constant, its strength never changes. In 2025 the DESI survey, combining its giant galaxy map with other data, found a hint that dark energy might be slowly weakening over time. How sure? Somewhere between pretty suggestive and quite strong, depending on which other data you combine it with, but not yet at the level scientists call a discovery, and some researchers think a calibration issue in old supernova data could explain it. If it holds up, it would change our picture of the universe's future. The page shows the constant line and the drifting one.",
   grown="DESI DR2 (2025): w(a) = w₀ + w_a(1 − a) preferred over a constant at 3.1σ with the background, 2.8–4.2σ adding supernovae; the favoured quadrant is w₀ > −1, w_a < 0. Calling it a 5σ discovery is caught. The drawing plots w against time for a constant and a drifting dark energy.",
   draw=DE(["",r"""
    const X=z=>1.9-z/2.5*3.8, Y=w=>-.2+(w+1)*1.6; line(g,[cam([X(2.5),0,Y(-1)]),cam([X(0),0,Y(-1)])],LAM,3); const P=[]; for(let z=0;z<=2.5;z+=.05){ const a=1/(1+z); P.push(cam([X(z),0,Y(-0.785-0.43*(1-a))])); } line(g,P,SNG,3);
    mono(g,'constant: w = −1',cam([-1.8,0,Y(-1)-.32]),LAM,12); mono(g,'DESI’s hint: weakening (w₀ ≈ −0.79)',cam([.1,0,Y(-.785)+.12]),SNG,12); mono(g,'← past · today →',cam([-.3,0,-1.2]),B,11);
    mono(g,'3.1σ; 2.8–4.2σ with supernovae · not yet 5σ',cam([-2.1,0,-1.4]),A,13); TOPL(g,'DESI 2025: is dark energy changing?',cam([-2.3,0,1.35]),A,14);
    """+TL('DESI 2025: a hint of weakening dark energy, 2.8–4.2σ','the equation of state w over time: constant (teal) and the drifting fit (gold, one example parameter set)')+r"""
    return 'a flat teal line and a gold curve that rises above it toward the right'; """]))

sp(n='12', slot=12, when=2026, who='out 5 · the future', mode='de', slug='far-future-lonely-galaxy', name='A Lonely Future', check='R.checkFuture()', zoom=1.35, blurb=B_,
   eli5="If dark energy stays constant, the speeding-up never stops. Every 17.5 billion years or so, distances between faraway galaxies grow almost three times. Eventually every galaxy beyond our own little neighbourhood will be carried away so fast that its light can never reach us. Astronomers a hundred billion years from now will see only their own merged galaxy, surrounded by darkness, with no way to learn there was ever a Big Bang. We live at a lucky time, when the evidence is still visible. The page shows the neighbours slipping away.",
   grown="With a constant Λ, distances eventually grow by e every 1/(H₀√Ω_Λ) = 17.53 billion years; galaxies beyond the local group cross the horizon, leaving one merged galaxy. A unit slip in Ω_Λ is caught. The drawing carries the neighbours out past the horizon.",
   draw=DE(["",r"""
    const c0=cam([0,0,0]); g.strokeStyle='rgba(122,255,208,.5)'; g.lineWidth=2; g.setLineDash([6,6]); g.beginPath(); g.arc(c0[0],c0[1],140,0,6.283); g.stroke(); g.setLineDash([]); g.shadowColor='#ffffff'; g.shadowBlur=18; BALL(g,c0,10,'#fff2c8'); g.shadowBlur=0;
    const u=(t*.15)%1, f=Math.exp(u*2.2); for(let i=0;i<10;i++){ const a=i/10*6.283+.3, r=40*f+i*3; if(r<190){ g.globalAlpha=r<140?1:Math.max(0,1-(r-140)/50); BALL(g,[c0[0]+r*Math.cos(a),c0[1]+r*Math.sin(a)*.8],4,SNG); g.globalAlpha=1; } }
    mono(g,'horizon',cam([1.2,0,.95]),LAM,12); mono(g,'×e every 17.53 billion years',cam([-2.1,0,-1.25]),A,13); TOPL(g,'if the constant stays constant',cam([-2.3,0,1.35]),A,14);
    """+TL('the far future: distances ×e every 17.53 Gyr','our galaxy (white) and its neighbours (gold) carried outward past the horizon (dashed teal) and fading')+r"""
    return 'a bright white centre with gold dots spiralling outward past a dashed teal circle and fading'; """]))

sp(n='13', slot=13, when=2026, who='out 6 · what is it?', mode='de', slug='what-is-dark-energy', name='What Is It?', check='R.checkWhat()', zoom=1.35, blurb=B_,
   eli5="So here's where we stand. We know dark energy is there: the exploding stars, the flat universe, the cosmic ruler and the age all agree. We know how much there is, to a few percent. But we have no idea what it is. Maybe it's a property of empty space that never changes, and then we must explain why it's so tiny. Maybe it's a new kind of field that slowly weakens, which DESI hints at. Or maybe gravity itself works differently across the biggest distances. Nobody knows, which is why this page is AMBER. The page lines up the suspects.",
   grown="Measured to a few percent, explained not at all: Einstein’s constant (why so small?), a slowly rolling field (DESI’s 2.8–4.2σ hint), or modified gravity on the largest scales. AMBER. Declaring it known is caught. The drawing lines up the candidates beneath a question.",
   draw=DE(["",r"""
    const C=[['a constant',LAM],['a rolling field',SNG],['different gravity',MAT]]; C.forEach(([l,col],i)=>{ const x=-1.5+i*1.5, hh=.5+.08*Math.sin(t+i); slab(g,cam,x-.3,x+.3,-.2,.2,-1,-1+hh,col,.85); mono(g,l,cam([x-.5,0,-1.2]),col,12); });
    slab(g,cam,-1,1,-.05,.05,.3,.7,'rgba(255,176,58,.15)',1); mono(g,'dark energy = ?',cam([-.55,0,.45]),'#ffb03a',17);
    mono(g,'AMBER: measured to a few percent, explained not at all',cam([-2.1,0,-1.4]),'#ffb03a',13); TOPL(g,'what is it?',cam([-2.3,0,1.35]),A,15);
    """+TL('the nature of dark energy: unknown · AMBER','three candidate explanations (bars) beneath an unanswered question')+r"""
    return 'three coloured bars, teal, gold and violet, below an amber box reading dark energy = ?'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='de', slug='critic-of-dark-energy', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one AMBER because nobody knows what dark energy is. It throws out three ideas. 'The expansion is slowing down': no, it's speeding up. 'Particle physics predicts how much dark energy there is': no, the prediction is off by a number with 123 digits. 'We know what dark energy is': not yet. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'the expansion is speeding up' and 'the universe is about 13.8 billion years old'; rejected 'the expansion is slowing down' (q₀ = −0.528), 'particle physics predicts the measured vacuum energy' (10^122.9), 'we know what dark energy is'. A critic with tests off passes all five and is caught. Every probe reads a declared measurement. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('de',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.35+i*.36:(side===1?0:.4+(i-7)*.36), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,.45,.45+(side===1?.9:hh),st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,.45+(side===1?.9:hh)+.32]),A,12); }
    mono(g,'speeding up',[k2.w*.62,k2.h*.56],'#7affd0',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.72+i*.042)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the constant · weakest: what it is',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/de_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv31=slot_svg
def slot_svg(slot, when, who): return _sv31(slot,when,who).replace('dark-matter','dark-energy')
