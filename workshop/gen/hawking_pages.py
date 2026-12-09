exec(open('/home/claude/mayhem/horizon_pages.py',encoding='utf-8').read())
S = []
GLOW=r"""const GLOW=(g,cam,x,y,z,r,t,n,col)=>{ for(let i=0;i<n;i++){ const a=i*2.399+t*.7, b=Math.acos(1-2*((i*.618)%1)), u=((t*.25+i*.037)%1), rr=r*(1.1+u*2.6); dot(g,cam([x+rr*Math.sin(b)*Math.cos(a),y+rr*Math.sin(b)*Math.sin(a),z+rr*Math.cos(b)]),2.2,col||'#ffd06a'); } };"""
def DG(mode, body, **kw):
    b0, b1 = body
    return D(mode, [b0, HOLE + GLOW + b1], **kw)

sp(n='01', slot=1, when=1974, who='in 1 · the temperature', mode='blackbody', slug='hawking-temperature', name='A Black Hole Has a Temperature', check='R.checkTemp()', zoom=1.35,
   blurb="A black hole glows like a hot body at T = ħc³/(8πGMk) (Hawking, 1974): a solar mass sits at 6.169×10⁻⁸ K, sixty billionths of a degree above absolute zero, 44 million times colder than the sky's leftover Big Bang glow.",
   eli5="Everything warm glows a little: a stove, your hand, the Sun. In 1974 Stephen Hawking found that black holes glow too, even though nothing is supposed to get out! The glow comes from the edge, not from inside. But for a black hole as heavy as the Sun, the glow is unbelievably cold, only a tiny scrap of a degree above the coldest anything can be. Even outer space is millions of times warmer. The page puts a black hole on a thermometer next to empty space.",
   grown="T_H = ħc³/(8πGMk_B) = 6.169×10⁻⁸ K × (M_☉/M). The sky (CMB) is 2.7255 K, so T_CMB/T_H(M_☉) = 4.4×10⁷. Stephen Hawking, Nature 1974, 'Black hole explosions?'. Using 4π for 8π doubles it and is caught. The drawing shows a hole shedding a thin stream of glow dots, beside two thermometers on a log scale: the hole near the bottom, the sky far above.",
   draw=DG('blackbody',["",r"""
    HOLE(g,cam,-.9,0,0,.35,t); GLOW(g,cam,-.9,0,0,.35,t,60,'#ffb03a');
    const Y=lT=>-1+(lT+9)/10*2.2; slab(g,cam,1.0,1.2,-.1,.1,-1,Y(Math.log10(6.169e-8)),'#ff8a2a',.95); slab(g,cam,1.6,1.8,-.1,.1,-1,Y(Math.log10(2.7255)),'#7ad8ff',.95);
    mono(g,'hole: 6.2e-8 K',cam([.75,0,Y(-7.2)+.2]),A,13); mono(g,'the sky: 2.73 K',cam([1.4,0,Y(.44)+.15]),A,13); mono(g,'log scale, 1 nK at the floor',cam([.8,0,-1.25]),B,11);
    """+TL('T = ħc³/(8πGMk): 6.2×10⁻⁸ K for a solar mass','a black hole glows, coldly · the sky around it is 44 million times warmer')+r"""
    return 'a black hole giving off a faint stream of orange glow, beside two thermometers: the hole near absolute zero, the sky far warmer'; """]))

