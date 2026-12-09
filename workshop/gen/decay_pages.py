exec(open('/home/claude/mayhem/nuclear_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("nucleus:['#04161a','#3ad8c8']};","nucleus:['#04161a','#3ad8c8'],decay:['#0e1404','#3e6a12']};")
INK = INK.replace("} else if(mode==='nucleus'){", "} else if(mode==='decay'){ g.globalAlpha=.18; for(let i=0;i<70;i++){ const x=(i*83.3)%k2.w, y=(i*47.9)%k2.h; g.strokeStyle=i%3?'#b8ff3a':'#ffd06a'; g.beginPath(); g.moveTo(x,y); g.lineTo(x+14*Math.cos(i),y+14*Math.sin(i)); g.stroke(); } } else if(mode==='nucleus'){",1)
assert INK!=_o and "mode==='decay'" in INK
ART = ART.replace("const P={nucleus:","const P={decay:['#2e5a0c','#0e1404','#060a02'],nucleus:")
ART = ART.replace("||kind==='nucleus'){","||kind==='nucleus'||kind==='decay'){")
assert "decay:['#2e5a0c'" in ART and "kind==='decay'" in ART
DK=r"""const TRACK=(g,cam,p0,dir,len,col,w)=>{ line(g,[cam(p0),cam([p0[0]+dir[0]*len,p0[1]+dir[1]*len,p0[2]+dir[2]*len])],col,w||2); };"""
def DD(body):
    b0,b1=body
    return DN('decay',[b0, DK+b1])
B_='(blurb from the check)'

sp(n='01', slot=1, when=1898, who='in 1 · the decay law', mode='decay', slug='decay-law-curie', name='A Gram That Defined a Unit', check='R.checkActivity()', zoom=1.35, blurb=B_,
   eli5="Some atoms are wobbly and fall apart, and nobody can say when any one of them will go. It's like popcorn in a pan: you can't tell which kernel pops next, but you know about how many pop each second. Each kind of atom has a 'half-life', the time it takes for half of them to pop. Radium's is 1600 years. One gram of radium pops about thirty-seven billion times every second, and scientists used exactly that to make a unit for counting pops, the curie. The page pops atoms at random and shows the steady count.",
   grown="dN/dt = −λN, λ = ln2/T½. One gram of radium-226 (T½ = 1600 yr): λN = 3.658×10¹⁰ s⁻¹, 98.9% of 3.7×10¹⁰ Bq, the curie (Marie and Pierre Curie discovered radium in 1898; the unit was fixed in 1910). A half-life of 16 years gives a hundred times more and is caught. The drawing holds a cloud of atoms that flash at random while the count per second stays steady.",
   draw=DD(["const r=R.lcg(1); const P=[]; for(let i=0;i<400;i++) P.push([r()*2-1,r()*2-1,r()*2-1,r()*997]);",r"""
    const fr=this.f; let n=0; for(const p of P){ const on=((fr+p[3])%97)<1.2; if(on) n++; dot(g,cam([p[0]*1.3-.6,p[1]*1.3,p[2]*1.1]),on?7:2.5,on?'#ffd06a':'rgba(184,255,58,.55)'); if(on){ TRACK(g,cam,[p[0]*1.3-.6,p[1]*1.3,p[2]*1.1],[Math.cos(p[3]),Math.sin(p[3]),.3],.35,'#ffd06a',2); } }
    mono(g,'1 g radium-226: 3.658×10¹⁰ decays a second',cam([-2.3,0,1.35]),A,15); mono(g,'≈ 1 curie · nobody knows which atom is next',cam([-2.3,0,1.08]),B,13);
    """+TL('λN = (ln2 / 1600 yr) · N = 3.658×10¹⁰ per second','a cloud of radium atoms flashing at random · the rate stays steady')+r"""
    return 'a cloud of green dots with gold sparks flashing at random among them, each spark shooting a short track'; """]))

sp(n='02', slot=2, when=1899, who='in 2 · alpha', mode='decay', slug='alpha-from-uranium', name='The Helium Inside Uranium', check='R.checkAlpha()', zoom=1.35, blurb=B_,
   eli5="One way a big atom falls apart is by spitting out a tiny chunk: two protons and two neutrons stuck together. That chunk is called an alpha particle, and it's really the middle of a helium atom! When uranium does this, it turns into a different element, thorium. If you weigh everything, the pieces after are a tiny bit lighter than the uranium before, and the missing weight became the alpha's speed. The page throws the alpha out and the thorium kicks back like a cannon.",
   grown="²³⁸U → ²³⁴Th + ⁴He: Δm = 0.00458375 u, Q = 4.270 MeV; momentum conservation gives the alpha 234/238 of Q, 4.198 MeV, and the thorium a 72 keV recoil (Rutherford named the alpha, 1899). Using hydrogen's mass for the alpha gives thousands of MeV and is caught. The drawing launches an alpha one way and the heavy daughter slowly the other.",
   draw=DD(["",r"""
    const u=(t*.4)%1; if(u<.3){ NUCL(g,cam,[0,0,0],120,.9,t,1); } else { const k=(u-.3)/.7; NUCL(g,cam,[-.15*k,0,0],116,.9,t,2); NUCL(g,cam,[.4+2.1*k,0,.1],4,.9,t,3); TRACK(g,cam,[.4,0,.1],[1,0,0],2.1*k,'rgba(255,208,106,.6)',3); mono(g,'α · 4.198 MeV',cam([.4+2.1*k,0,.45]),'#ffd06a',13); mono(g,'Th-234 · 72 keV',cam([-.6,0,-.9]),B,13); }
    mono(g,'U-238 → Th-234 + α: Q = 4.270 MeV',cam([-2.3,0,1.35]),A,15);
    """+TL('Q = (m_U − m_Th − m_He)c² = 4.270 MeV','uranium splits off a helium nucleus that races away · the thorium recoils slowly')+r"""
    return 'a large ball of nucleons shedding a small four-nucleon ball that streaks off to the right leaving a gold trail'; """]))

sp(n='03', slot=3, when=1928, who='in 3 · tunnelling', mode='decay', slug='geiger-nuttall-tunnel', name='Twenty-Four Powers of Ten', check='R.checkTunnel()', zoom=1.35, blurb=B_,
   eli5="Here's a puzzle. The alpha inside uranium is trapped behind a wall that's way too high for it to climb, about seven times too high! So how does it ever get out? It tunnels: in the quantum world, a particle can sometimes just appear on the other side of a wall. The thicker the wall, the rarer that gets, and it gets rarer incredibly fast. That's why uranium waits billions of years, but polonium, whose alpha has twice the energy, goes in less than a millionth of a second. One formula gets both right! The page shows the alpha bouncing inside and, once in a long while, slipping through.",
   grown="Coulomb barrier for ²³⁴Th + α at R = 1.2(A^⅓ + 4^⅓) = 9.3 fm: 27.9 MeV vs Q = 4.270. WKB Gamow factor G = 4η[arccos√x − √(x(1−x))], x = Q/V: G = 88.0 (U-238) and 32.3 (Po-212, 8.954 MeV), so half-lives differ by 24.2 powers of ten; measured 4.468×10⁹ yr vs 0.299 μs, 23.7 (Gamow; Gurney and Condon; 1928). The Geiger–Nuttall law falls out. Polonium's alpha set to 4.954 MeV predicts 9.1 and is caught. The drawing shows the wall, the wave leaking through it, and the two half-lives.",
   draw=DD(["",r"""
    const P=[]; for(let x=-2.3;x<=2.3;x+=.02){ const d=Math.abs(x); P.push(cam([x,0,d<.5?-1:Math.min(1.6,-1+ .9/d)])); } line(g,P,'#ff7a3a',3);
    line(g,[cam([-.5,0,-.75]),cam([.5,0,-.75])],'rgba(255,208,106,.8)',2); const W=[]; for(let x=-.5;x<=2.3;x+=.02){ const amp=x<.5?.18:.18*Math.exp(-(x-.5)*2.2); W.push(cam([x,0,-.75+amp*Math.sin(x*18-t*6)])); } line(g,W,'#b8ff3a',2.5);
    const u=(t*.9)%1; BALL(g,cam([-.45+.9*Math.abs(u*2-1),0,-.75]),7,'#ffd06a');
    mono(g,'wall 27.9 MeV · alpha 4.270 MeV',cam([-2.3,0,1.35]),A,15); mono(g,'predicted 24.2 powers of ten apart · measured 23.7',cam([-2.3,0,1.08]),B,13);
    """+TL('Gamow factor G = 88.0 (U-238) vs 32.3 (Po-212)','an alpha rattling inside its nucleus · its wave leaks through the orange wall, fading fast')+r"""
    return 'an orange spike-shaped wall with a gold particle bouncing in the well and a green wave leaking out through the wall, shrinking'; """]))

sp(n='04', slot=4, when=1930, who='in 4 · beta', mode='decay', slug='tritium-endpoint', name='The Energy That Went Missing', check='R.checkBeta()', zoom=1.35, blurb=B_,
   eli5="Another way to fall apart: a neutron inside the atom turns into a proton and throws out an electron. That's beta decay. Heavy hydrogen called tritium does this and becomes helium. But scientists found something weird: the electron comes out with a different speed every time, never the full amount of energy. Where did the rest go? A scientist named Pauli guessed: a tiny invisible particle, the neutrino, sneaks off with it. He was right! The page shoots out electrons with different energies and builds up their spread.",
   grown="³H → ³He + e⁻ + ν̄ₑ: with atomic masses, Q = (3.01604928 − 3.01602932) u = 18.59 keV, the endpoint of a continuous electron spectrum (Pauli's neutrino letter, 1930; Fermi's theory, 1934). The spectrum's shape at the endpoint bounds the neutrino mass (KATRIN). Using helium-3's mass for tritium gives zero and is caught. The drawing fires electrons at random energies into a growing histogram that ends sharply at 18.59 keV.",
   draw=DD(["const r=R.lcg(4); const H=new Array(30).fill(0);",r"""
    for(let k=0;k<3;k++){ let E; do{ E=r(); }while(r()>Math.sqrt(E*E+.02)*(1-E)*(1-E)*4); H[Math.min(29,(E*30)|0)]++; }
    const mx=Math.max(...H,1); H.forEach((h,i)=>slab(g,cam,-2+i*.13,-1.9+i*.13,-.1,.1,-1,-1+h/mx*1.8,'#b8ff3a',.85));
    line(g,[cam([1.9,0,-1.1]),cam([1.9,0,.9])],'#ffd06a',2); mono(g,'18.59 keV endpoint',cam([1.5,0,1.0]),'#ffd06a',13);
    mono(g,'³H → ³He + e⁻ + antineutrino',cam([-2.3,0,1.35]),A,15); mono(g,'electron energy →',cam([-.4,0,-1.3]),B,12);
    """+TL('Q = (m(³H) − m(³He))c² = 18.59 keV','electron energies from many tritium decays pile into a smooth hump · never past the gold endpoint')+r"""
    return 'green bars building a smooth hump that falls to zero at a gold line on the right'; """]))

sp(n='05', slot=5, when=1900, who='in 5 · gamma', mode='decay', slug='cobalt-gamma-photon', name='Light From the Nucleus', check='R.checkGamma()', zoom=1.35, blurb=B_,
   eli5="After an atom throws something out, the leftover middle is often all shaken up, like a bell that's just been hit. It calms down by giving off a flash of light, but a super-powerful kind, called a gamma ray. Gamma rays carry about a million times more energy than the light you see, and their waves are about a million times shorter. Doctors use them from cobalt to treat cancer. The page rings the nucleus and shows the tiny, sharp gamma wave next to a long wave of ordinary light.",
   grown="⁶⁰Co β⁻ → ⁶⁰Ni*, which cascades 1.173 then 1.332 MeV to the ground state. λ = hc/E = 1239.84 MeV·fm / 1.332 MeV = 930.8 fm, 6.66×10⁵ times shorter than 620 nm light (Villard found gamma rays in 1900). Reading 1.332 keV gives a thousand times longer and is caught. The drawing drops the nucleus down two rungs, a gamma flash at each, with the wavelengths drawn side by side.",
   draw=DD(["",r"""
    const Y=[-.9,.3,1.2]; Y.forEach((y,i)=>{ line(g,[cam([-2.1,0,y]),cam([-1.1,0,y])],'#ffffff',2); mono(g,['0','1.332 MeV','2.505 MeV'][i],cam([-1.0,0,y]),B,12); });
    const u=(t*.4)%1, lv=u<.33?2:(u<.66?1:0); BALL(g,cam([-1.6,0,Y[lv]]),9,'#b8ff3a');
    const P=[]; for(let x=-.2;x<=2.3;x+=.01) P.push(cam([x,0,.6+.2*Math.sin(x*40-t*8)])); line(g,P,'#ffd06a',2); mono(g,'gamma: 930.8 fm',cam([-.2,0,.95]),'#ffd06a',13);
    const Q=[]; for(let x=-.2;x<=2.3;x+=.01) Q.push(cam([x,0,-.5+.25*Math.sin(x*1.2-t)])); line(g,Q,'#ff9a5a',2); mono(g,'orange light: 620 nm, 6.66×10⁵ times longer',cam([-.2,0,-.95]),'#ff9a5a',13);
    """+TL('λ = hc/E = 930.8 fm for 1.332 MeV','an excited nickel-60 steps down two rungs, flashing gammas · a gamma wave against a light wave (scale squeezed)')+r"""
    return 'a ladder of three levels with a green nucleus stepping down, beside a tightly wiggling gold wave and a lazy orange one'; """]))

sp(n='06', slot=6, when=1902, who='in 6 · equilibrium', mode='decay', slug='radium-in-pitchblende', name='Why the Curies Needed Tonnes', check='R.checkSecular()', zoom=1.35, blurb=B_,
   eli5="Uranium falls apart into a chain of other atoms, one after another, like water flowing down a staircase of buckets. In very old rock, every bucket is flowing out as fast as it's flowing in. A bucket that empties fast stays nearly empty. Radium empties millions of times faster than uranium, so there's only a pinch of it: about a third of a gram in a whole tonne of uranium! That's why Marie and Pierre Curie had to shovel and boil tonnes of rock to get a tiny speck of radium. The page shows the buckets filling and flowing.",
   grown="Secular equilibrium: λ₁N₁ = λ₂N₂, so N_Ra/N_U = T½(Ra)/T½(U) = 1600 / 4.468×10⁹; by mass, 0.340 g of radium-226 per tonne of uranium-238 (Curies, 1898–1902, about 0.1 g of radium chloride from several tonnes of pitchblende residue). A 16000-year radium gives ten times more and is caught. The drawing runs a staircase of buckets that fill until each flows out as fast as it fills.",
   draw=DD(["",r"""
    const hl=[4.468e9,2.45e5,7.54e4,1600]; const nm=['U-238','U-234','Th-230','Ra-226']; const fill=Math.min(1,(t*.15)%1.4);
    hl.forEach((h,i)=>{ const x=-2+i*1.15, z=.8-i*.55, lv=i===0?.9:Math.min(.9,fill*.9*Math.max(.04,Math.log10(h)/9.65)); slab(g,cam,x-.3,x+.3,-.25,.25,z-.45,z-.45+lv*.5,'#b8ff3a',.85); line(g,[cam([x-.32,-.27,z-.45]),cam([x-.32,-.27,z+.08]),cam([x+.32,-.27,z+.08]),cam([x+.32,-.27,z-.45])],'#ffffff',1.5); mono(g,nm[i],cam([x-.3,0,z+.2]),A,12);
      if(i<3) for(let d=0;d<3;d++){ const s=((t*1.2+d*.33)%1); dot(g,cam([x+.35+s*.5,0,z-.4-s*.4]),3,'#ffd06a'); } });
    mono(g,'0.340 g of radium in a tonne of uranium',cam([-2.3,0,1.35]),A,15); mono(g,'each bucket flows out as fast as it fills',cam([-2.3,0,-1.35]),B,13);
    """+TL('N_Ra/N_U = 1600 yr / 4.468×10⁹ yr','buckets down the chain · the short-lived ones stay nearly empty (heights on a log scale)')+r"""
    return 'a staircase of four glass buckets, the top one full and the lower ones holding less, with gold drops pouring down between them'; """]))

sp(n='07', slot=7, when=1913, who='CENTRE · the chain', mode='decay', slug='uranium-to-lead-chain', name='The Centre: Fourteen Steps to Lead', check='R.checkChain()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Uranium doesn't fall apart just once: it tumbles down a long chain of different atoms, fourteen steps, until it finally lands on lead, which is stable and stays put forever. And here's the cool part: you can work out how many steps of each kind just by counting! Each alpha takes away four pieces, each beta changes a neutron into a proton. To go from uranium to lead, you need exactly eight alphas and six betas: no other way works. The page walks the chain step by step on a map of protons and neutrons.",
   grown="Displacement law (Soddy and Fajans, 1913): α: (A, Z) → (A−4, Z−2); β⁻: (A, Z) → (A, Z+1). ²³⁸U → ²⁰⁶Pb: ΔA = 32 → 8 α; ΔZ from alphas 16, actual 10 → 6 β⁻; 14 steps. Q = (m_U − m_Pb − 8m_He)c² = 51.70 MeV per atom. Ending at lead-207 or lead-208 leaves a mass drop that is not a multiple of 4 and is caught (those are the ends of the uranium-235 and thorium chains). The drawing walks the real chain on the (N, Z) plane: diagonal alpha steps, short beta hops.",
   draw=DD(["const CH=[[238,92],[234,90],[234,91],[234,92],[230,90],[226,88],[222,86],[218,84],[214,82],[214,83],[214,84],[210,82],[210,83],[210,84],[206,82]];",r"""
    const X=(A_,Z)=>-2.1+(A_-Z-120)/32*4.0, Zz=Z=>-1.1+(Z-80)/14*2.2; const k=Math.min(14,Math.floor((t*.8)%17));
    for(let i=0;i<14;i++){ const [a1,z1]=CH[i],[a2,z2]=CH[i+1]; line(g,[cam([X(a1,z1),0,Zz(z1)]),cam([X(a2,z2),0,Zz(z2)])],i<k?(a1!==a2?'#ffd06a':'#b8ff3a'):'rgba(255,255,255,.18)',i<k?3:1.5); }
    CH.forEach(([a,z],i)=>dot(g,cam([X(a,z),0,Zz(z)]),i===k?9:4,i===k?'#ffffff':(i===14?'#9aa8b8':'#b8ff3a')));
    mono(g,'U-238',cam([X(238,92)+.1,0,Zz(92)+.15]),A,13); mono(g,'Pb-206 (stable)',cam([X(206,82)-.2,0,Zz(82)-.25]),A,13);
    mono(g,'8 alphas (gold) + 6 betas (green) = 14 steps · 51.70 MeV',cam([-2.3,0,1.35]),A,15); mono(g,'neutrons →',cam([1.4,0,-1.3]),B,12);
    """+TL('ΔA = 32 → 8 α · ΔZ = 16 − 10 → 6 β · Q = 51.70 MeV','the uranium-238 chain on the neutron–proton map: gold diagonal alphas, green beta hops, down to grey lead')+r"""
    return 'a zigzag path of gold diagonals and short green hops descending across a grid from uranium to a grey lead point, a white marker walking along it'; """]))

sp(n='08', slot=8, when=2001, who='out 1 · zircon', mode='decay', slug='zircon-clock', name='The Oldest Crumbs of Earth', check='R.checkZircon()', zoom=1.35, blurb=B_,
   eli5="Some tiny crystals, called zircons, are picky: when they form, they let uranium in but keep lead out. So any lead you find inside one later must have been uranium that turned into lead! Count the lead and the uranium, and you can tell how old the crystal is. In Australia, scientists found zircons over 4 billion years old, nearly as old as the Earth itself. In those, there's about one lead atom for every uranium atom left. The page fills a crystal with uranium and watches lead build up.",
   grown="D/P = e^(λt) − 1 with T½(²³⁸U) = 4.468×10⁹ yr: at t = 4.4×10⁹ yr, ²⁰⁶Pb/²³⁸U = 0.979. Jack Hills zircons, Western Australia, up to 4.4 Gyr (reported 2001); the uranium-235 → lead-207 clock checks the same grain (concordia). Using uranium-235's half-life gives 75 and is caught. The drawing grows a crystal whose uranium (green) turns to lead (grey) as an age counter runs.",
   draw=DD(["const r=R.lcg(8); const C=[]; for(let i=0;i<240;i++) C.push([r()*2-1,r()*2-1,r()*2-1,r()]);",r"""
    const ag=((t*.1)%1)*4.4e9, frac=1-Math.exp(-Math.LN2*ag/4.468e9);
    for(const p of C){ const x=p[0]*.8, y=p[1]*.4, z=p[2]*1.1; if(Math.abs(x)+Math.abs(z)*.5>.9) continue; dot(g,cam([x-.8,y,z]),4,p[3]<frac?'#9aa8b8':'#b8ff3a'); }
    const P=[[-1.6,0,0],[-.8,0,1.2],[0,0,0],[-.8,0,-1.2],[-1.6,0,0]]; line(g,P.map(cam),'rgba(255,255,255,.5)',2);
    const rr=Math.exp(Math.LN2*ag/4.468e9)-1; mono(g,(ag/1e9).toFixed(2)+' billion years: lead/uranium = '+rr.toFixed(3),cam([-2.3,0,1.35]),A,15); mono(g,'4.4 billion years: 0.979',cam([.4,0,-1.2]),B,14);
    """+TL('²⁰⁶Pb/²³⁸U = e^(λt) − 1 = 0.979 at 4.4 Gyr','a zircon crystal: green uranium turning to grey lead as its age runs')+r"""
    return 'a diamond-shaped crystal outline filled with green dots turning grey one by one, with an age readout'; """]))

sp(n='09', slot=9, when=1906, who='out 2 · the Earth’s heat', mode='decay', slug='earth-heat-radiogenic', name='The Fire Under Your Feet', check='R.checkHeat()', zoom=1.35, blurb=B_,
   eli5="Why is the inside of the Earth still hot after billions of years? Part of the answer is radioactivity! Uranium, thorium and potassium scattered through the rock keep falling apart, and every pop warms the rock a tiny bit. Just the uranium makes a few trillion watts, like millions of power stations, keeping the Earth's insides churning, which moves the continents and powers volcanoes. This one is a rough estimate, because nobody can count the uranium deep inside, so it's marked AMBER. The page shows the planet glowing from within.",
   grown="One kilogram of ²³⁸U in equilibrium with its chain: λN = 1.24×10⁷ s⁻¹ × 47.7 MeV deposited (of 51.70; antineutrinos escape and are counted by KamLAND and Borexino) = 95.0 μW/kg. At about 20 ppb in a 4.0×10²⁴ kg silicate Earth: 7.6 TW, about a sixth of the 47 TW total heat flow (Rutherford and Strutt, 1906, saw that radioactivity overturns Kelvin's cooling age). AMBER: the abundance. Keeping the full 51.7 MeV is caught. The drawing slices the Earth to show a glow from scattered decays.",
   draw=DD(["const r=R.lcg(9); const D=[]; for(let i=0;i<300;i++){ const a=r()*6.283, rr=Math.sqrt(r())*1.1; D.push([rr*Math.cos(a),rr*Math.sin(a),r()*97]); }",r"""
    for(let i=0;i<40;i++){ const a=i/40*6.283; line(g,[cam([1.15*Math.cos(a),0,1.15*Math.sin(a)]),cam([1.15*Math.cos(a+.16),0,1.15*Math.sin(a+.16)])],'#4a8aff',3); }
    g.shadowColor='#ff7a3a'; g.shadowBlur=30; BALL(g,cam([0,0,0]),40,'#ff7a3a'); g.shadowBlur=0; for(const d of D){ const on=((this.f+d[2])%60)<2; dot(g,cam([d[0],0,d[1]]),on?5:1.5,on?'#ffd06a':'rgba(255,160,80,.35)'); }
    mono(g,'U-238 alone: 95.0 μW per kg · ≈ 7.6 TW',cam([-2.3,0,1.35]),A,15); mono(g,'of 47 TW leaking out · AMBER: the abundance is an estimate',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('95.0 μW/kg × 20 ppb × 4.0×10²⁴ kg ≈ 7.6 TW','a slice of the Earth: scattered decays (gold) warming the rock around a hot core · AMBER')+r"""
    return 'a cross-section of the Earth with a blue crust ring, a glowing orange core, and gold sparks flickering throughout'; """]))

sp(n='10', slot=10, when=1984, who='out 3 · radon', mode='decay', slug='radon-basement', name='The Gas in the Basement', check='R.checkRadon()', zoom=1.35, blurb=B_,
   eli5="The uranium chain has one step that's a gas: radon. It can seep up out of the ground into basements. You can't see it or smell it, and breathing a lot of it for years can hurt your lungs, so people test for it. The amazing part is how little it takes to measure: the safety level is about seventy million radon atoms in a room-sized box of air that holds twenty-five trillion trillion air molecules. A detector can find it because each radon atom announces itself when it pops! The page shows radon rising into a house.",
   grown="²²²Rn, T½ = 3.8235 d, the only gas in the ²³⁸U chain. The US action level 4 pCi/L = 4 × 37 = 148 Bq/m³ means N = A/λ = 7.05×10⁷ atoms per m³ among 2.5×10²⁵ molecules, 2.8×10⁻¹⁸ of the air (the problem came to light in 1984 when a worker set off a nuclear plant's alarms from his home's radon). Reading the half-life as hours is caught. The drawing shows a house over rock, with rare radon atoms rising and flashing.",
   draw=DD(["const r=R.lcg(10); const G=[]; for(let i=0;i<30;i++) G.push([r()*2-1,r()*97,r()]);",r"""
    slab(g,cam,-2.3,2.3,-.4,.4,-1.2,-.85,'#5a4a3a',.9); const H=[[-1.2,0,-.85],[-1.2,0,.4],[0,0,1.1],[1.2,0,.4],[1.2,0,-.85]]; line(g,H.map(cam),'#ffffff',2.5); line(g,[cam([-1.2,0,-.5]),cam([1.2,0,-.5])],'rgba(255,255,255,.4)',1.5);
    for(const q of G){ const z=-1.1+((t*.15+q[2])%1)*1.9, x=q[0]*1.0; const pop=((this.f+q[1])%120)<3; dot(g,cam([x,0,z]),pop?7:3,pop?'#ffd06a':'#b8ff3a'); }
    mono(g,'4 pCi/L = 148 decays a second per m³',cam([-2.3,0,1.35]),A,15); mono(g,'= 7.05×10⁷ radon atoms in 2.5×10²⁵ molecules',cam([-2.3,0,-1.35]),B,13);
    """+TL('N = A/λ = 148 / (ln2 / 3.8235 d) = 7.05×10⁷ per m³','a house over uranium-bearing rock · radon atoms (green) seep up and flash as they decay')+r"""
    return 'a white house outline over brown rock with green dots drifting upward through it, a few flashing gold'; """]))

sp(n='11', slot=11, when=1935, who='out 4 · you', mode='decay', slug='body-potassium', name='You Are Radioactive Too', check='R.checkBanana()', zoom=1.35, blurb=B_,
   eli5="Here's a fun one: you're a little bit radioactive! Your body needs potassium, from foods like bananas and potatoes, and a tiny part of all potassium is a wobbly kind that slowly falls apart. Inside a grown-up, about four thousand of those atoms pop every single second, every second of your life. It's completely natural, and it's always been that way for every person who ever lived. The page shows a body with little flashes going off all over.",
   grown="Potassium-40 is 0.0117% of potassium, T½ = 1.248×10⁹ yr (mostly β⁻ to calcium-40, some electron capture to argon-40, the basis of K–Ar dating). A 70 kg adult with 140 g of potassium: N = 140/39.0983 × N_A × 1.17×10⁻⁴, λN = 4440 Bq. Ten times the potassium is caught. The drawing scatters flashes through a body outline at the real rate, slowed a hundredfold.",
   draw=DD(["const r=R.lcg(11); const B2=[]; for(let i=0;i<500;i++){ let x,z; do{ x=r()*2-1; z=r()*2-1; }while(!(Math.hypot(x,(z-.75)*1.6)<.25||(Math.abs(x)<.35&&z<.5&&z>-.3)||(Math.abs(Math.abs(x)-.15)<.1&&z<-.3)||(Math.abs(Math.abs(x)-.5)<.1&&z>-.1&&z<.45))); B2.push([x*1.2,z*1.2,r()*997]); }",r"""
    let n=0; for(const p of B2){ const on=((this.f*3+p[2])%997)<4.4; if(on) n++; dot(g,cam([p[0],0,p[1]]),on?7:3.2,on?'#ffd06a':'rgba(184,255,58,.8)'); }
    mono(g,'4440 potassium-40 decays a second inside you',cam([-2.3,0,1.35]),A,15); mono(g,'140 g of potassium · 0.0117% is K-40',cam([-2.3,0,-1.35]),B,13);
    """+TL('λN = 4440 per second in a 70 kg adult','a human figure made of dots, with gold flashes where potassium-40 decays (slowed)')+r"""
    return 'a human figure drawn in faint green dots with gold flashes popping all over it'; """]))

sp(n='12', slot=12, when=1977, who='out 5 · a battery', mode='decay', slug='plutonium-battery', name='A Battery That Glows', check='R.checkRTG()', zoom=1.35, blurb=B_,
   eli5="Space probes going far from the Sun can't use solar panels, because out there sunlight is too faint. So they carry a lump of a special radioactive material, plutonium-238, that stays hot all by itself, hot enough to glow red! Special parts turn that heat into electricity. The Voyager probes launched in 1977 still run on it today, almost fifty years later, out past the edge of the solar system, with about two-thirds of their fuel's heat left. The page shows the glowing fuel powering a probe.",
   grown="²³⁸Pu: T½ = 87.7 yr, 5.593 MeV alphas, all stopped in the oxide: P = λN·E = 568 W/kg of heat. Thermocouples convert about 6%. Voyager 1 and 2 (1977): after 49 years, in 2026, (½)^(49/87.7) = 67.9% of the heat remains (the electrical output falls faster as the thermocouples age). Plutonium-239's half-life gives 2 W/kg and is caught. The drawing shows a glowing pellet stack feeding a probe on its way out.",
   draw=DD(["",r"""
    for(let i=0;i<4;i++){ g.shadowColor='#ff5a2a'; g.shadowBlur=20+10*Math.sin(t*3+i); slab(g,cam,-1.9,-1.5,-.2,.2,-1+i*.32,-.75+i*.32,'#ff5a2a',.95); } g.shadowBlur=0;
    const x=.2+((t*.1)%1)*1.6; line(g,[cam([x-.3,0,0]),cam([x+.3,0,0])],'#dddddd',3); line(g,[cam([x,0,-.25]),cam([x,0,.25])],'#dddddd',3); dot(g,cam([x,0,.35]),6,'#ffffff');
    line(g,[cam([-1.5,0,-.2]),cam([x-.3,0,0])],'rgba(255,208,106,.6)',2);
    mono(g,'plutonium-238: 568 W of heat per kilogram',cam([-2.3,0,1.35]),A,15); mono(g,'Voyager, 1977 → 2026: 67.9% of the heat left',cam([-2.3,0,1.08]),B,13);
    """+TL('P = λN · 5.593 MeV = 568 W/kg','a stack of red-hot plutonium pellets wired to a probe heading out of the solar system')+r"""
    return 'four glowing red-orange pellets on the left wired by a gold line to a small white probe drifting right'; """]))

sp(n='13', slot=13, when=2024, who='out 6 · a nuclear clock', mode='decay', slug='thorium-nuclear-clock', name='A Clock Inside the Nucleus', check='R.checkThorium()', zoom=1.35, blurb=B_,
   eli5="The best clocks in the world tick using atoms: they count how fast electrons wiggle. But electrons are on the outside of the atom, so stray magnets and electric fields can nudge them. The nucleus, deep inside, is much better hidden. The trouble is that nuclei usually need gamma rays to wiggle, way too powerful for any laser. Thorium-229 is the one strange exception: it has a step so tiny a laser can reach it. In 2024, scientists finally did it. The page shows a laser tickling the thorium nucleus.",
   grown="²²⁹ᵐTh: an isomer only 8.355733 eV above the ground state (most nuclear levels are keV–MeV): λ = hc/E = 148.38 nm, vacuum ultraviolet. First laser excitation in 2024 (Tiedau et al.; Zhang et al. linked it to a strontium clock). A nuclear transition is screened by the electron cloud from external fields. Reading the energy as keV gives 0.15 nm, an X-ray, and is caught. The drawing shines a violet beam into a thorium nucleus that blinks between two states.",
   draw=DD(["",r"""
    const on=((t*.5)%1)>.5; NUCL(g,cam,[.6,0,0],229,.75,t,13); g.shadowColor='#c89aff'; g.shadowBlur=on?40:0; BALL(g,cam([.6,0,0]),on?18:6,on?'#c89aff':'#5a4a8a'); g.shadowBlur=0;
    const P=[]; for(let x=-2.3;x<=.1;x+=.01) P.push(cam([x,0,.08*Math.sin(x*30-t*10)])); line(g,P,'#c89aff',2.5);
    for(let i=0;i<20;i++){ const a=i*.314+t*.4; dot(g,cam([.6+1.3*Math.cos(a),0,1.3*Math.sin(a)]),3,'rgba(120,200,255,.6)'); }
    mono(g,'8.355733 eV · laser at 148.38 nm',cam([-2.3,0,1.35]),A,15); mono(g,'the electrons (blue) shield the clock from stray fields',cam([-2.3,0,-1.35]),B,13);
    """+TL('λ = hc / 8.355733 eV = 148.38 nm','a violet laser beam striking a thorium-229 nucleus that blinks between its two states, ringed by electrons')+r"""
    return 'a violet wavy beam hitting a ball of nucleons whose core blinks violet, circled by a ring of blue dots'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='decay', slug='critic-of-decay', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one rough estimate that says so. It throws out three ideas. 'Heating it up makes it fall apart faster': no, even an oven is far too gentle to touch the nucleus. 'An old atom is due to pop soon': no, an atom has no memory, and its chance of popping next second is the same whether it's brand new or billions of years old. And 'the alpha climbs over the wall': no, the wall is about seven times too high; it tunnels through. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 9; LIT the rest); claims tested by the pages' functions: accepted 'a person is radioactive' (page 11 re-run) and 'uranium-238 ends as lead' (page 7 re-run); rejected 'heating speeds decay' (kT at 1000 K is 2.0×10⁻⁸ of an alpha's energy, computed), 'an old nucleus is due' (the next-second chance at age 5 equals that at age 0, computed), 'alphas climb over the wall' (4.270 against 27.9 MeV). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('decay',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'decay has no memory',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: alpha tunnelling · weakest: the Earth’s heat (an estimated abundance)',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/decay_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv13=slot_svg
def slot_svg(slot, when, who): return _sv13(slot,when,who).replace('the nucleus','radioactivity')
