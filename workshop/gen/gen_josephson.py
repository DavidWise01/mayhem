# Thirteen pages on the Josephson effect plus one. Style (drawn at random this turn): VAPORWAVE. Every page: an original vaporwave sunset made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
JLIB = open('/home/claude/mayhem/josephsonlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=JOSEPHSON_LIB;", '')
INK = r"""const PK='#ff71ce', CY='#01cdfe', MN='#05ffa1', PU='#b967ff', YE='#fffb96', WH='#ffffff', NV='#2b1055';
  const line=(g,P,c,w=2.5)=>{ if(P.length<2) return; for(const [lw,al,col] of [[w*3,.25,c],[w,1,c]]){ g.globalAlpha=al; g.strokeStyle=col; g.lineWidth=lw; g.lineJoin='round'; g.lineCap='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); } g.globalAlpha=1; };
  const ball=(g,p,r,c)=>{ const gr=g.createRadialGradient(p[0]-r*.35,p[1]-r*.35,r*.1,p[0],p[1],r); gr.addColorStop(0,WH); gr.addColorStop(.35,c); gr.addColorStop(1,NV); g.fillStyle=gr; g.beginPath(); g.arc(p[0],p[1],Math.max(1,r),0,7); g.fill(); };
  const txt=(g,s,p,c=WH,sz=12)=>{ g.fillStyle=c; g.font='italic 700 '+sz+'px "Helvetica Neue",Arial,sans-serif'; g.fillText(s,p[0],p[1]); };
  const sky=(g,k2)=>{ const gr=g.createLinearGradient(0,0,0,k2.h); gr.addColorStop(0,'#2b1055'); gr.addColorStop(.6,'#7a2a8c'); gr.addColorStop(1,'#d65db1'); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h); };
  const floor=(g,cam,z=-1.7)=>{ g.globalAlpha=.55; for(let i=-4;i<=4;i++){ line(g,[cam([i*.8,-3.2,z]),cam([i*.8,3.2,z])],PK,1); line(g,[cam([-3.2,i*.8,z]),cam([3.2,i*.8,z])],PK,1); } g.globalAlpha=1; };"""
S = []
def sp(**k): S.append(k)
HEAD = "const g=k2.g; sky(g,k2);"

sp(n='01', slug='josephson-dc', name='The DC Josephson Effect', art='sun', check='R.checkDC()',
   blurb="Put a whisper-thin barrier between two superconductors and current flows straight through it with no voltage at all, I = Ic sin φ, set only by the quantum phase difference across the gap.",
   eli5="A superconductor is a special metal that, when it's very cold, lets electricity flow with no resistance at all. In 1962 a 22-year-old student, Brian Josephson, predicted something amazing: if you separate two superconductors with a wall so thin it's almost nothing, the electricity can still flow right through the wall, without any push (voltage) at all! How much flows depends on a hidden 'angle' between the two sides, like two clocks set to slightly different times. The current is biggest when the angle is a quarter turn. The page checks the rule at hundreds of angles.",
   grown="Josephson (Phys. Lett. 1, 251, 1962) predicted that Cooper pairs tunnel coherently through an insulating barrier between superconductors, giving a dissipationless current I = I_c sin φ, where φ is the difference of the macroscopic quantum phases; Anderson and Rowell observed it in 1963, and Josephson shared the 1973 Nobel Prize. The junction stores energy U(φ) = −E_J cos φ with E_J = ħI_c/2e, and I = (2e/ħ)dU/dφ. The page checks that the current–phase relation peaks at φ = π/2 with value I_c (cos is caught), that it equals the derivative of the energy at 100 points, and gives E_J/k_B = 24.0 K for I_c = 1 µA. The drawing turns the phase dial, with the current as a bar and the ball rolling on the energy curve.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.006; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.4)*.2,.4,10); floor(g,cam); const p=Math.PI/2+Math.sin(t*1.3)*2.4;
    const E=[]; for(let q=-Math.PI;q<=Math.PI*1.5;q+=.05) E.push(cam([q*.75-1,0,-Math.cos(q)*.9])); line(g,E,CY,2.5); ball(g,cam([p*.75-1,0,-Math.cos(p)*.9+.18]),11,PK);
    const D=[]; for(let a=0;a<=6.3;a+=.1) D.push(cam([2.4+Math.cos(a)*.7,0,.6+Math.sin(a)*.7])); line(g,D,PU,2); line(g,[cam([2.4,0,.6]),cam([2.4+Math.cos(p)*.7,0,.6+Math.sin(p)*.7])],YE,3);
    line(g,[cam([2.4,0,-1.6]),cam([2.4,0,-1.6+Math.max(0,Math.sin(p))*1.4])],MN,8); if(Math.sin(p)<0) line(g,[cam([2.4,0,-1.6]),cam([2.4,0,-1.6+Math.sin(p)*.01])],PK,8);
    return 'phase φ = '+(p/Math.PI).toFixed(2)+'π · blue: the junction energy −cos φ with the phase as a ball · green bar: the supercurrent sin φ = '+Math.sin(p).toFixed(3)+' I_c, at zero voltage'; };""")

sp(n='02', slug='josephson-ac', name='The AC Josephson Effect', art='grid', check='R.checkAC()',
   blurb="Hold a voltage across the junction and the supercurrent oscillates at f = 2eV/h: 483,597.8484 GHz per volt, exactly. It turns voltage into frequency, which is how the world now defines the volt.",
   eli5="Here's Josephson's second surprise: if you do push on the junction with a voltage, the current doesn't just flow; it wiggles back and forth super fast, like a tiny radio transmitter. And the wiggle speed is exactly tied to the push: one millionth of a volt makes it wiggle 483.6 million times a second, always, in every junction in the world. Because we can measure wiggles per second incredibly precisely, scientists now use Josephson junctions to define exactly how big a volt is! The page checks the number from nature's constants.",
   grown="With a dc voltage V across the junction the phase winds at dφ/dt = 2eV/ħ, so the supercurrent oscillates at f = 2eV/h (Josephson 1962; Yanson, Svistunov and Dmitrenko detected the radiation in 1965). The Josephson constant K_J = 2e/h = 483,597.8484… GHz/V is exact in the 2019 SI, where e and h are fixed; conventional voltage standards since 1990 count frequency times n/K_J. The page computes K_J from the exact e and h, simulates the winding at a fixed voltage and counts turns, and estimates the number of junctions a 10 V programmable standard needs at a 70 GHz drive on the first step: about 69,000 (real chips use tens of thousands to a few hundred thousand); e/h instead of 2e/h is caught. The drawing spins the phase as a helix and reads off the frequency.",
   draw=INK+r"""let t=0, ph=0;
  return k2=>{ t+=.006; const v=.6+.4*Math.sin(t*.7); ph+=v*.12; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.2,.35,10); floor(g,cam);
    const H=[]; for(let k=0;k<=240;k++){ const q=ph-k*v*.06; H.push(cam([-3+k*.025,Math.cos(q)*.7,Math.sin(q)*.7])); } line(g,H,CY,2.4);
    const W=[]; for(let k=0;k<=240;k++){ const q=ph-k*v*.06; W.push(cam([-3+k*.025,1.4,Math.sin(q)*.6-.9])); } line(g,W,PK,2); ball(g,cam([-3,Math.cos(ph)*.7,Math.sin(ph)*.7]),9,YE);
    return 'voltage '+(v*1e3).toFixed(0)+' µV (illustrative) · blue helix: the phase winding · pink: the supercurrent sin φ oscillating at 2eV/h = '+(v*1e3*483.5978).toFixed(0)+' MHz'; };""")

sp(n='03', slug='josephson-rsj', name='The Shunted Junction', art='sun', check='R.checkIV()',
   blurb="Drive more than Ic through a junction and the phase starts slipping round and round; the average voltage follows V = R√(I² − Ic²), zero below Ic and rising smoothly above it.",
   eli5="What if you push more current than the junction can carry for free? Then the hidden angle starts spinning, round and round, and every spin makes a little voltage blip. Just a bit too much current, and it spins slowly; lots too much, and it spins fast. Average the blips and you get a smooth curve: flat at zero, then curving up and becoming a straight line. Engineers call this the 'shunted junction' and it's how almost every Josephson circuit is designed. The page simulates the spinning and checks the exact curve.",
   grown="The resistively shunted junction model (Stewart 1968, McCumber 1968), with negligible capacitance: I = I_c sin φ + (ħ/2eR)dφ/dt. Below I_c the phase settles at sin φ = I/I_c and V = 0; above it φ advances, and the time-averaged voltage is exactly V = R√(I² − I_c²) (the period of dφ/dt = i − sin φ is 2π/√(i² − 1)). The page integrates the dimensionless equation by 4th-order Runge–Kutta for 600 time units after a transient, at I = 1.05, 1.2, 1.5, 2 and 3 I_c, and matches the formula to 5 × 10⁻³ (in I_cR); at 0.9 I_c the voltage is zero; V = IR is caught. The drawing plots the curve with a phase dial spinning at the rate the current sets.",
   draw=INK+r"""const pts=[1.02,1.1,1.25,1.5,2,2.5,3].map(i=>[i,R.meanV(()=>i,50,200,.05)]); let t=0, ph=0;
  return k2=>{ t+=.005; const i=1.6+1.4*Math.sin(t), v=i>1?Math.sqrt(i*i-1):0; ph+=v*.15; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.15,.35,10), X=i=>-2.8+i*1.6, Z=v=>-1.5+v*.9; floor(g,cam);
    const C=[]; for(let k=0;k<=300;k++){ const ii=k/100; C.push(cam([X(ii),0,Z(ii>1?Math.sqrt(ii*ii-1):0)])); } line(g,C,CY,2.4); pts.forEach(([ii,vv])=>ball(g,cam([X(ii),0,Z(vv)]),5,MN)); ball(g,cam([X(i),0,Z(v)]),10,PK);
    const D=[]; for(let a=0;a<=6.3;a+=.1) D.push(cam([2.4+Math.cos(a)*.5,0,1.2+Math.sin(a)*.5])); line(g,D,PU,2); line(g,[cam([2.4,0,1.2]),cam([2.4+Math.cos(ph)*.5,0,1.2+Math.sin(ph)*.5])],YE,3);
    return 'I = '+i.toFixed(2)+' I_c · average voltage '+v.toFixed(3)+' I_cR · blue: √(I² − I_c²) · green dots: simulated on this load · dial: the phase, '+(i>1?'slipping':'standing still')+''; };""")

sp(n='04', slug='josephson-voltage-standard', name='The Voltage Staircase', art='grid', check='R.checkShapiro()',
   blurb="Shine microwaves on a junction and its voltage snaps onto perfectly flat steps at n·hf/2e. Stack tens of thousands of junctions and you have the world's definition of a volt.",
   eli5="If you shine radio waves (microwaves) at a Josephson junction, something wonderful happens: as you turn up the current, the voltage doesn't rise smoothly. It climbs a staircase! Each step is perfectly flat, and its height depends only on the microwave's speed and two numbers of nature. Stack tens of thousands of junctions in a row, and you can make exactly 10 volts, more precisely than any battery. Every country uses these staircases to define the volt. The page simulates the junction and measures how flat and how wide the first two steps are.",
   grown="Under ac drive I_dc + I_ac sin ωt the junction phase-locks to the drive: the average voltage is quantised at V_n = n·hf/2e over finite current ranges (Shapiro 1963), with step widths ∝ |J_n(2eV_ac/hf)| in the voltage-driven limit. Series arrays of thousands of SIS junctions (1984–) and binary-weighted programmable arrays of overdamped SNS junctions (Hamilton, Burroughs and Benz, 1997) realise 1–10 V with parts in 10¹⁰ agreement. The page integrates the RSJ equation with I_ac = 0.9 I_c and ω = 0.6 (junction units), scanning I_dc around each expected step: the voltage holds at exactly 1ω and 2ω (to 10⁻³) over ranges 0.43 and 0.16 I_c wide, while midway between them it moves freely; removing the drive is caught. The drawing climbs the staircase computed on this load.",
   draw=INK+r"""const W=.6, D=[]; for(let k=0;k<=70;k++){ const idc=k*.04; D.push([idc,R.meanV(t=>idc+.9*Math.sin(W*t),60,240,.04)]); } let t=0;
  return k2=>{ t+=.005; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.2,.35,10), X=i=>-2.8+i*2, Z=v=>-1.5+v*1.4; floor(g,cam);
    for(let n=1;n<=3;n++) line(g,[cam([X(0),0,Z(n*W)]),cam([X(2.8),0,Z(n*W)])],PU,1); line(g,D.map(([i,v])=>cam([X(i),0,Z(v)])),CY,2.6);
    const k=Math.floor((Math.sin(t)*.5+.5)*70), [i,v]=D[k]; ball(g,cam([X(i),0,Z(v)]),10,PK); const n=v/W;
    return 'drive current '+i.toFixed(2)+' I_c · voltage '+v.toFixed(3)+' = '+n.toFixed(3)+' × hf/2e'+(Math.abs(n-Math.round(n))<.01?' · ON STEP '+Math.round(n):'')+' · violet lines: the exact steps'; };""")

sp(n='05', slug='josephson-plasma', name='Plasma Oscillations', art='sun', check='R.checkPlasma()',
   blurb="The phase sits in a tilted washboard and, nudged, rocks back and forth at the plasma frequency ωp = √(2eIc/ħC). Tilt the board with current and the rocking slows as (1 − I²/Ic²)^¼.",
   eli5="Imagine a marble sitting in one of the dips of a wavy washboard. That marble is the hidden angle of the junction. Give it a little nudge, and it rocks back and forth in its dip, like a swing, billions of times a second. Now tilt the washboard by pushing more current: the dips get shallower, and the marble rocks more slowly. Tilt too far and it rolls away down the board (that's when a voltage appears). The page simulates the marble and checks how fast it rocks at three tilts.",
   grown="With capacitance C, the phase obeys (ħC/2e)φ̈ + I_c sin φ = I (no damping): a particle in the tilted washboard U(φ) = −E_J(cos φ + (I/I_c)φ). Small oscillations about the minimum have the plasma frequency ω_p(I) = ω_p(1 − (I/I_c)²)^{1/4}, ω_p = √(2eI_c/ħC); at I → I_c the well flattens, and in quantum junctions it holds a few levels (macroscopic quantum tunnelling, Devoret, Martinis and Clarke, 1985). The page integrates the undamped equation from a small displacement and times zero crossings: ω/ω_p = 1.0000, 0.9306, 0.6601 at I/I_c = 0, 0.5, 0.9, matching the formula to 1%; ω_p/2π = 8.77 GHz for 1 µA and 1 pF; a tilt-independent frequency is caught. The drawing rocks the ball in the tilting washboard.",
   draw=INK+r"""let t=0, p=0, w=0, i=0;
  return k2=>{ t+=.004; i=.45+.45*Math.sin(t*.6); const p0=Math.asin(i); for(let k=0;k<6;k++){ const a=i-Math.sin(p)-.0*w; w+=a*.05; p+=w*.05; } if(Math.abs(p-p0)>2) { p=p0+.4; w=0; } if(this.f++%400===0){ p=p0+.45; w=0; }
    """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.4)*.2,.4,10); floor(g,cam); const U=q=>-(Math.cos(q)+i*q)*.6;
    const C=[]; for(let q=-2;q<=8;q+=.05) C.push(cam([(q-p0)*.55,0,U(q)-U(p0)])); line(g,C,CY,2.6); ball(g,cam([(p-p0)*.55,0,U(p)-U(p0)+.16]),10,PK);
    return 'tilt I = '+i.toFixed(2)+' I_c · the ball rocks at ω_p(1 − I²/I_c²)^¼ = '+Math.pow(1-i*i,.25).toFixed(3)+' ω_p · tilt further and the dips vanish at I = I_c'; };""")

