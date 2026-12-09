exec(open('/home/claude/mayhem/star_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("star:['#1a0c02','#7a4a12']};","star:['#1a0c02','#7a4a12'],bigbang:['#1a0606','#6a2a1a']};")
INK = INK.replace("} else if(mode==='star'){", "} else if(mode==='bigbang'){ g.globalAlpha=.22; for(let i=0;i<120;i++){ const x=(i*53.7)%k2.w, y=(i*91.3)%k2.h, v=Math.sin(i*1.7)*.5+.5; g.fillStyle=v>.6?'#ff9a5a':(v>.3?'#c84a3a':'#5a8aff'); g.fillRect(x,y,14,14); } } else if(mode==='star'){",1)
assert INK!=_o and "mode==='bigbang'" in INK
ART = ART.replace("const P={star:","const P={bigbang:['#5a1a10','#1a0606','#080202'],star:")
ART = ART.replace("||kind==='star'){","||kind==='star'||kind==='bigbang'){")
assert "bigbang:['#5a1a10'" in ART and "kind==='bigbang'" in ART
def DB(body, flat=False):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('bigbang',[b0, DK+RX+FX+SX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1965, who='in 1 · photons per atom', mode='bigbang', slug='photons-per-baryon', name='A Billion Photons for Every Atom', check='R.checkEta()', zoom=1.35, blurb=B_,
   eli5="Space is full of faint leftover light from the Big Bang: about 400 tiny light particles in every thimble of space, everywhere in the universe. Compare that with the atoms: there's only about one atom in every four cubic metres! Put together, there are over a billion light particles for every single atom. That one number, how much light there is per atom, decides how the first atoms were cooked. The page fills a box with light and drops in one lonely atom.",
   grown="Black-body photon density n_γ = (2ζ(3)/π²)(kT/ħc)³ at T = 2.7255 K: 410.7 cm⁻³. Baryons: Ω_b h² = 0.02237 × 1.87847×10⁻²⁶ kg/m³ / m_p = 0.251 m⁻³. η = n_b/n_γ = 6.117×10⁻¹⁰, 1.63×10⁹ photons per nucleon. A baryon density ten times high is caught. The drawing scatters a swarm of photons around a single nucleon.",
   draw=DB(["const r=R.lcg(1); const P=[]; for(let i=0;i<500;i++) P.push([r()*4.4-2.2,r()*1-.5,r()*2.4-1.2,r()*6.283]);",r"""
    for(const p of P){ const x=p[0]+.05*Math.cos(t*2+p[3]), z=p[2]+.05*Math.sin(t*2+p[3]); dot(g,cam([x,p[1],z]),1.8,'rgba(255,180,120,.7)'); } g.shadowColor='#ffffff'; g.shadowBlur=20; BALL(g,cam([0,0,0]),8,'#ffffff'); g.shadowBlur=0;
    mono(g,'410.7 photons per cm³ · 1.63×10⁹ per nucleon',cam([-2.3,0,1.35]),A,15); mono(g,'η = 6.117×10⁻¹⁰ (one nucleon, white)',cam([-2.3,0,-1.35]),B,13);
    """+TL('η = n_b/n_γ = 6.117×10⁻¹⁰','a crowd of background photons (orange) around one lonely nucleon (white) · real ratio far larger')+r"""
    return 'hundreds of tiny orange dots jiggling around one bright white ball in the middle'; """]))

sp(n='02', slot=2, when=1948, who='in 2 · the clock', mode='bigbang', slug='time-temperature-clock', name='A Clock Made of Heat', check='R.checkClock()', zoom=1.35, blurb=B_,
   eli5="In the early universe, time and temperature went hand in hand: the hotter it was, the earlier it was. When it was hot enough that particles carried a million electron-volts, the universe was about one second old. Ten times cooler, and it was a hundred times older: about two minutes. So the whole story of the first atoms happens in the first few minutes, while the universe cooled like a cup of cocoa. The page runs the clock and the thermometer side by side.",
   grown="Radiation era, H² = (8πG/3)ρ with ρ ∝ g*T⁴: t = 2.42 s/√g* × (MeV/kT)². With g* = 3.36 (photons + three neutrino species after e⁺e⁻ annihilation): t = 1.320 s at 1 MeV, 132 s at 0.1 MeV (Alpher, Bethe and Gamow, 1948, first worked through these minutes). Using g* = 10.75 for this era is caught. The drawing plots temperature against time on log axes with marks at each stage.",
   draw=DB(["",r"""
    const X=tt=>-2.2+(Math.log10(tt)+1)/4*4.4, Y=T=>-1+(Math.log10(T)+2)/3*2.2; const P=[]; for(let lt=-1;lt<=3;lt+=.05){ const tt=Math.pow(10,lt); P.push(cam([X(tt),0,Y(Math.sqrt(1.32/tt))])); } line(g,P,'#ff9a5a',3.5);
    [[1.32,1,'1 MeV · 1.320 s'],[132,.1,'0.1 MeV · 132 s']].forEach(([tt,T,l])=>{ BALL(g,cam([X(tt),0,Y(T)]),7,'#ffd06a'); mono(g,l,cam([X(tt)+.1,0,Y(T)+.12]),A,13); });
    const tt=Math.pow(10,-1+((t*.15)%1)*4); BALL(g,cam([X(tt),0,Y(Math.sqrt(1.32/tt))]),5,'#ffffff'); mono(g,'time (s, log) →',cam([.9,0,-1.3]),B,12); mono(g,'temperature (MeV, log) ↑',cam([-2.3,0,1.35]),A,14);
    """+TL('t = 2.42 s/√g* × (MeV/kT)² = 1.320 s at 1 MeV','temperature falling as the square root of time')+r"""
    return 'an orange line sloping down to the right across log axes with two gold marks and a white dot sliding along'; """],flat=True))

sp(n='03', slot=3, when=1950, who='in 3 · the freeze', mode='bigbang', slug='neutron-freeze-out', name='One Neutron for Five Protons', check='R.checkFreeze()', zoom=1.35, blurb=B_,
   eli5="In the very hot early universe, neutrons and protons kept turning into each other, back and forth. Neutrons are a tiny bit heavier, so there were always a few less of them, and fewer still as it cooled. But after about a second, the universe got too spread out for them to keep swapping. The swapping stopped, and the mix froze: about one neutron for every five protons. That number decides how much helium there will be. The page cools the mix until it freezes.",
   grown="Weak equilibrium n/p = e^(−Q/kT), Q = 1.2933 MeV. Weak rates (∝ T⁵) fall behind expansion (∝ T²) near kT ≈ 0.8 MeV (from the full rate calculation; Hayashi, 1950, saw the neutron–proton conversion): n/p freezes at 0.1986, 1 per 5.03. Freezing at 0.08 MeV is caught. The drawing plots the equilibrium ratio against temperature, flattening into the frozen value below 0.8 MeV.",
   draw=DB(["",r"""
    const X=T=>-2.2+(1-Math.log10(T)/Math.log10(10))*2.2, Y=v=>-1+v*2.6; const P=[], Q=[]; for(let lT=1;lT>=-1;lT-=.02){ const T=Math.pow(10,lT); P.push(cam([X(T),0,Y(Math.exp(-1.2933/T))])); Q.push(cam([X(T),0,Y(T>=.8?Math.exp(-1.2933/T):0.1986)])); }
    line(g,P,'rgba(255,154,90,.45)',2); line(g,Q,'#ff9a5a',4); line(g,[cam([X(.8),0,-1]),cam([X(.8),0,.8])],'#ffd06a',1.5); mono(g,'0.8 MeV: frozen',cam([X(.8)+.05,0,.8]),'#ffd06a',13);
    mono(g,'n/p = e^(−1.2933/kT) → 0.1986',cam([-2.3,0,1.35]),A,15); mono(g,'cooling →',cam([1.4,0,-1.3]),B,12); mono(g,'faint: if it never froze',cam([.6,0,-.9]),B,12);
    """+TL('n/p = e^(−Q/kT) frozen at kT = 0.8 MeV: 0.1986','the neutron-to-proton ratio as the universe cools · it flattens once the weak reactions fall behind')+r"""
    return 'an orange curve falling from left to right that flattens into a level line past a gold mark, beside a fainter curve that keeps falling'; """],flat=True))

sp(n='04', slot=4, when=1964, who='in 4 · the bottleneck', mode='bigbang', slug='deuterium-bottleneck', name='The Stepping Stone That Kept Breaking', check='R.checkBottleneck()', zoom=1.35, blurb=B_,
   eli5="To make helium, a neutron and a proton first have to stick together into deuterium. That's easy, but deuterium is fragile, and there are over a billion light particles for every atom. Even long after most of them were too weak, enough rare strong ones were still around to smash every deuterium that formed. So nothing could be built until the universe cooled to under a billion degrees, about five minutes in. The page shows deuterium forming and getting smashed, until it finally lasts.",
   grown="n + p ⇌ d + γ, B = 2.2246 MeV. Saha: X_d/(X_nX_p) ≈ 6.5η(kT/m_N)^{3/2}e^{B/kT} reaches 1 at kT = 0.06604 MeV (0.77 billion K), t = 303 s: far below B, because 1.63×10⁹ photons per nucleon keep enough in the tail. (Hoyle and Tayler in 1964 and Peebles in 1966 worked out the helium this predicts.) A deuteron bound by 22.246 MeV is caught. The drawing makes and breaks deuterons until the photons grow too weak.",
   draw=DB(["const r=R.lcg(4); const D=[]; for(let i=0;i<20;i++) D.push([r()*3.6-1.8,r()*2-1,r()]);",r"""
    const u=(t*.15)%1; for(const d of D){ const alive=d[2]<u*u, flick=((this.f+d[2]*97)%40)<20; if(alive||flick){ BALL(g,cam([d[0]-.05,0,d[1]]),5,'#ffffff'); BALL(g,cam([d[0]+.05,0,d[1]]),5,'#ff7a3a'); } if(!alive&&!flick) dot(g,cam([d[0],0,d[1]+.15]),3,'#ffd06a'); }
    mono(g,'deuteron bound by 2.2246 MeV',cam([-2.3,0,1.35]),A,15); mono(g,'survives only below kT = 0.06604 MeV, at 303 s',cam([-2.3,0,-1.35]),B,13);
    """+TL('Saha: deuterium survives at kT = 0.06604 MeV','neutron–proton pairs forming and being split by photons (gold), until they last')+r"""
    return 'pairs of white and orange balls flickering in and out, gold sparks breaking them, until more and more stay'; """]))

sp(n='05', slot=5, when=1935, who='in 5 · the wait', mode='bigbang', slug='neutrons-decay-waiting', name='The Neutrons That Couldn’t Wait', check='R.checkWait()', zoom=1.35, blurb=B_,
   eli5="A free neutron, on its own, falls apart into a proton in about fifteen minutes on average. While the universe was stuck waiting for deuterium to last, the neutrons were slowly falling apart! By the time building could finally start, about five minutes in, roughly seven out of every ten were still there. If neutrons lived much shorter, they'd almost all be gone, and the universe would be nearly all hydrogen. The page counts neutrons decaying while they wait.",
   grown="Free-neutron lifetime τ = 878.4 s (decay first predicted with the neutron's mass; Chadwick, 1935 Nobel). Over the 303 s wait, e^(−t/τ) = 70.85%, so the neutron mass share falls from 0.1657 to 0.1174. A lifetime of 87.84 s would have left only 3.2%, a universe of almost pure hydrogen, and is caught. The drawing decays a grid of neutrons into protons as a clock runs to 303 s.",
   draw=DB(["const r=R.lcg(5); const N=[]; for(let i=0;i<100;i++) N.push(r());",r"""
    const s=((t*.2)%1)*303, left=Math.exp(-s/878.4); N.forEach((q,i)=>{ const x=-2+(i%10)*.3, z=-.9+Math.floor(i/10)*.2; BALL(g,cam([x,0,z]),6,q<left?'#ffffff':'#ff7a3a'); });
    const P=[]; for(let x=0;x<=303;x+=3) P.push(cam([1.2+x/303*1,0,-1+Math.exp(-x/878.4)*1.8])); line(g,P,'#ffd06a',3);
    mono(g,s.toFixed(0)+' s: '+(left*100).toFixed(1)+'% of neutrons left',cam([-2.3,0,1.35]),A,15); mono(g,'by 303 s: 70.85% (white: neutrons · orange: decayed to protons)',cam([-2.3,0,1.08]),B,12);
    """+TL('e^(−303/878.4) = 70.85%','a block of neutrons (white) turning into protons (orange) while the universe waits')+r"""
    return 'a grid of white balls slowly turning orange beside a gently falling gold curve'; """]))

sp(n='06', slot=6, when=1948, who='in 6 · the stop', mode='bigbang', slug='why-it-stops-at-helium', name='Why the Big Bang Stopped at Helium', check='R.checkStop()', zoom=1.35, blurb=B_,
   eli5="Once deuterium could last, the building went super fast: almost every neutron ended up in helium, a very tightly held little cluster of two protons and two neutrons. Why didn't it keep going to carbon and iron? Because the next steps hit a gap: there's no stable atom with 5 or 8 pieces, the same crumbly gap stars must jump. The universe was spreading out and cooling too fast to jump it. So the Big Bang made hydrogen and helium, a little lithium, and stopped. The page shows nuclei piling into helium and hitting the wall.",
   grown="⁴He binding 28.30 MeV (7.07 MeV per nucleon), far deeper than d, t or ³He; the chain d → t/³He → ⁴He runs to completion within minutes. No stable A = 5 or A = 8 (shelf XXIII page 5); densities and temperatures fall too fast for the triple-alpha route, so the products are ¹H, ⁴He, traces of ²H, ³He, ⁷Li. A helium mass of four protons is caught. The drawing funnels nuclei into a helium pit with a wall at masses 5 and 8.",
   draw=DB(["",r"""
    const X=Am=>-2.2+Am/9*4.4; for(let a=1;a<=8;a++){ const v=a<=4?[0,0,1.11,2.83,7.07][a]||0:0, gap=(a===5||a===8); slab(g,cam,X(a)-.15,X(a)+.15,-.15,.15,-1,-1+(gap?.02:v/7.07*1.8),gap?'#ff5a5a':'#ff9a5a',.9); mono(g,String(a),cam([X(a)-.05,0,-1.2]),B,12); }
    mono(g,'He-4: 28.30 MeV, 7.07 per nucleon',cam([X(4)-.4,0,.95]),A,13); mono(g,'no stable mass 5 or 8',cam([X(5)-.2,0,-.6]),'#ff7a7a',13);
    const u=(t*.4)%1; dot(g,cam([X(1)+u*(X(4)-X(1)),0,-.5+.5*Math.sin(u*3)]),6,'#ffffff');
    mono(g,'binding per nucleon by mass number',cam([-2.3,0,1.35]),A,15);
    """+TL('B(⁴He) = 28.30 MeV · nothing stable at 5 or 8','binding per nucleon for the lightest nuclei · helium a peak, masses 5 and 8 (red) empty')+r"""
    return 'a row of orange bars rising to a tall bar at four, with empty red marks at five and eight'; """],flat=True))

sp(n='07', slot=7, when=1966, who='CENTRE · a quarter', mode='bigbang', slug='primordial-helium', name='The Centre: A Quarter Born Helium', check='R.checkHelium()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Put it all together: one neutron for every five protons when the mix froze, minus the ones that fell apart while waiting, and then nearly every neutron left grabs a proton partner and ends up in helium. Count it up, and about a quarter of all the atom-stuff in the universe was made into helium in the first few minutes! And when astronomers look at the oldest gas in space, that's just what they find. The page fills a bar with the universe's matter, hydrogen and helium.",
   grown="Y = 2X_n(t_D) = 2 × 0.1174 = 0.2347 from: freeze-out n/p = 0.1986 at 0.8 MeV, X_n = 0.1657, decay over the 303 s bottleneck. Measured primordial Y_p = 0.245 (metal-poor H II regions; also from the CMB), 4.2% more, because freeze-out is gradual rather than sudden. Freezing at 2 MeV or 0.4 MeV is caught. (Peebles, 1966, gave the modern calculation.) The drawing pours the universe's matter into a bar split hydrogen against helium.",
   draw=DB(["",r"""
    const fill=Math.min(1,(t*.25)%1.3); slab(g,cam,-1.8,1.8,-.3,.3,-.3,.3,'rgba(255,255,255,.08)',1); slab(g,cam,-1.8,-1.8+3.6*.7653*fill,-.3,.3,-.3,.3,'#ff9a5a',.9); if(fill>.99) slab(g,cam,-1.8+3.6*.7653,1.8,-.3,.3,-.3,.3,'#ffd06a',.95);
    mono(g,'hydrogen 76.5%',cam([-1.6,0,.5]),A,14); mono(g,'helium Y = 0.2347',cam([.9,0,.5]),'#ffd06a',14); line(g,[cam([-1.8+3.6*.755,0,-.45]),cam([-1.8+3.6*.755,0,.45])],'#ffffff',2); mono(g,'measured 0.245',cam([-1.8+3.6*.755-.3,0,-.65]),B,13);
    mono(g,'Y = 2 X_n = 2 × 0.1174',cam([-2.3,0,1.35]),A,15); mono(g,'4.2% under the measured value: freeze-out is not quite sudden',cam([-2.3,0,-1.35]),B,13);
    """+TL('Y = 2X_n = 0.2347 (measured 0.245)','ordinary matter by mass · orange: hydrogen · gold: helium · white: measured')+r"""
    return 'a long glass bar filling three-quarters orange and one quarter gold, a white mark near the boundary'; """],flat=True))

sp(n='08', slot=8, when=1970, who='out 1 · the fog lifts', mode='bigbang', slug='recombination-saha', name='When the Fog Cleared', check='R.checkRecomb()', zoom=1.35, blurb=B_,
   eli5="For hundreds of thousands of years after the first minutes, the universe was a glowing fog: too hot for electrons to stay on atoms, so light kept bouncing off the loose electrons and couldn't travel far. As it cooled to a few thousand degrees, about as hot as the surface of a cool star, electrons finally settled onto atoms. Suddenly the fog cleared and light could fly free. That light is still travelling today! The page cools the fog until it turns clear.",
   grown="Saha for hydrogen (13.6057 eV) with n_b = η n_γ: half-ionised at 3762 K, z = 1379; trapped Lyman-α photons slow it, so decoupling completes near 3000 K, z ≈ 1100, at about 380000 years (Peebles; Zel'dovich, Kurt and Sunyaev, 1968). An ionisation energy of 1.36 eV is caught. The drawing scatters light off free electrons until they bind and the light streams straight.",
   draw=DB(["const r=R.lcg(8); const E=[]; for(let i=0;i<60;i++) E.push([r()*4-2,r()*2-1]);",r"""
    const u=(t*.2)%1; for(const e of E){ if(u<.5) dot(g,cam([e[0],0,e[1]]),3,'#ff9a5a'); else { BALL(g,cam([e[0],0,e[1]]),5,'#ffffff'); dot(g,cam([e[0]+.08*Math.cos(t*5),0,e[1]+.08*Math.sin(t*5)]),2,'#5a8aff'); } }
    for(let i=0;i<6;i++){ const y=-.9+i*.36, P=[]; for(let x=-2.2;x<=2.2;x+=.1) P.push(cam([x,0,y+(u<.5?.15*Math.sin(x*7+i):0)])); line(g,P,'rgba(255,208,106,.55)',1.5); }
    mono(g,'half-ionised at 3762 K · clear near 3000 K',cam([-2.3,0,1.35]),A,15); mono(g,u<.5?'fog: light bouncing off free electrons':'clear: atoms formed, light flies straight',cam([-2.3,0,-1.35]),B,13);
    """+TL('Saha: x = 1/2 at 3762 K (z = 1379)','light zigzagging through free electrons, then running straight once atoms form')+r"""
    return 'gold light rays zigzagging between orange dots, then running straight past white atoms with tiny blue electrons'; """]))

sp(n='09', slot=9, when=1965, who='out 2 · the hiss', mode='bigbang', slug='cmb-peak-today', name='The Hiss in the Horn', check='R.checkWien()', zoom=1.35, blurb=B_,
   eli5="That light from when the fog cleared has been travelling ever since, and as the universe grew, its waves got stretched, about a thousand times longer. Now it's not glowing light at all, but faint microwaves, like a very, very cold oven, less than three degrees above the coldest possible temperature. In 1965, two scientists heard a faint hiss in their radio antenna that came from every direction, and they couldn't get rid of it. They'd found the afterglow of the Big Bang! The page plots that glow.",
   grown="Black body at 2.7255 K (COBE FIRAS, the most perfect black body measured): Wien peak λ = b/T = 1.0632 mm (by frequency, 160 GHz). Penzias and Wilson, 1965 (Nobel 1978); Dicke's group had been building a receiver to look for it. 27.255 K is caught. The drawing plots the Planck curve against wavelength with its peak marked.",
   draw=DB(["",r"""
    const X=lmm=>-2.2+Math.log10(lmm/.1)/2*4.4, pl=lmm=>{ const l=lmm*1e-3, x=0.0143877687/(l*2.7255); return 1/(Math.pow(l,5)*(Math.exp(x)-1)); }; let mx=pl(1.0632)*1.15; const P=[]; for(let le=-1;le<=1;le+=.02){ const lmm=Math.pow(10,le); P.push(cam([X(lmm),0,-1+pl(lmm)/mx*2.2])); }
    g.shadowColor='#ff9a5a'; g.shadowBlur=14; line(g,P,'#ff9a5a',4); g.shadowBlur=0; line(g,[cam([X(1.0632),0,-1]),cam([X(1.0632),0,1.0])],'#ffd06a',1.5); mono(g,'peak 1.0632 mm',cam([X(1.0632)+.05,0,1.0]),'#ffd06a',13);
    mono(g,'2.7255 K black body',cam([-2.3,0,1.35]),A,15); mono(g,'wavelength (mm, log) →',cam([.8,0,-1.3]),B,12);
    """+TL('λ_peak = b/T = 1.0632 mm','the cosmic microwave background’s spectrum against wavelength · peak in gold')+r"""
    return 'a glowing orange hump-shaped curve with a gold line at its peak'; """],flat=True))

sp(n='10', slot=10, when=1953, who='out 3 · the neutrino sea', mode='bigbang', slug='cosmic-neutrino-sea', name='The Sea Nobody Has Touched', check='R.checkNeutrinoSea()', zoom=1.35, blurb=B_,
   eli5="There's a second leftover glow that nobody has ever seen directly: neutrinos. About as many neutrinos as light particles fill space, over three hundred in every thimble, slightly colder than the microwave glow because they left the party just before it got one last burst of heat. They're so ghostly that they pass through everything, and we've only detected them indirectly, from how they changed the Big Bang's helium and the microwave glow. The page fills space with the two seas side by side.",
   grown="Neutrinos decouple at about 1 MeV, before e⁺e⁻ annihilation heats the photons by (11/4)^⅓: T_ν = (4/11)^⅓ T_γ = 1.9454 K; number density (3/11)n_γ per family, 336.1 cm⁻³ for 3 families (counting neutrinos and antineutrinos). Seen indirectly in Y_p and in the CMB damping tail (N_eff ≈ 3). One family is caught. The drawing fills space with photons (orange) and neutrinos (pale blue) in their ratio.",
   draw=DB(["const r=R.lcg(10); const P=[]; for(let i=0;i<300;i++) P.push([r()*4.4-2.2,r()*2.2-1.1,r()<410.7/(410.7+336.1)]);",r"""
    for(const p of P){ const x=p[0]+.04*Math.sin(t+p[1]*9), z=p[1]+.04*Math.cos(t+p[0]*9); dot(g,cam([x,0,z]),2.5,p[2]?'rgba(255,154,90,.8)':'rgba(170,208,255,.8)'); }
    mono(g,'neutrinos: 336.1 per cm³ at 1.9454 K',cam([-2.3,0,1.35]),'#aad0ff',15); mono(g,'photons: 410.7 per cm³ at 2.7255 K',cam([-2.3,0,-1.35]),'#ff9a5a',13);
    """+TL('T_ν = (4/11)^⅓ T_γ = 1.9454 K · 336.1 per cm³','space filled with background photons (orange) and background neutrinos (blue)')+r"""
    return 'a field of orange and pale blue dots, slightly more orange than blue, drifting gently'; """]))

sp(n='11', slot=11, when=1933, who='out 4 · how little', mode='bigbang', slug='baryon-share-of-matter', name='Most Matter Is Not Atoms', check='R.checkAtoms()', zoom=1.35, blurb=B_,
   eli5="The amount of helium and heavy hydrogen made in the first minutes depends on how many atoms there were. So the Big Bang tells us how much ordinary stuff exists. And separately, astronomers can weigh all the matter by how galaxies move and how the microwave glow ripples. Compare the two, and you get a big surprise: atoms are only about one-sixth of all the matter! The rest is something invisible that doesn't glow, called dark matter. The page splits all the matter into the two kinds.",
   grown="Ω_b h² = 0.02237 (agreeing between deuterium and the CMB) against Ω_m h² = 0.1430 (Planck 2018): baryons are 15.6% of matter, dark matter 84.4% (Zwicky inferred unseen mass in the Coma cluster in 1933). Setting all matter equal to the baryons is caught. The drawing splits a sphere of matter into its atomic and dark shares.",
   draw=DB(["",r"""
    const N=70; for(let i=0;i<N;i++){ for(let j=0;j<12;j++){ const a=i/N*6.283+t*.2, b=j/12*3.14; const f=i/N; const p=[1.1*Math.sin(b)*Math.cos(a),1.1*Math.sin(b)*Math.sin(a)*.5,1.1*Math.cos(b)]; dot(g,cam(p),2.5,f<.1564?'#ffd06a':'rgba(90,90,140,.6)'); } }
    mono(g,'atoms: 15.6% of matter (gold)',cam([-2.3,0,1.35]),'#ffd06a',15); mono(g,'dark matter: 84.4% (grey)',cam([-2.3,0,-1.35]),B,13);
    """+TL('Ω_b/Ω_m = 0.02237 / 0.1430 = 15.6%','all the matter in the universe as a ball: a gold slice of atoms, the rest dark')+r"""
    return 'a turning ball of dots, a thin gold slice and the rest dim grey'; """]))

sp(n='12', slot=12, when=1977, who='out 5 · counting families', mode='bigbang', slug='counting-neutrino-families', name='The Helium That Counted Neutrinos', check='R.checkFamilies()', zoom=1.35, blurb=B_,
   eli5="Here's a clever trick. If there were more kinds of neutrinos than we know about, the early universe would have had more stuff in it, expanded faster, and frozen its neutrons out earlier, leaving more helium. So measuring the helium tells you how many kinds of neutrinos there are! The answer: three. Years later, a giant particle collider in Europe counted them a completely different way, and also got three. The page shows the helium climbing as you add neutrino kinds.",
   grown="Adding a light species raises g* by 7/4 before freeze-out (T_f ∝ g*^{1/6}) and speeds the clock (t ∝ g*^{−1/2}): the same pipeline re-run gives ΔY = 0.0127 per family (Steigman, Schramm and Gunn, 1977, used this to bound the number of families). LEP's Z width: 2.984 ± 0.008. Counting the known third family as extra gives ΔY = 0 and is caught. The drawing plots Y against the number of families with the measured band.",
   draw=DB(["",r"""
    const X=n=>-1.8+(n-2)*1.2, Y=y=>-1+(y-.21)/.06*2.2; for(let n=2;n<=5;n++){ const y=.2347+.0127*(n-3); BALL(g,cam([X(n),0,Y(y)]),8,n===3?'#ffd06a':'#ff9a5a'); mono(g,String(n),cam([X(n)-.05,0,-1.25]),A,13); }
    line(g,[cam([-2.2,0,Y(.2347)]),cam([2,0,Y(.2347)])],'rgba(255,255,255,.3)',1.5); mono(g,'+0.0127 for each extra family',cam([-2.3,0,1.35]),A,15); mono(g,'helium says 3 · LEP: 2.984',cam([.6,0,Y(.2347)-.3]),B,13); mono(g,'number of neutrino families →',cam([-.4,0,-1.45]),B,12);
    """+TL('ΔY = 0.0127 per extra neutrino family','primordial helium against the number of neutrino families · three (gold) fits')+r"""
    return 'four orange dots climbing in a straight line from left to right, the second one gold'; """],flat=True))

sp(n='13', slot=13, when=1982, who='out 6 · lithium', mode='bigbang', slug='lithium-problem', name='The Number That Doesn’t Fit', check='R.checkLithium()', zoom=1.35, blurb=B_,
   eli5="The Big Bang recipe gets hydrogen, helium and heavy hydrogen just right. But it also predicts a tiny bit of lithium, and when astronomers look at the oldest stars, they find only about a third as much. Nobody knows why! Maybe the stars destroyed some of it, maybe a nuclear reaction rate is a bit off, or maybe it's a clue to brand-new physics. This page is marked AMBER because it's an open problem, and an honest set of pages says so. It shows the predicted and measured lithium side by side.",
   grown="Standard BBN with η = 6.117×10⁻¹⁰ predicts ⁷Li/H ≈ 5.0×10⁻¹⁰; metal-poor halo stars show the Spite plateau (Spite and Spite, 1982) at ≈ 1.6×10⁻¹⁰, 3.125 times less (AMBER: this page states the two measured values and does not run a reaction network; proposed fixes include depletion in stars, nuclear rates, and new physics). A prediction equal to the observation is caught. The drawing raises the predicted and observed lithium as two bars.",
   draw=DB(["",r"""
    const h=Math.min(1,(t*.3)%1.4); slab(g,cam,-1.4,-.6,-.3,.3,-1,-1+2.0*h,'#ff9a5a',.9); slab(g,cam,.6,1.4,-.3,.3,-1,-1+2.0/3.125*h,'#ffb03a',.9);
    mono(g,'predicted 5.0×10⁻¹⁰',cam([-1.6,0,1.15]),A,13); mono(g,'observed 1.6×10⁻¹⁰',cam([.5,0,-1+2.0/3.125+.15]),A,13);
    mono(g,'3.125 times too little · unsolved',cam([-2.3,0,1.35]),A,15); mono(g,'AMBER: stated values, not a reaction network',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('Li/H: 5.0×10⁻¹⁰ predicted vs 1.6×10⁻¹⁰ observed','the lithium the recipe predicts against what the oldest stars hold · AMBER')+r"""
    return 'a tall orange bar beside a bar one third its height'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='bigbang', slug='critic-of-the-first-minutes', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because it's an unsolved puzzle. It throws out three ideas. 'The Big Bang made the carbon in you': no, it stopped at helium; your carbon was made in stars. 'Atom-building started as soon as it was hot enough': no, it had to wait about five minutes for deuterium to last. And 'most matter is made of atoms': no, only about a sixth. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages' functions: accepted 'about a quarter of ordinary matter was born helium' (centre re-run) and 'the Big Bang counted three neutrino families' (page 12 re-run); rejected 'the Big Bang made your carbon' (the mass-5 and mass-8 gap), 'fusion started as soon as it was hot enough' (303 s, computed), 'most matter is atoms' (15.6%, computed). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('bigbang',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'your carbon came from stars',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the helium fraction · weakest: lithium',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/bigbang_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv17=slot_svg
def slot_svg(slot, when, who): return _sv17(slot,when,who).replace('the stars','the first minutes')