sp(n='02', slot=2, when=1973, who='in 2 · surface gravity', mode='eventhorizon', slug='surface-gravity', name='The Pull at the Edge', check='R.checkKappa()', zoom=1.35,
   blurb="The pull at the horizon as seen from far away, the surface gravity κ = c⁴/(4GM), is 1.521×10¹³ m/s² for a solar mass, 1.55 trillion g; it falls as 1/M, so the biggest holes have the gentlest edges.",
   eli5="How hard does a black hole pull at its very edge? It depends on who's measuring, so physicists pick the answer seen by someone far away, called surface gravity. For a black hole as heavy as the Sun, it is more than a trillion times Earth's gravity. But here's the twist: the bigger the black hole, the gentler the pull at its edge! A giant one pulls softly there. The page draws holes of different sizes with arrows at their edges, smaller arrows on bigger holes.",
   grown="κ = c⁴/(4GM) (Schwarzschild; the redshifted acceleration needed to hover at the horizon, as measured at infinity): 1.521×10¹³ m/s² at M_☉, ∝ 1/M. Bardeen, Carter and Hawking made κ the 'temperature' of their four laws of black-hole mechanics (1973). With 2GM for 4GM it doubles and is caught. The drawing sets three holes of rising mass with inward arrows at the horizon, each shorter by the mass ratio.",
   draw=DG('eventhorizon',["",r"""
    [[-1.8,.2,1],[0,.4,2],[1.9,.7,3.5]].forEach(([x,r,m],j)=>{ HOLE(g,cam,x,0,0,r,t+j); for(let i=0;i<8;i++){ const a=i*.785+t*.2, L=.5/m; const p0=[x+(r*1.7+L)*Math.cos(a),0,(r*1.7+L)*Math.sin(a)], p1=[x+r*1.7*Math.cos(a),0,r*1.7*Math.sin(a)]; line(g,[cam(p0),cam(p1)],'#7aff9a',3); dot(g,cam(p1),3,'#7aff9a'); } mono(g,['1 sun: 1.5e13 m/s²','2 suns: half','3.5 suns: less again'][j],cam([x-.5,0,-1.2]),A,12); });
    """+TL('κ = c⁴/(4GM): 1.5×10¹³ m/s² for a solar mass','arrows: the pull at the horizon seen from far away · bigger holes, gentler edges')+r"""
    return 'three black holes of rising mass with green arrows at their edges, the arrows shrinking as the holes grow'; """]))

sp(n='03', slot=3, when=1976, who='in 3 · the Unruh link', mode='quanta', slug='unruh-warmth', name='Acceleration Makes Empty Space Warm', check='R.checkUnruh()', zoom=1.35,
   blurb="Anything accelerating at a sees empty space as warm, T = ħa/(2πck) (Unruh, 1976): standing on Earth that is 3.977×10⁻²⁰ K. Put a = κ, the surface gravity of page 2, and you get exactly the Hawking temperature (ratio 1.000000000000): the glow is what the horizon's acceleration does to the vacuum.",
   eli5="Here's something wild: if you speed up very hard through empty space, the emptiness feels warm to you! Standing still on Earth, the warmth is far too tiny to notice. Now, to stay put just outside a black hole you'd have to push upward incredibly hard, and if you plug that push into the same formula, you get exactly the black hole's temperature. So a black hole's glow and the warmth of speeding up are the same thing in two costumes. The page shows a speeding rocket and a black hole, both with the same glow.",
   grown="T_U = ħa/(2πck_B) (Fulling 1973, Davies 1975, Unruh 1976): 3.977×10⁻²⁰ K at a = g. With a = κ = c⁴/(4GM): T_U = ħc³/(8πGMk) = T_H exactly (checked to 12 digits). Using π for 2π doubles it and is caught. The drawing runs a rocket on an accelerating path through a field of virtual pairs, glowing warm, opposite a hole glowing at the same colour; both thermometers read the same.",
   draw=DG('quanta',["",r"""
    const u=(this.f%300)/300, xr=-2.4+3.2*u*u; for(let i=0;i<40;i++){ const p=[-2.4+(i%10)*.36,((i*37)%9-4)*.08,-.6+Math.floor(i/10)*.35]; dot(g,cam(p),2,Math.abs(p[0]-xr)<.6?'#ffd06a':'#6a5acd'); }
    BALL(g,cam([xr,0,-.1]),10,'#ff7aa8'); line(g,[cam([xr-.6,0,-.1]),cam([xr-.15,0,-.1])],'#ffb03a',4); mono(g,'accelerating rocket: T = ħa/2πck',cam([-2.4,0,.75]),A,13);
    HOLE(g,cam,1.6,0,0,.35,t); GLOW(g,cam,1.6,0,0,.35,t,40,'#ffd06a'); mono(g,'hole: a = κ gives the same T',cam([.9,0,.95]),A,13);
    """+TL('Unruh at a = κ equals Hawking, to 12 digits','dots light up gold near the accelerating rocket · the horizon is acceleration held still')+r"""
    return 'a rocket speeding up through a field of violet dots that turn gold around it, opposite a black hole glowing the same gold'; """]))