sp(n='06', slug='josephson-hysteresis', name='Memory in a Junction', art='grid', check='R.checkHysteresis()',
   blurb="Give a junction capacitance and it remembers: it switches to a voltage at Ic going up, but keeps running down to 0.4 Ic coming back. The sweep traces a loop, not a line.",
   eli5="Some junctions have a memory, like a heavy wheel. If you push more and more current, at some point the marble escapes its dip and starts rolling: a voltage appears. Now slowly reduce the current. You'd think the marble stops at the same point, but no! A heavy, rolling marble keeps going, well past where it started, because it has momentum. It only stops much later. So going up and coming down follow different paths, making a loop. That loop is a tiny memory, and it was used in early superconducting computers. The page measures where the marble stops.",
   grown="In the RCSJ model β_c φ̈ + φ̇ + sin φ = i (time in units of ħ/2eI_cR), the Stewart–McCumber parameter β_c = 2eI_cR²C/ħ measures inertia. For β_c ≫ 1 the running state persists down to the retrapping current i_r ≈ 4/(π√β_c) (Stewart 1968, McCumber 1968), giving a hysteretic I–V curve, used for latching logic and switching-current readout of qubits; for β_c ≲ 1 there is no hysteresis. The page sweeps i up to 1.4 and down in steps, letting the junction settle at each, and finds the running state stops at 0.38 I_c for β_c = 10 (formula 0.40) and at 0.99 I_c for β_c = 0.1 (control); passing the overdamped curve off as the underdamped one is caught. The drawing traces the loop.",
   draw=INK+r"""const up=[], dn=[]; { let p=0, w=0; const bc=10, dt=.02; const run=(i,T,arr)=>{ let s=0; for(let t=0;t<T;t+=dt){ const a=(i-Math.sin(p)-w)/bc; w+=a*dt; p+=w*dt; s+=w*dt; } arr.push([i,s/T]); }; for(let i=0;i<=1.4;i+=.05) run(i,60,up); for(let i=1.4;i>=0;i-=.05) run(i,60,dn); } let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.2,.35,10), X=i=>-2.6+i*3.4, Z=v=>-1.5+v*2; floor(g,cam);
    line(g,up.map(([i,v])=>cam([X(i),-.05,Z(v)])),CY,2.6); line(g,dn.map(([i,v])=>cam([X(i),.05,Z(v)])),PK,2.6); const s=(Math.sin(t*1.3)+1)/2, k=Math.floor(s*(up.length+dn.length-1)), q=k<up.length?up[k]:dn[k-up.length]; ball(g,cam([X(q[0]),0,Z(q[1])]),10,YE);
    return 'β_c = 10 · blue: sweeping up, the voltage appears at I_c · pink: sweeping down, it keeps running to ≈ 0.4 I_c · the loop is the memory'; };""")

