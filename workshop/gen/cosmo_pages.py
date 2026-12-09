exec(open('/home/claude/mayhem/bigbang_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("bigbang:['#1a0606','#6a2a1a']};","bigbang:['#1a0606','#6a2a1a'],cosmo:['#020a10','#1a5a6a']};")
INK = INK.replace("} else if(mode==='bigbang'){", "} else if(mode==='cosmo'){ g.globalAlpha=.45; for(let i=0;i<70;i++){ const x=(i*83.1)%k2.w, y=(i*61.9)%k2.h; g.fillStyle=i%4?'#c8f0ff':'#ffd8a0'; g.beginPath(); g.ellipse(x,y,i%9?1.5:5,i%9?1.5:2,i,0,6.283); g.fill(); } } else if(mode==='bigbang'){",1)
assert INK!=_o and "mode==='cosmo'" in INK
ART = ART.replace("const P={bigbang:","const P={cosmo:['#103a4a','#020a10','#01050a'],bigbang:")
ART = ART.replace("||kind==='bigbang'){","||kind==='bigbang'||kind==='cosmo'){")
assert "cosmo:['#103a4a'" in ART and "kind==='cosmo'" in ART
CX=r"""const EZ=a=>Math.sqrt(9.21e-5/a**4+0.315/a**3+0.6849); const GAL=(g,cam,p,s,col,rot)=>{ for(let i=0;i<24;i++){ const r=i/24*s, a=i*.7+rot; dot(g,cam([p[0]+r*Math.cos(a),p[1],p[2]+r*Math.sin(a)*.4]),2,col); } };"""
def DC(body, flat=False):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('cosmo',[b0, DK+RX+FX+SX+CX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1929, who='in 1 · Hubble’s law', mode='cosmo', slug='hubble-law', name='Everything Moving Away', check='R.checkHubble()', zoom=1.35, blurb=B_,
   eli5="In 1929, Edwin Hubble noticed something amazing: almost every galaxy is moving away from us, and the farther away it is, the faster it goes. It's like raisins in a rising loaf of bread: as the dough swells, every raisin moves away from every other, and the far ones move away fastest. Run the film backwards and everything was squashed together long ago, about fourteen billion years ago. The page spreads galaxies apart like raisins in rising dough.",
   grown="v = H₀d with H₀ = 67.4 km/s/Mpc: 6740 km/s at 100 Mpc. Hubble time 1/H₀ = 14.507 Gyr. Hubble's 1929 value, about 500, implied 2 Gyr, less than the Earth's age (Lemaître had derived the law in 1927). Hubble's own 500 is caught. The drawing spreads a lattice of galaxies uniformly, with arrows growing in proportion to distance.",
   draw=DC(["",r"""
    const s=1+((t*.15)%1)*.8; for(let i=-3;i<=3;i++) for(let j=-2;j<=2;j++){ const p=[i*.55*s,0,j*.45*s]; GAL(g,cam,p,.12,'#c8f0ff',t+i+j); if(i||j) ARROW(g,cam,p,[p[0]*1.25,0,p[2]*1.25],'rgba(255,216,160,.6)',1.5); }
    BALL(g,cam([0,0,0]),5,'#ffd06a'); mono(g,'v = H₀ d · 6740 km/s at 100 Mpc',cam([-2.3,0,1.35]),A,15); mono(g,'run backwards: 14.507 billion years',cam([-2.3,0,-1.35]),B,13);
    """+TL('v = 67.4 km/s/Mpc × d','a lattice of galaxies spreading out · farther ones recede faster (arrows)')+r"""
    return 'a grid of small spiral galaxies drifting apart with arrows that grow longer toward the edges'; """]))

sp(n='02', slot=2, when=1922, who='in 2 · just enough', mode='cosmo', slug='critical-density', name='Five Atoms in a Cubic Metre', check='R.checkCritical()', zoom=1.35, blurb=B_,
   eli5="There's a special amount of stuff the universe can hold that makes space perfectly flat, not curved like a ball or a saddle. Measurements say space is flat, so the universe holds just that amount. And it's tiny: about five hydrogen atoms' worth of stuff in a box one metre on each side! Space is incredibly empty. Most of that 'stuff' isn't even atoms; it's dark matter and dark energy. The page fills a cubic metre with its fair share.",
   grown="ρ_c = 3H₀²/(8πG) = 8.533×10⁻²⁷ kg/m³ = 5.10 hydrogen masses per m³ (Friedmann, 1922). Planck and BAO measure the spatial curvature as zero within about 0.2%. H₀ = 6.74 gives a hundredth and is caught. The drawing shows a cubic metre with five atoms' worth of content.",
   draw=DC(["",r"""
    const E=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]].map(p=>[p[0]*.9,p[1]*.5,p[2]*.9]); [[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]].forEach(([a,b])=>line(g,[cam(E[a]),cam(E[b])],'rgba(200,240,255,.6)',2));
    for(let i=0;i<5;i++){ const p=[.6*Math.cos(t*.3+i*1.26),.3*Math.sin(t*.4+i),.6*Math.sin(t*.3+i*1.26)]; BALL(g,cam(p),6,'#ffd06a'); }
    mono(g,'ρ_c = 8.533×10⁻²⁷ kg/m³',cam([-2.3,0,1.35]),A,15); mono(g,'= 5.10 hydrogen atoms per cubic metre',cam([-2.3,0,-1.35]),B,13);
    """+TL('ρ_c = 3H₀²/8πG = 5.10 hydrogen masses per m³','one cubic metre of the flat universe, holding its average share')+r"""
    return 'a wireframe cube with five small gold balls drifting slowly inside'; """]))

sp(n='03', slot=3, when=1917, who='in 3 · stretched light', mode='cosmo', slug='stretched-light', name='Ultraviolet Arriving as Infrared', check='R.checkStretch()', zoom=1.35, blurb=B_,
   eli5="As space stretches, the light travelling through it gets stretched too, its waves pulled longer. Light from very far galaxies left them as ultraviolet, a kind of light too blue to see, but it gets stretched so much on its long trip that it arrives as infrared, a kind too red to see! That's why the newest space telescope looks in infrared: the most distant galaxies only shine there now. The page stretches a light wave as it crosses the universe.",
   grown="1 + z = λ_obs/λ_emit = a(now)/a(then). Lyman-α (121.567 nm) from z = 14.32 is observed at 1862.4 nm (JWST NIRSpec range). Slipher measured the first galaxy redshifts from 1912. z = 1.432 gives {F:checkStretch(1.432)} nm and is caught. The drawing sends a wave across expanding space, its wavelength growing in step.",
   draw=DC(["",r"""
    const P=[]; for(let x=-2.2;x<=2.2;x+=.01){ const k=Math.pow(15.32,(x+2.2)/4.4); P.push(cam([x,0,.4*Math.sin((x+2.2)*40/k-t*3)])); } const C=['#c89aff','#5aa8ff','#7aff9a','#ffd06a','#ff7a3a','#aa2a2a']; for(let i=0;i<P.length-1;i++){ g.strokeStyle=C[Math.min(5,Math.floor(i/P.length*6))]; g.lineWidth=3; g.beginPath(); g.moveTo(...P[i]); g.lineTo(...P[i+1]); g.stroke(); }
    mono(g,'sent: 121.567 nm (ultraviolet)',cam([-2.3,0,1.0]),'#c89aff',13); mono(g,'received: 1862.4 nm (infrared)',cam([.6,0,1.0]),'#ff7a3a',13); mono(g,'1 + z = 15.32',cam([-2.3,0,1.35]),A,15);
    """+TL('λ = 121.567 nm × (1 + 14.32) = 1862.4 nm','one light wave crossing expanding space, its waves stretched from violet to deep red')+r"""
    return 'a wave tight and violet on the left, stretching out and reddening toward the right'; """],flat=True))

sp(n='04', slot=4, when=1965, who='in 4 · matter takes over', mode='cosmo', slug='matter-radiation-equality', name='When Matter Took Charge', check='R.checkEquality()', zoom=1.35, blurb=B_,
   eli5="In the beginning, the universe was mostly light. But as space stretches, light weakens faster than matter does: the light particles spread out AND each one gets stretched weaker. Matter only spreads out. So after about fifty thousand years, matter became the main ingredient. That's important, because only then could gravity start gathering matter into clumps that would one day become galaxies. The page plots light and matter as space grows, and where they cross.",
   grown="ρ_r ∝ a⁻⁴, ρ_m ∝ a⁻³; Ω_r = 9.210×10⁻⁵ (photons 2.473×10⁻⁵/h² plus three neutrino families), Ω_m = 0.315: equality at z = 3419 (Planck 3402), about 51 thousand years after the Big Bang. Matter ten times thinner is caught. The drawing plots both densities against scale factor on log axes, crossing at equality.",
   draw=DC(["",r"""
    const X=la=>-2.2+(la+6)/6*4.4, Y=lr=>-1+(lr+1)/17*2.2; const P=[], Q=[], L=[]; for(let la=-6;la<=0;la+=.05){ P.push(cam([X(la),0,Y(Math.log10(9.21e-5)-4*la)])); Q.push(cam([X(la),0,Y(Math.log10(0.315)-3*la)])); L.push(cam([X(la),0,Y(Math.log10(0.6849))])); }
    line(g,P,'#ffd8a0',3); line(g,Q,'#5ad8ff',3); line(g,L,'rgba(200,154,255,.6)',2); const le=-Math.log10(3420); BALL(g,cam([X(le),0,Y(Math.log10(.315)-3*le)]),7,'#ffffff');
    mono(g,'z = 3419: matter overtakes light',cam([X(le)+.1,0,Y(Math.log10(.315)-3*le)+.15]),A,13); mono(g,'gold: radiation ∝ a⁻⁴ · cyan: matter ∝ a⁻³ · violet: dark energy',cam([-2.3,0,1.35]),A,13); mono(g,'size of the universe (log) →',cam([.6,0,-1.3]),B,12);
    """+TL('z_eq = Ω_m/Ω_r − 1 = 3419','densities against the universe’s size · radiation falls fastest, matter takes over, dark energy waits')+r"""
    return 'a steep gold line and a less steep cyan line crossing at a white dot, with a flat violet line along the bottom'; """],flat=True))

sp(n='05', slot=5, when=1998, who='in 5 · speeding up', mode='cosmo', slug='deceleration-parameter', name='The Brakes Came Off', check='R.checkAccel()', zoom=1.35, blurb=B_,
   eli5="Everyone expected the universe's expansion to be slowing down, because all the matter's gravity pulls everything back together, like a ball thrown upward slowing as it rises. But the measurements say the opposite: today the expansion is speeding up! Something with a push, called dark energy, outweighs the pull of all the matter. One number, the 'slowing-down number', sums it up, and it comes out negative. The page weighs the pull against the push.",
   grown="Deceleration parameter q₀ = Ω_m/2 + Ω_r − Ω_Λ = −0.5273 (Ω_Λ = 0.6849): ä > 0 today. Matter 1 with no dark energy gives +0.5 and is caught. The drawing balances matter's inward pull against dark energy's outward push on a pair of galaxies.",
   draw=DC(["",r"""
    const d=.8+.4*((t*.2)%1); GAL(g,cam,[-d,0,0],.2,'#c8f0ff',t); GAL(g,cam,[d,0,0],.2,'#c8f0ff',-t); ARROW(g,cam,[-d+.3,0,.15],[-d+.7,0,.15],'#5ad8ff',3); ARROW(g,cam,[d-.3,0,.15],[d-.7,0,.15],'#5ad8ff',3); ARROW(g,cam,[-d-.3,0,-.15],[-d-1.0,0,-.15],'#c89aff',4); ARROW(g,cam,[d+.3,0,-.15],[d+1.0,0,-.15],'#c89aff',4);
    mono(g,'matter pulls: Ω_m/2 = 0.1575 (cyan)',cam([-2.3,0,1.35]),'#5ad8ff',14); mono(g,'dark energy pushes: 0.6849 (violet) · q₀ = −0.5273',cam([-2.3,0,-1.35]),'#c89aff',13);
    """+TL('q₀ = Ω_m/2 + Ω_r − Ω_Λ = −0.5273','two galaxies: matter’s pull inward (cyan), dark energy’s larger push outward (violet)')+r"""
    return 'two small galaxies with short cyan arrows pointing inward and longer violet arrows pointing outward'; """]))

sp(n='06', slot=6, when=2003, who='in 6 · the turn', mode='cosmo', slug='acceleration-onset', name='When the Slowing Stopped', check='R.checkOnset()', zoom=1.35, blurb=B_,
   eli5="The expansion wasn't always speeding up. For most of history, matter was packed close enough that its pull won, and the expansion slowed down. But as space grew, matter spread thin, while dark energy stayed just as strong. About six billion years ago, dark energy's push finally won, and the expansion started speeding up, before the Earth even formed! The page plots the expansion's speed changing from slowing to speeding.",
   grown="Acceleration begins where Ω_m(1+z)³/2 = Ω_Λ: z = 0.632, 6.05 billion years ago; dark energy's density passed matter's at z = 0.296, 3.56 billion years ago (high-z supernovae, Riess et al. 2004, saw the turn). Matter 0.5 gives z = {F:checkOnset(0.5)} and is caught. The drawing plots the scale factor against time, curving from slowing to speeding at the turn.",
   draw=DC(["const T=[], Aa=[]; { const EZ0=a=>Math.sqrt(9.21e-5/a**4+0.315/a**3+0.6849); let tt=0; for(let a=.002;a<=2.5;a+=.002){ tt+=.002/(a*EZ0(a)); T.push(tt); Aa.push(a); } }",r"""
    const tmax=T[T.length-1]; const X=tt=>-2.2+tt/tmax*4.4, Y=a=>-1+a/2.5*2.3; const P=[]; for(let i=0;i<T.length;i+=10) P.push(cam([X(T[i]),0,Y(Aa[i])])); line(g,P,'#5ad8ff',3.5);
    const ia=Aa.findIndex(a=>a>=1/1.632), in1=Aa.findIndex(a=>a>=1); BALL(g,cam([X(T[ia]),0,Y(Aa[ia])]),7,'#c89aff'); mono(g,'turn: z = 0.632',cam([X(T[ia])+.08,0,Y(Aa[ia])-.15]),'#c89aff',13); BALL(g,cam([X(T[in1]),0,Y(1)]),6,'#ffd06a'); mono(g,'now',cam([X(T[in1])-.05,0,Y(1)+.15]),'#ffd06a',13);
    mono(g,'size of the universe against time',cam([-2.3,0,1.35]),A,15); mono(g,'curving down (slowing) then up (speeding)',cam([-2.3,0,-1.35]),B,13);
    """+TL('Ω_m(1+z)³/2 = Ω_Λ at z = 0.632','the universe’s size against time · bends from slowing to speeding at the violet point')+r"""
    return 'a cyan curve rising from lower left, bending over gently then curving upward more steeply, with a violet turning point and a gold now marker'; """],flat=True))

sp(n='07', slot=7, when=2018, who='CENTRE · the age', mode='cosmo', slug='age-of-the-universe', name='The Centre: 13.79 Billion Years', check='R.checkAge()', zoom=1.3, blurb=B_,
   eli5="This is the middle. How old is the universe? Take the recipe, how much light, matter and dark energy there is, which tells you how fast the universe grew at every size. Then add up all the little bits of time it took to grow from a tiny speck to today's size. The answer comes out to 13.79 billion years! Funnily, that's very close to the simple 'run it backwards' guess, because the early slowing-down and the later speeding-up almost cancel out. The page adds up the time slice by slice.",
   grown="t₀ = ∫₀¹ da / (aH(a)), H(a) = H₀√(Ω_r a⁻⁴ + Ω_m a⁻³ + Ω_Λ) with H₀ = 67.4, Ω_m = 0.315: 13.791 Gyr (Planck 2018: 13.797 ± 0.023), 0.951 of 1/H₀. Oldest stars (about 13.5 Gyr) fit inside. Using H₀ = 73.04 in this model, or 6.74, is caught. The drawing fills the area under 1/(aH) slice by slice, the running total ticking to the age.",
   draw=DC(["",r"""
    const X=a=>-2.2+a*4.4, f=a=>1/(a*EZ(a)), Y=v=>-1+v/1.8*2.2; const P=[]; for(let a=.02;a<=1;a+=.01) P.push(cam([X(a),0,Y(Math.min(1.8,f(a)))])); line(g,P,'#5ad8ff',3.5);
    const u=Math.min(1,(t*.2)%1.3); let s=0; const n=Math.floor(u*50); for(let i=0;i<n;i++){ const a0=i/50, a1=(i+1)/50, am=(a0+a1)/2; slab(g,cam,X(a0),X(a1)-.005,-.02,.02,-1,Y(Math.min(1.8,f(am))),'rgba(90,216,255,.35)',1); } let tot=0; for(let i=0;i<2000*u;i++){ const a=(i+.5)/2000; tot+=f(a)/2000; } 
    mono(g,'t = '+(tot*14.507).toFixed(2)+' billion years',cam([-2.3,0,1.35]),A,16); mono(g,'adds up to 13.791 (Planck 13.797)',cam([-2.3,0,1.08]),B,13); mono(g,'size of the universe, 0 → now',cam([.4,0,-1.3]),B,12);
    """+TL('t₀ = ∫ da/(aH) = 13.791 billion years','the time to grow each step in size (cyan), summed slice by slice into the age')+r"""
    return 'a cyan curve over an axis with translucent slices filling in beneath it from left to right and a running age total'; """],flat=True))

sp(n='08', slot=8, when=1980, who='out 1 · the horizon', mode='cosmo', slug='particle-horizon', name='Forty-Six Billion Light-Years', check='R.checkHorizon()', zoom=1.35, blurb=B_,
   eli5="If the universe is 13.8 billion years old, can we only see 13.8 billion light-years away? No, it's farther! While the light was travelling to us, the space behind it kept stretching. So the places that sent the oldest light we can see are now about 46 billion light-years away. That makes the part of the universe we can see a giant bubble about 92 billion light-years across. And beyond that there's surely more we can never see. The page shows light crawling toward us while space stretches under it.",
   grown="Comoving particle horizon c∫da/(a²H) = 46.1 Gly; the last-scattering surface (z = 1100) is now 45.2 Gly away; diameter about 92 Gly. Putting the CMB at z = 11 is caught. The drawing sends a photon from a distant galaxy toward us across a grid that stretches as it travels.",
   draw=DC(["",r"""
    const u=(t*.15)%1, s=1+u*2; for(let i=-4;i<=4;i++) line(g,[cam([i*.25*s,0,-.6]),cam([i*.25*s,0,.6])],'rgba(200,240,255,.15)',1); BALL(g,cam([0,0,0]),6,'#ffd06a'); mono(g,'us',cam([-.1,0,-.3]),B,12);
    GAL(g,cam,[-.9*s,0,0],.15,'#c8f0ff',t); const xp=-.9*s*(1-u); BALL(g,cam([xp,0,0]),4,'#ffffff'); line(g,[cam([-.9*s,0,0]),cam([xp,0,0])],'rgba(255,255,255,.5)',1.5);
    mono(g,'observable radius now: 46.1 billion light-years',cam([-2.3,0,1.35]),A,15); mono(g,'the CMB’s source: 45.2 · not 13.8',cam([-2.3,0,-1.35]),B,13);
    """+TL('χ = c ∫ da/(a²H) = 46.1 Gly','a photon crawling toward us while the grid it crosses stretches, carrying its source far away')+r"""
    return 'faint vertical grid lines spreading apart, a galaxy drifting left, a white photon moving right toward a gold dot'; """]))

sp(n='09', slot=9, when=2024, who='out 2 · the earliest', mode='cosmo', slug='earliest-galaxy', name='A Galaxy 286 Million Years Old', check='R.checkEarliest()', zoom=1.35, blurb=B_,
   eli5="In 2024, a space telescope spotted a galaxy whose light left it when the universe was only about 286 million years old, just two percent of its life so far. If the universe's whole history were one day, we'd be seeing this galaxy at about half past midnight! And it was already shining brightly with stars, earlier than many people expected. The page puts that galaxy on a timeline of cosmic history.",
   grown="JADES-GS-z14-0, spectroscopic z = 14.32 (JWST, 2024): age at emission ∫₀^{a} da/(aH) = 285.6 Myr, 2.07% of 13.791 Gyr. z = 1.432 is caught. The drawing places it on a timeline from the Big Bang to now.",
   draw=DC(["",r"""
    line(g,[cam([-2.2,0,0]),cam([2.2,0,0])],'#5ad8ff',3); const X=tm=>-2.2+tm/13791*4.4; [[0.38,'CMB'],[285.6,'JADES-GS-z14-0'],[9200,'Sun forms'],[13791,'now']].forEach(([tm,l],i)=>{ BALL(g,cam([X(tm),0,0]),i===1?9:5,i===1?'#ffd06a':'#c8f0ff'); mono(g,l,cam([X(tm)-.1,0,i%2?.3:-.35]),i===1?'#ffd06a':B,12); });
    const u=(t*.2)%1; dot(g,cam([X(285.6)+u*(X(13791)-X(285.6)),0,.05*Math.sin(u*40)]),3,'#ffffff');
    mono(g,'seen at 285.6 million years · 2.07% of history',cam([-2.3,0,1.35]),A,15);
    """+TL('t(z = 14.32) = 285.6 Myr','cosmic history as a line · the earliest confirmed galaxy (gold) near its start, its light crossing to now')+r"""
    return 'a horizontal cyan timeline with a gold point near the left end and a white dot travelling right'; """]))

sp(n='10', slot=10, when=1998, who='out 3 · the supernovae', mode='cosmo', slug='supernova-dimming', name='Too Faint to Be Slowing', check='R.checkSupernova()', zoom=1.35, blurb=B_,
   eli5="One kind of exploding star always blows up with nearly the same brightness, so it works like a standard light bulb: the fainter it looks, the farther away it is. In 1998, two teams measured lots of them and found the far ones were fainter than they should be if the expansion were slowing down. They were farther than expected, which means the expansion is speeding up! It won a Nobel Prize. The page compares how bright they'd look in each kind of universe.",
   grown="Flat ΛCDM luminosity distance against an Einstein–de Sitter universe (Ω_m = 1): at z = 0.5, Δm = 0.388 mag (43% dimmer). High-z Supernova Search Team (Riess, Schmidt) and Supernova Cosmology Project (Perlmutter), 1998; Nobel 2011. z = 0.05 gives {F:checkSupernova(0.05)} and is caught. The drawing plots distance modulus against redshift for both universes with sample supernovae on the dark-energy curve.",
   draw=DC(["",r"""
    const X=z=>-2.2+z/1*4.4, dLf=(z,om,ol)=>{ let s=0; for(let i=0;i<200;i++){ const zz=(i+.5)/200*z; s+=1/Math.sqrt(om*(1+zz)**3+ol)*z/200; } return (1+z)*s; }, Y=z=>-1+(5*Math.log10(Math.max(1e-3,dLf(z,.315,.685)))+15)/15*2.2, Yd=z=>-1+(5*Math.log10(Math.max(1e-3,dLf(z,1,0)))+15)/15*2.2;
    const P=[], Q=[]; for(let z=.01;z<=1;z+=.01){ P.push(cam([X(z),0,Y(z)])); Q.push(cam([X(z),0,Yd(z)])); } line(g,Q,'rgba(255,216,160,.7)',2.5); line(g,P,'#5ad8ff',3.5);
    for(let i=0;i<10;i++){ const z=.1+i*.09; BALL(g,cam([X(z),0,Y(z)+.03*Math.sin(i*3)]),5,'#ffffff'); }
    mono(g,'at z = 0.5: 0.388 magnitudes fainter',cam([-2.3,0,1.35]),A,15); mono(g,'cyan: with dark energy · gold: matter only',cam([-2.3,0,-1.35]),B,13);
    """+TL('Δm(z = 0.5) = 0.388 mag','how faint standard supernovae look against redshift: with dark energy (cyan) and without (gold)')+r"""
    return 'two rising curves, the cyan one above the gold one, with white supernova points along the cyan curve'; """],flat=True))

sp(n='11', slot=11, when=1989, who='out 4 · the vacuum', mode='cosmo', slug='vacuum-energy-problem', name='Wrong by 10¹²³', check='R.checkVacuum()', zoom=1.35, blurb=B_,
   eli5="Dark energy might be the energy of empty space itself. Measured, it's tiny: in each cubic metre, about the energy of three protons' worth of mass. But when physicists try to estimate the energy of empty space from the rules of tiny particles, the simple guess comes out bigger by a 1 followed by 123 zeros! That's the worst mismatch between a theory and a measurement in all of physics, and nobody knows the answer. The page stacks the two numbers side by side, which takes some squeezing.",
   grown="ρ_Λc² = Ω_Λρ_cc² = 5.252×10⁻¹⁰ J/m³ (3.3 GeV/m³). A naive zero-point estimate cut off at the Planck scale, c⁷/(ħG²) = 4.63×10¹¹³ J/m³: ratio 10^122.95 (Weinberg's 1989 review set out the problem). The estimate is deliberately crude; the arithmetic is exact. ħ ten times larger is caught. The drawing climbs a ladder of powers of ten from the measured value to the guess.",
   draw=DC(["",r"""
    const n=Math.min(123,Math.floor((t*8)%140)); for(let i=0;i<=n;i+=3){ const x=-2.1+i/123*4.2; slab(g,cam,x-.012,x+.012,-.05,.05,-1,-1+i/123*2.2,i<3?'#5ad8ff':'rgba(200,154,255,.7)',.9); }
    mono(g,'measured: 5.252×10⁻¹⁰ J/m³',cam([-2.3,0,-1.25]),'#5ad8ff',13); mono(g,'naive guess: 4.63×10¹¹³ J/m³',cam([.7,0,1.25]),'#c89aff',13); mono(g,'10^'+n+' of 10^122.95',cam([-2.3,0,1.35]),A,15);
    """+TL('c⁷/(ħG²) ÷ ρ_Λc² = 10^122.95','a staircase of powers of ten from the measured vacuum energy (cyan) to the naive quantum guess (violet)')+r"""
    return 'a long staircase of thin violet bars rising from a short cyan one at the left to the top right'; """]))

sp(n='12', slot=12, when=2003, who='out 5 · the far future', mode='cosmo', slug='far-future-expansion', name='Doubling Every Twelve Billion Years', check='R.checkFuture()', zoom=1.35, blurb=B_,
   eli5="What happens next? As matter keeps spreading thinner, dark energy takes over completely, and the universe will keep growing forever, doubling in size every twelve billion years or so. Galaxies far away will be carried off faster and faster until their light can never reach us again. Far in the future, astronomers in our galaxy would see only their own neighbourhood, with a dark, empty sky beyond. The page runs the clock forward and watches galaxies slip away.",
   grown="As a → ∞, H → H₀√Ω_Λ = 55.78 km/s/Mpc: exponential expansion with doubling time ln2/H = 12.15 Gyr. Objects beyond the event horizon (about 16 Gly now) recede past reach (Krauss and Scherrer, 2007, on a future empty sky). Matter 0.5 gives a {F:checkFuture(0.5)}-billion-year doubling and is caught. The drawing expands a field of galaxies, those beyond a ring fading out.",
   draw=DC(["const r=R.lcg(12); const Gs=[]; for(let i=0;i<40;i++) Gs.push([r()*6.283,.2+r()*1.4]);",r"""
    const u=(t*.12)%1, s=Math.pow(2,u*3); BALL(g,cam([0,0,0]),6,'#ffd06a'); const P=[]; for(let k=0;k<=60;k++){ const a=k/60*6.283; P.push(cam([1.2*Math.cos(a),0,1.2*Math.sin(a)*.5])); } line(g,P,'rgba(200,154,255,.6)',1.5);
    for(const q of Gs){ const d=q[1]*s; if(d<2.6){ const p=[d*Math.cos(q[0]),0,d*Math.sin(q[0])*.5]; g.globalAlpha=d<1.2?1:Math.max(0,1-(d-1.2)/1.4); GAL(g,cam,p,.08,'#c8f0ff',t); g.globalAlpha=1; } }
    mono(g,'doubling every 12.15 billion years · H → 55.78',cam([-2.3,0,1.35]),A,15); mono(g,'beyond the ring, light can never reach us',cam([-2.3,0,-1.35]),B,13);
    """+TL('ln2 / (H₀√Ω_Λ) = 12.15 Gyr','galaxies carried outward faster and faster, fading as they pass beyond reach')+r"""
    return 'small galaxies spreading out from a gold centre, fading as they cross a violet ring'; """]))

sp(n='13', slot=13, when=2019, who='out 6 · the tension', mode='cosmo', slug='hubble-tension', name='Two Answers for One Number', check='R.checkTension()', zoom=1.35, blurb=B_,
   eli5="There are two ways to measure how fast the universe is expanding today. One uses the baby picture of the universe, the microwave glow, plus our recipe. The other measures nearby galaxies step by step, like using a ladder. They should agree, but they don't: one says about 67, the other about 73, and both are careful measurements. It might be a mistake hiding somewhere, or a sign that our recipe is missing an ingredient. That's why this page is marked AMBER. It shows the two answers that won't meet.",
   grown="Planck CMB (ΛCDM): H₀ = 67.4 ± 0.5; SH0ES (Cepheids + type Ia supernovae, Riess et al.): 73.04 ± 1.04: difference 4.89σ. In this model H₀ = 73.04 would give an age of 12.73 Gyr (AMBER: unresolved; JWST rechecks of the Cepheids have so far upheld them). A ladder value equal to the CMB's is caught. The drawing plots both measurements with their error bars.",
   draw=DC(["",r"""
    const X=h=>-2.2+(h-64)/12*4.4; line(g,[cam([-2.2,0,-.8]),cam([2.2,0,-.8])],'rgba(255,255,255,.3)',1); for(let h=64;h<=76;h+=2) mono(g,String(h),cam([X(h)-.08,0,-1.05]),B,11);
    [[67.4,.5,'#5ad8ff','CMB 67.4',.3],[73.04,1.04,'#ffd06a','ladder 73.04',-.2]].forEach(([h,e,c,l,z])=>{ line(g,[cam([X(h-e),0,z]),cam([X(h+e),0,z])],c,4); BALL(g,cam([X(h),0,z]),8,c); mono(g,l,cam([X(h)-.3,0,z+.2]),c,13); });
    mono(g,'4.89 standard deviations apart',cam([-2.3,0,1.35]),A,15); mono(g,'AMBER: unresolved',cam([-2.3,0,1.08]),'#ffb03a',13);
    """+TL('(73.04 − 67.4)/√(0.5² + 1.04²) = 4.89σ','the two measured expansion rates with their error bars, not overlapping · AMBER')+r"""
    return 'a number line with a cyan point and bar on the left and a gold point and wider bar on the right, not touching'; """],flat=True))

sp(n='14', slot=None, when=None, who='the critic of all', mode='cosmo', slug='critic-of-the-expansion', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because two good measurements disagree. It throws out three ideas. 'We can only see 13.8 billion light-years away': no, space stretched while the light travelled, so it's about 46. 'The expansion has always been speeding up': no, for most of history it was slowing. And 'the universe is mostly matter': no, about two-thirds is dark energy. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages' functions: accepted 'the expansion is speeding up' (page 5 re-run) and 'the universe is about 13.8 billion years old' (the age integral re-run); rejected 'the observable universe is 13.8 billion light-years in radius' (46.1, computed), 'it has always been speeding up' (slowing before z = 0.632), 'the universe is mostly matter' (31.5%). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('cosmo',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'46 billion, not 13.8',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the age · weakest: the Hubble tension',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/cosmo_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv18=slot_svg
def slot_svg(slot, when, who): return _sv18(slot,when,who).replace('the first minutes','the expansion')