sp(n='04', slot=4, when=1976, who='in 4 · negative heat', mode='blackbody', slug='negative-heat', name='The Hotter It Gets, the Faster It Goes', check='R.checkHeat()', zoom=1.35,
   blurb="E = Mc² and T ∝ 1/M give a heat capacity C = dE/dT = −8πGkM²/(ħc) = −2.90×10⁵⁴ J/K for a solar mass: negative, so losing energy makes it hotter (lose 0.1% of the mass, gain 6.17×10⁻¹¹ K), and it runs away; no ordinary object does this.",
   eli5="When a cup of tea gives away heat, it cools down. Black holes do the opposite! When a black hole gives away energy by glowing, it gets lighter, and lighter black holes are hotter. Hotter means it glows faster, which makes it lighter, which makes it hotter... a runaway. That's why a black hole's life ends in a bright pop instead of slowly fading. The page shows a hole shrinking while its temperature climbs faster and faster.",
   grown="C = d(Mc²)/dT_H = −c²M²/(ħc³/8πGk) = −8πGk_BM²/(ħc) = −2.90×10⁵⁴ J/K at M_☉. Negative heat capacity: a hole in a larger bath is unstable (Hawking 1976). Flipping the sign makes it positive and is caught. The drawing plots temperature against time as the hole shrinks, curving up into a spike, with a cooling teacup's curve for contrast.",
   draw=DG('blackbody',["",r"""
    const P=[],Q=[]; for(let s=0;s<=.995;s+=.005){ P.push(cam([-2.2+s*4.2,0,-.9+Math.min(2.4,.12/Math.cbrt(1-s))])); Q.push(cam([-2.2+s*4.2,0,-.9+.9*Math.exp(-3*s)])); } line(g,P,'#ff8a2a',4); line(g,Q,'#7ad8ff',3,.8);
    const u=(this.f%400)/400; HOLE(g,cam,-2.2+u*4.2,.6,-.9+Math.min(2.4,.12/Math.cbrt(1-u*.995)),.15*Math.cbrt(1-u),t*(1+u*5)); mono(g,'black hole: hotter as it shrinks',cam([.6,0,1.5]),A,13); mono(g,'teacup: cooler as it gives heat',cam([-2.2,0,.2]),B,12);
    """+TL('C = −8πGkM²/(ħc): negative heat capacity','orange: a hole heats as it loses energy, a runaway · blue: an ordinary cooling cup')+r"""
    return 'an orange temperature curve shooting upward as a black hole shrinks, beside a blue curve of a teacup cooling down'; """]))

sp(n='05', slot=5, when=1965, who='in 5 · the balance mass', mode='eventhorizon', slug='cmb-balance', name='Every Real Black Hole Is Still Growing', check='R.checkBalance()', zoom=1.35,
   blurb="A hole at the temperature of today's sky, 2.7255 K, weighs 4.502×10²² kg, 0.61 Moons: anything heavier is colder than its surroundings and still grows by drinking the Big Bang glow; every black hole ever seen is far heavier, so none is shrinking today.",
   eli5="The whole sky glows very faintly with heat left over from the Big Bang, about 3 degrees above absolute zero. A black hole glows too, but a big one glows colder than the sky. So it soaks up more heat from the sky than it gives off, and grows! Only a black hole lighter than about half the Moon would be warmer than the sky and shrink. Every black hole we have found is far heavier, so every one of them is still growing. The page balances a black hole against the sky's glow on a scale.",
   grown="T_H(M) = T_CMB at M = ħc³/(8πGk·2.7255 K) = 4.502×10²² kg = 0.61 M_Moon (CMB: Penzias and Wilson, 1965). Heavier holes absorb more than they emit; as the universe cools the balance mass rises. Using 27.255 K gives a tenth the mass and is caught. The drawing sets a hole on a balance: blue sky photons streaming in, orange Hawking photons out, with the Moon at 0.61 for scale.",
   draw=DG('eventhorizon',["",r"""
    HOLE(g,cam,0,0,0,.35,t); for(let i=0;i<50;i++){ const a=i*2.399, b=Math.acos(1-2*((i*.618)%1)), u=1-((t*.3+i*.05)%1), rr=.5+u*2; dot(g,cam([rr*Math.sin(b)*Math.cos(a),rr*Math.sin(b)*Math.sin(a),rr*Math.cos(b)]),2.5,'#7ad8ff'); } GLOW(g,cam,0,0,0,.35,t,10,'#ff8a2a');
    BALL(g,cam([2.0,0,.8]),22,'#d8d8e8'); mono(g,'0.61 Moon: the balance mass',cam([1.4,0,1.2]),A,13); mono(g,'blue in (the sky, 2.73 K) beats orange out',cam([-2.4,0,-1.2]),B,13);
    """+TL('balance at 4.5×10²² kg: every known hole is heavier, so every known hole grows','blue: Big Bang glow falling in · orange: the far fainter Hawking glow leaving')+r"""
    return 'a black hole with many blue sky photons streaming in and only a few orange ones leaving, the Moon beside it for scale'; """]))

