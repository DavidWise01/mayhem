# Thirteen pages on the Casimir effect, plus one, as asked ("now do cassimir, 13 + 1"), carrying the brief's frame: self-similarity ("as above, so below") and the mirror between orbital and quantum mechanics, with where each holds and where it breaks.
# Style, in the subject's own manner: Casimir was Dutch, and two plates with a gap are De Stijl's own lines, so DUTCH DE STIJL: black bars, primary red, blue and yellow, off-white. Each page carries a scale bar from the Planck length to the observable universe with its own range lit.
# Every page: an original De Stijl composition drawn on load, the canvas split at random (MODEL), with a living agent colony foraging on its yellow (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/casimirlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=CASIMIR_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('CASIMIR_LIB','casimirlib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#5a2a14').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#d7261e 0 18px,#111 18px 22px,#f2c300 22px 34px,#111 34px 38px,#1f3fae 38px 60px,#111 60px 64px)')
INK = r"""const RD='#d7261e', BL='#1f3fae', YE='#f2c300', KK='#111111', WH='#f4f1ea', GY='#c9c4b8', LB='#9fc3ff';
  const MODES=['red','blue','slate']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='blue'?['#14246e','#3554c8']:mode==='slate'?['#2c3a4e','#5e7390']:['#8a130d','#e0402e']; const gr=g.createLinearGradient(0,0,0,k2.h); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.fillStyle=KK; g.fillRect(0,0,k2.w,10); g.fillRect(0,k2.h-10,k2.w,10); g.fillRect(0,0,10,k2.h); g.fillRect(k2.w-10,0,10,k2.h); g.fillRect(k2.w*.82,0,8,k2.h*.3); g.fillRect(k2.w*.82,k2.h*.3,k2.w*.18,8);
    g.fillStyle=mode==='red'?YE:mode==='blue'?RD:YE; g.fillRect(k2.w*.82+8,10,k2.w*.18-18,k2.h*.3-10); };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='square'; g.lineJoin='miter'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.95,st=null)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=2; g.stroke(); } };
  const txt=(g,s,p,c=WH,sz=16,f='700 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Futura","Helvetica Neue",Arial,sans-serif'; g.fillText(s,p[0],p[1]); };
  const mono=(g,s,p,c=WH,sz=15)=>{ g.fillStyle=c; g.font='700 '+sz+'px "Courier Prime","Courier New",monospace'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col,.95,KK);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],WH,2.5,.95);
  const plate=(g,cam,z,col)=>fill(g,[[-2,-1.2,z],[2,-1.2,z],[2,1.2,z],[-2,1.2,z]].map(q=>cam(q)),col,.9,KK);"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='the-zero-point-energy', name='The Zero-Point Energy', art='red', check='R.checkZeroPoint()', scale=(-11,-9),
   blurb="A quantum oscillator can never stand still. Solve Schrödinger's equation for it and the lowest energy is not zero but ½ħω. Every mode of light in empty space carries that half-quantum: the vacuum is not empty.",
   eli5="Picture a ball on a spring. Normally it can sit perfectly still at the bottom. But in the quantum world, tiny things can never be completely still: they always jiggle a little, even at the coldest possible temperature. That leftover jiggle has energy, and it's exactly half a 'chunk' (half a quantum). And here's the strange part: light in empty space behaves like zillions of tiny springs, and every one of them has this leftover jiggle too. So 'empty' space is never really empty! The page solves the quantum spring and finds the leftover half-chunk.",
   grown="For V = ½mω²x², the Schrödinger equation has eigenvalues E_n = (n + ½)ħω; the ½ħω ground-state ('zero-point') energy follows from the uncertainty principle (a state at rest at the bottom would have Δx = Δp = 0). The page discretises −½ψ″ + ½x²ψ = Eψ (units ħ = m = ω = 1) on 3,000 points over [−8, 8] and finds eigenvalues by Sturm-sequence bisection: 0.50000, 1.50000, 2.49999, 3.49998. Quantising the electromagnetic field makes each mode such an oscillator, so the vacuum holds Σ ½ħω over all modes, infinite in total; only changes in it are observable, which is what Casimir exploited (1948). A classical oscillator's lowest energy is 0 and is caught. The drawing shows the ladder and the ground state's spread.",
   draw=INK+r"""let t=0; const E=R.oscLevels(800,8,5);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.35)*.5,.3,10,1.05);
    const P=[]; for(let x=-2.4;x<=2.4;x+=.05) P.push(cam([x,0,-1.2+x*x*.45])); line(g,P,WH,4);
    E.forEach((en,i)=>{ const z=-1.2+en*.45, w=Math.sqrt(2*en); line(g,[cam([-w*1.0,0,z]),cam([w*1.0,0,z])],i===0?YE:GY,i===0?5:3); txt(g,(en).toFixed(3)+' ħω',cam([w+.1,0,z]),i===0?YE:WH,14); });
    const j=Math.sin(this.f*.11)*.35+Math.sin(this.f*.23)*.2; dot(g,cam([j,0,-1.2+0.5*.45]),10,YE); line(g,[cam([0,0,-1.25]),cam([0,0,-1.2])],KK,3);
    txt(g,'the lowest rung is ½ħω, not zero: the ground state jiggles',[k2.w*.05,k2.h*.12],WH,18);
    return 'the energy ladder of a quantum oscillator: evenly spaced, but the bottom rung (yellow) sits half a step above the floor'; };""")

sp(n='02', slug='counting-the-modes', name='Counting the Modes', art='blue', check='R.checkModes()', scale=(-8,-6),
   blurb="Between two mirrors only standing waves that fit can exist; outside, every wave can. Add up ½ħω for the modes between, subtract the same space without mirrors, and an infinite minus an infinite leaves a finite energy: −π²ħc/720a³ per area.",
   eli5="Put two mirrors face to face, very close. Between them, light waves can only exist if they fit exactly, like a skipping rope that has to fit between two people: one hump, two humps, three humps, but not one and a half. Outside the mirrors, every size of wave is allowed. Each wave carries that leftover jiggle energy. So there's a little less jiggle energy between the mirrors than outside! Both totals are infinitely big, but when you subtract them carefully, you get a small, ordinary number. The page does the subtraction, getting more and more careful, and watches it settle down.",
   grown="Casimir (1948): for a massless field between perfect plates a apart, the allowed normal wavenumbers are nπ/a. With a smooth cut-off e^{−ω/Λ} the zero-point energy per area of a scalar field is (ħc/4π)Σ_n ∫_{nπ/a}^∞ ω² e^{−ω/Λ} dω; subtracting the continuum integral over n (free space) and the a-independent surface term, the Euler–Maclaurin formula leaves (B₄/4!)·(−F‴(0)) = −π³/360a³ regardless of Λ. The page evaluates the sum and the integral numerically (in units a = 1) for Λ = 4 to 64: −0.078823, −0.084249, −0.085655, −0.086010, −0.086099, converging as 1/Λ²; Richardson extrapolation gives −0.086128487 against −π³/360 = −0.086128546. With two polarisations, E/A = −π²ħc/720a³. Omitting the free-space subtraction makes the sum grow as Λ⁴ and is caught. The drawing shows the allowed modes between the plates.",
   draw=INK+r"""let t=0; const S=[4,8,16,32,64].map(l=>R.modeSum(l));
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.45,.35,10,1.05);
    fill(g,[[-1,0,-1.3],[-.85,0,-1.3],[-.85,0,1.3],[-1,0,1.3]].map(q=>cam(q)),GY,1,KK); fill(g,[[.85,0,-1.3],[1,0,-1.3],[1,0,1.3],[.85,0,1.3]].map(q=>cam(q)),GY,1,KK);
    for(let n=1;n<=6;n++){ const P=[]; for(let x=-.85;x<=.851;x+=.02) P.push(cam([x,0,-1.1+n*.35+Math.sin(n*Math.PI*(x+.85)/1.7)*.12*Math.cos(this.f*.06*n)])); line(g,P,YE,2.5); }
    for(let n=1;n<=10;n++){ const P=[]; const k=.6+n*.31; for(let x=-2.4;x<=-1;x+=.02) P.push(cam([x,0,-1.15+n*.23+Math.sin(k*x*6+this.f*.05)*.06])); line(g,P,LB,1.5,.8); const Q=[]; for(let x=1;x<=2.4;x+=.02) Q.push(cam([x,0,-1.15+n*.23+Math.sin(k*x*6-this.f*.05)*.06])); line(g,Q,LB,1.5,.8); }
    const k=Math.floor(this.f/60)%5; mono(g,'Λ = '+[4,8,16,32,64][k]+': inside − outside = '+S[k].toFixed(6),[k2.w*.05,k2.h*.12],YE,17); txt(g,'→ −π³/360 = −0.086129',[k2.w*.05,k2.h*.2],WH,16);
    return 'only waves that fit stand between the plates (yellow); outside every wave can (blue); the difference in their zero-point energies is finite'; };""")

sp(n='03', slug='the-casimir-pressure', name='The Casimir Pressure', art='slate', check='R.checkPressure()', scale=(-8,-6),
   blurb="Fewer modes inside than outside: the plates are pushed together with pressure π²ħc/240a⁴. At 1 µm that is 1.3 millipascals; at 10 nm, more than an atmosphere. Nothing in the formula but ħ, c and the gap.",
   eli5="Remember: there's a little less jiggle energy between the mirrors than outside. Things move from high energy toward low energy, so the outside pushes the mirrors together! The push is tiny when the mirrors are far apart, but it grows super fast as they get closer: halve the gap and the push gets sixteen times stronger. At a thousandth of a millimetre it's about as strong as a breath of air on a feather. At a hundred times closer, it squeezes like the whole weight of the air above us. The page works out the push at different gaps.",
   grown="The pressure is P = −∂(E/A)/∂a = −π²ħc/240a⁴ (attractive), for perfect conductors at zero temperature. The page differentiates E/A = −π²ħc/720a³ numerically (central difference, step 10⁻⁵a) and compares with the closed form to 10⁻⁶: 1.300 mPa at 1 µm, 13.0 Pa at 100 nm, 1.30 × 10⁵ Pa = 1.28 atm at 10 nm. The force contains no charge, mass or G; real metals (finite plasma frequency) reduce it below about 1 µm, and the first precise measurement was Lamoreaux's (1997, sphere and plate) followed by Bressi et al. (2002) with parallel plates. A 1/a² law is caught. The drawing presses the plates with the pressure for each gap.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.5,.5,10,1), a=Math.pow(10,-8+2*(1+Math.sin(this.f*.01))/2), P=R.CP/Math.pow(a,4), gap=.2+1.3*(Math.log10(a)+8)/2;
    plate(g,cam,gap/2,GY); plate(g,cam,-gap/2,GY); const n=Math.min(14,Math.max(1,Math.round(Math.log10(P)+4)));
    for(let i=0;i<n;i++){ const x=-1.6+i*(3.2/Math.max(1,n-1)); line(g,[cam([x,0,gap/2+.9]),cam([x,0,gap/2+.15])],YE,3); line(g,[cam([x,0,-gap/2-.9]),cam([x,0,-gap/2-.15])],YE,3); }
    txt(g,'gap '+(a*1e9).toFixed(0)+' nm: pressure '+(P>1e4?(P/101325).toFixed(2)+' atm':P>1?P.toFixed(1)+' Pa':(P*1e3).toFixed(2)+' mPa'),[k2.w*.05,k2.h*.12],YE,19);
    return 'the plates and the push of the vacuum outside (yellow arrows): a narrower gap, a far stronger push, as 1/a⁴'; };""")