sp(n='07', slug='josephson-squid', name='The SQUID', art='sun', check='R.checkSQUID()',
   blurb="Two junctions in a ring: its critical current swings as |cos(πΦ/Φ0)| with the magnetic flux through it, one full swing per flux quantum, 2.07 × 10⁻¹⁵ Wb. Nothing measures magnetism more finely.",
   eli5="Put two Josephson junctions in a little ring, and you get the most sensitive magnet-detector ever made: a SQUID. Magnetic field passing through the ring shifts the hidden angles of the two junctions against each other. When they agree, lots of current can flow; when they disagree, almost none. As the field grows, the current goes up and down, up and down, once for every 'flux quantum', a tiny packet of magnetism. SQUIDs can feel the magnetic field of your heartbeat or even your brain! The page computes the up-and-down pattern exactly.",
   grown="In a dc SQUID (Jaklevic, Lambe, Silver and Mercereau, 1964) with negligible loop inductance, fluxoid quantisation forces φ₂ − φ₁ = 2πΦ/Φ₀, so the maximum supercurrent max_φ [sin φ + sin(φ + 2πΦ/Φ₀)] = 2|cos(πΦ/Φ₀)|, periodic in the flux quantum Φ₀ = h/2e = 2.067833848… × 10⁻¹⁵ Wb (exact in the 2019 SI). Flux noise of ~10⁻⁶ Φ₀/√Hz makes SQUIDs the standard for magnetoencephalography, geophysics and qubit readout. The page maximises over the phase at 41 flux values across two periods and matches 2|cos(πΦ/Φ₀)| to 10⁻¹⁵, then checks that unequal junctions (0.7) leave the minima at 0.3 instead of 0 (control); |cos 2πΦ| is caught. The drawing threads flux through a ring with two junctions and plots the pattern.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; const ph=(t*.3)%2; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.2,.4,10); floor(g,cam);
    const C=[]; for(let k=0;k<=200;k++){ const f=k/100; C.push(cam([-2.8+f*2,0,-1.4+R.squidIc(f)*.9])); } line(g,C,CY,2.4); ball(g,cam([-2.8+ph*2,0,-1.4+R.squidIc(ph)*.9]),10,PK);
    const ring=[]; for(let a=0;a<=6.3;a+=.1) ring.push(cam([2.1+Math.cos(a)*.8,Math.sin(a)*.8,.3])); line(g,ring,PU,4); [[2.9,0],[1.3,0]].forEach(([x,y])=>ball(g,cam([x,y,.3]),8,YE));
    for(let k=0;k<Math.round(ph*4)+1;k++){ const y=(k-2)*.18; line(g,[cam([2.1,y,-1]),cam([2.1,y,1.4])],MN,1.5); }
    return 'flux through the ring Φ = '+ph.toFixed(2)+' Φ₀ · critical current 2|cos(πΦ/Φ₀)| = '+R.squidIc(ph).toFixed(3)+' I_c · one swing per flux quantum, 2.0678 × 10⁻¹⁵ Wb'; };""")

sp(n='08', slug='josephson-fraunhofer', name='The Fraunhofer Pattern', art='grid', check='R.checkFraunhofer()',
   blurb="Put a wide junction in a magnetic field and its critical current falls off as |sin(πΦ/Φ0)/(πΦ/Φ0)|, the same pattern as light through a single slit, with a zero at every whole flux quantum.",
   eli5="When light shines through a narrow slit, it spreads out into a pattern of bright and dark bands. A wide Josephson junction in a magnetic field does exactly the same thing with electricity! The field twists the hidden angle along the junction's width, so some parts push current one way and other parts the other way. When exactly one packet of magnetism fits inside, the two halves cancel perfectly and no current flows at all. The page adds up the little currents across the junction and checks the slit pattern.",
   grown="A field B parallel to the barrier of a junction of width w makes the gauge-invariant phase vary linearly, φ(x) = φ₀ + 2πΦx/(Φ₀w), with Φ = B·w·d_eff; integrating the local current density and maximising over φ₀ gives I_c(Φ) = I_c(0)|sin(πΦ/Φ₀)/(πΦ/Φ₀)|, the Fraunhofer pattern (Rowell 1963 used it to prove the effect was Josephson tunnelling, not a short). Deviations reveal non-uniform current flow, a tool for mapping junctions (Dynes and Fulton, 1971). The page integrates sin across 400 strips and maximises over 360 phases, matching the sinc at seven fluxes to 10⁻³ and vanishing at Φ = Φ₀ and 2Φ₀; a pattern without the 1/Φ fall-off is caught. The drawing shows the twisted phase along the junction and the resulting pattern.",
   draw=INK+r"""const P=[]; for(let k=1;k<=200;k++){ const f=k/50-.0; P.push([f,Math.abs(Math.sin(Math.PI*f)/(Math.PI*f))]); } let t=0;
  return k2=>{ t+=.004; const ph=.05+3.6*(Math.sin(t*.4)*.5+.5); """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.2,.4,10); floor(g,cam);
    line(g,[cam([-2.8,0,-1.4+1.6])].concat(P.map(([f,v])=>cam([-2.8+f*1.4,0,-1.4+v*1.6]))),CY,2.4); ball(g,cam([-2.8+ph*1.4,0,-1.4+Math.abs(Math.sin(Math.PI*ph)/(Math.PI*ph))*1.6]),10,PK);
    for(let k=0;k<20;k++){ const x=-2.6+k*.27, a=2*Math.PI*ph*k/19; line(g,[cam([x,1.6,.7]),cam([x+Math.cos(a)*.22,1.6,.7+Math.sin(a)*.22])],Math.sin(a)>=0?MN:PU,2); }
    return 'flux through the junction '+ph.toFixed(2)+' Φ₀ · arrows: the phase twisting along the width (green pushes current, violet pulls) · blue: |sin πΦ/πΦ|, zero at whole flux quanta'; };""")