sp(n='06', slot=6, when=1974, who='in 6 · a hole as hot as the Sun', mode='blackbody', slug='sun-hot-hole', name='White-Hot and Almost Dark', check='R.checkSunHot()', zoom=1.35,
   blurb="A hole as hot as the Sun's surface (5772 K) would weigh 2.126×10¹⁹ kg, an asteroid, be 31.6 nm across, and glow with 0.79 microwatts: white-hot and almost perfectly dark, because a surface that small gives off almost nothing.",
   eli5="Imagine a black hole as hot as the surface of the Sun! It would have to be about as heavy as a big asteroid, squashed smaller than a virus. You'd think something that hot would blaze like a star. But it's so tiny that its glow is weaker than a single small LED: less than a millionth of a watt. White-hot, and almost completely dark. The page shows a huge asteroid shape with a tiny white-hot speck in the middle, and how little light comes out.",
   grown="M = ħc³/(8πGk·5772 K) = 2.126×10¹⁹ kg (a large asteroid); r_s = 31.6 nm; P = ħc⁶/(15360πG²M²) = 7.9×10⁻⁷ W. Temperature sets colour; area sets brightness, and the area here is 10⁻¹⁴ m². Using the surface in °C (5499) moves the mass and power and is caught. The drawing shows a wire-frame asteroid of the same mass with the speck at its centre and a power bar against a 1-watt mark.",
   draw=DG('blackbody',["",r"""
    for(let i=0;i<12;i++){ const P=[]; for(let a=0;a<=6.3;a+=.2){ const rr=1.3+.15*Math.sin(a*3+i); P.push(cam([rr*Math.cos(a)*Math.cos(i*.26),rr*Math.sin(a),rr*Math.cos(a)*Math.sin(i*.26)*.8])); } line(g,P,'rgba(200,170,140,.35)',1); }
    g.shadowColor='#ffffff'; g.shadowBlur=24; BALL(g,cam([0,0,0]),4,'#ffffff'); g.shadowBlur=0; GLOW(g,cam,0,0,0,.05,t,8,'#ffffff');
    slab(g,cam,2.0,2.2,-.1,.1,-1,-1+.03,'#ffd06a',.95); line(g,[cam([1.9,0,1.0]),cam([2.3,0,1.0])],'#ffffff',2); mono(g,'1 W',cam([2.35,0,1.0]),A,12); mono(g,'this hole: 0.79 µW',cam([1.6,0,-1.25]),A,12); mono(g,'asteroid of the same mass, for scale',cam([-2.4,0,1.4]),B,12);
    """+TL('5772 K, 2.1×10¹⁹ kg, 31.6 nm, 0.79 µW','a white-hot speck smaller than a virus inside an asteroid-sized outline · hot is not bright')+r"""
    return 'a wire-frame asteroid with a single white-hot speck at its centre, and a power bar that barely leaves the floor'; """]))

sp(n='07', slot=7, when=1974, who='CENTRE · T·M', mode='quanta', slug='t-times-m', name='The Centre: The Formula With All Four Constants', check='R.checkCentre()', zoom=1.3,
   blurb="Multiply any black hole's temperature by its mass and you get the same number, T·M = ħc³/(8πGk) = 1.2269×10²³ K·kg (checked from 1 tonne to 10⁴⁰ kg). It is the one formula that needs all four constants at once, ħ quantum, c relativity, G gravity, k heat; in Planck units it is exactly 1/(8π).",
   eli5="This is the middle. Physics has four big secret numbers: one for the tiny quantum world, one for the speed of light, one for gravity, and one for heat. Most rules use one or two of them. Hawking's glow is the only famous rule that needs all four at once! And it says something simple: a black hole's temperature times its weight is always the same number, whether the black hole is tiny or giant. Twice as heavy, half as hot. The page draws that rule as one smooth curve, with the four numbers orbiting it.",
   grown="T_H·M = ħc³/(8πGk_B) = 1.2269×10²³ K·kg, identical for M = 10³, 10¹⁵, M_☉, 10⁴⁰ kg (to 10⁻¹²). In Planck units (ħ = c = G = k = 1) the product is exactly 1/(8π). Doubling G halves it and is caught. The drawing plots T against M on log–log axes in 3D, a straight line of slope −1, with holes from a mountain to a galaxy core on it and ħ, c, G, k circling.",
   draw=DG('quanta',["const CS=[['ħ quantum','#7ad8ff'],['c light','#ffd06a'],['G gravity','#ff7aa8'],['k heat','#ff9a3a']];",r"""
    const X=lm=>-2.4+(lm-10)/30*4.8, Y=lT=>-1.2+(lT+17)/30*2.4; const P=[]; for(let lm=10;lm<=40;lm+=.5) P.push(cam([X(lm),0,Y(23.0888-lm)])); line(g,P,'#c89aff',5);
    [[11.24,'a mountain'],[22.65,'balance mass'],[30.3,'the Sun'],[36.9,'Sgr A*']].forEach(([lm,l])=>{ const p=[X(lm),0,Y(23.0888-lm)]; HOLE(g,cam,p[0],p[1],p[2],.04+(lm-10)/30*.12,t); mono(g,l,cam([p[0]+.15,0,p[2]+.2]),A,12); });
    CS.forEach(([l,col],i)=>{ const a=t*.7+i*1.571, p=[1.2*Math.cos(a),1.2*Math.sin(a),.9+.2*Math.sin(a)]; g.shadowColor=col; g.shadowBlur=14; BALL(g,cam(p),9,col); g.shadowBlur=0; mono(g,l,cam([p[0]+.1,p[1],p[2]+.12]),A,14); });
    """+TL('T·M = ħc³/(8πGk) = 1.2269×10²³ K·kg, for every mass','one straight line on log axes · the only famous formula that needs all four constants')+r"""
    return 'a straight violet line of temperature against mass on log axes with black holes from a mountain to a galaxy core along it, and the four constants of nature in orbit above'; """]))

