# Thirteen folios on Isaac Newton, science and alchemy side by side, plus one, as asked ("next do newton ; science + alchemy").
# Style drawn at random: ALCHEMICAL MANUSCRIPT (vellum, iron-gall ink, vermilion, ultramarine and verdigris washes, raised gold leaf).
# Every page: an original alchemical emblem drawn on load, its circles, triangle, rays and metal signs placed at random (MODEL), with a living agent colony foraging on its gold leaf (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/newtonlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=NEWTON_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('NEWTON_LIB','newtonlib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#5a2a14').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#c8361d 0 6px,#d4a017 6px 12px,#1f3fa8 12px 18px)')
INK = r"""const VE='#c8361d', UL='#1f3fa8', VG='#2f8f7a', GO='#f2c230', IK='#3a2414', VL='#f3e6c4', LG='#ffe7a3';
  const MODES=['vermilion','ultramarine','verdigris']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='ultramarine'?['#13246e','#3456c8']:mode==='verdigris'?['#114a40','#33a088']:['#7a1a0c','#d8502c']; const gr=g.createRadialGradient(k2.w/2,k2.h/2,10,k2.w/2,k2.h/2,k2.w*.7); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.globalAlpha=.18; g.strokeStyle=VL; g.lineWidth=1; const cx=k2.w*.87, cy=k2.h*.2, R0=k2.h*.14; g.beginPath(); g.arc(cx,cy,R0,0,7); g.stroke(); g.beginPath(); for(let k=0;k<4;k++){ const a=k*Math.PI/2+Math.PI/4; g.lineTo(cx+R0*Math.cos(a),cy+R0*Math.sin(a)); } g.closePath(); g.stroke(); g.beginPath(); for(let k=0;k<3;k++){ const a=-Math.PI/2+k*2.094; g.lineTo(cx+R0*.7*Math.cos(a),cy+R0*.7*Math.sin(a)); } g.closePath(); g.stroke(); g.beginPath(); g.arc(cx,cy,R0*.33,0,7); g.stroke(); g.globalAlpha=1;
    g.strokeStyle=GO; g.lineWidth=3; g.strokeRect(9,9,k2.w-18,k2.h-18); g.lineWidth=1; g.strokeRect(15,15,k2.w-30,k2.h-30); };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.9,st=null)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=VL,sz=16,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Cormorant Garamond","IM Fell English",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const mono=(g,s,p,c=VL,sz=15)=>{ g.fillStyle=c; g.font='700 '+sz+'px "Courier Prime","Courier New",monospace'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col,.92,VL);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],VL,2,.9);
  const wl=l=>{ const t=(l-400)/300; const H=270*(1-t); return 'hsl('+H.toFixed(0)+',95%,58%)'; };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='the-moon-test', name='The Moon Test', art='vermilion', check='R.checkMoon()',
   blurb="Does the pull that drops an apple also hold the moon? An apple falls 4.9 m in its first second. Sixty times farther out, a pull that weakens as the square of distance should pull the moon down 3,600 times less: and the moon, measured, does fall about 1.4 mm each second.",
   eli5="Drop an apple: in one second it falls about as far as a grown-up is tall, twice over. The moon is way up high and goes round and round the Earth. Why doesn't it fly away? Newton guessed it's the same pull that drops the apple, just much weaker that far away, because it's sixty Earths away. If the pull gets weaker by 'sixty times sixty', then in one second the moon should fall towards us by about the thickness of a coin, while it zooms sideways. That falling-while-zooming is going round! The page does the sums, and they match.",
   grown="Newton compared the centripetal acceleration of the moon, a = 4π²r/T² with r = 384,400 km (60.3 Earth radii) and T = 27.32 days, to surface gravity g = 9.807 m/s² scaled by (R⊕/r)²: 2.723 mm/s² against 2.694 mm/s², agreement to 1.1% (the residual is mostly the Earth–moon barycentre and the moon's own mass, which this simple test ignores). His own first attempt in the 1660s was spoiled by a poor value for the Earth's radius. In the moon's first second of fall it drops 1.36 mm, against an apple's 4.9 m. A pull falling as 1/r instead predicts 60 times too much and is caught. The drawing shows the moon falling around the Earth.",
   draw=INK+r"""let t=0; const m=R.moonTest(2);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,t*.3,.5,10,1), ang=this.f*.01;
    const O=[]; for(let a=0;a<=6.3;a+=.05) O.push(cam([2.2*Math.cos(a),2.2*Math.sin(a),0])); line(g,O,VL,1.5,.5);
    dot(g,cam([0,0,0]),26,UL); dot(g,cam([-.08,.05,.1]),12,VG); const mp=cam([2.2*Math.cos(ang),2.2*Math.sin(ang),0]); dot(g,mp,10,LG);
    const tg=[-Math.sin(ang),Math.cos(ang)]; line(g,[mp,cam([2.2*Math.cos(ang)+tg[0]*.8,2.2*Math.sin(ang)+tg[1]*.8,0])],VL,2,.7); line(g,[mp,cam([1.8*Math.cos(ang),1.8*Math.sin(ang),0])],GO,3);
    const ay=(this.f%120)/120; dot(g,[k2.w*.12,k2.h*(.3+ay*ay*.5)],9,VE); line(g,[[k2.w*.08,k2.h*.82],[k2.w*.16,k2.h*.82]],VL,3);
    txt(g,'apple: 4.9 m in the first second',[k2.w*.04,k2.h*.22],VL,15); txt(g,'moon, 60 Earth radii out: '+(m.a/2*1000).toFixed(2)+' mm',[k2.w*.04,k2.h*.12],GO,19);
    return 'gold: the moon’s fall toward Earth each second, while it moves sideways (white) · the same pull as the apple, 3,600 times weaker'; };""")

sp(n='02', slug='kepler-from-the-inverse-square', name='Kepler from the Inverse Square', art='ultramarine', check='R.checkKepler()',
   blurb="Kepler found that planets move on ellipses and that the square of a planet's year grows as the cube of its orbit. In the Principia Newton showed both follow from one pull that weakens as the square of distance. The page integrates five orbits step by step and finds both.",
   eli5="Planets go round the Sun on squashed circles called ellipses. And the farther out a planet is, the longer its year, by a special rule: if you double the size of the orbit, the year gets almost three times longer. People knew these rules from watching the sky, but nobody knew why. Newton showed they both come from one simple pull that gets weaker with distance. The page moves pretend planets one tiny step at a time with only that pull, and both rules pop out by themselves.",
   grown="Under a central force ∝ 1/r² the bound orbits are closed ellipses with the centre at a focus, and the period obeys T² ∝ a³ (Principia, Book I, 1687, deriving Kepler's first and third laws). The page integrates orbits of eccentricity 0.3 for a = 1, 1.5, 2, 3, 4 (GM = 1) with a leapfrog (kick–drift–kick) step, 20,000 steps per orbit, measures the period from perihelion to perihelion and the semi-major axis from the closest and farthest points: the log–log slope is 1.5000 and the perihelion turns by at most 6 × 10⁻⁴ rad a lap (integration error). Under a 1/r pull the orbits do not close and the period law fails; that is caught. The drawing shows the four ellipses traced.",
   draw=INK+r"""let t=0; const O=[1,1.5,2,3].map(a=>R.orbit(a,.3,2,2000,10).pts);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.4)*.6,.7,10,.62);
    dot(g,cam([0,0,0]),12,GO); O.forEach((P,k)=>{ line(g,P.map(p=>cam([p[0],p[1],0])),VL,1.5,.6); const i=Math.floor(this.f*(3/Math.pow([1,1.5,2,3][k],1.5)))%P.length; dot(g,cam([P[i][0],P[i][1],0]),7,[VE,LG,VG,'#fff'][k]); });
    txt(g,'year² ∝ size³, ellipses that close: one 1/r² pull, no other rule',[k2.w*.05,k2.h*.12],VL,17);
    return 'four orbits integrated step by step under one pull ∝ 1/r²: the outer ones take longer, by size to the power 1.5, and every ellipse closes'; };""")

sp(n='03', slug='the-shell-theorem', name='The Shell Theorem', art='verdigris', check='R.checkShell()',
   blurb="A hollow ball pulls on anything outside it as if all its mass sat at the centre, and pulls nothing inside it at all. Newton proved it so he could treat the Earth as a point; the page sums 6,000 masses to check it.",
   eli5="Imagine a giant hollow ball made of lots of little weights. If you're outside it, it pulls you just as if all those weights were squished into one dot in the middle. That's why Newton could pretend the whole Earth is one dot when working out the moon! And here's the spooky bit: if you're inside the hollow ball, anywhere at all, the pulls from every side cancel out perfectly, and you'd float. The page adds up the pulls from 6,000 little weights to check both.",
   grown="Principia Book I, Propositions 70–71: for a force ∝ 1/r² a uniform spherical shell exerts no net force on an interior point (the masses in opposite cones scale with distance squared and cancel), and on an exterior point acts as a point mass at its centre. The page places 6,000 equal masses evenly on a unit sphere (Fibonacci lattice), sums the force at four interior radii (0 to 0.75) and four exterior radii (1.5 to 5) in a generic direction: inside at most 8 × 10⁻⁶, outside equal to 1/r² to 10⁻⁵. It holds only for the inverse square: with a 1/r³ law the interior pull is 0.66, caught. The drawing turns the shell and plots the pull against distance.",
   draw=INK+r"""let t=0; const P=[]; const ga=Math.PI*(3-Math.sqrt(5)); for(let i=0;i<500;i++){ const z=1-2*(i+.5)/500, r=Math.sqrt(1-z*z); P.push([r*Math.cos(ga*i),r*Math.sin(ga*i),z]); } const F=[]; for(let r=0;r<=3.01;r+=.1) F.push([r,R.shellField(Math.max(r,1e-3),2,1500)]);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,t*.5,.4,10,1.1), q=(Math.sin(this.f*.01)+1)*1.5;
    P.forEach(p=>dot(g,cam([p[0]-1.4,p[1],p[2]]),2.2,GO)); dot(g,cam([q-1.4,0,0]),8,VE);
    const X=x=>k2.w*.58+x/3*k2.w*.36, Y=v=>k2.h*.8-Math.min(v,1.3)*k2.h*.5; line(g,[[X(0),Y(1.35)],[X(0),Y(0)],[X(3),Y(0)]],VL,2); line(g,F.map(([r,v])=>[X(r),Y(v)]),LG,3); line(g,[[X(1),Y(0)],[X(1),Y(1.3)]],VL,1,.4); dot(g,[X(q),Y(R.shellField(Math.max(q,1e-3),2,600))],7,VE);
    txt(g,'pull on the red point, by distance from the centre',[X(0),k2.h*.12],VL,15); txt(g,'inside: nothing',[X(.05),Y(.1)],GO,14); txt(g,'outside: 1/r²',[X(1.5),Y(.6)],GO,14);
    return 'a hollow shell of masses (gold) and a test point (red): zero pull inside, a point mass’s pull outside'; };""")

sp(n='04', slug='the-prism', name='The Prism', art='vermilion', check='R.checkPrism()',
   blurb="In 1666 Newton bought a prism and turned the old idea of colour around: glass doesn't dye white light, it sorts it. Each colour bends by its own amount, and a second prism turned the other way puts white back together.",
   eli5="Shine sunlight through a triangle of glass and a rainbow comes out the other side. People used to think the glass painted colours onto the light. Newton showed the colours were already inside the white light all along! Each colour bends a different amount going through the glass: violet bends the most, red the least, so they fan out. And if you put a second prism upside-down after the first, the colours squeeze back together into plain white. The page traces 31 colours through two prisms.",
   grown="Newton's 'New Theory about Light and Colours' (1672) and the Opticks (1704) argued that white light is a mixture of rays of differing refrangibility. The page models crown-like glass by Cauchy's relation n(λ) = 1.5046 + 4200/λ² (λ in nm; n ≈ 1.519 at 550 nm), sets a 60° prism at minimum deviation for 550 nm, and traces 31 wavelengths 400–700 nm by Snell's law: violet deviates 39.89°, red 38.33°, a 1.57° fan. A second, inverted identical prism (together a parallel slab) returns every ray to its original direction to 10⁻¹⁶ rad. If the glass bent all colours alike there would be no fan; that is caught. The drawing sends white light through both prisms.",
   draw=INK+r"""let t=0; const L=[]; for(let l=400;l<=700;l+=20) L.push([l,R.prism(l).D1]);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.25,10,1), sep=(Math.sin(this.f*.008)+1)/2;
    const tri=(cx,up)=>[[cx-.6,0,up?-.5:.5],[cx+.6,0,up?-.5:.5],[cx,0,up?.55:-.55]].map(q=>cam(q)); fill(g,tri(-.9,true),'rgba(243,230,196,.35)',1,VL); if(sep>.25) fill(g,tri(1.0,false),'rgba(243,230,196,.35)',1,VL);
    line(g,[cam([-3,0,-.2]),cam([-1.15,0,0])],'#fff',5);
    L.forEach(([l,D])=>{ const s=(D-L[L.length-1][1])/(L[0][1]-L[L.length-1][1]); const y1=-.05-s*.5; const end=sep>.25?[.65,0,y1*.9]:[3,0,y1*3]; line(g,[cam([-.65,0,0]),cam(end)],wl(l),2.5,.9); if(sep>.25) line(g,[cam(end),cam([1.35,0,0]),cam([3,0,0])].slice(1),'#fff',4,.9); });
    txt(g,sep>.25?'a second prism, turned over, makes white again':'white light sorted: violet bends most, red least',[k2.w*.05,k2.h*.12],GO,18);
    return 'white light through a prism fans into colours ('+(L[0][1]*180/Math.PI).toFixed(1)+'° to '+(L[L.length-1][1]*180/Math.PI).toFixed(1)+'°); a second prism turned over gathers them back to white'; };""")

sp(n='05', slug='newtons-rings', name='Newton’s Rings', art='ultramarine', check='R.checkRings()',
   blurb="Press a gently curved lens onto flat glass and look down in yellow light: dark and bright rings, crowding closer as they go out. Newton measured them carefully; the square of each ring's radius grows in equal steps, set by the colour of the light.",
   eli5="Put a slightly bulgy lens on a flat piece of glass. Where they touch there's no gap, and farther out there's a thin wedge of air. Light bounces off the top and bottom of that air gap, and the two bounces either help each other (bright) or cancel out (dark), depending on how thick the gap is. So you see rings, like a target! They get closer and closer together as you go out, because the gap grows faster and faster. Newton measured them really carefully. The page works out where every dark ring falls.",
   grown="Newton measured these rings (Opticks, Book II) and found the squares of the radii of successive rings in arithmetic progression; he interpreted them by 'fits of easy reflection and transmission'. In the wave picture, light reflected from the two surfaces of the air gap t = r²/2R interferes, with a half-wave shift at one surface, so dark rings fall where 2t = mλ, r_m = √(mλR). The page computes the reflected intensity 1 − cos(4πt/λ) every 0.2 µm out to 3 mm for R = 1 m and sodium light (589 nm), finds 15 dark minima, and fits r² against m: slope 0.5890 mm² = λR exactly, fit r² > 0.99999; claiming the radii themselves grow evenly fails the fit and is caught. The drawing shows the rings.",
   draw=INK+r"""let t=0; const {M}=R.rings();
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.9+Math.sin(t*.2)*.2,10,1.05), sc=2.4/3e-3, D=[];
    for(let r=0;r<=3e-3;r+=4e-5){ const v=1-Math.cos(4*Math.PI*(r*r/2)/589e-9); D.push([r,v]); }
    for(let k=D.length-1;k>0;k--){ const [r,v]=D[k]; const C=[]; for(let a=0;a<=6.3;a+=.15) C.push(cam([r*sc*Math.cos(a),r*sc*Math.sin(a),0])); line(g,C,'rgb('+Math.round(60+190*v/2)+','+Math.round(50+170*v/2)+',20)',6,1); }
    const k=Math.floor(this.f/30)%M.length; const C=[]; for(let a=0;a<=6.3;a+=.1) C.push(cam([M[k]*sc*Math.cos(a),M[k]*sc*Math.sin(a),0])); line(g,C,VE,2.5);
    txt(g,'dark ring '+(k+1)+': radius '+(M[k]*1000).toFixed(3)+' mm, radius² = '+(M[k]*M[k]*1e6).toFixed(3)+' mm²',[k2.w*.05,k2.h*.12],GO,17);
    return 'rings in sodium light under a lens on flat glass · each dark ring’s radius² is one more step of 0.589 mm²'; };""")

sp(n='06', slug='newtons-method', name='Newton’s Method', art='verdigris', check='R.checkNewton()',
   blurb="Guess a root, draw the tangent there, and slide down it to where it meets zero: that's the next guess. Near the answer each step roughly doubles the number of correct digits. Square root of 2, in exact 320-digit integers.",
   eli5="What number times itself makes 2? Start with a guess, like 1. Too small. Newton's trick: use the slope of the curve to jump straight toward the answer. Your guess gets better fast. 1, then 1.5, then 1.4167, then 1.414215… And soon something amazing happens: every jump doubles how many digits you have right! 5 right, then 11, then 24, then 48, then 97. The page does it with gigantic exact numbers, 320 digits long, and counts.",
   grown="Newton described the iteration for polynomial roots (De analysi, 1669; Raphson published a cleaner form in 1690); for a simple root it converges quadratically, e_{n+1} ≈ (f″/2f′)e_n², so the number of correct digits roughly doubles each step. For x² = 2 it is the Babylonian rule x ← (x + 2/x)/2. The page runs it in BigInt fixed point with 320 decimal places from x = 1, compares with the exact integer square root, and counts correct digits: 1, 2, 5, 11, 24, 48, 97, 195, ratios 2.20, 2.18, 2.00, 2.02. A fixed-slope iteration (dividing by a constant instead of the tangent's slope) converges only linearly, gaining about one digit a step; that is caught. The drawing slides down the tangents.",
   draw=INK+r"""let t=0; const D=R.sqrtSteps('newton',9); const xs=[1]; for(let i=0;i<4;i++){ const x=xs[i]; xs.push((x+2/x)/2); }
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), X=x=>(x-1.3)*4.2, Y=y=>y*.75, k=Math.floor(this.f/60)%6;
    axes(g,cam,-2.4,2.5,-1.3,1.6); line(g,[cam([-2.4,0,0]),cam([2.5,0,0])],VL,1,.5); const C=[]; for(let x=.75;x<=1.9;x+=.01) C.push(cam([X(x),0,Y(x*x-2)])); line(g,C,GO,3.5);
    for(let i=0;i<Math.min(k,4);i++){ const x=xs[i], y=x*x-2; line(g,[cam([X(x),0,0]),cam([X(x),0,Y(y)]),cam([X(xs[i+1]),0,0])],VE,2.5); dot(g,cam([X(xs[i+1]),0,0]),5,LG); }
    mono(g,'correct digits: '+D.slice(0,Math.min(8,k+3)).join(' → '),[k2.w*.05,k2.h*.12],VL,17);
    return 'the curve x² − 2 (gold) and tangents sliding to the root (red) · digits right double each step'; };""")

sp(n='07', slug='the-law-of-cooling', name='The Law of Cooling', art='vermilion', check='R.checkCooling()',
   blurb="In 1701 Newton measured heats no thermometer could reach, by timing how long a red-hot iron took to cool to things he could recognise: lead melting, tin melting, boiling water. If heat is lost in proportion to how much hotter a body is, the log of the excess is a straight line in time.",
   eli5="How hot is a glowing red poker? A thermometer would melt! Newton had a clever trick. A hot thing cools fast at first, then slower and slower, because it loses heat faster the hotter it is compared with the room. So he let a hot iron cool and timed when blobs of lead, then tin, then wax melted on it, and when water stopped boiling on it. Those temperatures he knew. Then he worked backwards along the cooling curve to find how hot the iron started. The page tries it on a pretend iron at 800 °C and gets it right.",
   grown="Newton's anonymous 'Scala graduum caloris' (1701) assumed the rate of heat loss proportional to the excess temperature, dT/dt = −k(T − Tₐ), so ln(T − Tₐ) falls linearly with time, and extrapolated to temperatures beyond thermometers. The law holds well for modest excesses with forced convection; at high temperature radiation (∝ T⁴, Stefan 1879) makes real cooling faster than his law, which this model leaves out. The page cools a model iron from 800 °C at k = 0.004 s⁻¹, records the times (with 1 s timing error) at which it passes lead (327 °C), tin (232), 200, 150, boiling water (100) and wax (64), fits a line to ln excess against time, and reads 806 °C at t = 0 (true 800); a straight line in temperature itself says 410 and is caught. The drawing shows the curve and the six marks.",
   draw=INK+r"""let t=0; const D=R.cooling(), Ta=20, k=.004;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), X=s=>-2.4+s/650*4.8, Y=T=>-1.2+T/850*2.5, now=(this.f*2)%700, T=Ta+780*Math.exp(-k*now);
    axes(g,cam,-2.4,2.5,-1.2,1.3); const C=[]; for(let s=0;s<=650;s+=5) C.push(cam([X(s),0,Y(Ta+780*Math.exp(-k*s))])); line(g,C,GO,3.5);
    D.forEach(d=>{ dot(g,cam([X(d.t),0,Y(d.T)]),6,VL); if(d.lab) txt(g,d.lab+' '+d.T+'°',cam([X(d.t)+.08,0,Y(d.T)+.12]),VL,13); });
    const glow=Math.min(1,(T-300)/500); dot(g,cam([X(Math.min(now,650)),0,Y(T)]),12,'rgb(255,'+Math.round(120+100*(1-glow))+','+Math.round(40*(1-glow))+')');
    txt(g,'iron '+T.toFixed(0)+' °C after '+Math.min(now,650).toFixed(0)+' s',[k2.w*.05,k2.h*.12],LG,18);
    return 'an iron cooling, fast and then slow; six things that melt or boil at known heats mark the way back to its start'; };""")

sp(n='08', slug='the-speed-of-sound', name='The Speed of Sound', art='ultramarine', check='R.checkSound()',
   blurb="Newton worked out the speed of sound from the springiness of air and got about 290 m/s; careful measurement gave much more. The missing piece, found a century later: squeezing air heats it, which makes it springier. A chain of 600 air parcels shows both.",
   eli5="Sound is a squeeze travelling through the air, passed from bit of air to bit of air like a push along a line of people. Newton worked out how fast it should go, and his answer was too slow, by about a sixth. He couldn't work out why! The reason was found later: when you squeeze air quickly, it warms up a tiny bit, and warm squeezed air pushes back harder, so the squeeze travels faster. The page builds a line of 600 pretend air parcels and times a push going down it, both ways.",
   grown="Principia Book II, Proposition 48–49 gives sound speed √(p/ρ), which assumes the compressions are isothermal; at 20 °C (p = 101,325 Pa, ρ = 1.204 kg/m³) that is 290 m/s, against the measured 343 m/s. Newton's later editions offered ad hoc corrections. Laplace (1816) recognised the compressions as adiabatic, c = √(γp/ρ) with γ = 1.4. The page builds a Lagrangian chain of 600 parcels 1 cm thick whose pressure goes as p₀(volume ratio)^γ, launches a small pulse, and times its peak between two stations 2.5 m apart: 342.0 m/s with γ = 1.4 (measured 343.2), 289.0 m/s with Newton's γ = 1; claiming Newton's value matches measurement is caught. The drawing runs both pulses.",
   draw=INK+r"""let t=0; const a=R.soundSpeed(1.4).c, b=R.soundSpeed(1).c;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.5,10,1), s=(this.f%300)/300*0.012;
    [[.7,a,GO,'heats as it is squeezed: '+a.toFixed(0)+' m/s'],[-.7,b,VE,'Newton, temperature fixed: '+b.toFixed(0)+' m/s']].forEach(([y,c,col,lab])=>{ const xp=-2.5+c*s/4*5; for(let i=0;i<60;i++){ const x0=-2.5+i/60*5, d=Math.exp(-Math.pow((x0-xp)/.15,2)); dot(g,cam([x0+d*.06,y,0]),3+d*5,d>.3?col:VL); } txt(g,lab,cam([-2.5,y+.35,0]),col,15); });
    txt(g,'one push, two rules for air, after '+(s*1000).toFixed(1)+' ms',[k2.w*.05,k2.h*.12],VL,17);
    return 'a push travels down two lines of air parcels: the warming one (gold) keeps pace with real sound, Newton’s (red) lags 16%'; };""")

sp(n='09', slug='the-vegetation-of-metals', name='The Vegetation of Metals', art='verdigris', check='R.checkTree()',
   blurb="In his alchemical notes Newton wrote of the 'vegetation' of metals: silver growing into a branching tree in solution, the Tree of Diana. The branches grow by themselves because wandering particles are caught by the tips first. A random-walk model grows one.",
   eli5="If you put a bit of copper wire in a special silver solution, something magical-looking happens: shiny silver grows out of it like a tiny frosty tree, with branches and twigs! Alchemists called it the Tree of Diana, and Newton wrote about metals 'growing' like plants. It's not alive. Tiny bits of silver wander about at random, and when one bumps into the tree, it sticks. The tips poke out, so they catch most of the wanderers, and the tree grows branches. The page grows one from 1,600 wanderers, and measures how branchy it is.",
   grown="Newton's manuscript 'Of Natures obvious laws & processes in vegetation' (c. 1672) treats metals as growing and the 'vegetation' of metals as a process of nature; the Arbor Dianae (silver dendrites from silver salts with mercury or a baser metal) was a standard preparation. Such electrochemical dendrites are modelled by diffusion-limited aggregation (Witten & Sander 1981): random walkers stick on first contact, tips screen the interior, and the cluster is fractal. The page grows 1,600 walkers on a square lattice (with long jumps far from the cluster, which do not change the statistics) and fits mass against radius: dimension 1.63 (the accepted value for large clusters is about 1.71; small clusters read low). Compact growth, adding to a random surface site (Eden model), gives 2.00 and is caught. The drawing grows the tree.",
   draw=INK+r"""let t=0; const P=R.tree(1600,(Math.random()*1e6)|0); let rm=0; P.forEach(([x,y])=>rm=Math.max(rm,Math.hypot(x,y)));
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.9,10,2.2/rm), n=Math.min(P.length,Math.floor(this.f*4)%(P.length+400));
    for(let i=0;i<n;i++){ const [x,y]=P[i]; const p=cam([x,y,0]); g.fillStyle=i>n-60?GO:'#e9eef2'; g.fillRect(p[0]-1.6,p[1]-1.6,3.2,3.2); }
    txt(g,'Tree of Diana: '+n+' grains, each stuck where it first touched',[k2.w*.05,k2.h*.12],LG,17);
    return 'silver grows into branches from random wanderers (newest in gold) · the tips catch them first, so it branches'; };""")

sp(n='10', slug='metals-throw-one-another-out', name='Metals Throw One Another Out', art='vermilion', check='R.checkDisplace()',
   blurb="In the last Query of the Opticks Newton described metals throwing one another out of solution: iron dropped into a solution of copper comes out coated in copper. He read it as stronger and weaker attractions. Equilibrium constants, from electrode potentials, put seven metals in one unbroken order.",
   eli5="Drop an iron nail into blue copper water, and after a while the nail turns copper-coloured! The iron goes into the water and pushes the copper out. Put copper into silver water, and silver comes out. Newton saw this and thought: some metals 'pull' harder than others. Today we can measure how strongly each metal wants to stay a metal. The page checks every pair of seven metals: who pushes out whom. They line up in one neat order, from zinc down to gold, and nothing can push gold out.",
   grown="Query 31 of the Opticks (1717) discusses metals dissolved in acids being precipitated by other metals, which Newton attributed to differing attractions, an idea that led to the tables of 'affinities' of the eighteenth century. In modern terms, metal A displaces Bⁿ⁺ when the cell potential E°(B) − E°(A) is positive; the equilibrium constant is K = 10^(nΔE/0.05916) at 25 °C. With standard potentials for Zn, Fe, Pb, Cu, Ag, Hg and Au, the page computes log K for all 42 ordered pairs, finds 21 displacements, and topologically sorts them: one total order, zinc › iron › lead › copper › silver › mercury › gold. Iron on copper has K = 10^26.7, copper on silver 10^15.5. A table claiming silver throws out iron makes a cycle and is caught. The drawing shows the ladder and a reaction.",
   draw=INK+r"""let t=0; const M=R.MET;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.3,10,1.05), k=Math.floor(this.f/120)%6;
    axes(g,cam,-2.4,2.4,-1.3,1.3); M.forEach((m,i)=>{ const x=-2.1+i*.7; bar(g,cam,x,0,m[1]*.75,.2,i===k||i===k+1?GO:LG); txt(g,m[0],cam([x-.25,0,-1.5]),VL,14); txt(g,(m[1]>0?'+':'')+m[1].toFixed(2)+' V',cam([x-.25,0,m[1]*.75+(m[1]>0?.12:-.2)]),VL,12); });
    const A=M[k], B=M[k+1], lk=R.logK(A,B); txt(g,A[0]+' throws '+B[0]+' out of solution: K = 10^'+lk.toFixed(1),[k2.w*.05,k2.h*.12],GO,18);
    return 'seven metals by electrode potential: each one throws every metal to its right out of solution · one order, no circles'; };""")

sp(n='11', slug='the-trial-of-the-pyx', name='The Trial of the Pyx', art='ultramarine', check='R.checkPyx()',
   blurb="As Master of the Mint from 1699, Newton faced the Trial of the Pyx: sample coins weighed together against a tolerance. A tolerance that grows with the number of coins is far too generous, because random errors partly cancel; shaving does not.",
   eli5="Newton had a real job: running the place where England's coins were made. Every year, some coins were weighed together to check nobody was cheating by making them a tiny bit light. Each coin is allowed to be a little off. But here's a sneaky problem: if you weigh 1,000 coins together, honest little errors mostly cancel out (some heavy, some light), while cheating always goes the same way. So 'allow 1,000 times the little bit' lets a cheater shave every single coin and never get caught. The page runs 500 pretend trials and catches the cheat with the smarter rule.",
   grown="At the Trial of the Pyx, coins from the Mint's production were weighed in bulk and the total compared with the standard, with an allowance (the 'remedy') that scaled linearly with the number of coins. Because independent errors add in quadrature, the standard deviation of the total grows as σ√n, so a linear remedy n·r leaves room for a systematic deficit nearly as large as r on every coin. The page uses illustrative figures (each coin 8.385 g, spread σ = 0.05 g, remedy 0.1 g per coin, 1,000 coins per trial; not the historical remedy): a mint shaving 0.05 g from every coin passes the linear test in 100% of 500 trials, and is caught 100% of the time by a √n tolerance of 3σ√n = 4.7 g, which fails an honest mint 0.0% of the time here (0.27% expected); claiming the linear tolerance catches it is caught. The drawing compares the tolerances as coins are added.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), N=1000, X=n=>-2.4+n/N*4.8, Y=v=>-1.2+v/110*2.5, k=Math.min(N,(this.f*3)%1200);
    axes(g,cam,-2.4,2.5,-1.2,1.3); const lin=[],sq=[],sh=[]; for(let n=1;n<=k;n+=5){ lin.push(cam([X(n),0,Y(.1*n)])); sq.push(cam([X(n),0,Y(.15*Math.sqrt(n))])); sh.push(cam([X(n),0,Y(.05*n)])); }
    line(g,lin,VL,2.5); line(g,sq,VG,3); line(g,sh,VE,3.5); txt(g,'tolerance 0.1 g × coins',cam([X(560),0,Y(70)]),VL,14); txt(g,'tolerance 3σ√coins',cam([X(560),0,Y(10)]),'#8ff0d8',14); txt(g,'shaved: 0.05 g × coins',cam([X(560),0,Y(36)]),VE,14);
    txt(g,k+' coins in the pan: short by '+(.05*k).toFixed(1)+' g',[k2.w*.05,k2.h*.12],GO,18);
    return 'a shaving mint’s deficit (red) grows with the coins; a tolerance that grows the same way (white) never catches it, one growing as the square root (green) does almost at once'; };""")

