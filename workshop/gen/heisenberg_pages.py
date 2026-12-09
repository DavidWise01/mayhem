exec(open('/home/claude/mayhem/pauli_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("fermisea:['#2a0418','#e84a8a']};","fermisea:['#2a0418','#e84a8a'],smear:['#1e1a04','#d8b81a']};")
INK = INK.replace("} else if(mode==='fermisea'){", "} else if(mode==='smear'){ g.globalAlpha=.22; for(let i=0;i<220;i++){ const x=(i*97.13)%k2.w, y=(i*53.71)%k2.h; g.fillStyle=i%3?'#ffd06a':'#7ad8ff'; g.beginPath(); g.ellipse(x,y,6+(i%5)*3,2,i,0,7); g.fill(); } } else if(mode==='fermisea'){",1)
assert INK!=_o and "mode==='smear'" in INK
ART = ART.replace("const P={fermisea:","const P={smear:['#d8b81a','#1e1a04','#0e0c02'],fermisea:")
ART = ART.replace("||kind==='fermisea'){","||kind==='fermisea'||kind==='smear'){")
assert "smear:['#d8b81a'" in ART and "kind==='smear'" in ART
PACK=r"""const PACK=(g,cam,x0,z0,w,amp,col,t,k)=>{ const P=[]; for(let x=-2.4;x<=2.4;x+=.02){ const e=Math.exp(-(x-x0)*(x-x0)/(2*w*w)); P.push(cam([x,0,z0+amp*e*Math.cos((k||8)*(x-x0)-t*4)])); } line(g,P,col||'#ffd06a',3); const Q=[]; for(let x=-2.4;x<=2.4;x+=.04){ const e=Math.exp(-(x-x0)*(x-x0)/(2*w*w)); Q.push(cam([x,0,z0+amp*e])); } line(g,Q,'rgba(255,255,255,.35)',1); };"""
def DH2(mode, body, **kw):
    b0, b1 = body
    return D(mode, [b0, ARROW + PACK + b1], **kw)

sp(n='01', slot=1, when=1927, who='in 1 · the floor', mode='smear', slug='the-half-floor', name='Nothing Gets Below Half', check='R.checkBound()', zoom=1.35,
   blurb="Measure how spread a wave is in place (Δx) and in momentum (Δp, from how steeply it changes): computed on a grid, a Gaussian gives Δx·Δp = 0.5000 ħ, the floor ħ/2; a wave in a box gives 0.567 ħ, a Lorentzian more; nothing goes below ½ (Heisenberg 1927; Kennard 1927).",
   eli5="Every tiny thing, like an electron, is a bit like a wave. A wave can be squished into a small space, but then it has to wiggle very fast, which means its speed is blurry. Or it can have a very clear speed, but then it spreads out over a big space. You can't have both perfectly sharp! The page measures lots of wave shapes, multiplies 'how spread in space' by 'how spread in speed', and the answer never gets below one half. The smoothest bell-shaped wave sits exactly on the floor.",
   grown="Δx·Δp ≥ ħ/2 (Heisenberg 1927, sharp form Kennard 1927). Here computed by quadrature for real wavefunctions: Δx from ∫x²ψ², Δp from ħ²∫ψ'²: Gaussian 0.5000, box ground state 0.567 (exact 0.5679), tent 0.547, Lorentzian 0.707. A planted fault declares the tent the minimum and is caught. The drawing squeezes a gold wave packet narrower while its momentum spread (the cyan bar) widens, their product readout pinned at 0.5.",
   draw=DH2('smear',["",r"""
    const w=.2+.5*(.5+.5*Math.sin(t*.7)); PACK(g,cam,0,.3,w,.8,'#ffd06a',t,4/w); slab(g,cam,-w,w,-.05,.05,-.9,-.8,'#ffd06a',.9); slab(g,cam,-.25/w,.25/w,-.05,.05,-1.15,-1.05,'#7ad8ff',.9);
    mono(g,'Δx',cam([w+.1,0,-.85]),A,14); mono(g,'Δp',cam([.25/w+.1,0,-1.1]),'#7ad8ff',14); mono(g,'Δx·Δp = 0.500 ħ (Gaussian, the floor)',cam([-2.3,0,1.3]),A,16);
    """+TL('Δx·Δp ≥ ħ/2: computed, never beaten','squeeze the gold packet and its momentum spread (cyan) widens · their product stays at ½')+r"""
    return 'a gold wave packet squeezing and stretching while a gold bar for its width and a cyan bar for its momentum spread trade places'; """]))

sp(n='02', slot=2, when=1927, who='in 2 · the size of atoms', mode='smear', slug='why-atoms-have-a-size', name='Why Atoms Do Not Collapse', check='R.checkAtom()', zoom=1.35,
   blurb="Squeeze an electron to radius r and its momentum must be at least ħ/r, costing ħ²/(2mr²); the proton pulls with −ke²/r. The cheapest total is at r = 52.92 pm with E = −13.606 eV: the Bohr radius and hydrogen's binding energy, exactly. Uncertainty is why atoms do not collapse.",
   eli5="Why doesn't an electron just fall into the middle of its atom? The middle pulls it in, but squeezing the electron into a smaller space makes its speed blurrier and wilder, which costs energy. So there's a tug-of-war: the pull wants it close, the blur wants it far. They balance at one size, and that size is exactly how big a hydrogen atom really is! The page rolls a ball down the energy valley to that sweet spot.",
   grown="E(r) = ħ²/(2m_e r²) − e²/(4πε₀r), minimised by scanning r: r* = ħ²4πε₀/(m_e e²) = a₀ = 52.92 pm, E* = −13.606 eV, matching the Bohr–Schrödinger ground state exactly (the estimate happens to be exact for hydrogen). A Coulomb constant without 4π moves the minimum off the scan and is caught. The drawing plots the two energy curves and their sum in 3D, with a ball settling at the bottom.",
   draw=DH2('smear',["",r"""
    const X=r=>-2.3+r/200*4.6, Y=E=>.2+E/30; const A_=[],B_=[],C_=[]; for(let r=12;r<=200;r+=2){ const ke=3.81/((r/100)**2)*.0, k_=13.606*(52.92/r)**2, v=-27.21*52.92/r; A_.push(cam([X(r),0,Math.min(1.4,Y(k_))])); B_.push(cam([X(r),0,Math.max(-1.3,Y(v))])); C_.push(cam([X(r),0,Math.max(-1.3,Math.min(1.4,Y(k_+v)))])); }
    line(g,A_,'#7ad8ff',2.5); line(g,B_,'#ff7aa8',2.5); line(g,C_,'#ffd06a',4); const u=(this.f%300)/300, r0=200-(200-52.92)*Math.min(1,u*1.4); const E0=13.606*(52.92/r0)**2-27.21*52.92/r0; BALL(g,cam([X(r0),0,Y(E0)+.08]),9,'#ffffff');
    mono(g,'blur cost ħ²/2mr²',cam([X(20),0,1.3]),'#7ad8ff',12); mono(g,'pull −ke²/r',cam([X(20),0,-1.3]),'#ff7aa8',12); mono(g,'bottom: 52.92 pm, −13.606 eV',cam([X(60),0,-.5]),A,14);
    """+TL('min of ħ²/(2mr²) − ke²/r: r = a₀, E = −13.6 eV','blue: the cost of confinement · pink: the pull · gold: the sum, whose valley is the atom')+r"""
    return 'a blue curve falling, a pink curve rising, and their gold sum forming a valley in which a white ball settles at the size of the hydrogen atom'; """]))

sp(n='03', slot=3, when=1925, who='in 3 · zero-point motion', mode='smear', slug='never-still', name='Nothing Can Sit Perfectly Still', check='R.checkZero()', zoom=1.35,
   blurb="A spring can never sit perfectly still: its lowest energy is ½ħω, not 0; the H₂ molecule's bond (4401 cm⁻¹) keeps 0.2728 eV of shaking at absolute zero, 6% of the bond itself. Zero-point motion is also why helium stays liquid down to 0 K unless squeezed to 25 atmospheres.",
   eli5="If you cool something down, it shakes less and less. You might think at the very coldest possible temperature everything would stop completely. But it can't! Stopping completely would mean being in one exact place with exactly zero speed, and that breaks the blur rule. So even at the coldest, molecules keep a little jiggle, called zero-point motion. It's so strong in helium that helium never freezes on its own, even at absolute zero! The page shows a hydrogen molecule jiggling forever.",
   grown="E₀ = ½ħω (Heisenberg, 1925 matrix mechanics). H₂: ν̃ = 4401 cm⁻¹ → ½hcν̃ = 0.2728 eV, against a dissociation energy of 4.48 eV (6%). Helium's zero-point energy exceeds its weak attraction: solid only above about 25 atm. Using ħω for ½ħω gives 0.546 eV and is caught. The drawing shows two atoms on a spring, cooling to absolute zero, still trembling by a fixed amount.",
   draw=DH2('smear',["",r"""
    const cool=Math.min(1,(this.f%500)/350), amp=.05+.45*(1-cool), d=.6+amp*Math.sin(t*14); BALL(g,cam([-d,0,0]),18,'#ffd06a'); BALL(g,cam([d,0,0]),18,'#ffd06a'); const P=[]; for(let i=0;i<=40;i++){ const x=-d+2*d*i/40; P.push(cam([x,0,.08*Math.sin(i*1.6)])); } line(g,P,'#7ad8ff',3);
    mono(g,'temperature: '+(300*(1-cool)).toFixed(0)+' K',cam([-2.3,0,1.2]),A,16); mono(g,cool>.99?'still trembling: ½ħω = 0.2728 eV':'cooling',cam([-2.3,0,.9]),cool>.99?'#ffd06a':B,14);
    """+TL('ground energy ½ħω: H₂ keeps 0.2728 eV at 0 K','two atoms on a spring, cooled to absolute zero, still shaking by a fixed amount')+r"""
    return 'two gold atoms joined by a blue spring, shaking less as they cool but never stopping'; """]))

sp(n='04', slot=4, when=1927, who='in 4 · matter waves', mode='smear', slug='electrons-fan-out', name='Electrons Fan Out Like Light', check='R.checkWave()', zoom=1.35,
   blurb="An electron of 50 eV has a wavelength h/p = 0.1734 nm, the spacing of atoms in a crystal, so a beam of them fans out off a nickel crystal (Davisson and Germer, 1927): pinch the beam through a narrow slit and it spreads by about λ/slit width, the uncertainty principle on a screen.",
   eli5="Shine a torch through a tiny slit and the light spreads out on the wall. Electrons do exactly the same thing, because they're waves too! An electron moving at an ordinary speed has a wave about as long as the gap between atoms. So if you fire electrons at a crystal, they bounce off in a fan of bright spots, just like light. And the narrower the slit you squeeze them through, the more they spread out: pinning down where they are blurs where they go. The page fires electrons at a slit and watches them fan out.",
   grown="λ = h/√(2m_eE) = 0.1734 nm at 50 eV (Davisson–Germer used 54 eV on nickel, spacing 0.215 nm; de Broglie 1924). Slit width a pins Δx ≈ a, so Δp_y ≈ h/a and the beam spreads by about λ/a. 50 keV for 50 eV gives 0.0055 nm and is caught. The drawing fires electrons through a narrowing slit onto a screen that builds an ever-wider fringe pattern, dot by dot.",
   draw=DH2('smear',["const r=R.lcg(4); const D_=[];",r"""
    const a=.15+.3*(.5+.5*Math.sin(t*.4)); slab(g,cam,-.05,.05,-1,-a,-.6,.6,'#c8c8b8',.9); slab(g,cam,-.05,.05,a,1,-.6,.6,'#c8c8b8',.9); line(g,[cam([2,-1.2,-.6]),cam([2,1.2,-.6])],'#ffffff',1);
    if(this.f%2===0){ let y; do{ y=(r()-.5)*3; }while(r()>Math.pow(Math.sin(Math.PI*a*3*y)/(Math.PI*a*3*y+1e-9),2)); D_.push([y,(r()-.5)*.8]); if(D_.length>500) D_.shift(); } for(const [y,z] of D_) dot(g,cam([2,y,z]),2,'#ffd06a');
    for(let j=0;j<4;j++){ const u=((t*.6+j*.25)%1); dot(g,cam([-2.4+u*2.4,0,0]),3,'#7ad8ff'); }
    mono(g,'λ = 0.1734 nm at 50 eV · narrower slit, wider fan',cam([-2.3,0,1.2]),A,14);
    """+TL('λ = h/p = 0.1734 nm: electrons diffract','a beam through a slit builds a fringe pattern dot by dot · pinch the slit and the fan widens')+r"""
    return 'blue electrons passing through a slit and building a pattern of gold dots on a screen that spreads wider as the slit narrows'; """]))

sp(n='05', slot=5, when=1930, who='in 5 · line widths', mode='smear', slug='fuzzy-energy', name='Short Lives, Fuzzy Energies', check='R.checkWidth()', zoom=1.35,
   blurb="A state that lasts only τ has an energy blurred by about ħ/τ: hydrogen's 2p level lives 1.596 ns, so its Lyman-α line is 4.12×10⁻⁷ eV wide, 99.7 MHz: short-lived states have fuzzy energies, a measured fact of every spectrum.",
   eli5="There's a second blur rule, for time and energy. If something only lasts a very short time, its energy can't be exactly pinned down. An excited hydrogen atom stays excited for only about a billionth of a second before it gives off light. Because that's so short, the colour of the light it gives off isn't one perfectly sharp colour, it's a tiny bit smeared. The shorter the life, the bigger the smear. The page shows a short flash of light and its smeared colour.",
   grown="Γ = ħ/τ: H 2p, τ = 1.596 ns → Γ = 4.12×10⁻⁷ eV, Δν = 1/(2πτ) = 99.7 MHz (the natural linewidth of Lyman-α at 121.6 nm). Weisskopf and Wigner, 1930. A lifetime in microseconds gives 0.1 MHz and is caught. The drawing sets a decaying wave train beside its spectrum: a short train gives a broad line, a long one a narrow line.",
   draw=DH2('smear',["",r"""
    const tau=.3+.7*(.5+.5*Math.sin(t*.5)); const P=[]; for(let x=0;x<=2.2;x+=.01) P.push(cam([-2.4+x,0,.6*Math.exp(-x/tau)*Math.sin(x*25-t*6)])); line(g,P,'#ffd06a',2.5);
    const Q=[]; for(let x=-1;x<=1;x+=.01){ const G=.08/tau; Q.push(cam([1.3+x,0,-1+1.6*G*G/(x*x+G*G)])); } line(g,Q,'#7ad8ff',4);
    mono(g,'lifetime',cam([-2.4,0,1.0]),A,13); mono(g,'colour spread',cam([.9,0,.8]),'#7ad8ff',13); mono(g,'H 2p: 1.596 ns → 99.7 MHz',cam([-2.3,0,1.3]),A,15);
    """+TL('Γ = ħ/τ: 1.596 ns → 99.7 MHz','left: a short flash of light dying away · right: its colour spread, wider the shorter the flash')+r"""
    return 'a gold wave dying away on the left and a cyan peak on the right that widens as the wave gets shorter'; """]))

sp(n='06', slot=6, when=1932, who='in 6 · no electrons in nuclei', mode='smear', slug='no-room-in-the-nucleus', name='No Room for Electrons in the Nucleus', check='R.checkNucleus()', zoom=1.35,
   blurb="Pen an electron inside a 5 fm nucleus and its momentum is at least ħ/Δx, an energy of about ħc/Δx = 39.5 MeV, yet electrons leaving nuclei in beta decay carry about 1 MeV: they cannot have been living there; they are made at the moment of decay (Fermi, 1934).",
   eli5="Some atoms shoot out electrons from their middle, the nucleus. So, early scientists guessed, electrons must live in there! But the blur rule says no. The nucleus is so incredibly tiny that an electron squeezed inside would have to zoom around with huge energy, about 40 times more than the electrons that actually come out. So they weren't hiding in there: they're made fresh, right at the moment they're shot out. The page tries to pen an electron in a nucleus and it won't stay.",
   grown="Δp ≥ ħ/Δx, E ≈ pc = ħc/Δx = 197.3 MeV·fm / 5 fm = 39.5 MeV; beta-decay electrons carry ≤ a few MeV. With the neutron's discovery (Chadwick, 1932) the nucleus became protons and neutrons; Fermi (1934) made the electron (and neutrino) created at decay. 5 Å for 5 fm gives 0.0004 MeV and is caught. The drawing traps an electron in a shrinking ball of nucleons; its jitter and an energy gauge rise until it bursts out.",
   draw=DH2('smear',["const r=R.lcg(6);",r"""
    for(let i=0;i<20;i++){ const a=i*2.399, b=Math.acos(1-2*((i+.5)/20)), R_=.45; BALL(g,cam([R_*Math.sin(b)*Math.cos(a),R_*Math.sin(b)*Math.sin(a),R_*Math.cos(b)]),12,i%2?'#ff7a3a':'#9a9aaa'); }
    const j=.35*(.5+.5*Math.sin(t*.6)); dot(g,cam([(r()-.5)*j*2,(r()-.5)*j*2,(r()-.5)*j*2]),6,'#7ad8ff'); slab(g,cam,1.6,1.8,-.1,.1,-1,-1+2*(1-j/.35)*.9+.1,'#7ad8ff',.9); line(g,[cam([1.5,0,-.92]),cam([1.9,0,-.92])],'#ffd06a',2);
    mono(g,'needed to stay: 39.5 MeV',cam([1.2,0,1.2]),'#7ad8ff',13); mono(g,'beta electrons: ~1 MeV',cam([1.2,0,-1.2]),'#ffd06a',13);
    """+TL('ħc/5 fm = 39.5 MeV: far too much for beta decay','an electron jittering inside a nucleus · the energy to stay there (blue) dwarfs what comes out (gold)')+r"""
    return 'a cluster of orange and grey nucleons with a blue electron jittering wildly inside, beside a tall blue energy bar and a low gold line'; """]))

sp(n='07', slot=7, when=1925, who='CENTRE · x p − p x = iħ', mode='smear', slug='x-p-minus-p-x', name='The Centre: The One-Line Rule That Needs Infinity', check='R.checkCentre()', zoom=1.3,
   blurb="Heisenberg's rule in one line: x p − p x = iħ. Build x and p as 12×12 matrices (the quantum spring's ladder) and the commutator's diagonal reads iħ, iħ, iħ … then −11iħ in the last slot, because the trace of any commutator of finite matrices is 0 while iħ times the identity has trace 12iħ: position and momentum need infinitely many dimensions. The uncertainty principle is this one equation.",
   eli5="This is the middle. In everyday maths, 3 × 4 is the same as 4 × 3. Order doesn't matter. Heisenberg found that for position and speed, order does matter! 'Position then speed' minus 'speed then position' isn't zero, it's a tiny fixed amount. That one surprise is where all the blur comes from. And here's something wild the page proves: you can't build this rule out of any finite grid of numbers, however big. Try it with a 12-by-12 grid and it works for 11 rows, then the last row breaks to balance the books. You need a grid that goes on forever!",
   grown="[x, p] = iħ (Heisenberg 1925; Born and Jordan 1925). With x = (a + a†)√(ħ/2mω), p = i(a† − a)√(mωħ/2) truncated at N = 12: diag[x,p]/iħ = 1, …, 1, −11. tr[A,B] = 0 for any finite matrices but tr(iħ·1) = Niħ: no finite representation exists (Wintner 1947, Wielandt 1949). Robertson (1929): Δx·Δp ≥ ½|⟨[x,p]⟩| = ħ/2, so page 1 follows from this line. Building p from a alone gives a zero commutator and is caught. The drawing raises the 12 diagonal entries as columns, eleven gold at +1 and the last plunging to −11.",
   draw=DH2('smear',["",r"""
    for(let i=0;i<12;i++){ const v=i<11?1:-11, x=-2.2+i*.4, top=v*.12*(1+.05*Math.sin(t*2+i)); slab(g,cam,x-.15,x+.15,-.15,.15,Math.min(0,top),Math.max(0,top),v>0?'#ffd06a':'#ff7aa8',.95); mono(g,v>0?'+1':'−11',cam([x-.12,0,v>0?.25:-1.45]),A,12); }
    line(g,[cam([-2.5,0,0]),cam([2.5,0,0])],'#ffffff',1,.6); mono(g,'x p − p x = iħ',cam([-2.2,0,1.3]),A,24); mono(g,'12×12: sum of the diagonal must be 0, so the last slot pays −11',cam([-2.3,0,.9]),B,13);
    """+TL('[x, p] = iħ has no finite-matrix solution','the diagonal of the commutator for 12×12 matrices: eleven +1s and one −11 · only infinite matrices work')+r"""
    return 'twelve columns, eleven gold rising to plus one and the last pink one plunging to minus eleven, under the equation x p minus p x equals i h-bar'; """]))

sp(n='08', slot=8, when=1935, who='out 1 · the pion', mode='blackbody', slug='yukawa-pion', name='The Mass of the Nuclear Force', check='R.checkPion()', zoom=1.35,
   blurb="A force carried by a particle of mass m can only borrow that energy for about ħ/(mc²), so it reaches about ħ/(mc); the nuclear force reaches 1.41 fm, so its carrier should weigh ħc/r = 140 MeV (Yukawa, 1935); the pion, found in 1947, weighs 139.6 MeV.",
   eli5="How do the pieces of an atom's centre hold on to each other? By tossing a tiny particle back and forth. But making that particle 'borrows' energy, and the blur rule says you can only borrow energy for a very short time, the more you borrow, the shorter the time. So the particle can't get far before the loan is due. A scientist named Yukawa turned that around: the nuclear force only reaches a tiny distance, so its particle must weigh a certain amount. Twelve years later, they found it, and it weighed what he said! The page tosses the particle between two nucleons.",
   grown="Range r ≈ ħ/(mc) ↔ mc² = ħc/r = 197.3/1.41 = 140 MeV (Hideki Yukawa, 1935; Nobel 1949). Charged pion found in cosmic rays by Powell, Lattes and Occhialini (1947): 139.57 MeV. The Yukawa potential e^(−r/r₀)/r. Using an atom's size for the range gives 0.004 MeV and is caught. The drawing tosses a glowing pion between two nucleons with a Yukawa curve under them.",
   draw=DH2('blackbody',["",r"""
    BALL(g,cam([-.8,0,0]),22,'#ff7a3a'); BALL(g,cam([.8,0,0]),22,'#9a9aaa'); const u=(t*.8)%2, x=u<1?-.8+1.6*u:.8-1.6*(u-1); g.shadowColor='#ffd06a'; g.shadowBlur=20; BALL(g,cam([x,0,.25*Math.sin(Math.PI*(u%1))]),7,'#ffd06a'); g.shadowBlur=0;
    const P=[]; for(let rr=.1;rr<=2.4;rr+=.02) P.push(cam([rr,0,-1.2+Math.min(1,.25*Math.exp(-rr/.6)/rr)])); line(g,P,'#7ad8ff',3); mono(g,'range 1.41 fm → 140 MeV (found: 139.6)',cam([-2.3,0,1.2]),A,15);
    """+TL('m c² = ħc / range = 140 MeV: the pion','two nucleons tossing a gold pion · blue: the Yukawa force, dying off within about a fermi')+r"""
    return 'an orange and a grey nucleon tossing a glowing gold particle back and forth, above a blue curve that dies away quickly'; """]))

sp(n='09', slot=9, when=1983, who='out 2 · the weak force', mode='blackbody', slug='weak-range', name='Why the Weak Force Is Weak', check='R.checkW()', zoom=1.35,
   blurb="Run it backwards for the weak force: its carrier, the W, weighs 80.37 GeV, so it reaches only ħc/(Mc²) = 2.46×10⁻³ fm, about a 700th of a proton's width: that is why the weak force is weak at everyday distances.",
   eli5="The same borrowing rule explains why one of nature's forces, the weak force, is so weak. Its messenger particle, the W, is very heavy, about 85 times heavier than a proton! Borrowing that much energy can only last a flash, so the W can only travel a tiny, tiny distance, much smaller than a proton. Up close it's as strong as electricity; it's 'weak' only because it can barely reach anything. The page compares the reach of the forces.",
   grown="ħc/(M_W c²) = 197.33 MeV·fm / 80,370 MeV = 2.46×10⁻³ fm (a proton is about 1.7 fm across: 1/680 of it). W found at CERN (UA1/UA2, 1983). Using the Z mass (91.19 GeV) gives 2.16×10⁻³ and is caught. The drawing nests three ranges: light (unlimited), pion (1.4 fm), W (0.0025 fm), on a log ruler.",
   draw=DH2('blackbody',["",r"""
    const L=[['photon: no limit',1e9,'#ffd06a'],['pion: 1.41 fm',1.41,'#ff7a3a'],['W: 0.00246 fm',.00246,'#c89aff']]; L.forEach(([l,r_,col],i)=>{ const R_=i===0?1.3:Math.max(.08,.25*(Math.log10(r_)+3.2)); const P=[]; for(let a=0;a<=6.3;a+=.08) P.push(cam([R_*Math.cos(a+t*.2*(i+1)),R_*Math.sin(a+t*.2*(i+1)),0])); line(g,P,col,3); mono(g,l,cam([-2.4,0,1.2-i*.3]),col,14); });
    BALL(g,cam([0,0,0]),10,'#ffffff'); mono(g,'proton for scale: 0.84 fm',cam([.4,0,-1.2]),B,12);
    """+TL('W range = ħc/80.37 GeV = 0.00246 fm','three reaches on a log scale: light, the pion, the W · a heavy carrier cannot go far')+r"""
    return 'three nested rings of reach, gold for light, orange for the pion, a tiny violet one for the W, around a white proton'; """]))

sp(n='10', slot=10, when=1948, who='out 3 · the Casimir push', mode='emfield', slug='casimir-push', name='Empty Space Pushes Two Mirrors Together', check='R.checkCasimir()', zoom=1.35,
   blurb="Empty space is never still: every mode of the field keeps its ½ħω; two mirrors 1 µm apart shut out some of those modes, and the vacuum outside pushes them together with π²ħc/(240d⁴) = 1.30 mPa (Casimir, 1948; measured by Lamoreaux, 1997); at 10 nm it is about an atmosphere.",
   eli5="Even completely empty space is buzzing! Because nothing can be perfectly still, every possible wave in empty space keeps a tiny jiggle. Now put two mirrors very close together: only short waves fit in the gap, while all sizes of waves fit outside. So there's more jiggle pushing from outside than inside, and the mirrors get pushed together by nothing at all! It's very gentle at a distance, but get them super close and it's as strong as the air pressing on you. The page shows waves outside squeezing two mirrors.",
   grown="P = π²ħc/(240d⁴): d = 1 µm → 1.30×10⁻³ Pa; d = 10 nm → 1.3×10⁵ Pa ≈ 1.3 atm (Hendrik Casimir, 1948; S. K. Lamoreaux, 1997, sphere–plate, ~5%; Mohideen, Bressi and others since). A 10 µm gap gives 10⁴× less and is caught. The drawing sets two plates with many wave modes outside and only a few fitting between them, the plates drawing together.",
   draw=DH2('emfield',["",r"""
    const d=.35+.15*Math.sin(t*.4); slab(g,cam,-d-.05,-d,-1,1,-1,1,'#c8c8d8',.9); slab(g,cam,d,d+.05,-1,1,-1,1,'#c8c8d8',.9);
    for(let m=1;m<=3;m++){ const P=[]; for(let x=-d;x<=d;x+=.01) P.push(cam([x,0,.3*Math.sin(m*Math.PI*(x+d)/(2*d))*Math.cos(t*3*m)])); line(g,P,'#7ad8ff',2); }
    for(let m=0;m<9;m++){ for(const sd of [-1,1]){ const P=[]; for(let x=0;x<=1.6;x+=.01) P.push(cam([sd*(d+.05+x),0,.25*Math.sin((m+1.3)*x*4-t*4)])); line(g,P,'rgba(255,208,106,.45)',1.5); } }
    ARROW(g,cam,[-d-1,0,-1.2],[.5,0,0],'#ff7aa8',4); ARROW(g,cam,[d+1,0,-1.2],[-.5,0,0],'#ff7aa8',4); mono(g,'1 µm gap: 1.30 mPa · 10 nm: about 1 atm',cam([-2.3,0,1.3]),A,15);
    """+TL('P = π²ħc / (240 d⁴) = 1.30 mPa at 1 µm','many vacuum modes outside (gold), few fit between (blue) · the difference pushes the mirrors together')+r"""
    return 'two silver plates with a few blue waves between them and many gold waves outside, pink arrows pressing them together'; """]))

sp(n='11', slot=11, when=1928, who='out 4 · tunnelling', mode='smear', slug='through-the-wall', name='Walking Through a Wall', check='R.checkTunnel()', zoom=1.35,
   blurb="An electron with too little energy to climb a 1 eV, 1 nm wall still gets through about e^(−2κd) = 3.55×10⁻⁵ of the time (κ = √(2mV)/ħ): the wave leaks into the wall. This is how scanning tunnelling microscopes see single atoms and how flash memory stores bits (AMBER: the simple exponential, ignoring the prefactor).",
   eli5="Imagine rolling a ball at a hill too tall for it. It rolls back, every time. But an electron is a wave, and waves don't stop sharply at a wall; they fade away inside it. If the wall is thin enough, a little bit of the wave pokes out the other side, so sometimes the electron just appears on the far side, as if it walked through! For a thin wall it happens a few times in every 100,000 tries. Your phone's memory works using this trick. The page shows a wave leaking through a wall.",
   grown="T ≈ e^(−2κd), κ = √(2m(V − E))/ħ: V − E = 1 eV, d = 1 nm → κ = 5.12 nm⁻¹, T = 3.55×10⁻⁵ (Gamow 1928, alpha decay; Gurney and Condon 1928). AMBER: the opaque-barrier exponential without the prefactor (of order 1). A 10 eV wall gives 8.5×10⁻¹⁵ and is caught. The drawing sends a wave packet at a barrier: most reflects, a faint copy emerges beyond.",
   draw=DH2('smear',["",r"""
    slab(g,cam,-.15,.15,-.8,.8,-1,.7,'#9a7a3a',.6); const u=(t*.25)%1, x0=-2.2+u*2.2; if(u<.85){ PACK(g,cam,x0,0,.25,.6,'#ffd06a',t,14); } else { PACK(g,cam,-.4-(u-.85)*8,0,.25,.55,'#ffd06a',t,14); PACK(g,cam,.4+(u-.85)*8,0,.25,.12,'#7aff9a',t,14); }
    const P=[]; for(let x=-.15;x<=.15;x+=.005) P.push(cam([x,.3,.5*Math.exp(-(x+.15)*12)])); line(g,P,'#ff7aa8',2); mono(g,'1 eV, 1 nm wall: through 3.6 times in 100,000',cam([-2.3,0,1.3]),A,15);
    """+TL('T ≈ e^(−2κd) = 3.55×10⁻⁵','a gold packet hits a wall · most bounces back, a small green copy appears beyond · AMBER: the bare exponential')+r"""
    return 'a gold wave packet striking a brown wall, most of it bouncing back while a small green copy emerges on the far side'; """]))

sp(n='12', slot=12, when=1981, who='out 5 · the quantum limit', mode='emfield', slug='quantum-limit-mirror', name='How Still Can a Mirror Be Measured', check='R.checkMirror()', zoom=1.35,
   blurb="Measure where a mirror is and the light you use kicks it: for LIGO's 40 kg mirrors at 100 Hz the balance of the two sets a floor near √(2ħ/(mω²)) = 3.65×10⁻²¹ m per √Hz, about a half-millionth of a proton's width; detectors now beat it with squeezed light, which moves the uncertainty, never removes it (AMBER: conventions for this limit differ by factors of order 1).",
   eli5="Giant detectors listen for ripples in space from colliding black holes by watching mirrors with lasers, to see if they move by less than the width of a proton! But to see a mirror, you have to bounce light off it, and light gives it tiny kicks. More light, sharper position but bigger kicks; less light, gentler kicks but blurrier position. The best balance sets a limit. Scientists sneak past it with 'squeezed light', which shoves the blur into the part they don't care about. The page shows a mirror being watched and kicked.",
   grown="Standard quantum limit for a free mass: S_x^(1/2) ≈ √(2ħ/(mω²)) = 3.65×10⁻²¹ m/√Hz for m = 40 kg, f = 100 Hz (Caves, 1981; Braginsky). LIGO and Virgo inject squeezed vacuum (since 2019) and have reported sub-SQL measurement (2023). AMBER: definitions differ by √2-type factors. A 40 g mirror gives 1.2×10⁻¹⁹ and is caught. The drawing bounces laser photons off a hanging mirror; more photons sharpen the position dot but shake the mirror harder.",
   draw=DH2('emfield',["const r=R.lcg(12);",r"""
    const n=.5+.5*Math.sin(t*.5); line(g,[cam([1.2,0,1.3]),cam([1.2,0,.5])],'#c8c8d8',1.5); const sh=(r()-.5)*.08*n; slab(g,cam,1.15+sh,1.3+sh,-.5,.5,-.5,.5,'#c8e8ff',.9);
    for(let i=0;i<Math.floor(3+n*20);i++){ const u=((t*.9+i*.13)%1); dot(g,cam([-2.4+u*3.5,(r()-.5)*.3,(r()-.5)*.3]),2.5,'#ff4a4a'); }
    slab(g,cam,-1.8,-1.8+.8*(1-n)+.05,-.05,.05,-1.0,-.95,'#7ad8ff',.9); slab(g,cam,-1.8,-1.8+.8*n+.05,-.05,.05,-1.2,-1.15,'#ff7aa8',.9); mono(g,'position blur',cam([-.8,0,-.95]),'#7ad8ff',12); mono(g,'kick',cam([-.8,0,-1.15]),'#ff7aa8',12);
    mono(g,'40 kg at 100 Hz: 3.65×10⁻²¹ m/√Hz',cam([-2.3,0,1.3]),A,15);
    """+TL('the quantum limit: √(2ħ/mω²) = 3.65×10⁻²¹ m/√Hz','more laser light: less position blur, more kick · AMBER: the limit’s convention')+r"""
    return 'red laser photons striking a hanging silver mirror that trembles harder as the light gets brighter, with bars trading position blur for kick'; """]))

sp(n='13', slot=13, when=1927, who='out 6 · the baseball', mode='smear', slug='why-baseballs-look-classical', name='Why a Baseball Has No Blur', check='R.checkBall()', zoom=1.35,
   blurb="Pin a 145 g baseball to within a micrometre and its speed is blurred by at least ħ/(2mΔx) = 3.64×10⁻²⁸ m/s: it would take far longer than the age of the universe to drift one atom's width; the rule holds for everything, but only bites when things are tiny.",
   eli5="Does the blur rule apply to a baseball? Yes, to everything! But the blur gets smaller the heavier something is. Pin down a baseball's position as sharply as a speck of dust, and its speed is blurry by so little that it would take far longer than the whole age of the universe to drift the width of one atom. That's why a pitcher never has to worry about quantum physics, and why the everyday world looks so solid and sure. The page compares the blur of an electron and a baseball.",
   grown="Δv ≥ ħ/(2mΔx) = 1.0546×10⁻³⁴/(2 × 0.145 × 10⁻⁶) = 3.64×10⁻²⁸ m/s; drifting 0.1 nm takes 2.7×10¹⁷ s, 20× the age of the universe. The same Δx for an electron gives 58 m/s. A 145 kg ball gives 3.6×10⁻³¹ and is caught. The drawing sets a baseball sharp and still beside an electron smeared into a cloud, both pinned to the same box.",
   draw=DH2('smear',["const r=R.lcg(13);",r"""
    BALL(g,cam([-1.2,0,0]),40,'#f4f0e8'); const P=[]; for(let a=0;a<=6.3;a+=.1) P.push(cam([-1.2+.3*Math.cos(a),.05,.3*Math.sin(a)*.5+.12*Math.sin(a*2)])); line(g,P,'#ff4a4a',2);
    for(let i=0;i<120;i++){ const a=r()*6.28, rr=Math.abs(r()-r())*.9; dot(g,cam([1.3+rr*Math.cos(a+t),rr*Math.sin(a+t),(r()-.5)*.9]),2,'#7ad8ff'); } BALL(g,cam([1.3,0,0]),4,'#7ad8ff');
    mono(g,'baseball, Δx = 1 µm: Δv = 3.6×10⁻²⁸ m/s',cam([-2.4,0,1.2]),A,14); mono(g,'electron, Δx = 1 µm: Δv = 58 m/s',cam([.3,0,-1.2]),'#7ad8ff',14);
    """+TL('Δv ≥ ħ/(2mΔx): 3.6×10⁻²⁸ m/s for a baseball','same rule, same box: the heavy ball is sharp, the electron is a cloud')+r"""
    return 'a crisp white baseball with red stitching beside an electron smeared into a cloud of blue dots'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='smear', slug='critic-of-heisenberg', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3,
   blurb="The critic re-proves all 13 and stamps them: 11 LIT, 2 AMBER, 0 DEAD. Strongest: the centre (no finite matrices: a trace argument) and page 2 (the Bohr atom out of uncertainty alone). Weakest: tunnelling and the mirror limit, approximations both. Of five claims it accepts 2 and rejects 3. Then a blind colony, and the ledger.",
   eli5="The grumpy judge checks all thirteen: eleven solid, two using rough shortcuts, none wrong. It throws out the most famous mix-up about this rule: that it's only because measuring something bumps it. Page 1 never measures anything at all, and the blur is still there, it's in the wave itself! It also throws out 'some clever wave can beat the floor' (it tried four, none did) and 'electrons live in the nucleus'. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 11, 12; LIT the rest); claims tested by the pages' functions: accepted 'a Gaussian sits exactly on ħ/2' (quadrature) and 'no finite matrices satisfy [x,p] = iħ' (page 7 at N = 5); rejected 'a clever shape beats ħ/2' (four shapes, none below 0.5), 'electrons live in nuclei' (39.5 MeV), 'it is only measurement disturbing things' (page 1 involves no measurement). A critic with tests off passes all five and is caught. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('smear',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'the blur is in the wave, not the measuring',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 11 LIT · 2 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the centre and the Bohr atom · weakest: tunnelling and the mirror limit',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, nearly all green, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv6=slot_svg
def slot_svg(slot, when, who): return _sv6(slot,when,who).replace('the Pauli exclusion principle','the uncertainty principle')