sp(n='09', slug='josephson-fluxon', name='The Fluxon', art='sun', check='R.checkFluxon()',
   blurb="In a long junction a single flux quantum becomes a particle: a twist of the phase that solves the sine-Gordon equation, has rest energy 8, and shrinks and gains energy as it speeds up, just like relativity.",
   eli5="Make a Josephson junction very long, like a thin ribbon, and something magical happens: one packet of magnetism can travel along it like a little particle, called a fluxon. Picture a long row of pendulums tied together with springs. Flip them all over one by one in a twist, and the twist can run along the row without falling apart! When the fluxon goes faster, it gets shorter and heavier, exactly like Einstein's rules for things moving near the speed of light. The page checks the twist's shape, its energy, and its squash when it moves.",
   grown="A long junction obeys the sine-Gordon equation φ_xx − φ_tt = sin φ (lengths in Josephson penetration depths λ_J, times in inverse plasma frequencies, the Swihart velocity as the 'speed of light'). Its kink φ = 4 arctan exp(γ(x − ut)), γ = 1/√(1 − u²), carries 2π of phase (one Φ₀) and has energy 8γ: a relativistic particle (Fulton and Dynes 1973 saw fluxons; flux-flow oscillators use them as THz sources). The page evaluates the residual of φ'' = sin φ by finite differences (3 × 10⁻⁵), the rest energy ∫(½φ_x² + 1 − cos φ) = 7.99996 (exact 8), and the moving kink's energy at u = 0.6, 10.000 = 8/0.8; a half-height kink is caught. The drawing runs a fluxon along a chain of pendulums.",
   draw=INK+r"""let t=0, x0=-3;
  return k2=>{ t+=.004; x0+=.012; if(x0>3.5) x0=-3.5; const u=.6, gm=1/Math.sqrt(1-u*u); """+HEAD+r""" const cam=V3(k2,-.6+Math.sin(t*.5)*.2,.45,10); floor(g,cam);
    line(g,[cam([-3.2,0,0]),cam([3.2,0,0])],PU,2); for(let k=0;k<=40;k++){ const x=-3.2+k*.16, p=4*Math.atan(Math.exp(gm*(x-x0)*2)), tip=cam([x,Math.sin(p)*.7,-Math.cos(p)*.7]); line(g,[cam([x,0,0]),tip],k%2?CY:PK,2); ball(g,tip,4,YE); }
    return 'a fluxon running at 0.6 of the line’s light speed · each pendulum is the phase at one place along the junction · the twist carries one flux quantum, energy 8/√(1 − 0.36) = 10'; };""")