sp(n='08', slot=8, when=1976, who='out 1 · photon count', mode='quanta', slug='photon-count', name='How Many Pieces of Light', check='R.checkPhotons()', zoom=1.35,
   blurb="Each photon carries on average 2.70 kT, so a hole that glows all its mass away sends about N = S/(2.70 k) photons: 10^76.59 for a solar mass, the same order as its entropy, one photon for every 2.7 units (AMBER: photons only, ideal black body).",
   eli5="A black hole glows its whole self away one tiny piece of light at a time. How many pieces? For a black hole as heavy as the Sun, a number with 76 zeros after it. And that number is almost exactly its secret count from the Horizon pages, its entropy, divided by 2.7. As if each piece of light carried away a bit of the hole's secret. The page counts pieces of light leaving a hole.",
   grown="Mean photon energy for a black body ⟨E⟩ = 2.701 kT. With T = A/M, N = ∫c²dM/(2.701kA/M) = 4πGM²/(2.701ħc) = (S/k)/2.701: 3.89×10⁷⁶ at M_☉. Photon-only, ideal black body, no greybody factors (AMBER). Mean energy 1 kT gives S itself (10^77.02) and is caught. The drawing streams photons from a hole into a counter of powers of ten.",
   draw=DG('quanta',["",r"""
    HOLE(g,cam,-1.2,0,0,.4,t); GLOW(g,cam,-1.2,0,0,.4,t,90,'#ffd06a'); const n=Math.min(76.59,(this.f%600)/600*80);
    mono(g,'photons out: 10^'+n.toFixed(2),cam([.4,0,.6]),A,20); mono(g,'entropy S/k: 10^77.02',cam([.4,0,.2]),B,15); mono(g,'ratio: 2.70',cam([.4,0,-.2]),B,15);
    """+TL('N ≈ S/2.70 = 10^76.59 photons for a solar mass','one photon for every 2.7 units of entropy · AMBER: ideal black body, photons only')+r"""
    return 'a black hole scattering gold photons in every direction beside a counter climbing to ten to the 76.59'; """]))

