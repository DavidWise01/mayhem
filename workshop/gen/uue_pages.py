exec(open('/home/claude/mayhem/fast_pages.py',encoding='utf-8').read())
INK = INK.replace("kilonova:['#24063a','#b02ab8'],aurum:['#c8961a','#fff2b8']};","kilonova:['#24063a','#b02ab8'],aurum:['#c8961a','#fff2b8'],alkali:['#a07ae8','#f2e8ff'],beamline:['#081c2c','#2a7a9a']};")
INK = INK.replace("} else if(mode==='kilonova'){", "} else if(mode==='alkali'){ g.globalAlpha=.25; for(let i=0;i<14;i++){ const x=(i*163)%k2.w, y=k2.h*.85; const gr=g.createLinearGradient(x,y,x,y-160); gr.addColorStop(0,'#ff5a8a'); gr.addColorStop(1,'rgba(160,122,232,0)'); g.fillStyle=gr; g.beginPath(); g.moveTo(x-18,y); g.quadraticCurveTo(x,y-200,x+18,y); g.fill(); } } else if(mode==='beamline'){ g.globalAlpha=.22; g.strokeStyle='#7ad8ff'; g.lineWidth=2; for(let i=0;i<8;i++){ g.beginPath(); g.moveTo(0,k2.h*(.1+i*.11)); g.lineTo(k2.w,k2.h*(.12+i*.1)); g.stroke(); } for(let i=0;i<10;i++) g.strokeRect((i*131)%k2.w,(i*89)%k2.h,40,40); } else if(mode==='kilonova'){")
S = []
SLOTS = list(range(1,14))
def T(m): return ('#24104a','#8a1a5a') if m=='alkali' else (('#3a2600','#8a2a00') if m=='aurum' else ('#eaf6ff','#ffd06a'))
UV='#c89aff'; BL='#7ad8ff'
SIDE={1:'in',2:'in',3:'in',4:'in',5:'in',6:'in',7:'centre',8:'out',9:'out',10:'out',11:'out',12:'out',13:'out'}

sp(n='01', slot=1, when=1979, who='in 1 · the name', mode='alkali', slug='ununennium', name='Ununennium: One, One, Nine', check='R.checkName()', zoom=1.35,
   blurb="The name is built from its digits (IUPAC, 1979): 1-1-9 → un-un-enn + ium = ununennium, symbol Uue. The same rules give unbinilium (120) and gave ununoctium (118, now oganesson) and ununbium (112, now copernicium): a placeholder until the element is made and confirmed.",
   eli5="Element 119 doesn't have a real name yet, because nobody has made it. So scientists use a stand-in name built from its number, using old Latin and Greek counting words: 1 is 'un', 9 is 'enn'. So 1-1-9 becomes un-un-enn-ium: ununennium, with the short name Uue. When someone finally makes it and proves it, they get to give it a proper name. The page spins the three digits into the name.",
   grown="Roots nil, un, bi, tri, quad, pent, hex, sept, oct, enn; '-ium' suffix; 'nnn' → 'nn' and the final i of bi/tri dropped before '-ium' (IUPAC 1979). 119 → ununennium (Uue), 120 → unbinilium (Ubn). Without elision 112 becomes 'ununbiium' and is caught. The drawing turns three digit blocks 1, 1, 9 into their roots.",
   draw=D('alkali',["const R3=['un','un','enn'];",r"""
    for(let i=0;i<3;i++){ const x=-1.2+i*1.2, sp=Math.sin(t*1.5+i)*.3; slab(g,cam,x-.4,x+.4,-.3,.3,0,1.0,['#c89aff','#b07aff','#ff7aa8'][i],.9); mono(g,'119'[i],cam([x-.08,-.35,.75]),'#24104a',34); mono(g,R3[i],cam([x-.25,0,1.4+sp]),A,22); }
    mono(g,'+ ium = ununennium · Uue',cam([-1.6,0,-.5]),A,22);
    """+TL('1-1-9 → un-un-enn-ium','a placeholder name built from the digits, until the element is made and confirmed')+r"""
    return 'three 3D blocks with the digits 1, 1 and 9, each topped by its Latin-Greek root, spelling ununennium'; """]))

