exec(open('/home/claude/mayhem/dirac_pages.py',encoding='utf-8').read())
import json as _json, os as _os
S = []
_o=INK
INK = INK.replace("dirac:['#0a0820','#e84a3a']};","dirac:['#0a0820','#e84a3a'],feynman:['#0a1a10','#3ae88a']};")
INK = INK.replace("} else if(mode==='dirac'){", "} else if(mode==='feynman'){ g.globalAlpha=.22; g.strokeStyle='#3ae88a'; g.lineWidth=1.2; for(let i=0;i<7;i++){ g.beginPath(); for(let x=0;x<=k2.w;x+=6){ const y=k2.h*(.12+i*.13)+6*Math.sin(x*.08+i); x?g.lineTo(x,y):g.moveTo(x,y); } g.stroke(); } } else if(mode==='dirac'){",1)
assert INK!=_o and "mode==='feynman'" in INK
ART = ART.replace("const P={dirac:","const P={feynman:['#3ae88a','#0a1a10','#040c08'],dirac:")
ART = ART.replace("||kind==='dirac'){","||kind==='dirac'||kind==='feynman'){")
assert "feynman:['#3ae88a'" in ART and "kind==='feynman'" in ART
FEYN=r"""const FERM=(g,cam,a,b,col,t)=>{ line(g,[cam(a),cam(b)],col||'#ffffff',3); const m=[(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2], d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]], L=Math.hypot(...d)||1; ARROW(g,cam,[m[0]-d[0]/L*.08,m[1]-d[1]/L*.08,m[2]-d[2]/L*.08],[d[0]/L*.16,d[1]/L*.16,d[2]/L*.16],col||'#ffffff',3); const u=((t||0)*.5)%1; dot(g,cam([a[0]+d[0]*u,a[1]+d[1]*u,a[2]+d[2]*u]),4,col||'#ffffff'); };
const PHOT=(g,cam,a,b,col,t)=>{ const P=[], d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]], L=Math.hypot(...d)||1, n=[-d[2]/L,0,d[0]/L]; for(let s=0;s<=1;s+=.01){ const w=.07*Math.sin(s*L*28-(t||0)*6); P.push(cam([a[0]+d[0]*s+n[0]*w,a[1]+d[1]*s+.04*Math.cos(s*L*28-(t||0)*6),a[2]+d[2]*s+n[2]*w])); } line(g,P,col||'#3ae88a',2.5); };
const VTX=(g,cam,p)=>{ g.shadowColor='#ffd06a'; g.shadowBlur=14; BALL(g,cam(p),6,'#ffd06a'); g.shadowBlur=0; };
const LOOP=(g,cam,c,r,col,t)=>{ const P=[]; for(let a=0;a<=6.3;a+=.05) P.push(cam([c[0]+r*Math.cos(a),c[1]+.3*r*Math.sin(a+(t||0)),c[2]+r*Math.sin(a)])); line(g,P,col||'#ff7aa8',2.5); };"""
def DF(mode, body, **kw):
    b0, b1 = body
    return D(mode, [b0, ARROW + FEYN + b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1916, who='in 1 · α', mode='feynman', slug='alpha-one-number', name='One Number for All of Electricity', check='R.checkAlpha()', zoom=1.35, blurb=B_,
   eli5="How strong is electricity, really? Scientists boiled it down to one plain number with no units at all, about 1 divided by 137. It's the same number whether you measure in metres or miles, in Britain or on Mars. It's small, and that's lucky: it means every correction in the theory of light and electrons is about 137 times smaller than the one before, so you can add them up one at a time, like getting closer and closer to the right answer. The page builds the number from four measured constants.",
   grown="α = e²/(4πε₀ħc) = 1/137.036 (e, ħ, c exact in the 2019 SI; ε₀ measured). Sommerfeld introduced it in 1916 for the fine structure of hydrogen (shelf XV, page 4). Doubling ε₀ gives 1/274 and is caught. The drawing balances the four constants on a scale whose pointer settles at 1/137.",
   draw=DF('feynman',["",r"""
    const vals=[['e²','#ffd06a'],['4πε₀','#7ad8ff'],['ħ','#c89aff'],['c','#ff7aa8']]; vals.forEach(([l,col],i)=>{ const a=t*.6+i*1.571; BALL(g,cam([1.1*Math.cos(a),1.1*Math.sin(a),.3*Math.sin(a*2)]),12,col); mono(g,l,cam([1.1*Math.cos(a)+.15,1.1*Math.sin(a),.3*Math.sin(a*2)+.15]),A,16); });
    g.shadowColor='#3ae88a'; g.shadowBlur=24; BALL(g,cam([0,0,0]),16,'#3ae88a'); g.shadowBlur=0; mono(g,'α = 1/137.036',cam([-.6,0,-.5]),A,22);
    """+TL('α = e²/(4πε₀ħc) = 1/137.036','four constants orbiting one pure number · each QED correction is a power of it')+r"""
    return 'four coloured constants orbiting a glowing green ball labelled one over 137'; """]))

sp(n='02', slot=2, when=1949, who='in 2 · a photon swapped', mode='feynman', slug='photon-exchange', name='A Force Is a Photon Being Swapped', check='R.checkExchange()', zoom=1.35, blurb=B_,
   eli5="How do two electrons push each other away without touching? Richard Feynman drew it as a picture: they toss a particle of light back and forth, like two skaters throwing a ball and sliding apart. Add up every possible way the light could be thrown, and you get exactly the old rule: the push gets weaker with distance in a very particular way. The page draws the swap and adds up the throws at three distances.",
   grown="One-photon exchange: V(r) = ∫d³q e^(iq·r)/(q²(2π)³) = (1/2π²r)∫₀^∞ sin(qr)/q dq = 1/(4πr). Computed by quadrature with a soft cut-off e^(−0.01q): ratio to π/2 is 0.994, 0.997, 0.999 at r = 1, 2, 5 (the cut-off accounts for the rest). Feynman, 1949. A photon of mass 1 turns it into e^(−r)/r and is caught. The drawing shows two electron lines bending apart after exchanging a wavy photon, beside the 1/r curve.",
   draw=DF('feynman',["",r"""
    FERM(g,cam,[-1.6,0,-1.1],[-.8,0,0],'#7ad8ff',t); FERM(g,cam,[-.8,0,0],[-1.6,0,1.1],'#7ad8ff',t); FERM(g,cam,[.6,0,-1.1],[-.2,0,0],'#7ad8ff',t+.5); FERM(g,cam,[-.2,0,0],[.6,0,1.1],'#7ad8ff',t+.5); PHOT(g,cam,[-.8,0,0],[-.2,0,0],'#3ae88a',t); VTX(g,cam,[-.8,0,0]); VTX(g,cam,[-.2,0,0]);
    const P=[]; for(let r=.15;r<=2.4;r+=.03) P.push(cam([1.1+r*.55,0,-1.1+Math.min(2.2,.25/r)])); line(g,P,'#ffd06a',3); mono(g,'1/(4πr)',cam([1.6,0,.6]),A,15);
    """+TL('one photon swapped → Coulomb’s 1/r, computed at r = 1, 2, 5','two electrons (blue) exchange a photon (green) and veer apart · gold: the potential it builds')+r"""
    return 'two blue electron lines meeting a green wavy photon between them and veering apart, beside a gold falling curve'; """]))

sp(n='03', slot=3, when=1906, who='in 3 · Thomson', mode='feynman', slug='thomson-scattering', name='How Light Gets Through the Sun', check='R.checkThomson()', zoom=1.35, blurb=B_,
   eli5="When light hits a free electron, the electron jiggles in time with the light and sends some of it off in a new direction. How likely is that bump? It's like the electron has a tiny target area, much smaller than an atom. Inside the Sun, light bumps into electrons so often that it takes many thousands of years for light from the middle to wander out! The page shows light bouncing off electrons in a zigzag.",
   grown="σ_T = (8π/3)r_e², r_e = e²/(4πε₀m_ec²): 6.6525×10⁻²⁹ m² (J. J. Thomson, 1906; the low-energy limit of QED's Compton diagrams). It sets the photon random walk through the Sun's radiative zone and the opacity of the universe before recombination. The proton's mass gives a cross-section 3.4 million times smaller and is caught. The drawing sends a photon zigzagging through a cloud of electrons.",
   draw=DF('feynman',["const r=R.lcg(3); const E_=[]; for(let i=0;i<40;i++) E_.push([r()*4-2,r()*1.2-.6,r()*2-1]); const W=[]; let p=[-2.2,0,0]; for(let i=0;i<14;i++){ const q=E_[(i*7)%40]; W.push(q); }",r"""
    for(const e of E_) dot(g,cam(e),3,'#7ad8ff'); const n=Math.floor((this.f/20)%15); let a=[-2.4,0,0]; for(let i=0;i<n&&i<W.length;i++){ PHOT(g,cam,a,W[i],'#ffd06a',t); a=W[i]; VTX(g,cam,a); }
    mono(g,'σ_T = 6.65×10⁻²⁹ m² per electron',cam([-2.3,0,1.3]),A,15);
    """+TL('σ_T = (8π/3) r_e² = 6.6525×10⁻²⁹ m²','a photon zigzags from electron to electron · the reason sunlight takes so long to leave the core')+r"""
    return 'a gold wavy photon zigzagging between blue electrons scattered through a cloud'; """]))

sp(n='04', slot=4, when=1923, who='in 4 · Compton', mode='feynman', slug='compton-kick', name='Light Hits Like a Ball', check='R.checkCompton()', zoom=1.35, blurb=B_,
   eli5="In 1923, Arthur Compton bounced X-rays off electrons and found the X-rays came back a little bit longer, a little less energetic, exactly as if they were tiny balls knocking into the electrons and losing some push. The amount depends only on the bounce angle, not on the X-ray's colour. That was the proof that light comes in particle-like pieces. The page bounces an X-ray off an electron and stretches its wave.",
   grown="Δλ = (h/m_ec)(1 − cos θ): 2.4263 pm at 90°, 4.8526 pm at 180°. Arthur Compton, 1923 (Nobel 1927); the QED tree diagrams (two of them) give this kinematics plus the Klein–Nishina rates. Using 180° doubles it and is caught. The drawing sends a short gold wave in, an electron recoils, and a longer wave leaves at the bounce angle.",
   draw=DF('feynman',["",r"""
    const u=(t*.4)%1; if(u<.5){ const P=[]; for(let x=-2.4;x<=-2.4+u*4.4;x+=.01) P.push(cam([x,0,.15*Math.sin(x*30)])); line(g,P,'#ffd06a',2.5); BALL(g,cam([0,0,0]),9,'#7ad8ff'); }
    else { const k=(u-.5)*2; BALL(g,cam([k*.9,0,-k*.9]),9,'#7ad8ff'); const P=[]; for(let s=0;s<=k*2;s+=.01) P.push(cam([s*.0,0,s])); const Q=[]; for(let s=0;s<=k*2;s+=.01) Q.push(cam([.12*Math.sin(s*22),0,s])); line(g,Q,'#ff9a3a',2.5); }
    mono(g,'90°: longer by 2.4263 pm, any colour',cam([-2.3,0,1.3]),A,15);
    """+TL('Δλ = (h/mc)(1 − cos θ) = 2.4263 pm at 90°','an X-ray in (gold), the electron recoils, a longer wave leaves upward (orange)')+r"""
    return 'a gold wave striking a blue electron that recoils downward while a longer orange wave leaves upward'; """]))

sp(n='05', slot=5, when=1974, who='in 5 · the collider yardstick', mode='feynman', slug='muon-pair', name='Annihilate, and Make Something New', check='R.checkMuPair()', zoom=1.35, blurb=B_,
   eli5="Smash an electron into its antimatter twin and they vanish into a flash of energy, which can then turn into something completely different: a pair of muons, heavier cousins of the electron. Feynman's rules say exactly how often that happens, and it gets rarer the harder you smash, in a perfectly predictable way. Every particle collider checks itself against this. The page shows the annihilation and the muon pair flying out.",
   grown="σ(e⁺e⁻ → μ⁺μ⁻) = 4πα²(ħc)²/(3s): 0.869 nb at √s = 10 GeV, falling as 1/s. The ratio R = σ(hadrons)/σ(μμ) counts quark colours (shelf XII): about 3 × Σq² (measured at SLAC and elsewhere from 1974). Running at ten times the energy gives 0.0087 nb and is caught. The drawing shows the s-channel diagram: e⁻ and e⁺ meet, a photon, then μ⁺ and μ⁻.",
   draw=DF('feynman',["",r"""
    FERM(g,cam,[-2,0,-1],[-.7,0,0],'#7ad8ff',t); FERM(g,cam,[-.7,0,0],[-2,0,1],'#e84a3a',t); PHOT(g,cam,[-.7,0,0],[.7,0,0],'#3ae88a',t); FERM(g,cam,[.7,0,0],[2,0,1],'#ffd06a',t); FERM(g,cam,[2,0,-1],[.7,0,0],'#ff9a3a',t); VTX(g,cam,[-.7,0,0]); VTX(g,cam,[.7,0,0]);
    mono(g,'e⁻',cam([-2.2,0,-1.2]),A,15); mono(g,'e⁺',cam([-2.2,0,1.2]),A,15); mono(g,'μ⁻',cam([2.05,0,1.2]),A,15); mono(g,'μ⁺',cam([2.05,0,-1.2]),A,15); mono(g,'0.869 nb at 10 GeV, falling as 1/s',cam([-1.3,0,1.45]),A,14);
    """+TL('σ = 4πα²(ħc)²/(3s) = 0.869 nb at √s = 10 GeV','electron and positron annihilate into a photon, which becomes a muon pair')+r"""
    return 'a Feynman diagram: blue and red lines meeting at a gold point, a green wavy photon, and gold and orange lines leaving'; """]))

sp(n='06', slot=6, when=1897, who='in 6 · the classical radius', mode='feynman', slug='classical-radius', name='Where the Old Physics Breaks', check='R.checkRadius()', zoom=1.35, blurb=B_,
   eli5="If an electron were a tiny ball of charge, how big would it have to be so that its own electric energy equalled its whole weight? About 3 femtometres, a bit bigger than a proton. Squeeze it smaller and the old rules say its energy goes to infinity, which is nonsense! But quantum effects start mattering at a much bigger size, 137 times bigger. So the old picture breaks down long before you'd reach that problem. QED was built to fix this. The page compares the two sizes.",
   grown="r_e = αħ/(m_ec) = 2.818 fm vs the reduced Compton wavelength ħ/(m_ec) = 386.2 fm; ratio α. Classical self-energy diverges as r → 0; QED handles the divergences by renormalisation (Tomonaga, Schwinger, Feynman, Dyson, 1946 to 1949). Using α² gives 0.021 fm and is caught. The drawing nests the two spheres: the quantum one 137 times wider, the classical one at its centre.",
   draw=DF('feynman',["",r"""
    for(const [R_,col,l] of [[1.3,'#3ae88a','quantum size ħ/mc = 386 fm'],[1.3/137*8,'#ff7aa8','classical radius 2.818 fm (×8 to see it)']]){ for(let k=0;k<3;k++){ const P=[]; for(let a=0;a<=6.3;a+=.05){ const v=[0,0,0]; v[k]=R_*Math.cos(a+t*.2); v[(k+1)%3]=R_*Math.sin(a+t*.2); P.push(cam(v)); } line(g,P,col,k?1:2.5); } }
    mono(g,'ratio: α = 1/137',cam([-2.3,0,1.35]),A,16);
    """+TL('r_e = α · ħ/mc = 2.818 fm','the quantum sphere (green) is 137 times wider than the classical one (pink, magnified)')+r"""
    return 'a large green wire sphere with a small pink sphere at its centre'; """]))

sp(n='07', slot=7, when=1948, who='CENTRE · a_e from the diagrams', mode='feynman', slug='g-minus-two', name='The Centre: The Best-Tested Number in Science', check='R.checkCentre()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Remember the electron's magnet being 'twice as strong, and a hair more'? Feynman's rules let you calculate that hair. You draw every way the electron can briefly toss out and catch back bits of light: one loop, then pictures with two loops, three, four, five, thousands of drawings in all. Add them up and you get a number with 12 digits. Measure it in a lab, and the two agree to less than one part in a billion! It's like measuring the distance from here to the Moon and being right to the width of a hair. The page stacks the loops and adds them up.",
   grown="a_e = Σ Aₙ(α/π)ⁿ, A₁ = ½ (Schwinger 1948), A₂ = −0.328478965579 (Petermann, Sommerfield 1957), A₃ = 1.181241456587 (Laporta and Remiddi 1996), A₄ = −1.912245764926 (Laporta 2017), A₅ = 6.737 (Aoyama, Kinoshita, Nio 2019; the 12,672 five-loop diagrams), plus mass-dependent muon and tau loops (2.8×10⁻¹²) and hadronic and weak terms (1.7×10⁻¹²), with α from rubidium recoil: 0.00115965218032 vs measured 0.00115965218059 (Fan et al. 2023). Cutting the sum at two loops, or forgetting the muon and tau loops, is caught. The drawing stacks diagrams of rising loop count in 3D with their contributions on a log ruler.",
   draw=DF('feynman',["",r"""
    for(let n=1;n<=5;n++){ const x=-2.3+(n-1)*1.0, z=.4; FERM(g,cam,[x-.35,0,z-.5],[x,0,z-.1],'#7ad8ff',t); FERM(g,cam,[x,0,z-.1],[x+.35,0,z-.5],'#7ad8ff',t); PHOT(g,cam,[x,0,z-.1],[x,0,z+.45],'#3ae88a',t); for(let l=0;l<n;l++) LOOP(g,cam,[x,0,z-.38+l*.0],.12+l*.05,['#ff7aa8','#ffd06a','#c89aff','#7aff9a','#ff9a3a'][l],t+l);
      const v=Math.abs([1.16e-3,1.77e-6,1.48e-8,5.56e-11,4.6e-13][n-1]), h_=(Math.log10(v)+13)/11*1.0; slab(g,cam,x-.12,x+.12,-.05,.05,-1.3,-1.3+h_,'#3ae88a',.9); mono(g,n+' loop'+(n>1?'s':''),cam([x-.25,0,-1.45]),B,11); }
    mono(g,'sum: 0.00115965218032 · measured 0.00115965218059 · 0.2 ppb',cam([-2.3,0,1.35]),A,15);
    """+TL('a_e to five loops: within 0.2 parts per billion','diagrams with one to five loops (coloured) and their shrinking contributions on a log ruler (green bars)')+r"""
    return 'five Feynman diagrams of a photon touching an electron line with one to five coloured loops, above green bars shrinking on a log scale'; """]))

sp(n='08', slot=8, when=2023, who='out 1 · α two ways', mode='feynman', slug='alpha-two-ways', name='Two Roads to the Same Number', check='R.checkInvert()', zoom=1.35, blurb=B_,
   eli5="Here's a clever trick. Instead of using α to predict the electron's magnet, use the measured magnet to work out α! Then measure α a completely different way, by watching atoms recoil when they absorb light. If the theory is right, both roads should lead to the same number. They do: the two values match to a few tenths of a part in a billion. Two totally different experiments, one theory, one number. The page walks both roads to the same spot.",
   grown="Inverting a_e(α) by bisection: 1/α = 137.035999174, against 137.035999206 from rubidium atom recoil (Morel et al. 2020): agreement at 0.2 ppb (the caesium recoil value, 137.035999046, sits about 1 ppb away the other way, an unresolved tension). Feeding the first-loop value instead of the measured a_e is caught. The drawing runs two paths, one through the electron's magnet and one through a recoiling atom, to the same point.",
   draw=DF('feynman',["",r"""
    const P=[],Q=[]; for(let s=0;s<=1;s+=.01){ P.push(cam([-2.2+s*2.2,0,1.0-s*1.0+.3*Math.sin(s*Math.PI)])); Q.push(cam([-2.2+s*2.2,0,-1.0+s*1.0-.3*Math.sin(s*Math.PI)])); } line(g,P,'#7ad8ff',3); line(g,Q,'#ffd06a',3);
    const u=(t*.3)%1; BALL(g,cam([-2.2+u*2.2,0,1-u+.3*Math.sin(u*Math.PI)]),7,'#7ad8ff'); BALL(g,cam([-2.2+u*2.2,0,-1+u-.3*Math.sin(u*Math.PI)]),7,'#ffd06a'); g.shadowColor='#3ae88a'; g.shadowBlur=24; BALL(g,cam([0,0,0]),12,'#3ae88a'); g.shadowBlur=0;
    mono(g,'from the electron’s magnet: 137.035999174',cam([-2.3,0,1.35]),'#7ad8ff',13); mono(g,'from rubidium recoil: 137.035999206',cam([-2.3,0,-1.35]),'#ffd06a',13); mono(g,'0.2 ppb apart',cam([.3,0,.15]),A,15);
    """+TL('1/α from a_e: 137.035999174 · from atom recoil: 137.035999206','two unrelated measurements meet at one number')+r"""
    return 'a blue path and a gold path from two different starting points meeting at a glowing green point'; """]))

sp(n='09', slot=9, when=1951, who='out 2 · the 21 cm line', mode='feynman', slug='hydrogen-21cm', name='The Line That Maps the Galaxy', check='R.checkHyperfine()', zoom=1.35, blurb=B_,
   eli5="In a hydrogen atom, both the electron and the proton are tiny magnets. They can point the same way or opposite ways, and flipping between the two gives off a very faint radio wave, 21 centimetres long. It's so faint that one atom flips only about once in ten million years, but there's so much hydrogen in space that radio telescopes see it everywhere, and use it to map our whole galaxy. To get its exact frequency right, you need QED's tiny correction to the electron's magnet. The page shows the two magnets flipping.",
   grown="Fermi (1930): ν = (16/3)(μ_p/μ_N)(m_e/m_p)α²cR∞ with μ_p/μ_N = g_p/2 = 2.793: 1.4212 GHz; × (1 + a_e) and the reduced-mass factor (1 + m_e/m_p)⁻³: 1.4205 GHz, vs measured 1.420405751768 GHz (0.0056%; the rest is recoil and higher QED). Detected from the Milky Way by Ewen and Purcell (1951). A bare Dirac proton (g = 2) gives 0.509 GHz and is caught. The drawing flips the electron's arrow against the proton's and sends out a 21 cm radio wave.",
   draw=DF('feynman',["",r"""
    BALL(g,cam([0,0,0]),14,'#ff7a3a'); ARROW(g,cam,[0,0,-.15],[0,0,.5],'#ffd06a',4); const up=Math.sin(t*.5)>0, a=t*2; const e=[.9*Math.cos(a),.9*Math.sin(a),0]; BALL(g,cam(e),8,'#7ad8ff'); ARROW(g,cam,[e[0],e[1],e[2]-(up?.15:-.15)],[0,0,up?.4:-.4],'#7ad8ff',3);
    if(!up){ const P=[]; for(let x=0;x<=1.4;x+=.01) P.push(cam([1.0+x,0,.2*Math.sin(x*8-t*4)])); line(g,P,'#3ae88a',2.5); }
    mono(g,'Fermi 1.4212 GHz → with a_e 1.4205 GHz · measured 1.4204 GHz',cam([-2.3,0,1.35]),A,13);
    """+TL('hyperfine: 1.4205 GHz with QED (measured 1.420406)','the electron’s magnet flips against the proton’s, giving off a 21 cm radio wave')+r"""
    return 'an orange proton with a gold arrow and an orbiting blue electron whose arrow flips, sending a green radio wave outward'; """]))

sp(n='10', slot=10, when=1951, who='out 3 · positronium’s life', mode='feynman', slug='positronium-decay', name='How Long Matter and Antimatter Can Dance', check='R.checkPositronium()', zoom=1.35, blurb=B_,
   eli5="An electron and a positron can circle each other for a moment, like a tiny atom, before they meet and vanish into light. QED predicts exactly how long that dance lasts: about an eighth of a billionth of a second. The first, simplest calculation gets within a whisker of the measured time; adding the next, more complicated pictures closes the gap. The page shows the dance, then the flash.",
   grown="Para-positronium → 2γ: Γ = α⁵m_ec²/(2ħ) → τ = 0.1245 ns at leading order; measured 0.1252 ns; first-order radiative corrections (Harris and Brown 1957) shift it by −(5 − π²/4)α/π ≈ −0.6%. Deutsch discovered positronium in 1951 (shelf XIV, page 11 gave its binding). α⁴ for α⁵ is caught. The drawing orbits the pair, then the annihilation diagram fires two photons.",
   draw=DF('feynman',["",r"""
    const u=(t*.3)%1; if(u<.7){ const a=t*3; BALL(g,cam([.5*Math.cos(a),.5*Math.sin(a),0]),10,'#7ad8ff'); BALL(g,cam([-.5*Math.cos(a),-.5*Math.sin(a),0]),10,'#e84a3a'); } else { const k=(u-.7)/.3*1.8; PHOT(g,cam,[0,0,0],[k,0,.3*k],'#ffffff',t); PHOT(g,cam,[0,0,0],[-k,0,-.3*k],'#ffffff',t); VTX(g,cam,[0,0,0]); }
    mono(g,'τ = 0.1245 ns (leading) · 0.1252 ns (measured)',cam([-2.3,0,1.35]),A,15);
    """+TL('τ = 2ħ/(α⁵mc²) = 0.1245 ns','an electron and positron circling, then annihilating into two photons · the 0.6% gap is the next diagrams')+r"""
    return 'a blue electron and red positron circling each other, then vanishing into two white wavy photons'; """]))

sp(n='11', slot=11, when=1988, who='out 4 · α runs', mode='feynman', slug='alpha-runs', name='Electricity Gets Stronger Up Close', check='R.checkRunning()', zoom=1.35, blurb=B_,
   eli5="Empty space isn't really empty: it's fizzing with tiny pairs of particles that pop in and out. Around an electron, these pairs line up and partly hide its charge, like a crowd around a celebrity. Far away, you see the electron's charge a bit muffled. Get very close, inside the crowd, and the charge looks stronger! So the 1-in-137 number isn't fixed: at the energies of big colliders it's more like 1 in 129. The page shows the crowd thinning as you zoom in.",
   grown="Leading-log running: 1/α(Q) = 1/α(0) − (2/3π)Σ_f Q_f² ln(Q/m_f); with e, μ, τ only: 1/α(M_Z) = 132.2; adding the five lighter quarks (charges and colours) brings it to the measured 128.9 (LEP, about 1990; hadronic part from e⁺e⁻ data) (AMBER: leptons-only, leading-log). Evaluating at 10 GeV instead of the Z mass gives 133.6 and is caught. The drawing surrounds a charge with a cloud of virtual pairs that thins as the view zooms in, with 1/α falling on a gauge.",
   draw=DF('feynman',["const r=R.lcg(11); const PP=[]; for(let i=0;i<60;i++){ const a=r()*6.28, b=Math.acos(2*r()-1), d=.4+r()*1.4; PP.push([d*Math.sin(b)*Math.cos(a),d*Math.sin(b)*Math.sin(a),d*Math.cos(b),a]); }",r"""
    const z=.5+.5*Math.sin(t*.4); g.shadowColor='#7ad8ff'; g.shadowBlur=20; BALL(g,cam([0,0,0]),10+z*10,'#7ad8ff'); g.shadowBlur=0; for(const p of PP){ const s=1+z*1.2, q=[p[0]*s,p[1]*s,p[2]*s]; dot(g,cam([q[0]-.05,q[1],q[2]]),3,'#e84a3a'); dot(g,cam([q[0]+.05,q[1],q[2]]),3,'#7ad8ff'); }
    mono(g,'1/α: '+(137.04-(137.04-128.9)*z).toFixed(1),cam([-2.3,0,1.35]),A,18); mono(g,'AMBER: leptons alone give 132.2',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('1/α runs from 137.04 toward 128.9 at the Z mass','a charge wrapped in virtual pairs · zoom in past the crowd and the charge looks stronger')+r"""
    return 'a glowing blue charge surrounded by red and blue pairs that spread out as the view zooms in, with a gauge falling from 137 toward 129'; """]))

sp(n='12', slot=12, when=1951, who='out 5 · the critical field', mode='feynman', slug='schwinger-field', name='Tearing Matter Out of Nothing', check='R.checkField()', zoom=1.35, blurb=B_,
   eli5="If you made an electric field strong enough, could you rip particles out of empty space? QED says yes! The fizzing pairs in empty space normally vanish right away, but a strong enough field can pull them apart before they can meet again, making real electrons and positrons from nothing. The field needed is enormous, millions of millions of times stronger than lightning. Even the most powerful laser on Earth is about fifteen hundred times too weak. The page cranks up a field until pairs tear loose.",
   grown="E_c = m_e²c³/(eħ) = 1.323×10¹⁸ V/m (Sauter 1931, Heisenberg and Euler 1936, Schwinger 1951); the pair-creation rate ∝ exp(−πE_c/E). Above it, nonlinear QED makes the vacuum act like a medium: light can scatter off light (seen indirectly as photon–photon scattering in heavy-ion collisions, ATLAS 2017). The muon's mass gives 5.7×10²² V/m and is caught. The drawing raises field lines between plates; past the threshold, pairs appear and fly apart.",
   draw=DF('feynman',["const r=R.lcg(12);",r"""
    const E_=.5+.5*Math.sin(t*.4); slab(g,cam,-2,-1.9,-.8,.8,-1,1,'#e84a3a',.8); slab(g,cam,1.9,2,-.8,.8,-1,1,'#7ad8ff',.8); for(let i=0;i<Math.round(3+E_*10);i++){ const z=-.9+i*(1.8/(3+E_*10)); ARROW(g,cam,[-1.8,0,z],[3.5,0,0],'rgba(255,208,106,.5)',1.5); }
    if(E_>.8){ for(let i=0;i<8;i++){ const z=(r()-.5)*1.6, x=(r()-.5)*2.4, s=(E_-.8)*5; dot(g,cam([x-s*.3,0,z]),4,'#7ad8ff'); dot(g,cam([x+s*.3,0,z]),4,'#e84a3a'); } }
    mono(g,'field: '+(E_*1.323).toFixed(2)+'×10¹⁸ V/m',cam([-2.3,0,1.35]),A,16); mono(g,E_>.8?'pairs torn out of the vacuum':'below the critical field',cam([-2.3,0,-1.35]),E_>.8?'#ff7aa8':B,13);
    """+TL('E_c = m²c³/(eħ) = 1.323×10¹⁸ V/m','field lines between plates grow denser · past the critical field, electron–positron pairs appear')+r"""
    return 'gold field lines between a red and a blue plate growing denser until pairs of red and blue dots appear and drift apart'; """]))

sp(n='13', slot=13, when=1966, who='out 6 · the gamma-ray horizon', mode='feynman', slug='gamma-horizon', name='Light Too Bright to Cross the Universe', check='R.checkHorizon()', zoom=1.35, blurb=B_,
   eli5="Two beams of light can crash into each other and turn into matter, if they have enough energy together. Space is filled with very weak light left over from the Big Bang. So a super-powerful gamma ray flying across the universe will eventually crash into one of those weak bits of light and turn into an electron and a positron. Above a certain energy, the universe becomes a fog that the brightest light can't get through! The page sends gamma rays through the Big Bang glow.",
   grown="Breit–Wheeler pair production γγ → e⁺e⁻ (predicted 1934): threshold E₁E₂(1 − cos θ) ≥ 2(m_ec²)²; with a typical CMB photon (2.701kT = 0.634 meV), head-on, E ≥ (m_ec²)²/E_CMB = 412 TeV; the full blackbody spectrum and all angles give an attenuation length of about 10 kpc near 2 PeV (Gould and Schréder 1966) (AMBER: typical photon, head-on). A sky ten times warmer gives a threshold ten times lower and is caught. The drawing sends gamma rays into a haze of microwave photons; the most energetic ones vanish into pairs.",
   draw=DF('feynman',["const r=R.lcg(13); const H_=[]; for(let i=0;i<80;i++) H_.push([r()*4.8-2.4,r()*1.6-.8,r()*2-1]);",r"""
    for(const p of H_) dot(g,cam(p),2,'rgba(122,216,255,.6)'); for(let j=0;j<4;j++){ const u=((t*.25+j*.25)%1), x=-2.4+u*4.8, hi=j<2; if(hi&&u>.55){ dot(g,cam([x,0,-.6+j*.4+.1]),4,'#e84a3a'); dot(g,cam([x,0,-.6+j*.4-.1]),4,'#7ad8ff'); } else { const P=[]; for(let s=-2.4;s<=x;s+=.02) P.push(cam([s,0,-.6+j*.4+.05*Math.sin(s*(hi?40:15))])); line(g,P,hi?'#ff9a3a':'#ffd06a',2); } }
    mono(g,'above ~412 TeV: the universe is fog',cam([-2.3,0,1.35]),A,15); mono(g,'AMBER: typical photon, head-on',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('γ + γ_CMB → e⁺e⁻ above (mc²)²/E_CMB = 412 TeV','gamma rays crossing the Big Bang glow (blue haze) · the highest-energy ones (orange) turn into pairs')+r"""
    return 'four wavy rays crossing a haze of pale blue dots, the two most energetic ones ending in red and blue particle pairs'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='feynman', slug='critic-of-qed', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: eleven solid, two that use rough averages. It throws out the idea that the first, simplest calculation is enough: it would be wrong by more than a hundred times the size of the measurement's error. It throws out 'the strength of electricity is the same at every distance' (it isn't, page 11). And it throws out 'Feynman's drawings are photographs of particles' paths': they're terms in a sum, bookkeeping, not snapshots. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 11, 13; LIT the rest); claims tested by the pages' functions: accepted 'the first loop gives α/2π' and 'α is larger at higher energy' (page 11 re-run); rejected 'the series stops after the first term' (off by 1.7×10⁻⁶, computed), 'α is the same at every distance', 'diagrams are photographs of paths'. A critic with tests off passes all five and is caught. Its blurb is its own printed output, as are all the others on this shelf. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('feynman',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'diagrams are terms in a sum, not photographs',cam([.1,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 11 LIT · 2 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the centre and α two ways · weakest: the running of α and the gamma-ray horizon',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, nearly all green, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/qed_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv9=slot_svg
def slot_svg(slot, when, who): return _sv9(slot,when,who).replace('the Dirac equation','quantum electrodynamics')