sp(n='09', slot=9, when=1993, who='out 2 · the Page time', mode='eventhorizon', slug='page-time', name='Halfway Through the Secret', check='R.checkPage()', zoom=1.35,
   blurb="Entropy ∝ M², so half of it has left when M has fallen to M₀/√2; lifetime ∝ M³, so that happens 64.64% of the way through the life (Page, 1993): if the glow carries the information out, it must start doing so by here (AMBER: the arithmetic is exact, the information question is open).",
   eli5="Big puzzle: when a black hole glows away, does everything that fell in come back out, scrambled in the glow, or is it lost for ever? Physicists still argue. But we can work out when the answer has to start showing: once the black hole has lost half its secret count, about two-thirds of the way through its life. After that point, if the glow is carrying the story out, the story must be coming. The page draws the curve that rises and then has to turn down.",
   grown="S_BH ∝ M², t_ev ∝ M³ → S_BH = S₀/2 when M = M₀/√2, at t/t_life = 1 − 2^(−3/2) = 0.6464. The radiation's entropy rises until then and, if information escapes (unitarity), must fall after: the Page curve (Don Page, 1993). Lifetime ∝ M² puts it at 0.5 and is caught. The drawing plots the hole's entropy falling and the radiation's entropy rising, crossing at 0.646, with the Page curve following the lower of the two.",
   draw=DG('eventhorizon',["",r"""
    const X=s=>-2.3+s*4.6, Y=v=>-1+v*2; const Pb=[],Pr=[],Pp=[]; for(let s=0;s<=1;s+=.01){ const b=Math.pow(1-s,2/3), r=1-b; Pb.push(cam([X(s),0,Y(b)])); Pr.push(cam([X(s),0,Y(r)])); Pp.push(cam([X(s),.05,Y(Math.min(b,r))])); }
    line(g,Pb,'#c89aff',3); line(g,Pr,'#ff8a2a',3,.6); line(g,Pp,'#ffd06a',6); const xc=X(.6464); line(g,[cam([xc,0,-1]),cam([xc,0,1])],'#ffffff',1,.6); mono(g,'0.646 of the life',cam([xc-.2,0,1.15]),A,14);
    const u=(this.f%400)/400; HOLE(g,cam,X(u),.8,Y(Math.pow(1-u,2/3))*.4+.6,.25*Math.cbrt(1-u),t); mono(g,'violet: the hole · orange: the glow · gold: the Page curve',cam([-2.3,0,-1.3]),B,12);
    """+TL('Page time: 1 − 2^(−3/2) = 64.6% of the life','gold: the information curve if the glow carries it out · AMBER: whether it does is unresolved')+r"""
    return 'a violet curve falling and an orange curve rising, crossing at two-thirds of the way, with a gold curve that rises and then turns down at the crossing'; """]))

sp(n='10', slot=10, when=1990, who='out 3 · the trans-Planckian puzzle', mode='quanta', slug='trans-planckian', name='Where the Glow Seems to Come From', check='R.checkTrans()', zoom=1.35,
   blurb="A photon leaving the horizon is stretched by e every 4GM/c³ = 19.7 µs (for a solar mass). Traced backwards, a wave the size of the hole came from a wave smaller than a Planck length once 1.74 ms had passed (ln(r_s/l_P) = 88.1 stretchings): almost all of the glow seems to start below the Planck length (AMBER: an open puzzle, not a contradiction).",
   eli5="Light climbing away from a black hole gets stretched, like a spring being pulled. The stretching is so fast that if you run the movie backwards, today's gentle glow came from waves squeezed smaller than the smallest length physics can talk about, after only a couple of thousandths of a second. So where does the glow really start? Nobody is sure. It's one of the deepest puzzles about Hawking radiation. The page runs a wave backwards, squeezing it toward the edge.",
   grown="Outgoing modes near the horizon redshift as e^(t/τ), τ = 4GM/c³ = 19.7 µs at M_☉. A mode of wavelength r_s at infinity traces back to wavelength < l_P after τ·ln(r_s/l_P) = 88.1τ = 1.74 ms. The trans-Planckian problem (Jacobson 1991; Unruh's sonic test 1995 suggested the result survives). log₁₀ instead of ln gives 0.75 ms and is caught. The drawing draws one wave whose wavelength halves and halves toward the horizon.",
   draw=DG('quanta',["",r"""
    HOLE(g,cam,-2.2,0,0,.3,t); const P=[]; for(let x=0;x<=4.2;x+=.004){ const lam=.02*Math.exp(x*1.1), ph=(x/lam)*6.2832*.1+t*6; P.push(cam([-1.85+x,0,.3*Math.sin(ph)*Math.min(1,x*2)])); } line(g,P,'#7ad8ff',2.5);
    mono(g,'today: as long as the hole',cam([1.0,0,.6]),A,13); mono(g,'traced back 1.74 ms: shorter than a Planck length',cam([-2.3,0,-.7]),'#ffb03a',13); mono(g,'×e every 19.7 µs',cam([-.2,0,-1.1]),B,12);
    """+TL('88 stretchings, 1.74 ms: back below the Planck length','a wave climbing from the horizon, stretching as it goes · AMBER: an open puzzle')+r"""
    return 'a cyan wave pressed tight against a black hole and stretching out exponentially as it climbs away'; """]))