sp(n='02', slot=2, when=1869, who='in 2 · the place', mode='alkali', slug='eka-francium', name='Eka-Francium: The First of Row 8', check='R.checkPlace()', zoom=1.3,
   blurb="Filling by the n + l rule, 118 closes 7p and the 119th electron starts a new shell alone: 8s¹, the same shape as francium's 7s¹ above it. So 119 is the seventh alkali metal (eka-francium), the first element of period 8, and the lightest element not yet made.",
   eli5="The periodic table has seven rows, and the last one ends at 118. Element 119 would start row 8, all by itself, with one lonely electron in a brand-new shell. That makes it the cousin of lithium, sodium, potassium and the other 'alkali metals' in the first column, the ones that fizz in water. So it's nicknamed 'eka-francium', meaning 'the one below francium'. The page builds the table's first column with 119 waiting at the bottom.",
   grown="Madelung order (n + l, then n): after 7p (113–118) comes 8s; Z = 119 → 8s¹, Z = 87 → 7s¹ (group 1). Mendeleev used 'eka-' for predicted elements one place below a known one (1869–71). Filling by n alone ends 119 in 6d and is caught. The drawing stacks group 1 (H, Li, Na, K, Rb, Cs, Fr) as glowing towers with 119 as a pulsing, unmade eighth.",
   draw=D('alkali',["const G1=['H','Li','Na','K','Rb','Cs','Fr','119'];",r"""
    G1.forEach((e,i)=>{ const z=1.6-i*.42, last=i===7; slab(g,cam,-.3,.3,-.3,.3,z-.18,z+.18,last?'rgba(255,122,168,'+(.4+.35*Math.sin(t*4)).toFixed(2)+')':'#b07aff',.9); mono(g,e+(i===7?' (unmade) · 8s¹':''),cam([.45,0,z]),A,15); });
    for(let k=1;k<6;k++) slab(g,cam,-.3+k*.62,.3+k*.62,-.3,.3,1.6-7*.42-.18,1.6-7*.42+.18,'rgba(160,122,232,.15)',.5);
    """+TL('119 = 8s¹: an alkali metal, first of row 8','group 1 from hydrogen to francium · the pink cell at the bottom is 119, never made')+r"""
    return 'the alkali-metal column stacked in 3D from hydrogen to francium, with a pulsing pink cell for element 119 at the bottom opening row 8'; """]))

sp(n='03', slot=3, when=2018, who='in 3 · the recipe', mode='beamline', slug='fusion-recipe', name='The Recipe: Curium Plus Vanadium', check='R.checkRecipe()', zoom=1.35,
   blurb="Fusion recipes that sum to 119: Cm-248 + V-51 (96 + 23), Bk-249 + Ti-50 (97 + 22), Es-254 + Ca-48 (99 + 20). The compound nucleus is hot and must boil off 3 or 4 neutrons to survive, leaving 119 at A ≈ 295–296; curium + vanadium has been running at RIKEN since 2018.",
   eli5="To make element 119 you smash two atoms together so hard they stick: their protons add up. Curium has 96 protons and vanadium has 23, and 96 + 23 = 119! The new blob is so hot it has to throw off 3 or 4 neutrons to calm down, like steam off a kettle. A lab in Japan has been doing exactly this since 2018, firing vanadium at curium, and hasn't caught one yet. The page fires the beam and boils off the neutrons.",
   grown="Z: 96 + 23 = 97 + 22 = 99 + 20 = 119; compound A = 299, 299, 302; 3n/4n channels → ²⁹⁶/²⁹⁵119. RIKEN (SRILAC + GARIS-III) has run ²⁴⁸Cm + ⁵¹V since 2018 (search confirmed); no atom reported. Cm-248 + Ti-50 sums to 118 and is caught. The drawing fires a vanadium nucleus into a curium target, fuses them, and boils four neutrons off.",
   draw=D('beamline',["",r"""
    const u=(this.f%360)/360; BALL(g,cam([0,0,0]),34,'#c8962a'); mono(g,'Cm-248 (96)',cam([-.5,0,.7]),A,14);
    if(u<.5){ const x=-2.4+u*2*2.1; BALL(g,cam([x,0,0]),18,'#7ad8ff'); mono(g,'V-51 (23)',cam([x-.3,0,.5]),A,13); }
    else { const s=(u-.5)*2; g.shadowColor='#fff'; g.shadowBlur=30*(1-s); BALL(g,cam([0,0,0]),38,'#ff7aa8'); g.shadowBlur=0; mono(g,'119*',cam([-.2,0,.8]),A,18); for(let i=0;i<4;i++){ const a=i*1.571+.4; BALL(g,cam([s*1.5*Math.cos(a),s*1.5*Math.sin(a),s*.6]),6,'#d8d8e8'); } }
    """+TL('Cm-248 + V-51 → 299-119* → 295-119 + 4n','96 + 23 = 119 · the hot compound boils off neutrons (grey) · running at RIKEN since 2018')+r"""
    return 'a vanadium nucleus fired into a curium target, fusing into a pink compound nucleus that boils off four neutrons'; """]))

