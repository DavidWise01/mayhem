exec(open('/home/claude/mayhem/sw_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("sw:['#02060a','#1a4a5a']};","sw:['#02060a','#1a4a5a'],lt:['#05030c','#3a2a6a']};")
INK = INK.replace("} else if(mode==='sw'){", "} else if(mode==='lt'){ g.globalAlpha=.07; g.strokeStyle='#c8b6ff'; for(let i=0;i<5;i++){ g.beginPath(); let x=k2.w*(.15+i*.18), y=0; g.moveTo(x,y); while(y<k2.h*.3){ y+=14; x+=9*Math.sin(y*.31+i*2.1); g.lineTo(x,y); } g.stroke(); } } else if(mode==='sw'){",1)
assert INK!=_o and "mode==='lt'" in INK
ART = ART.replace("const P={sw:","const P={lt:['#1a1030','#05030c','#020106'],sw:")
ART = ART.replace("||kind==='sw'){","||kind==='sw'||kind==='lt'){")
assert "lt:['#1a1030'" in ART and "kind==='lt'" in ART
def DC(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('lt',["const PRI='#c8b6ff',BOLT='#f4f0ff',SPR='#ff4a5a',GAM='#7affff',ICE='#9ad0ff';"+b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+GX+b1], **kw)
B_='(blurb from the check)'
_ZZ=r"""const ZZ=(x0,z0,x1,z1,n,s)=>{ const P=[cam([x0,0,z0])]; for(let k=1;k<n;k++){ const u=k/n; P.push(cam([x0+(x1-x0)*u+.12*Math.sin(k*2.7+s)+.06*Math.sin(k*7.1+s*3),0,z0+(z1-z0)*u])); } P.push(cam([x1,0,z1])); return P; };"""
sp(n='01', slot=1, when=1752, who='in 1 · the rod', mode='lt', slug='franklin-rod-1752', name='The Key and the Point', check='R.checkRod()', zoom=1.35, blurb=B_,
   eli5="Long ago, nobody knew what lightning was. In 1752 Benjamin Franklin flew a kite into a thunderstorm, with a metal key tied to the string, and when he brought his knuckle near the key, a spark jumped. Lightning was electricity! Then he had a clever idea. Air is very hard to break: a storm's electric push is about three hundred times too weak to make a spark through ordinary air. But a sharp metal point squeezes that push into a tiny spot and makes it a thousand times stronger, strong enough to break the air right there. So a pointed metal rod on a roof gives lightning an easy road to the ground, away from the house.",
   grown="Franklin (1752). Under a storm the ground field is about 10 kV/m, 300 times short of the 3 MV/m breakdown; a 10 m rod with a 1 cm tip enhances it by h/r = 1000 to 10 MV/m: the air breaks down at the point first. A blunt rod (h/r = 1) is caught. The drawing raises a rod under a cloud and gathers the field lines on its tip.",
   draw=DC(["",_ZZ+r"""
    slab(g,cam,-2,2,-.3,.3,.9,1.2,'rgba(90,80,130,.85)',1); line(g,[cam([-2.2,0,-1]),cam([2.2,0,-1])],'#40384a',2); line(g,[cam([.9,0,-1]),cam([.9,0,-.25])],ICE,4); dot(g,cam([.9,0,-.22]),4,BOLT);
    for(let i=0;i<9;i++){ const x=-1.6+i*.4, P=[]; for(let u=0;u<=1;u+=.05){ const z=.88-u*1.1, pull=Math.pow(u,2.2); P.push(cam([x+(.9-x)*pull,0,z])); } g.globalAlpha=.55; line(g,P,PRI,1.5); g.globalAlpha=1; }
    mono(g,'10 kV/m under the storm: 300× short of 3 MV/m',cam([-2.2,0,-1.15]),A,12); mono(g,'a 1 cm tip on 10 m: 1000×, 10 MV/m',cam([-2.2,0,-1.38]),PRI,12);
    mono(g,'rod',cam([1.05,0,-.6]),ICE,12); TOPL(g,'Franklin, 1752',cam([-2.3,0,1.35]),A,14);
    """+TL('the lightning rod: a point makes the field 1000× stronger','field lines (violet) from the cloud bending onto the tip of a rod (blue); schematic')+r"""
    return 'a dark cloud band on top, a blue rod on the right, violet lines curving down onto its tip'; """]))

sp(n='02', slot=2, when=1752, who='in 2 · the cloud', mode='lt', slug='charging-the-cloud', name='Ice Rubbing Ice', check='R.checkCloud()', zoom=1.35, blurb=B_,
   eli5="How does a cloud get charged? Inside a thundercloud, strong winds blow upward, carrying tiny ice crystals and little soft hailstones called graupel. They crash into each other millions of times, and every bump swaps a tiny bit of electric charge, a bit like rubbing a balloon on your hair. The light crystals get blown to the top, carrying plus charge. The heavy hailstones sink to the middle, carrying minus charge. Pile up enough, and the cloud is like a giant battery of about a hundred million volts. One lightning stroke dumps about five coulombs, enough energy to run a home for a few weeks, gone in a blink.",
   grown="Graupel–ice collisions in the updraft separate charge: positive crystals rise, negative pellets stay mid-cloud; a stroke lowers about 5 C from about 100 MV: Q·V = 5×10⁸ J, about 139 kWh. A cloud at zero volts is caught. The drawing separates plus and minus in a rising column.",
   draw=DC(["",r"""
    for(let i=0;i<60;i++){ const ph=(t*.15+i*.0167)%1, up=(i%2===0), x=-1.2+((i*37)%60)/60*2.4, z=up?-.9+ph*2:-.9+ph*1; dot(g,cam([x,0,Math.min(1.1,z)]),up?3:5,up?SPR:ICE); }
    mono(g,'+ crystals rise',cam([1.4,0,.9]),SPR,12); mono(g,'− pellets stay low',cam([1.4,0,-.1]),ICE,12);
    mono(g,'5 C at 100 MV: 5×10⁸ J, about 139 kWh',cam([-2.2,0,-1.3]),A,12); TOPL(g,'charging a thundercloud',cam([-2.3,0,1.35]),A,14);
    """+TL('the cloud: plus rises, minus stays','small positive crystals (red) carried up; heavier negative pellets (blue) lower in the cloud; schematic')+r"""
    return 'a column of small red dots rising to the top and larger blue dots lower down'; """]))

sp(n='03', slot=3, when=1968, who='in 3 · the leader', mode='lt', slug='stepped-leader', name='Feeling the Way Down', check='R.checkLeader()', zoom=1.35, blurb=B_,
   eli5="Lightning doesn't jump from the cloud to the ground all at once. First a faint, almost invisible finger of charge feels its way down, in little jumps of tens of metres, stopping, branching, trying again, like someone going down a dark staircase one step at a time. This is the stepped leader, and it takes about twenty-five thousandths of a second to come down five kilometres. When it gets close to the ground, tiny sparks reach up to meet it from trees, poles and rooftops. Whichever one touches first decides where the lightning strikes.",
   grown="The stepped leader descends in jumps of tens of metres, branching; at about 200 km/s average it crosses 5 km in 25 ms; upward sparks rise from the ground to meet it. A leader faster than the return stroke is caught. The drawing grows a branching leader step by step.",
   draw=DC(["",_ZZ+r"""
    const u=Math.min(1,(t*.3)%1.3); const n=Math.max(2,Math.floor(u*14)); const P=ZZ(-.3,1.1,.2,1.1-u*2,n,1.3); line(g,P,PRI,2.5);
    if(n>6) line(g,ZZ(-.15,.45,-.9,.45-u*.9,5,4),PRI,1.5); if(n>9) line(g,ZZ(.05,-.05,.8,-.5,4,7),PRI,1.2);
    line(g,[cam([-2.2,0,-1]),cam([2.2,0,-1])],'#40384a',2); if(u>.9) line(g,[cam([.2,0,-1]),cam([.2,0,-.8])],BOLT,2);
    mono(g,'steps of tens of metres · 200 km/s · 5 km in 25 ms',cam([-2.2,0,-1.3]),A,12); TOPL(g,'the stepped leader',cam([-2.3,0,1.35]),A,14);
    """+TL('the stepped leader: 5 km in 25 ms','a faint branching channel (violet) growing down from the cloud in steps; a spark (white) rising to meet it')+r"""
    return 'a violet zigzag line growing down from the top with two side branches, toward a ground line'; """]))

sp(n='04', slot=4, when=1968, who='in 4 · the stroke', mode='lt', slug='return-stroke', name='Five Times the Sun', check='R.checkReturn()', zoom=1.35, blurb=B_,
   eli5="The moment the leader touches a spark from the ground, the path is complete, and WHOOSH: a huge rush of electricity races back up the path at a third of the speed of light. That is the bright flash you actually see, the return stroke. It carries about thirty thousand amps, thousands of times more than a house uses, through a channel only as wide as your thumb. That tiny channel gets hotter than anything on Earth's surface: about thirty thousand degrees, five times hotter than the surface of the Sun. It's all over in a few millionths of a second.",
   grown="Return stroke: at about c/3 it climbs 5 km in 50 µs; peak about 30 kA (up to 300 kA); a channel 1–2 cm wide at about 30000 K, 5.2× the Sun's 5800 K surface. A 3000 K channel is caught. The drawing sends the bright pulse up the leader's path and compares the temperatures.",
   draw=DC(["",_ZZ+r"""
    const P=ZZ(-.6,1.1,-.4,-1,14,1.3), u=(t*.6)%1, k=Math.floor((1-u)*P.length); line(g,P,'rgba(200,182,255,.35)',2); g.shadowColor=BOLT; g.shadowBlur=18; line(g,P.slice(k),BOLT,4); g.shadowBlur=0;
    for(const [z,T,col,l] of [[.5,30000,BOLT,'channel: 30000 K'],[0,5800,'#ffd27a','Sun’s surface: 5800 K']]){ slab(g,cam,.4,.4+T/30000*1.7,-.05,.05,z-.08,z+.08,col,.85); mono(g,l,cam([.4,0,z+.18]),col,12); }
    mono(g,'30 kA (up to 300) · c/3 · 5 km in 50 µs',cam([-2.2,0,-1.3]),A,12); TOPL(g,'the return stroke',cam([-2.3,0,1.35]),A,14);
    """+TL('the return stroke: 30000 K, 5.2× the Sun’s surface','the bright pulse (white) climbing the channel; bars: channel against the Sun’s surface temperature')+r"""
    return 'a zigzag channel on the left with a bright white glowing part, two bars on the right, a long white one and a short gold one'; """]))

sp(n='05', slot=5, when=1968, who='in 5 · thunder', mode='lt', slug='thunder-shock', name='Count to Three', check='R.checkThunder()', zoom=1.35, blurb=B_,
   eli5="Why does lightning make thunder? The flash heats the air in its path so fast, in millionths of a second, that the air has no time to move out of the way gently. It explodes outward faster than sound, BANG, and that shock spreads out and turns into the long rumble you hear. Light reaches you almost instantly, but sound is slow: it takes about three seconds to travel one kilometre. So when you see a flash, count the seconds until the thunder and divide by three. That's how many kilometres away the lightning was. Fifteen seconds? Five kilometres.",
   grown="Channel pressure jumps past 10 atm; the expansion is supersonic, a shock relaxing into the rumble; at 343 m/s sound needs 2.92 s per km: flash-to-bang ÷ 3 = km; thunder is rarely heard beyond about 15 km (44 s). Sound at light speed is caught. The drawing spreads the shock ring from the channel.",
   draw=DC(["",_ZZ+r"""
    line(g,ZZ(-1.4,1.1,-1.3,-1,12,2),BOLT,2.5); for(let k=0;k<4;k++){ const r=((t*.25+k*.25)%1)*1.8, Pc=[]; for(let a=-1.5;a<=1.5;a+=.05) Pc.push(cam([-1.35+r*Math.cos(a),0,.05+r*Math.sin(a)*.42])); g.globalAlpha=Math.max(.25,1-r/1.8)*.8; line(g,Pc,PRI,2); } g.globalAlpha=1;
    mono(g,'1 km in 2.92 s · count the seconds, divide by 3',cam([-2.2,0,-1.15]),A,12); mono(g,'rarely heard past 15 km (44 s)',cam([-2.2,0,-1.38]),PRI,12);
    TOPL(g,'thunder: the shock of a hot channel',cam([-2.3,0,1.35]),A,14);
    """+TL('thunder: 2.92 seconds per kilometre','the shock (violet rings) spreading outward from the channel (white); schematic')+r"""
    return 'a white zigzag on the left with violet rings spreading out to the right'; """]))

sp(n='06', slot=6, when=1968, who='in 6 · the flicker', mode='lt', slug='dart-leader-flicker', name='Why It Flickers', check='R.checkFlicker()', zoom=1.35, blurb=B_,
   eli5="Have you noticed lightning sometimes flickers, like a light being switched on and off very quickly? That's because one flash is usually several strokes down the same path. After the first stroke, the path stays hot and easy for a little while, so if there's more charge in the cloud, a new leader, called a dart leader, zooms straight down the old path without stepping, and another stroke follows. They come about twenty to fifty thousandths of a second apart. Four strokes, forty thousandths of a second apart, make a flash lasting about an eighth of a second: just long enough for your eyes to see it flicker.",
   grown="After a pause of about 20–50 ms a dart leader runs down the warm channel, unstepped; 4 strokes 40 ms apart last about 120 ms. Zero strokes is caught. The drawing plots the strokes on a time line; the drawing reports its own count.",
   draw=DC(["",r"""
    const X=ms=>-1.9+ms/160*3.6; line(g,[cam([-1.9,0,-.6]),cam([1.8,0,-.6])],'#40384a',2); let ns=0;
    for(let k=0;k<4;k++){ const ms=k*40, on=((t*60)%200)>=ms; ns++; slab(g,cam,X(ms)-.03,X(ms)+.03,-.05,.05,-.6,.6-.12*k,on?BOLT:'rgba(200,182,255,.3)',.95); mono(g,ms+' ms',cam([X(ms)-.1,0,-.8]),B,11); }
    window.__count={strokes:ns};
    mono(g,'4 strokes, 40 ms apart: 120 ms, long enough to see',cam([-2.2,0,-1.15]),A,12); mono(g,'each later stroke rides a dart leader down the warm path',cam([-2.2,0,-1.38]),PRI,12);
    TOPL(g,'one flash, several strokes',cam([-2.3,0,1.35]),A,14);
    """+TL('the flicker: 4 strokes in 120 ms','strokes (white bars) along a time line, each about 40 ms after the last')+r"""
    return 'four vertical bars of falling height spaced along a horizontal time line, lighting up in turn'; """]))

sp(n='07', slot=7, when=1752, who='CENTRE · the threshold', mode='lt', slug='breakdown-threshold', name='The Centre: The Air Gets Easier to Break', check='R.checkBreakdown()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Air is normally a good insulator: it stops electricity. To make a spark through air at the ground, you need a huge electric push, about three million volts for every metre. But the higher you go, the thinner the air, and thin air is much easier to break, because the electrons have more room to speed up before they bump into anything. The push needed halves about every five kilometres up. At seventy-five kilometres high, it takes less than a hundred volts per metre. That one curve explains this whole shelf: why rods need sharp points, why leaders creep, and why strange red sprites flash way above the storms.",
   grown="E_b ≈ 3 MV/m × n/n₀ with n/n₀ = e^(−h/7.2 km) (halving every 5.0 km): 374 kV/m at 15 km, 90 V/m at 75 km, 11 V/m at 90 km. Air that does not thin is caught. The drawing plots the threshold on a log scale against height, with the storm, the gamma flashes and the sprites placed on it.",
   draw=DC(["",r"""
    const Z=h=>-1.1+h/90*2.3, X=lg=>-1.6+(lg-1)/(6.6-1)*3.2; const P=[]; for(let h=0;h<=90;h+=1){ P.push(cam([X(Math.log10(3e6*Math.pow(Math.E,-h/7.2))),0,Z(h)])); } line(g,P,PRI,3);
    for(const [lg,lab] of [[1,'10 V/m'],[3,'1 kV/m'],[5,'100 kV/m']]){ line(g,[cam([X(lg),0,-1.15]),cam([X(lg),0,-1.08])],B,1.5); mono(g,lab,cam([X(lg)-.15,0,-1.3]),B,10); }
    slab(g,cam,-1.75,-1.55,-.05,.05,Z(2),Z(12),'rgba(90,80,130,.85)',1); mono(g,'storm',cam([-1.2,0,Z(6)]),ICE,11);
    slab(g,cam,-1.75,-1.55,-.05,.05,Z(50),Z(90),'rgba(255,74,90,.6)',1); mono(g,'sprites 50–90 km',cam([-2.1,0,Z(43)]),SPR,11);
    const yy=Z(75); dot(g,cam([X(Math.log10(90)),0,yy]),5,SPR); mono(g,'75 km: 90 V/m',cam([X(Math.log10(90))+.15,0,yy+.14]),SPR,11);
    dot(g,cam([X(Math.log10(3e6)),0,Z(0)]),5,BOLT); mono(g,'ground: 3 MV/m',cam([.15,0,Z(0)+.12]),BOLT,11);
    TOPL(g,'breakdown falls with the air',cam([-2.3,0,1.35]),A,14);
    """+TL('the breakdown threshold: 3 MV/m at the ground, 90 V/m at 75 km','the field needed to break air (violet) against height: a straight line on a log scale, because it falls by the same factor every 5 km; the storm (dark) and the sprite layer (red) marked')+r"""
    return 'a violet curve sweeping from the lower right up to the upper left, with a dark band low and a red band high on the left'; """]))

sp(n='08', slot=8, when=1989, who='out 1 · sprites', mode='lt', slug='red-sprites-1989', name='Red Above the Storm', check='R.checkSprites()', zoom=1.35, blurb=B_,
   eli5="Pilots told stories for years about red flashes high above thunderstorms, but scientists didn't believe them. Then, one night in 1989, a team from the University of Minnesota was testing a special night camera, and by accident it caught a strange red flash far above a distant storm. Now we call them sprites. When a very strong lightning stroke suddenly empties charge from the top of a cloud, the electric push above the storm jumps for a moment, and way up high, fifty to ninety kilometres, where the air is so thin it's easy to break, it lights up the nitrogen in the air with a red glow, shaped like jellyfish and carrots, for just a few thousandths of a second.",
   grown="A strong positive stroke removes cloud-top charge; the field above the storm jumps for a few ms and exceeds breakdown above about 50 km (2892 V/m there, 11 V/m at 90 km); nitrogen glows red between 50 and 90 km; first video 1989, University of Minnesota, by accident. An upside-down layer is caught. The drawing hangs red tendrils above a storm.",
   draw=DC(["",r"""
    slab(g,cam,-1.6,1.6,-.3,.3,-1,-.5,'rgba(90,80,130,.85)',1); const fl=((t*.5)%1)<.5;
    for(let i=0;i<7;i++){ const x=-.6+i*.2, top=.95+.08*Math.sin(i*2), P=[cam([x,0,top]),cam([x+.03*Math.sin(i),0,.25])]; g.globalAlpha=fl?.9:.25; line(g,P,SPR,4); for(let k=0;k<3;k++) line(g,[cam([x,0,.3]),cam([x-.08+k*.08,0,.05])],'rgba(160,90,255,.8)',1.5); }
    g.globalAlpha=1; mono(g,'90 km',cam([1.4,0,.95]),B,11); mono(g,'50 km',cam([1.4,0,.25]),B,11); mono(g,'storm top',cam([1.75,0,-.55]),ICE,11);
    mono(g,'first caught on video 1989, by accident, in Minnesota',cam([-2.2,0,-1.3]),A,12); TOPL(g,'sprites',cam([-2.3,0,1.35]),A,14);
    """+TL('sprites: red light 50–90 km up','red columns with violet tendrils flashing above a storm (dark); schematic')+r"""
    return 'a dark band at the bottom with red vertical streaks above it, flashing, each with short violet roots'; """]))

sp(n='09', slot=9, when=1989, who='out 2 · elves', mode='lt', slug='elves-ring', name='A Ring Faster Than a Camera', check='R.checkElves()', zoom=1.35, blurb=B_,
   eli5="Every lightning stroke sends out a burst of radio waves at the speed of light. When that burst reaches the bottom of the ionosphere, about ninety kilometres up, it heats the electrons there and makes them glow for an instant. Because the burst spreads out like a ripple on a pond, the glow is a ring that grows wider and wider. In just one thousandth of a second, the ring can be almost six hundred kilometres across! It's far too fast for your eyes, so these glowing rings were only found with special cameras. Scientists named them ELVES.",
   grown="The stroke's radio pulse reaches the ionosphere at 90 km; ring radius r(t) = √((ct)² − h²): after 1 ms the pulse has gone 300 km and the ring is 572 km across. A pulse still below the ionosphere is caught. The drawing widens the ring over the stroke.",
   draw=DC(["",r"""
    const u=(t*.4)%1, ct=90+u*210, r=Math.sqrt(Math.max(0,ct*ct-8100))/300*1.9; dot(g,cam([0,0,-.9]),5,BOLT); line(g,[cam([0,0,-.9]),cam([0,0,-.55])],BOLT,2);
    const P=[]; for(let a=0;a<=6.3;a+=.05) P.push(cam([r*Math.cos(a),r*Math.sin(a)*.7,.6])); g.globalAlpha=.85; line(g,P,SPR,4); g.globalAlpha=1;
    mono(g,'ionosphere, 90 km',cam([-2.2,0,1.0]),B,11); mono(g,'after 1 ms: 572 km across',cam([-2.2,0,-1.1]),SPR,12); mono(g,'the pulse travels at light speed',cam([-2.2,0,-1.35]),A,12);
    TOPL(g,'elves',cam([-2.3,0,1.35]),A,14);
    """+TL('elves: a ring 572 km across in 1 ms','the radio pulse from a stroke (white) lighting a widening ring (red) at the bottom of the ionosphere; schematic')+r"""
    return 'a white point low in the middle and a red ellipse high above it, widening'; """]))

sp(n='10', slot=10, when=1994, who='out 3 · gamma flashes', mode='lt', slug='terrestrial-gamma-flashes', name='Gamma Rays From Thunderstorms', check='R.checkTGF()', zoom=1.35, blurb=B_,
   eli5="In 1994, a satellite built to look for gamma rays from exploding stars far across the universe noticed something nobody expected: short bursts of gamma rays coming from Earth, from above thunderstorms! Gamma rays are the most energetic light there is. How can a storm make them? Inside the strong electric push of a storm, a few very fast electrons get pushed faster than the air can slow them down. They run away, knock loose more electrons, which run away too, an avalanche, and when they finally crash, they give off gamma rays. Thunderstorms are natural particle accelerators.",
   grown="BATSE (1994) saw millisecond gamma flashes from above storms; runaway electrons multiply in an avalanche and radiate bremsstrahlung at MeV energies, later measured up to about 20 MeV; the runaway threshold is about 0.28 MV/m at the ground, 11 times below breakdown, 35 kV/m at 15 km. A runaway threshold at breakdown is caught. The drawing sends an avalanche upward out of a storm.",
   draw=DC(["",r"""
    slab(g,cam,-1.4,1.4,-.3,.3,-1,-.3,'rgba(90,80,130,.85)',1); const u=(t*.4)%1;
    for(let k=0;k<5;k++){ const n=1<<k, z=-.3+k*.25*u*2; for(let j=0;j<n;j++){ const x=(j-(n-1)/2)*.12*(1+k*.2); dot(g,cam([x,0,Math.min(1.05,z)]),3,GAM); } }
    for(let i=0;i<6;i++){ const a=-.5+i*.2; line(g,[cam([0,0,1.0]),cam([Math.sin(a)*.9,0,1.0+Math.cos(a)*.25])],'rgba(122,255,255,.5)',1.5); }
    mono(g,'1 → 2 → 4 → 8 → 16: the avalanche',cam([1.0,0,.2]),GAM,12); mono(g,'runaway above 0.28 MV/m at the ground · 35 kV/m at 15 km',cam([-2.2,0,-1.3]),A,12);
    TOPL(g,'BATSE, 1994',cam([-2.3,0,1.35]),A,14);
    """+TL('gamma flashes: electrons run away and multiply','an avalanche of fast electrons (cyan) doubling as it climbs out of the storm (dark), giving off gamma rays; schematic')+r"""
    return 'a dark storm band at the bottom with rows of cyan dots doubling upward and short cyan rays fanning at the top'; """]))

sp(n='11', slot=11, when=2017, who='out 4 · the megaflash', mode='lt', slug='megaflash-829-km', name='Eight Hundred Twenty-Nine Kilometres', check='R.checkMegaflash()', zoom=1.35, blurb=B_,
   eli5="Most lightning bolts are less than ten kilometres long. But on 22 October 2017, over the Great Plains of the United States, a single flash ran sideways through a giant storm system for eight hundred and twenty-nine kilometres, from eastern Texas all the way to near Kansas City. It lasted seven and a half seconds. Nobody saw the whole thing from the ground; it was found later, hidden in satellite pictures, and in 2025 the World Meteorological Organization made it the world record, sixty-one kilometres longer than the old record from 2020.",
   grown="22 October 2017: 829 km (±8) in 7.4 s, 112 km/s on average; found in reprocessed satellite data, certified by the WMO in 2025; 61 km beyond the 768 km flash of 2020; most flashes are under 10 km. Calling the old record the new one is caught. The drawing runs the flash across a map strip, to scale with an ordinary flash.",
   draw=DC(["",_ZZ+r"""
    const u=Math.min(1,(t*.25)%1.2), L=3.8; line(g,[cam([-1.9,0,-.2]),cam([1.9,0,-.2])],'#40384a',1.5);
    const P=ZZ(-1.9,.2,-1.9+L*u,.25,Math.max(2,Math.floor(u*30)),2.2); g.shadowColor=PRI; g.shadowBlur=10; line(g,P,BOLT,2); g.shadowBlur=0;
    slab(g,cam,-1.9,-1.9+L*10/829,-.05,.05,-.45,-.35,'#ffd27a',.95); mono(g,'an ordinary flash: under 10 km',cam([-1.9,0,-.6]),'#ffd27a',11);
    mono(g,'Texas',cam([-1.9,0,.5]),B,11); mono(g,'Kansas City',cam([1.0,0,.5]),B,11);
    mono(g,'829 km in 7.4 s · old record 768 km (2020)',cam([-2.2,0,-1.3]),A,12); TOPL(g,'22 October 2017',cam([-2.3,0,1.35]),A,14);
    """+TL('the megaflash: 829 km in 7.4 seconds','the record flash (white) running across a scale bar against an ordinary flash (gold), to scale')+r"""
    return 'a long white zigzag running left to right across the canvas above a tiny gold bar'; """]))

sp(n='12', slot=12, when=2017, who='out 5 · the bolt from the blue', mode='lt', slug='bolt-from-the-blue', name='If You Can Hear It', check='R.checkBlue()', zoom=1.35, blurb=B_,
   eli5="Here's a rule that keeps people safe: when thunder roars, go indoors. Why, even if the storm looks far away and the sky above you is blue? Because lightning can shoot out of the side of a storm and come down ten kilometres away, or even further, under a clear sky. That's called a bolt from the blue. And thunder can be heard out to about fifteen kilometres. So if you can hear thunder at all, you're close enough to be struck. Cars and real buildings with wires and pipes are safe places; trees, tents and open fields are not.",
   grown="Flashes can leave a storm's side and strike 10 km or more away under clear sky; thunder from 10 km takes 29 s and is heard to about 15 km: hearing it means being in range. Zero distance is caught. The drawing arcs a flash out of the storm's side onto clear ground.",
   draw=DC(["",_ZZ+r"""
    slab(g,cam,-2,-.4,-.3,.3,.4,1.1,'rgba(90,80,130,.85)',1); line(g,[cam([-2.2,0,-1]),cam([2.2,0,-1])],'#40384a',2); const on=((t*.5)%1)<.3;
    const P=[]; for(let u=0;u<=1;u+=.04){ const x=-.4+u*2.2, z=.7+.4*Math.sin(u*Math.PI)-u*1.7+.05*Math.sin(u*40); P.push(cam([x,0,z])); } g.globalAlpha=on?1:.25; line(g,P,BOLT,2.5); g.globalAlpha=1;
    mono(g,'10 km out, under blue sky',cam([.6,0,.95]),ICE,12); mono(g,'thunder: 29 s from 10 km · heard to about 15 km',cam([-2.2,0,-1.2]),A,12); mono(g,'hear thunder? go indoors',cam([-2.2,0,-1.42]),PRI,13);
    TOPL(g,'the bolt from the blue',cam([-2.3,0,1.35]),A,14);
    """+TL('the bolt from the blue: 10 km from the storm','a flash (white) arcing out of the side of a storm (dark) to ground under clear sky; schematic')+r"""
    return 'a dark cloud on the left and a white arc flashing out of its side down to the ground on the right'; """]))

sp(n='13', slot=13, when=2012, who='out 6 · ball lightning?', mode='lt', slug='ball-lightning-2012', name='The Glowing Ball', check='R.checkBall()', zoom=1.35, blurb=B_,
   eli5="For hundreds of years, people have told stories of glowing balls, from golf-ball to beach-ball size, that float slowly through the air during storms for a few seconds and then vanish, sometimes even drifting through windows. Scientists weren't sure it was real. Then in 2012 in China, cameras set up to film ordinary lightning caught one by luck, glowing for about one and a half seconds. Its light showed silicon, iron and calcium, the stuff dirt is made of, so maybe the lightning boiled some soil into a burning ball. But that's one ball, once. How they float, and how they get through glass, nobody can explain yet. AMBER.",
   grown="July 2012, Qinghai: a ball caught by chance for 1.64 s; spectrum with silicon, iron and calcium, supporting the soil-vapour idea (Abrahamson 2000); one event, laboratory balls far smaller, floating and passing glass unexplained. AMBER. Declaring it understood is caught. The drawing drifts a ball beside its strike, with its three lines under a question.",
   draw=DC(["",_ZZ+r"""
    line(g,ZZ(-1.6,1.1,-1.5,-1,12,3),'rgba(244,240,255,.4)',2); line(g,[cam([-2.2,0,-1]),cam([2.2,0,-1])],'#40384a',2);
    const u=(t*.15)%1, bx=-1.3+u*1.6, bz=-.75+.08*Math.sin(t*1.7); g.shadowColor='#ffb03a'; g.shadowBlur=24; BALL(g,cam([bx,0,bz]),10,'#ffd27a'); g.shadowBlur=0;
    for(const [x,l,col] of [[.6,'Si',ICE],[1.0,'Fe','#ffb03a'],[1.4,'Ca',SPR]]){ line(g,[cam([x,0,.1]),cam([x,0,.6])],col,4); mono(g,l,cam([x-.05,0,-.08]),col,12); }
    slab(g,cam,.3,2.0,-.05,.05,.8,1.1,'rgba(255,176,58,.15)',1); mono(g,'how does it float? = ?',cam([.4,0,.9]),'#ffb03a',14);
    mono(g,'Qinghai, July 2012: 1.64 s, soil elements in its light',cam([-2.2,0,-1.2]),A,12); mono(g,'AMBER: one event is not a theory',cam([-2.2,0,-1.42]),'#ffb03a',13);
    TOPL(g,'ball lightning?',cam([-2.3,0,1.35]),A,15);
    """+TL('ball lightning: one spectrum, no theory · AMBER','a glowing ball (gold) drifting beside its strike, its three spectral lines (Si, Fe, Ca) under an open question')+r"""
    return 'a faint zigzag on the left, a glowing gold ball drifting near the ground, three coloured vertical lines on the right under an amber box'; """]))

CRITIC_PAGE('lt',slug='critic-of-lightning',motto='the air gets easier to break',motto_col='#c8b6ff',strongest='the breakdown curve',weakest='ball lightning',eli5=
   "The grumpy judge checks all thirteen: twelve solid, one AMBER because nobody can explain ball lightning yet. It throws out three ideas. 'The storm's own push is enough to break the air': no, three hundred times too weak, which is why lightning needs leaders and points. 'Thunder travels as fast as the flash': no, sound takes about three seconds per kilometre. 'We understand ball lightning': not yet. It keeps two: lightning really is five times hotter than the Sun's surface, and one flash really did run eight hundred twenty-nine kilometres. Then it re-checks every earlier shelf too.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'lightning is hotter than the surface of the Sun' and 'one flash can run hundreds of kilometres'; rejected 'the storm’s own field is enough to break air down' (300 times short), 'thunder travels as fast as the flash' (2.92 s per km), 'we understand ball lightning' (AMBER). A blind colony is rejected; the cumulative ledger runs below.")
_bp='/home/claude/mayhem/lt_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv_lt=slot_svg
def slot_svg(slot, when, who): return _sv_lt(slot,when,who).replace("space-weather","lightning")
