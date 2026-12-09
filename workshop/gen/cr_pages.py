exec(open('/home/claude/mayhem/de_pages.py',encoding='utf-8').read())
S = []
exec(open('/home/claude/mayhem/critic_tpl.py',encoding='utf-8').read())
_o=INK
INK = INK.replace("de:['#030a0a','#1f5a50']};","de:['#030a0a','#1f5a50'],cr:['#0c0404','#6a2a1a']};")
INK = INK.replace("} else if(mode==='de'){", "} else if(mode==='cr'){ g.globalAlpha=.09; g.strokeStyle='#ff7a5a'; for(let i=0;i<14;i++){ const x=(i*97.1)%k2.w; g.beginPath(); g.moveTo(x,0); g.lineTo(x+k2.h*.35,k2.h); g.stroke(); } } else if(mode==='de'){",1)
assert INK!=_o and "mode==='cr'" in INK
ART = ART.replace("const P={de:","const P={cr:['#2a0e0a','#0c0404','#050202'],de:")
ART = ART.replace("||kind==='de'){","||kind==='de'||kind==='cr'){")
assert "cr:['#2a0e0a'" in ART and "kind==='cr'" in ART
def DC(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('cr',["const PRI='#ff7a5a',MUC='#7ad0ff',SHC='#ffd27a';"+b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+GX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1912, who='in 1 · Hess', mode='cr', slug='hess-balloon-1912', name='Radiation From Above', check='R.checkHess()', zoom=1.35, blurb=B_,
   eli5="A hundred years ago, scientists noticed that the air always carries a little electric charge, and they thought the ground's natural radioactivity caused it. So it should fade as you go up. In 1912 Victor Hess climbed into a hydrogen balloon with his measuring instruments and rose higher than five kilometres. At first the radiation dropped a little, then it climbed and climbed! It was coming from the sky, from space. He had discovered cosmic rays, and even flew once during an eclipse to show it wasn't the Sun. The page sends the balloon up with its meter.",
   grown="Hess (1912), balloon to about 5300 m: ionisation fell, then rose steeply with height; at 5.3 km only 0.532 of the air column is overhead (scale height 8.4 km): the source is above (Nobel 1936). A flight that never rose is caught. The drawing lifts a balloon and plots the reading against height.",
   draw=DC(["",r"""
    const u=(t*.2)%1, z=-1+u*2; const Y=h=>-1+h/5.3*2; const P=[]; for(let h=0;h<=5.3*u;h+=.05){ const r=h<1?1-.15*h:.85+.5*(h-1)**1.4; P.push(cam([.5+r*.45,0,Y(h)])); } line(g,P,PRI,3);
    g.strokeStyle='#ffffff'; g.lineWidth=1.5; const bc=cam([-1.2,0,z]); g.beginPath(); g.arc(bc[0],bc[1]-18,16,0,6.283); g.stroke(); line(g,[[bc[0]-6,bc[1]],[bc[0]+6,bc[1]]],'#ffffff',3);
    mono(g,'reading ↑ with height',cam([1.0,0,.4]),PRI,12); mono(g,'5300 m',cam([-2.1,0,.95]),A,11); mono(g,'ground',cam([-2.1,0,-1.05]),A,11);
    mono(g,'air overhead at 5.3 km: 0.532 of sea level',cam([-2.1,0,-1.3]),A,13); TOPL(g,'Hess, 1912',cam([-2.3,0,1.35]),B,13);
    """+TL('Hess 1912: the radiation climbs with height','a balloon (white) rising to 5300 m and the ionisation it records (red), falling a little, then rising steeply')+r"""
    return 'a white balloon outline rising on the left and a red curve on the right that bends back then climbs to the top'; """]))

sp(n='02', slot=2, when=1941, who='in 2 · muons', mode='cr', slug='muon-time-dilation', name='Particles That Outlive Themselves', check='R.checkMuons()', zoom=1.35, blurb=B_,
   eli5="When cosmic rays smash into the air high up, they make particles called muons. A muon only lives about two millionths of a second before it breaks apart. Even moving at almost the speed of light, that's only enough time to travel about the length of seven football fields, but they're made fifteen kilometres up! They should all die long before reaching the ground. Yet they arrive, by the millions, right through your roof. Why? Einstein: for something moving that fast, time slows down, so its little clock ticks twenty times slower and it lives long enough to reach us. The page races a muon down with and without its slow clock.",
   grown="Muon lifetime 2.197 µs, cτ = 658.6 m: from 15 km only 1.29×10⁻¹⁰ survive without relativity; at 2.1 GeV (γ = 19.88) 31.8% arrive; Rossi and Hall measured it in 1941. No time dilation is caught. The drawing drops two muons, one fading early.",
   draw=DC(["",r"""
    const u=(t*.3)%1, Z=s=>1.0-s*2.1; line(g,[cam([-2,0,-1.1]),cam([2,0,-1.1])],'#b0b0c0',2); mono(g,'ground',cam([1.4,0,-1.3]),B,11); mono(g,'15 km',cam([-2.2,0,1.1]),B,11);
    const s1=Math.min(u,.05); g.globalAlpha=u<.06?1:Math.max(0,1-(u-.06)*8); BALL(g,cam([-.8,0,Z(s1)]),6,'#b0b0c0'); g.globalAlpha=1; mono(g,'clock at rest: gone after 658.6 m',cam([-2.1,0,.35]),'#b0b0c0',11);
    g.shadowColor=MUC; g.shadowBlur=12; BALL(g,cam([.8,0,Z(u)]),6,MUC); g.shadowBlur=0; mono(g,'clock 19.88× slow: 31.8% arrive',cam([.5,0,.35]),MUC,11);
    mono(g,'from 15 km without relativity: 1.29×10⁻¹⁰',cam([-2.1,0,-1.45]),A,12); TOPL(g,'muons at the ground (Rossi and Hall, 1941)',cam([-2.3,0,1.35]),A,13);
    """+TL('muons: 1.29×10⁻¹⁰ without time dilation, 31.8% with','two muons falling from 15 km: one with an unslowed clock (grey) vanishes early; the real one (blue) reaches the ground')+r"""
    return 'a grey ball that fades near the top and a glowing blue ball that falls all the way to a grey ground line'; """]))

sp(n='03', slot=3, when=1938, who='in 3 · the shower', mode='cr', slug='extensive-air-shower', name='One Particle Becomes Ten Billion', check='R.checkShower()', zoom=1.35, blurb=B_,
   eli5="When a very energetic cosmic ray hits the top of the air, it smashes an air atom into pieces, and each piece smashes more atoms, and so on, like a single domino starting a huge avalanche. By the time it reaches the ground, one particle has become billions, raining down over an area bigger than a town. In 1938 Pierre Auger put detectors far apart in the Alps and found they clicked at the same instant: they were all being hit by the same giant shower. The page shows the cascade spreading.",
   grown="A cascade of roughly one particle per GeV at shower maximum: at 10 EeV about 10¹⁰ particles over about 20 km²; Pierre Auger found extensive air showers with separated detectors in 1938. A per-TeV slip is caught. The drawing branches a cascade down through the air.",
   draw=DC(["",r"""
    const L=6, u=Math.min(1,.4+(t*.3)%1.2); let pts=[[0,1.1]]; for(let l=1;l<=L;l++){ const nxt=[]; for(const [x,z] of pts){ for(const d of [-1,1]){ const nx=x+d*.32/Math.pow(1.35,l)*(1+.2*Math.sin(l*7+x*9)), nz=z-.32; if(l/L<=u){ line(g,[cam([x,0,z]),cam([nx,0,nz])],l<3?PRI:(l<5?SHC:MUC),1.5); nxt.push([nx,nz]); } } } pts=nxt; }
    BALL(g,cam([0,0,1.1]),6,PRI); line(g,[cam([-2,0,-.95]),cam([2,0,-.95])],'#b0b0c0',2);
    mono(g,'10 EeV → about 10¹⁰ particles over about 20 km²',cam([-2.1,0,-1.3]),A,13); TOPL(g,'the air shower (Auger, 1938)',cam([-2.3,0,1.35]),A,14);
    """+TL('an air shower: about 10¹⁰ particles at 10 EeV','a cascade branching from one primary (red) through secondaries (gold) to the particles that reach the ground (blue); branching schematic')+r"""
    return 'a branching tree of lines spreading downward from a red dot, red then gold then blue'; """]))

sp(n='04', slot=4, when=1962, who='in 4 · the spectrum', mode='cr', slug='cosmic-ray-energy-spectrum', name='Fewer and Fewer, Bigger and Bigger', check='R.checkSpectrum()', zoom=1.35, blurb=B_,
   eli5="Cosmic rays come in every size of energy, but the big ones are incredibly rare. Gentle ones hit every square metre of the Earth many times a second. The really big ones, a billion times more energetic, hit each square kilometre, about the size of a few hundred football fields, only about once a year. And the very biggest are rarer still: about once a century per square kilometre. That's why catching them needs detectors as big as a whole county. The page draws the steep slide in numbers as energy rises.",
   grown="The integral flux falls roughly as E^−1.7: from 10^15 to 10^19 eV by 1.58×10⁻⁷; above 10 EeV about one particle per km² per year (Linsley saw the first above 10²⁰ eV at Volcano Ranch in 1962). A flat spectrum is caught. The drawing plots the falling rate against energy.",
   draw=DC(["",r"""
    const X=lg=>-1.9+(lg-9)/12*3.8, Y=lf=>-1+(lf+20)/26*2; const P=[]; for(let lg=9;lg<=20.5;lg+=.05){ let lf=4-2.7*(lg-9)+ (lg>15.5?-.3*(lg-15.5):0) + (lg>18.7?.4*(lg-18.7):0) + (lg>19.7?-2.5*(lg-19.7):0); P.push(cam([X(lg),0,Y(lf)])); } line(g,P,PRI,3);
    for(const [lg,l] of [[15.5,'knee'],[18.7,'ankle'],[19.7,'GZK cut-off']]){ line(g,[cam([X(lg),0,-.45]),cam([X(lg),0,-.3])],'#ffffff',1.2); mono(g,l,cam([X(lg)-(lg>19?-.05:.15),0,lg>19?-.05:-.2]),A,11); }
    mono(g,'energy →  (10⁹ to 10²¹ eV)',cam([-.9,0,-1.45]),B,11); mono(g,'above 10 EeV: about 1 per km² per year',cam([-.4,0,.75]),SHC,12);
    TOPL(g,'the cosmic-ray spectrum (log scales; shape schematic)',cam([-2.3,0,1.35]),A,13);
    """+TL('the spectrum: 1.58×10⁻⁷ fewer from 10^15 to 10^19 eV','the falling cosmic-ray rate against energy (red, schematic) with the knee, the ankle and the cut-off marked')+r"""
    return 'a red line sloping steeply down from left to right with three small white tick marks labelled knee, ankle and GZK cut-off'; """]))

sp(n='05', slot=5, when=1991, who='in 5 · Oh-My-God', mode='cr', slug='oh-my-god-particle', name='A Baseball in One Particle', check='R.checkOMG()', zoom=1.35, blurb=B_,
   eli5="On the night of 15 October 1991, a detector in the Utah desert called the Fly's Eye saw a flash of light in the sky from a single cosmic ray so powerful that scientists nicknamed it the Oh-My-God particle. One particle, smaller than an atom, carried as much energy as a baseball thrown at about a hundred kilometres an hour. Nothing humans have built comes close. It was moving so close to the speed of light that the difference is a number with twenty-three zeros after the decimal point. The page compares the tiny particle with the baseball.",
   grown="Fly’s Eye, 15 October 1991: (3.2 ± 0.9)×10²⁰ eV = 51.3 J, a 0.145 kg baseball at 26.6 m/s (96 km/h); as a proton, Lorentz factor 3.41×10¹¹. An MeV-for-eV slip is caught. The drawing sets the particle beside the baseball.",
   draw=DC(["",r"""
    const u=(t*.5)%1; g.shadowColor=PRI; g.shadowBlur=24; BALL(g,cam([-1.8+u*1.6,0,.3]),3,'#ffffff'); g.shadowBlur=0; for(let k=1;k<10;k++) dot(g,cam([-1.8+u*1.6-k*.05,0,.3]),2,'rgba(255,122,90,'+(1-k/10).toFixed(2)+')');
    BALL(g,cam([1.1,0,.3]),26,'#f0eadc'); g.strokeStyle='#d83a2a'; g.lineWidth=2; const bc=cam([1.1,0,.3]); g.beginPath(); g.arc(bc[0]-14,bc[1],18,-.9,.9); g.stroke(); g.beginPath(); g.arc(bc[0]+14,bc[1],18,Math.PI-.9,Math.PI+.9); g.stroke();
    mono(g,'one particle: 51.3 J',cam([-2.0,0,-.15]),PRI,12); mono(g,'a baseball at 96 km/h: 51.3 J',cam([.55,0,-.35]),A,12);
    mono(g,'(3.2 ± 0.9)×10²⁰ eV · Lorentz factor 3.41×10¹¹',cam([-2.1,0,-1.2]),A,13); TOPL(g,'the Oh-My-God particle, 1991',cam([-2.3,0,1.35]),A,14);
    """+TL('Oh-My-God particle: 3.2×10²⁰ eV = 51.3 J','a single particle (white, glowing) streaking in, and a baseball carrying the same energy')+r"""
    return 'a tiny glowing white dot with a red trail on the left and a large baseball with red stitching on the right'; """]))

sp(n='06', slot=6, when=1966, who='in 6 · the wall', mode='cr', slug='gzk-cutoff', name='The Wall of Old Light', check='R.checkGZK()', zoom=1.35, blurb=B_,
   eli5="Space is filled with faint leftover light from the Big Bang, a few hundred tiny light particles in every thimble of space. To a normal particle they're harmless. But a cosmic ray going fast enough sees that light squashed into powerful gamma rays coming at it head-on, and every collision knocks off some of its energy, like running into a hailstorm. So the most energetic cosmic rays can't travel very far: they must come from somewhere fairly close, cosmically speaking. Scientists predicted this wall in 1966. The page shows a cosmic ray being slowed by the old light.",
   grown="GZK (1966): p + γ_CMB → Δ⁺; with the mean background photon (6.344×10⁻⁴ eV) head-on the threshold is 2.512×10²⁰ eV, and the tail brings the cut-off to about 5–6×10¹⁹ eV; a 3.2×10²⁰ eV particle came from within about 30 Mpc. A background at 2.7 mK is caught. The drawing runs a proton through a field of background photons, losing energy at each hit.",
   draw=DC(["",r"""
    for(let i=0;i<40;i++){ const x=-2.2+((i*53)%40)/40*4.4, z=-.6+((i*29)%40)/40*1.2; dot(g,cam([x,0,z]),2,'rgba(122,208,255,.6)'); }
    const u=(t*.25)%1, x=-2.2+u*4.4, E=Math.max(.35,1-.6*u); g.shadowColor=PRI; g.shadowBlur=20*E; BALL(g,cam([x,0,0]),4+6*E,PRI); g.shadowBlur=0;
    mono(g,'background photons, 2.7255 K',cam([-2.1,0,.8]),MUC,12); mono(g,'each hit costs energy above about 5–6×10¹⁹ eV',cam([-2.1,0,-.85]),A,12);
    mono(g,'head-on with the average photon: 2.512×10²⁰ eV',cam([-2.1,0,-1.25]),A,13); TOPL(g,'the GZK cut-off, 1966',cam([-2.3,0,1.35]),A,14);
    """+TL('GZK: the background light caps the highest energies','a proton (red) crossing the cosmic background’s photons (blue dots) and dimming as it loses energy')+r"""
    return 'a red glowing ball crossing a field of small blue dots and shrinking as it goes'; """]))

sp(n='07', slot=7, when=2017, who='CENTRE · Auger', mode='cr', slug='pierre-auger-dipole', name='The Centre: Three Thousand Square Kilometres of Water', check='R.checkAuger()', zoom=1.3, blurb=B_,
   eli5="This is the middle. To catch something that lands only once per square kilometre per year, you need an enormous net. In Argentina, the Pierre Auger Observatory spread about sixteen hundred big water tanks across three thousand square kilometres of grassland, bigger than Rhode Island, with telescopes watching the night air glow when showers pass. After twelve years it found something: the very energetic cosmic rays come slightly more often from one side of the sky, a side far away from the middle of our galaxy. So they come from other galaxies. The page shows the grid of tanks and the lopsided sky.",
   grown="Auger: about 1600 water-Cherenkov tanks of 12 t on a 1.5 km grid over 3000 km², plus fluorescence telescopes; above 8 EeV a dipole of 6.5% at more than 5.2σ, 125° from the galactic centre (2017): extragalactic. A 2σ dipole called an observation is caught. The drawing lays out the tanks and draws the dipole on the sky.",
   draw=DC(["",r"""
    for(let i=-6;i<=6;i++) for(let j=-3;j<=3;j++){ const x=i*.17+(j%2?.085:0), z=-.95+j*.1; if(Math.abs(x)<1.1) dot(g,cam([x,0,z]),2.2,'#d8d0c0'); }
    const c0=cam([1.4,0,.55]), R=70; for(let k=0;k<72;k++){ const a=k/72*6.283, f=1+.065*Math.cos(a-.6)*6*(.9+.1*Math.sin(t)); g.fillStyle='rgba(255,122,90,'+(.25+.5*(f-1)/.39).toFixed(2)+')'; g.beginPath(); g.moveTo(c0[0],c0[1]); g.arc(c0[0],c0[1],R*f,a,a+6.283/72+.01); g.fill(); }
    mono(g,'1600 tanks · 3000 km²',cam([-1.2,0,-1.45]),A,12); mono(g,'above 8 EeV: dipole 6.5%, 5.2σ',cam([.35,0,-.38]),PRI,12); mono(g,'125° from the galactic centre',cam([.35,0,-.52]),A,11);
    TOPL(g,'Pierre Auger Observatory, 2017',cam([-2.3,0,1.35]),A,14);
    """+TL('Auger: a 6.5% dipole above 8 EeV at 5.2σ','the surface array as a grid of tanks (dots) and the arrival directions as a sky disc, brighter on one side (dipole exaggerated ×6)')+r"""
    return 'a field of small pale dots in a hexagonal grid and a red disc that is fuller on one side'; """]))

sp(n='08', slot=8, when=2023, who='out 1 · Amaterasu', mode='cr', slug='amaterasu-local-void', name='From an Empty Patch of Sky', check='R.checkAmaterasu()', zoom=1.35, blurb=B_,
   eli5="In 2021 a detector in Utah caught the second most powerful cosmic ray ever seen. Scientists named it Amaterasu, after the Japanese goddess of the Sun. It carried as much energy as a brick dropped on your toe from waist height. When they traced its path backwards to find where it came from, it pointed at the Local Void: a huge, nearly empty region of space with hardly any galaxies at all. Nothing there looks capable of making it. Either its path was bent a lot on the way, or something unknown made it. The page traces the arrow back into the empty patch.",
   grown="Telescope Array, 27 May 2021 (reported 2023): 2.44×10²⁰ eV (± 0.29 statistical), 39.1 J, arriving from the direction of the Local Void. An EeV-for-PeV slip is caught. The drawing traces the arrival direction back into a void among galaxies.",
   draw=DC(["",r"""
    for(let i=0;i<60;i++){ const x=-2.2+((i*37)%60)/60*4.4, z=-1+((i*23)%60)/60*2; if(Math.hypot(x+.9,z-.3)>.7) dot(g,cam([x,0,z]),2.5,SHC); }
    g.strokeStyle='rgba(255,210,122,.35)'; g.setLineDash([4,5]); const vc=cam([-.9,0,.3]); g.beginPath(); g.arc(vc[0],vc[1],80,0,6.283); g.stroke(); g.setLineDash([]);
    const u=(t*.3)%1; line(g,[cam([1.6,0,-.8]),cam([1.6-2.5*u,0,-.8+1.1*u])],PRI,2.5); BALL(g,cam([1.6,0,-.8]),6,'#ffffff'); mono(g,'Earth',cam([1.65,0,-1.0]),A,11);
    mono(g,'the Local Void',cam([-1.35,0,.35]),SHC,12); mono(g,'2.44×10²⁰ eV · 39.1 J',cam([-2.1,0,-1.3]),A,13); TOPL(g,'Amaterasu (2021, reported 2023)',cam([-2.3,0,1.35]),A,14);
    """+TL('Amaterasu: 2.44×10²⁰ eV from the direction of the Local Void','galaxies (gold) around an empty region; the arrival direction (red) traced back from Earth into the void')+r"""
    return 'a scatter of gold dots with an empty dashed circle, and a red line growing from a white dot toward the empty circle'; """]))

sp(n='09', slot=9, when=2025, who='out 2 · bent paths', mode='cr', slug='magnetic-deflection-charge', name='Why the Arrows Wander', check='R.checkDeflection()', zoom=1.35, blurb=B_,
   eli5="Cosmic rays are electrically charged, and space is threaded with weak magnetic fields, so their paths curve, like a ball rolling across a tilted, bumpy floor. A single proton, with only one charge, barely bends: its arrow still points close to home. But many cosmic rays may be heavier, like iron, which carries twenty-six charges and bends twenty-six times more, so its arrow can point almost anywhere. That's why finding where cosmic rays come from is so hard: we need to know what they are. The page bends a proton and an iron nucleus through the same field.",
   grown="In a 3 µG field a 10²⁰ eV proton has a Larmor radius of 36.0 kpc and bends about 1.59° per kiloparsec; iron (Z = 26) bends about 41.3°. A field in milligauss is caught. The drawing sends a proton and an iron nucleus through the same field.",
   draw=DC(["",r"""
    const P=[],Q=[]; for(let s=0;s<=1;s+=.02){ P.push(cam([-2+s*4,0,.35+.05*s*s])); const a=s*1.1; Q.push(cam([-2+Math.sin(a)/1.1*4*.95,0,-.35-(1-Math.cos(a))/1.1*1.6])); } line(g,P,PRI,3); line(g,Q,MUC,3);
    const u=(t*.3)%1; BALL(g,P[Math.floor(u*50)],5,PRI); BALL(g,Q[Math.floor(u*50)],6,MUC);
    mono(g,'proton (Z = 1): 1.59° per kpc',cam([-2,0,.55]),PRI,12); mono(g,'iron (Z = 26): 41.3° per kpc',cam([-1.2,0,-.95]),MUC,12);
    mono(g,'3 µG field, 10²⁰ eV',cam([.6,0,.95]),A,12); TOPL(g,'charge decides how far the arrow strays',cam([-2.3,0,1.35]),A,14);
    """+TL('deflection: proton 1.59°, iron 41.3° per kpc','a proton (red) passing almost straight and an iron nucleus (blue) curving away in the same magnetic field (schematic)')+r"""
    return 'a nearly straight red line and a blue line curving downward, each with a ball travelling along it'; """]))

sp(n='10', slot=10, when=1984, who='out 3 · the limit', mode='cr', slug='hillas-criterion', name='How Big a Machine?', check='R.checkHillas()', zoom=1.35, blurb=B_,
   eli5="To speed a particle up with magnets, you have to keep it inside your machine while you push it. The faster it goes, the wider it swings, so you need either a stronger magnet or a bigger machine. In 1984 Michael Hillas turned that into a simple rule and checked the whole universe: which places have a strong enough field over a big enough region to reach these energies? Only a few: the jets shooting out of giant black holes, the huge clouds at their ends, gamma-ray bursts, and maybe newborn super-magnetic stars. The page plots the places that make the cut.",
   grown="Hillas (1984): E_max ≈ Z e B R c, so a 10²⁰ eV proton needs B × R of about 108 µG·kpc; candidates: active galaxy jets and lobes, gamma-ray bursts, young magnetars. No energy to reach is caught. The drawing marks a diagonal line of B×R and the objects above it.",
   draw=DC(["",r"""
    const X=lr=>-1.9+(lr+6)/16*3.8, Y=lb=>-1+(lb+6)/18*2; line(g,[cam([X(-6),0,Y(2.03+6)]),cam([X(10),0,Y(2.03-10)])],SHC,2.5); mono(g,'B×R = 108 µG·kpc',cam([X(4),0,Y(-1.6)]),SHC,12);
    for(const [lr,lb,l,ok] of [[-4,11.5,'magnetar',1],[3,3,'AGN jet',1],[5.5,1,'radio lobe',1],[-1,8,'GRB',1],[1,0,'our galaxy',0],[-2,-2,'the Sun',0]]){ BALL(g,cam([X(lr),0,Y(lb)]),5,ok?PRI:'#b0b0c0'); mono(g,l,cam([X(lr)+(ok?.1:-.25),0,Y(lb)+(ok?.05:-.2)]),ok?PRI:'#b0b0c0',11); }
    mono(g,'size R (log) →',cam([.6,0,-1.25]),B,11); mono(g,'field B (log) ↑',cam([-2.1,0,-1.25]),B,11); TOPL(g,'Hillas 1984: who can reach 10²⁰ eV',cam([-2.3,0,1.35]),A,14);
    """+TL('Hillas: a 10²⁰ eV proton needs B×R ≈ 108 µG·kpc','candidate accelerators by field and size (log scales; positions schematic): above the gold line (red) they can, below it (grey) they cannot')+r"""
    return 'a gold diagonal line on a log plot with red dots above it and grey dots below it'; """]))

sp(n='11', slot=11, when=2016, who='out 4 · the muon puzzle', mode='cr', slug='air-shower-muon-puzzle', name='Too Many Muons', check='R.checkMuonPuzzle()', zoom=1.35, blurb=B_,
   eli5="Scientists can simulate an air shower on a computer, using everything we've learned from the world's biggest particle collider. But when the Pierre Auger Observatory counted the muons that actually reach the ground in big showers, there were thirty to sixty percent more than the simulations said. Something's off: either the collisions in the sky work a little differently from what the collider taught us at lower energies, or the cosmic rays are heavier than we think. The page compares the simulated count with the real one.",
   grown="Auger (2016): the hadronic component of showers holds about 30–60% more muons than LHC-tuned models predict, and the gap grows with energy. No excess is caught. The drawing fills a simulated and a measured muon count.",
   draw=DC(["",r"""
    for(const [x,f,col,l] of [[-.8,1,'#b0b0c0','simulated'],[.8,1.45,MUC,'measured: 30–60% more']]){ slab(g,cam,x-.35,x+.35,-.2,.2,-1,-1+f*1.1*Math.min(1,.6+(t*.4)%1),col,.9); mono(g,l,cam([x-.6,0,-1.2]),col,12); }
    for(let i=0;i<10;i++){ const ph=(t*.5+i*.1)%1; dot(g,cam([-2+((i*7)%10)/10*4,0,1.1-ph*2]),2,MUC); }
    TOPL(g,'the muon puzzle (Auger, 2016)',cam([-2.3,0,1.35]),A,14);
    """+TL('muon puzzle: 30–60% more muons than the models','the number of muons reaching the ground: simulated (grey) and measured (blue)')+r"""
    return 'two columns, a grey one and a taller blue one, with blue dots raining down behind'; """]))

sp(n='12', slot=12, when=1991, who='out 5 · nature’s collider', mode='cr', slug='natures-collider', name='The Biggest Collider Is the Sky', check='R.checkCollider()', zoom=1.35, blurb=B_,
   eli5="The Large Hadron Collider in Switzerland is the most powerful machine humans have built: it smashes protons together in a ring twenty-seven kilometres around. But when the Oh-My-God particle smashed into a nitrogen atom high above Utah, the collision was about two hundred times more powerful, and nobody was watching up close, just a flash in the dark. Nature runs these experiments for free, all the time, over our heads. The page compares the two collisions.",
   grown="The Oh-My-God particle on a nitrogen nucleus: √s ≈ 2889 TeV (775 TeV per nucleon pair) against the LHC’s 13.6 TeV, 212 times higher. Energy a thousand times lower is caught. The drawing compares the two collision energies as bars on a log scale.",
   draw=DC(["",r"""
    const X=lg=>-1.9+lg/3.6*3.6; for(const [z,v,col,l] of [[.3,13.6,'#b0b0c0','LHC: 13.6 TeV'],[-.3,2889,PRI,'Oh-My-God on nitrogen: 2889 TeV']]){ slab(g,cam,-1.9,X(Math.log10(v))*Math.min(1,.7+(t*.4)%1)+(-1.9)*(1-Math.min(1,.7+(t*.4)%1)),-.1,.1,z-.1,z+.1,col,.9); mono(g,l,cam([-1.9,0,z+.2]),col,12); }
    mono(g,'212 times higher, ten kilometres up, unwatched',cam([-2.1,0,-1.1]),A,13); mono(g,'log scale: 1 to 4000 TeV',cam([-2.1,0,-1.32]),B,11);
    TOPL(g,'nature’s collider',cam([-2.3,0,1.35]),A,15);
    """+TL('Oh-My-God on nitrogen: 2889 TeV, 212× the LHC','collision energies on a log scale: the LHC (grey) and the cosmic ray (red)')+r"""
    return 'two horizontal bars on a log scale, a grey one and a longer red one'; """]))

sp(n='13', slot=13, when=2026, who='out 6 · what makes them?', mode='cr', slug='what-makes-cosmic-rays', name='What Makes Them?', check='R.checkWhat()', zoom=1.35, blurb=B_,
   eli5="So here's where we stand. We know the most powerful cosmic rays come from outside our galaxy, from within a few hundred million light-years, and only a few kinds of place could possibly speed them up that much. But we still haven't pinned down a single source. The two most powerful ones ever seen point at nowhere special: one at an empty void. Maybe they're heavy and their paths were bent a lot. Maybe a source flared once and went quiet. Maybe it's something new. Nobody knows, which is why this page is AMBER. The page lines up the suspects.",
   grown="Outside the galaxy (the dipole), within about a hundred megaparsecs (the GZK wall), only a few kinds of place (Hillas), and no source identified: Amaterasu points to a void, the Oh-My-God particle to no obvious source. AMBER. Declaring a source identified is caught. The drawing lines up the candidates beneath a question.",
   draw=DC(["",r"""
    const C=[['AGN jets',PRI],['radio lobes',SHC],['bursts',MUC],['magnetars','#b0b0c0']]; C.forEach(([l,col],i)=>{ const x=-1.65+i*1.1, hh=.5+.08*Math.sin(t+i); slab(g,cam,x-.25,x+.25,-.2,.2,-1,-1+hh,col,.85); mono(g,l,cam([x-.4,0,-1.2]),col,12); });
    slab(g,cam,-1,1,-.05,.05,.3,.7,'rgba(255,176,58,.15)',1); mono(g,'the source = ?',cam([-.55,0,.45]),'#ffb03a',17);
    mono(g,'AMBER: outside the galaxy, nearby, no source named',cam([-2.1,0,-1.4]),'#ffb03a',13); TOPL(g,'what makes them?',cam([-2.3,0,1.35]),A,15);
    """+TL('the sources of the highest-energy cosmic rays: unknown · AMBER','four candidate kinds of accelerator (bars) beneath an unanswered question')+r"""
    return 'four coloured bars, red, gold, blue and grey, below an amber box reading the source = ?'; """]))

CRITIC_PAGE('cr',slug='critic-of-cosmic-rays',motto='from outside the galaxy',motto_col='#ff7a5a',strongest='the Auger dipole',weakest='what makes them',eli5=
   "The grumpy judge checks all thirteen: twelve solid, one AMBER because nobody knows what makes the most powerful cosmic rays. It throws out three ideas. 'Muons reach the ground without relativity': no, without slowed clocks almost none would make it. 'Our machines beat nature's': no, the sky's collisions are two hundred times stronger. 'We know where they come from': not yet. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'the highest-energy cosmic rays come from outside our galaxy' and 'time dilation lets muons reach the ground'; rejected 'muons reach the ground without relativity' (1.29×10⁻¹⁰), 'our accelerators outdo nature’s' (212 times short), 'we know what makes the highest-energy cosmic rays'. A critic with tests off passes all five and is caught. Every probe reads a declared measurement. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6 (shared critic template).")

_bp='/home/claude/mayhem/cr_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv32=slot_svg
def slot_svg(slot, when, who): return _sv32(slot,when,who).replace('dark-energy','cosmic-rays')