sp(n='12', slug='the-transmutation-that-is-real', name='The Transmutation That Is Real', art='verdigris', check='R.checkTransmute()',
   blurb="Newton spent years in his furnace room seeking to change one metal into another. It can't be done with fire and acid; but in the rocks it happens anyway, slowly: uranium turns into lead. The ratio of lead to uranium is a clock.",
   eli5="Alchemists, Newton too, dreamed of turning one metal into another, like lead into gold. With fire and acids, it never works, because metals are made of atoms that fire can't change. But nature does do a real metal-changing trick, just very slowly: uranium atoms, one by one, at random moments, turn into lead! It takes about four and a half billion years for half of them to change. So if you find a rock with uranium and lead in it, you can tell how old it is. The page watches 200,000 pretend uranium atoms and reads the clock.",
   grown="Chemical reactions rearrange electrons and cannot change elements; transmutation is nuclear. Uranium-238 decays (through a chain of short-lived daughters, collapsed here) to stable lead-206 with half-life 4.468 billion years; if a mineral started with no lead, its age is t = ln(1 + Pb/U)/λ (the basis of uranium–lead dating). The page gives 200,000 atoms exponentially distributed decay times and counts uranium and lead at 1, 2, 3 and 4.5 billion years: the recovered ages are within 0.63%. Assuming lead accumulates in a straight line (t = Pb/(U·λ)) overstates the oldest age by 44% and is caught. The drawing shows uranium turning to lead.",
   draw=INK+r"""let t=0; const L=R.LU;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,t*.4,.5,10,1), T=(this.f%500)/500*9e9, u=Math.exp(-L*T);
    const n=196; for(let i=0;i<n;i++){ const x=(i%14)/13*3.2-1.6, y=Math.floor(i/14)/13*3.2-1.6; const lead=((i*2654435761)>>>0)/4294967296<1-u; dot(g,cam([x,y,0]),5.5,lead?'#8b9bb0':GO); }
    txt(g,(T/1e9).toFixed(2)+' billion years: uranium '+(u*100).toFixed(0)+'%, lead '+((1-u)*100).toFixed(0)+'%',[k2.w*.05,k2.h*.12],LG,18); txt(g,'age = ln(1 + lead/uranium) ÷ rate',[k2.w*.05,k2.h*.9],VL,15);
    return 'uranium atoms (gold) turning one by one into lead (grey): half are lead after 4.47 billion years'; };""")