sp(n='04', slot=4, when=1977, who='in 4 · the barrier', mode='beamline', slug='coulomb-barrier', name='The Wall Between Them: About 227 MeV', check='R.checkBarrier()', zoom=1.35,
   blurb="Vanadium (23 protons) and curium (96) repel with 1.44·Z₁Z₂/R MeV. At touching distance (R ≈ 14.0 fm) the barrier is 227 MeV in the centre-of-mass frame, 274 MeV for the beam in the lab (AMBER: a touching-sphere estimate).",
   eli5="Both atoms have positive centres, and positive pushes positive away, really hard, because curium has 96 protons and vanadium 23. To make them touch, the beam has to be fired at enormous speed: about 227 million electron-volts of push to get over the wall. Too slow, it bounces off; too fast, the blob is too hot and blows apart. The page draws the wall as a hill and rolls vanadium up it.",
   grown="E_C = 1.44 MeV·fm · Z₁Z₂/R, R = 1.2(51^⅓ + 248^⅓) + 2.0 = 14.0 fm → 227 MeV (CM); lab = E_CM·(A₁ + A₂)/A₂ = 274 MeV. Without the 2 fm skin and with A^½ radii it comes out at 531 MeV and is caught. The drawing builds the Coulomb hill around curium with a vanadium rolling up to the touching point.",
   draw=D('beamline',["",r"""
    const P=[]; for(let x=-2.4;x<=2.4;x+=.06){ const r=Math.abs(x)+.01, h=r<.7?-.8:1.6*.7/r; P.push([x,Math.min(h,1.6)]); } for(const y of [-.5,-.25,0,.25,.5]) line(g,P.map(([x,h])=>cam([x,y,h*.8])),'#7ad8ff',y===0?4:1.5,.7);
    BALL(g,cam([0,0,-.5]),26,'#c8962a'); const u=(this.f%300)/300, x=-2.3+Math.min(u*1.6,1)*1.6, h=Math.min(1.6,1.6*.7/Math.max(.7,Math.abs(x))); BALL(g,cam([x,0,h*.8+.1]),12,'#7ad8ff'); line(g,[cam([-.7,0,1.3]),cam([.7,0,1.3])],'#ffd06a',2,.6); mono(g,'227 MeV',cam([.75,0,1.35]),A,14);
    """+TL('Coulomb barrier ≈ 227 MeV (CM), 274 MeV in the lab','cyan: the vanadium climbing the repulsion hill around curium (gold) · AMBER: a touching-sphere estimate')+r"""
    return 'a 3D Coulomb hill around curium with a vanadium nucleus climbing toward the 227 MeV touching point'; """]))

sp(n='05', slot=5, when=2018, who='in 5 · the rate', mode='beamline', slug='one-atom-in-153-days', name='One Atom Every 153 Days', check='R.checkRate()', zoom=1.35,
   blurb="With a cross-section of 10 femtobarns, a beam of 1 particle-microampere (6.24×10¹² ions/s) on 0.5 mg/cm² of curium (1.21×10¹⁸ atoms/cm²) makes one atom of 119 every 153 days of beam, about two a year if everything works (AMBER: the cross-section is predicted).",
   eli5="Here's why nobody has made 119 yet: it's incredibly rare. Trillions of vanadium atoms hit the target every second, and almost all of them just bounce off or make something else. The chance of making 119 is so tiny that, with a strong beam running day and night, you'd expect about one atom in 5 months. And if the chance is ten times smaller than hoped, you'd wait four years! The page runs the beam and counts the days, with a rare flash.",
   grown="Rate = I·n_t·σ = 6.24×10¹² s⁻¹ × 1.21×10¹⁸ cm⁻² × 10⁻³⁸ cm² = 7.6×10⁻⁸ s⁻¹ → 153 days per atom (σ = 10 fb, the predicted upper range; reported estimates are 'probably below 10 fb'). At σ = 1 fb: 4.2 years. Taking 1,000 fb gives 2 days and is caught. The drawing streams ions into a target with a day counter and one flash per 153 days.",
   draw=D('beamline',["const r=R.lcg(5); let BM=[];",r"""
    for(let i=0;i<6;i++) BM.push({x:-2.4,y:(r()-.5)*.3,z:(r()-.5)*.3}); BM=BM.filter(b=>(b.x+=.12)<.6); for(const b of BM) dot(g,cam([b.x,b.y,b.z]),2,'#7ad8ff');
    slab(g,cam,.6,.7,-.6,.6,-.6,.6,'#c8962a',.8); const day=Math.floor((this.f%459)/3); if(day>=150){ g.shadowColor='#ff7aa8'; g.shadowBlur=40; BALL(g,cam([.65,0,0]),14,'#ff7aa8'); g.shadowBlur=0; mono(g,'one 119!',cam([.8,0,.4]),A,16); }
    """+TL("day '+day+' of 153 · 6.24 trillion ions a second","cyan: the vanadium beam · gold: the curium target · pink flash: one atom of 119, if σ = 10 fb (AMBER)")+r"""
    return 'a beam of vanadium ions streaming into a curium target while a day counter climbs to 153 and a single pink atom flashes'; """]))

