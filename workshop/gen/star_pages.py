exec(open('/home/claude/mayhem/fusion_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("fusion:['#14041a','#6a2a8a']};","fusion:['#14041a','#6a2a8a'],star:['#1a0c02','#7a4a12']};")
INK = INK.replace("} else if(mode==='fusion'){", "} else if(mode==='star'){ g.globalAlpha=.5; for(let i=0;i<90;i++){ const x=(i*97.3)%k2.w, y=(i*57.1)%k2.h; g.fillStyle=i%5?'#fff0d0':'#ffb03a'; g.fillRect(x,y,i%7?1.5:2.5,i%7?1.5:2.5); } } else if(mode==='fusion'){",1)
assert INK!=_o and "mode==='star'" in INK
ART = ART.replace("const P={fusion:","const P={star:['#5a3a10','#1a0c02','#0a0601'],fusion:")
ART = ART.replace("||kind==='fusion'){","||kind==='fusion'||kind==='star'){")
assert "star:['#5a3a10'" in ART and "kind==='star'" in ART
SX=r"""const STAR=(g,cam,p,r,col)=>{ g.shadowColor=col; g.shadowBlur=r*2.5; BALL(g,cam(p),r,col); g.shadowBlur=0; };"""
def DS(body, flat=False):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('star',[b0, DK+RX+FX+SX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1929, who='in 1 · the Sun’s peak', mode='star', slug='solar-gamow-peak', name='Why the Sun Burns Slowly', check='R.checkSunPeak()', zoom=1.35, blurb=B_,
   eli5="The middle of the Sun is about 15 million degrees, which sounds super hot, but for protons trying to fuse, it's barely warm enough! Their electric wall is far, far higher than a typical proton's energy. Only the luckiest, fastest protons, with about four and a half times the usual energy, ever manage to tunnel through. That's why the Sun burns so slowly and steadily, and why it can shine for billions of years instead of blowing up all at once. The page shows the few lucky protons that make it.",
   grown="kT = 1.353 keV at 1.57×10⁷ K; proton–proton Gamow energy E_G = 493.1 keV (reduced mass 469.1 MeV); Gamow peak E₀ = (E_G(kT)²/4)^⅓ = 6.088 keV, 4.5 kT (Atkinson and Houtermans, 1929, first applied tunnelling to stars). A core at 1.57×10⁶ K gives 1.312 keV and is caught. The drawing fills the Sun's core with protons, only those in the far tail glowing as they fuse.",
   draw=DS(["const r=R.lcg(1); const P=[]; for(let i=0;i<300;i++){ let e=0; for(let k=0;k<3;k++) e-=Math.log(r()+1e-9); P.push([r()*6.283,Math.sqrt(r())*1.1,e]); }",r"""
    STAR(g,cam,[0,0,0],50,'#ffb03a'); for(const p of P){ const lucky=p[2]>6.5, x=p[1]*Math.cos(p[0]+t*.2), z=p[1]*Math.sin(p[0]+t*.2); dot(g,cam([x,0,z]),lucky?6:2,lucky?'#ffffff':'rgba(255,240,200,.45)'); }
    mono(g,'core kT = 1.353 keV · wall E_G = 493.1 keV',cam([-2.3,0,1.35]),A,15); mono(g,'the fusing few: the 6.088 keV peak (white)',cam([-2.3,0,-1.35]),B,13);
    """+TL('E₀ = (E_G (kT)²/4)^⅓ = 6.088 keV','the Sun’s core full of protons · only the rare fast ones (white) are fast enough to tunnel')+r"""
    return 'a glowing amber sun with many faint dots swirling inside and a few bright white ones'; """]))

sp(n='02', slot=2, when=1939, who='in 2 · two engines', mode='star', slug='pp-against-cno', name='A Gentle Engine and a Fierce One', check='R.checkSensitivity()', zoom=1.35, blurb=B_,
   eli5="Stars have two ways to turn hydrogen into helium. The gentle one, protons joining one by one, speeds up a bit when it gets hotter. The fierce one uses carbon and nitrogen as helpers, and it's incredibly sensitive to heat: a little hotter and it runs enormously faster, about twenty times more sensitive in its power. The Sun is just cool enough to use mostly the gentle one. Bigger, hotter stars switch to the fierce one and burn through their fuel much faster. The page plots both engines as the temperature rises.",
   grown="Near the Gamow peak, rate ∝ T^ν with ν = (τ − 2)/3, τ = 3(E_G/4kT)^⅓. At 1.353 keV: p + p, ν = 3.83; p + ¹⁴N (the CNO cycle's slowest step, Z = 7, μ = 875.3 MeV), ν = 19.61. The crossover lies just above the Sun's core temperature (Bethe, 1939; von Weizsäcker, 1938). Carbon read as the slow step (Z = 6) gives 17.63 and is caught. The drawing plots both rates against temperature, normalised at the Sun's core, on log axes.",
   draw=DS(["",r"""
    const X=f=>-2.2+(f-.5)/1.5*4.4, Y=v=>-1+(Math.log10(v)+3)/6*2.2; const P=[], Q=[]; let off=false; for(let f=.5;f<=2;f+=.02){ P.push(cam([X(f),0,Y(Math.pow(f,3.83))])); if(!off){ const z=Y(.08*Math.pow(f,19.61)); Q.push(cam([X(f),0,Math.min(1.3,z)])); if(z>=1.3) off=true; } }
    line(g,P,'#ffd06a',3.5); line(g,Q,'#ff5a3a',3.5); line(g,[cam([X(1),0,-1]),cam([X(1),0,1.1])],'rgba(255,255,255,.4)',1.5); mono(g,'the Sun',cam([X(1)+.05,0,1.1]),B,12);
    mono(g,'pp chain ∝ T^3.83 (gold) · CNO ∝ T^19.61 (red)',cam([-2.3,0,1.35]),A,15); mono(g,'temperature / Sun’s core →',cam([.6,0,-1.3]),B,12);
    """+TL('ν = (3(E_G/4kT)^⅓ − 2)/3: 3.83 and 19.61','two burning rates against temperature (log scale) · the steep red one takes over in hotter stars')+r"""
    return 'a gently rising gold line and a steep red line crossing just right of a white mark for the Sun'; """],flat=True))

sp(n='03', slot=3, when=1924, who='in 3 · big dies young', mode='star', slug='mass-lifetime', name='The Bigger They Are', check='R.checkLifetime()', zoom=1.35, blurb=B_,
   eli5="You'd think a bigger star, with more fuel, would last longer. It's the opposite! A star ten times heavier than the Sun has ten times the fuel, but it shines thousands of times brighter, so it burns out about three hundred times faster: in about thirty million years instead of ten billion. Small stars sip their fuel for longer than the universe has existed. The big ones live fast, die young, and in dying make the elements we're built from. The page sets stars on a timeline of their lives.",
   grown="Mass–luminosity L ∝ M^3.5 (Eddington, 1924, for main-sequence stars of roughly 1–10 M☉) ⇒ lifetime ∝ M/L = M^−2.5: 10 M☉ lives 31.62 Myr against the Sun's 10 Gyr. Brightness as M³ gives 100.00 Myr and is caught. The drawing plots lifetime against mass on log axes, with stars sized by mass burning out along it.",
   draw=DS(["",r"""
    const X=m=>-2.2+(Math.log10(m)+.5)/2*4.4, Y=tg=>-1+(Math.log10(tg)+2.5)/4*2.2; const P=[]; for(let m=.32;m<=32;m*=1.05) P.push(cam([X(m),0,Y(10*Math.pow(m,-2.5))])); line(g,P,'#ffd06a',3);
    [[1,'#ffd06a',10],[3,'#fff0d0',14],[10,'#aad0ff',20]].forEach(([m,c,r])=>{ STAR(g,cam,[X(m),0,Y(10*Math.pow(m,-2.5))],r*.6,c); }); mono(g,'Sun: 10 billion years',cam([X(1)-.2,0,Y(10)+.3]),A,13); mono(g,'10 suns: 31.62 million',cam([X(10)-.6,0,Y(.03162)-.3]),A,13);
    mono(g,'life ∝ M^−2.5',cam([-2.3,0,1.35]),A,15); mono(g,'mass (suns, log) →',cam([.8,0,-1.3]),B,12);
    """+TL('t = 10 Gyr × M^−2.5 → 31.62 Myr at 10 M☉','lifetime against mass on log axes · heavier stars, bluer and bigger, burn out far sooner')+r"""
    return 'a gold line sloping down to the right with a yellow star at its upper left and a big blue-white star at its lower right'; """],flat=True))

sp(n='04', slot=4, when=1926, who='in 4 · the limit', mode='star', slug='eddington-limit', name='Light That Pushes Back', check='R.checkEddington()', zoom=1.35, blurb=B_,
   eli5="Light can push! Not much, but inside a star there's an unimaginable amount of it, all pushing outward. For a star that's too big and too bright, the light pushes harder than gravity pulls, and the star starts blowing its own outer layers away. There's a limit, and working it out says stars can't really be much more than about 60 times the Sun's mass without shedding themselves. And that's about the size of the biggest stars we see. The page balances gravity's pull against light's push.",
   grown="Radiation force on electrons (Thomson cross-section σ_T) equals gravity on the protons they drag: L_Edd = 4πGMcm_p/σ_T = 32847 L☉ per M☉ (Eddington, 1926). Setting L ∝ M^3.5 equal gives M ≈ 64 M☉ (the mass–luminosity law flattens at high mass, so the true ceiling is set more loosely). Using 10 solar masses for the per-mass figure is caught. The drawing balances a gravity arrow against a light arrow growing with the star.",
   draw=DS(["",r"""
    const m=4+((t*.15)%1)*80, Lr=Math.pow(m,3.5)/(32847*m), sz=10+m*.35; STAR(g,cam,[0,0,0],sz,Lr>1?'#aad0ff':'#ffd06a');
    ARROW(g,cam,[1.6,0,0],[1.6-.5,0,0],'#ff7a5a',3); ARROW(g,cam,[.6,0,.0],[.6+Math.min(1.4,.5*Lr),0,0],'#ffffff',3); mono(g,'gravity',cam([1.4,0,-.25]),'#ff9a7a',12); mono(g,'light',cam([.7,0,.25]),'#ffffff',12);
    if(Lr>1) for(let i=0;i<20;i++){ const a=i*.314, d=.4+((t+i*.05)%1)*1.5; dot(g,cam([d*Math.cos(a),0,d*Math.sin(a)]),2.5,'rgba(170,208,255,.7)'); }
    mono(g,m.toFixed(0)+' suns: light/gravity = '+Lr.toFixed(2),cam([-2.3,0,1.35]),A,15); mono(g,'L_Edd = 32847 L☉ per solar mass · balance near 64 suns',cam([-2.3,0,-1.35]),B,13);
    """+TL('L_Edd = 4πGMcm_p/σ_T = 32847 L☉/M☉','a star grows until its light outpushes gravity and it sheds its outer layers')+r"""
    return 'a star swelling from gold to blue-white, with a red gravity arrow and a white light arrow, and wisps flying off once light wins'; """]))

sp(n='05', slot=5, when=1949, who='in 5 · the gap at 8', mode='star', slug='beryllium-gap', name='The Stepping Stone That Crumbles', check='R.checkBeryllium()', zoom=1.35, blurb=B_,
   eli5="After a star turns hydrogen into helium, the next step should be to stick two heliums together. But the result, beryllium-8, is a crumbly stepping stone: it falls back into two heliums almost instantly, in a tiny, tiny fraction of a second. There's no stable nucleus with 5 or 8 pieces at all! That gap is why the Big Bang made almost nothing heavier than lithium. So how do stars ever make carbon? The next page has the trick. This page shows beryllium falling apart.",
   grown="2 m(⁴He) − m(⁸Be) = −91.85 keV: ⁸Be is unbound and splits in about 10⁻¹⁶ s; no stable nuclide has A = 5 or 8, so Big Bang nucleosynthesis stalled at ⁷Li (Fermi and Turkevich, about 1949). The exact mass of two heliums for beryllium gives 0.00 keV and is caught. The drawing joins two helium nuclei that at once fall apart again.",
   draw=DS(["",r"""
    const u=(t*.5)%1; const d=u<.45?(1-u/.45)*1.2:(u<.55?0:(u-.55)/.45*1.2); NUCL(g,cam,[-d-.2,0,0],4,.9,t,1); NUCL(g,cam,[d+.2,0,0],4,.9,t,2);
    if(u>.45&&u<.55){ g.shadowColor='#ffb03a'; g.shadowBlur=30; BALL(g,cam([0,0,0]),14,'rgba(255,176,58,.5)'); g.shadowBlur=0; mono(g,'beryllium-8',cam([-.3,0,.5]),A,14); }
    mono(g,'He-4 + He-4 → Be-8: 91.85 keV short',cam([-2.3,0,1.35]),A,15); mono(g,'falls apart in about 10⁻¹⁶ s · no stable mass 5 or 8',cam([-2.3,0,-1.35]),B,13);
    """+TL('2m(⁴He) − m(⁸Be) = −91.85 keV','two helium nuclei meet, flash as beryllium-8, and fly apart again')+r"""
    return 'two small four-nucleon clusters meeting with a brief amber flash and then separating again'; """]))

sp(n='06', slot=6, when=1953, who='in 6 · the Hoyle state', mode='star', slug='hoyle-resonance', name='The Level That Lets Carbon Exist', check='R.checkHoyle()', zoom=1.35, blurb=B_,
   eli5="Here's the trick. Beryllium crumbles fast, but in a hot, dense star there's so much helium that, once in a while, a third helium hits a beryllium in that split second. Even then they'd usually bounce off, unless carbon has a special 'landing spot' at exactly the right energy. In 1953, Fred Hoyle said: carbon exists, we're made of it, so that landing spot must exist. Scientists looked, and found it right where he said! The page shows the third helium landing on the spot.",
   grown="⁸Be + ⁴He sits 7.367 MeV above the ¹²C ground state; the 0⁺ excited state at 7.654 MeV lies 287.4 keV above that threshold, reachable at a few hundred million kelvin, turning a hopeless three-body reaction into a resonance (Hoyle, 1953, predicted 7.68; found by Dunbar, Pixley, Wenzel and Whaling that year). Hoyle's own 7.68 gives 313.4 keV and is caught. The drawing stacks carbon's levels with the threshold and the resonance just above it.",
   draw=DS(["",r"""
    const Y=E=>-1+E/9*2.2; line(g,[cam([-1.5,0,Y(0)]),cam([.2,0,Y(0)])],'#ffffff',3); mono(g,'carbon-12 ground',cam([.3,0,Y(0)]),B,12);
    line(g,[cam([-1.5,0,Y(4.44)]),cam([.2,0,Y(4.44)])],'#aaaaaa',2); line(g,[cam([-1.5,0,Y(7.367)]),cam([.2,0,Y(7.367)])],'rgba(255,255,255,.5)',1.5); mono(g,'Be-8 + He-4: 7.367 MeV',cam([.3,0,Y(7.367)-.05]),B,12);
    g.shadowColor='#ffd06a'; g.shadowBlur=20; line(g,[cam([-1.5,0,Y(7.654)]),cam([.2,0,Y(7.654)])],'#ffd06a',4); g.shadowBlur=0; mono(g,'Hoyle state 7.654 MeV',cam([.3,0,Y(7.654)+.12]),'#ffd06a',13);
    const u=(t*.5)%1; BALL(g,cam([-2.2+u*1.5,0,Y(7.654)+.3*(1-u)]),6,'#ffffff');
    mono(g,'287.4 keV above threshold: a landing spot',cam([-2.3,0,1.35]),A,15);
    """+TL('7.654 − 7.367 = 287.4 keV','carbon-12’s levels: a helium drops onto beryllium-8 right at the Hoyle state (gold)')+r"""
    return 'a ladder of horizontal levels, a glowing gold one just above a faint threshold line, with a white ball landing on it'; """]))

sp(n='07', slot=7, when=1957, who='CENTRE · the onion', mode='star', slug='stellar-onion', name='The Centre: Each Fuel Pays Less', check='R.checkOnion()', zoom=1.3, blurb=B_,
   eli5="This is the middle. A huge star burns in layers, like an onion: hydrogen on the outside, then helium, carbon, oxygen, and silicon right in the middle. Each new fuel gives far less energy than the one before. Turning hydrogen into helium pays out about 80% of all the energy a star can ever get from fusion! Everything after that is crumbs. So each later stage burns out faster and faster: millions of years, then thousands, then a single day. Until the very middle is iron-group stuff, which pays nothing at all. The page lays out the onion and the shrinking payouts.",
   grown="Per nucleon from measured masses: H→He 6.683 MeV, He→C 0.606, C→Mg 0.581, O→S 0.517, Si→⁵⁶Ni 0.195; hydrogen all the way to ⁵⁶Ni is 8.252 MeV per nucleon, so hydrogen burning is 81.0% of a star's total fusion energy (B²FH, Burbidge, Burbidge, Fowler and Hoyle, 1957). Later stages burn as bright or brighter (largely as neutrinos), so they last thousands of times less. A helium yield with the neutrinos subtracted twice gives 74.8% and is caught. The drawing nests the shells and raises each one's payout.",
   draw=DS(["const SH=[['H',6.683,'#ffd06a'],['He',0.606,'#ffb03a'],['C',0.581,'#ff7a3a'],['O',0.517,'#ff4a6a'],['Si',0.195,'#c89aff'],['Fe/Ni',0,'#9aa8b8']];",r"""
    SH.forEach(([l,v,c],i)=>{ const r=1.15-i*.19; const P=[]; for(let k=0;k<=60;k++){ const a=k/60*6.283; P.push(cam([-1.1+r*Math.cos(a),0,r*Math.sin(a)])); } line(g,P,c,i===5?5:3); mono(g,l,cam([-1.1+r-.12,0,.05]),c,12); });
    SH.forEach(([l,v,c],i)=>{ const x=.5+i*.32, h=v/6.683*2.0*Math.min(1,(t*.3)%1.4); slab(g,cam,x-.1,x+.1,-.1,.1,-1,-1+Math.max(.02,h),c,.9); mono(g,v?v.toFixed(3):'0',cam([x-.15,0,-1+Math.max(.02,h)+.12]),c,11); });
    mono(g,'hydrogen: 81.0% of a star’s whole fusion energy',cam([-2.3,0,1.35]),A,15); mono(g,'MeV per nucleon from each stage',cam([.4,0,-1.3]),B,12);
    """+TL('6.683 / 8.252 MeV per nucleon = 81.0% from hydrogen','a massive star’s onion of burning shells · each stage’s payout per nucleon')+r"""
    return 'nested coloured rings on the left from gold outside to grey at the centre, and on the right a tall gold bar followed by tiny bars'; """],flat=True))

sp(n='08', slot=8, when=1930, who='out 1 · the limit', mode='star', slug='chandrasekhar-mass', name='How Heavy a Dead Star Can Be', check='R.checkChandra()', zoom=1.35, blurb=B_,
   eli5="When a star's fuel runs out, gravity squeezes it. What stops the squeeze? Electrons! They refuse to be packed into the same spot, and that holds the star up as a white dwarf, a ball the size of Earth. But in 1930, a 19-year-old named Chandrasekhar worked out, on a ship to England, that there's a limit: past about 1.4 Suns, even the electrons give up. Anything heavier must collapse further. The page squeezes stars of growing mass until one can't hold.",
   grown="Relativistic degenerate electrons: M_Ch = ω₃(√3π/2)(ħc/G)^{3/2}/(μ_e m_H)² with ω₃ = 2.01824 (Lane–Emden n = 3), μ_e = 2: 1.433 M☉ (Chandrasekhar, 1930; Nobel 1983; often quoted as 1.44 with the atomic mass unit). A hydrogen star (μ_e = 1) gives 5.733 and is caught. The drawing shrinks white dwarfs of rising mass until one passes the limit and falls in.",
   draw=DS(["",r"""
    for(let i=0;i<5;i++){ const m=.6+i*.25, R=m<1.433?.5*Math.cbrt(1-Math.pow(m/1.433,4/3))+.05:0, x=-1.9+i*.95; if(R>0) STAR(g,cam,[x,0,0],R*40,'#e8f0ff'); else { const u=(t*.6)%1; STAR(g,cam,[x,0,0],Math.max(2,30*(1-u)),'#ff7a5a'); mono(g,'collapses',cam([x-.3,0,-.5]),'#ff9a7a',12); } mono(g,m.toFixed(2)+' suns',cam([x-.3,0,.6]),B,12); }
    mono(g,'M_Ch = 1.433 solar masses',cam([-2.3,0,1.35]),A,15); mono(g,'heavier white dwarfs are smaller · past the limit none can stand',cam([-2.3,0,-1.35]),B,13);
    """+TL('M_Ch = ω₃(√3π/2)(ħc/G)^{3/2}/(μ_e m_H)² = 1.433 M☉','white dwarfs of rising mass shrink, until the heaviest cannot stand at all')+r"""
    return 'a row of white balls getting smaller from left to right, the last one red and shrinking to nothing'; """]))

sp(n='09', slot=9, when=1934, who='out 2 · the collapse', mode='star', slug='core-collapse-energy', name='A Second Brighter Than a Galaxy', check='R.checkCollapse()', zoom=1.35, blurb=B_,
   eli5="When a giant star's iron middle gets too heavy, it collapses in less than a second, from the size of the Earth to the size of a city. That fall releases a staggering amount of energy, about two hundred times more than the Sun will give off in its whole ten-billion-year life! Almost all of it rushes out as ghostly neutrinos. The tiny bit left over blows the star apart in a supernova, which can outshine a whole galaxy. The page collapses the core and sends out the flash.",
   grown="Gravitational binding of a uniform 1.4 M☉ sphere, R = 12 km: (3/5)GM²/R = 2.587×10⁴⁶ J, 214 times the Sun's total 10-Gyr output; about 99% leaves as neutrinos, about 1% (10⁴⁴ J) as the explosion's kinetic energy (Baade and Zwicky, 1934, proposed supernovae make neutron stars). A 120 km remnant gives 2.587×10⁴⁵ and is caught. The drawing collapses a core and sends a pale neutrino shell and a small bright debris shell outward.",
   draw=DS(["",r"""
    const u=(t*.3)%1; if(u<.3){ STAR(g,cam,[0,0,0],40*(1-u/.3)+4,'#ff7a3a'); } else { const k=(u-.3)/.7; STAR(g,cam,[0,0,0],4,'#e8f0ff'); const P=[], Q=[]; for(let i=0;i<=60;i++){ const a=i/60*6.283; P.push(cam([2.4*k*Math.cos(a),0,2.4*k*Math.sin(a)*.6])); Q.push(cam([1.0*k*Math.cos(a),0,1.0*k*Math.sin(a)*.6])); } line(g,P,'rgba(200,220,255,.6)',2); g.shadowColor='#ffd06a'; g.shadowBlur=20; line(g,Q,'#ffd06a',4); g.shadowBlur=0; }
    mono(g,'(3/5)GM²/R = 2.587×10⁴⁶ J',cam([-2.3,0,1.35]),A,15); mono(g,'214 times the Sun’s whole life · 99% as neutrinos (pale)',cam([-2.3,0,-1.35]),B,13);
    """+TL('E = (3/5)GM²/R = 2.587×10⁴⁶ J','a core collapses to a dot; a pale neutrino shell races out, a small gold blast follows')+r"""
    return 'an orange ball shrinking to a white dot, then a wide pale ring and a smaller gold ring expanding outward'; """]))

sp(n='10', slot=10, when=1967, who='out 3 · a giant nucleus', mode='star', slug='neutron-star-density', name='A Nucleus Twelve Kilometres Wide', check='R.checkDensity()', zoom=1.35, blurb=B_,
   eli5="What's left after the collapse is a neutron star: more than the Sun's whole mass crushed into a ball about as wide as a city. It's so dense that a teaspoon would weigh more than a mountain range, even denser than the middle of an atom. In a way it's one gigantic atomic nucleus, held together not by the strong force but by its own enormous gravity. The page squeezes a Sun down to a city-sized ball.",
   grown="ρ = 1.4 M☉ / (4/3 π (12 km)³) = 3.85×10¹⁷ kg/m³, 1.66 times nuclear saturation density (0.13817 fm⁻³, shelf XIX page 1). Real neutron stars range from below nuclear density in the crust to several times it in the core. A 24 km radius gives 0.208 and is caught. The drawing shrinks a Sun-sized ball to a 12 km sphere beside a city outline.",
   draw=DS(["",r"""
    const u=Math.min(1,(t*.25)%1.3); STAR(g,cam,[-.6,0,0],Math.max(5,60*(1-u)),u<1?'#ffd06a':'#e8f0ff'); for(let i=0;i<8;i++){ const x=.8+i*.18, h=.2+((i*7)%5)*.1; slab(g,cam,x-.06,x+.06,-.06,.06,-.3,-.3+h,'#666',.9); }
    mono(g,'1.4 suns in 12 km: 3.85×10¹⁷ kg/m³',cam([-2.3,0,1.35]),A,15); mono(g,'1.66 times the density inside a nucleus',cam([-2.3,0,-1.35]),B,13);
    """+TL('ρ = 3.85×10¹⁷ kg/m³ = 1.66 × nuclear density','a star’s core crushed to a ball the size of a city (buildings for scale)')+r"""
    return 'a large gold sun shrinking to a tiny white ball beside a row of grey city buildings'; """]))

sp(n='11', slot=11, when=1967, who='out 4 · the pulsar', mode='star', slug='pulsar-spin', name='Spinning Hundreds of Times a Second', check='R.checkSpin()', zoom=1.35, blurb=B_,
   eli5="Ever seen a figure skater spin faster when they pull their arms in? Stars do the same! The Sun turns once every 25 days. Squeeze it down to the size of a city, and it would spin over a thousand times every second. Real neutron stars spin a bit slower, but still very fast, and they sweep beams of radio waves around like a lighthouse. In 1967, a student named Jocelyn Bell Burnell noticed the regular blips and discovered them: pulsars. The page spins a neutron star with its beams.",
   grown="Angular momentum L = Iω with I ∝ MR²: P scales as R². The Sun (25 d, 6.957×10⁸ m) squeezed to 12 km: P = 0.643 ms. Real cores spin more slowly before collapse; the Crab pulsar turns every 33 ms; the fastest known pulsar about every 1.4 ms (spun up by a companion). Discovered by Bell Burnell and Hewish, 1967. Collapsing only to 1200 km gives 6426 ms and is caught. The drawing spins a neutron star with two sweeping beams.",
   draw=DS(["",r"""
    const a=t*6; STAR(g,cam,[0,0,0],10,'#e8f0ff'); for(const s of [1,-1]){ const d=[Math.cos(a)*s,Math.sin(a)*s*.4,.5*s]; line(g,[cam([0,0,0]),cam([d[0]*2.2,d[1]*2.2,d[2]*2.2])],'rgba(170,208,255,.8)',5); }
    const P=[]; for(let k=0;k<=60;k++){ const b=k/60*6.283; P.push(cam([.5*Math.cos(b),.5*Math.sin(b)*.4,0])); } line(g,P,'rgba(255,255,255,.3)',1);
    mono(g,'the Sun squeezed to 12 km: one turn in 0.643 ms',cam([-2.3,0,1.35]),A,15); mono(g,'the Crab pulsar: 33 ms · found 1967',cam([-2.3,0,-1.35]),B,13);
    """+TL('P ∝ R²: 25 days × (12 km / 6.957×10⁸ m)² = 0.643 ms','a neutron star sweeping two radio beams like a lighthouse')+r"""
    return 'a small white ball at the centre with two pale blue beams sweeping around it'; """]))

sp(n='12', slot=12, when=1987, who='out 5 · SN 1987A', mode='star', slug='sn1987a-neutrinos', name='The Neutrinos That Came First', check='R.checkSN1987A()', zoom=1.35, blurb=B_,
   eli5="In 1987, a star blew up in a small galaxy next door to ours. Before anyone saw the light, giant underground tanks of water in Japan and the USA caught a burst of about two dozen neutrinos, all within seconds. The neutrinos had raced out of the collapsing core hours before the explosion reached the surface. Billions of them passed through every bit of your body that day too, if you were alive! It proved the collapse story right. The page sends the neutrino wave across space to the Earth.",
   grown="N = 2.587×10⁴⁶ J / 12 MeV = 1.35×10⁵⁸ neutrinos, at 51.4 kpc: fluence 4.26×10¹⁴ m⁻², about 4.3×10¹⁰ through each cm². Kamiokande-II (11 events), IMB (8) and Baksan (5) recorded them on 23 February 1987, about 3 hours before the optical brightening. 1.2 MeV neutrinos give 4.26×10¹⁵ and is caught. The drawing sends a thin neutrino shell from the Magellanic Cloud to a tiny Earth, ahead of the light.",
   draw=DS(["",r"""
    STAR(g,cam,[-2,0,0],6,'#ffd06a'); dot(g,cam([2,0,0]),6,'#5aa8ff'); mono(g,'Earth',cam([1.8,0,-.25]),B,12); mono(g,'LMC, 51.4 kpc',cam([-2.3,0,-.3]),B,12);
    const u=(t*.25)%1; const x=-2+u*4.2; line(g,[cam([x,0,-.8]),cam([x,0,.8])],'rgba(200,220,255,.85)',3); const xl=-2+Math.max(0,u-.12)*4.2; line(g,[cam([xl,0,-.6]),cam([xl,0,.6])],'rgba(255,208,106,.7)',2);
    mono(g,'1.35×10⁵⁸ neutrinos → 4.26×10¹⁴ per m² at Earth',cam([-2.3,0,1.35]),A,15); mono(g,'pale: neutrinos · gold: light, hours behind',cam([-2.3,0,-1.35]),B,13);
    """+TL('N/(4πd²) = 4.26×10¹⁴ m⁻²','the neutrino wavefront (pale) crossing to Earth ahead of the light (gold) · distance not to scale')+r"""
    return 'a gold star on the left, a small blue Earth on the right, and a pale vertical line racing across ahead of a gold one'; """]))

sp(n='13', slot=13, when=2017, who='out 6 · gold', mode='star', slug='r-process-gold', name='Where Gold Comes From', check='R.checkRprocess()', zoom=1.35, blurb=B_,
   eli5="Stars can only build up to iron by fusing. Everything heavier, like gold, platinum and uranium, needs a different trick: a flood of neutrons so thick that a nucleus swallows them faster than it can fall apart, growing heavier and heavier in a split second. Where does such a flood happen? In 2017, two neutron stars crashed into each other, and telescopes saw the glow of freshly made heavy elements. The gold in a ring was probably made that way. This page is marked AMBER because how thick the flood is, and how much comes from crashes compared with exploding stars, is still being worked out.",
   grown="Rapid neutron capture: at n ≈ 10²⁴ cm⁻³ and ⟨σv⟩ ≈ 10⁻¹⁷ cm³/s, τ_capture = 1/(n⟨σv⟩) = 10⁻⁷ s against β-decay times of about 0.1 s: 10⁶ captures per decay, driving nuclei far to the neutron-rich side before they decay back to stability (B²FH, 1957). GW170817, 17 August 2017: kilonova light from fresh r-process elements (AMBER: model densities; mergers against rare supernovae still argued). 10²⁰ cm⁻³ gives only 100 captures per decay and is caught. The drawing races a nucleus up a neutron ladder and lets it decay back toward gold.",
   draw=DS(["",r"""
    const u=(t*.3)%1, n=Math.floor(u*40); for(let i=0;i<40;i++) dot(g,cam([-2+i*.1,0,-.8+i*.035]),i<=n?4:2,i<=n?'#ffffff':'rgba(255,255,255,.25)');
    if(u>.7){ const k=(u-.7)/.3; g.shadowColor='#ffd06a'; g.shadowBlur=25; BALL(g,cam([-2+40*.1-k*1.2,0,-.8+40*.035+k*.4]),10,'#ffd06a'); g.shadowBlur=0; mono(g,'gold',cam([1.2-k*1.2,0,.9+k*.4]),'#ffd06a',14); }
    mono(g,'one capture every 10⁻⁷ s, one decay every 0.1 s',cam([-2.3,0,1.35]),A,15); mono(g,'AMBER: model densities · GW170817 showed it happens',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('τ_capture = 1/(n⟨σv⟩) = 10⁻⁷ s · 10⁶ captures per decay','a nucleus climbing a ladder of swallowed neutrons, then decaying into gold · AMBER')+r"""
    return 'a diagonal ladder of white dots lighting up one by one, ending in a glowing gold ball'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='star', slug='critic-of-the-stars', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because the numbers come from models. It throws out three ideas. 'Two heliums stick together into beryllium and stay': no, beryllium crumbles at once. 'A supernova is mostly light': no, almost all of its energy flies off as invisible neutrinos. And 'any dead star can settle down as a white dwarf': no, past about 1.4 Suns it must collapse. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages' functions: accepted 'big stars die young' (page 3 re-run) and 'most of a star's nuclear energy comes from hydrogen' (page 7 re-run); rejected 'helium fuses to beryllium and stays' (91.85 keV unbound, computed), 'a supernova shines mostly in light' (99% neutrinos), 'any dead star can be a white dwarf' (not above 1.433 suns, computed). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('star',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'a supernova is mostly neutrinos',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the onion · weakest: the r-process',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/star_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv16=slot_svg
def slot_svg(slot, when, who): return _sv16(slot,when,who).replace('fusion','the stars')