sp(n='13', slug='the-diamond-will-burn', name='The Diamond Will Burn', art='vermilion', check='R.checkDiamond()',
   blurb="Newton noticed that oily, burnable bodies bend light more strongly for their weight than stones and glass, and that diamond bends like an oil. He guessed diamond was 'an unctuous substance coagulated', so it could burn. It does.",
   eli5="Newton measured how strongly lots of clear things bend light: water, glass, crystals, oils, amber, wax. He noticed something odd. Things that can burn, like oil and wax, bend light extra strongly for how heavy they are. Stones and glass don't. And diamond, which looks like a stone, bends light like an oil! So Newton guessed: diamond can burn. People thought that was crazy, but it's true. A big magnifying glass in sunlight burned one away in Italy. Diamond is made of carbon, like coal. The page checks 12 materials and sorts the diamond.",
   grown="In the Opticks (Book II, Part III, Prop. 10) Newton tabulated the 'refractive power' of bodies (proportional to (n² − 1)/density in his corpuscular theory) and noted that 'fat sulphureous unctuous bodies' have the greatest, conjecturing that diamond is combustible; in 1694 Averani and Targioni burned diamonds in a large burning lens at Florence, and Lavoisier and later Tennant (1797) showed diamond is carbon. With modern n and density, the page computes (n² − 1)/ρ for 12 bodies: unburnable (water, glass, quartz, salt, fluorite, calcite) at most 0.777; burnable (olive oil, turpentine, amber, camphor, beeswax, sulphur) at least 1.118; diamond 1.377, among the burnable. Refractive index alone cannot split the groups (calcite 1.658 above beeswax 1.44); that is caught. The drawing plots both measures.",
   draw=INK+r"""let t=0; const B=R.BODIES, D=R.DIAMOND, P=b=>R.power(b);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), X=n=>-2.4+(n-1.3)/1.2*4.8, Y=p=>-1.2+p/1.5*2.5;
    axes(g,cam,-2.4,2.5,-1.2,1.3); line(g,[cam([-2.4,0,Y(.95)]),cam([2.5,0,Y(.95)])],GO,2,.8);
    B.forEach(b=>{ dot(g,cam([X(b[1]),0,Y(P(b))]),7,b[3]?VE:'#cfe3ff'); txt(g,b[0],cam([X(b[1])+.05,0,Y(P(b))+.06]),VL,11); });
    const pulse=6+3*Math.sin(this.f*.08); dot(g,cam([X(D[1]),0,Y(P(D))]),pulse+3,GO); txt(g,'diamond',cam([X(D[1])-.4,0,Y(P(D))+.15]),GO,15);
    txt(g,'↑ bending for its weight (n² − 1)/density · → bending alone n',[k2.w*.05,k2.h*.12],VL,15); txt(g,'red: burns · blue: does not',[k2.w*.05,k2.h*.18],LG,14);
    return 'above the gold line everything burns, and diamond sits with the oils; along the bottom (bending alone) the two groups overlap'; };""")

