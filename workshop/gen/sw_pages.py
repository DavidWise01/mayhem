exec(open('/home/claude/mayhem/cr_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("cr:['#0c0404','#6a2a1a']};","cr:['#0c0404','#6a2a1a'],sw:['#02060a','#1a4a5a']};")
INK = INK.replace("} else if(mode==='cr'){", "} else if(mode==='sw'){ g.globalAlpha=.08; g.strokeStyle='#5aff9a'; for(let i=0;i<9;i++){ g.beginPath(); for(let x=0;x<=k2.w;x+=12){ const y=k2.h*(.08+i*.025)+6*Math.sin(x*.02+i); x?g.lineTo(x,y):g.moveTo(x,y); } g.stroke(); } } else if(mode==='cr'){",1)
assert INK!=_o and "mode==='sw'" in INK
ART = ART.replace("const P={cr:","const P={sw:['#06202a','#02060a','#010304'],cr:")
ART = ART.replace("||kind==='cr'){","||kind==='cr'||kind==='sw'){")
assert "sw:['#06202a'" in ART and "kind==='sw'" in ART
def DC(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('sw',["const PRI='#5aff9a',SUN='#ffd27a',MAG='#7ad0ff',RED='#ff6a5a';"+b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+GX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1958, who='in 1 · the wind', mode='sw', slug='parker-solar-wind', name='The Sun Breathes Out', check='R.checkWind()', zoom=1.35, blurb=B_,
   eli5="The Sun's outer air, the corona, is so hot, about a million degrees, that the Sun's gravity can't hold it in. In 1958 a young scientist named Eugene Parker worked out that it must be leaking away all the time, blowing out in every direction as a wind of tiny charged particles. Many people thought he was wrong, until in 1962 the Mariner 2 spacecraft flew out and measured it. The solar wind rushes past Earth at about four hundred kilometres every second, a million miles an hour, and still takes about four and a third days to get here, because the Sun is so far away. It never stops blowing.",
   grown="Parker (1958), measured by Mariner 2 (1962): at about 400 km/s and 5 protons/cm³ the wind takes 4.33 days to cross 1 AU and presses with 1.34 nPa. Metres read as kilometres is caught. The drawing streams particles from the Sun to Earth.",
   draw=DC(["",r"""
    const S0=cam([-1.9,0,.1]); g.shadowColor=SUN; g.shadowBlur=30; BALL(g,S0,30,SUN); g.shadowBlur=0; BALL(g,cam([1.8,0,.1]),9,MAG);
    for(let i=0;i<26;i++){ const ph=(t*.25+i*.037)%1, a=((i*41)%26)/26*1.2-.6; dot(g,cam([-1.6+ph*3.3,0,.1+a*(.2+ph*.9)]),2,'rgba(255,210,122,'+(1-ph*.6).toFixed(2)+')'); }
    mono(g,'the Sun',cam([-2.1,0,-.45]),SUN,12); mono(g,'Earth',cam([1.65,0,-.2]),MAG,12);
    mono(g,'about 400 km/s · 5 protons per cm³',cam([-2.1,0,-.95]),A,12); mono(g,'4.33 days to cross · presses with 1.34 nPa',cam([-2.1,0,-1.2]),A,12);
    TOPL(g,'Parker 1958, Mariner 2 1962',cam([-2.3,0,1.35]),A,14);
    """+TL('the solar wind: 4.33 days at 400 km/s','particles (gold) streaming out from the Sun and past Earth (blue); sizes and distance not to scale')+r"""
    return 'a large glowing gold Sun on the left, gold dots fanning out to the right toward a small blue Earth'; """]))

sp(n='02', slot=2, when=1931, who='in 2 · the shield', mode='sw', slug='chapman-ferraro-magnetopause', name='Where the Wind Stops', check='R.checkMagnetopause()', zoom=1.35, blurb=B_,
   eli5="Earth is a giant magnet, and magnets push back on charged particles. When the solar wind arrives, Earth's magnetic field pushes against it, like a boat's bow pushing against a river. The wind gets squeezed around Earth and slides past, leaving a long, bubble-shaped hollow where we live, safe inside. On the side facing the Sun, the edge of the bubble sits where the wind's push and the magnet's push are exactly equal. Do the sum and it comes out at about ten times Earth's own radius, about sixty-five thousand kilometres away. When a storm makes the wind push harder, the edge gets shoved closer.",
   grown="Chapman and Ferraro (1931): (2B₀)²/2μ₀ · r⁻⁶ = ρv²; with B₀ = 31200 nT and 1.34 nPa the day-side boundary sits at 10.2 Earth radii (65285 km). A field in µT read as nT is caught. The drawing bends the wind round a bubble with Earth inside.",
   draw=DC(["",r"""
    const E0=[1.1,0,0]; BALL(g,cam(E0),9,MAG); const R=.55*(1-.04*Math.sin(t)); const P=[]; for(let a=-1.35;a<=1.35;a+=.05){ P.push(cam([E0[0]-R*Math.cos(a)/Math.sqrt(1+Math.sin(a)*Math.sin(a)*0),0,R*Math.sin(a)*1.6])); } line(g,P,PRI,3);
    for(let i=0;i<7;i++){ const z=-.9+i*.3, ph=(t*.3+i*.13)%1, x=-2.1+ph*2.6; const x2=Math.min(x,E0[0]-R-.1); dot(g,cam([x2,0,z+(x>E0[0]-R-.1?Math.sign(z||.1)*(x-(E0[0]-R-.1))*.6:0)]),2.5,SUN); }
    mono(g,'solar wind →',cam([-2.1,0,1.05]),SUN,12); mono(g,'boundary: 10.2 Earth radii',cam([1.35,0,.75]),PRI,12); mono(g,'Earth',cam([1.25,0,-.15]),MAG,11);
    mono(g,'field pressure ∝ 1/r⁶ = wind pressure 1.34 nPa',cam([-2.1,0,-1.3]),A,12); TOPL(g,'Chapman and Ferraro, 1931',cam([-2.3,0,1.35]),A,14);
    """+TL('the magnetopause: 10.2 Earth radii out','the solar wind (gold) stopped and turned at the edge of Earth’s magnetic bubble (green); schematic')+r"""
    return 'gold dots flowing right and piling against a green curved boundary in front of a small blue Earth'; """]))

sp(n='03', slot=3, when=1958, who='in 3 · the belts', mode='sw', slug='van-allen-belts-1958', name='The Counter That Went Quiet', check='R.checkBelts()', zoom=1.35, blurb=B_,
   eli5="America's first satellite, Explorer 1, went up in 1958 carrying a Geiger counter, a clicker that counts radiation. High up, the counter suddenly went silent. Had the radiation disappeared? No! James Van Allen realised there was so much radiation that the counter was swamped and choking. Earth is wrapped in two doughnut-shaped belts of trapped particles, held by its magnetic field. A particle there spins around in a circle much smaller than the belt, so the magnet keeps hold of it, like a marble rolling round inside a bowl. Astronauts and satellites cross the belts quickly, because they're dangerous.",
   grown="Explorer 1 (31 January 1958): the counter saturated; at L = 1.5 the field is 9244 nT and a 10 MeV proton gyrates on 50 km, 193 times smaller than its orbit: trapped. A 10 GeV proton is caught. The drawing wraps two belts round Earth.",
   draw=DC(["",r"""
    BALL(g,cam([0,0,0]),14,MAG); for(const [r,col,w] of [[.55,RED,6],[1.15,PRI,10]]){ const P=[]; for(let a=0;a<=6.3;a+=.05) P.push(cam([r*Math.cos(a),r*Math.sin(a)*.5,r*.35*Math.sin(a)])); g.globalAlpha=.75; line(g,P,col,w); g.globalAlpha=1; }
    const u=t*1.3; dot(g,cam([.55*Math.cos(u),.55*Math.sin(u)*.5,.55*.35*Math.sin(u)]),4,'#ffffff');
    mono(g,'inner belt (protons)',cam([-2.2,0,.95]),RED,12); mono(g,'outer belt (electrons)',cam([.75,0,.95]),PRI,12);
    mono(g,'at 1.5 Earth radii a 10 MeV proton circles on 50 km: 193× smaller',cam([-2.2,0,-1.3]),A,12); TOPL(g,'Explorer 1, 1958',cam([-2.3,0,1.35]),A,14);
    """+TL('the Van Allen belts: particles held by the field','two rings of trapped particles around Earth: the inner (red) and the outer (green); schematic')+r"""
    return 'a blue Earth inside a small red ring and a larger green ring, with a white dot orbiting on the red ring'; """]))

sp(n='04', slot=4, when=1957, who='in 4 · the lights', mode='sw', slug='aurora-oxygen-lines', name='Green Below, Red Above', check='R.checkAurora()', zoom=1.35, blurb=B_,
   eli5="The northern lights happen when tiny electrons, steered by Earth's magnetic field, rain down into the air near the poles and bump into the gas up there. When an electron hits an oxygen atom, the atom gets excited and then lets go of the extra energy as a flash of coloured light. Oxygen can glow green or red. The green comes from lower down, about a hundred to two hundred and fifty kilometres up. The red comes from higher, where the air is so thin that an atom can wait the long time it needs to glow red before another atom bumps into it and spoils it. So the curtains are green at the bottom and red on top.",
   grown="Atomic oxygen: 557.7 nm (2.223 eV) at about 100–250 km; 630.0 nm (1.968 eV) above about 250 km, where collisions are rare enough for the slow red transition. Two lines of one energy are caught. The drawing hangs curtains green below and red above.",
   draw=DC(["",r"""
    for(let i=0;i<34;i++){ const x=-1.6+i*.1, s=.12*Math.sin(i*.6+t*.8); const lo=-.7+.1*Math.sin(i*.9), mid=lo+.9, hi=mid+.45; g.globalAlpha=.55; line(g,[cam([x+s,0,lo]),cam([x+s*1.5,0,mid])],PRI,4); g.globalAlpha=.35; line(g,[cam([x+s*1.5,0,mid]),cam([x+s*2,0,hi])],RED,4); g.globalAlpha=1; }
    line(g,[cam([-2,0,-1]),cam([2,0,-1])],'#40606a',2);
    mono(g,'red 630.0 nm · 1.968 eV · above 250 km',cam([-2.25,0,1.0]),RED,12); mono(g,'green 557.7 nm · 2.223 eV · 100–250 km',cam([-2.25,0,-1.25]),PRI,12);
    TOPL(g,'the aurora: oxygen’s two lines',cam([-2.3,0,1.35]),A,14);
    """+TL('the aurora: green 557.7 nm below, red 630.0 nm above','curtains of light: green where oxygen glows at 100–250 km, red above about 250 km; schematic')+r"""
    return 'wavy vertical curtains of green light topped with fainter red above a dark ground line'; """]))

sp(n='05', slot=5, when=1859, who='in 5 · Carrington', mode='sw', slug='carrington-1859', name='The Day the Telegraph Burned', check='R.checkCarrington()', zoom=1.35, blurb=B_,
   eli5="On 1 September 1859, an English astronomer named Richard Carrington was drawing sunspots when two blinding white patches of light burst out of the Sun. It was the first solar flare anyone ever recorded. The next night, the sky went wild. Northern lights glowed so far south that people saw them in Cuba, and in some places they were bright enough to read a newspaper by. Telegraph wires sparked, some telegraph paper caught fire, and some operators sent messages with the batteries unplugged! The cloud from the Sun had raced here in less than a day, about six times faster than the normal wind.",
   grown="1 September 1859, Carrington and Hodgson: the first recorded flare; the cloud arrived in about 17.6 h, an average of 2361 km/s against a usual 400 (4.33 days); about −900 nT on the Dst ruler. Days read as hours is caught. The drawing races the cloud against the ordinary wind.",
   draw=DC(["",r"""
    const X=h=>-1.6+h/104*3.4, u=(t*.25)%1; line(g,[cam([-1.6,0,-.65]),cam([1.8,0,-.65])],'#40606a',2);
    for(const [z,h,col,l] of [[.4,17.6,RED,'Carrington cloud: 17.6 h · 2361 km/s'],[-.2,104,SUN,'ordinary wind: 4.33 days · 400 km/s']]){ const x=-1.6+Math.min(1,u*104/h)*(X(h)+1.6); line(g,[cam([-1.6,0,z]),cam([x,0,z])],col,4); BALL(g,cam([x,0,z]),6,col); mono(g,l,cam([-1.6,0,z+.18]),col,12); }
    mono(g,'hours to Earth →',cam([.6,0,-.85]),B,11); mono(g,'about −900 nT · telegraphs sparked · aurora over Cuba',cam([-2.2,0,-1.3]),A,12);
    TOPL(g,'Carrington, 1 September 1859',cam([-2.3,0,1.35]),A,14);
    """+TL('Carrington 1859: 17.6 hours from Sun to Earth','the 1859 cloud (red) arriving in 17.6 hours against the ordinary wind (gold) at 4.33 days')+r"""
    return 'a short red line ending in a ball above a long gold line ending in a ball, both racing to the right'; """]))

sp(n='06', slot=6, when=1989, who='in 6 · Quebec', mode='sw', slug='hydro-quebec-1989', name='Ninety Seconds to Dark', check='R.checkQuebec()', zoom=1.35, blurb=B_,
   eli5="In March 1989, a big solar storm shook Earth's magnetic field. A changing magnetic field makes electricity flow in the ground, and under Quebec in Canada the rock is very old and hard, so the electricity couldn't spread out through it. Instead it squeezed into the power lines and flooded the giant transformers. In about a minute and a half, the whole province's power grid fell over. Six million people were left in the dark and cold for about nine hours. It was a winter night. Power companies have been building in protection ever since.",
   grown="13 March 1989: −589 nT; ground currents through the Canadian Shield saturated Hydro-Québec’s transformers; the grid fell in about 90 s; 6 million people for about 9 hours (54 million person-hours). A −58.9 nT storm is caught. The drawing turns a grid of lights off in a sweep.",
   draw=DC(["",r"""
    const u=(t*.2)%1; for(let i=0;i<12;i++) for(let j=0;j<5;j++){ const x=-1.9+i*.3, z=-.7+j*.25, off=(i/12)<u*1.4; dot(g,cam([x,0,z]),4,off?'#1a2a30':SUN); }
    line(g,[cam([-2,0,.6]),cam([1.6,0,.6])],MAG,2);
    mono(g,'ground current → the grid',cam([-2,0,.75]),MAG,12); mono(g,'−589 nT · 90 seconds · 6 million people · about 9 hours',cam([-2.2,0,-1.3]),A,12);
    TOPL(g,'Hydro-Québec, 13 March 1989',cam([-2.3,0,1.35]),A,14);
    """+TL('Quebec 1989: 6 million people dark for 9 hours','a grid of lights (gold) going dark from left to right as the ground current (blue) arrives; schematic')+r"""
    return 'rows of gold dots switching to dark from left to right under a blue line'; """]))

sp(n='07', slot=7, when=1957, who='CENTRE · the ruler', mode='sw', slug='ring-current-dst', name='The Centre: One Ruler for Every Storm', check='R.checkDst()', zoom=1.3, blurb=B_,
   eli5="This is the middle. How do you compare storms from different centuries? With one ruler. When a storm hits, it pumps charged particles into a giant ring of electric current that circles Earth, and that current pushes against Earth's own magnet, so the magnetic field at the ground gets a tiny bit weaker. Four magnetic observatories near the equator measure the dip, and their average is called Dst. The bigger the dip, the more energy is stored in the ring. May 2024 dipped four hundred and twelve, Quebec 1989 five hundred and eighty-nine, Carrington about nine hundred. One ruler, every storm.",
   grown="Dst from four low-latitude observatories; Dessler–Parker–Sckopke: ΔB/B₀ = −(2/3)E_ring/E_dip with E_dip = 8.39×10¹⁷ J: −412 nT ↔ 1.66×10¹⁶ J, −589 ↔ 2.38×10¹⁶, −900 ↔ 3.63×10¹⁶. No drop is caught. The drawing circles the ring current and sets the storms on one ruler.",
   draw=DC(["",r"""
    BALL(g,cam([-1.3,0,.25]),12,MAG); const P=[]; for(let a=0;a<=6.3;a+=.05) P.push(cam([-1.3+.55*Math.cos(a),.55*Math.sin(a),.25])); g.globalAlpha=.8; line(g,P,PRI,5); g.globalAlpha=1;
    const ph=t*.9; dot(g,cam([-1.3+.55*Math.cos(ph),.55*Math.sin(ph),.25]),4,'#ffffff');
    const X=d=>-.2+d/900*2.2; for(const [z,d,col,l] of [[.55,412,PRI,'May 2024: −412 nT'],[.05,589,SUN,'Quebec 1989: −589 nT'],[-.45,900,RED,'Carrington 1859: about −900 nT']]){ const w=Math.min(1,.5+(t*.3)%1); slab(g,cam,-.2,-.2+(X(d)+.2)*w,-.05,.05,z-.08,z+.08,col,.9); mono(g,l,cam([-.2,0,z+.17]),col,12); }
    mono(g,'ring energy: 1.66, 2.38, 3.63 ×10¹⁶ J',cam([-2.2,0,-1.3]),A,12); TOPL(g,'the ring current and Dst',cam([-2.3,0,1.35]),A,14);
    """+TL('Dst: one ruler for every storm','the ring current (green) circling Earth, and three storms on the Dst scale: 2024, 1989, 1859')+r"""
    return 'a blue Earth inside a green ring on the left and three horizontal bars of growing length on the right'; """]))

sp(n='08', slot=8, when=2022, who='out 1 · Starlink', mode='sw', slug='starlink-february-2022', name='Thirty-Eight Fall', check='R.checkStarlink()', zoom=1.35, blurb=B_,
   eli5="In February 2022, a rocket carried forty-nine Starlink internet satellites up to a low starting orbit, about two hundred and ten kilometres up, where they would check themselves before climbing higher. The very next day a small solar storm arrived. It wasn't a big one, but it warmed the thin upper air, which made it puff up and get thicker where the satellites were flying, like running into fog that suddenly turned to syrup. The extra air dragged on them and they couldn't climb out. Thirty-eight of the forty-nine fell back down and burned up. A small storm, a big loss.",
   grown="3 February 2022: 49 satellites at about 210 km; a minor-to-moderate storm raised neutral density 50–125% at 200–400 km; drag ∝ density, so decay ran 1.50–2.25 times faster; 38 of 49 (78%) re-entered. No density rise is caught. The drawing drops 38 of a row of 49.",
   draw=DC(["",r"""
    const u=(t*.2)%1; line(g,[cam([-2.1,0,-1]),cam([2.1,0,-1])],'#40606a',2); for(let i=0;i<49;i++){ const x=-2+i*4/48, lost=((i*19)%49)<38, z=lost?.55-Math.min(1.45,u*1.6*(.6+((i*13)%10)/25)):.55; dot(g,cam([x,0,Math.max(-.98,z)]),3,lost?RED:PRI); }
    mono(g,'staging orbit, about 210 km',cam([-2.1,0,.75]),A,12); mono(g,'11 kept (green) · 38 lost (red): 78%',cam([-2.1,0,-1.25]),A,12);
    TOPL(g,'Starlink, February 2022: air density up 50–125%',cam([-2.3,0,1.35]),A,13);
    """+TL('Starlink 2022: 38 of 49 lost to a minor storm','a row of 49 satellites: 38 (red) sink through the thickened air; 11 (green) hold')+r"""
    return 'a row of small dots, most red and sinking toward a ground line, a few green staying up'; """]))

sp(n='09', slot=9, when=2024, who='out 2 · May 2024', mode='sw', slug='may-2024-g5', name='The Night Everyone Saw It', check='R.checkMay2024()', zoom=1.35, blurb=B_,
   eli5="In May 2024, one big sunspot group threw several clouds at Earth, one after another. They arrived together and made the strongest storm in more than twenty years, the top rating, G5. All over the world, people who had never seen the northern lights stepped outside and saw them, even in places like Florida and Mexico, and their phone cameras saw even more colour than their eyes. Satellites had to dodge the thicker air, and scientists later found two new radiation belts had formed for a while. It was a huge storm, and still less than half as strong as Carrington's.",
   grown="10–11 May 2024: the first G5 (Kp 9) since 2003; Dst −412 nT, sixth-largest since 1957; daily Ap 271, second to 280 (November 1960); aurora far toward the equator; two extra belts between the Van Allen belts; 46% of the Carrington level. Calling it Carrington-class is caught. The drawing sets it against 1859.",
   draw=DC(["",r"""
    for(let i=0;i<40;i++){ const x=-2.1+i*.105, h=.25+.15*Math.sin(i*.7+t); g.globalAlpha=.4; line(g,[cam([x,0,.55]),cam([x,0,.55+h])],PRI,4); } g.globalAlpha=1;
    for(const [z,d,col,l] of [[0,412,PRI,'May 2024: −412 nT (46%)'],[-.55,900,RED,'Carrington: about −900 nT']]){ slab(g,cam,-2,-2+d/900*3.6*Math.min(1,.5+(t*.3)%1),-.05,.05,z-.1,z+.1,col,.9); mono(g,l,cam([-2,0,z+.2]),col,12); }
    mono(g,'G5, Kp 9 · daily Ap 271 (record 280, 1960)',cam([-2.2,0,-1.3]),A,12); TOPL(g,'10–11 May 2024',cam([-2.3,0,1.35]),A,14);
    """+TL('May 2024: G5, −412 nT, under half of 1859','aurora (green) across the top; the storm’s Dst (green bar) against the Carrington storm (red bar)')+r"""
    return 'green aurora strands along the top, a medium green bar and a long red bar below'; """]))

sp(n='10', slot=10, when=2012, who='out 3 · the near miss', mode='sw', slug='july-2012-near-miss', name='It Missed', check='R.checkNearMiss()', zoom=1.35, blurb=B_,
   eli5="On 23 July 2012, the Sun threw out one of the fastest clouds ever seen, more than three thousand kilometres per second. It was just as powerful as the Carrington storm. But it didn't fly toward us. It crossed Earth's path around the Sun at a spot where Earth had been about nine days earlier. Luckily, a spacecraft called STEREO-A was sitting right there and measured everything. If it had been launched about a week earlier, it would have hit us, and with all our power grids and satellites today, the damage could have been enormous.",
   grown="23 July 2012: more than 3000 km/s (13.9 h to cross 1 AU at that speed); crossed Earth’s orbit where Earth had been about nine days before; measured by STEREO-A; Carrington-class by its strength. An ordinary 400 km/s cloud is caught. The drawing sends the cloud across the orbit behind Earth.",
   draw=DC(["",r"""
    const S0=[0,0,0]; g.shadowColor=SUN; g.shadowBlur=22; BALL(g,cam(S0),14,SUN); g.shadowBlur=0; const P=[]; for(let a=0;a<=6.3;a+=.04) P.push(cam([1.1*Math.cos(a),1.1*Math.sin(a),0])); line(g,P,'#40606a',1.5);
    const ea=1.0+.02*Math.sin(t*.3); BALL(g,cam([1.1*Math.cos(ea),1.1*Math.sin(ea),0]),7,MAG); const ca=.15, u=(t*.25)%1; dot(g,cam([1.1*Math.cos(ca),1.1*Math.sin(ca),0]),5,'#ffffff');
    for(let k=0;k<12;k++){ const r=.15+u*1.3, a=ca-.25+k*.045; dot(g,cam([r*Math.cos(a),r*Math.sin(a),0]),2.5,RED); }
    mono(g,'over 3000 km/s · STEREO-A measured it',cam([-2.2,0,-1.05]),RED,12); mono(g,'Earth had been there about 9 days earlier',cam([-2.2,0,-1.3]),A,12);
    TOPL(g,'23 July 2012: the near miss',cam([-2.3,0,1.35]),A,14);
    """+TL('July 2012: a Carrington-class cloud that missed','the cloud (red) crossing Earth’s orbit behind Earth (blue), where STEREO-A (white) sat; schematic')+r"""
    return 'a glowing gold Sun with a grey orbit circle, a blue Earth on it, and a red arc of dots spreading toward a white dot behind Earth'; """]))

sp(n='11', slot=11, when=774, who='out 4 · the tree rings', mode='sw', slug='miyake-774-tree-rings', name='The Trees Remember', check='R.checkMiyake()', zoom=1.35, blurb=B_,
   eli5="Trees make a new ring every year, and each ring keeps a little record of the air from that year, including a special kind of carbon, carbon-14, which is made when particles from space hit the air. In 2012 a Japanese scientist named Fusa Miyake found that in the year 774 the amount of carbon-14 jumped up suddenly, about twenty times more than its normal change from year to year. Trees all over the world show the same jump, and so does ice at the poles. The best explanation is a gigantic burst of particles from the Sun, at least five times stronger than anything measured since. It happened before, so it can happen again.",
   grown="Miyake (2012): a rise of about 1.2% in ¹⁴C in rings of 774–775, about 20 times the normal year-to-year change; worldwide in trees and in ¹⁰Be in polar ice; a solar particle event at least five times stronger than any instrumentally recorded. A rise ten times too small is caught. The drawing plots carbon-14 by year with the step.",
   draw=DC(["",r"""
    const X=y=>-1.9+(y-740)/80*3.8; const P=[]; for(let y=740;y<=820;y+=.5){ let v=-.5+.012*Math.sin(y*1.7); if(y>=774.5) v+=1.1*Math.pow(.967,y-774.5); P.push(cam([X(y),0,v])); } line(g,P,PRI,3);
    for(let i=0;i<8;i++){ const r=.08+i*.06; const P2=[]; for(let a=0;a<=6.3;a+=.2) P2.push(cam([1.55+r*Math.cos(a),0,.75+r*Math.sin(a)*.9])); line(g,P2,i===5?RED:'#8a6a4a',i===5?2.5:1); }
    mono(g,'774: +1.2%, about 20× normal',cam([-2.1,0,.95]),RED,12); mono(g,'carbon-14 in the rings, by year (740 → 820)',cam([-2.2,0,-1.1]),A,12);
    mono(g,'one burst, at least 5× any measured since',cam([-2.2,0,-1.35]),A,12); TOPL(g,'Miyake 2012: the year 774',cam([-2.3,0,1.35]),A,14);
    """+TL('774: carbon-14 jumps 1.2% in one year','carbon-14 in tree rings by year (green) with the step in 774, and a cross-section with the ring marked (red)')+r"""
    return 'a green line that is flat then jumps up and slowly decays, beside concentric brown rings with one red ring'; """]))

sp(n='12', slot=12, when=2015, who='out 5 · the warning', mode='sw', slug='l1-warning-time', name='An Hour of Warning, or Ten Minutes', check='R.checkWarning()', zoom=1.35, blurb=B_,
   eli5="How do we see a storm coming? Telescopes watch the Sun, so we can see a cloud leave a day or more before it arrives. But the most important thing, which way the cloud's magnetism points, we can't tell from far away. If it points opposite to Earth's field, the cloud plugs straight in and the storm is strong. So we park spacecraft at a special balance point, L1, a million and a half kilometres toward the Sun, like a lookout on a hill. An ordinary wind passes the lookout about an hour before it reaches us. A Carrington-fast cloud? About ten minutes.",
   grown="L1 at about 1.5 million km: a 400 km/s wind takes 63 minutes from there to Earth; a 2361 km/s cloud 10.6 minutes; departure is seen a day or more ahead, but the southward field that sets the strength is known only at L1. L1 at 1.5 thousand km is caught. The drawing runs a cloud from L1 to Earth at both speeds.",
   draw=DC(["",r"""
    const S0=cam([-2,0,.1]); g.shadowColor=SUN; g.shadowBlur=20; BALL(g,S0,18,SUN); g.shadowBlur=0; BALL(g,cam([1.8,0,.1]),8,MAG); dot(g,cam([.9,0,.1]),5,'#ffffff');
    line(g,[cam([.9,0,-.25]),cam([1.8,0,-.25])],'#40606a',1.5); const u=(t*.25)%1; BALL(g,cam([.9+.9*Math.min(1,u*6.0),0,-.45]),5,RED); BALL(g,cam([.9+.9*u,0,-.65]),5,SUN);
    mono(g,'L1 watchpoint',cam([.45,0,.35]),A,12); mono(g,'Earth',cam([1.65,0,.35]),MAG,12);
    mono(g,'1.5 million km: 63 min at 400 km/s · 10.6 min at 2361 km/s',cam([-2.2,0,-1.1]),A,12); mono(g,'the field direction is known only here',cam([-2.2,0,-1.35]),A,12);
    TOPL(g,'the warning from L1',cam([-2.3,0,1.35]),A,14);
    """+TL('warning time from L1: 63 minutes, or 10.6','the watchpoint at L1 (white) between the Sun and Earth, and two clouds crossing the last stretch: fast (red) and ordinary (gold); not to scale')+r"""
    return 'a gold Sun on the left, a white dot near a small blue Earth on the right, with a red ball and a gold ball moving at different speeds below'; """]))

sp(n='13', slot=13, when=2026, who='out 6 · the next big one?', mode='sw', slug='next-carrington-odds', name='When Is the Next Big One?', check='R.checkNext()', zoom=1.35, blurb=B_,
   eli5="Everybody wants to know: when will the next Carrington storm hit? Honestly, nobody knows. One scientist looked at fifty years of storms in 2014 and estimated about a twelve percent chance in any ten years. Others, using different records and different maths, got numbers from under one percent to around ten percent or more. We don't even know exactly how strong Carrington itself was, somewhere between about eight hundred fifty and eleven hundred on the Dst ruler. We know these storms happen, and the trees prove bigger ones have too. When the next one comes is still a mystery, so this page is AMBER.",
   grown="Riley (2014): about 12% per decade; other estimates from below 1% to around 10% or more; the Carrington −Dst itself uncertain (a 2024 estimate: about 850–1100 nT). AMBER. Declaring the next one predicted is caught. The drawing sets the estimates on one scale under a question.",
   draw=DC(["",r"""
    const E=[['below 1%',.8,MAG],['about 5%',5,SUN],['about 12% (Riley 2014)',12,RED]]; E.forEach(([l,p,col],i)=>{ const z=.2-i*.4, w=p/12*3.2*(.95+.05*Math.sin(t+i)); slab(g,cam,-2,-2+Math.max(.05,w),-.05,.05,z-.08,z+.08,col,.85); mono(g,l,cam([-2,0,z+.17]),col,12); });
    slab(g,cam,-.6,1.6,-.05,.05,.75,1.05,'rgba(255,176,58,.15)',1); mono(g,'the next one = ?',cam([-.3,0,.85]),'#ffb03a',17);
    mono(g,'chance of a Carrington-class storm in ten years',cam([-2.2,0,-1.1]),A,12); mono(g,'AMBER: estimates disagree; nobody can say when',cam([-2.2,0,-1.35]),'#ffb03a',13);
    TOPL(g,'the next big one?',cam([-2.3,0,1.35]),A,15);
    """+TL('the next Carrington-class storm: unknown · AMBER','three published-style estimates of the chance per decade (bars) beneath an unanswered question; middle bar illustrative')+r"""
    return 'three horizontal bars of different lengths, blue, gold and red, below an amber box reading the next one = ?'; """]))

CRITIC_PAGE('sw',slug='critic-of-space-weather',motto='the Sun reaches the ground',motto_col='#5aff9a',strongest='the Dst ruler',weakest='the next big one',eli5=
   "The grumpy judge checks all thirteen: twelve solid, one AMBER because nobody can say when the next Carrington storm will come. It throws out three ideas. 'May 2024 was as strong as Carrington': no, it was less than half. 'A slow wind could do it': no, the 1859 cloud crossed in under a day, six times faster than usual. 'We can predict the next one': not yet. It keeps two: a small storm really did bring down satellites, and Earth's magnet really does hold the wind about ten Earth-widths away. Then it re-checks every earlier shelf too.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'a minor storm can bring down satellites' and 'Earth’s field holds the solar wind about ten Earth radii out'; rejected 'May 2024 was as strong as the Carrington storm' (46%), 'a slow solar wind could cause a Carrington storm' (a 104-hour crossing is 400 km/s), 'we can predict when the next Carrington-class storm will come' (AMBER). A blind colony is rejected; the cumulative ledger runs below.")
_bp='/home/claude/mayhem/sw_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv40=slot_svg
def slot_svg(slot, when, who): return _sv40(slot,when,who).replace("cosmic-rays","space-weather")
