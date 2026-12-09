exec(open('/home/claude/mayhem/cosmo_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("cosmo:['#020a10','#1a5a6a']};","cosmo:['#020a10','#1a5a6a'],hole:['#050302','#3a2410']};")
INK = INK.replace("} else if(mode==='cosmo'){", "} else if(mode==='hole'){ g.globalAlpha=.4; for(let i=0;i<60;i++){ const x=(i*71.7)%k2.w, y=(i*43.3)%k2.h; g.fillStyle=i%6?'#e8e0d0':'#ff9a3a'; g.fillRect(x,y,1.5,1.5); } } else if(mode==='cosmo'){",1)
assert INK!=_o and "mode==='hole'" in INK
ART = ART.replace("const P={cosmo:","const P={hole:['#3a2410','#050302','#000000'],cosmo:")
ART = ART.replace("||kind==='cosmo'){","||kind==='cosmo'||kind==='hole'){")
assert "hole:['#3a2410'" in ART and "kind==='hole'" in ART
HX=r"""const DISK=(g,cam,R1,R2,t,tilt)=>{ for(let k=0;k<5;k++){ const r=R1+(R2-R1)*k/4, P=[]; for(let i=0;i<=72;i++){ const a=i/72*6.283+t*(1.5-k*.2); P.push(cam([r*Math.cos(a),r*Math.sin(a)*(tilt||.25),0])); } line(g,P,['#fff0c8','#ffd06a','#ffb03a','#ff7a3a','#c84a1a'][k],3-k*.4); } };
const HOLE=(g,cam,p,r)=>{ g.fillStyle='#000'; const c=cam(p); g.beginPath(); g.arc(c[0],c[1],r,0,6.283); g.fill(); g.strokeStyle='rgba(255,208,106,.8)'; g.lineWidth=2; g.beginPath(); g.arc(c[0],c[1],r*1.5,0,6.283); g.stroke(); };"""
def DH(body, flat=False):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('hole',[b0, DK+RX+FX+SX+CX+HX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1916, who='in 1 · the horizon', mode='hole', slug='schwarzschild-horizon', name='A Sun Squeezed to Three Kilometres', check='R.checkHorizon()', zoom=1.35, blurb=B_,
   eli5="If you squeezed something hard enough, its gravity would get so strong that not even light could escape. That's a black hole. How small would you have to squeeze? The whole Sun would have to fit in a ball about three kilometres wide, smaller than a town! The whole Earth would have to fit inside a marble. Once squeezed that small, the edge, called the event horizon, is a one-way door: things can go in, but nothing comes out. The page squeezes the Sun down to its horizon.",
   grown="r_s = 2GM/c²: 2.954 km for one solar mass, 8.87 mm for the Earth; r_s ∝ M (Schwarzschild's 1916 solution, weeks after Einstein's field equations). Ten suns read as one gives {F:checkHorizon(10)} km and is caught. The drawing shrinks the Sun to a black disc with its horizon ring.",
   draw=DH(["",r"""
    const u=Math.min(1,(t*.25)%1.3); if(u<1){ STAR(g,cam,[0,0,0],70*(1-u)+8,'#ffd06a'); } else { HOLE(g,cam,[0,0,0],14); }
    mono(g,'the Sun inside 2GM/c² = 2.954 km',cam([-2.3,0,1.35]),A,15); mono(g,'the Earth: 8.87 mm · twice the mass, twice the size',cam([-2.3,0,-1.35]),B,13);
    """+TL('r_s = 2GM/c² = 2.954 km for one sun','the Sun squeezed down until light cannot leave: a black disc with its horizon')+r"""
    return 'a large golden sun shrinking to a small black disc ringed in gold'; """]))

sp(n='02', slot=2, when=1972, who='in 2 · the last orbits', mode='hole', slug='photon-sphere-isco', name='Where Light Goes in Circles', check='R.checkOrbits()', zoom=1.35, blurb=B_,
   eli5="Near a black hole, strange things happen to orbits. A little way outside the edge, gravity is so strong that light itself can go round and round in a circle! A bit farther out is the closest place where anything can orbit safely. Closer than that, everything spirals in. Gas swirling down toward a black hole gets squeezed and heated to millions of degrees, glowing brightly before it vanishes. That's how we spot many black holes. The page draws the light circle and the last safe orbit.",
   grown="Schwarzschild geodesics: photon sphere at 1.5 r_s, innermost stable circular orbit (ISCO) at 3 r_s; for 10 M☉ (r_s = 29.54 km): 44.31 km and 88.62 km. Inside the ISCO gas plunges; the inner disc radiates X-rays (Cygnus X-1, identified as a black hole in 1972). One sun read as ten gives {F:checkOrbits(1)} km and is caught. The drawing shows the horizon, the photon ring and the disc ending at the ISCO.",
   draw=DH(["",r"""
    DISK(g,cam,1.0,2.0,t,.3); HOLE(g,cam,[0,0,0],18); const P=[]; for(let i=0;i<=60;i++){ const a=i/60*6.283; P.push(cam([.5*Math.cos(a),.5*Math.sin(a)*.3,0])); } line(g,P,'#ffffff',1.5);
    const a=t*3; BALL(g,cam([.5*Math.cos(a),.5*Math.sin(a)*.3,0]),3,'#ffffff');
    mono(g,'photon sphere 44.31 km · last stable orbit 88.62 km',cam([-2.3,0,1.35]),A,15); mono(g,'10 suns: horizon 29.54 km',cam([-2.3,0,-1.35]),B,13);
    """+TL('photon sphere 1.5 r_s · ISCO 3 r_s','a black hole with light circling on its photon sphere (white) and a hot disc ending at the last stable orbit')+r"""
    return 'a black disc with a thin white ring around it and a glowing orange-to-white disc of gas further out'; """]))

sp(n='03', slot=3, when=1988, who='in 3 · tides', mode='hole', slug='spaghettification', name='Small Ones Stretch You Thin', check='R.checkTidal()', zoom=1.35, blurb=B_,
   eli5="If you fell feet-first into a small black hole, gravity would pull your feet much harder than your head, stretching you out like spaghetti, long before you reached the edge! Scientists really call it spaghettification. But here's the surprise: a giant black hole, millions of times heavier, is so big that at its edge the stretching is gentle, smaller than you'd ever notice. You could float right through its door without feeling a thing. The page drops a traveller into a small one and a giant one.",
   grown="Tidal acceleration across L at the horizon: Δa = 2GML/r_s³ ∝ 1/M². For 10 M☉ and L = 2 m: 2.10×10⁷ g; for Sagittarius A* (4.3×10⁶ M☉): 1.14×10⁻⁴ g. (The word is Hawking's, in his 1988 book.) One sun gives {F:checkTidal(1)} g and is caught. The drawing stretches a falling figure near a small black hole and leaves one intact near a giant one.",
   draw=DH(["",r"""
    HOLE(g,cam,[-1.3,0,0],10); HOLE(g,cam,[1.3,0,0],40); const u=(t*.3)%1, s=1+u*6; line(g,[cam([-1.3+.8*(1-u),0,-.1*s]),cam([-1.3+.8*(1-u),0,.1*s])],'#ffd06a',3);
    line(g,[cam([1.3-1.0*(1-u)-.5,0,-.1]),cam([1.3-1.0*(1-u)-.5,0,.1])],'#ffd06a',3);
    mono(g,'10 suns: 2.10×10⁷ g across 2 m',cam([-2.3,0,1.35]),A,14); mono(g,'Sgr A*: 1.14×10⁻⁴ g',cam([.3,0,1.35]),A,14); mono(g,'tides fall as 1/M²',cam([-2.3,0,-1.35]),B,13);
    """+TL('Δa = 2GML/r_s³: 2.10×10⁷ g vs 1.14×10⁻⁴ g','a traveller stretched long near a small black hole (left), untouched near a giant one (right)')+r"""
    return 'a small black disc with a gold line stretching taller as it nears, and a large black disc with a short gold line drifting in unchanged'; """]))

sp(n='04', slot=4, when=1959, who='in 4 · frozen clocks', mode='hole', slug='horizon-time-dilation', name='Clocks That Slow to a Stop', check='R.checkClock()', zoom=1.35, blurb=B_,
   eli5="Strong gravity slows time down. A clock hovering close to a black hole ticks slower than one far away: at twice the horizon's distance, it ticks about seven-tenths as fast. Closer still, it slows almost to a stop. So if you watched a friend fall in, you'd never actually see them cross: they'd seem to slow down, dim, and turn red, frozen at the edge forever. The page hangs clocks at different heights above a black hole.",
   grown="Static clocks: dτ/dt = √(1 − r_s/r): 0.7071 at 2 r_s (60 minutes there are 84.9 here), 0.0995 at 1.01 r_s, 0 at the horizon; light from there is redshifted by the same factor (gravitational redshift measured by Pound and Rebka, 1959). Hovering at 1.5 r_s read as 2 gives {F:checkClock(1.5)} and is caught. The drawing hangs clocks at several radii, their hands turning at the computed rates.",
   draw=DH(["",r"""
    HOLE(g,cam,[0,0,-1.1],18); [[4,-1.6],[2,-.4],[1.2,.6],[1.01,1.6]].forEach(([r,x])=>{ const f=Math.sqrt(1-1/r), z=-1.1+.35*r; const P=[]; for(let i=0;i<=40;i++){ const a=i/40*6.283; P.push(cam([x+.25*Math.cos(a),0,z+.25*Math.sin(a)])); } line(g,P,'#ffd06a',2); const a=t*3*f; line(g,[cam([x,0,z]),cam([x+.2*Math.sin(a),0,z+.2*Math.cos(a)])],'#ffffff',2.5); mono(g,r+' r_s: '+f.toFixed(4),cam([x-.3,0,z-.4]),B,12); });
    mono(g,'tick rate √(1 − r_s/r)',cam([-2.3,0,1.35]),A,15);
    """+TL('√(1 − 1/2) = 0.7071 at 2 r_s','clocks hung at four heights above a black hole, slowing as they near the horizon')+r"""
    return 'four gold clock faces at rising heights above a black disc, their white hands turning slower the closer they hang'; """]))

sp(n='05', slot=5, when=1974, who='in 5 · the glow', mode='hole', slug='hawking-temperature-sun', name='Colder Than Empty Space', check='R.checkHawking()', zoom=1.35, blurb=B_,
   eli5="Stephen Hawking discovered that black holes aren't completely black: thanks to quantum effects, they glow very, very faintly. But a black hole the mass of the Sun glows at only a few hundred-millionths of a degree, much colder than the faint leftover glow of the Big Bang that fills space. So right now, every real black hole soaks up more warmth than it gives off. Only a tiny black hole, lighter than the Moon, would be warm enough to break even. The page compares the black hole's glow with the sky's.",
   grown="T_H = ħc³/(8πGMk_B) = 6.169×10⁻⁸ K for one solar mass (∝ 1/M), against the CMB's 2.7255 K: stellar black holes are net absorbers today; equilibrium at M = 4.50×10²² kg, below the Moon's 7.35×10²² (Hawking, 1974). Ten suns gives {F:checkHawking(10)} K and is caught. The drawing sets the hole's faint glow against the brighter microwave sky.",
   draw=DH(["const r=R.lcg(5); const P=[]; for(let i=0;i<200;i++) P.push([r()*4.4-2.2,r()*2.2-1.1]);",r"""
    for(const p of P) dot(g,cam([p[0],0,p[1]]),2,'rgba(255,154,90,'+(.35+.3*Math.sin(t+p[0]*5)).toFixed(2)+')'); HOLE(g,cam,[0,0,0],22); for(let i=0;i<8;i++){ const a=i/8*6.283+t*.2, d=.35+((t*.1+i*.13)%1)*.3; dot(g,cam([d*Math.cos(a),0,d*Math.sin(a)]),1.2,'rgba(200,220,255,.5)'); }
    mono(g,'one sun: 6.169×10⁻⁸ K',cam([-2.3,0,1.35]),A,15); mono(g,'the sky: 2.7255 K (orange) · the hole drinks more than it glows',cam([-2.3,0,-1.35]),B,13);
    """+TL('T_H = ħc³/(8πGMk) = 6.169×10⁻⁸ K','a black hole’s faint Hawking glow (pale) against the warmer microwave sky (orange)')+r"""
    return 'a black disc in a field of warm orange speckles, with a few faint pale dots drifting off its edge'; """]))

sp(n='06', slot=6, when=1972, who='in 6 · entropy', mode='hole', slug='bekenstein-entropy', name='The Messiest Thing in Nature', check='R.checkEntropy()', zoom=1.35, blurb=B_,
   eli5="Scientists measure messiness with a number called entropy: the more ways the pieces could be arranged without you noticing, the higher it is. A young scientist named Jacob Bekenstein figured out that a black hole's messiness depends on the size of its edge, its surface area, not its volume. And it's enormous: a black hole the mass of the Sun is about a billion billion times messier than the Sun itself! Squishing a star into a black hole is the messiest thing that can happen. The page compares the two numbers.",
   grown="S/k = A/(4ℓ_P²) = 4πGM²/(ħc) = 1.049×10⁷⁷ for one solar mass, about 10¹⁹ times the Sun's own entropy (about 10⁵⁸); S ∝ area ∝ M² (Bekenstein, 1972; Hawking's temperature fixed the factor 1/4). Two suns gives 10^{F:checkEntropy(2)#2}, four times as much, and is caught. The drawing tiles the horizon's surface with Planck-sized cells.",
   draw=DH(["",r"""
    const N=26; for(let i=0;i<N;i++) for(let j=0;j<13;j++){ const a=i/N*6.283+t*.15, b=(j+.5)/13*3.1416; const p=[.9*Math.sin(b)*Math.cos(a),.9*Math.sin(b)*Math.sin(a)*.5,.9*Math.cos(b)]; dot(g,cam(p),2.2,(i+j)%2?'#ffd06a':'#7a5a2a'); }
    mono(g,'S/k = 4πGM²/ħc = 1.049×10⁷⁷ (one sun)',cam([-2.3,0,1.35]),A,15); mono(g,'the Sun itself: about 10⁵⁸ · entropy grows with area',cam([-2.3,0,-1.35]),B,13);
    """+TL('S/k = A/4ℓ_P² = 1.049×10⁷⁷','a horizon tiled with tiny cells, each one bit of its entropy (cells drawn hugely enlarged)')+r"""
    return 'a turning sphere of checkered gold and brown dots'; """]))

sp(n='07', slot=7, when=2015, who='CENTRE · GW150914', mode='hole', slug='gw150914-merger', name='The Centre: Three Suns Turned to Waves', check='R.checkMerger()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Far away, two black holes, one 36 times the Sun's mass and one 29, circled each other faster and faster until they crashed into one. But the new black hole weighed only 62 Suns. Where did three Suns' worth of stuff go? It turned into ripples in space itself, gravitational waves, carrying more power for a split second than all the stars in the universe shining together! On 14 September 2015, a billion years later, those ripples reached Earth and were caught for the first time. The page spirals the pair together and sends out the ripples.",
   grown="GW150914: m₁ = 36, m₂ = 29 → M_f = 62 M☉, 410 Mpc. E = 3 M☉c² = 5.363×10⁴⁷ J, mostly within about 0.2 s; peak power about 3.6×10⁴⁹ W. Chirp mass 28.10 M☉. Quadrupole strain estimate at 150 Hz, optimal orientation: 2.13×10⁻²¹, against the measured peak 1.0×10⁻²¹. A final mass of 65 (nothing radiated) or 32 is caught. The drawing spirals two holes together, emits expanding ripples, and leaves one.",
   draw=DH(["",r"""
    const u=(t*.15)%1; if(u<.7){ const k=u/.7, d=.9*(1-k*k)+.08, w=t*(2+20*k*k); HOLE(g,cam,[d*.55*Math.cos(w),0,d*.55*Math.sin(w)*.6],10); HOLE(g,cam,[-d*.45*Math.cos(w),0,-d*.45*Math.sin(w)*.6],9); for(let i=1;i<6;i++){ const P=[]; for(let j=0;j<=60;j++){ const a=j/60*6.283; P.push(cam([(i*.35+((t*.8)%.35))*Math.cos(a),0,(i*.35+((t*.8)%.35))*Math.sin(a)*.6])); } line(g,P,'rgba(255,208,106,'+(.6-i*.1).toFixed(2)+')',1.5); } }
    else { HOLE(g,cam,[0,0,0],14); const k=(u-.7)/.3; for(let i=0;i<4;i++){ const r=k*2.4-i*.25; if(r>0){ const P=[]; for(let j=0;j<=60;j++){ const a=j/60*6.283; P.push(cam([r*Math.cos(a),0,r*Math.sin(a)*.6])); } line(g,P,'rgba(255,255,255,'+(.8-i*.2).toFixed(2)+')',2.5); } } }
    mono(g,'36 + 29 → 62 suns · 3 suns of mass to waves',cam([-2.3,0,1.35]),A,15); mono(g,'5.363×10⁴⁷ J · chirp mass 28.10 suns',cam([-2.3,0,-1.35]),B,13);
    """+TL('E = (36 + 29 − 62) M☉c² = 5.363×10⁴⁷ J','two black holes spiralling together, faster and faster, then one, with ripples racing outward')+r"""
    return 'two black discs circling closer and faster amid gold ripples, then one black disc sending out a bright white ripple'; """]))

sp(n='08', slot=8, when=2015, who='out 1 · the chirp', mode='hole', slug='gravitational-chirp', name='A Sound You Could Hear', check='R.checkChirp()', zoom=1.35, blurb=B_,
   eli5="As the two black holes spiralled closer, they circled faster and faster, and the ripples they made rose in pitch, like a bird's chirp: from a low hum to a high whoop in a fraction of a second. The pitch is right in the range our ears can hear, so scientists turned the signal into sound, and you can listen to two black holes colliding! The page draws the chirp rising and plays its shape as a wave.",
   grown="Gravitational-wave frequency at the ISCO of total mass M: f = c³/(6^{3/2}πGM) = 67.63 Hz for 65 M☉ (f ∝ 1/M); GW150914's signal swept from 35 Hz to about 250 Hz at merger and ringdown. 6.5 suns gives {F:checkChirp(6.5)} Hz and is caught. The drawing traces the chirp waveform, its frequency and amplitude rising to the merger.",
   draw=DH(["",r"""
    const P=[]; let ph=0; const T0=1; for(let x=0;x<=.99;x+=.002){ const tau=1-x, f=35*Math.pow(tau,-3/8); ph+=f*.002*6.283*.15; P.push(cam([-2.2+x*4.4,0,.12*Math.pow(tau,-1/4)*Math.sin(ph)])); } line(g,P,'#ffd06a',2);
    const u=(t*.3)%1; line(g,[cam([-2.2+u*4.4,0,-.9]),cam([-2.2+u*4.4,0,.9])],'rgba(255,255,255,.4)',1.5);
    mono(g,'35 Hz → about 250 Hz in a fraction of a second',cam([-2.3,0,1.35]),A,15); mono(g,'last stable orbit of 65 suns: 67.63 Hz',cam([-2.3,0,-1.35]),B,13);
    """+TL('f_ISCO = c³/(6^{3/2}πGM) = 67.63 Hz','the inspiral waveform: rising in pitch and loudness up to the merger')+r"""
    return 'a gold wave getting faster and taller from left to right, with a pale scanning line'; """],flat=True))

sp(n='09', slot=9, when=2017, who='out 2 · the arm', mode='hole', slug='ligo-arm-strain', name='A Thousandth of a Proton', check='R.checkArm()', zoom=1.35, blurb=B_,
   eli5="When the ripple passed the Earth, it stretched and squeezed space by an incredibly tiny amount. The detectors, called LIGO, have arms four kilometres long, and the ripple changed their length by about four hundred times less than the width of a single proton, the tiny particle in the middle of an atom! Measuring that took lasers, mirrors hung like pendulums, and decades of work, and it won a Nobel Prize. The page stretches one arm and squeezes the other.",
   grown="ΔL = hL = 1.0×10⁻²¹ × 4 km = 4.00×10⁻¹⁸ m, 425 times smaller than a proton (1.7×10⁻¹⁵ m). Livingston and Hanford, 3000 km apart, recorded the signal 7 ms apart (Nobel 2017: Weiss, Thorne, Barish). A strain of 10⁻²⁰ gives {F:checkArm(1e-20)} m and is caught. The drawing shows the L-shaped detector, its arms stretching and squeezing in turn (exaggerated by 10¹⁷).",
   draw=DH(["",r"""
    const s=.15*Math.sin(t*3); line(g,[cam([-1.5,0,-.8]),cam([1.5+s,0,-.8])],'#ffd06a',4); line(g,[cam([-1.5,0,-.8]),cam([-1.5,0,1.0-s])],'#ffd06a',4); BALL(g,cam([1.5+s,0,-.8]),7,'#ffffff'); BALL(g,cam([-1.5,0,1.0-s]),7,'#ffffff'); BALL(g,cam([-1.5,0,-.8]),9,'#ff9a3a');
    mono(g,'4 km arms change by 4.00×10⁻¹⁸ m',cam([-2.3,0,1.35]),A,15); mono(g,'425 times smaller than a proton (motion exaggerated)',cam([-.6,0,.4]),B,12);
    """+TL('ΔL = hL = 4.00×10⁻¹⁸ m','an L-shaped interferometer: one arm stretches while the other squeezes (exaggerated 10¹⁷ times)')+r"""
    return 'a gold L shape with white mirrors at its ends, one arm lengthening as the other shortens'; """]))

sp(n='10', slot=10, when=2019, who='out 3 · M87', mode='hole', slug='m87-shadow', name='The First Picture of a Shadow', check='R.checkM87()', zoom=1.35, blurb=B_,
   eli5="In 2019, scientists showed the world the first picture of a black hole: a glowing orange ring around a dark middle, in a galaxy called M87. The black hole is six and a half billion times heavier than the Sun, but so far away that its shadow looks as small as an orange on the Moon would look from Earth! To see something that small, they linked radio telescopes all over the planet into one Earth-sized telescope. The size of the dark middle matched what Einstein's theory predicted. The page draws the ring and its shadow.",
   grown="Shadow diameter 2√27 GM/c² ≈ 10.4 GM/c²; for M87* (6.5×10⁹ M☉, 16.8 Mpc): 39.70 μas, against the Event Horizon Telescope's 42 ± 3 μas ring (April 2019 release of 2017 data). A mass a thousand times too small gives {F:checkM87(6.5e6)} μas and is caught. The drawing paints a bright, lopsided ring around a dark shadow, the brighter side where the gas moves toward us.",
   draw=DH(["",r"""
    for(let i=0;i<220;i++){ const a=i/220*6.283, br=.55+.45*Math.cos(a-1.9+.2*Math.sin(t)); const r=.85+.08*Math.sin(i*1.7+t); g.shadowColor='#ff9a3a'; g.shadowBlur=10; dot(g,cam([r*Math.cos(a),0,r*Math.sin(a)]),5,'rgba(255,'+(130+100*br|0)+',40,'+br.toFixed(2)+')'); } g.shadowBlur=0;
    mono(g,'M87*: shadow 39.70 μas (EHT: 42 ± 3)',cam([-2.3,0,1.35]),A,15); mono(g,'6.5×10⁹ suns at 16.8 Mpc',cam([-2.3,0,-1.35]),B,13);
    """+TL('2√27 GM/(c²d) = 39.70 μas','a glowing orange ring around a dark shadow, brighter on one side')+r"""
    return 'a thick glowing orange ring around a black centre, brighter toward the lower left'; """]))

sp(n='11', slot=11, when=2020, who='out 4 · our own', mode='hole', slug='sgr-a-star-s2', name='The Star That Weighed Our Black Hole', check='R.checkSgrA()', zoom=1.35, blurb=B_,
   eli5="At the very middle of our own galaxy, astronomers watched a star called S2 whip around an invisible something every sixteen years. By timing its orbit, the way you could weigh the Sun from Earth's orbit, they worked out the invisible thing weighs about four million Suns, squeezed into a space smaller than our solar system. Only a black hole fits! It won the Nobel Prize in 2020, and in 2022 we got its picture too. The page traces S2's orbit around the dark centre.",
   grown="S2: P = 16.05 yr, a = 1031 AU; Kepler M = a³/P² = 4.254×10⁶ M☉ (Genzel and Ghez, Nobel 2020). Shadow at 8.28 kpc: 53.3 μas, against the EHT's 51.8 ± 2.3 (2022). An orbit of 103 AU gives {F:checkSgrA(103)} suns and is caught. The drawing traces S2's elongated orbit around the black hole, fastest at closest approach.",
   draw=DH(["",r"""
    HOLE(g,cam,[.75,0,0],5); const e=.88, A2=1.3; const P=[]; for(let i=0;i<=120;i++){ const E=i/120*6.283; P.push(cam([A2*(Math.cos(E)-e)+.75+A2*e*0,0,A2*Math.sqrt(1-e*e)*Math.sin(E)])); } line(g,P,'rgba(255,208,106,.6)',1.5);
    let M=(t*.6)%6.283, E=M; for(let k=0;k<20;k++) E=M+e*Math.sin(E); BALL(g,cam([A2*(Math.cos(E)-e)+.75,0,A2*Math.sqrt(1-e*e)*Math.sin(E)]),6,'#ffffff');
    mono(g,'S2: 16.05 years, 1031 AU → 4.254×10⁶ suns',cam([-2.3,0,1.35]),A,15); mono(g,'shadow 53.3 μas (EHT 51.8 ± 2.3)',cam([-2.3,0,-1.35]),B,13);
    """+TL('M = a³/P² = 4.254×10⁶ M☉','the star S2 on its stretched orbit, whipping fastest past the black hole')+r"""
    return 'a long thin gold ellipse with a tiny black disc near one end and a white star racing around it'; """]))

sp(n='12', slot=12, when=1974, who='out 5 · evaporation', mode='hole', slug='black-hole-evaporation', name='Even Black Holes End', check='R.checkEvaporate()', zoom=1.35, blurb=B_,
   eli5="Because black holes glow a tiny bit, they very slowly lose weight, and the smaller they get, the faster they glow and shrink. A black hole the mass of the Sun would take an unimaginably long time to vanish: a number of years with 67 digits, way, way longer than the universe has existed. But a tiny one, born in the Big Bang with the mass of a mountain, would be finishing right about now, going out in a flash of gamma rays. Nobody has spotted one yet. The page shrinks a black hole faster and faster to its end.",
   grown="dM/dt ∝ −1/M² ⇒ lifetime 5120πG²M³/(ħc⁴) = 2.10×10⁶⁷ yr for one solar mass (10⁵⁷ times the present age); a primordial hole of 1.73×10¹¹ kg would end now, in a final gamma-ray burst not yet observed (Hawking, 1974). Ten suns gives 10^{F:checkEvaporate(10)#2} years and is caught. The drawing shrinks a black hole as its glow brightens, ending in a flash.",
   draw=DH(["",r"""
    const u=(t*.2)%1, M=Math.cbrt(1-u); if(M>.05){ HOLE(g,cam,[0,0,0],30*M); g.shadowColor='#c8e0ff'; g.shadowBlur=8/M; for(let i=0;i<10;i++){ const a=i/10*6.283+t, d=(30*M+10)/200; dot(g,cam([d*Math.cos(a)*3,0,d*Math.sin(a)*3]),1.5+2*(1-M),'#c8e0ff'); } g.shadowBlur=0; } else { g.shadowColor='#ffffff'; g.shadowBlur=60; BALL(g,cam([0,0,0]),30,'#ffffff'); g.shadowBlur=0; }
    mono(g,'one sun: 2.10×10⁶⁷ years',cam([-2.3,0,1.35]),A,15); mono(g,'born with 1.73×10¹¹ kg at the Big Bang: ending now',cam([-2.3,0,-1.35]),B,13);
    """+TL('t = 5120πG²M³/(ħc⁴) = 2.10×10⁶⁷ yr','a black hole shrinking ever faster, its glow brightening, ending in a flash (time hugely compressed)')+r"""
    return 'a black disc shrinking while pale sparks around it brighten, ending in a white flash'; """]))

sp(n='13', slot=13, when=1993, who='out 6 · the Page time', mode='hole', slug='page-time-information', name='Where Does the Information Go?', check='R.checkPage()', zoom=1.35, blurb=B_,
   eli5="Here's the biggest puzzle about black holes. If you throw a book into one, and the black hole later glows away completely, is everything that was written in the book gone forever? The rules of physics say information should never be truly lost. A scientist named Don Page worked out that if the information does come back out, it must start showing up about two-thirds of the way through the black hole's life. Whether it really does, and how, scientists are still arguing about. That's why this page is marked AMBER. The page plots the information curve rising and falling.",
   grown="If evaporation is unitary, the radiation's entanglement entropy follows the Page curve: rising with the radiated entropy until it equals the remaining Bekenstein entropy (half gone, M → M/√2), then falling. With t ∝ M³, the turn comes at 1 − (1/√2)³ = 64.64% of the lifetime (Page, 1993). AMBER: the timing follows from the area law; the mechanism is unsettled (recent 'island' calculations reproduce the curve). A quarter of the entropy gives {F:checkPage(0.25)} and is caught. The drawing plots the Page curve against the naive ever-rising one.",
   draw=DH(["",r"""
    const X=x=>-2.2+x*4.4, Sbh=x=>Math.pow(1-x,2/3), Srad=x=>1-Math.pow(1-x,2/3); const P=[], Q=[]; for(let x=0;x<=1;x+=.01){ P.push(cam([X(x),0,-1+Math.min(Srad(x),Sbh(x))*1.8])); Q.push(cam([X(x),0,-1+Srad(x)*1.8])); }
    line(g,Q,'rgba(255,122,122,.5)',2); line(g,P,'#ffd06a',3.5); line(g,[cam([X(.6464),0,-1]),cam([X(.6464),0,1])],'rgba(255,255,255,.4)',1.5); mono(g,'Page time 64.64%',cam([X(.6464)+.05,0,1.0]),A,13);
    mono(g,'gold: if information escapes · red: if it is lost',cam([-2.3,0,1.35]),A,14); mono(g,'AMBER: unsettled',cam([-2.3,0,-1.35]),'#ffb03a',13); mono(g,'fraction of the lifetime →',cam([.8,0,-1.25]),B,12);
    """+TL('t_Page = 1 − (1/√2)³ = 64.64% of the life','the entanglement of the radiation: rising then falling if information escapes (gold), rising forever if not (red) · AMBER')+r"""
    return 'a gold arch rising and falling, peaking right of centre, beside a red curve that keeps rising'; """],flat=True))

sp(n='14', slot=None, when=None, who='the critic of all', mode='hole', slug='critic-of-the-black-holes', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because the information puzzle isn't solved. It throws out three ideas. 'Black holes suck in everything around them like a vacuum cleaner': no, if the Sun turned into a black hole, the Earth would keep orbiting exactly the same. 'Any black hole would tear you apart at its edge': no, giant ones are gentle there. And 'black holes last forever': no, they slowly glow away. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages' functions: accepted 'twice as heavy, twice as wide' (r_s ratio computed) and 'GW150914 turned three suns into waves' (centre re-run); rejected 'it sucks in everything' (identical pull at 1 AU), 'any black hole tears you apart at its horizon' (Sagittarius A*: 1.14×10⁻⁴ g), 'black holes last forever' (2.10×10⁶⁷ years). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below, where a fault shared by every shelf is now proved once per run and credited to each. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('hole',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'it does not suck',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the merger · weakest: the Page time',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/hole_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv19=slot_svg
def slot_svg(slot, when, who): return _sv19(slot,when,who).replace('the expansion','black holes')