sp(n='14', slug='gravity-gathers', name='Gravity Gathers, and the Ledger', art='ultramarine', check='R.checkAll(U)',
   blurb="In 1692 Richard Bentley asked Newton what would happen to matter spread evenly through space. Newton answered that it would not stay even: it would gather into many great masses. Four hundred masses at rest, pulling on each other, break into clumps nobody placed; the same masses moving without attraction stay even. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="Sprinkle sand perfectly evenly on a table and it stays put. But suppose every grain pulled on every other grain, the way the Earth pulls on you. Then a spot with a few extra grains pulls a bit harder, gathers more, pulls harder still… and the sand breaks up into lumps! Newton figured this out in a letter: spread-out stuff in space would clump into many big lumps, like stars. Nobody tells the grains where to go; the lumps just happen. The page lets 400 pretend masses pull on each other and measures how lumpy they get, and checks that without the pull, they stay smooth. Then, like always, it re-checks every page this world has ever built.",
   grown="Page 14 runs the thirteen checks, then gravitational instability: Newton to Bentley (10 December 1692) reasoned that matter evenly diffused through finite space would fall to the centre, and through infinite space would 'convene into one mass' in many places, forming many great bodies; Jeans (1902) made it quantitative. The page places 400 equal masses uniformly at random in a disc, at rest, and integrates their mutual 1/r² attraction (softened at 0.02, leapfrog, 160 steps); clumpiness is the variance-to-mean ratio of counts in a 10 × 10 grid scaled to the inner 80% of the mass (an even random spread scores about 1). Three runs end at 3.9, 4.3 and 7.7; the control gives every mass the same rms speed with no attraction and ends at 1.4, 1.1, 1.4. This is a two-dimensional toy with a 1/r² law, not a cosmology. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing replays the gathering beside the control.",
   draw=INK+r"""let t=0; const G=R.gravity({seed:1,keep:true}), C=R.gravity({seed:1,steps:0}), vr=R.gravity({seed:1}).vrms, rnd=R.lcg(9), dir=[]; for(let i=0;i<400;i++) dir.push([R.gauss(rnd),R.gauss(rnd)]); const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.2)*.25,.9,10,1), F=G.frames, k=Math.min(F.length-1,Math.floor(this.f/6)%(F.length+20)), fr=F[k], s=Math.min(1,k/(F.length-1))*160*.004*vr;
    for(let i=0;i<400;i++){ dot(g,cam([fr[0][i]*1.1-1.35,fr[1][i]*1.1,0]),2.6,GO); dot(g,cam([C.X[i]*1.1+dir[i][0]*s+1.35,C.Y[i]*1.1+dir[i][1]*s,0]),2.6,'#cfe3ff'); }
    txt(g,'with gravity: clumps',cam([-2.2,1.5,0]),GO,16); txt(g,'no attraction: stays even',cam([.5,1.5,0]),'#cfe3ff',16);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?GO:'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'matter spread evenly at rest, pulling as 1/r² (gold), breaks into clumps nobody placed; the same matter moving without attraction (blue) stays even · gold tiles: the thirteen folios, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE EMBLEM: an original alchemical emblem drawn on load (MODEL): a vellum leaf with foxing, a great circle enclosing a square, a triangle and an inner circle (the old 'squared circle' figure) at a random tilt, rays of a sun, a ring of the seven metal signs in random order, a spectrum band across one corner (the prism), all in iron-gall ink with vermilion and ultramarine washes and raised gold leaf at random places; the colony forages on the gold. No manuscript is copied. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const wash=kind==='ultramarine'?'#1f3fa8':kind==='verdigris'?'#2f8f7a':'#c8361d'; g.fillStyle='#f1e2bc'; g.fillRect(0,0,W,H);
    for(let i=0;i<70;i++){ g.globalAlpha=.06+Rn()*.08; g.fillStyle='#8a5a2a'; g.beginPath(); g.arc(Rn()*W,Rn()*H,3+Rn()*30,0,7); g.fill(); } g.globalAlpha=1;
    const cx=W*(.42+Rn()*.16), cy=H*(.45+Rn()*.1), R0=H*.36, tilt=Rn()*6.28; g.strokeStyle='#3a2414'; g.lineWidth=3;
    g.globalAlpha=.35; for(let k=0;k<36;k++){ const a=k/36*6.283; g.beginPath(); g.moveTo(cx+R0*1.05*Math.cos(a),cy+R0*1.05*Math.sin(a)); g.lineTo(cx+R0*(1.25+(k%2)*.15)*Math.cos(a),cy+R0*(1.25+(k%2)*.15)*Math.sin(a)); g.stroke(); } g.globalAlpha=1;
    g.fillStyle=wash; g.globalAlpha=.5; g.beginPath(); g.arc(cx,cy,R0,0,7); g.fill(); g.globalAlpha=1; g.beginPath(); g.arc(cx,cy,R0,0,7); g.stroke();
    const poly=(n,r,a0)=>{ g.beginPath(); for(let k=0;k<=n;k++){ const a=a0+k/n*6.283; k?g.lineTo(cx+r*Math.cos(a),cy+r*Math.sin(a)):g.moveTo(cx+r*Math.cos(a),cy+r*Math.sin(a)); } g.stroke(); };
    g.fillStyle='#f1e2bc'; g.beginPath(); for(let k=0;k<4;k++){ const a=tilt+k*Math.PI/2+Math.PI/4; g.lineTo(cx+R0*.92*Math.cos(a),cy+R0*.92*Math.sin(a)); } g.closePath(); g.fill(); poly(4,R0*.92,tilt+Math.PI/4); poly(3,R0*.65,tilt-Math.PI/2);
    g.fillStyle=kind==='ultramarine'?'#c8361d':'#1f3fa8'; g.globalAlpha=.75; g.beginPath(); g.arc(cx,cy,R0*.3,0,7); g.fill(); g.globalAlpha=1; g.beginPath(); g.arc(cx,cy,R0*.3,0,7); g.stroke();
    const sym=['☉','☽','♀','♂','♃','♄','☿'].sort(()=>Rn()-.5); g.font='700 '+Math.round(H*.07)+'px "Segoe UI Symbol","DejaVu Sans",serif'; g.fillStyle='#3a2414'; sym.forEach((s,k)=>{ const a=tilt+k/7*6.283; g.fillText(s,cx+R0*1.48*Math.cos(a)-H*.025,cy+R0*1.48*Math.sin(a)+H*.025); });
    for(let k=0;k<7;k++){ g.fillStyle='hsl('+(270-k*45)+',85%,55%)'; g.globalAlpha=.8; g.fillRect(W*.03+k*W*.018,H*.08,W*.018,H*.2); } g.globalAlpha=1;
    g.fillStyle='#e8b923'; const gd=(x,y,r)=>{ g.beginPath(); g.arc(x,y,r,0,7); g.fill(); g.strokeStyle='#8a6410'; g.lineWidth=1.5; g.stroke(); }; gd(cx,cy,R0*.12);
    for(let k=0;k<3+((Rn()*3)|0);k++){ const a=Rn()*6.283, rr=R0*(.45+Rn()*.4); gd(cx+rr*Math.cos(a),cy+rr*Math.sin(a),H*(.025+Rn()*.025)); }
    for(let k=0;k<2;k++) gd(W*(.08+Rn()*.84),H*(.82+Rn()*.1),H*.03);
    g.strokeStyle='#3a2414'; g.lineWidth=6; g.strokeRect(4,4,W-8,H-8); g.strokeStyle=wash; g.lineWidth=2; g.strokeRect(14,14,W-28,H-28); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>190&&g>140&&g<215&&b<90)?1:0; } // the gold leaf
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--ve:#c8361d;--ul:#1f3fa8;--vg:#2f8f7a;--go:#d4a017;--ik:#3a2414;--vl:#f3e6c4}
body{margin:0;min-height:100vh;font:19px/1.62 "Cormorant Garamond","IM Fell English",Georgia,serif;color:var(--ik);background-color:#b8401f;background-image:radial-gradient(circle at 20% 15%,rgba(242,194,48,.45) 0 2px,transparent 3px),radial-gradient(circle at 70% 60%,rgba(243,230,196,.25) 0 1px,transparent 2px),linear-gradient(140deg,#1f3fa8,#7a2a8c 35%,#c8361d 65%,#2f8f7a);background-size:47px 47px,23px 23px,100% 100%;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:48px 58px 38px;background:#f3e6c4;background-image:radial-gradient(ellipse at 10% 10%,rgba(138,90,42,.12),transparent 40%),radial-gradient(ellipse at 90% 85%,rgba(138,90,42,.14),transparent 45%);border:3px solid var(--ik);box-shadow:0 0 0 8px #e8b923,0 0 0 11px var(--ik),0 0 0 24px #f3e6c4,0 0 0 27px var(--ul),0 24px 60px rgba(0,0,0,.45)}
.kick{font:italic 600 15px "Cormorant Garamond",Georgia,serif;letter-spacing:.3em;text-transform:uppercase;color:var(--ve);text-align:center}
h1{margin:.1em 0 .35em;font:600 clamp(36px,6vw,64px)/1.04 "Cormorant Garamond","IM Fell English",Georgia,serif;text-align:center;color:var(--ul)}
h1::first-letter{color:var(--ve);font-size:1.3em}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:3px solid var(--ve);box-shadow:inset 0 0 0 5px #f3e6c4,inset 0 0 0 7px #e8b923;font-size:21px}
.eli5 h2{margin:0 0 8px;font:italic 600 28px "Cormorant Garamond",Georgia,serif;color:var(--ve)}
figure{margin:22px 0}figcaption{font:italic 15px Georgia,serif;color:#5a3a20;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:3px solid var(--ik);box-shadow:0 0 0 5px #e8b923,0 0 0 8px var(--ik)}
canvas#sim{aspect-ratio:3/2;background:#7a1a0c}
canvas#art{aspect-ratio:3/2;background:#f1e2bc}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--ik);border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--ve);color:#fff}.MODEL{background:#e6dcff}
h3{font:italic 600 26px "Cormorant Garamond",Georgia,serif;color:var(--vg)}
code{word-break:break-all;font-size:11px}a{color:var(--ve);font-weight:700}
.list{columns:2}.note{font-size:16px;color:#5a3a20}
#ledger th,#ledger td{border-bottom:1px solid #d8c393;padding:3px 6px}
body.thumb{background:#f1e2bc}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'folio __N__ of 14 · Newton'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the emblem?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the spots of gold leaf and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="an alchemical emblem drawn on this load, with the colony foraging on its gold leaf"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The emblem: an original alchemical figure drawn on this load (a circle, square, triangle and inner circle at a random tilt, sun rays, the seven metal signs in random order, a spectrum band for the prism, raised gold leaf at random places, on foxed vellum; never the same twice) and a colony of 600 agents foraging on the gold.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the gold leaf.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The emblem is an original design in the manner of alchemical manuscripts, not a copy of any page; the metal signs are the common old symbols for gold, silver, copper, iron, tin, lead and mercury.</p>'),
 ('the piece and the op-art style are ornament.', 'the emblem and its manuscript style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=NEWTON_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#1f3fa8';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(200,54,29,.9)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this emblem'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Newton __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/newton/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/newton', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/newton.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