sp(n='06', slot=6, when=2012, who='in 6 · the target fades', mode='beamline', slug='berkelium-clock', name='The Target Fades: Berkelium Turns to Californium', check='R.checkTarget()', zoom=1.35,
   blurb="The berkelium-249 route has a clock running against it: half-life 327.2 days, so after a year of beam only 46.2% of the target is still berkelium; the rest has become californium (element 98), which with titanium-50 makes 120 instead: one target, two searches.",
   eli5="Another way to make 119 uses a target of berkelium, element 97. But berkelium is itself wobbly: every 327 days half of it turns into californium, element 98. So during a year of trying, more than half of your target changes into something else! The clever part: californium plus titanium makes element 120. So the same target hunts for both 119 and 120 at once. The page shows the target changing colour as the year goes by.",
   grown="N(t)/N₀ = 2^(−t/327.2 d): 365 d → 46.2%; ²⁴⁹Bk →β⁻ ²⁴⁹Cf. The 2012 GSI search used this to look for 119 (Bk + Ti) and 120 (Cf + Ti) together (search result). A 33-day half-life leaves 0.0% and is caught. The drawing fills a target disc with berkelium atoms that turn to californium at the measured rate through one year.",
   draw=D('beamline',["const r=R.lcg(6); const At=[...Array(120)].map(()=>{ const a=r()*6.28, rr=Math.sqrt(r())*1.2; return {x:rr*Math.cos(a),y:rr*Math.sin(a),t:-Math.log(r())*327.2/Math.LN2}; });",r"""
    const day=(this.f%730)/2; let bk=0; for(const a of At){ const isBk=a.t>day; if(isBk) bk++; BALL(g,cam([a.x,a.y,0]),6,isBk?'#c8962a':'#7aff9a'); }
    """+TL("day '+day.toFixed(0)+' · berkelium left: '+(bk/120*100).toFixed(0)+'% (half-life 327 days)","gold: berkelium-249 (+Ti-50 → 119) · green: californium-249 (+Ti-50 → 120) · one target, two searches")+r"""
    return 'a target disc of berkelium atoms (gold) turning one by one into californium (green) over a year'; """]))

sp(n='07', slot=7, when=1928, who='CENTRE · 119 itself', mode='alkali', slug='relativity-squeeze', name='The Centre: Relativity Squeezes 119', check='R.checkRelativity()', zoom=1.3,
   blurb="In a 119-proton atom the innermost electron moves at about 0.868 of light speed, so its mass grows by γ = 2.02 (francium 1.29, caesium 1.09) and its orbit shrinks by about half, pulling every s-orbital in. That is why the alkali trend already reverses at francium (4.07 eV vs caesium 3.89, measured) and why 119 is predicted to hold its outer electron harder still (about 4.8 eV, AMBER): heavier, but less reactive.",
   eli5="This is the middle of your 6-1-6. In element 119, the innermost electrons zoom around so fast, almost 9/10 of the speed of light, that something strange happens: they get heavier, about twice as heavy, and their orbits shrink. That squeezes the outer electron in closer too. So instead of being the wildest, most explosive alkali metal, like you'd expect, 119 is predicted to be calmer than francium and caesium! Einstein's relativity changes chemistry. The page shows the inner orbit shrinking as the speed goes up.",
   grown="v/c ≈ Zα for 1s: 119/137.036 = 0.868; γ = (1 − (Zα)²)^(−½) = 2.02 (Fr 1.29, Cs 1.09). Measured first ionisation: Cs 3.894 eV, Fr 4.073 eV (the reversal); 119 predicted ≈ 4.8 eV from relativistic coupled-cluster work (AMBER, others' calculation). Dirac's equation, 1928. With relativity off γ = 1 and the check fails. The drawing shrinks the 1s orbit as Z climbs from 55 to 119, with ionisation bars for Cs, Fr, 119.",
   draw=D('alkali',["",r"""
    const Z=55+((this.f%600)/600)*64, x=Z*"""+str(1/137.035999)+r""", gm=1/Math.sqrt(1-x*x), r1=.9/gm, r8=1.7-(gm-1)*.25;
    BALL(g,cam([0,0,0]),16,'#ff7aa8'); const ring=(r,c,w)=>{ const P=[]; for(let a=0;a<=6.3;a+=.1) P.push(cam([r*Math.cos(a),r*Math.sin(a),0])); line(g,P,c,w); }; ring(r1,'#ff5a8a',4); ring(r8,'#7a5ad8',2);
    BALL(g,cam([r1*Math.cos(t*8),r1*Math.sin(t*8),0]),7,'#ff5a8a'); BALL(g,cam([r8*Math.cos(t*2),r8*Math.sin(t*2),0]),8,'#ffd06a');
    for(const [l,v,i] of [['Cs',3.894,0],['Fr',4.073,1],['119 (pred.)',4.8,2]]){ slab(g,cam,1.9,2.2,-.9+i*.6,-.6+i*.6,0,v*.3,i===2?'rgba(255,122,168,.7)':'#b07aff',.9); mono(g,l+' '+v,cam([2.25,-.75+i*.6,v*.3+.1]),A,12); }
    """+TL("Z = '+Z.toFixed(0)+' · inner electron at '+x.toFixed(2)+' c · γ = '+gm.toFixed(2)+'","pink: the 1s orbit shrinking as Z grows · gold: the outer electron · bars: ionisation energy (119 predicted, AMBER)")+r"""
    return 'an atom whose innermost orbit shrinks as the nuclear charge climbs toward 119, with ionisation bars for caesium, francium and predicted 119'; """]))

