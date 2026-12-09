exec(open('/home/claude/mayhem/nu_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("nu:['#040a10','#2a5a7a']};","nu:['#040a10','#2a5a7a'],dm:['#06040c','#3a2a5a']};")
INK = INK.replace("} else if(mode==='nu'){", "} else if(mode==='dm'){ g.globalAlpha=.08; for(let i=0;i<5;i++){ const cx=(i*211.7)%k2.w, cy=(i*137.3)%k2.h; g.strokeStyle='#9a7aff'; g.beginPath(); g.arc(cx,cy,40+i*23,0,6.283); g.stroke(); } } else if(mode==='nu'){",1)
assert INK!=_o and "mode==='dm'" in INK
ART = ART.replace("const P={nu:","const P={dm:['#1a1230','#06040c','#030206'],nu:")
ART = ART.replace("||kind==='nu'){","||kind==='nu'||kind==='dm'){")
assert "dm:['#1a1230'" in ART and "kind==='dm'" in ART
def DD(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('dm',["const DMC='#9a7aff',ATC='#ffd27a',GSC='#ff7a7a';"+b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+GX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1933, who='in 1 · Zwicky', mode='dm', slug='zwicky-coma-cluster', name='Too Fast to Hold Together', check='R.checkZwicky()', zoom=1.35, blurb=B_,
   eli5="In 1933 Fritz Zwicky measured how fast galaxies were zooming around inside a giant swarm called the Coma cluster. Think of children on a merry-go-round: spin it too fast and they fly off, unless something holds them on. The galaxies were moving about a thousand kilometres every second, far too fast for the gravity of everything he could see to hold them. Something invisible, with lots of mass, had to be holding the swarm together. He called it dark matter. The page swarms the galaxies with the speed they'd need and the speed they really have.",
   grown="Zwicky (1933): 800 galaxies of the visible kind should move at about 80 km/s; he measured about 1000 km/s; mass needed scales with speed squared, (1000/80)² = 156; he wrote that dark matter was about 400 times denser than luminous (about 50 with today’s distances). Setting the observed speed to 80 km/s is caught. The drawing swarms galaxies at both speeds.",
   draw=DD(["",r"""
    for(const [cx,sp,col,l] of [[-1.1,.25,ATC,'visible mass alone: ~80 km/s'],[1.1,1,GSC,'measured: ~1000 km/s']]){ for(let i=0;i<16;i++){ const a=t*sp*(1+(i%5)*.2)+i*.39, r=.2+((i*37)%16)/16*.6; BALL(g,cam([cx+r*Math.cos(a),0,.1+r*Math.sin(a)*.8]),4,col); } mono(g,l,cam([cx-.85,0,-.95]),col,12); }
    mono(g,'mass needed ∝ speed²: (1000/80)² = 156',cam([-2.1,0,-1.25]),A,13); TOPL(g,'the Coma cluster, 1933',cam([-2.3,0,1.35]),B,13);
    """+TL('Zwicky 1933: (1000/80)² = 156× the visible mass','two swarms of galaxies: the slow one visible mass could hold (gold), and the fast one measured (red)')+r"""
    return 'two swarms of dots, a slow gold one on the left and a fast red one on the right'; """]))

sp(n='02', slot=2, when=1975, who='in 2 · Rubin', mode='dm', slug='rubin-flat-rotation', name='The Edges Spin Too Fast', check='R.checkRubin()', zoom=1.35, blurb=B_,
   eli5="In our solar system, far-away planets move slowly: Neptune crawls compared with Mercury, because most of the mass is in the middle, in the Sun. Vera Rubin and Kent Ford expected spiral galaxies to work the same way, with the outer stars going slower. Instead, the outer stars went just as fast as the inner ones, all the way out to where the light runs out. That means the mass keeps growing outward where there's almost nothing to see. Every galaxy sits inside a huge invisible cloud. The page draws the speed you'd expect and the speed that's measured.",
   grown="Flat rotation at 230 km/s (illustrative): the mass inside 30 kpc is 3.00 times the mass inside 10 kpc (3.69×10¹¹ vs 1.23×10¹¹ suns); with only the visible mass, speed would fall to 133 km/s at 30 kpc. A Keplerian fall-off is caught. The drawing plots the expected and measured curves.",
   draw=DD(["",r"""
    const X=r=>-1.9+r/32*3.8, Y=v=>-1+v/260*1.9; const P=[],Q=[]; for(let r=1;r<=30;r+=.25){ const vf=230*r/(r+1.2); P.push(cam([X(r),0,Y(vf)])); const vk=r<10?vf:230*Math.sqrt(10/r)*(10/11.2); Q.push(cam([X(r),0,Y(vk)])); } line(g,Q,ATC,2.5); line(g,P,DMC,3);
    const u=(t*.3)%1; BALL(g,cam([X(1+u*29),0,Y(230*(1+u*29)/((1+u*29)+1.2))]),5,DMC);
    mono(g,'measured: flat at 230 km/s',cam([-.2,0,.85]),DMC,12); mono(g,'visible mass only: 133 km/s at 30 kpc',cam([-.2,0,-.55]),ATC,12); mono(g,'radius →',cam([1.2,0,-1.15]),B,11);
    TOPL(g,'M(<30 kpc) = 3.00 × M(<10 kpc)',cam([-2.3,0,1.35]),A,14);
    """+TL('flat rotation: speed stays 230 km/s far out','the measured rotation curve (violet) against the fall-off the visible mass alone would give (gold)')+r"""
    return 'a violet curve rising then running flat across, above a gold curve that rises then sags'; """]))

sp(n='03', slot=3, when=2006, who='in 3 · the Bullet', mode='dm', slug='bullet-cluster-offset', name='The Collision That Split Them', check='R.checkBullet()', zoom=1.35, blurb=B_,
   eli5="Could it be that gravity just works differently far away, instead of there being hidden stuff? In 2006 astronomers looked at two giant galaxy clusters that had smashed through each other. Most of their ordinary matter is hot gas, and the gas clouds crashed together and got stuck in the middle, like two water balloons bursting. But by watching how the clusters bend light from galaxies behind them, they could map where the mass actually is: it had sailed straight on, with the galaxies, leaving the gas behind. Mass and ordinary matter in different places: that's hard to explain without dark matter. The page replays the crash.",
   grown="Bullet Cluster (Clowe et al. 2006): the clusters passed through each other at about 4700 km/s; the X-ray gas, the dominant ordinary mass, lags in the middle; weak lensing puts most mass with the galaxies, an 8σ offset; about 90% of the mass is dark. Mass following the gas is caught. The drawing separates gas from mass.",
   draw=DD(["",r"""
    const u=Math.min(1,.55+(t*.25)%1.1), d=-1+u*2.2; for(const s of [-1,1]){ const x=s*d*0.9; g.globalAlpha=.55; BALL(g,cam([x,0,.05]),32,DMC); g.globalAlpha=1; for(let i=0;i<6;i++) dot(g,cam([x+.15*Math.cos(i),0,.05+.12*Math.sin(i*1.7)]),2.5,ATC); BALL(g,cam([s*d*0.3,0,-.05]),18,GSC); }
    mono(g,'mass (lensing)',cam([1.0,0,.5]),DMC,12); mono(g,'hot gas (X-ray), stuck in the middle',cam([-.9,0,-.5]),GSC,12); mono(g,'galaxies',cam([-1.8,0,.45]),ATC,12);
    mono(g,'offset 8σ · about 90% of the mass is dark',cam([-2.1,0,-1.25]),A,13); TOPL(g,'1E 0657-56, the Bullet Cluster',cam([-2.3,0,1.35]),B,13);
    """+TL('Bullet Cluster 2006: mass offset from gas at 8σ','two clusters after collision: the mass (violet, from lensing) moves on with the galaxies (gold dots), the hot gas (red) lags behind')+r"""
    return 'two violet glows with gold dots moving apart, and two red blobs lagging between them'; """]))

sp(n='04', slot=4, when=2018, who='in 4 · the peaks', mode='dm', slug='cmb-acoustic-peaks', name='Sound Waves From the Beginning', check='R.checkPeaks()', zoom=1.35, blurb=B_,
   eli5="The oldest light in the universe, from when it was 380,000 years old, is covered in faint hot and cold spots. They're frozen sound waves, from when the young universe rang like a bell. Ordinary matter pushes back when it's squeezed, like air in a drum; dark matter doesn't push back at all, it just pulls. That difference changes how loud each 'note' is. Measuring the notes tells us there's about five times as much dark matter as ordinary matter. The page draws the notes, with and without dark matter.",
   grown="The background’s acoustic peaks: atoms (with light) supply pressure, dark matter only gravity, which sets the peak heights; the fit gives Ω_c h² = 0.120 and Ω_b h² = 0.0224, 5.36 parts dark to one part atoms. A fit with no dark matter is caught. The drawing plots a spectrum with peaks, and how the third falls without dark matter.",
   draw=DD(["",r"""
    const X=l=>-1.9+l/2200*3.8, Y=v=>-1+v*1.9; const P=[],Q=[]; for(let l=30;l<=2100;l+=10){ const env=1/(1+l/1500), pk=(.5+.5*Math.cos(Math.PI*(l-220)/280+.0)); const v=.85*env*(.35+.65*pk*pk)*(l<220?l/220:1); P.push(cam([X(l),0,Y(v)])); const q=(l>650&&l<950)?v*.55:v*(l>950?.8:1); Q.push(cam([X(l),0,Y(q)])); } line(g,Q,'rgba(255,255,255,.45)',2); line(g,P,DMC,3);
    mono(g,'with dark matter: Ω_c h² = 0.120',cam([.1,0,.6]),DMC,12); mono(g,'without: the third peak sinks (schematic)',cam([.1,0,.35]),B,12); mono(g,'smaller spots →',cam([1.1,0,-1.15]),B,11);
    TOPL(g,'5.36 parts dark to one part atoms',cam([-2.3,0,1.35]),A,14);
    """+TL('acoustic peaks: Ω_c h² = 0.120, Ω_b h² = 0.0224','the background’s sound-wave spectrum (violet; shape schematic) and a version without dark matter (white)')+r"""
    return 'a violet wavy curve with a tall first hump and smaller later humps, and a faint white curve whose third hump is lower'; """]))

sp(n='05', slot=5, when=1948, who='in 5 · the atoms', mode='dm', slug='atoms-counted-twice', name='The Atoms, Counted Twice', check='R.checkAtoms()', zoom=1.35, blurb=B_,
   eli5="Maybe the hidden mass is just ordinary stuff that's too dim to see: cold gas, dead stars, dust? We can check by counting ordinary atoms a completely different way. In the first three minutes after the Big Bang, the universe cooked a little helium, deuterium and lithium, and how much of each depends on how many atoms there were. Those amounts, and the sound waves in the oldest light, give the same answer. And the answer is: ordinary atoms are only one-sixth of all the matter. The rest really is something else. The page weighs the two counts against each other.",
   grown="Ω_b h² = η₁₀/273.9: η = 6.12×10⁻¹⁰ (the antimatter shelf) gives 0.02234; the background gives 0.0224. The light elements (from the 1948 Alpher–Gamow programme onward) and the background agree; atoms are a sixth of the matter. η off by a factor 3 is caught. The drawing balances the two counts.",
   draw=DD(["",r"""
    const tilt=.03*Math.sin(t); line(g,[cam([-1.4,0,.1+tilt]),cam([1.4,0,.1-tilt])],'#ffffff',3); line(g,[cam([0,0,.1]),cam([-.2,0,-.5]),cam([.2,0,-.5]),cam([0,0,.1])],'#b0b0c0',2);
    slab(g,cam,-1.4,-.8,-.15,.15,.12+tilt,.42+tilt,ATC,.9); slab(g,cam,.8,1.4,-.15,.15,.12-tilt,.42-tilt,ATC,.9);
    mono(g,'light elements: 0.02234',cam([-1.6,0,.65]),ATC,12); mono(g,'background: 0.0224',cam([.7,0,.65]),ATC,12);
    mono(g,'atoms: Ω_b h² = η₁₀/273.9, a sixth of the matter',cam([-2.1,0,-1.1]),A,13); TOPL(g,'two counts, one answer',cam([-2.3,0,1.35]),A,15);
    """+TL('atoms: Ω_b h² = 0.02234 (light elements) vs 0.0224 (background)','two independent counts of ordinary atoms balance on a scale')+r"""
    return 'a balance with two gold weights level on either side'; """]))

sp(n='06', slot=6, when=1980, who='in 6 · growth', mode='dm', slug='structure-growth-head-start', name='Not Enough Time Without It', check='R.checkGrowth()', zoom=1.35, blurb=B_,
   eli5="The early universe was incredibly smooth: lumps only one part in a hundred thousand bigger than average. Ordinary matter couldn't start clumping until the universe became see-through, because light kept pushing it apart. After that, the lumps could grow only about a thousand times, which would still leave them nearly smooth today: no galaxies, no stars, no us. But dark matter ignores light, so it started clumping much earlier and built invisible wells, and when the atoms were finally free they fell right in. The page races the growth with and without dark matter.",
   grown="Atoms cannot clump until recombination at redshift 1100; growth after that is at most ×1101, taking ripples of 10⁻⁵ to 1.10×10⁻², far short of 1; dark matter grew earlier and provided the wells. Atoms alone are caught. The drawing races the two growth curves.",
   draw=DD(["",r"""
    const X=s=>-1.9+s*3.8, Y=lg=>-1+(lg+5)/5.5*1.9; const P=[],Q=[]; for(let s=0;s<=1;s+=.01){ Q.push(cam([X(s),0,Y(-5+3.04*s)])); P.push(cam([X(s),0,Y(-5+(s<.3?1.2*s/.3:1.2+3.6*(s-.3)/.7))])); } line(g,Q,ATC,2.5); line(g,P,DMC,3);
    line(g,[cam([X(0),0,Y(0)]),cam([X(1),0,Y(0)])],'rgba(255,255,255,.4)',1); mono(g,'clumps form (1)',cam([-1.9,0,Y(0)+.08]),A,11); mono(g,'atoms alone: 1.10×10⁻² today',cam([.4,0,Y(-2)-.12]),ATC,12); mono(g,'with dark matter',cam([.2,0,Y(-.2)+.12]),DMC,12);
    line(g,[cam([X(.3),0,-1.05]),cam([X(.3),0,-.85])],'#ffffff',1.5); mono(g,'transparent (z = 1100)',cam([X(.3)-.3,0,-1.2]),B,11);
    TOPL(g,'from 10⁻⁵ ripples to galaxies',cam([-2.3,0,1.35]),A,14);
    """+TL('growth: atoms alone reach only 1.10×10⁻²','growth of density ripples (log scale) with dark matter (violet) and with atoms alone (gold)')+r"""
    return 'two rising lines on a log scale, a violet one crossing the white line marked clumps form and a gold one stopping well below it'; """]))

sp(n='07', slot=7, when=2018, who='CENTRE · the budget', mode='dm', slug='cosmic-budget-five-to-one', name='The Centre: Five Parts to One', check='R.checkBudget()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Add up everything in the universe. About sixty-nine parts in a hundred is dark energy, the mysterious push that speeds up the universe's expansion. About twenty-six parts is dark matter. And only about five parts is ordinary stuff: every star, planet, cloud and person. Counting just the matter, five-sixths of it is dark. Five different kinds of evidence, galaxies spinning, clusters swarming, a collision, the oldest light and the first elements, all point to the same answer. The page stacks the universe's budget.",
   grown="Ω_c = 0.264, Ω_b = 0.0493 (from Ω_c h² = 0.120, Ω_b h² = 0.0224, h = 0.674), dark energy about 69%; of the matter, 84.3% is dark. Reading the dark component as the minority is caught. The drawing stacks the budget as a column and splits the matter.",
   draw=DD(["",r"""
    const parts=[['dark energy ~69%',.687,'rgba(255,255,255,.25)'],['dark matter 26.4%',.264,DMC],['atoms 4.9%',.049,ATC]]; let z=-1; for(const [l,f,col] of parts){ const h=f*2.1; slab(g,cam,-1.6,-.9,-.2,.2,z,z+h-.02,col,.9); mono(g,l,cam([-.8,0,z+h/2-.04]),col==='rgba(255,255,255,.25)'?A:col,12); z+=h; }
    const fz=.4+.05*Math.sin(t); for(let i=0;i<6;i++){ const a=i/6*6.283+t*.2; BALL(g,cam([1.3+.45*Math.cos(a),0,fz+.45*Math.sin(a)]),i===0?9:9,i===0?ATC:DMC); }
    mono(g,'matter: 84.3% dark, five parts to one',cam([.5,0,-.3]),A,13); TOPL(g,'the budget, today',cam([-2.3,0,1.35]),A,15);
    """+TL('the budget: of all matter, 84.3% is dark','the universe as a column (dark energy, dark matter, atoms) and its matter as six balls, five dark (violet) and one of atoms (gold)')+r"""
    return 'a stacked column, mostly pale, a violet band and a thin gold band, beside a ring of six balls, five violet and one gold'; """]))

sp(n='08', slot=8, when=2025, who='out 1 · right here', mode='dm', slug='local-dark-matter-density', name='Three Per Litre', check='R.checkLocal()', zoom=1.35, blurb=B_,
   eli5="If dark matter fills our galaxy, it's here too: in this room, passing through you right now. Around the Sun, astronomers estimate about a third of a proton's worth of dark matter in every thimble of space. If it comes in particles a hundred times heavier than a proton, that's about three in every litre, about one in every big gulp of water, all streaming past at about 230 kilometres per second as the Sun sails around the galaxy. And it goes right through you without touching. The page shows a litre box with its handful of passers-by.",
   grown="Standard halo: 0.3 GeV/cm³ near the Sun; for 100 GeV particles, 3.0 per litre, streaming at about 230 km/s. A thousand-fold unit slip is caught. The drawing fills a litre box with passing particles.",
   draw=DD(["",r"""
    slab(g,cam,-.6,.6,-.6,.6,-.6,.6,'rgba(154,122,255,.08)',1); for(const [a,b] of [[[-.6,-.6,-.6],[.6,-.6,-.6]],[[-.6,-.6,.6],[.6,-.6,.6]],[[-.6,-.6,-.6],[-.6,-.6,.6]],[[.6,-.6,-.6],[.6,-.6,.6]]]) line(g,[cam(a),cam(b)],'#ffffff',1);
    for(let i=0;i<3;i++){ const ph=((t*.3+i/3)%1); BALL(g,cam([-1.6+ph*3.2,0,-.35+i*.35]),5,DMC); }
    mono(g,'1 litre',cam([-.25,0,.8]),A,13); mono(g,'0.3 GeV/cm³ · 100 GeV each → 3.0 per litre',cam([-2.1,0,-1.1]),A,13); mono(g,'streaming at ~230 km/s',cam([-2.1,0,-1.3]),DMC,12);
    TOPL(g,'the dark matter in this room',cam([-2.3,0,1.35]),A,14);
    """+TL('near the Sun: 3.0 per litre (for 100 GeV particles)','a one-litre box (white outline) with dark-matter particles (violet) passing through')+r"""
    return 'a faint box outlined in white with three violet balls drifting through it'; """]))

sp(n='09', slot=9, when=2025, who='out 2 · not neutrinos', mode='dm', slug='not-neutrinos-too-hot', name='Not the Ghosts', check='R.checkNotNeutrinos()', zoom=1.35, blurb=B_,
   eli5="We already know one invisible, barely-touching particle with mass: the neutrino from the last shelf! Could dark matter just be neutrinos? No, for two reasons. There isn't enough of them: their masses are so tiny that all the neutrinos in the universe add up to less than one percent of the dark matter. And they're too fast: they zip around near light speed and would have smoothed out all the small clumps that became small galaxies. Dark matter has to be heavier and slower, 'cold'. The page shows the neutrinos' tiny share.",
   grown="Ω_ν h² = Σm/93.14 eV < 6.89×10⁻⁴ for Σm < 0.0642 eV: 0.57% of Ω_c h² = 0.120; to be all of it, Σm would need 11.2 eV, far above the laboratory’s 1.35 eV; and hot particles erase small structure. A neutrino sum of 11.2 eV is caught. The drawing shows the neutrino sliver of the dark-matter pie.",
   draw=DD(["",r"""
    const c0=cam([0,0,0]), R=110; g.fillStyle=DMC; g.globalAlpha=.85; g.beginPath(); g.moveTo(c0[0],c0[1]); g.arc(c0[0],c0[1],R,0.0359,6.283); g.closePath(); g.fill(); g.globalAlpha=1;
    g.fillStyle='#8fd8ff'; g.beginPath(); g.moveTo(c0[0],c0[1]); g.arc(c0[0],c0[1],R+8,0,0.0359); g.closePath(); g.fill();
    mono(g,'neutrinos: < 0.57%',cam([1.05,0,.15]),'#8fd8ff',13); mono(g,'all the rest: something else',cam([-2.1,0,-1.05]),DMC,13); mono(g,'to be all of it: Σm = 11.2 eV',cam([-2.1,0,-1.3]),A,12);
    TOPL(g,'Ω_ν h² < 6.89×10⁻⁴ of 0.120',cam([-2.3,0,1.35]),A,14);
    """+TL('neutrinos are under 0.57% of the dark matter','the dark matter as a pie (violet), with the neutrinos’ maximum share as a thin blue sliver')+r"""
    return 'a violet disc with a hair-thin blue sliver at the right'; """]))

sp(n='10', slot=10, when=2007, who='out 3 · not dark stars', mode='dm', slug='eros-machos-microlensing', name='Not Dead Stars Either', check='R.checkMachos()', zoom=1.35, blurb=B_,
   eli5="Maybe dark matter is ordinary but dim: dead stars, black holes, lone planets floating in the dark? If so, now and then one would drift in front of a distant star and its gravity would act like a magnifying glass, making the star briefly brighten and fade. Astronomers watched thirty-three million stars in two nearby galaxies for almost seven years. If the dark halo were made of such objects, they should have seen about forty-two flare-ups. They found one. So these dim objects are less than eight percent of the halo at most. The page shows the expected flares, and the one.",
   grown="EROS-2: 33 million Magellanic stars over 6.7 years; 1 candidate against about 42 expected for a halo of 0.4-sun objects: less than 8% of the halo. As many events as predicted is caught. The drawing lights 42 expected flares and the 1 seen.",
   draw=DD(["",r"""
    for(let i=0;i<42;i++){ const x=-1.9+(i%14)*.29, z=.5-Math.floor(i/14)*.35; dot(g,cam([x,0,z]),3,'rgba(255,255,255,.25)'); }
    const p=.5+.5*Math.sin(t*3); g.shadowColor=ATC; g.shadowBlur=10+20*p; BALL(g,cam([-1.9+5*.29,0,.15]),5+3*p,ATC); g.shadowBlur=0;
    mono(g,'expected for a halo of dark stars: about 42',cam([-2.1,0,.85]),B,12); mono(g,'seen: 1 ↑',cam([-.62,0,-.5]),ATC,14);
    mono(g,'33 million stars, 6.7 years → less than 8% of the halo',cam([-2.1,0,-1.15]),A,13); TOPL(g,'EROS-2 microlensing',cam([-2.3,0,1.35]),B,13);
    """+TL('EROS-2: 1 event where about 42 were expected','42 faint dots for the microlensing flares a halo of dark stars predicts, and the single one seen (gold)')+r"""
    return 'three rows of faint white dots with one gold dot glowing'; """]))

sp(n='11', slot=11, when=2025, who='out 4 · the silence', mode='dm', slug='lz-xenon-silence', name='The Quietest Room on Earth', check='R.checkLZ()', zoom=1.35, blurb=B_,
   eli5="If dark matter is a new particle, once in a very long while one should bump into an atom. So scientists filled a giant tank with seven tonnes of super-cold liquid xenon, put it a mile underground in South Dakota to hide from cosmic rays, and made it the quietest place on Earth. Any tiny bump of a xenon nucleus would make a flash. After 280 days of watching: nothing beyond the expected background. That means dark matter, if it's this kind of particle, touches ordinary matter even more weakly than we hoped. The page shows the tank, waiting.",
   grown="LZ (2025): 4.2 tonne-years over 280 live days, no excess; at 40 GeV the spin-independent WIMP–nucleon cross-section is below 2.2×10⁻⁴⁸ cm² (90%). A barn-scale limit is caught. The drawing shows the xenon tank with its flashes all background.",
   draw=DD(["",r"""
    slab(g,cam,-.8,.8,-.5,.5,-.9,.6,'rgba(143,216,255,.10)',1); line(g,[cam([-.8,0,-.9]),cam([-.8,0,.6])],'#b0b0c0',2); line(g,[cam([.8,0,-.9]),cam([.8,0,.6])],'#b0b0c0',2);
    for(let i=0;i<5;i++){ const ph=(t*.7+i*.37)%1; if(ph<.15) dot(g,cam([-.6+((i*53)%10)/10*1.2,0,-.8+((i*31)%10)/10*1.3]),3+10*ph,'rgba(255,255,255,'+(1-ph/.15).toFixed(2)+')'); }
    mono(g,'7 t liquid xenon, a mile down',cam([-.75,0,.75]),A,12); mono(g,'flashes: all expected background',cam([.9,0,-.2]),B,12);
    mono(g,'σ < 2.2×10⁻⁴⁸ cm² at 40 GeV · 4.2 tonne-years',cam([-2.1,0,-1.25]),A,13); TOPL(g,'LZ 2025: no excess',cam([-2.3,0,1.35]),A,15);
    """+TL('LZ: no excess; σ < 2.2×10⁻⁴⁸ cm² at 40 GeV','the liquid-xenon tank (pale blue) with occasional background flashes (white)')+r"""
    return 'a tall pale blue tank with a few faint white flashes fading inside it'; """]))

sp(n='12', slot=12, when=2024, who='out 5 · the fog', mode='dm', slug='neutrino-fog-xenon', name='The Ghosts Come Back', check='R.checkFog()', zoom=1.35, blurb=B_,
   eli5="Here's a twist that ties back to the last shelf. The dark-matter tanks have become so sensitive that in 2024 they started to feel the Sun's neutrinos bumping whole xenon nuclei, exactly the kind of tiny bump dark matter would make. The number matched what SNO measured twenty years earlier. That's a triumph, but also a wall: from now on, every dark-matter search has to see through a 'neutrino fog' of bumps that look just like a signal. The page shows the fog rising in the tank.",
   grown="XENONnT and PandaX-4T (2024): solar boron-8 neutrinos via coherent scattering on xenon, (4.7, +3.6 −2.3)×10⁶ cm⁻² s⁻¹, 0.92 of SNO’s 5.09×10⁶. A unit slip of ×100 is caught. The drawing raises the fog level inside the tank.",
   draw=DD(["",r"""
    slab(g,cam,-.8,.8,-.5,.5,-.9,.6,'rgba(143,216,255,.08)',1); const fog=-.9+(.45+.05*Math.sin(t))*1.0; slab(g,cam,-.78,.78,-.48,.48,-.88,fog,'rgba(143,216,255,.25)',1);
    for(let i=0;i<10;i++){ const ph=(t*.25+i*.1)%1; dot(g,cam([-2.2+ph*4.4,0,-.5+((i*7)%10)/20]),2,'#8fd8ff'); }
    mono(g,'the Sun’s neutrinos, bumping xenon',cam([-2.1,0,.85]),'#8fd8ff',12); mono(g,'the fog: a floor for every search',cam([.9,0,-.55]),A,12);
    mono(g,'boron-8: 4.7 (xenon) vs 5.09 (SNO) ×10⁶ per cm² per s',cam([-2.1,0,-1.25]),A,13); TOPL(g,'2024: the neutrino fog arrives',cam([-2.3,0,1.35]),A,14);
    """+TL('xenon detectors see solar neutrinos: 0.92 of SNO’s flux','neutrinos (blue) crossing the tank and the fog level (pale blue) they set inside it')+r"""
    return 'a pale tank half filled with blue haze, with blue dots streaming through it'; """]))

sp(n='13', slot=13, when=2026, who='out 6 · what is it?', mode='dm', slug='what-is-dark-matter', name='What Is It?', check='R.checkWhat()', zoom=1.35, blurb=B_,
   eli5="So here's where we stand. We've weighed dark matter five different ways and they all agree: five times more than ordinary matter. We know it's not neutrinos, not dead stars, and not ordinary atoms. But we don't know what it is. Maybe a heavy new particle that the xenon tanks haven't caught yet. Maybe the axion, an incredibly light particle that might turn into radio waves inside a magnet. Maybe something no one has thought of. It's one of the biggest mysteries in science, which is why this page is AMBER. The page lines up the suspects.",
   grown="Gravity measured five independent ways, identity in none: WIMPs (LZ’s 2.2×10⁻⁴⁸ cm² at 40 GeV and still nothing), axions, sterile neutrinos, primordial black holes in narrow windows, or something else. AMBER. Declaring it identified is caught. The drawing lines up the candidates beneath a question.",
   draw=DD(["",r"""
    const C=[['heavy particles',DMC],['axions','#7affd0'],['sterile ν','#8fd8ff'],['black holes','#b0b0c0']]; C.forEach(([l,col],i)=>{ const x=-1.65+i*1.1, hh=.5+.08*Math.sin(t+i); slab(g,cam,x-.25,x+.25,-.2,.2,-1,-1+hh,col,.85); mono(g,l,cam([x-.45,0,-1.2]),col,12); });
    slab(g,cam,-1,1,-.05,.05,.3,.7,'rgba(255,176,58,.15)',1); mono(g,'dark matter = ?',cam([-.55,0,.45]),'#ffb03a',17);
    mono(g,'AMBER: weighed five ways, identified none',cam([-2.1,0,-1.4]),'#ffb03a',13); TOPL(g,'what is it?',cam([-2.3,0,1.35]),A,15);
    """+TL('the identity of dark matter: unknown · AMBER','four candidate families (bars) beneath an unanswered question')+r"""
    return 'four coloured bars, violet, teal, blue and grey, below an amber box reading dark matter = ?'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='dm', slug='critic-of-dark-matter', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one AMBER because nobody knows what dark matter is. It throws out three ideas. 'Dark matter is just neutrinos': no, they're under one percent of it. 'The Bullet Cluster's mass follows its gas': no, the crash pulled them apart, and that measurement is very sure. 'We know what dark matter is': not yet. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'most of the matter is dark' and 'the dark matter is not ordinary neutrinos'; rejected 'dark matter is just neutrinos' (at most 0.57%), 'the Bullet Cluster’s mass follows its gas' (8σ), 'we know what dark matter is'. A critic with tests off passes all five and is caught. Every probe reads a declared measurement. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('dm',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,.45,.45+(side===1?.9:hh),st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,.45+(side===1?.9:hh)+.15]),A,12); }
    mono(g,'five parts to one',[k2.w*.62,k2.h*.56],'#9a7aff',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.72+i*.042)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the budget · weakest: what it is',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/dm_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv30=slot_svg
def slot_svg(slot, when, who): return _sv30(slot,when,who).replace('neutrino','dark-matter')