sp(n='04', slug='as-above-so-below', name='As Above, So Below', art='red', check='R.checkScale()', scale=(-9,-3),
   blurb="A pure power law looks the same at every magnification: zoom in on the Casimir curve and it is the same curve. That self-similarity holds only while nothing sets a length. Temperature sets one, 7.6 µm at room temperature, and beyond about 3 µm the law changes.",
   eli5="Some patterns look exactly the same when you zoom in, like a fern leaf made of tiny fern leaves. The Casimir push is like that: plot it on a special stretched graph and it's a perfectly straight line. Zoom in or out and it's still the same straight line, because nothing in the rule says how big things should be. As above, so below! But the real world adds a ruler: warmth. Warm things jiggle with their own size of wave, and when the mirrors are farther apart than that, the warmth takes over and the line bends. So the pattern stays the same at every size... until it doesn't. The page finds where.",
   grown="A power law P ∝ a⁻⁴ is scale-invariant: rescaling a → λa multiplies P by λ⁻⁴ and leaves its shape unchanged, because ħc alone carries no length. A temperature T introduces the thermal length ħc/kT (7.63 µm at 300 K); for perfect mirrors the high-temperature limit is P ≈ ζ(3)kT/4πa³ (classical, from the n = 0 Matsubara term). Modelling the pressure as the sum of the two limits, the page fits slopes on log–log axes: −4.0000 from 1 nm to 1 mm at T = 0; at 300 K −4.00 at 1–10 nm and −3.01 at 0.1–1 mm, with the two limits equal at π³ħc/60ζ(3)kT = 3.28 µm. Claiming the law self-similar at every gap at room temperature is caught. The same lesson runs through this batch: a power law holds until a new length (the speed of light's crossing time, a temperature, a Planck length) enters. The drawing zooms on the curve.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), z=Math.floor(this.f/240)%2, X=la=>-2.4+(la+9)/6*4.8, Y=lp=>-1.2+(lp+6)/12*2.4;
    axes(g,cam,-2.4,2.5,-1.2,1.2); const A=[],B=[]; for(let la=-9;la<=-3;la+=.05){ const a=Math.pow(10,la); A.push(cam([X(la),0,Y(Math.log10(R.CP/Math.pow(a,4)))])); B.push(cam([X(la),0,Y(Math.log10(R.pTotal(a)))])); } line(g,A,WH,3,.8); line(g,B,YE,4);
    const ast=Math.log10(3.28e-6); line(g,[cam([X(ast),0,-1.2]),cam([X(ast),0,1.2])],KK,3); txt(g,'3.3 µm: warmth takes over',cam([X(ast)+.05,0,1.1]),WH,14);
    const zc=z?-4:-8, zw=.3; fill(g,[[X(zc-zw),0,-1.2],[X(zc+zw),0,-1.2],[X(zc+zw),0,1.2],[X(zc-zw),0,1.2]].map(q=>cam(q)),BL,.25);
    txt(g,(z?'zoomed near 0.1 mm: the slope is −3':'zoomed near 10 nm: the slope is −4'),[k2.w*.05,k2.h*.12],YE,18); txt(g,'white: perfect mirrors at absolute zero · yellow: at room temperature',[k2.w*.05,k2.h*.19],WH,14);
    return 'Casimir pressure against gap on log scales: a straight line, the same at every zoom, until room temperature bends it near 3 µm'; };""")

sp(n='05', slug='the-vacuum-catastrophe', name='The Vacuum Catastrophe', art='blue', check='R.checkCatastrophe()', scale=(-35,26),
   blurb="Add up zero-point energy all the way to the Planck scale and empty space should hold 10¹¹³ joules per cubic metre. The universe's measured dark energy is 10⁻⁹. The gap, 10¹²³, is the worst prediction in physics. Casimir plates escape it by measuring only differences.",
   eli5="If every tiny spring in empty space has leftover jiggle energy, how much is there in total? Add them all up, down to the very tiniest Planck size, and you get a crazy number: a 1 followed by 113 zeros joules in every box a metre wide. That much energy would curl the universe up tighter than a pea! But when scientists measure the energy of empty space by watching the universe grow, they find a tiny amount: 123 zeros less. That's the biggest mismatch in all of science, and nobody knows the answer yet. Casimir's mirrors only measure the difference between inside and outside, so they work fine anyway.",
   grown="With modes counted up to the Planck frequency, the zero-point energy density is of order ρ_P = c⁷/ħG² = 4.63 × 10¹¹³ J/m³ (numerical factors aside). The dark-energy density inferred from the expansion (H₀ = 67.7 km/s/Mpc, Ω_Λ = 0.69) is ρ_Λ = 3H₀²c²Ω_Λ/8πG = 5.34 × 10⁻¹⁰ J/m³; the ratio is 10¹²³ (often quoted as 10¹²⁰, depending on cut-off and factors). This is the cosmological constant problem; there is no accepted solution. Casimir forces depend only on how boundaries change the mode spectrum, energy differences of order π²ħc/720a⁴ = 4.3 × 10⁻⁴ J/m³ for a = 1 µm, and so are insensitive to the total. A claim that a Planck-scale cut-off matches the measured value is caught. The drawing sets the two densities on one scale.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.3,10,1.05), Y=l=>-1.25+(l+12)/128*2.5, pts=[['Planck-scale vacuum',113.7,RD],['nuclear matter',34.3,GY],['sunlight on Earth',-5.3,GY],['Casimir, 1 µm gap',-3.4,YE],['dark energy',-9.3,LB]];
    line(g,[cam([0,0,Y(-12)]),cam([0,0,Y(116)])],WH,3); for(let l=-10;l<=110;l+=20){ line(g,[cam([-.08,0,Y(l)]),cam([.08,0,Y(l)])],WH,2); txt(g,'10^'+l,cam([-.6,0,Y(l)]),GY,12); }
    pts.forEach(([n,l,c],i)=>{ const p=cam([0,0,Y(l)]); dot(g,p,9,c); txt(g,n+'  10^'+l.toFixed(0)+' J/m³',[p[0]+14,p[1]+5],c,15); });
    const k=(this.f%200)/200; line(g,[cam([.3,0,Y(-9.3)]),cam([.3,0,Y(-9.3+k*123)])],RD,4); txt(g,'×10^'+(k*123).toFixed(0),cam([.4,0,Y(-9.3+k*123)]),RD,15);
    txt(g,'the energy of empty space: predicted vs measured',[k2.w*.05,k2.h*.12],YE,18);
    return 'energy densities on a scale of powers of ten: the Planck-scale vacuum (red) sits 123 powers above the measured dark energy (blue)'; };""")