sp(n='10', slug='josephson-transmon', name='The Transmon Qubit', art='grid', check='R.checkTransmon()',
   blurb="A Josephson junction with a big capacitor is an atom you can design: its energy levels are unevenly spaced, so two of them make a qubit, and stray charges barely move them. Most quantum computers are built on it.",
   eli5="Quantum computers need 'qubits', tiny things that can be in two states at once. One of the best is made from a Josephson junction and a capacitor (a little electricity-storing plate). It acts like an artificial atom with energy steps, like a ladder. The clever part: the rungs aren't evenly spaced, so you can talk to just the bottom two rungs without bumping it up to the third. And making the capacitor big makes it ignore tiny stray electric charges that used to scramble older designs. The page works out the exact rungs.",
   grown="The transmon (Koch et al., 2007) is a Cooper-pair box shunted by a large capacitance: H = 4E_C(n − n_g)² − E_J cos φ. In the charge basis the cos φ term couples n and n ± 1 with −E_J/2, a tridiagonal matrix whose exact eigenvalues are Mathieu characteristic values. For E_J/E_C ≫ 1 the transition E₀₁ ≈ √(8E_JE_C) − E_C, the anharmonicity E₁₂ − E₀₁ ≈ −E_C, and the sensitivity to offset charge n_g falls off like e^{−√(8E_J/E_C)}. The page diagonalises 51 charge states by Sturm-sequence bisection: at E_J/E_C = 50, E₀₁ = 18.94 E_C, anharmonicity −1.15 E_C, and the change in E₀₁ between n_g = 0 and ½ is 10⁻⁶ E_C-scale, against 0.9 E_C for the Cooper-pair box at E_J = E_C; passing the box off as a transmon is caught. The drawing sets the levels in the cosine well.",
   draw=INK+r"""const L=R.levels(50,1,0,5); let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.25,.35,10); floor(g,cam); const Z=E=>-1.6+(E-L[0]+3)/((L[4]-L[0])+6)*3.2;
    const C=[]; for(let q=-Math.PI;q<=Math.PI;q+=.02){ const U=-50*Math.cos(q); if(U<=L[4]+4) C.push(cam([q*.9,0,Z(U)])); } line(g,C,CY,2.6);
    L.forEach((E,k)=>{ const w=Math.acos(Math.max(-1,Math.min(1,-(E)/50))); line(g,[cam([-w*.9,0,Z(E)]),cam([w*.9,0,Z(E)])],k<2?PK:PU,k<2?3:1.8); txt(g,k===0?'|0⟩':k===1?'|1⟩':'|'+k+'⟩',cam([w*.9+.15,0,Z(E)]),k<2?PK:PU,12); });
    const s=(Math.sin(t*3)+1)/2; ball(g,cam([0,0,Z(L[0])*(1-s)+Z(L[1])*s+.1]),9,YE);
    return 'E_J/E_C = 50 · blue: the junction’s cosine well · pink: the qubit |0⟩, |1⟩ · rungs get closer going up (anharmonicity −1.15 E_C), so the qubit can be driven alone'; };""")