sp(n='08', slot=8, when=2010, who='out 1 · the proof', mode='beamline', slug='alpha-chain', name='Proved by Its Descendants', check='R.checkChain()', zoom=1.3,
   blurb="One atom is seen by its descendants: 295-119 → α → 291-Ts → α → 287-Mc → α → 283-Nh → α → 279-Rg → α → 275-Mt, each step −4 in mass and −2 in charge, timed in microseconds to seconds. When the chain lands on nuclei already known, the parent is proved.",
   eli5="Even if someone makes an atom of 119, it lasts only a split second. So how would anyone know? By watching what it turns into! It spits out a helium bit and becomes element 117, which spits out another and becomes 115, then 113, and so on, like a staircase going down two steps at a time. When the staircase reaches atoms scientists already know, like moscovium and nihonium, they can trace it back up and say: that was 119! The page walks the staircase down.",
   grown="α: (A, Z) → (A − 4, Z − 2): 295/119 → 291/117 → 287/115 → 283/113 → 279/111 → 275/109. ²⁸⁷Mc and ²⁸³Nh are known (tennessine was confirmed in 2010 with a Bk-249 target). An alpha removing one proton gives 118, 117, … and is caught. The drawing drops a nucleus down the Z staircase, an alpha flying off at each step.",
   draw=D('beamline',["const CH=[[295,119,'119'],[291,117,'Ts'],[287,115,'Mc'],[283,113,'Nh'],[279,111,'Rg'],[275,109,'Mt']];",r"""
    const k=Math.floor((this.f%540)/90); CH.forEach(([a,z,l],i)=>{ const x=-2.2+i*.88, h=(z-105)*.12; slab(g,cam,x-.25,x+.25,-.25,.25,0,h,i<=k?(i>=2?'#7aff9a':'#ff7aa8'):'rgba(120,200,255,.25)',.9); mono(g,l+'-'+a,cam([x-.3,0,h+.2]),A,13); });
    const [a,z]=CH[Math.min(k,5)], x=-2.2+Math.min(k,5)*.88, h=(z-105)*.12; BALL(g,cam([x,0,h+.1]),11,'#ffffff'); const s=((this.f%90)/90); if(k<5) BALL(g,cam([x+s*.6,s*.8,h+s*.8]),6,'#ffd06a');
    """+TL('295-119 → Ts → Mc → Nh → Rg → Mt','each step: an alpha (gold) flies off, −4 mass, −2 charge · green: nuclei already known, which prove the parent')+r"""
    return 'a staircase of six nuclei from 119 down to meitnerium, a white nucleus stepping down as gold alphas fly off; known nuclei turn green'; """]))

sp(n='09', slot=9, when=2024, who='out 2 · 120', mode='alkali', slug='unbinilium', name='One More: Element 120', check='R.checkNext120()', zoom=1.35,
   blurb="Past the centre, 120 (unbinilium) adds the second 8s electron, 8s², an alkaline-earth metal under radium. Its recipes Cf-249 + Ti-50 and Cm-248 + Cr-54 also sum to 120, and Berkeley's titanium-50 beam was tuned for it after making livermorium with a titanium beam in 2024.",
   eli5="After 119 comes 120, with two electrons in that new outer shell. That makes it a cousin of calcium and radium in the second column. To make it, you could fire titanium (22) at californium (98), and 22 + 98 = 120. A lab in California has been getting ready to try, after showing in 2024 that a titanium beam can make heavy elements. The race is on for both 119 and 120! The page fills the new shell with two electrons.",
   grown="Z = 120: 8s² (Madelung), group 2 below radium. ²⁴⁹Cf + ⁵⁰Ti (98 + 22) and ²⁴⁸Cm + ⁵⁴Cr (96 + 24) both give 120. Berkeley made ²⁹⁰Lv with a ⁵⁰Ti beam in 2024 (reported; a source, not a computation: see the critic). Cf-249 + V-51 sums to 121 and is caught. The drawing builds an atom of 120 with two outer 8s electrons orbiting outside a closed oganesson core.",
   draw=D('alkali',["",r"""
    BALL(g,cam([0,0,0]),26,'#ff7aa8'); for(let i=0;i<5;i++){ const P=[]; const r=.45+i*.22; for(let a=0;a<=6.3;a+=.15) P.push(cam([r*Math.cos(a),r*Math.sin(a)*.4,r*Math.sin(a)*.6])); line(g,P,'#b07aff',1.5,.5); }
    for(const k of [0,1]){ const a=t*2+k*3.14; BALL(g,cam([1.8*Math.cos(a),1.8*Math.sin(a)*.4,1.8*Math.sin(a)*.6]),9,'#ffd06a'); }
    mono(g,'[Og] core',cam([-.3,0,.4]),A,14); mono(g,'8s²',cam([1.9,0,.3]),A,16);
    """+TL('120: [Og] 8s², under radium','Cf-249 + Ti-50 = 120 · Cm-248 + Cr-54 = 120 · two gold electrons in the new shell')+r"""
    return 'an atom of element 120: a closed oganesson core with two gold electrons orbiting in the new 8s shell'; """]))