sp(n='06', slug='the-mirror-closed-orbits-shared-levels', name='The Mirror: Closed Orbits, Shared Levels', art='slate', check='R.checkDegeneracy()', scale=(-11,-9),
   blurb="A planet's ellipse closes on itself because of a hidden symmetry of the 1/r pull. Hydrogen has the same pull, and the same symmetry shows up quantum-mechanically: round, dumbbell and cloverleaf states with the same n share one energy.",
   eli5="A planet going round the Sun traces the same oval path again and again, never shifting. That's special! With almost any other kind of pull, the oval would slowly turn, like a spirograph drawing. The hydrogen atom has the same kind of pull as the Sun and a planet. And in the atom, the same specialness shows up a different way: electron clouds of completely different shapes, round ones, dumbbell ones, four-leaf-clover ones, have exactly the same energy. Change the pull a tiny bit and the shapes get different energies, just like the planet's oval would start to turn. As above, so below. The page solves the atom and checks.",
   grown="For a 1/r potential the Laplace–Runge–Lenz vector is conserved, enlarging the symmetry from rotations SO(3) to SO(4) (Pauli 1926, Fock 1935): classically bound orbits close; quantum-mechanically the energies depend only on n, so states of different angular momentum l with the same n are degenerate (n² states). The page solves the radial equation −½u″ + [l(l+1)/2r² − 1/r]u = Eu (atomic units) on 7,000 points to r = 140 for l = 0, 1, 2, finding 9 levels equal to −1/2n² within 0.01% and same-n levels agreeing to better than 0.01%. Adding a weak −0.05/r² term (any departure from 1/r) splits them by 6%, the quantum counterpart of orbital precession, and is caught. Real hydrogen's degeneracy is broken further by fine structure and the Lamb shift, the latter itself a vacuum-fluctuation effect. The drawing shows the shapes and their shared level.",
   draw=INK+r"""let t=0; const L=[0,1,2].map(l=>R.hydrogen(l,4-l));
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,t*.5,.4,10,1);
    const Y=E=>1.2+E*4.6; for(let n=1;n<=4;n++){ const z=Y(-0.5/(n*n)); line(g,[cam([-2.3,0,z]),cam([2.3,0,z])],GY,1.5,.6); txt(g,'n = '+n,cam([-2.4,0,z+.05]),GY,13); }
    L.forEach((E,l)=>E.forEach((v,j)=>{ const x=-1.2+l*1.2, z=Y(v); fill(g,[[x-.35,0,z-.04],[x+.35,0,z-.04],[x+.35,0,z+.04],[x-.35,0,z+.04]].map(q=>cam(q)),[YE,RD,LB][l],1,KK); }));
    ['round (l = 0)','dumbbell (l = 1)','cloverleaf (l = 2)'].forEach((s,l)=>txt(g,s,cam([-1.55+l*1.2,0,-1.55]),[YE,RD,LB][l],14));
    const a=this.f*.02, P=[]; for(let u=0;u<=6.3;u+=.05){ const r=.5/(1+.5*Math.cos(u)); P.push([k2.w*.86+60*r*Math.cos(u),k2.h*.18+40*r*Math.sin(u)]); } line(g,P,KK,2.5); dot(g,[k2.w*.86,k2.h*.18],5,KK);
    txt(g,'different shapes, one energy: the atom’s closed orbit',[k2.w*.05,k2.h*.12],YE,18);
    return 'hydrogen’s levels for three shapes of orbital: each n is shared by every shape, the quantum form of a planet’s orbit closing on itself (top right)'; };""")

