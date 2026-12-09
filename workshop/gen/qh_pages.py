exec(open('/home/claude/mayhem/sc_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("sc:['#06101a','#2a5a7a']};","sc:['#06101a','#2a5a7a'],qh:['#0c0a16','#5a3a7a']};")
INK = INK.replace("} else if(mode==='sc'){", "} else if(mode==='qh'){ g.globalAlpha=.18; for(let i=0;i<36;i++){ const x=(i*73.1)%k2.w, y=(i*47.9)%k2.h, r=6+(i%4)*3; g.strokeStyle=i%2?'#ffd06a':'#7ae0ff'; g.beginPath(); g.arc(x,y,r,0,5.2); g.stroke(); } } else if(mode==='sc'){",1)
assert INK!=_o and "mode==='qh'" in INK
ART = ART.replace("const P={sc:","const P={qh:['#2a1a4a','#0c0a16','#05040a'],sc:")
ART = ART.replace("||kind==='sc'){","||kind==='sc'||kind==='qh'){")
assert "qh:['#2a1a4a'" in ART and "kind==='qh'" in ART
# fix 29.1: the caption helper wraps. The headline shrinks to fit 86% of the canvas; the caption breaks into lines at that width.
_FT='\'700 \'+_s+\'px "Cinzel","Trajan Pro","Cormorant Garamond",Georgia,serif\''
def TL(a,b): return r"""{ const _w=k2.w*.86; let _s=20; g.font="""+_FT+r"""; while(g.measureText('"""+a+r"""').width>_w&&_s>11){ _s--; g.font="""+_FT+r"""; } txt(g,'"""+a+r"""',[k2.w*.07,k2.h*.12],A,_s); g.font='700 14px "Courier Prime","Courier New",monospace'; let _l='', _y=k2.h*.19, _n=1; for(const _x of '"""+b+r"""'.split(' ')){ const _t=_l?_l+' '+_x:_x; if(g.measureText(_t).width>_w&&_l){ mono(g,_l,[k2.w*.07,_y],B,14); _l=_x; _y+=18; _n++; } else _l=_t; } if(_l) mono(g,_l,[k2.w*.07,_y],B,14); window.ERIS_TLW=Math.max(window.ERIS_TLW||0,_n); }"""
QHX=r"""const HALLBAR=(g,cam,t)=>{ slab(g,cam,-1.8,1.8,-.5,.5,-.35,-.25,'#2a1a4a',.95); };"""
def DQ(body, flat=False):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('qh',[b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1879, who='in 1 · the Hall voltage', mode='qh', slug='hall-voltage', name='The Sideways Push', check='R.checkHall()', zoom=1.35, blurb=B_,
   eli5="Imagine running down a hallway while a strong wind blows from the side. You'd drift toward one wall. Electricity flowing through a flat strip of metal does the same thing in a magnet: the magnet pushes the moving electrons sideways, so they pile up on one edge and leave the other edge empty. That pile-up makes a small voltage across the strip, called the Hall voltage, discovered by a student named Edwin Hall in 1879. Normally, the stronger the magnet, the bigger the push, in a smooth straight line. The page shows electrons drifting along the strip and bending toward one side.",
   grown="Hall (1879): R_xy = B/ne; a two-dimensional sheet of 3×10¹⁵ electrons per m² in 1 T gives 2080.5 Ω, rising linearly with B. A density quoted per cm² read as per m² gives {F:checkHall(3e11):resistance} Ω, ten thousand times too large, and is caught. The drawing drifts electrons along a strip, the field deflecting them to one edge.",
   draw=DQ(["",r"""
    HALLBAR(g,cam,t); for(let k=0;k<16;k++){ const u=((t*.25+k*.0625)%1), x=-1.8+u*3.6, y=-.4+Math.min(.8,u*1.6)*(.5+.5*Math.sin(k)); BALL(g,cam([x,y,-.2]),4,'#7ae0ff'); }
    for(let k=0;k<9;k++){ mono(g,'−',cam([-1.6+k*.4,.6,-.2]),'#7ae0ff',16); mono(g,'+',cam([-1.6+k*.4,-.65,-.2]),'#ff9aaa',16); }
    for(let k=-2;k<=2;k++) ARROW(g,cam,[k*.7,0,.6],[0,0,-.45],'#ffd06a',2); mono(g,'B',cam([1.6,0,.6]),'#ffd06a',15);
    mono(g,'R = B/ne = 2080.5 Ω at 1 T',cam([-2.3,0,1.35]),A,15); mono(g,'a straight line in B · until it isn’t',cam([-2.3,0,-1.35]),B,13);
    """+TL('R_xy = B/ne = 2080.5 Ω (1 T, 3×10¹⁵ per m²)','electrons (cyan) drift along a strip and the field (gold) pushes them to one edge, charging it')+r"""
    return 'a flat strip with cyan dots drifting along it and bending toward one side, minus signs piling on one edge and plus signs on the other, gold arrows pointing down'; """]))

sp(n='02', slot=2, when=1956, who='in 2 · orbits', mode='qh', slug='cyclotron-orbits', name='Electrons Running in Circles', check='R.checkCyclotron()', zoom=1.35, blurb=B_,
   eli5="If the magnet is strong enough and nothing bumps the electrons, the sideways push makes them run in little circles, like a ball on a string. In the quantum world, those circles can't be any size: they come in fixed rungs, like steps on a ladder, and each rung up costs a set amount of energy. In a special crystal called gallium arsenide at a strong field, that step is about 134 times bigger than the jiggling of heat when things are cold, so the electrons stay neatly on their rungs. The page shows electrons circling.",
   grown="Cyclotron frequency ω_c = eB/m*; in GaAs (m* = 0.067 mₑ) ħω_c = 17.28 meV at 10 T, 134 kT at 1.5 K (cyclotron resonance in semiconductors measured from the 1950s). The free-electron mass gives {F:checkCyclotron(1):energy} meV, against GaAs’s measured 0.067, and is caught. The drawing spins electrons on quantised orbits of increasing radius.",
   draw=DQ(["",r"""
    for(let k=1;k<=4;k++){ const r=.25*Math.sqrt(2*k-1), P=[]; for(let j=0;j<=60;j++){ const a=j/60*6.283; P.push(cam([r*Math.cos(a),r*Math.sin(a),0])); } line(g,P,'rgba(122,224,255,.45)',1.5); const a=t*2+k; BALL(g,cam([r*Math.cos(a),r*Math.sin(a),0]),5,'#7ae0ff'); mono(g,'n='+(k-1),cam([r+.05,0,.05]),B,11); }
    mono(g,'ħω_c = 17.28 meV at 10 T · 134 × kT at 1.5 K',cam([-2.3,0,1.35]),A,15); mono(g,'gallium arsenide: m* = 0.067 mₑ',cam([-2.3,0,-1.35]),B,13);
    """+TL('ħω_c = ħeB/m* = 17.28 meV','electrons circling on quantised orbits, each radius one rung higher in energy')+r"""
    return 'four faint concentric rings with a cyan dot circling on each, labelled n=0 to n=3'; """]))

sp(n='03', slot=3, when=1930, who='in 3 · Landau levels', mode='qh', slug='landau-levels', name='Seats on Each Rung', check='R.checkLandau()', zoom=1.35, blurb=B_,
   eli5="Each rung of the energy ladder has a fixed number of seats, and here's the beautiful part: the number of seats only depends on how strong the magnet is, not on what material you use. Every tiny bundle of magnetism passing through the sheet makes room for exactly one electron per rung. At a strong field, that's about 2.4 thousand trillion seats in every square metre. These rungs are called Landau levels, after the physicist who worked them out in 1930. The page stacks the rungs and fills their seats.",
   grown="Landau (1930): each level holds one state per flux quantum h/e, eB/h = 2.4180×10¹⁵ per m² per level at 10 T, independent of material. Pairs as carriers (charge 2e) give {F:checkLandau(2):level} per m², a step the measured R_K rules out, and are caught. The drawing stacks equally spaced levels, each filling with the same count of states.",
   draw=DQ(["",r"""
    for(let L=0;L<4;L++){ const z=-1+L*.55; line(g,[cam([-1.8,0,z]),cam([1.8,0,z])],'#ffd06a',2); const fill=Math.min(12,Math.max(0,Math.floor((t*3)-L*12))); for(let k=0;k<12;k++) BALL(g,cam([-1.6+k*.29,0,z+.1]),4,k<fill?'#7ae0ff':'rgba(122,224,255,.15)'); mono(g,'level '+L,cam([1.85,0,z-.03]),B,11); }
    mono(g,'eB/h = 2.4180×10¹⁵ seats per m² per level at 10 T',cam([-2.3,0,1.35]),A,15);
    """+TL('one state per flux quantum h/e: eB/h','four Landau levels (gold), each filling seat by seat with the same number of electrons (cyan)')+r"""
    return 'four gold horizontal lines stacked up, each slowly filling with a row of twelve cyan dots'; """],flat=True))

sp(n='04', slot=4, when=1975, who='in 4 · filling', mode='qh', slug='filling-factor', name='How Many Rungs Are Full', check='R.checkFilling()', zoom=1.35, blurb=B_,
   eli5="Now pour in electrons. If the sheet has a certain number of electrons and each rung has a certain number of seats, you can count how many rungs are completely full. That count is called the filling factor. Turn the magnet up and each rung gets more seats, so fewer rungs are needed. For a sheet like ours, at a field of about 6.2 tesla, exactly two rungs are full, not one and a half, not two and a bit. Something special happens when a rung is exactly full. The page plots the count dropping as the field rises.",
   grown="ν = nh/eB; for n = 3×10¹⁵ per m², ν = 2 exactly at 6.2035 T, where the level spacing (10.72 meV) dwarfs the heat at 1.5 K. A density given per cm² read as per m² puts ν = 2 at {F:checkFilling(3e11):at} T, where the spacing is far below the heat and no levels resolve, and is caught. The drawing plots ν against B, a hyperbola, marking the whole-number crossings.",
   draw=DQ(["",r"""
    const X=Bf=>-2.1+Bf/14*4.2, Y=v=>-1+v/6*2.2; const P=[]; for(let Bf=2.1;Bf<=14;Bf+=.05) P.push(cam([X(Bf),0,Y(3e15*4.135667696e-15/Bf)])); line(g,P,'#7ae0ff',3);
    for(let v=1;v<=4;v++){ const Bf=3e15*4.135667696e-15/v; if(Bf<14){ BALL(g,cam([X(Bf),0,Y(v)]),6,v===2?'#ffd06a':'#ffffff'); mono(g,'ν='+v+' at '+Bf.toFixed(2)+' T',cam([X(Bf)+.08,0,Y(v)+.08]),v===2?'#ffd06a':B,12); } }
    mono(g,'ν = nh/eB · two full levels at 6.2035 T',cam([-2.3,0,1.35]),A,15); mono(g,'field B (tesla) →',cam([1,0,-1.25]),B,12);
    """+TL('ν = nh/eB = 2 at B = 6.2035 T','the filling factor falling as the field rises, whole numbers marked · gold: two levels exactly full')+r"""
    return 'a cyan curve falling from left to right, with white dots where it crosses whole numbers and a gold dot at two'; """],flat=True))

sp(n='05', slot=5, when=1982, who='in 5 · topology', mode='qh', slug='chern-number', name='A Number That Can’t Be Bent', check='R.checkChern()', zoom=1.35, blurb=B_,
   eli5="Why are the steps so perfectly exact? Here's the deep reason. Think of a doughnut and a ball made of clay. You can squish and stretch the clay all you like, but you can't turn a ball into a doughnut without poking a hole: the number of holes is either 0 or 1, never 0.97. A full rung of electrons carries a counting number just like that, called the Chern number. Dirt and wobbles in the material can't change it, because a whole number can't change a little bit. This page actually computes that number for a model material, and it comes out exactly 1.",
   grown="TKNN (Thouless, Kohmoto, Nightingale, den Nijs, 1982; Nobel 2016): σ_xy = C e²/h with C the Chern number, ∮ Berry curvature / 2π. Computed here on a 24 × 24 Brillouin-zone grid (Fukui–Hatsugai link variables) for the two-band model d(k) = (sin kx, sin ky, m + cos kx + cos ky): |C| = 1 for 0 < |m| < 2 and 0 outside. A mass of 3, a trivial band, is caught, and a closed-form band-sign count confirms it is trivial. The drawing shows the d-vector over the zone, wrapping the sphere once.",
   draw=DQ(["",r"""
    const m=1; for(let i=0;i<10;i++) for(let j=0;j<10;j++){ const kx=-Math.PI+(i+.5)*Math.PI/5, ky=-Math.PI+(j+.5)*Math.PI/5, dx=Math.sin(kx), dy=Math.sin(ky), dz=m+Math.cos(kx)+Math.cos(ky), d=Math.hypot(dx,dy,dz); const p=[-2.0+i*.3,0,-1.05+j*.21], L=.13*Math.hypot(dx,dy)/d+.02; ARROW(g,cam,p,[L*dx/(Math.hypot(dx,dy)||1),0,L*dy/(Math.hypot(dx,dy)||1)],dz>0?'#7ae0ff':'#ffd06a',1.8); }
    const P=[]; for(let k=0;k<=60;k++){ const a=k/60*6.283; P.push(cam([1.6+.35*Math.cos(a),0,0+.35*Math.sin(a)])); } line(g,P,'#ffffff',1.5); const a0=t*.6; BALL(g,cam([1.6+.35*Math.cos(a0),0,.35*Math.sin(a0)]),5,'#ffffff'); mono(g,'wraps once: |C| = 1',cam([1.15,0,.5]),A,13);
    mono(g,'Chern number, computed: 1.000000',cam([-2.3,0,1.35]),A,15); mono(g,'mass 3: 0, a trivial band',cam([-2.3,0,-1.35]),B,13); mono(g,'kx →',cam([-.6,0,-1.25]),B,11);
    """+TL('σ_xy = C e²/h, C = (1/2π)∮ Berry curvature','the d-vector over the Brillouin zone · it points up (cyan) and down (gold) and covers the sphere once')+r"""
    return 'a grid of short arrows tilting in many directions, cyan where they point up and gold where they point down, beside a slowly turning white circle'; """],flat=True))

sp(n='06', slot=6, when=1982, who='in 6 · the edges', mode='qh', slug='edge-channels', name='One-Way Streets at the Edges', check='R.checkPlateaus()', zoom=1.35, blurb=B_,
   eli5="In the middle of the sheet, the electrons are stuck running in their little circles and go nowhere. But at the edges, the circles can't close, so they skip along the wall, like a ball bouncing along a fence. That makes a one-way street of electricity right around the edge, and nothing can push those electrons backwards, so there's no resistance along it at all! Each full rung makes one street. With two full rungs, there are two streets, and the resistance across the sheet sits at exactly half a special number. The page shows the edges glowing while the middle stays dark.",
   grown="Halperin (1982), Büttiker (1988): each filled level contributes one chiral edge channel of conductance e²/h = 38.740 μS with no backscattering; at ν = 2, 77.481 μS and R_xy = R_K/2 = 12906.404 Ω while R_xx = 0. Counting spin twice (4 channels) gives {F:checkPlateaus(4):plateau} Ω, a step not measured at ν = 2, and is caught. The drawing runs current around the edges of a dark bulk.",
   draw=DQ(["",r"""
    HALLBAR(g,cam,t); for(let ch=0;ch<2;ch++){ const inset=.08+ch*.12; for(let k=0;k<20;k++){ const u=((t*.15+k/20)%1)*2*(3.6+1-4*inset); let x,y; const L=3.6-2*inset, W=1-2*inset; let s=u%(2*L+2*W); if(s<L){ x=-1.8+inset+s; y=-.5+inset; } else if(s<L+W){ x=1.8-inset; y=-.5+inset+(s-L); } else if(s<2*L+W){ x=1.8-inset-(s-L-W); y=.5-inset; } else { x=-1.8+inset; y=.5-inset-(s-2*L-W); } BALL(g,cam([x,y,-.2]),3.5,ch?'#ffd06a':'#7ae0ff'); } }
    mono(g,'ν = 2: two channels · R = 12906.404 Ω',cam([-2.3,0,1.35]),A,15); mono(g,'resistance along the sample: zero',cam([-2.3,0,-1.35]),B,13);
    """+TL('R_xy = (h/e²)/2 = 12906.404 Ω, R_xx = 0','two one-way edge channels (cyan, gold) circulating around an insulating middle')+r"""
    return 'a dark rectangle with two rows of dots, cyan and gold, circling around its edges in one direction'; """]))

sp(n='07', slot=7, when=1980, who='CENTRE · von Klitzing', mode='qh', slug='von-klitzing-constant', name='The Centre: Steps of h/e²', check='R.checkKlitzing()', zoom=1.3, blurb=B_,
   eli5="This is the middle. In 1980, Klaus von Klitzing cooled a tiny chip, turned up a huge magnet, and measured the sideways resistance. Instead of a smooth line, it climbed in flat steps, like stairs! And each step sat at exactly one special number divided by 1, 2, 3, or 4: about 25813 ohms. The amazing part is that it's the same number in every sample, any material, any shape, any dirt, because it's built only from two of nature's constants. Paired with last shelf's Josephson volt, it even tells you the exact charge of one electron. Today, every precise resistance on Earth is checked against these stairs.",
   grown="von Klitzing (1980; Nobel 1985): R_xy = R_K/ν, R_K = h/e² = 25812.807 Ω, reproducible across samples to about 10⁻¹⁰; exact since 2019. With K_J = 2e/h, 2/(K_J R_K) = e exactly. Charge 2e gives R_K = {F:checkKlitzing(2):R_K} Ω, and putting e/h in place of K_J returns a charge of {F:checkKlitzing(1,1):and R_K} C, twice Millikan’s; both are caught. The drawing climbs the staircase, with R_xx spiking between plateaus.",
   draw=DQ(["",r"""
    const X=Bf=>-2.1+Bf/14*4.2, Y=Rv=>-1+Rv/26000*2.2; const P=[], Q=[]; for(let Bf=.2;Bf<=14;Bf+=.02){ const nu=3e15*4.135667696e-15/Bf, nn=Math.max(1,Math.round(nu)), frac=Math.abs(nu-nn), Rp=25812.807/nn, Rc=Bf/(3e15*1.602176634e-19); const w=frac<.3?1:Math.max(0,1-(frac-.3)/.2); P.push(cam([X(Bf),0,Y(w*Rp+(1-w)*Rc)])); Q.push(cam([X(Bf),0,-1+(1-w)*.5])); } line(g,P,'#ffd06a',3); line(g,Q,'#7ae0ff',1.8);
    [1,2,3,4].forEach(n=>mono(g,'R_K/'+n+' = '+(25812.807/n).toFixed(1)+' Ω',cam([1.25,0,Y(25812.807/n)+.03]),'#ffd06a',11));
    mono(g,'R_K = h/e² = 25812.807 Ω',cam([-2.3,0,1.35]),A,15); mono(g,'with K_J: e = 2/(K_J R_K), exact',cam([-2.3,0,1.08]),B,12); mono(g,'field B →',cam([1.2,0,-1.25]),B,12);
    """+TL('R_K = h/e² = 25812.807 Ω (exact since 2019)','Hall resistance (gold) climbing in flat steps of R_K/ν · resistance along the sample (cyan) falls to zero on each step')+r"""
    return 'a gold staircase climbing left to right with four labelled flat steps, and a cyan line below it dropping to zero under each step'; """],flat=True))

sp(n='08', slot=8, when=2007, who='out 1 · graphene', mode='qh', slug='graphene-room-temperature', name='Stairs in a Warm Room', check='R.checkGraphene()', zoom=1.35, blurb=B_,
   eli5="Graphene is a sheet of carbon only one atom thick, like chicken wire made of atoms. Electrons in it zip along as if they had no weight at all, at about a million metres per second. That makes the energy rungs so widely spaced, at a very strong magnet, that even the heat of a normal warm room can't knock electrons off them. So in 2007, scientists saw the perfect stairs at room temperature, not just in the deep cold! The page shows the honeycomb of carbon.",
   grown="Graphene’s Dirac electrons (v_F ≈ 10⁶ m/s) give Landau levels E_n = v_F√(2ħeBn); at 45 T the first gap is 243.4 meV, 9.4 kT at 300 K, and the ν = 2 plateau at R_K/2 = 12906.404 Ω held at room temperature (Novoselov and colleagues, 2007). A Fermi velocity of 10⁴ m/s gives a gap of {F:checkGraphene(1e4):gap} meV, under the heat, and is caught. The drawing lays a honeycomb lattice with a carrier hopping across it.",
   draw=DQ(["",r"""
    for(let i=-4;i<=4;i++) for(let j=-2;j<=2;j++){ const cx=i*.45+(j%2?.225:0), cz=j*.39; const P=[]; for(let k=0;k<=6;k++){ const a=k/6*6.283+Math.PI/6; P.push(cam([cx+.26*Math.cos(a),0,cz+.26*Math.sin(a)])); } line(g,P,'rgba(122,224,255,.6)',1.5); }
    const u=(t*.2)%1; BALL(g,cam([-1.8+u*3.6,0,.2*Math.sin(u*20)]),6,'#ffd06a');
    mono(g,'45 T: first gap 243.4 meV · room heat 25.85 meV',cam([-2.3,0,1.35]),A,15); mono(g,'R_K/2 = 12906.404 Ω at 300 K',cam([-2.3,0,-1.35]),B,13);
    """+TL('E₁ = v_F√(2ħeB) = 243.4 meV at 45 T','graphene’s honeycomb of carbon (cyan) with a fast carrier (gold) crossing it')+r"""
    return 'a honeycomb of cyan hexagons with a gold dot weaving across it'; """]))

sp(n='09', slot=9, when=1982, who='out 2 · fractions', mode='qh', slug='fractional-charge', name='A Third of an Electron', check='R.checkFractional()', zoom=1.35, blurb=B_,
   eli5="Here's a real surprise. In extra-clean samples, scientists found stairs not only at whole numbers but at fractions too, like one third! How can you fill a third of a rung? The electrons start dancing together in a crowd, and the little bumps that move through the crowd carry only one third of an electron's charge. Nobody can split an electron, yet the crowd behaves as if its pieces are thirds. In 1997, experiments listening to the crackle of current, like rain on a roof, heard the thirds directly. The page shows one charge splitting into three glowing pieces.",
   grown="Fractional QHE at ν = 1/3 (Tsui, Störmer, Gossard, 1982), R = 3R_K = 77438.42 Ω; Laughlin’s wavefunction (1983) gives quasiparticles of charge e/3 = 5.3406×10⁻²⁰ C, measured in shot noise in 1997 (de-Picciotto et al.; Saminadayar et al.); Nobel 1998 to Laughlin, Störmer and Tsui. Whole-electron quasiparticles give {F:checkFractional(1):charge} C, against the measured e/3, and are caught. The drawing splits a charge into three thirds that drift apart.",
   draw=DQ(["",r"""
    const s=(t*.3)%1; BALL(g,cam([-1.4,0,0]),12,'rgba(122,224,255,'+(1-s).toFixed(2)+')'); for(let k=0;k<3;k++){ const a=k/3*6.283+t*.5, r=.2+s*1.1; BALL(g,cam([-1.4+r*Math.cos(a)+s*1.8,0,r*Math.sin(a)*.6]),7,'#ffd06a'); }
    mono(g,'e/3 = 5.3406×10⁻²⁰ C',cam([-2.3,0,1.35]),A,15); mono(g,'ν = 1/3: R = 3R_K = 77438.42 Ω · heard in shot noise, 1997',cam([-2.3,0,-1.35]),B,13);
    """+TL('ν = 1/3: quasiparticles of charge e/3','one charge (cyan) fading as three thirds (gold) spread out of it')+r"""
    return 'a cyan ball fading while three gold balls spiral out of it and drift right'; """]))

sp(n='10', slot=10, when=2007, who='out 3 · spin Hall', mode='qh', slug='quantum-spin-hall', name='Two Lanes, No Magnet', check='R.checkQSH()', zoom=1.35, blurb=B_,
   eli5="Could you get those perfect edge streets without any magnet at all? Yes! In some special materials, electrons spinning one way travel clockwise around the edge, and electrons spinning the other way travel counter-clockwise, like a two-lane road with traffic going both ways but never crashing. Scientists made it in 2007 using a very thin layer of a crystal called mercury telluride. But only if the layer is thick enough: too thin, and it's just an ordinary insulator. Materials like this are called topological insulators: insulating inside, conducting on the edges. The page shows the two lanes.",
   grown="Quantum spin Hall effect (Kane and Mele, 2005; Bernevig, Hughes and Zhang, 2006): HgTe/CdTe wells thicker than 6.3 nm invert their bands and carry helical edge pairs; König et al. (2007) measured G = 2e²/h = 77.481 μS in a 7.3 nm well, while a 5.5 nm well insulated. That 5.5 nm well is caught. The drawing runs spin-up and spin-down channels opposite ways along each edge.",
   draw=DQ(["",r"""
    HALLBAR(g,cam,t); for(let k=0;k<14;k++){ const u=((t*.2+k/14)%1); BALL(g,cam([-1.8+u*3.6,.42,-.2]),4,'#ff9aaa'); BALL(g,cam([1.8-u*3.6,.32,-.2]),4,'#7ae0ff'); BALL(g,cam([1.8-u*3.6,-.42,-.2]),4,'#ff9aaa'); BALL(g,cam([-1.8+u*3.6,-.32,-.2]),4,'#7ae0ff'); }
    mono(g,'spin up →',cam([1.9,.42,-.1]),'#ff9aaa',11); mono(g,'← spin down',cam([1.9,.32,-.35]),'#7ae0ff',11);
    mono(g,'HgTe well 7.3 nm: G = 2e²/h = 77.481 μS',cam([-2.3,0,1.35]),A,15); mono(g,'5.5 nm: an ordinary insulator',cam([-2.3,0,-1.35]),B,13);
    """+TL('G = 2e²/h = 77.481 μS, no applied field','spin-up (pink) and spin-down (cyan) channels running opposite ways along each edge of a topological insulator')+r"""
    return 'a dark strip with pink dots running one way and cyan dots the other way along each long edge'; """]))

sp(n='11', slot=11, when=2013, who='out 4 · no field', mode='qh', slug='quantum-anomalous-hall', name='The Stairs With No Magnet', check='R.checkQAH()', zoom=1.35, blurb=B_,
   eli5="The very first stairs needed a giant magnet. But what if the material had its own magnetism built in, like a tiny fridge magnet inside every bit of it? In 2013, scientists added a sprinkle of chromium atoms to a topological insulator, and the perfect step, the full 25813 ohms, appeared with no magnet switched on at all! The catch: it only worked when cooled to three hundredths of a degree above absolute zero. Making it work warmer is a race happening right now. The page shows the built-in magnets and the one-way edge.",
   grown="Quantum anomalous Hall effect: Cr-doped (Bi,Sb)₂Te₃ thin films held R_xy = R_K = 25812.807 Ω at zero applied field at 30 mK, kT = 2.585 μeV (Chang et al., 2013); zero-field quantisation has so far been seen only below about 2 K. Claimed at 77 K, it is caught. The drawing aligns internal moments with one edge channel circulating.",
   draw=DQ(["",r"""
    HALLBAR(g,cam,t); for(let i=-4;i<=4;i++) for(let j=-1;j<=1;j++) ARROW(g,cam,[i*.38,j*.3,-.25],[0,0,.3+.03*Math.sin(t*3+i+j)],'#ff9aaa',1.6);
    for(let k=0;k<20;k++){ const u=((t*.15+k/20)%1)*9.2; let x,y; if(u<3.6){x=-1.8+u;y=-.5;} else if(u<4.6){x=1.8;y=-.5+(u-3.6);} else if(u<8.2){x=1.8-(u-4.6);y=.5;} else {x=-1.8;y=.5-(u-8.2);} BALL(g,cam([x,y,-.2]),3.5,'#ffd06a'); }
    mono(g,'B = 0 · R = 25812.807 Ω at 30 mK',cam([-2.3,0,1.35]),A,15); mono(g,'internal magnetism (pink) stands in for the magnet',cam([-2.3,0,-1.35]),B,13);
    """+TL('R_xy = h/e² at zero applied field, 30 mK (2013)','magnetic moments inside the film (pink) and one edge channel (gold) circulating with no magnet switched on')+r"""
    return 'a dark strip covered in small upright pink arrows with gold dots circling its edge'; """]))

sp(n='12', slot=12, when=2019, who='out 5 · the kilogram', mode='qh', slug='kibble-kilogram', name='Weighing With Two Quantum Effects', check='R.checkKibble()', zoom=1.35, blurb=B_,
   eli5="For over a century, the kilogram was a metal lump kept in a vault near Paris, and every scale in the world was checked against it. But metal lumps can gain or lose tiny bits. In 2019, the world switched to defining the kilogram with nature's constants instead. A special scale, called a Kibble balance, weighs a mass against the push of an electric coil, and measures the electricity using last shelf's Josephson volts and this shelf's quantum Hall stairs. Out pops Planck's constant, and from it the kilogram. The page tips a balance between a mass and a coil.",
   grown="Kibble balance: mgv = UI, with U from a Josephson array and I = U′/R from a quantum Hall standard; electrical power ∝ 1/(K_J² R_K) = h/4, so 4/(K_J² R_K) = 6.62607015×10⁻³⁴ J s. On 20 May 2019 the SI fixed h, retiring the platinum–iridium kilogram. Dropping the factor 4 gives {F:checkKibble(1):constant} J s, against the Kibble-balance measurement, and is caught. The drawing balances a mass against a coil in a magnet.",
   draw=DQ(["",r"""
    const tilt=.06*Math.sin(t*.8); line(g,[cam([-1.2,0,.6+tilt*1.2]),cam([1.2,0,.6-tilt*1.2])],'#ffffff',3); line(g,[cam([0,0,.6]),cam([0,0,-1])],'#ffffff',2.5);
    slab(g,cam,-1.45,-.95,-.25,.25,-.2+tilt*1.2,.25+tilt*1.2,'#ffd06a',.95); mono(g,'1 kg',cam([-1.38,0,.0+tilt*1.2]),'#0c0a16',13);
    for(let k=0;k<5;k++){ const P=[]; for(let j=0;j<=30;j++){ const a=j/30*6.283; P.push(cam([1.2+.25*Math.cos(a),.25*Math.sin(a)*.5,-.15+k*.08-tilt*1.2])); } line(g,P,'#7ae0ff',2); }
    mono(g,'h = 4/(K_J² R_K) = 6.62607015×10⁻³⁴ J s',cam([-2.3,0,1.35]),A,15); mono(g,'the kilogram, since 2019',cam([-2.3,0,-1.35]),B,13);
    """+TL('h = 4/(K_J² R_K): the kilogram from two quantum effects','a balance with a mass (gold) on one arm and a current-carrying coil (cyan) on the other')+r"""
    return 'a white balance beam gently tilting with a gold block on the left and a cyan coil on the right'; """]))

sp(n='13', slot=13, when=2026, who='out 6 · Majoranas?', mode='qh', slug='majorana-claims', name='The Particle That’s Its Own Twin', check='R.checkMajorana()', zoom=1.35, blurb=B_,
   eli5="Some scientists hope to build a super-safe quantum computer using strange half-particles called Majoranas, which are their own twins. They're supposed to show up at the two ends of a tiny wire, and their signal should be a bump of exactly a certain height. Several labs said they found them. But in 2021 and 2022, two famous papers were taken back, and a company's 2025 and 2026 announcements are still being argued over. In 2026, a lab read out a version without the full protection. Nobody has confirmed a working protected qubit yet. That's why this page is AMBER. It shows the wire with glowing ends and the bump nobody has pinned down.",
   grown="A Majorana zero mode at a topological-superconductor wire end predicts a zero-bias peak of 2e²/h = 77.481 μS. AMBER: a 2018 Nature report of the quantised peak was retracted in 2021; a 2017 Science report of chiral Majorana modes was retracted in 2022; Microsoft’s Majorana 1 (2025) and Majorana 2 (2026) reports are disputed; a 2026 parity readout used minimal Kitaev chains without topological protection. Taking e²/h for the signature gives a peak of {F:checkMajorana(1):peak} μS, half the prediction, and is caught. The drawing lights a wire’s ends with the predicted peak above.",
   draw=DQ(["",r"""
    slab(g,cam,-1.5,1.5,-.08,.08,-.6,-.5,'#5a3a7a',.95); const gl=.6+.4*Math.sin(t*2); g.shadowColor='#ffd06a'; g.shadowBlur=25; BALL(g,cam([-1.5,0,-.55]),7*gl,'#ffd06a'); BALL(g,cam([1.5,0,-.55]),7*gl,'#ffd06a'); g.shadowBlur=0;
    const X=v=>-1.6+(v+1)*1.6, Y=G=>.0+G/100*1.1; const P=[]; for(let v=-1;v<=1;v+=.01) P.push(cam([X(v),0,Y(77.481/(1+(v/.08)**2))])); line(g,P,'rgba(122,224,255,.7)',2); line(g,[cam([X(-1),0,Y(77.481)]),cam([X(1),0,Y(77.481)])],'#ffd06a',1.2); mono(g,'2e²/h = 77.481 μS predicted',cam([X(.15),0,Y(77.481)+.06]),'#ffd06a',11);
    [['2018 → retracted 2021',-.9],['2017 → retracted 2022',-.35],['2025–26 disputed',.3]].forEach(([l,v])=>mono(g,l,cam([X(v),0,Y(30)]),'#ff9aaa',11));
    mono(g,'AMBER: no protected topological qubit confirmed',cam([-2.3,0,-1.35]),'#ffb03a',15);
    """+TL('Majorana zero mode: zero-bias peak of 2e²/h = 77.481 μS','a nanowire with glowing ends (gold), the predicted conductance peak (cyan) and the claims made against it · AMBER')+r"""
    return 'a purple bar with pulsing gold ends, a cyan peak above it reaching a gold line, and pink labels marking claims'; """],flat=True))

sp(n='14', slot=None, when=None, who='the critic of all', mode='qh', slug='critic-of-quantum-hall', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because nobody has confirmed a protected Majorana qubit. It throws out three ideas. 'The step depends on how big or clean the sample is': no, it's the same number everywhere, because a counting number can't drift. 'A Majorana qubit has been demonstrated': not yet confirmed. 'You always need a magnet': no, the 2013 experiment got the step with no magnet switched on. Then it re-checks every page ever built here, and every planted mistake on this shelf was first held up against real measurements to prove it's truly wrong.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'steps of h/e² over a whole number' and 'graphene and GaAs give the same step' (both R_K/2 = 12906.404 Ω); rejected 'the step depends on size and purity', 'a Majorana qubit has been demonstrated', 'it needs a magnetic field' (the anomalous effect, 2013). A critic with tests off passes all five and is caught. Every planted fault carries a probe against independent measured data; probes are now required on every new test file. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('qh',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'a whole number cannot drift',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: von Klitzing’s constant · weakest: the Majorana claims',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/qh_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv23=slot_svg
def slot_svg(slot, when, who): return _sv23(slot,when,who).replace('superconductivity','the quantum Hall effect')