sp(n='10', slot=10, when=1969, who='out 3 · period 8', mode='alkali', slug='fifty-elements', name='Period 8: Fifty Elements and the g-Block', check='R.checkPeriod8()', zoom=1.3,
   blurb="Period 8 by the n + l rule: 8s (2) + 5g (18, the first g-block, never seen) + 6f (14) + 7d (10) + 8p (6) = 50 elements, 119 to 168. Relativity is expected to scramble this order past 120 (AMBER), so nobody yet knows what the bottom of the table looks like.",
   eli5="Row 8 of the table would be enormous: 50 elements, from 119 all the way to 168! It would even include a brand-new kind of block, the g-block, with 18 elements, a shape of electron cloud that no atom has ever used. But the speed-of-light effects from the middle page are so strong down there that the neat pattern probably falls apart, so nobody really knows what row 8 looks like. The page stacks the five blocks of row 8.",
   grown="Σ 2(2l+1) over 8s, 5g, 6f, 7d, 8p = 2 + 18 + 14 + 10 + 6 = 50 (Z 119–168). Seaborg's extended table, 1969; Dirac–Fock calculations disagree with Madelung past Z ≈ 121 (AMBER). Taking the g-block as l = 5 gives 54 and is caught. The drawing raises the five sub-blocks of row 8 as 3D slabs of 2, 18, 14, 10 and 6 cells.",
   draw=D('alkali',["const BLK=[['8s',2,'#ff7aa8'],['5g',18,'#ffd06a'],['6f',14,'#b07aff'],['7d',10,'#7a8aff'],['8p',6,'#7ad8ff']];",r"""
    let x=-2.6; BLK.forEach(([l,n,c],i)=>{ for(let k=0;k<n;k++){ const xx=x+k*.1; slab(g,cam,xx,xx+.09,-.2,.2,0,.15+(i===1?.15*Math.sin(t*3+k*.4)+.15:0),c,.9); } mono(g,l+' ('+n+')',cam([x,0,.6]),A,13); x+=n*.1+.15; });
    """+TL('row 8: 2 + 18 + 14 + 10 + 6 = 50 elements (119–168)','gold, rising: the 5g block, 18 wide, a shape no atom has ever used · AMBER past 120')+r"""
    return 'row 8 as five 3D blocks of 2, 18, 14, 10 and 6 cells, the gold 18-wide g-block rippling'; """]))

sp(n='11', slot=11, when=1928, who='out 4 · the Dirac limit', mode='beamline', slug='dirac-limit', name='Where the Electron Runs Out of Room: 137', check='R.checkDirac()', zoom=1.35,
   blurb="The innermost electron of 119 is bound by mc²(1 − √(1 − (Zα)²)) = 257.6 keV (Dirac), a third more than the non-relativistic 192.7 keV. The square root turns imaginary at Z = 1/α = 137.036; with a finite nucleus the 1s level dives into negative energy near Z ≈ 173: the electrons' own end of the table.",
   eli5="How tightly is the innermost electron of 119 held? The old simple formula says 193 units, but the speed-of-light correct one says 258: a third tighter! And that correct formula has a surprise: at 137 protons it breaks, giving an impossible answer, as if the electron runs out of room. Real nuclei have some size, which pushes the breaking point to about 173. Past that, the table might simply end. The page draws both formulas side by side, the correct one shooting up near 137.",
   grown="E_b(1s) = m_ec²[1 − √(1 − (Zα)²)] = 257.6 keV at Z = 119 vs Bohr 13.6057 eV·Z² = 192.7 keV. Point-nucleus breakdown at Zα = 1 (Z = 137.036); finite-size 'supercritical' Z ≈ 173 (quoted, not computed: see the critic). Dirac, 1928. The Bohr formula is the planted fault. The drawing plots both binding curves from Z = 1 to 137 in 3D, marking 119.",
   draw=D('beamline',["const a="+str(1/137.035999)+r"""; const P=[],Q=[]; for(let Z=1;Z<=137;Z+=2){ const x=Z*a; P.push([Z,510.999*(1-Math.sqrt(Math.max(0,1-x*x)))]); Q.push([Z,13.6057e-3*Z*Z]); }""",r"""
    const X=z=>-2.4+z/140*4.8, Yv=e=>-1.2+e/520*2.6; line(g,P.map(([z,e])=>cam([X(z),0,Yv(e)])),'#ff7aa8',5); line(g,Q.map(([z,e])=>cam([X(z),.3,Yv(e)])),'#7ad8ff',4);
    line(g,[cam([X(137),0,-1.2]),cam([X(137),0,1.5])],'#ffffff',2,.6); mono(g,'Z = 137',cam([X(137)-.2,0,1.6]),A,13); const e=257.6; BALL(g,cam([X(119),0,Yv(e)]),10,'#ffd06a'); mono(g,'119: 257.6 keV',cam([X(119)-.6,0,Yv(e)+.25]),A,14);
    """+TL('119: 257.6 keV (Dirac) vs 192.7 keV (Bohr)','pink: Dirac · cyan: Bohr · the Dirac curve stops at Z = 137, where the point-nucleus formula breaks')+r"""
    return 'two binding-energy curves against nuclear charge: the Dirac curve (pink) climbing steeply to stop at 137 above the Bohr curve (cyan), with 119 marked in gold'; """]))