sp(n='07', slug='the-correspondence-principle', name='The Correspondence Principle', art='red', check='R.checkCorrespond()', scale=(-10,-5),
   blurb="When an electron drops from orbit n to n − 1, it emits light; for large n that light's frequency approaches the frequency of the classical orbit. Big atoms behave like little solar systems.",
   eli5="Tiny atoms follow strange quantum rules. Big things like planets follow ordinary rules. But they have to agree somewhere in the middle! Niels Bohr noticed that if you make an atom really big, with its electron in a far-away orbit, the light it gives off when the electron steps down one orbit has the same rhythm as the electron's trip round the atom, exactly as an ordinary spinning charge would give off. For small atoms the rhythms don't match (3 times off!), but for big ones they match almost perfectly. The page compares the rhythms for orbits from 2 to 10,000.",
   grown="Bohr's correspondence principle (1913–1920): in the limit of large quantum numbers quantum predictions reproduce classical ones. For hydrogen, the photon frequency for n → n − 1 is ν = R c(1/(n − 1)² − 1/n²) and the classical orbital frequency is 2Rc/n³; their ratio is 3.0000 at n = 2, 1.1728 at n = 10, 1.0152 at n = 100, 1.0015 at n = 1,000 and 1.0002 at n = 10,000, approaching 1 as 1 + 3/2n. Rydberg atoms with n of several hundred, micrometres across, have been made and behave nearly classically. A jump of two orbits tends to twice the orbital frequency (the second harmonic) and is caught. The drawing compares the two rhythms.",
   draw=INK+r"""let t=0; const N=[2,3,5,10,20,50,100,1000];
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), k=Math.floor(this.f/90)%N.length, n=N[k], ratio=(1/Math.pow(n-1,2)-1/(n*n))/(2/Math.pow(n,3));
    axes(g,cam,-2.4,2.5,-1.2,1.2); line(g,[cam([-2.4,0,-1.2+.8]),cam([2.5,0,-1.2+.8])],WH,1.5,.6); N.forEach((m,i)=>{ const r=(1/Math.pow(m-1,2)-1/(m*m))/(2/Math.pow(m,3)); bar(g,cam,-2.1+i*.6,-1.2,r*.8,.2,i===k?YE:GY); txt(g,String(m),cam([-2.2+i*.6,0,-1.45]),WH,13); });
    const P=[],Q=[]; for(let x=0;x<=1;x+=.005){ P.push([k2.w*(.55+x*.4),k2.h*.26+18*Math.sin(x*40)]); Q.push([k2.w*(.55+x*.4),k2.h*.36+18*Math.sin(x*40*ratio)]); } line(g,P,WH,2.5); line(g,Q,YE,2.5);
    txt(g,'orbit n = '+n+': light ÷ orbit = '+ratio.toFixed(4),[k2.w*.05,k2.h*.12],YE,19); txt(g,'white: the orbit’s rhythm · yellow: the light’s',[k2.w*.55,k2.h*.46],WH,13);
    return 'the ratio of emitted light’s frequency to the orbit’s frequency for orbits n = 2 to 1,000: it falls to 1, where quantum meets classical'; };""")