sp(n='11', slot=11, when=1974, who='out 4 · the last second', mode='blackbody', slug='last-second', name='The Last Second', check='R.checkLast()', zoom=1.35,
   blurb="With one second left, a hole weighs 228 tonnes and turns it all into light in that second: 2.05×10²² J, about 4.9 million megatons (AMBER: photons only; all particle kinds make the last second smaller and stranger).",
   eli5="Because a black hole gets hotter and hotter as it shrinks, its very end is a bang. With one second left to live, it still weighs about as much as a couple of big airplanes, and in that last second all of it turns into light and energy: millions of times more than the biggest bomb ever made. Hawking called his first paper 'Black hole explosions?' for exactly this. The page counts down the last second.",
   grown="t_ev = 5120πG²M³/(ħc⁴) = 1 s ↔ M = 2.28×10⁵ kg; E = Mc² = 2.05×10²² J = 4.9×10⁶ Mt TNT. Photon-only (AMBER); with all Standard-Model species the mass at 1 s is smaller and the spectrum harder; beyond ~100 GeV the physics is unknown. A factor 512 gives 4.9×10⁵ kg and is caught. The drawing counts down from 1.000 s with the hole shrinking and brightening, ending in a flash.",
   draw=DG('blackbody',["const r=R.lcg(11); let F_=[];",r"""
    const u=(this.f%400)/400, left=Math.max(0,1-u*1.15), m=Math.cbrt(left); if(left>0){ HOLE(g,cam,0,0,0,.4*m+.02,t*(1+(1-m)*8)); GLOW(g,cam,0,0,0,.4*m+.02,t*3,Math.floor(20+(1-m)*120),(1-m)>.7?'#ffffff':'#ffd06a'); F_=[]; } else { if(F_.length<150) for(let i=0;i<15;i++){ const a=r()*6.28,b=r()*3.14; F_.push([Math.sin(b)*Math.cos(a),Math.sin(b)*Math.sin(a),Math.cos(b),0]); } F_.forEach(p=>p[3]+=.06); for(const p of F_) dot(g,cam([p[0]*p[3],p[1]*p[3],p[2]*p[3]]),3,'#ffffff'); }
    mono(g,'time left: '+left.toFixed(3)+' s',cam([-2.4,0,1.2]),A,18); mono(g,'mass left: '+(228*m).toFixed(0)+' t',cam([-2.4,0,.9]),B,15);
    """+TL('1 s left: 228 t → 2.05×10²² J (4.9 million megatons)','a hole shrinking, spinning faster and brightening to a flash · AMBER: photons only')+r"""
    return 'a black hole counting down its final second, shrinking and blazing brighter until it bursts into white sparks'; """]))

sp(n='12', slot=12, when=1981, who='out 5 · sound-wave holes', mode='eventhorizon', slug='sound-holes', name='A Black Hole Made of Water', check='R.checkDumb()', zoom=1.35,
   blurb="A fluid flowing faster than its own sound speed traps sound the way a hole traps light; the same formula with κ replaced by the flow's speed gradient gives T = ħ(dv/dx)/(2πk): a gradient of 288 m/s per metre glows at 0.350 billionths of a kelvin (Unruh, 1981; seen in a cold-atom flow, AMBER: an analogue, not gravity).",
   eli5="Nobody can visit a real black hole, so scientists build pretend ones! Imagine a river that speeds up until it flows faster than sound can travel in it. A fish shouting upstream from past that point could never be heard: the sound gets swept away, just like light near a black hole. Using super-cold atoms instead of water, scientists made one of these and saw it glow with Hawking's glow, made of sound. The page shows sound ripples trying to swim up a speeding river.",
   grown="Sonic horizon where flow speed v = sound speed c_s; analogue Hawking temperature T = ħ(dv/dx)/(2πk_B) at the horizon (W. G. Unruh, PRL 1981, 'dumb holes'). A gradient of 288 s⁻¹ gives 0.350 nK; a thermal spectrum of phonons at about this temperature was reported in a Bose–Einstein condensate in 2019 (AMBER: analogue, not gravity). h for ħ gives 2.2 nK and is caught. The drawing runs a speeding stream with ripples drifting backwards past the sound horizon.",
   draw=DG('eventhorizon',["",r"""
    for(let i=0;i<70;i++){ const x=-2.4+((i*.07+t*(.2+.5*((i*.07)%4.8)/4.8))%4.8), y=((i*13)%7-3)*.12; dot(g,cam([x,y,-.5]),2.5,x>0?'#7ad8ff':'#3a8aff'); }
    line(g,[cam([0,-.5,-.6]),cam([0,-.5,.8])],'#ffffff',2,.7); mono(g,'sound horizon: flow = speed of sound',cam([-.8,0,1.0]),A,13);
    for(let j=0;j<5;j++){ const u=((t*.4+j*.2)%1), x=.2+u*1.8-u*u*2.5, P=[]; for(let a=0;a<=6.3;a+=.2) P.push(cam([x+.12*u*Math.cos(a),.12*u*Math.sin(a),-.1+.12*u*Math.sin(a)])); line(g,P,x>0?'#ffd06a':'#ff7a7a',2); }
    """+TL('T = ħ(dv/dx)/(2πk): 288 s⁻¹ gives 0.35 nK','a river speeding up past the speed of sound · gold ripples swept back, unable to climb out · AMBER: an analogue')+r"""
    return 'blue particles in a stream that speeds up past a white line, with gold sound ripples swept backward past the line'; """]))