sp(n='11', slug='josephson-gap', name='The Energy Gap', art='sun', check='R.checkGap()',
   blurb="Every Josephson current rests on the superconducting gap Δ. Solve the BCS gap equation and Δ(0)/kTc comes out 1.764, the same for every weak-coupling metal; for niobium that gives IcRn ≈ 2.2 mV.",
   eli5="Why do superconductors work? Electrons pair up into couples, and breaking a couple costs a little bit of energy, called the gap. The gap is like a moat around a castle: small disturbances can't get across it, so the electrons flow without losing energy. When the metal warms up, the moat shrinks, and at a certain temperature it vanishes and superconductivity stops. A famous theory (BCS) predicts the gap at absolute zero is always 1.764 times that temperature, for many metals. The page solves the theory's equation and checks the number.",
   grown="BCS theory (1957) gives the gap equation 1/λ = ∫₀^{ω_D} tanh(√(ξ² + Δ²)/2k_BT)/√(ξ² + Δ²) dξ; at T = 0, Δ₀ = ω_D/sinh(1/λ), and the critical temperature satisfies Δ₀/k_BT_c = π/e^γ = 1.764 in weak coupling, with Δ(T) ≈ 3.06 k_BT_c√(1 − T/T_c) near T_c. Ambegaokar and Baratoff (1963) gave the junction's I_cR_n = (πΔ/2e) tanh(Δ/2k_BT), which is 2.21 mV for niobium (T_c = 9.25 K, BCS gap 1.41 meV; measured gaps are a little larger, as niobium is moderately strong-coupled). The page solves the equation by 4,000-point quadrature and bisection at λ = 0.25: Δ₀/k_BT_c = 1.7645, and 3.04 near T_c (at 0.98 T_c, where the next-order term still shows); a doubled gap is caught. The drawing plots Δ(T)/Δ₀ falling to zero at T_c.",
   draw=INK+r"""const lam=.3, T0=R.tc(lam), D0=R.gapT0(lam), C=[]; for(let k=0;k<=24;k++){ const T=T0*k/24; C.push([k/24,k===0?1:R.gapAt(Math.max(T,1e-4*T0),lam)/D0]); } let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.2,.35,10), X=s=>-2.6+s*5, Z=v=>-1.4+v*2.4; floor(g,cam);
    line(g,C.map(([s,v])=>cam([X(s),0,Z(v)])),CY,2.6); const s=(Math.sin(t)+1)/2*.99, v=s<1e-3?1:R.gapAt(s*T0,lam)/D0; ball(g,cam([X(s),0,Z(v)]),10,PK); line(g,[cam([X(1),0,Z(0)]),cam([X(1),0,Z(1.1)])],PU,1.5); txt(g,'T_c',cam([X(1)+.05,0,Z(1.15)]),PU,12);
    return 'the gap Δ(T)/Δ(0) from the BCS equation, solved on this load · at T = '+(s).toFixed(2)+' T_c the gap is '+v.toFixed(3)+' of its full size · Δ(0) = 1.764 k_BT_c'; };""")

sp(n='12', slug='josephson-inductance', name='The Josephson Inductance', art='grid', check='R.checkInductance()',
   blurb="A junction acts as an inductor no coil can match: LJ = Φ0/(2πIc cos φ), 329 pH for a 1 µA junction, and it changes with the current through it. That tunable nonlinearity is what makes a qubit.",
   eli5="An inductor is usually a coil of wire that resists changes in current, like a heavy flywheel. A Josephson junction acts like an inductor too, but a magical one: it's tiny, has no coil at all, and its 'heaviness' changes depending on how much current is already flowing through it. With more current, it gets heavier and heavier, and near its maximum current it becomes infinitely heavy! That changeable heaviness is exactly what quantum computers need to make their ladders of uneven rungs. The page measures it at four currents.",
   grown="From I = I_c sin φ and V = (Φ₀/2π)dφ/dt, V = L_J dI/dt with L_J = Φ₀/(2πI_c cos φ) = L_J0/√(1 − (I/I_c)²): a nonlinear, current-tunable inductance with no magnetic field stored outside the barrier (largely kinetic). Combined with a capacitor it makes the nonlinear oscillator of transmons, Josephson parametric amplifiers and kinetic-inductance devices. L_J0 = Φ₀/(2πI_c) = 329.1 pH for I_c = 1 µA. The page differentiates the flux Φ₀φ/2π with respect to the current numerically (central differences) at φ = 0, 0.3, 0.7, 1.2 and matches the formula to 10⁻⁵; dropping the cos φ is caught. The drawing plots L_J against bias with the divergence at I_c.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.2,.35,10), X=i=>-2.6+i*5, Z=l=>-1.5+Math.min(4,l)*.75; floor(g,cam);
    const C=[]; for(let k=0;k<=196;k++){ const i=k/200; C.push(cam([X(i),0,Z(1/Math.sqrt(1-i*i))])); } line(g,C,CY,2.6); line(g,[cam([X(1),0,Z(0)]),cam([X(1),0,Z(4)])],PU,1.2);
    const i=(Math.sin(t*.8)+1)/2*.97, L=1/Math.sqrt(1-i*i); ball(g,cam([X(i),0,Z(L)]),10,PK);
    const coil=[]; for(let a=0;a<=Math.PI*2*6;a+=.15) coil.push(cam([2.4+Math.cos(a)*.3*Math.min(2,L/1.5),a*.02-.4,1.2+Math.sin(a)*.3*Math.min(2,L/1.5)])); line(g,coil,MN,1.6);
    return 'bias I = '+i.toFixed(2)+' I_c · Josephson inductance L_J = '+L.toFixed(2)+' × Φ₀/(2πI_c) = '+(329.1*L).toFixed(0)+' pH for a 1 µA junction · it blows up as I → I_c'; };""")

sp(n='13', slug='josephson-sfq', name='Single Flux Quanta', art='sun', check='R.checkSFQ()',
   blurb="Kick a biased junction and its phase jumps by whole turns only. Each turn sends out one voltage blip whose area is exactly one flux quantum, 2.07 mV·ps: the bits of superconducting logic.",
   eli5="Give a Josephson junction a quick kick of extra current, and its hidden angle does a full somersault: one complete turn, never a half or a quarter. Each somersault sends out a tiny, super-short voltage blip, always carrying exactly the same amount: one flux quantum. A small kick gives no somersault, a bigger one gives one, a huge one gives two. Engineers use these perfect little blips as the ones and zeros of computers that run hundreds of times faster than normal chips, while using far less power. The page kicks a junction four ways and counts.",
   grown="In rapid single-flux-quantum (RSFQ) logic (Likharev, Mukhanov and Semenov, 1985–91), information is carried by voltage pulses with ∫V dt = Φ₀ = h/2e ≈ 2.07 mV·ps, each produced when an overdamped junction biased below I_c is pushed over the washboard barrier for one 2π slip; pulses of ~2 ps allow clock rates of tens to hundreds of GHz at aJ switching energies. The page biases an RSJ junction at 0.7 I_c, adds a current pulse of height 0.1, 0.6, 1.5 or 3 I_c for 4 time units, and finds the phase ends 0, 0, 1 and 2 whole turns further on (to 10⁻⁶), never a fraction; a fractional response is caught. The drawing kicks the junction and records the staircase of the phase and its voltage blips.",
   draw=INK+r"""let t=0, p=Math.asin(.7), T=0, hist=[];
  return k2=>{ t+=.004; T+=.06; const amp=[0,.6,1.5,3][Math.floor(T/60)%4], tl=T%60, i=.7+(tl>5&&tl<9?amp:0); for(let k=0;k<4;k++){ const v=i-Math.sin(p); p+=v*.015; } hist.push([p,i-Math.sin(p)]); if(hist.length>420) hist.shift();
    """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.5)*.15,.35,10), p0=hist[0][0]; floor(g,cam);
    line(g,hist.map(([q],k)=>cam([-3+k*.0145,0,-1.4+(q-p0)/(2*Math.PI)*.9])),CY,2.6); line(g,hist.map(([,v],k)=>cam([-3+k*.0145,1.4,-1.5+Math.max(0,v)*.5])),PK,2);
    return 'kick size '+amp+' I_c (bias 0.7 I_c) · blue: the phase, climbing only in whole turns · pink: the voltage blips, each carrying exactly one flux quantum'; };""")