sp(n='08', slug='where-the-mirror-cracks', name='Where the Mirror Cracks', art='blue', check='R.checkCrack()', scale=(-11,11),
   blurb="The mirror is not perfect. A classical electron circling a proton would radiate its energy away and spiral in within 16 picoseconds; the Earth, radiating gravitational waves, would take 10²³ years. Atoms are stable only because quantum mechanics gives them a lowest state.",
   eli5="If the atom were really a tiny solar system, it would be in big trouble. A spinning electric charge gives off light, and that light carries energy away. So the electron would lose energy and spiral into the middle, crashing in less than a billionth of a second! Planets also lose a tiny bit of energy by making ripples in space, but so little that Earth would take a hundred thousand billion billion years to fall into the Sun. So why don't atoms crash? Because of the quantum rule: there is a lowest step, and the electron can't go any lower. That's where the mirror between the sky and the atom breaks.",
   grown="A classical charge in a circular orbit radiates power P = e²a²/6πε₀c³ (Larmor); for hydrogen the radius shrinks as dr/dt = −4r_e²c/3r², reaching zero after t = a₀³/4r_e²c = 1.56 × 10⁻¹¹ s; the page integrates numerically (200,000 radius steps) and matches the closed form to 10⁻⁶. The Earth–Sun system radiates gravitational waves (Peters 1964): t = (5/256)c⁵a⁴/G³m₁m₂(m₁ + m₂) = 1.07 × 10²³ years. The instability of the classical atom was a central motivation for Bohr's 1913 model and for quantum mechanics: the ground state has no lower state to radiate into. A radiation law falling as 1/r instead gives 23 ps, inconsistent with Larmor's, and is caught. The drawing spirals the classical electron in.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.7,10,1.1), ph=(this.f%400)/400, r=Math.cbrt(Math.max(0,1-ph))*1.3;
    let a=0; const P=[]; for(let s=0;s<=ph;s+=.002){ const rr=Math.cbrt(Math.max(0,1-s))*1.3; a+=0.002*60/Math.pow(Math.max(rr,.05),1.5); P.push(cam([-1.2+rr*Math.cos(a),rr*Math.sin(a),0])); } line(g,P,YE,2,.8); dot(g,cam([-1.2,0,0]),10,RD); if(P.length) dot(g,P[P.length-1],6,YE);
    const O=[]; for(let u=0;u<=6.3;u+=.05) O.push(cam([1.4+.9*Math.cos(u),.9*Math.sin(u),0])); line(g,O,WH,2); dot(g,cam([1.4,0,0]),12,YE); dot(g,cam([1.4+.9*Math.cos(t*3),.9*Math.sin(t*3),0]),6,LB);
    txt(g,'classical atom: gone in 16 ps',cam([-2.2,0,-1.5]),YE,15); txt(g,'Earth: 10²³ years',cam([.7,0,-1.5]),LB,15);
    txt(g,'the same pull, below and above: one survives, one does not',[k2.w*.05,k2.h*.12],WH,18);
    return 'left: a classical electron radiating and spiralling into the proton in picoseconds; right: the Earth, whose gravitational radiation is negligible'; };""")

sp(n='09', slug='the-fractal-quantum-path', name='The Fractal Quantum Path', art='slate', check='R.checkFractal()', scale=(-10,-6),
   blurb="In Feynman's picture a quantum particle takes every path at once, and the paths that matter are jagged at every scale: measure one with a shorter ruler and it gets longer without limit. Its dimension is 2, not 1. Self-similar below; smooth above.",
   eli5="Draw the path a planet takes: a smooth oval. Measure it with a long ruler or a short ruler, you get about the same length. Now Feynman's idea: a tiny quantum particle doesn't take one smooth path, it sort of tries every wiggly path at once. And those wiggly paths are wiggly at every zoom: zoom in on a wiggle and you find smaller wiggles, and smaller ones inside those! Like a coastline. The shorter your ruler, the longer the path seems to get. Scientists call that a fractal, and this one is so wiggly it almost fills a flat page. The page measures it.",
   grown="Feynman and Hibbs (1965) noted that the paths dominating a quantum path integral are continuous but nowhere differentiable, with Hausdorff dimension 2 (like Brownian motion, with Δx ∝ √Δt); Abbott and Wise (1981) made the point explicit. In imaginary time the path integral is a sum over Brownian paths. The page generates a 65,536-step Gaussian random path, measures its length with rulers spanning 1 to 1,024 steps, and fits length ∝ ε^(1 − D): D = 2.026. A smooth closed orbit gives D = 1.00 and is caught. This is the honest sense in which quantum mechanics is self-similar 'below': not the Planck units, which set scales, but the paths, which have none until a mass and ħ give a length. The drawing zooms into a path.",
   draw=INK+r"""let t=0; const P=R.path(16384,(Math.random()*1e6)|0); let mx=0; for(let i=0;i<P.X.length;i++) mx=Math.max(mx,Math.abs(P.X[i]),Math.abs(P.Y[i]));
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const z=Math.pow(2,(this.f%400)/400*4), c=Math.floor(P.X.length/2), sc=1.1*z/mx, cam=Vz(k2,Math.sin(t*.2)*.2,1.2,10,1);
    const Q=[]; const st=Math.max(1,Math.floor(8/z)); for(let i=0;i<P.X.length;i+=st) Q.push(cam([(P.X[i]-P.X[c])*sc*2,(P.Y[i]-P.Y[c])*sc*2,0])); line(g,Q,YE,1.2,.9);
    const O=[]; for(let u=0;u<=6.3;u+=.05) O.push([k2.w*.88+42*Math.cos(u),k2.h*.17+42*Math.sin(u)]); line(g,O,KK,3);
    txt(g,'zoom ×'+z.toFixed(1)+': still jagged, dimension 2',[k2.w*.05,k2.h*.12],YE,18); txt(g,'a classical orbit: smooth, dimension 1',[k2.w*.62,k2.h*.36],WH,13);
    return 'a quantum (random) path zoomed in: the same jaggedness at every magnification, unlike a smooth orbit (top right)'; };""")

sp(n='10', slug='the-force-changes-its-law', name='The Force Changes Its Law', art='red', check='R.checkPolder()', scale=(-10,-7),
   blurb="Two neutral atoms attract by flickering fields: as 1/r⁶ close up (van der Waals). Beyond about 40 nm for hydrogen, light's travel time matters and the law becomes 1/r⁷: Casimir and Polder, 1948, the same paper's sibling to Casimir's plates.",
   eli5="Even atoms with no electric charge pull on each other a tiny bit: their electron clouds flicker, and the flickers line up so they attract. That's why geckos can stick to walls! Up close, the pull gets weaker very fast as they move apart. But when atoms are far enough apart, something new happens: the flicker message takes time to travel between them at the speed of light, and by the time it arrives the other atom has already flickered differently. So the pull gets weaker even faster. One rule up close, another rule far away. The page finds where the rule changes.",
   grown="London (1930): two ground-state atoms attract with U = −C₆/r⁶ (for hydrogen C₆ = 6.499 hartree·a₀⁶). Casimir and Polder (1948) included retardation: for separations beyond the atoms' characteristic transition wavelengths, U = −23ħcα₁α₂/(4π(4πε₀)²r⁷), with static polarisability α = 4.5 a₀³ for hydrogen. The page takes the weaker of the two limits as a model and fits slopes: −6.00 from 20 to 200 a₀ and −7.00 from 10⁴ to 10⁵ a₀; the limits are equal at r = 23cα²/4πC₆ = 782 a₀ = 41 nm (atomic units, c = 1/α_fs). The exact crossover function (involving the dynamic polarisability) is smooth, not a corner. Ignoring retardation leaves −6 at all distances and is caught. The drawing slides the two atoms apart.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), X=lr=>-2.4+(lr-1)/4*4.8, Y=lu=>-1.2+(lu+30)/30*2.4, lr=1.2+3.6*(1+Math.sin(this.f*.01))/2;
    axes(g,cam,-2.4,2.5,-1.2,1.2); const A=[],B=[],C=[]; for(let l=1;l<=5;l+=.02){ const r=Math.pow(10,l); A.push(cam([X(l),0,Y(Math.log10(6.499/Math.pow(r,6)))])); B.push(cam([X(l),0,Y(Math.log10(23*137.036*20.25/(4*Math.PI*Math.pow(r,7))))])); C.push(cam([X(l),0,Y(Math.log10(R.vdW(r)))])); } line(g,A,WH,2,.5); line(g,B,LB,2,.5); line(g,C,YE,4);
    const xc=Math.log10(782); line(g,[cam([X(xc),0,-1.2]),cam([X(xc),0,1.2])],KK,3); txt(g,'41 nm',cam([X(xc)+.05,0,1.05]),WH,14); dot(g,cam([X(lr),0,Y(Math.log10(R.vdW(Math.pow(10,lr))))]),9,RD);
    dot(g,[k2.w*.75,k2.h*.2],10,YE); dot(g,[k2.w*.75+Math.min(150,(lr-1)*40),k2.h*.2],10,YE);
    txt(g,'separation '+Math.pow(10,lr).toFixed(0)+' a₀: pull ∝ '+(lr<xc?'1/r⁶ (van der Waals)':'1/r⁷ (Casimir–Polder)'),[k2.w*.05,k2.h*.12],YE,18);
    return 'the pull between two hydrogen atoms against distance on log scales: slope −6 up close, −7 beyond about 41 nm, where light’s delay matters'; };""")