sp(n='12', slot=12, when=1939, who='out 5 · held by shells', mode='beamline', slug='drop-at-96', name='As a Drop, 96% of the Way to Splitting', check='R.checkFissility()', zoom=1.35,
   blurb="As a liquid drop, 295-119 sits at x = (Z²/A)/(2a_S/a_C) = 0.959: 96% of the way to having no fission barrier at all. Whatever lets it live microseconds or more is its closed shells, not the drop.",
   eli5="If element 119's centre were just a drop of liquid, it would be 96% of the way to bursting all by itself. A drop that close to the edge should fall apart almost instantly. The only reason heavy atoms like this last even a tiny fraction of a second is their full floors (the shells from before) acting like scaffolding. The page wobbles a drop right at the edge with its danger bar nearly full.",
   grown="x = (119²/295)/(2·17.8/0.711) = 48.0/50.07 = 0.959 (same drop as v0+69–71). Halving a_C gives 0.479 and is caught. The drawing wobbles a stretched drop with a fissility bar at 0.959 against the red x = 1 line.",
   draw=D('beamline',["",r"""
    const s=1+.25*(.5+.5*Math.sin(t*4)); for(let i=0;i<60;i++){ const u=i/60*6.2832; for(let k=0;k<12;k++){ const v=k/11*3.1416, w=1-.35*(s-1)/.25*Math.exp(-(Math.cos(v)**2)/.05); const p=[.7*s*Math.cos(v),.55*Math.sin(v)*w*Math.cos(u)/Math.sqrt(s),.55*Math.sin(v)*w*Math.sin(u)/Math.sqrt(s)]; if(i%3===0&&k%2===0) dot(g,cam(p),3,'#ff7aa8'); } }
    slab(g,cam,1.6,1.9,-.15,.15,-1,-1+.959*2,'#ff7aa8',.95); line(g,[cam([1.5,0,1]),cam([2.0,0,1])],'#ff3a3a',3); mono(g,'x = 1',cam([2.05,0,1]),'#ff9a9a',13); mono(g,'0.959',cam([2.0,0,.95-.1]),A,14);
    """+TL('295-119 as a drop: x = 0.959','a drop wobbling at the edge · only closed shells give it any life at all')+r"""
    return 'a pink drop of nuclear matter wobbling and necking, beside a fissility bar at 0.959 just under the red x = 1 line'; """]))