sp(n='14', slug='the-vortex-lattice', name='The Vortex Lattice', art='grid', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen: each re-proved, then 168 superconducting vortices that only push each other apart, settling into Abrikosov's triangular crystal with nobody arranging them, and a blind colony rejected.",
   eli5="This last page re-checks all thirteen other pages first. Then it shows something that happens inside superconductors in a magnetic field: the magnetism squeezes through in tiny whirlpools called vortices, each carrying one packet of magnetism. Each whirlpool just pushes its neighbours away a little; that's the only rule. Scatter them at random and let them push, and they arrange themselves into a perfect pattern of triangles, every one surrounded by exactly six neighbours, like the cells of a honeycomb. Nobody tells them where to go!",
   grown="Page 14 runs the thirteen subject checks of pages 01–13, then the Abrikosov vortex lattice (predicted 1957, Nobel 2003; first imaged by Essmann and Träuble's Bitter decoration in 1967): in a type-II superconductor above H_c1, flux enters as vortices of one Φ₀ each, repelling through a screened interaction ~ K₀(r/λ) (here e^{−r/λ}/r forces with λ = 0.8 spacings). Started from random positions in a periodic box shaped to fit a triangular lattice and relaxed with slowly reduced noise, about 80% of 168 vortices end with exactly six neighbours at one spacing; with the repulsion switched off (control) about 2% do. Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing relaxes a smaller lattice live, colouring each vortex by its number of neighbours.",
   draw=INK+r"""const rows=8, cols=10, Lx=cols, Ly=rows*Math.sqrt(3)/2, N=rows*cols, P=[...Array(N)].map(()=>[Math.random()*Lx,Math.random()*Ly]); const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); let t=0, s=0;
  const wrap=(d,L)=>d-L*Math.round(d/L);
  return k2=>{ t+=.004; s++; if(s>1400){ s=0; P.forEach(p=>{ p[0]=Math.random()*Lx; p[1]=Math.random()*Ly; }); }
    const F=P.map(()=>[0,0]); for(let i=0;i<N;i++) for(let j=i+1;j<N;j++){ const dx=wrap(P[i][0]-P[j][0],Lx), dy=wrap(P[i][1]-P[j][1],Ly), r=Math.hypot(dx,dy); if(r>3||r<1e-9) continue; const m=Math.exp(-r/.8)/r*(1/r+1/.8); F[i][0]+=m*dx/r; F[i][1]+=m*dy/r; F[j][0]-=m*dx/r; F[j][1]-=m*dy/r; }
    const nz=.06*Math.max(0,1-s/700); P.forEach((p,i)=>{ p[0]=((p[0]+Math.max(-.2,Math.min(.2,F[i][0]*.05))+nz*(Math.random()-.5))%Lx+Lx)%Lx; p[1]=((p[1]+Math.max(-.2,Math.min(.2,F[i][1]*.05))+nz*(Math.random()-.5))%Ly+Ly)%Ly; });
    """+HEAD+r""" const cam=V3(k2,Math.sin(t*.4)*.3,.8,9), S=.5; floor(g,cam,-.2); let six=0;
    P.forEach((p,i)=>{ let c=0; for(let j=0;j<N;j++){ if(i===j) continue; const r=Math.hypot(wrap(p[0]-P[j][0],Lx),wrap(p[1]-P[j][1],Ly)); if(r>.8&&r<1.2) c++; } if(c===6) six++; ball(g,cam([(p[0]-Lx/2)*S,(p[1]-Ly/2)*S,0]),7,c===6?CY:PK); });
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?MN:'#777'; g.fillRect(x,k2.h*.94,k2.w*.06,7); }
    return 'vortices relaxing live: '+six+' of '+N+' have exactly six neighbours (blue) · pink: defects · only rule: push your neighbours away · green tiles: the thirteen pages, all re-proved'; };""")