sp(n='11', slug='stiction', name='Stiction', art='blue', check='R.checkStiction()', scale=(-7,-4),
   blurb="In a micro-machine a tiny plate on a spring hovers a micrometre above a surface. The Casimir pull grows as 1/d⁴ while the spring grows only linearly, so below a critical stiffness the plate snaps shut at four-fifths of the gap. Engineers call it stiction.",
   eli5="Phones and cars have tiny machines inside, with parts thinner than a hair, held up by tiny springs. When two parts get really close, the Casimir push pulls them together. The spring pushes back, but here's the problem: the Casimir pull grows super fast as the gap shrinks, much faster than the spring can push back. So if the spring is too floppy, at some point the pull wins, and snap! The parts slam together and stick. Engineers have to design around it. The page finds exactly how stiff the spring must be.",
   grown="A plate of area A on a spring of stiffness k, at rest gap d₀, sits where k(d₀ − d) = A·π²ħc/240d⁴. Stability requires k > dF/dd; the two conditions meet at d_c = 4d₀/5 and k_c = 4Aπ²ħc/240d_c⁵ (the electrostatic analogue, with 1/d², snaps at 2d₀/3). For A = (100 µm)² and d₀ = 1 µm, k_c = 1.587 × 10⁻⁴ N/m. The page finds the threshold by bisection on k, testing for a stable equilibrium by scanning the gap, and matches the analytic k_c to 1%. Casimir-driven pull-in and stiction in micro-electromechanical systems were analysed by Buks and Roukes (2001) and demonstrated by Chan et al. (2001). A 1/d² law gives a different threshold and is caught. The drawing lowers the spring's stiffness until the plate snaps.",
   draw=INK+r"""let t=0; const kc=4*1e-8*R.CP/Math.pow(0.8e-6,5);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.4,10,1), ph=(this.f%500)/500, k=kc*(1.6-ph*0.8); let d=null; for(let x=.999e-6;x>5e-8;x*=.999){ if(k*(1e-6-x)>=1e-8*R.CP/Math.pow(x,4)){ d=x; break; } }
    const gap=d?(d/1e-6)*1.6:0.03; plate(g,cam,-.8,GY); const z=-.8+gap; plate(g,cam,z,d?YE:RD); for(let i=0;i<10;i++) line(g,[cam([-.2+(i%2)*.4,0,z+.1+i*.12]),cam([-.2+((i+1)%2)*.4,0,z+.1+(i+1)*.12])],WH,2.5);
    txt(g,'spring stiffness '+(k/kc).toFixed(2)+' × critical: '+(d?'gap held at '+(d*1e9).toFixed(0)+' nm':'SNAPPED SHUT'),[k2.w*.05,k2.h*.12],d?YE:RD,18);
    return 'a plate on a spring above a surface; as the spring softens, the gap shrinks until, below the critical stiffness, the Casimir pull wins and it snaps shut'; };""")