sp(n='13', slot=13, when=2006, who='out 6 · 8 short of the island', mode='beamline', slug='eight-short', name='Eight Neutrons Short of the Island', check='R.checkIsland()', zoom=1.3,
   blurb="The reachable isotope 295-119 has 176 neutrons, the same as oganesson-294, the heaviest nucleus ever made. The island of stability is predicted at 184, so 119 lands 8 neutrons short: every fusion recipe with today's stable beams and targets is too neutron-poor to reach the island.",
   eli5="Remember the island of stability, where super-heavy atoms might live much longer? It needs 184 neutrons. The best recipe for 119 gives only 176, which is 8 short, the same as element 118, the heaviest atom ever made. Our beams and targets just don't have enough neutrons to land on the island. It's like trying to build a tower with a box that's always 8 bricks short. The page shows 119 stuck 8 steps from the island.",
   grown="N(²⁹⁵119) = 176 = N(²⁹⁴Og) (made at Dubna, 2002–2006); island N = 184 → 8 short. Neutron-richer beams or targets (radioactive, or multinucleon transfer) would be needed. Taking N = 184 as already reached is caught. The drawing plots the heaviest known nuclei on the N–Z plane, 119 at N = 176, the island glowing at 184, and an 8-step gap.",
   draw=D('beamline',["const K=[[288,114],[289,114],[290,116],[293,116],[294,117],[294,118],[295,119]];",r"""
    const X=n=>-2.4+(n-168)/20*4.8, Y=z=>-1.4+(z-110)/14*2.8; fill(g,[cam([-2.4,-1.4,0]),cam([2.4,-1.4,0]),cam([2.4,1.4,0]),cam([-2.4,1.4,0])],'#0a2a3a',.6);
    K.forEach(([a,z],i)=>{ const n=a-z, last=i===K.length-1; slab(g,cam,X(n)-.09,X(n)+.09,Y(z)-.09,Y(z)+.09,0,last?.5:.25,last?'#ff7aa8':'#7ad8ff',.95); });
    g.shadowColor='#ffd06a'; g.shadowBlur=30; BALL(g,cam([X(184),Y(114),.4]),16,'#ffd06a'); g.shadowBlur=0; mono(g,'island N 184',cam([X(184)-.4,Y(114),.75]),A,13);
    for(let k=0;k<8;k++){ const u=((this.f/20+k)%8)/8; dot(g,cam([X(176+u*8),Y(119-u*5),.3]),3,'#ffffff'); } mono(g,'119 at N 176: 8 short',cam([X(176)-.6,Y(119)+.2,.7]),A,13);
    """+TL('295-119: N = 176, the island needs 184','cyan: the heaviest nuclei made · pink: 119 · gold: the island, 8 neutrons away')+r"""
    return 'the heaviest nuclei on a proton–neutron chart, with 119 in pink at 176 neutrons and the gold island eight steps away'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='beamline', slug='critic-of-all', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3,
   blurb="The critic re-proves all 13, then stamps them: 9 LIT, 4 AMBER, 0 DEAD. The weakest link is page 5 (everything rests on a predicted cross-section), the strongest page 11 (exact Dirac arithmetic). Given five claims, it accepts the 2 the pages prove and rejects 3: \"119 has been made\", \"119 is a noble gas\", \"295-119 is doubly magic\". Then a blind colony, and the ledger.",
   eli5="This last page is the grumpy judge. It checks all thirteen pages again, then says honestly how strong each one is: nine are solid (LIT), four rest partly on guesses (AMBER), none are wrong. It says which page is weakest (how often 119 gets made depends on a guess) and which is strongest (the speed-of-light maths is exact). Then we test the judge: we give it five statements, three of them false. If it lets a false one through, the page breaks. It catches all three! Then, like always, the page re-checks every page this world has ever built.",
   grown="Critic: re-runs the 13 checks; stamps from a written audit (LIT 1, 2, 3, 6, 8, 9, 11, 12, 13; AMBER 4, 5, 7, 10); claims tested against the pages' own functions: accepted '119 starts period 8 in 8s' and 'Dirac binds tighter than Bohr'; rejected '119 has been made', '119 is a noble gas', '295-119 is doubly magic'. A critic with its tests switched off passes all five and is caught. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out as 6 | 1 | 6 with their stamps and the five claims judged beneath.",
   draw=D('beamline',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], h=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,h,st==='LIT'?'#7aff9a':'#ffb03a',.95); if(side===1){ g.shadowColor='#ff7aa8'; g.shadowBlur=20; slab(g,cam,x-.18,x+.18,-.18,.18,0,.9,'#ff7aa8',.95); g.shadowBlur=0; } mono(g,String(i+1),cam([x-.05,0,(side===1?.9:h)+.15]),A,12); }
    mono(g,'6 in',cam([-1.6,-.4,0]),B,13); mono(g,'centre',cam([-.2,-.4,0]),B,13); mono(g,'6 out',cam([1.0,-.4,0]),B,13);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.09,k2.h*(.64+i*.05)); } });
    txt(g,'the critic: 9 LIT · 4 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'green: LIT · amber: AMBER · pink: the centre (relativity) · weakest: page 5 · strongest: page 11',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six with green LIT and amber AMBER stamps and the pink centre, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
ART = ART.replace("const P={kilonova:","const P={alkali:['#f2e8ff','#a07ae8','#24104a'],beamline:['#2a7a9a','#081c2c','#040e18'],kilonova:")
ART = ART.replace("||kind==='kilonova'||kind==='aurum'){","||kind==='kilonova'||kind==='aurum'||kind==='alkali'||kind==='beamline'){")
assert "alkali:['#f2e8ff'" in ART and "kind==='beamline'" in ART

def slot_svg(slot, when, who):
    W=620; H=96; x0=40; cw=32
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="%s">'%(W,H,('six in, the centre, six out, and the critic' if slot is None else who))]
    xs=[]; x=x0
    for k in range(1,14):
        if k==7: x+=12
        xs.append(x); x+=cw+(12 if k==7 else 4)
    for k in range(1,14):
        on=(slot is None) or (k==slot); c='#ff7aa8' if k==7 else ('#a07ae8' if k<7 else '#2a7a9a')
        s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" opacity="%s"/>'%(xs[k-1],28 if k==7 else 34,cw,36 if k==7 else 24,c,'1' if on else '.35'))
        s.append('<text x="%d" y="%d" font-size="11" font-family="Courier New,monospace" text-anchor="middle" fill="#ffffff">%d</text>'%(xs[k-1]+cw//2,50,k))
    xc=xs[-1]+cw+18; s.append('<rect x="%d" y="30" width="%d" height="32" fill="#081c2c" opacity="%s"/><text x="%d" y="50" font-size="11" font-family="Courier New,monospace" text-anchor="middle" fill="#ffd06a">critic</text>'%(xc,56,'1' if slot is None else '.35',xc+28))
    s.append('<text x="%d" y="88" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#24104a">%s</text>'%(W//2,(who if slot else '{{ 6 × 1 × 6 }} + 1 critic of all · element 119')))
    s.append('</svg>'); return ''.join(s)