sp(n='13', slot=13, when=1974, who='out 6 · the hum', mode='blackbody', slug='solar-hum', name='The Hum of a Solar-Mass Black Hole', check='R.checkHum()', zoom=1.35,
   blurb="The glow of a solar-mass hole peaks at ν = 2.821 kT/h = 3627 Hz, a high note, in radio waves 82.7 km long, and its whole output is 9.00×10⁻²⁹ W: a whisper no instrument will ever catch.",
   eli5="If you could turn a black hole's glow into sound, what note would it play? For one as heavy as the Sun, the glow peaks about 3,600 times a second, a high note, like a whistle. But it's not sound, it's radio waves about 80 kilometres long, and so faint that a single germ gives off more heat. No telescope will ever pick it up. The page plays the hole's wave as a spiral of light.",
   grown="Planck's law in frequency peaks at hν = 2.821 kT (Wien's frequency form): ν = 3627 Hz for T_H(M_☉), λ = c/ν = 82.7 km; total P = 9.0×10⁻²⁹ W (page 10 of Horizon). Not audible: an electromagnetic wave at an audio frequency. Using 1 kT gives 1285 Hz and is caught. The drawing winds the 3627 Hz radio wave into a 3D helix around the hole.",
   draw=DG('blackbody',["",r"""
    HOLE(g,cam,-1.5,0,0,.35,t); const P=[]; for(let x=0;x<=3.6;x+=.01){ P.push(cam([-1.1+x,.35*Math.cos(x*9-t*5),.35*Math.sin(x*9-t*5)])); } line(g,P,'#ff9a3a',3);
    mono(g,'3627 Hz · λ = 82.7 km · 9×10⁻²⁹ W',cam([-1.0,0,.9]),A,15);
    """+TL('the hum: 3627 Hz in 82.7-km radio waves','the peak of a solar-mass hole’s glow · a high note no instrument will ever hear')+r"""
    return 'a black hole with an orange helix of radio wave spiralling away from it'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='quanta', slug='critic-of-the-glow', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3,
   blurb="The critic re-proves all 13 and stamps them: 8 LIT, 5 AMBER, 0 DEAD. Strongest: page 3 (Hawking equals Unruh at the surface gravity, to 12 digits) and the centre (one product for every mass). Weakest: everything that follows the glow to its end. Of five claims it accepts 2 and rejects 3. Then a blind colony, and the ledger.",
   eli5="The grumpy judge again. It checks all thirteen pages: eight solid, five leaning on guesses, none wrong. The guesses are all about what happens at the very end of a black hole's life, which nobody has ever seen. It throws out three false claims: that a black hole as hot as the Sun would shine like a star (it gives less than a millionth of a watt), that black holes cool down as they shrink (they heat up), and that Hawking's glow has been seen from a real black hole (never: real ones are far colder than the sky). Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (LIT 1–7 and 13; AMBER 8–12); claims tested by the pages' functions: accepted 'a solar-mass hole is colder than the sky' and 'a hole heats as it loses mass'; rejected 'a Sun-hot hole would shine like a star' (computed 0.79 µW), 'black holes cool as they evaporate', 'Hawking radiation has been seen from a real black hole'. A critic with tests off passes all five and is caught. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out as 6 | 1 | 6 with stamps, the out side amber.",
   draw=D('quanta',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'the end of the glow: AMBER',cam([.4,-.4,1.0]),'#ffb03a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 8 LIT · 5 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: 3 and the centre · weakest: the end of the glow, which nobody has seen',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, the out side mostly amber, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv3=slot_svg
def slot_svg(slot, when, who): return _sv3(slot,when,who).replace('the Planck-mass black hole','Hawking radiation')
