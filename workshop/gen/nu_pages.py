exec(open('/home/claude/mayhem/am_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("am:['#0a0612','#5a2a6a']};","am:['#0a0612','#5a2a6a'],nu:['#040a10','#2a5a7a']};")
INK = INK.replace("} else if(mode==='am'){", "} else if(mode==='nu'){ g.globalAlpha=.10; g.setLineDash([3,9]); for(let i=0;i<9;i++){ const y=(i*97.3)%k2.h; g.strokeStyle=['#8fd8ff','#ffd27a','#c89bff'][i%3]; g.beginPath(); g.moveTo(0,y); g.lineTo(k2.w,(y+k2.h*.3)%k2.h); g.stroke(); } g.setLineDash([]); } else if(mode==='am'){",1)
assert INK!=_o and "mode==='nu'" in INK
ART = ART.replace("const P={am:","const P={nu:['#123048','#040a10','#020508'],am:")
ART = ART.replace("||kind==='am'){","||kind==='am'||kind==='nu'){")
assert "nu:['#123048'" in ART and "kind==='nu'" in ART
def DU(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('nu',["const NE='#8fd8ff',NM='#ffd27a',NT='#c89bff';"+b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+GX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1930, who='in 1 · Pauli', mode='nu', slug='pauli-beta-spectrum', name='The Missing Energy', check='R.checkPauli()', zoom=1.35, blurb=B_,
   eli5="When some atoms break apart, they shoot out an electron. Scientists expected every electron to fly out with the same energy, like every cannonball from the same cannon. Instead the energies were all over the place, as if some energy simply vanished. In 1930 Wolfgang Pauli wrote a letter with a desperate idea: maybe a tiny, invisible, uncharged particle sneaks out too and carries off the missing energy. He even apologised for suggesting something nobody could ever detect. That particle is the neutrino. The page shows the smooth spread of energies, and the single sharp line people expected.",
   grown="Beta decay gives a continuous electron spectrum up to the endpoint; for the free neutron (mₙ − mₚ − mₑ)c² = 782.3 keV. A two-body decay would put every electron at that one energy. Pauli’s 1930 letter proposed a light neutral third particle. The two-body reading is caught. The drawing fills the measured spread beside the expected single line.",
   draw=DU(["",r"""
    const X=e=>-1.9+e*3.6, Y=v=>-1+v*2.0; slab(g,cam,-1.95,1.85,-.02,.02,-1.02,-1.0,'#b0b0c0',.9); const P=[]; for(let e=0;e<=1.001;e+=.01){ const v=Math.sqrt(e*(e+1.3))*(1-e)*(1-e)*2.2; P.push(cam([X(e),0,Y(v)])); } line(g,P,NE,3);
    const u=(t*.5)%1; const e0=u, v0=Math.sqrt(e0*(e0+1.3))*(1-e0)*(1-e0)*2.2; BALL(g,cam([X(e0),0,Y(v0)]),5,NE);
    line(g,[cam([X(1),0,-1]),cam([X(1),0,.9])],NM,2.5); mono(g,'expected: one line at 782.3 keV',cam([.3,0,1.0]),NM,12); mono(g,'measured: a smooth spread',cam([-1.6,0,.35]),NE,12);
    mono(g,'electron energy →',cam([-.4,0,-1.25]),A,12); TOPL(g,'neutron → proton + electron + ?',cam([-2.3,0,1.35]),A,15);
    """+TL('beta decay: a continuous spectrum up to 782.3 keV','the measured electron energies (blue curve) against the single line a two-body decay predicts (gold)')+r"""
    return 'a smooth blue hump of electron energies falling to zero at the right, beside a single gold vertical line at its end'; """]))

sp(n='02', slot=2, when=1956, who='in 2 · the reactor', mode='nu', slug='cowan-reines-reactor', name='Caught at the Reactor', check='R.checkReactor()', zoom=1.35, blurb=B_,
   eli5="For twenty-six years nobody could catch Pauli's ghost. Then Clyde Cowan and Frederick Reines parked tanks of water next to a nuclear reactor, which pours out trillions of antineutrinos every second. Very rarely, one hits a proton in the water and turns it into a neutron and an anti-electron. The anti-electron flashes right away, and a few millionths of a second later the neutron gets swallowed and flashes again. Flash... then flash: that double signal was the neutrino's fingerprint. They sent Pauli a telegram. The page shows the double flash.",
   grown="Cowan and Reines (1956), Savannah River: ν̄ + p → n + e⁺, threshold ((mₙ + mₑ)² − mₚ²)/2mₚ = 1.8061 MeV; prompt annihilation light, then delayed neutron capture. Using mₙ − mₚ as the threshold is caught. The drawing shows the prompt and delayed flashes.",
   draw=DU(["",r"""
    slab(g,cam,-1.6,1.6,-.4,.4,-.8,.4,'rgba(143,216,255,.10)',1); mono(g,'water + cadmium',cam([-1.5,0,-.95]),B,11); const u=(t*.4)%1;
    const P=[]; for(let s=0;s<=Math.min(u*2,1);s+=.02) P.push(cam([-2.3+s*2.3,0,-.2+.03*Math.sin(s*40)])); line(g,P,'rgba(143,216,255,.8)',1.5);
    if(u>.5){ g.shadowColor='#ffffff'; g.shadowBlur=20; BALL(g,cam([0,0,-.2]),8,'#ffffff'); g.shadowBlur=0; mono(g,'flash 1: e⁺ annihilates',cam([-.5,0,.05]),A,12); }
    if(u>.75){ g.shadowColor=NM; g.shadowBlur=20; BALL(g,cam([.7,0,-.4]),8,NM); g.shadowBlur=0; mono(g,'flash 2: n captured, μs later',cam([.4,0,-.65]),NM,12); }
    mono(g,'ν̄ + p → n + e⁺ · threshold 1.8061 MeV',cam([-2.1,0,-1.25]),A,13); TOPL(g,'Savannah River, 1956',cam([-2.3,0,1.35]),B,13);
    """+TL('inverse beta decay: threshold 1.8061 MeV','an antineutrino (faint blue) enters the tank; a prompt flash (white), then a delayed flash (gold)')+r"""
    return 'a faint blue tank with a wavy line entering, a white flash in the middle and a gold flash a moment later'; """]))

sp(n='03', slot=3, when=1934, who='in 3 · the ghost', mode='nu', slug='neutrino-mean-free-path', name='Twenty-Three Light-Years of Water', check='R.checkMeanFreePath()', zoom=1.35, blurb=B_,
   eli5="Why was the neutrino so hard to catch? Because it almost never touches anything. A neutrino from a reactor could fly through a column of water stretching twenty-three light-years, far past the nearest stars, before it would probably hit something. Trillions pass through your thumbnail every second and you never feel them. You only catch one by watching an enormous amount of stuff, with an enormous number of neutrinos, for a long time. The page sends a neutrino down a very long tank.",
   grown="At 4 MeV the inverse-beta cross-section is about 6.85×10⁻⁴³ cm²; water has 6.686×10²² free protons per cm³; mean free path 2.18×10¹⁹ cm, about 23 light-years. A nuclear-sized cross-section (1 barn) is caught. The drawing runs a neutrino down a tank scaled against the nearest stars.",
   draw=DU(["",r"""
    slab(g,cam,-2.2,2.2,-.15,.15,-.2,.2,'rgba(143,216,255,.12)',1); const u=(t*.15)%1; BALL(g,cam([-2.2+u*4.4,0,0]),5,NE); g.shadowColor=NE; g.shadowBlur=14; BALL(g,cam([-2.2+u*4.4,0,0]),3,'#ffffff'); g.shadowBlur=0;
    for(const [x,l] of [[-1.8,'0'],[-0.2,'4.2 ly: nearest star'],[2.0,'23 ly']]){ line(g,[cam([x,0,-.3]),cam([x,0,.3])],'#ffffff',1); mono(g,l,cam([x-.1,0,.45]),A,11); }
    mono(g,'mean free path 2.18×10¹⁹ cm of water',cam([-2.1,0,-.8]),A,13); TOPL(g,'σ ≈ 6.85×10⁻⁴³ cm² at 4 MeV',cam([-2.3,0,1.35]),A,14);
    """+TL('one interaction per ~23 light-years of water','a reactor antineutrino (blue) crossing a water column marked at the nearest star and at 23 light-years')+r"""
    return 'a long faint blue bar with a small glowing dot travelling along it past white tick marks'; """]))

sp(n='04', slot=4, when=1964, who='in 4 · the Sun', mode='nu', slug='solar-neutrino-flux', name='Sixty Billion Through Your Thumbnail', check='R.checkSolarFlux()', zoom=1.35, blurb=B_,
   eli5="The Sun shines by squeezing hydrogen into helium deep inside. Every time four hydrogen nuclei become one helium nucleus, two neutrinos are born and fly straight out, right through the Sun, across space, and through the Earth. If you count how much energy the Sun puts out, you can work out how many neutrinos that means: about sixty billion pass through every square centimetre of you, every second, even at night, because they come up through the ground. The page streams them from the Sun to the Earth.",
   grown="4p → ⁴He releases 26.73 MeV and 2 νₑ; L = 3.828×10²⁶ W gives 6.357×10¹⁰ cm⁻² s⁻¹ at 1 AU (Bahcall’s programme from 1964 refined the spectrum). One neutrino per chain is caught. The drawing streams neutrinos from Sun to Earth, through the Earth.",
   draw=DU(["",r"""
    g.shadowColor='#ffd27a'; g.shadowBlur=30; BALL(g,cam([-1.8,0,0]),34,'#ffd27a'); g.shadowBlur=0; BALL(g,cam([1.6,0,0]),14,'#3a7aaa');
    for(let i=0;i<24;i++){ const ph=((t*.35+i*.0417)%1), z=-.35+((i*37)%24)/24*.7; dot(g,cam([-1.5+ph*3.8,0,z*(1-ph*.6)]),2,NE); }
    mono(g,'4p → ⁴He + 2e⁺ + 2νₑ + 26.73 MeV',cam([-2.1,0,-1.0]),A,13); mono(g,'6.357×10¹⁰ per cm² per s at Earth',cam([-2.1,0,-1.25]),NE,13); TOPL(g,'the Sun: two neutrinos per helium',cam([-2.3,0,1.35]),A,14);
    """+TL('solar neutrino flux: 6.357×10¹⁰ cm⁻² s⁻¹','neutrinos (blue dots) streaming from the Sun (gold) straight through the Earth (blue)')+r"""
    return 'a large glowing gold Sun on the left, a small blue Earth on the right, and blue dots streaming between and through it'; """]))

sp(n='05', slot=5, when=1968, who='in 5 · a third', mode='nu', slug='homestake-solar-deficit', name='Only a Third', check='R.checkHomestake()', zoom=1.35, blurb=B_,
   eli5="Ray Davis put a tank the size of a swimming pool, full of cleaning fluid, a mile underground in a gold mine. About once every few days, a solar neutrino turned one chlorine atom into argon, and he fished out those few atoms by hand. For almost thirty years he counted, and always found only about a third of what the Sun was supposed to send. Either the Sun was wrong, or the neutrinos were. People argued for decades. The page fills the measured jar against the predicted one.",
   grown="Homestake chlorine: 2.56 SNU against the solar model’s 7.6, 33.7%: the solar neutrino problem (Davis, Nobel 2002). Reading the measurement as the prediction is caught. The drawing fills a measured column against a predicted one.",
   draw=DU(["",r"""
    for(const [x,v,col,l] of [[-.8,7.6,'#ffd27a','predicted 7.6 SNU'],[.8,2.56,NE,'measured 2.56 SNU']]){ slab(g,cam,x-.35,x+.35,-.2,.2,-1,-1+1.9,'rgba(255,255,255,.07)',1); slab(g,cam,x-.33,x+.33,-.18,.18,-.98,-.98+v/7.6*1.86*Math.min(1,.6+(t*.4)%1),col,.85); mono(g,l,cam([x-.55,0,-1.2]),col,12); }
    mono(g,'33.7%: about a third',cam([-.5,0,1.05]),A,15); TOPL(g,'Homestake, 1968–1994',cam([-2.3,0,1.35]),B,13);
    """+TL('Homestake: 2.56 of 7.6 SNU, 33.7%','the predicted solar neutrino rate (gold) against the measured one (blue)')+r"""
    return 'two glass columns, a gold one nearly full and a blue one about a third full'; """]))

sp(n='06', slot=6, when=1998, who='in 6 · up and down', mode='nu', slug='super-kamiokande-up-down', name='Through the Earth and Back', check='R.checkSuperK()', zoom=1.35, blurb=B_,
   eli5="Cosmic rays hitting the air make neutrinos everywhere around the Earth. A giant tank of pure water in Japan, Super-Kamiokande, watched them arrive from above, after a short trip through the sky, and from below, after a long trip through the whole Earth. If nothing happened on the way, the same number would come from both directions. But only about half as many muon neutrinos came up from below. They hadn't been absorbed; they had turned into a different kind of neutrino on the long trip. And a particle can only change like that if it has mass. The page shows the short trip and the long trip.",
   grown="Super-K (1998): muon-neutrino up/down asymmetry −0.296 ± 0.048 ± 0.01 (up/down = 0.543); with Δm² = 2.5×10⁻³ eV² and full mixing, 99.77% survive 15 km and about half survive 12742 km. No mixing gives zero asymmetry, 6.04σ from the measurement, and is caught. The drawing sends neutrinos down from the sky and up through the Earth.",
   draw=DU(["",r"""
    const c0=cam([0,0,0]); g.strokeStyle='rgba(58,122,170,.8)'; g.lineWidth=2; g.beginPath(); g.arc(c0[0],c0[1],110,0,6.283); g.stroke(); BALL(g,cam([0,0,.87]),8,'#ffffff'); mono(g,'Super-K',cam([.15,0,.9]),A,12);
    const u=(t*.3)%1; for(let i=0;i<6;i++){ const ph=(u+i/6)%1; BALL(g,cam([.06-.01*i,0,1.25-ph*.38]),4,NM); }
    for(let i=0;i<6;i++){ const ph=(u+i/6)%1, col=(i%2)?NM:NT; BALL(g,cam([-.04+.008*i,0,-.87+ph*1.74]),4,(ph>.5)?col:NM); }
    mono(g,'down: 15 km, 99.77% stay muon',cam([.35,0,1.1]),NM,12); mono(g,'up: 12742 km, about half change',cam([-2.2,0,-1.1]),NT,12); TOPL(g,'asymmetry −0.296 ± 0.048 ± 0.01',cam([-2.3,0,1.35]),A,14);
    """+TL('Super-K 1998: up/down = 0.543','muon neutrinos (gold) arriving from the sky stay muon; those crossing the Earth arrive half changed (violet)')+r"""
    return 'a blue circle for the Earth with gold dots falling from above and gold and violet dots rising through it from below'; """]))

sp(n='07', slot=7, when=2002, who='CENTRE · counted twice', mode='nu', slug='sno-counted-twice', name='The Centre: Nothing Was Missing', check='R.checkSNO()', zoom=1.3, blurb=B_,
   eli5="This is the middle. The Sudbury Neutrino Observatory, two kilometres down a mine in Canada, filled a huge ball with heavy water, borrowed from Canada's reactors. Heavy water can catch solar neutrinos in two ways: one way only notices electron neutrinos, the other notices all three kinds equally. Counting the first way: only about a third, just like Davis. Counting the second way: exactly as many as the Sun should make. So the Sun was right all along. Nothing was missing. Two-thirds of the neutrinos had simply changed into other kinds on the way here. The page shows the two counts side by side.",
   grown="SNO (2002): charged-current (νₑ only) 1.76×10⁶ cm⁻² s⁻¹, neutral-current (all flavours) 5.09×10⁶, solar model 5.05×10⁶; NC/model = 1.008, CC/NC = 0.346; 3.33×10⁶ arrived as muon and tau neutrinos (McDonald, Nobel 2015). Reading the total as the electron-type flux, or no flavour change, is caught. The drawing stacks the two counts against the model.",
   draw=DU(["",r"""
    const X=f=>-1.9+f/5.2*3.8, fill=1, pulse=.5+.5*Math.sin(t*2); g.globalAlpha=1;
    slab(g,cam,-1.9,X(5.05*fill),-.1,.1,.42,.62,'rgba(255,255,255,.35)',.9); mono(g,'solar model: 5.05',cam([-1.9,0,.75]),A,12);
    slab(g,cam,-1.9,X(1.76*fill),-.1,.1,-.08,.12,NE,.95); slab(g,cam,X(1.76),X(1.76+(3.33)*fill),-.1,.1,-.08,.12,NM,.85); mono(g,'all flavours: 5.09 = 1.76 electron + 3.33 muon and tau',cam([-1.9,0,.25]),A,12);
    slab(g,cam,-1.9,X(1.76*fill),-.1,.1,-.58,-.38,NE,.95); mono(g,'electron only: 1.76',cam([-1.9,0,-.25]),NE,12);
    mono(g,'×10⁶ per cm² per s · CC/NC = 0.346 · NC/model = 1.008',cam([-2.1,0,-1.0]),A,13); TOPL(g,'SNO 2002: the Sun was right',cam([-2.3,0,1.35]),A,15);
    """+TL('SNO: all flavours 5.09, electron only 1.76 (×10⁶ cm⁻² s⁻¹)','the solar model (white), the all-flavour count split into electron (blue) and muon plus tau (gold), and the electron-only count')+r"""
    return 'three horizontal bars: a white one for the model, a blue-and-gold one of the same length, and a short blue one a third as long'; """]))

sp(n='08', slot=8, when=2025, who='out 1 · the floor', mode='nu', slug='neutrino-mass-floor', name='At Least This Heavy', check='R.checkMassFloor()', zoom=1.35, blurb=B_,
   eli5="Changing kind tells us neutrinos have mass, and how fast they change tells us the differences between their masses, though not the masses themselves. It's like knowing two friends' heights differ by exactly ten centimetres without knowing either height. But it still sets a floor: even if the lightest weighs nothing, the other two must weigh at least a certain amount. Add them up and the three together weigh at least about 0.059 electron-volts, or 0.10 if the order is upside down. The page builds the two possible ladders of masses.",
   grown="Δm²₂₁ = 7.5×10⁻⁵ eV², |Δm²₃₁| = 2.5×10⁻³ eV²: with the lightest at zero, Σm ≥ 0.0587 eV (normal) or 0.1007 eV (inverted). Zero splittings are caught. The drawing stacks both orderings on a mass scale.",
   draw=DU(["",r"""
    const Y=m=>-1+m/0.06*1.8; for(const [x,lab,ms] of [[-1,'normal',[0,.00866,.05]],[1,'inverted',[.05,.0507,0]]]){ ms.forEach((m,i)=>{ const col=[NE,NM,NT][i]; slab(g,cam,x-.4,x+.4,-.1,.1,Y(m)-.025,Y(m)+.025,col,.9); }); mono(g,lab,cam([x-.3,0,-1.25]),A,13); }
    mono(g,'sum ≥ 0.0587 eV',cam([-1.45,0,1.0]),A,12); mono(g,'sum ≥ 0.1007 eV',cam([.55,0,1.0]),A,12); mono(g,'0',cam([-2.1,0,-1.0]),B,11); mono(g,'0.05 eV',cam([-2.25,0,Y(.05)]),B,11);
    TOPL(g,'Δm²₂₁ = 7.5×10⁻⁵ · |Δm²₃₁| = 2.5×10⁻³ eV²',cam([-2.3,0,1.35]),A,14);
    """+TL('mass floors: Σm ≥ 0.0587 eV (normal), 0.1007 eV (inverted)','the three mass states as rungs on a mass scale, with the lightest set to zero, for both orderings')+r"""
    return 'two ladders of three coloured rungs: on the left two low and one high, on the right two high and one low'; """]))

sp(n='09', slot=9, when=1987, who='out 2 · the supernova', mode='nu', slug='sn1987a-neutrino-burst', name='Twenty-Four Messengers', check='R.checkSN1987A()', zoom=1.35, blurb=B_,
   eli5="In February 1987 a giant star blew up in a small galaxy next to ours. Its neutrinos raced out first, and a few hours before anyone saw the light, about two dozen of them were caught in detectors in Japan, the United States and Russia, all within about thirteen seconds. If neutrinos were heavy, the slower ones would have straggled in long after the fast ones, smeared out over hours. Since they all arrived together after travelling 168,000 years, a neutrino can't weigh much at all. The page races a burst of neutrinos across the gap.",
   grown="SN 1987A, Large Magellanic Cloud, 168000 light-years: about 24 events in Kamiokande-II, IMB and Baksan within about 13 s; delay (L/2c)(mc²/E)² is 10.6 s for 20 eV at 10 MeV, so m ≲ 20 eV. A 1 keV neutrino (7.36 h spread) is caught. The drawing races a burst across the gap.",
   draw=DU(["",r"""
    g.shadowColor='#ffffff'; g.shadowBlur=26; BALL(g,cam([-2,0,.2]),10,'#ffffff'); g.shadowBlur=0; BALL(g,cam([2,0,-.1]),9,'#3a7aaa'); const u=(t*.25)%1;
    for(let i=0;i<24;i++){ const sp=1-((i*7)%24)/24*.02, x=-2+u*4*sp; if(x<2) dot(g,cam([x,0,.2-.3*u+((i*13)%24-12)/60]),3.5,[NE,NM,NT][i%3]); }
    mono(g,'168000 light-years · burst about 13 s',cam([-1.6,0,-.7]),A,13); mono(g,'20 eV at 10 MeV → 10.6 s of spread',cam([-1.6,0,-.95]),NE,12); TOPL(g,'SN 1987A: m ≲ 20 eV',cam([-2.3,0,1.35]),A,15);
    """+TL('SN 1987A: about 24 neutrinos in about 13 s','a burst of neutrinos crossing from the exploding star (white) to Earth (blue), arriving together')+r"""
    return 'a bright white star on the left, a blue Earth on the right, and a tight cluster of coloured dots crossing between them'; """]))

sp(n='10', slot=10, when=2025, who='out 3 · the scale', mode='nu', slug='katrin-tritium-endpoint', name='Weighing a Ghost', check='R.checkKATRIN()', zoom=1.35, blurb=B_,
   eli5="Can we weigh a neutrino directly? KATRIN, in Germany, watches radioactive hydrogen called tritium break apart. Each time, the electron and the neutrino share a fixed amount of energy. Right at the very top of the electron energies, where the electron took almost everything, the neutrino's tiny mass shaves a sliver off the end. KATRIN built a spectrometer the size of a house, shipped through a village street, to measure that sliver. So far: the neutrino weighs less than 0.45 electron-volts, less than a millionth of an electron. The page zooms in on the very end of the spectrum.",
   grown="KATRIN (2025): from the last few eV below tritium’s 18.6 keV endpoint, m_ν < 0.45 eV at 90% confidence, 8.81×10⁻⁷ mₑ. A limit below the oscillation floor is caught. The drawing zooms on the endpoint with and without a mass.",
   draw=DU(["",r"""
    const X=e=>-1.9+e*3.6, Y=v=>-1+v*1.9; const P=[],Q=[]; for(let e=0;e<=1;e+=.005){ const d=1-e; P.push(cam([X(e),0,Y(d*d*1.4)])); const dm=Math.max(0,d-.12); Q.push(cam([X(e),0,Y(dm*Math.sqrt(Math.max(0,dm*dm+.24*dm))*1.25)])); } line(g,P,'#ffffff',2); line(g,Q,NE,3);
    mono(g,'m = 0',cam([.9,0,-.55]),A,12); mono(g,'m > 0: the end shaved off',cam([-.2,0,.45]),NE,12); line(g,[cam([X(1),0,-1.05]),cam([X(1),0,-.85])],'#ffffff',2); mono(g,'18.6 keV endpoint',cam([1.2,0,-1.25]),A,11);
    TOPL(g,'KATRIN 2025: m_ν < 0.45 eV (90%)',cam([-2.3,0,1.35]),A,15);
    """+TL('KATRIN: m_ν < 0.45 eV, from the tritium endpoint','the last few eV of the beta spectrum without a neutrino mass (white) and with one, which ends early (blue; exaggerated)')+r"""
    return 'two curves sloping down to the right, a white one reaching the endpoint and a blue one ending a little earlier'; """]))

sp(n='11', slot=11, when=2025, who='out 4 · the sky', mode='nu', slug='cosmology-neutrino-ceiling', name='The Ceiling Meets the Floor', check='R.checkCosmology()', zoom=1.35, blurb=B_,
   eli5="The universe is filled with leftover neutrinos from the Big Bang, about three hundred in every thimble of space. Because there are so many, even tiny masses slightly slow down how galaxies clump together. A huge 3D map of millions of galaxies says the three neutrino masses add up to less than about 0.064 electron-volts. But the floor from the changing-kinds experiments is 0.059. The ceiling is pressing right down on the floor! Either neutrinos are almost as light as they can be, or something in our picture of the universe needs fixing. The page shows the ceiling lowering onto the floor.",
   grown="DESI DR2 BAO with CMB, ΛCDM: Σm < 0.0642 eV (95%), above the normal floor 0.0587 by 0.0055 and below the inverted floor 0.1007; with the zero boundary corrected, 0.053, under the floor: a tension. Reading the ceiling as a value near zero is caught. The drawing lowers the ceiling onto the two floors.",
   draw=DU(["",r"""
    const Y=m=>-1+m/0.11*2.1; slab(g,cam,-1.9,1.9,-.1,.1,Y(.0587)-.02,Y(.0587)+.02,NE,.9); mono(g,'normal floor 0.0587',cam([-1.9,0,Y(.0587)-.15]),NE,12); slab(g,cam,-1.9,1.9,-.1,.1,Y(.1007)-.02,Y(.1007)+.02,NT,.9); mono(g,'inverted floor 0.1007',cam([-1.9,0,Y(.1007)+.08]),NT,12);
    const cz=Y(.0642)+Math.max(0,1-((t*.3)%1.2))*0.6; slab(g,cam,-1.9,1.9,-.1,.1,cz-.03,cz+.03,'#ff7a7a',.9); mono(g,'cosmology ceiling 0.0642 (95%)',cam([.3,0,cz+.08]),'#ff7a7a',12);
    TOPL(g,'Σm: floor 0.0587 · ceiling 0.0642 eV',cam([-2.3,0,1.35]),A,14);
    """+TL('cosmology caps Σm < 0.0642 eV, just above the 0.0587 floor','the oscillation floors (blue, violet) and the cosmological ceiling (red) lowering onto them')+r"""
    return 'a red bar lowering until it rests just above a blue bar, with a violet bar above both'; """]))

sp(n='12', slot=12, when=2025, who='out 5 · the order', mode='nu', slug='juno-mass-ordering', name='Which Way Up?', check='R.checkOrdering()', zoom=1.35, blurb=B_,
   eli5="We know the gaps between the neutrino masses, but not which way up the ladder goes: is the odd one out the heaviest or the lightest? A brand-new detector in China, JUNO, a sphere of glowing liquid thirty-five metres across watched by tens of thousands of light sensors, sits about fifty kilometres from two nuclear power plants. It listens to the wiggles in how reactor neutrinos change kind. In its first two months it already measured some of those wiggles better than every earlier experiment combined. The big answer, which way up, needs years more. The page shows the two ladders and a question mark between them.",
   grown="JUNO (2025): 59 days of data measured θ₁₂ and Δm²₂₁ 1.6 times better than all earlier results combined; the mass ordering is not yet determined, global fits lean slightly normal. Declaring it determined is caught. The drawing balances the two orderings.",
   draw=DU(["",r"""
    const tilt=.12*Math.sin(t*.8); line(g,[cam([-1.6,0,-.2+tilt]),cam([1.6,0,-.2-tilt])],'#ffffff',3); line(g,[cam([0,0,-.2]),cam([-.2,0,-.8]),cam([.2,0,-.8]),cam([0,0,-.2])],'#b0b0c0',2);
    for(const [x,ms,dz] of [[-1.2,[0,.15,.9],tilt],[1.2,[.75,.8,0],-tilt]]) ms.forEach((m,i)=>slab(g,cam,x-.25,x+.25,-.08,.08,-.15+dz+m*.6,-.1+dz+m*.6,[NE,NM,NT][i],.9));
    mono(g,'normal',cam([-1.5,0,.8]),A,12); mono(g,'inverted',cam([.9,0,.8]),A,12); mono(g,'?',cam([-.05,0,.4]),'#ffb03a',22);
    mono(g,'JUNO: 59 days, θ₁₂ and Δm²₂₁ 1.6× better',cam([-2.1,0,-1.2]),A,13); TOPL(g,'the ordering: not yet determined',cam([-2.3,0,1.35]),A,14);
    """+TL('the mass ordering: not yet determined','the two orderings on a balance that has not yet tipped')+r"""
    return 'a gently rocking balance carrying a ladder of coloured rungs on each side, with an amber question mark above the pivot'; """]))

sp(n='13', slot=13, when=2026, who='out 6 · its own mirror?', mode='nu', slug='dirac-or-majorana', name='Is the Neutrino Its Own Antiparticle?', check='R.checkMajorana()', zoom=1.35, blurb=B_,
   eli5="Every particle has an antimatter twin. But the neutrino has no electric charge, so maybe it is its own twin! If it is, a very rare kind of radioactive decay should happen: two neutrons turn into two protons at once, and the two neutrinos cancel each other out, so only two electrons come out, carrying all the energy. Experiments watch tonnes of special xenon for years, waiting for that one telltale energy. Nobody has seen it yet; it must take more than a hundred million billion times the age of the universe, on average, for one atom. So we still don't know. That's why this page is AMBER.",
   grown="If Majorana, ¹³⁶Xe → ¹³⁶Ba + 2e⁻ with no neutrinos (a sharp sum-energy line); KamLAND-Zen: T½ > 3.8×10²⁶ yr (90%), m_ββ < 28–122 meV; inverted ordering predicts roughly 18–50 meV. Not seen: AMBER. Declaring it resolved is caught. The drawing shows the summed-energy spectrum with an empty slot where the line would be.",
   draw=DU(["",r"""
    const X=e=>-1.9+e*3.6, Y=v=>-1+v*1.9; const P=[]; for(let e=0;e<=1;e+=.01){ const v=Math.pow(e,2)*Math.pow(1-e,4)*40; P.push(cam([X(e),0,Y(v)])); } line(g,P,NE,3);
    g.setLineDash([5,5]); line(g,[cam([X(1),0,-1]),cam([X(1),0,.6])],'#ffb03a',2); g.setLineDash([]); mono(g,'0νββ line: not seen',cam([.6,0,.75]),'#ffb03a',13); mono(g,'2νββ: seen',cam([-1.2,0,-.2]),NE,12);
    mono(g,'T½ > 3.8×10²⁶ yr · m_ββ < 28–122 meV',cam([-2.1,0,-1.25]),A,13); TOPL(g,'Dirac or Majorana? (AMBER)',cam([-2.3,0,1.35]),'#ffb03a',15);
    """+TL('Majorana or Dirac: unknown · AMBER','the two-electron energy spectrum with neutrinos (blue) and the empty place (amber, dashed) where the no-neutrino line would sit')+r"""
    return 'a blue hump of electron energies with an amber dashed vertical line at the far right where nothing has been seen'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='nu', slug='critic-of-neutrino', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one AMBER because nobody knows if the neutrino is its own antiparticle. It throws out three ideas. 'Neutrinos weigh nothing': no, they change kind, and only things with mass can do that. 'The Sun makes only a third of the neutrinos': no, counting all three kinds, the Sun is spot on. 'We know if the neutrino is its own twin': not yet. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'neutrinos have mass' and 'the Sun’s neutrinos all arrive; some change flavour on the way'; rejected 'neutrinos are massless' (6.04σ), 'the Sun makes a third of the predicted neutrinos' (1.008 of the model), 'we know whether the neutrino is its own antiparticle'. A critic with tests off passes all five and is caught. Every probe reads a declared measurement. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('nu',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,.45,.45+(side===1?.9:hh),st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,.45+(side===1?.9:hh)+.15]),A,12); }
    mono(g,'nothing was missing',[k2.w*.62,k2.h*.56],'#8fd8ff',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.72+i*.042)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: SNO · weakest: Dirac or Majorana',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/nu_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv29=slot_svg
def slot_svg(slot, when, who): return _sv29(slot,when,who).replace('antimatter','neutrino')