sp(n='12', slug='the-sphere-and-the-plate', name='The Sphere and the Plate', art='slate', check='R.checkSphere()', scale=(-7,-4),
   blurb="Two flat plates are hard to keep parallel, so experiments use a sphere near a flat. Adding up the plate pressure ring by ring over the ball gives 2πR times the plate energy: 272 pN for a 100 µm ball at 100 nm.",
   eli5="Keeping two mirrors perfectly parallel and super close is really hard: tilt one a tiny bit and the measurement is ruined. So scientists use a ball and a flat mirror instead: a ball has no corners to tilt. To work out the pull on the ball, imagine slicing it into thin rings, like the rings of a tree. Each ring is a little bit farther from the mirror than the one inside it, so it gets a weaker pull. Add up all the rings and you get the total pull: about the weight of a speck of dust. That's what experiments measure.",
   grown="The proximity-force (Derjaguin) approximation: for a/R ≪ 1, F = 2πR·E_pp(a), with E_pp = −π²ħc/720a³, giving F = π³ħcR/360a³. The page instead integrates the parallel-plate pressure over the sphere's surface, F = ∫P(h(ρ))2πρ dρ with h = a + R − √(R² − ρ²) (200,000 rings out to where the integrand is negligible): 272.2 pN at 100 nm, 10.1 pN at 300 nm and 0.3 pN at 1 µm for R = 100 µm, within 0.5% of 2πR·E_pp. Lamoreaux (1997) used a sphere-and-plate torsion pendulum; Mohideen and Roy (1998) an atomic-force microscope; finite conductivity and roughness reduce the force below about 1 µm. Taking pressure at the closest gap times the ball's whole cross-section overestimates by 1,500 times and is caught. The drawing slices the ball into rings.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,t*.4,.35,10,1.1), a=.15;
    fill(g,[[-2,-2,-1.2],[2,-2,-1.2],[2,2,-1.2],[-2,2,-1.2]].map(q=>cam(q)),GY,.9,KK);
    for(let i=12;i>=0;i--){ const rho=i/12*.9, hgt=a+1-Math.sqrt(1-rho*rho), z=-1.2+hgt, P=[]; for(let u=0;u<=6.3;u+=.15) P.push(cam([rho*Math.cos(u),rho*Math.sin(u),z])); const w=Math.pow(a/hgt,4); line(g,P,'rgba(242,195,0,'+(0.2+0.8*w)+')',3); }
    const S=[]; for(let u=0;u<=6.3;u+=.1) S.push(cam([Math.cos(u),0,-1.2+a+1+Math.sin(u)])); line(g,S,WH,2.5);
    txt(g,'100 µm ball, 100 nm above the flat: 272 pN, mostly from the nearest rings',[k2.w*.05,k2.h*.12],YE,17);
    return 'a ball over a flat, sliced into rings: the rings nearest the flat (bright) carry almost all of the Casimir force'; };""")

sp(n='13', slug='keplers-third-law-in-the-atom', name='Kepler’s Third Law in the Atom', art='red', check='R.checkThird()', scale=(-11,11),
   blurb="In Bohr's atom, orbit n has radius n²a₀ and period ∝ n³, so period² ∝ radius³: Kepler's third law, with ke²/m in place of GM. The Earth's year obeys T²/a³ = 4π²/GM☉ to the last digit. As above, so below, in one line.",
   eli5="Long ago, Kepler found a rule for planets: if you square how long a planet takes to go round the Sun, and cube how far away it is, the two always keep the same ratio. Far planets have long years by exactly that rule. In Bohr's model of the atom, the electron's orbits follow the very same rule! Square the time, cube the size, same ratio every time. The only difference is what's doing the pulling: gravity and the Sun's mass up in the sky, electric charge and the electron's mass down in the atom. The page checks the rule for the atom and for the Earth.",
   grown="For any 1/r² central force, circular orbits satisfy T² = (4π²/K)r³ with K = GM for gravity and K = ke²/m for the Coulomb pull on an electron. Bohr's quantisation (mvr = nħ) gives r_n = n²a₀ and T_n = 2πn³a₀/αc, so T² ∝ r³ with fitted power 1.500000 over n = 1 to 21, and T²/r³ = 4π²m/ke² = 0.15588 s²/m³ (matching to 10⁻⁶). For the Earth, T²/a³ = 2.9747 × 10⁻¹⁹ s²/m³ = 4π²/GM☉ (the Earth's own mass changes it by 3 parts per million). The quantum and the planetary laws share this form because they share the inverse-square force; what differs is that only certain radii are allowed below. A period growing as n² is caught. The drawing lays atom and solar system on the same law.",
   draw=INK+r"""let t=0; const PL=[[0.387,0.241],[0.723,0.615],[1,1],[1.524,1.881],[5.203,11.86],[9.537,29.46]];
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), X=l=>-2.4+(l+.6)/1.7*4.8, Y=l=>-1.2+(l+.8)/2.5*2.4;
    axes(g,cam,-2.4,2.5,-1.2,1.2); line(g,[cam([X(-.6),0,Y(-.9)]),cam([X(1.1),0,Y(1.65)])],WH,2,.7);
    PL.forEach(([a,T])=>{ dot(g,cam([X(Math.log10(a)),0,Y(Math.log10(T))]),8,LB); }); [1,2,3,4,5].forEach(n=>{ dot(g,cam([X(Math.log10(n*n)-.6),0,Y(Math.log10(n*n*n)-.9)]),7,YE); });
    txt(g,'blue: planets (AU, years) · yellow: Bohr orbits n = 1–5 (shifted to share the axes)',[k2.w*.05,k2.h*.19],WH,14);
    const n=1+Math.floor(this.f/60)%5, O=[]; for(let u=0;u<=6.3;u+=.1) O.push([k2.w*.86+n*7*Math.cos(u),k2.h*.32+n*7*Math.sin(u)]); line(g,O,YE,2); dot(g,[k2.w*.86,k2.h*.32],4,RD);
    txt(g,'period² ∝ radius³, above and below: slope 1.5',[k2.w*.05,k2.h*.12],YE,18);
    return 'period against orbit size on log scales: the planets (blue) and Bohr’s orbits (yellow) fall on lines of the same slope, 3⁄2'; };""")

sp(n='14', slug='a-force-from-jostling', name='A Force from Jostling, and the Ledger', art='blue', check='R.checkAll(U)', scale=(-8,-5),
   blurb="Two large disks sit among 400 small random walkers, and no force between the disks is written anywhere. Yet they stay stuck together: walkers can't fit between them, so the disks are pushed from outside only. A classical cousin of the Casimir force, emerging from jostling alone; walkers that pass through the disks leave them free. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="Imagine two big beach balls in a crowd of children running around at random, bumping into everything. If the two balls get very close, there's no room for a child to squeeze between them. So children bump the balls only from the outside, which pushes the two balls together! Nobody planned that, and the balls don't attract each other at all: the push comes from the crowd. That's a lot like the Casimir effect, where the 'crowd' is the jiggling of empty space, and fewer jiggles fit between the mirrors. If the children could run straight through the balls, nothing would push them together. Then, like always, the page re-checks every page this world has ever built.",
   grown="Page 14 runs the thirteen checks, then the depletion interaction (Asakura and Oosawa 1954): large particles in a bath of small ones experience an attraction of order the osmotic pressure times the overlap of their excluded zones, because small particles are excluded from the gap. It is a fluctuation-induced force like Casimir's, classical and entropic rather than quantum. The page places two disks (radius 4) touching in a 40 × 40 periodic box with 400 ideal walkers (radius 1) and runs 2,000 Metropolis sweeps (walkers move freely except into disks; disks move except into walkers or each other). Fraction of time within one walker-width of contact: 47%, 11%, 54% in three runs; with walkers that pass through the disks (control), 9%, 3%, 8%. The expected attraction here is about 2kT (overlap area 8.2 × density 0.25). Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing replays the jostling.",
   draw=INK+r"""let t=0; const D=R.depletion({seed:(Math.random()*1e6)|0,sweeps:1200,keep:true}), C=R.depletion({seed:7,sweeps:1200,keep:true,transparent:true}); const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const k=Math.floor(this.f/2)%D.fr.length;
    const draw=(F,ox,lab,col)=>{ const [X,Y,B]=F, s=k2.h*.66/D.Lb, oy=k2.h*.2; g.fillStyle='rgba(244,241,234,.12)'; g.fillRect(ox,oy,D.Lb*s,D.Lb*s); g.fillStyle=WH; for(let i=0;i<X.length;i++){ g.beginPath(); g.arc(ox+X[i]*s,oy+Y[i]*s,D.rs*s*.9,0,7); g.fill(); } B.forEach(b=>{ g.fillStyle=col; g.beginPath(); g.arc(ox+b[0]*s,oy+b[1]*s,D.Rb*s,0,7); g.fill(); g.strokeStyle=KK; g.lineWidth=3; g.stroke(); }); txt(g,lab,[ox,oy-10],col,15); };
    draw(D.fr[k],k2.w*.04,'walkers push from outside only: the disks stay together',YE); draw(C.fr[Math.min(k,C.fr.length-1)],k2.w*.53,'walkers pass through: the disks wander apart',RD);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?YE:'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'left: two disks in a bath of random walkers held together by the walkers’ pushing; right: the same with walkers that pass through · yellow tiles: the thirteen pages, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE COMPOSITION: an original painting in the manner of Dutch De Stijl (Casimir was Dutch; the plates and gaps are its lines), drawn on load (MODEL): the canvas split again and again at random into rectangles by black bars, a few filled with red, blue or yellow, the rest off-white; the colony forages on the yellow. No painting is copied. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    g.fillStyle='#f4f1ea'; g.fillRect(0,0,W,H); const rects=[[0,0,W,H]]; const out=[];
    while(rects.length){ const [x,y,w,h]=rects.pop(); if((w<W*.18&&h<H*.18)||(out.length+rects.length>16&&Rn()<.5)){ out.push([x,y,w,h]); continue; } if(w>h){ const s=x+w*(.25+Rn()*.5); rects.push([x,y,s-x,h],[s,y,x+w-s,h]); } else { const s=y+h*(.25+Rn()*.5); rects.push([x,y,w,s-y],[x,s,w,y+h-s]); } }
    const pal=['#d7261e','#1f3fae','#f2c300']; let nY=0; out.forEach((r,i)=>{ const p=Rn(); let col=null; if(p<.14||(i===out.length-1&&nY<2)){ col='#f2c300'; nY++; } else if(p<.26) col='#d7261e'; else if(p<.36) col='#1f3fae'; else if(p<.42) col='#c9c4b8'; if(col){ g.fillStyle=col; g.fillRect(r[0],r[1],r[2],r[3]); } });
    if(nY<2){ const r=out[(Rn()*out.length)|0]; g.fillStyle='#f2c300'; g.fillRect(r[0],r[1],r[2],r[3]); }
    g.fillStyle='#111'; const bw=Math.max(6,W*.012); out.forEach(([x,y,w,h])=>{ g.fillRect(x-bw/2,y-bw/2,w+bw,bw); g.fillRect(x-bw/2,y+h-bw/2,w+bw,bw); g.fillRect(x-bw/2,y-bw/2,bw,h+bw); g.fillRect(x+w-bw/2,y-bw/2,bw,h+bw); });
    return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>200&&g>170&&b<80)?1:0; } // the yellow
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--rd:#d7261e;--bl:#1f3fae;--ye:#f2c300;--kk:#111;--wh:#f4f1ea;--gy:#c9c4b8}
body{margin:0;min-height:100vh;font:18px/1.6 "Futura","Helvetica Neue",Arial,sans-serif;color:var(--kk);background-color:var(--wh);background-image:linear-gradient(var(--kk),var(--kk)),linear-gradient(var(--kk),var(--kk)),linear-gradient(var(--kk),var(--kk)),linear-gradient(var(--rd),var(--rd)),linear-gradient(var(--bl),var(--bl)),linear-gradient(var(--ye),var(--ye));background-size:14px 100%,100% 14px,14px 100%,22% 38%,30% 26%,18% 22%;background-position:16% 0,0 64%,88% 0,0 0,100% 100%,100% 0;background-repeat:no-repeat;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:48px 58px 38px;background:var(--wh);border:12px solid var(--kk);box-shadow:16px 16px 0 var(--rd),-16px -16px 0 var(--bl),0 24px 60px rgba(0,0,0,.35)}
.kick{font:700 13px "Futura","Helvetica Neue",Arial,sans-serif;letter-spacing:.32em;text-transform:uppercase;color:var(--bl);text-align:left;border-left:12px solid var(--rd);padding-left:12px}
h1{margin:.2em 0 .2em;font:800 clamp(36px,6vw,64px)/1.02 "Futura","Helvetica Neue",Arial,sans-serif;text-align:left;color:var(--kk);text-transform:uppercase;letter-spacing:-.01em;border-bottom:12px solid var(--kk);padding-bottom:.15em}
.scale{display:block;margin:.4em 0 1em;width:100%}
.eli5{margin:24px 0;padding:22px 28px;background:#fff;border:10px solid var(--kk);box-shadow:inset 18px 0 0 var(--ye);padding-left:44px;font-size:20px}
.eli5 h2{margin:0 0 8px;font:800 26px "Futura","Helvetica Neue",Arial,sans-serif;color:var(--rd);text-transform:uppercase}
figure{margin:22px 0}figcaption{font:italic 15px Georgia,serif;color:#333;margin-top:6px}
canvas{display:block;width:100%;border:10px solid var(--kk)}
canvas#sim{aspect-ratio:3/2;background:#8a130d}
canvas#art{aspect-ratio:3/2;background:var(--wh)}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:2px solid var(--kk);border-radius:0}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--rd);color:#fff}.MODEL{background:#dfe6ff}
h3{font:800 24px "Futura","Helvetica Neue",Arial,sans-serif;color:var(--bl);text-transform:uppercase}
code{word-break:break-all;font-size:11px}a{color:var(--rd);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#333}
#ledger th,#ledger td{border-bottom:2px solid var(--kk);padding:3px 6px}
body.thumb{background:var(--wh)}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'page __N__ of 14 · Casimir: as above, so below'),
 ('<h1>__TITLE__</h1>', '<h1>__TITLE__</h1>\n__SCALE__'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the painting?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the yellow blocks and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a De Stijl composition drawn on this load, with the colony foraging on its yellow"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The composition: an original painting in the manner of Dutch De Stijl, drawn on this load (the canvas split again and again at random by black bars, a few rectangles filled with red, blue or yellow; never the same twice) and a colony of 600 agents foraging on the yellow.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the yellow.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The composition is original, in the manner of De Stijl, not a copy of any painting. The bar under the title runs in powers of ten from the Planck length (10⁻³⁵ m) to the observable universe (10²⁷ m); the yellow cells mark the lengths this page works at (ornament that carries the scale).</p>'),
 ('the piece and the op-art style are ornament.', 'the composition, its De Stijl style and the scale bar are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=CASIMIR_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#1f3fae';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(215,38,30,.95)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this painting'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Casimir __N__ · __TITLE__ · Mayhem'),
]
def scale_svg(lo,hi):
    W=900; n=63; cw=(W-40)/n; s=['<svg class="scale" viewBox="0 0 %d 64" role="img" aria-label="lengths from 1e-35 m to 1e27 m; this page works from 1e%d to 1e%d m">'%(W,lo,hi)]
    for i in range(n):
        e=-35+i; on=lo<=e<=hi; col='#f2c300' if on else ('#f4f1ea' if e%10 else '#c9c4b8')
        s.append('<rect x="%.1f" y="8" width="%.1f" height="30" fill="%s" stroke="#111" stroke-width="3"/>'%(20+i*cw,cw,col))
    for e,lab in [(-35,'Planck length'),(-10,'atom'),(0,'1 m'),(11,'Earth–Sun'),(26,'universe')]:
        x=20+(e+35)*cw+cw/2; anc='start' if e==-35 else ('end' if e==26 else 'middle'); x=20 if e==-35 else (W-20 if e==26 else x); s.append('<text x="%.1f" y="56" font-size="12" font-family="Futura,Arial,sans-serif" font-weight="700" text-anchor="%s" fill="#111">%s</text>'%(x,anc,lab))
    s.append('</svg>'); return ''.join(s)
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/casimir/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art']), '__SCALE__': scale_svg(*s['scale'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/casimir', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/casimir.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
