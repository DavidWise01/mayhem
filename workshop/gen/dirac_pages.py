exec(open('/home/claude/mayhem/schrodinger_pages.py',encoding='utf-8').read())
import json as _json, os as _os
S = []
_o=INK
INK = INK.replace("orbital:['#04202a','#3ac8e8']};","orbital:['#04202a','#3ac8e8'],dirac:['#0a0820','#e84a3a']};")
INK = INK.replace("} else if(mode==='orbital'){", "} else if(mode==='dirac'){ g.globalAlpha=.25; for(let i=0;i<10;i++){ g.fillStyle=i%2?'#3a8aff':'#e84a3a'; g.fillRect(0,k2.h*(i/10),k2.w,1.5); g.fillRect(k2.w*(i/10),0,1.5,k2.h); } } else if(mode==='orbital'){",1)
assert INK!=_o and "mode==='dirac'" in INK
ART = ART.replace("const P={orbital:","const P={dirac:['#e84a3a','#0a0820','#04030e'],orbital:")
ART = ART.replace("||kind==='orbital'){","||kind==='orbital'||kind==='dirac'){")
assert "dirac:['#e84a3a'" in ART and "kind==='dirac'" in ART
MAT=r"""const MAT=(g,cam,x0,z0,cells,col,sz)=>{ const n=Math.round(Math.sqrt(cells.length)), w=(sz||.18); for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const v=cells[i*n+j], x=x0+j*w, z=z0-i*w; slab(g,cam,x,x+w*.9,-.05,.05,z-w*.9,z,v>0?'#ffd06a':(v<0?'#3a8aff':'rgba(255,255,255,.12)'),v?.9:.4); if(v) mono(g,v>0?'+':'−',cam([x+w*.3,-.06,z-w*.6]),'#0a0820',12); } };
const PAIR=(g,cam,p,col1,col2,t)=>{ BALL(g,cam(p),9,col1); BALL(g,cam([-p[0],-p[1],-p[2]]),9,col2); };"""
def DD(mode, body, **kw):
    b0, b1 = body
    return D(mode, [b0, ARROW + MAT + b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1928, who='in 1 · four matrices', mode='dirac', slug='gamma-matrices', name='An Equation That Needs Four Rows', check='R.checkGamma()', zoom=1.35, blurb=B_,
   eli5="Paul Dirac wanted one equation for the electron that obeyed both quantum rules and Einstein's speed-of-light rules. To make it work, he needed four special things that, when you multiply them in pairs, behave in a very particular way: swap the order and the answer flips sign. No ordinary numbers can do that! But grids of numbers, 4 rows by 4 columns, can. The page builds the four grids and checks every pair. It means the electron needs four numbers to describe it, not one.",
   grown="γ⁰ = diag(1, 1, −1, −1); γⁱ = [[0, σⁱ], [−σⁱ, 0]] (Dirac representation). Checked: γμγν + γνγμ = 2ημν·1 for all 16 ordered pairs, with η = diag(1, −1, −1, −1); errors at the level of rounding. Paul Dirac, Proc. Roy. Soc. A, 1928. Building γ⁰ without its minus signs (so it commutes with nothing) breaks the anticommutators and is caught. The drawing lays out the four 4×4 matrices as tiles, + gold and − blue, turning.",
   draw=DD('dirac',["const GM=[[1,0,0,0,0,1,0,0,0,0,-1,0,0,0,0,-1],[0,0,0,1,0,0,1,0,0,-1,0,0,-1,0,0,0],[0,0,0,-1,0,0,1,0,0,1,0,0,-1,0,0,0],[0,0,1,0,0,0,0,-1,-1,0,0,0,0,1,0,0]];",r"""
    GM.forEach((M,k)=>{ MAT(g,cam,-2.4+k*1.25,.9,M,null,.24); mono(g,'γ'+['⁰','¹','²','³'][k],cam([-2.0+k*1.25,0,1.15]),A,16); });
    mono(g,'γμγν + γνγμ = 2ημν: checked for all 16 pairs',cam([-2.3,0,-.5]),A,15); mono(g,'(γ² shown with its i factors folded into the signs)',cam([-2.3,0,-.8]),B,11);
    """+TL('four 4×4 matrices: γμγν + γνγμ = 2ημν','gold +, blue −, blank 0 · no single numbers can anticommute; these grids can')+r"""
    return 'four square tile grids of gold, blue and blank cells, the four gamma matrices, laid out in a row'; """]))

sp(n='02', slot=2, when=1927, who='in 2 · spin out of the matrices', mode='dirac', slug='spin-from-matrices', name='Spin, Without Being Asked', check='R.checkPauli()', zoom=1.35, blurb=B_,
   eli5="Inside Dirac's big grids are three little 2-by-2 grids, the Pauli matrices. Multiply any of them by itself and you get 'one'. And they have a strange twist: x times y gives i times z. These little grids are exactly the maths of spin, the electron's built-in arrow that can only point up or down, half a step each way. The amazing part: Dirac never put spin in. It just fell out of his equation. The page shows the three little grids and the arrow they allow.",
   grown="σx = [[0,1],[1,0]], σy = [[0,−i],[i,0]], σz = [[1,0],[0,−1]]: σ² = 1 and σxσy = iσz (checked numerically); spin operators S = (ħ/2)σ have eigenvalues ±ħ/2. Pauli introduced them by hand in 1927; Dirac's 1928 equation produced them. Building σy with the wrong sign gives σxσy = −iσz and is caught. The drawing shows the three 2×2 blocks and a spin arrow that only ever lands up or down.",
   draw=DD('dirac',["",r"""
    [[0,1,1,0],[0,-1,1,0],[1,0,0,-1]].forEach((M,k)=>{ MAT(g,cam,-2.3+k*.9,.9,M,null,.3); mono(g,'σ'+['x','y','z'][k],cam([-2.1+k*.9,0,1.15]),A,15); });
    const up=Math.sin(t*.9)>0; ARROW(g,cam,[1.4,0,-.2],[0,0,up?.8:-.8],up?'#ffd06a':'#3a8aff',5); BALL(g,cam([1.4,0,-.2]),10,'#e84a3a'); mono(g,up?'+½ħ':'−½ħ',cam([1.7,0,up?.5:-.9]),A,18);
    """+TL('σ² = 1, σxσy = iσz: spin ½ falls out','the three Pauli blocks (σy’s ±i shown as ±) · the spin arrow lands only up or down')+r"""
    return 'three small tile grids for the Pauli matrices beside a red electron whose arrow flips between up and down'; """]))

sp(n='03', slot=3, when=1948, who='in 3 · g = 2', mode='dirac', slug='g-equals-two', name='Twice as Magnetic, and a Hair More', check='R.checkG()', zoom=1.35, blurb=B_,
   eli5="An electron acts like a tiny magnet. If it were just a little spinning ball of charge, you could work out how strong a magnet it should be. Dirac's equation says it's exactly twice that strong: the number 2. Later, scientists found it's a teeny bit more than 2, about 2.0023, because empty space fizzes around the electron. Measuring that tiny extra bit is one of the most precise things humans have ever done. The page shows the magnet strength on a dial: 2, plus a sliver.",
   grown="Dirac: g = 2. Quantum electrodynamics: g = 2(1 + a), a = α/2π + … = 0.00116141 at first order (Julian Schwinger, 1948), measured a = 0.00115965218059 (Harvard, 2023); the full theory agrees to about one part in 10¹². Doubling the term (α/π) gives 0.0023 and is caught. The drawing sets a dial with the classical value 1, Dirac's 2, and a magnified sliver for the excess.",
   draw=DD('dirac',["",r"""
    const P=[]; for(let a=0;a<=Math.PI;a+=.03) P.push(cam([1.4*Math.cos(Math.PI-a),0,1.4*Math.sin(a)-.6])); line(g,P,'#c8c8d8',3); [[1,'1 (spinning ball)'],[2,'2 (Dirac)']].forEach(([v,l])=>{ const a=Math.PI-v/2.2*Math.PI; mono(g,l,cam([1.55*Math.cos(a)-.3,0,1.55*Math.sin(a)-.6]),A,13); });
    const v=2+0.00232*(.5+.5*Math.sin(t)), a=Math.PI-v/2.2*Math.PI; ARROW(g,cam,[0,0,-.6],[1.2*Math.cos(a),0,1.2*Math.sin(a)],'#e84a3a',4);
    mono(g,'magnified: g = 2.00232',cam([-2.3,0,-1.2]),'#ffd06a',15);
    """+TL('Dirac: g = 2 · QED adds a = α/2π + … ≈ 0.00116','a dial of magnetic strength: 1 for a spinning ball, 2 for Dirac, and the sliver beyond')+r"""
    return 'a semicircular dial marked 1 and 2 with a red needle resting just past 2'; """]))

sp(n='04', slot=4, when=1947, who='in 4 · fine structure', mode='dirac', slug='fine-structure-split', name='Hydrogen’s Line Splits in Two', check='R.checkFine()', zoom=1.35, blurb=B_,
   eli5="Look really closely at hydrogen's light and some lines that seemed single turn out to be two lines, very close together. Why? Because the electron's spin can line up with its motion around the atom, or against it, and those two ways have slightly different energies. Dirac's equation predicts the gap, and it comes out almost exactly right. The tiny leftover difference led to a whole new chapter of physics. The page shows one level splitting into two.",
   grown="Dirac energies E_nj = mc²[1 − α²/(2n²) − α⁴/(2n⁴)(n/(j+½) − ¾) + …]: for n = 2, E(2p₃/₂) − E(2p₁/₂) = α⁴mc²/32 = 45.28 µeV = 10.95 GHz; measured 10.969 GHz. Dirac's equation makes 2s₁/₂ and 2p₁/₂ exactly equal; Lamb and Retherford (1947) found them about 1.06 GHz apart, the Lamb shift. Using α² for α⁴ is caught. The drawing splits the n = 2 level into two lines with the gap labelled.",
   draw=DD('dirac',["",r"""
    const s=.5+.5*Math.sin(t*.6); line(g,[cam([-2,0,.2]),cam([-.6,0,.2])],'#c8c8d8',3); mono(g,'n = 2 (no spin)',cam([-2,0,.45]),B,12);
    line(g,[cam([-.6,0,.2]),cam([.2,0,.2+.5*s])],'#ffd06a',1.5,.6); line(g,[cam([-.6,0,.2]),cam([.2,0,.2-.2*s])],'#3a8aff',1.5,.6); line(g,[cam([.2,0,.2+.5*s]),cam([1.6,0,.2+.5*s])],'#ffd06a',3); line(g,[cam([.2,0,.2-.2*s]),cam([1.6,0,.2-.2*s])],'#3a8aff',3);
    mono(g,'2p₃/₂',cam([1.7,0,.2+.5*s]),A,13); mono(g,'2p₁/₂ (= 2s₁/₂ in Dirac)',cam([1.7,0,.2-.2*s]),A,13); mono(g,'gap 10.95 GHz (measured 10.969)',cam([-2.3,0,-1.0]),'#ffd06a',15);
    """+TL('2p₃/₂ − 2p₁/₂ = α⁴mc²/32 = 10.95 GHz','one level opens into two as spin is switched on · the small leftover is the Lamb shift')+r"""
    return 'a single grey energy line splitting into a gold upper line and a blue lower line, with the gap labelled'; """]))

sp(n='05', slot=5, when=1930, who='in 5 · the trembling', mode='dirac', slug='zitterbewegung', name='The Trembling of a Free Electron', check='R.checkTremble()', zoom=1.35, blurb=B_,
   eli5="Dirac's equation has a strange side effect. A free electron, flying along by itself, seems to shiver back and forth incredibly fast, over a tiny distance, because the equation mixes its normal self with its antimatter twin. Schrödinger gave it a German name meaning 'trembling motion'. Nobody has ever seen a real electron do it; it may just be a quirk of the maths. But scientists have copied it in lab models. The page draws an electron gliding along with a tiny shiver.",
   grown="ω = 2mc²/ħ = 1.553×10²¹ rad/s, amplitude ~ ħ/(2mc) = 193 fm (half the reduced Compton wavelength): Schrödinger, 1930. It arises from interference of positive- and negative-energy components and averages out for physical wave packets (AMBER). Simulated with a trapped ion (Gerritsma et al., 2010). The proton's mass shifts it by its mass ratio and is caught. The drawing glides an electron along a path with a magnified shiver.",
   draw=DD('dirac',["",r"""
    const P=[]; for(let x=-2.4;x<=2.4;x+=.01) P.push(cam([x,0,.25*Math.sin(x*40-t*8)*Math.exp(-x*x/3)])); line(g,P,'#e84a3a',1.5); const xx=-2.4+((t*.5)%1)*4.8; BALL(g,cam([xx,0,.25*Math.sin(xx*40-t*8)*Math.exp(-xx*xx/3)]),8,'#ffd06a');
    mono(g,'2mc²/ħ = 1.55×10²¹ rad/s · ħ/2mc = 193 fm',cam([-2.3,0,1.2]),A,14); mono(g,'AMBER: a feature of the maths, never seen directly',cam([-2.3,0,-1.2]),'#ffb03a',13);
    """+TL('Zitterbewegung: 2mc²/ħ = 1.55×10²¹ rad/s','an electron gliding with a (hugely magnified) shiver from mixing with its negative-energy half')+r"""
    return 'a gold electron gliding along a red path that shivers rapidly up and down'; """]))

sp(n='06', slot=6, when=1933, who='in 6 · making pairs', mode='dirac', slug='pair-threshold', name='Light Turning Into Matter', check='R.checkPair()', zoom=1.35, blurb=B_,
   eli5="Dirac's equation had answers with negative energy, which seemed crazy. His explanation: they mean antimatter, a mirror-image twin for every particle. And if that's true, a powerful enough burst of light could turn itself into an electron and its antimatter twin, the positron! You need enough energy to pay for both their weights, about 1 MeV. That really happens, all the time, near atoms hit by strong gamma rays. The page shows light splitting into a pair.",
   grown="Threshold 2m_ec² = 1.0220 MeV (pair production needs a nucleus or field to balance momentum; at a heavy nucleus the threshold is essentially this). First observed with cosmic and thorium gamma rays by Blackett and Occhialini (1933), Anderson, Joliot-Curie. One mass only (0.511 MeV) is caught. The drawing sends a gamma ray past a nucleus, where it splits into an electron and a positron curling apart.",
   draw=DD('dirac',["",r"""
    const u=(t*.35)%1; BALL(g,cam([0,0,0]),12,'#9a9aaa'); if(u<.45){ const P=[]; for(let x=-2.4;x<=-2.4+u/.45*2.2;x+=.01) P.push(cam([x,0,.4+.08*Math.sin(x*30)])); line(g,P,'#ffffff',2.5); } else { const k=(u-.45)/.55; const P=[],Q=[]; for(let s=0;s<=k*2.2;s+=.02){ P.push(cam([-.2+s,0,.4+.5*s*s*.4])); Q.push(cam([-.2+s,0,.4-.5*s*s*.4])); } line(g,P,'#e84a3a',3); line(g,Q,'#3a8aff',3); mono(g,'e⁺',cam([-.2+k*2.2,0,.6+k*k]),'#e84a3a',15); mono(g,'e⁻',cam([-.2+k*2.2,0,.1-k*k*.8]),'#3a8aff',15); }
    mono(g,'needs 2mc² = 1.022 MeV',cam([-2.3,0,1.2]),A,15);
    """+TL('pair production threshold 2mc² = 1.022 MeV','a gamma ray near a nucleus becomes an electron (blue) and a positron (red) curling apart')+r"""
    return 'a white gamma ray passing a grey nucleus and splitting into a red and a blue track curling in opposite directions'; """]))

sp(n='07', slot=7, when=1928, who='CENTRE · H² = E²·1', mode='dirac', slug='two-spins-two-signs', name='The Centre: Spin and Antimatter Are One Fact', check='R.checkCentre()', zoom=1.3, blurb=B_,
   eli5="This is the middle, and it ties the whole shelf together. Dirac's equation for an electron is a 4-by-4 grid of numbers. Square it and you get Einstein's energy rule on every row. Add up its diagonal and you get zero. That forces its four allowed energies to be: plus, plus, minus, minus. The two pluses are spin up and spin down. The two minuses are their antimatter twins! So spin and antimatter aren't two separate discoveries: they're the same four rows. The page builds the grid and shows the four energies, two up and two down.",
   grown="H = cα·p + βmc², α = γ⁰γ, β = γ⁰: for 5 random momenta, H² − (p²c² + m²c⁴)·1 vanishes to rounding and tr H = 0, so the spectrum is {+E, +E, −E, −E}, E = √(p²c² + m²c⁴). The double degeneracy is spin; the sign pair is particle and antiparticle. This is also why Pauli's full-turn sign (shelf XII) and positronium (shelf XIV) live in the same equation. Breaking β's sign ruins H² and is caught. The drawing shows the 4×4 H as tiles beside its four energy levels on two cones, E = ±√(p² + m²).",
   draw=DD('dirac',["",r"""
    const H=[1,0,0,1,0,1,1,0,0,1,-1,0,1,0,0,-1]; MAT(g,cam,-2.4,.9,H,null,.3); mono(g,'H (one momentum)',cam([-2.4,0,1.15]),B,12);
    for(const sg of [1,-1]){ for(let a=0;a<6.3;a+=.8){ const P=[]; for(let p=0;p<=1.2;p+=.05) P.push(cam([.9+p*Math.cos(a+t*.2),p*Math.sin(a+t*.2),sg*Math.sqrt(p*p+.16)])); line(g,P,sg>0?'#ffd06a':'#3a8aff',1.5,.7); } }
    const p=.6+.3*Math.sin(t*.7), E=Math.sqrt(p*p+.16); for(const [sg,dy] of [[1,-.06],[1,.06],[-1,-.06],[-1,.06]]) BALL(g,cam([.9+p,dy,sg*E]),7,sg>0?'#ffd06a':'#3a8aff');
    mono(g,'+E, +E (spin up, spin down)',cam([1.2,0,1.3]),'#ffd06a',13); mono(g,'−E, −E (their antimatter twins)',cam([1.2,0,-1.3]),'#3a8aff',13);
    """+TL('H² = (p²c² + m²c⁴)·1, tr H = 0 → +E, +E, −E, −E','the 4×4 Hamiltonian and its energy cones · two spins × two signs')+r"""
    return 'a four-by-four tile grid beside two glowing cones of energy, gold above and blue below, each with a pair of balls riding on it'; """]))

sp(n='08', slot=8, when=1932, who='out 1 · the first positron', mode='dirac', slug='anderson-track', name='The First Antimatter Ever Seen', check='R.checkAnderson()', zoom=1.35, blurb=B_,
   eli5="In 1932, a young scientist named Carl Anderson was photographing the tracks that cosmic rays leave in a misty chamber with a magnet around it. Charged particles curve in a magnet, and which way they curve tells you their charge. He saw a track as light as an electron but curving the wrong way. It was the positron, the antimatter electron Dirac's equation had predicted! The page draws an electron and a positron curling opposite ways in the magnet.",
   grown="Radius r = p/(eB): 63 MeV/c in 1.5 T → 14.0 cm. Anderson's chamber had a lead plate so he could tell which way the particle went (it loses momentum crossing it); the curvature and range fixed a positive charge with the electron's mass (Physical Review, 1933; Nobel 1936). Momentum read in GeV gives 140 m and is caught. The drawing curls an electron and a positron in opposite directions through a field, crossing a lead plate.",
   draw=DD('dirac',["",r"""
    slab(g,cam,-.05,.05,-1,1,-1.2,1.2,'#7a7a8a',.6); const k=((t*.4)%1); for(const [sg,col] of [[1,'#e84a3a'],[-1,'#3a8aff']]){ const P=[]; for(let s=0;s<=k*3;s+=.02){ const R_=s<1.5?1.4:1.0, a=s/R_; P.push(cam([-2+R_*Math.sin(a)*1.0,0,sg*R_*(1-Math.cos(a))*.6])); } line(g,P,col,3); }
    mono(g,'positron (red) curls one way · electron (blue) the other',cam([-2.3,0,1.3]),A,13); mono(g,'63 MeV/c, 1.5 T: radius 14.0 cm',cam([-2.3,0,-1.3]),'#ffd06a',14);
    """+TL('r = p/(eB) = 14.0 cm · Anderson, 1932','two tracks curling in opposite directions in a magnetic field, crossing a lead plate')+r"""
    return 'a red track and a blue track curling in opposite directions through a magnetic field, crossing a grey plate'; """]))

sp(n='09', slot=9, when=1975, who='out 2 · 511 keV', mode='dirac', slug='annihilation-light', name='Matter Meets Antimatter', check='R.checkAnnihilate()', zoom=1.35, blurb=B_,
   eli5="When an electron meets its antimatter twin, they both vanish completely and turn into pure light: two flashes of gamma rays shooting off in opposite directions, each carrying exactly the energy of one electron's weight. Hospitals use this! In a PET scan, a patient gets a tiny bit of a substance that gives off positrons, and a ring of detectors catches the pairs of flashes to make a picture of what's happening inside the body. The page shows the pair vanishing into two flashes.",
   grown="e⁺e⁻ → 2γ at rest: each photon carries m_ec² = 511.00 keV, back to back. Para-positronium decays in 0.125 ns; ortho-positronium (to 3γ) in 142 ns. PET (positron emission tomography, developed in the 1970s) uses ¹⁸F, which emits positrons, and detects coincident 511 keV pairs. The proton's mass gives 938,272 keV and is caught. The drawing brings an electron and positron together; two gamma rays leave in opposite directions into a ring of detectors.",
   draw=DD('dirac',["",r"""
    for(let a=0;a<6.3;a+=.25) slab(g,cam,1.7*Math.cos(a)-.06,1.7*Math.cos(a)+.06,1.7*Math.sin(a)-.06,1.7*Math.sin(a)+.06,-.1,.1,'#9a9aaa',.8); const u=(t*.4)%1, d=u<.5?(1-2*u)*1.2:0;
    if(u<.5){ BALL(g,cam([-d-.1,0,0]),9,'#3a8aff'); BALL(g,cam([d+.1,0,0]),9,'#e84a3a'); } else { const L=(u-.5)*2*1.6, a=1.1; ARROW(g,cam,[0,0,0],[L*Math.cos(a),L*Math.sin(a),0],'#ffffff',3); ARROW(g,cam,[0,0,0],[-L*Math.cos(a),-L*Math.sin(a),0],'#ffffff',3); }
    mono(g,'two gamma rays, 511 keV each, back to back',cam([-2.3,0,1.3]),A,14);
    """+TL('e⁺ + e⁻ → 2γ, 511 keV each · the light of a PET scan','an electron and a positron meet and leave as two gamma rays striking a ring of detectors')+r"""
    return 'a blue electron and a red positron meeting at the centre of a ring of detectors and vanishing into two white rays flying apart'; """]))

sp(n='10', slot=10, when=2018, who='out 3 · antihydrogen', mode='dirac', slug='antihydrogen-line', name='Anti-Atoms Glow the Same', check='R.checkAntiH()', zoom=1.35, blurb=B_,
   eli5="If antimatter is a perfect mirror of matter, then an anti-hydrogen atom, made of an antiproton and a positron, should glow with exactly the same colours as normal hydrogen. Scientists at CERN made anti-hydrogen atoms, trapped them in magnets, and shone lasers at them. The colour matched normal hydrogen's to an incredible precision. So far, the mirror is perfect! The page shows hydrogen and anti-hydrogen glowing at the same line.",
   grown="1S–2S: ν = ¾R_Hc = 2.4660 PHz from the Rydberg constant with the reduced mass (measured in hydrogen 2,466,061,413,187 kHz). ALPHA (CERN) measured it in trapped antihydrogen (Nature, 2018), agreeing to 2 parts in 10¹². CPT symmetry, built into the Dirac and later field equations, requires equality. Using the 1S–3S line is caught. The drawing sets a hydrogen atom and an antihydrogen atom side by side, both pumped by the same laser colour.",
   draw=DD('dirac',["",r"""
    for(const [x,nuc,lep] of [[-1.2,'#ff7a3a','#3a8aff'],[1.2,'#3a8aff','#e84a3a']]){ BALL(g,cam([x,0,0]),10,nuc); const a=t*2+(x>0?1:0); dot(g,cam([x+.5*Math.cos(a),.5*Math.sin(a),.15*Math.sin(a*2)]),6,lep); const P=[]; for(let a2=0;a2<=6.3;a2+=.1) P.push(cam([x+.5*Math.cos(a2),.5*Math.sin(a2),.15*Math.sin(a2*2)])); line(g,P,'rgba(255,255,255,.25)',1); }
    const P=[]; for(let x=-2.4;x<=2.4;x+=.01) P.push(cam([x,0,1.0+.06*Math.sin(x*25-t*6)])); line(g,P,'#c89aff',2);
    mono(g,'hydrogen',cam([-1.6,0,-.8]),A,14); mono(g,'antihydrogen',cam([.7,0,-.8]),A,14); mono(g,'same laser, same line: 2.4660 PHz',cam([-2.3,0,1.35]),'#c89aff',14);
    """+TL('1S–2S: ¾R_Hc = 2.4660 PHz in both','hydrogen and antihydrogen under the same violet laser · equal to 2 parts in a trillion (ALPHA, 2018)')+r"""
    return 'a hydrogen atom and an antihydrogen atom side by side under the same violet wave of laser light'; """]))

sp(n='11', slot=11, when=1931, who='out 4 · the monopole', mode='dirac', slug='dirac-monopole', name='The Magnet With Only One End', check='R.checkMonopole()', zoom=1.35, blurb=B_,
   eli5="Every magnet we know has a north and a south. Dirac wondered: what if somewhere in the universe there were a magnet with only a north? He showed that if even one existed, it would explain a big mystery: why every electric charge comes in exact whole-number steps. It would have to be a very strong magnet, about 68 times stronger than an electron's charge in the matching units. Scientists have hunted for one for nearly a hundred years and never found one. The page imagines a one-ended magnet.",
   grown="Dirac quantisation: eg = nħc/2 (Gaussian units) → g_min = e/(2α) = 68.5 e. Proc. Roy. Soc. A, 1931. Searches in cosmic rays, colliders (MoEDAL at the LHC) and old rocks have found none (AMBER). Calling n = 2 the smallest gives 137 and is caught. The drawing sets a ball with field lines only leaving, beside an ordinary bar magnet's closed loops (shelf XI showed why ordinary magnets close).",
   draw=DD('dirac',["",r"""
    BALL(g,cam([-1.2,0,0]),14,'#e84a3a'); for(let i=0;i<22;i++){ const a=i*2.399, b=Math.acos(1-2*((i+.5)/22)), d=[Math.sin(b)*Math.cos(a),Math.sin(b)*Math.sin(a),Math.cos(b)], L=.4+((t*.4+i*.05)%1)*.8; ARROW(g,cam,[-1.2+d[0]*.25,d[1]*.25,d[2]*.25],[d[0]*L,d[1]*L,d[2]*L],'rgba(232,74,58,.7)',1.5); }
    for(let j=1;j<=3;j++) for(const sd of [1,-1]){ const P=[]; for(let th=.05;th<3.1;th+=.05){ const r=.35*j*Math.sin(th)**2; P.push(cam([1.3+sd*r*Math.sin(th),0,r*Math.cos(th)])); } line(g,P,'#3a8aff',1.5); }
    mono(g,'one-ended: g = e/2α = 68.5 e',cam([-2.3,0,1.3]),A,14); mono(g,'AMBER: never found',cam([-2.3,0,-1.3]),'#ffb03a',13);
    """+TL('Dirac monopole: g = e/2α = 68.5 e','a single pole with field lines only leaving, beside an ordinary magnet’s closed loops · AMBER')+r"""
    return 'a red ball with arrows streaming outward in every direction, beside the closed blue loops of an ordinary magnet'; """]))

sp(n='12', slot=12, when=1967, who='out 5 · the missing antimatter', mode='dirac', slug='missing-antimatter', name='Where Did All the Antimatter Go', check='R.checkAsym()', zoom=1.35, blurb=B_,
   eli5="Dirac's equation treats matter and antimatter exactly the same. So the Big Bang should have made equal amounts of each, and they should have wiped each other out, leaving only light. But here we are, made of matter! It seems that for roughly every billion matter-antimatter pairs, there was one extra bit of matter left over, and everything we see is made of those leftovers. Nobody knows why yet. The page shows a sea of pairs annihilating and one survivor left behind.",
   grown="Baryon-to-photon ratio η = 6.1×10⁻¹⁰ (from the cosmic microwave background and light-element abundances): one baryon per 1.64 billion photons, i.e. a matter excess of order one part in a billion before annihilation. Sakharov (1967) listed what is needed: baryon-number violation, C and CP violation, departure from equilibrium; known CP violation is far too small (AMBER: open). An η ten times larger is caught. The drawing annihilates a crowd of red–blue pairs into flashes, leaving a single gold particle.",
   draw=DD('dirac',["const r=R.lcg(12); const PR=[]; for(let i=0;i<40;i++) PR.push([r()*4-2,r()*1.6-.8,r()*2-1]);",r"""
    const u=(t*.2)%1; PR.forEach((p,i)=>{ const gone=u>i/40*.9; if(!gone){ dot(g,cam([p[0]-.06,p[1],p[2]]),4,'#e84a3a'); dot(g,cam([p[0]+.06,p[1],p[2]]),4,'#3a8aff'); } else if(u-i/40*.9<.05){ g.shadowColor='#ffffff'; g.shadowBlur=20; dot(g,cam(p),6,'#ffffff'); g.shadowBlur=0; } }); if(u>.9){ g.shadowColor='#ffd06a'; g.shadowBlur=24; BALL(g,cam([0,0,0]),8,'#ffd06a'); g.shadowBlur=0; }
    mono(g,'η = 6.1×10⁻¹⁰: one proton per 1.64 billion photons',cam([-2.3,0,1.3]),A,14); mono(g,'AMBER: why, nobody knows',cam([-2.3,0,-1.3]),'#ffb03a',13);
    """+TL('η = 6.1×10⁻¹⁰: one extra in about a billion','pairs of matter and antimatter annihilate in flashes · one gold survivor remains · AMBER: unexplained')+r"""
    return 'a crowd of red and blue pairs vanishing in white flashes until a single gold particle is left'; """]))

sp(n='13', slot=13, when=2005, who='out 6 · graphene', mode='dirac', slug='graphene-dirac', name='Dirac Electrons in a Pencil Line', check='R.checkGraphene()', zoom=1.35, blurb=B_,
   eli5="Graphene is a sheet of carbon just one atom thick, like a single layer of pencil lead. Inside it, electrons behave as if they have no weight at all, and they follow Dirac's equation! But instead of moving at the speed of light, they move 300 times slower. That turns a tiny piece of carbon into a tabletop lab for testing Dirac's ideas. The page shows the honeycomb sheet and the cone-shaped energy of its electrons.",
   grown="Near the K points of graphene's honeycomb lattice the low-energy electrons obey a massless 2D Dirac equation, E = ±ħv_F|k|, v_F = 1.0×10⁶ m/s = c/300 (Novoselov, Geim et al., and Zhang, Kim et al., 2005; Nobel 2010). Klein tunnelling (perfect transmission at normal incidence) was observed in graphene junctions (2009). v_F = 10⁵ m/s gives c/3000 and is caught. The drawing sets the honeycomb lattice with its double cone of energies touching at a point.",
   draw=DD('dirac',["",r"""
    for(let i=-4;i<=4;i++) for(let j=-3;j<=3;j++){ const x=-1.4+(i+(j%2)*.5)*.3, y=j*.26; for(let k=0;k<6;k++){ const a=k*1.047+.524, b=a+1.047; line(g,[cam([x+.15*Math.cos(a),y+.15*Math.sin(a),-.9]),cam([x+.15*Math.cos(b),y+.15*Math.sin(b),-.9])],'#9a9aaa',1,.7); } }
    for(const sg of [1,-1]) for(let a=0;a<6.3;a+=.4){ const P=[]; for(let p=0;p<=.9;p+=.05) P.push(cam([1.3+p*Math.cos(a+t*.3),p*Math.sin(a+t*.3),.3+sg*p])); line(g,P,sg>0?'#ffd06a':'#3a8aff',1.5,.8); }
    mono(g,'massless Dirac cones · v_F = c/300',cam([.6,0,1.35]),A,14);
    """+TL('graphene: E = ±ħv_F|k|, v_F = 1.0×10⁶ m/s = c/300','a honeycomb of carbon and the double cone where its electrons act as massless Dirac particles')+r"""
    return 'a grey honeycomb lattice below a gold cone and a blue cone touching tip to tip'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='dirac', slug='critic-of-dirac', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3,
   blurb="The critic re-proves all 13 and stamps them: 10 LIT, 3 AMBER, 0 DEAD. Strongest: the centre (the 4×4 Hamiltonian squared, computed). Weakest: the trembling, the monopole and the missing antimatter. Of five claims it accepts 2 and rejects 3. Then a blind colony, and the ledger.",
   eli5="The grumpy judge checks all thirteen: ten solid, three that are predictions or puzzles nobody has settled. It throws out the idea that an electron is a tiny spinning ball: to spin hard enough, its surface would have to go faster than light, way faster! It also throws out 'antimatter falls upward' (an experiment in 2023 dropped antimatter, and it fell down) and 'Dirac's equation explains why the universe is made of matter' (it doesn't). Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 5, 11, 12; LIT the rest); claims tested by the pages' functions: accepted 'g = 2 in the Dirac equation' and 'every energy has a negative twin' (page 7 re-run); rejected 'the electron is a tiny spinning ball' (a ball of the classical electron radius carrying ħ/2 needs a surface speed 171 times light speed, computed), 'antimatter falls upward' (ALPHA-g, Nature 2023), 'Dirac explains the matter surplus'. A critic with tests off passes all five and is caught. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('dirac',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'a spinning-ball electron would need 171 × light speed',cam([.0,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 10 LIT · 3 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the centre · weakest: the trembling, the monopole, the missing antimatter',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, mostly green, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

# v0+81: blurbs come from the checks' own printed text (written by numguard.js); a page whose blurb was not supplied keeps its own
_bp='/home/claude/mayhem/dirac_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv8=slot_svg
def slot_svg(slot, when, who): return _sv8(slot,when,who).replace('the Schrödinger equation','the Dirac equation')