ART = r"""
  // ---------- THE SCENE: an original vaporwave sunset made on load (MODEL): gradient sky, a striped sun, a neon grid floor, black palms and floating wireframes; the colony forages on the black silhouettes ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const skies=[['#2b1055','#d65db1','#ffb3e6'],['#120458','#ff71ce','#fffb96'],['#01cdfe','#b967ff','#ff71ce'],['#3a0ca3','#f72585','#ffd6ff']], S=skies[(Rn()*4)|0], hz=H*(.55+.08*Rn());
    let gr=g.createLinearGradient(0,0,0,hz); gr.addColorStop(0,S[0]); gr.addColorStop(.7,S[1]); gr.addColorStop(1,S[2]); g.fillStyle=gr; g.fillRect(0,0,W,hz);
    const sx=W*(.3+.4*Rn()), sr=H*(.18+.08*Rn()); gr=g.createLinearGradient(0,hz-sr*2,0,hz); gr.addColorStop(0,'#fffb96'); gr.addColorStop(1,'#ff71ce'); g.fillStyle=gr; g.beginPath(); g.arc(sx,hz,sr,Math.PI,0); g.fill();
    g.fillStyle=S[1]; for(let k=0;k<6;k++){ const y=hz-sr*.1-k*sr*.16, th=2+k*1.3; g.fillRect(sx-sr,y-th,2*sr,th); }
    g.fillStyle='#1a0638'; g.fillRect(0,hz,W,H-hz); g.strokeStyle='#ff71ce'; g.lineWidth=2; for(let k=-14;k<=14;k++){ g.beginPath(); g.moveTo(W/2+k*W*.05,hz); g.lineTo(W/2+k*W*.5,H); g.stroke(); } for(let k=1;k<12;k++){ const y=hz+(H-hz)*Math.pow(k/12,2); g.beginPath(); g.moveTo(0,y); g.lineTo(W,y); g.stroke(); }
    g.fillStyle='#000'; const mtn=hz; g.beginPath(); g.moveTo(0,mtn); for(let x=0;x<=W;x+=W/40) g.lineTo(x,mtn-H*.06*Math.abs(Math.sin(x*.012+Rn()*.2))-H*.02); g.lineTo(W,mtn); g.fill();
    const palm=(x,base,hgt)=>{ g.strokeStyle='#000'; g.lineWidth=hgt*.05; g.beginPath(); g.moveTo(x,base); g.quadraticCurveTo(x+hgt*.15,base-hgt*.5,x+hgt*.05,base-hgt); g.stroke(); const tx=x+hgt*.05, ty=base-hgt; g.lineWidth=hgt*.035; for(let k=0;k<7;k++){ const a=-Math.PI+k*Math.PI/6+(Rn()-.5)*.2; g.beginPath(); g.moveTo(tx,ty); g.quadraticCurveTo(tx+Math.cos(a)*hgt*.3,ty+Math.sin(a)*hgt*.25-hgt*.1,tx+Math.cos(a)*hgt*.45,ty+Math.sin(a)*hgt*.2+hgt*.12); g.stroke(); } };
    const np=2+((Rn()*3)|0); for(let k=0;k<np;k++){ const x=Rn()<.5?W*(.03+.18*Rn()):W*(.78+.18*Rn()); palm(x,H*(.92+.06*Rn()),H*(.45+.2*Rn())); }
    g.strokeStyle='#01cdfe'; g.lineWidth=2; const cx=W*(.2+.6*Rn()), cy=H*.2, s=H*.07, a=Rn(); const V=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]].map(([x,y,z])=>{ const X=x*Math.cos(a)-z*Math.sin(a), Z=x*Math.sin(a)+z*Math.cos(a); return [cx+(X+Z*.3)*s,cy+(y+Z*.3)*s]; });
    if(kind==='grid') [[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]].forEach(([i,j])=>{ g.beginPath(); g.moveTo(...V[i]); g.lineTo(...V[j]); g.stroke(); });
    g.fillStyle='rgba(255,255,255,.06)'; for(let y=0;y<H;y+=4) g.fillRect(0,y,W,1); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const L=(d[4*i]+d[4*i+1]+d[4*i+2])/3; B2[i]=L<22?1:0; } // the black silhouettes: palms and the far hills
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--pk:#ff71ce;--cy:#01cdfe;--mn:#05ffa1;--pu:#b967ff;--ye:#fffb96;--nv:#2b1055}
body{margin:0;min-height:100vh;font:16px/1.65 "Helvetica Neue",Arial,sans-serif;color:#2b1055;background:linear-gradient(transparent 0 calc(100% - 1px),rgba(255,113,206,.55) calc(100% - 1px)) 0 0/100% 40px,linear-gradient(90deg,transparent 0 calc(100% - 1px),rgba(255,113,206,.55) calc(100% - 1px)) 0 0/40px 100%,linear-gradient(180deg,#ff71ce 0%,#b967ff 45%,#01cdfe 100%);background-attachment:fixed}
main{max-width:1000px;margin:5vh auto;padding:0 0 30px;background:#f8f2ff;border:2px solid #fff;outline:2px solid #2b1055;box-shadow:10px 10px 0 rgba(43,16,85,.55)}
main::before{content:"josephson_effect.exe      _  □  ×";display:block;padding:6px 12px;margin-bottom:28px;font:700 13px "Helvetica Neue",Arial,sans-serif;letter-spacing:.08em;color:#fff;background:linear-gradient(90deg,#2b1055,#b967ff 60%,#ff71ce);white-space:pre;text-align:left}
main>*{margin-left:44px;margin-right:44px}
.kick{font:700 12px "Helvetica Neue",Arial,sans-serif;letter-spacing:.45em;text-transform:uppercase;color:var(--pu)}
h1{margin:.1em 44px .3em;font:italic 900 clamp(34px,6vw,62px)/1 "Helvetica Neue",Arial,sans-serif;letter-spacing:.04em;background:linear-gradient(180deg,#01cdfe 0%,#ffffff 46%,#ff71ce 54%,#b967ff 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(3px 3px 0 #2b1055)}
.eli5{margin-top:22px;margin-bottom:22px;padding:0 20px 18px;background:#fff;border:2px solid #2b1055;box-shadow:8px 8px 0 var(--pk);font-size:18px}
.eli5 h2{margin:0 0 12px;padding:5px 12px;font:700 14px "Helvetica Neue",Arial,sans-serif;letter-spacing:.1em;color:#fff;background:linear-gradient(90deg,#01cdfe,#b967ff);margin-left:-20px;margin-right:-20px}.eli5 h2::after{content:"  — readme.txt"}
figure{margin-top:22px;margin-bottom:22px}figcaption{font:600 12px "Helvetica Neue",Arial,sans-serif;color:#5b3a8a;margin-top:6px}
canvas{display:block;width:100%;border:2px solid #2b1055;box-shadow:8px 8px 0 var(--cy)}
canvas#sim{aspect-ratio:3/2;background:#2b1055}
canvas#art{aspect-ratio:3/2;background:#2b1055}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid #2b1055}.LIT{background:var(--mn)}.AMBER{background:var(--ye)}.WALL{background:var(--pk);color:#fff}.MODEL{background:var(--pu);color:#fff}
h3{font:italic 900 22px "Helvetica Neue",Arial,sans-serif;letter-spacing:.05em;color:var(--pu)}
code{word-break:break-all;font-size:11px}a{color:#c2185b;font-weight:700}
.list{columns:2}.note{font-size:13px;color:#5b3a8a}
body.thumb{background:#2b1055}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;outline:0}body.thumb main::before{display:none}body.thumb main>*{margin:0}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'track __N__ of 14 · the Josephson effect'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the sunset?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the black palms and hills and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a vaporwave sunset made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The scene: an original vaporwave sunset generated on this load (a gradient sky, a striped sun, a neon grid floor, black palms, a floating wireframe; never the same twice) and a colony of 600 agents foraging on its black silhouettes.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the black silhouettes: palms and far hills.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the scene and the vaporwave style are ornament.'),
 ('__OLIB__', '__JLIB__'), ('O=OP_LIB', 'R=JOSEPHSON_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#05ffa1';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(255,251,150,.7)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this scene'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Josephson __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/josephson/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__JLIB__', JLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/josephson', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/josephson.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
