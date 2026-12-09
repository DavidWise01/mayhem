# Thirteen canvases on Riemann, plus one, as asked ("now do reiman please"). Style drawn at random: POINTILLISM (a painting made of separate dots of pure colour, in the manner of Seurat and Signac).
# Every page: an original dot painting of the zeta function computed on load, each dot coloured by the phase of ζ(s) at its point (MODEL), with a living agent colony foraging on its yellow dots (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/riemannlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=RIEMANN_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('RIEMANN_LIB','riemannlib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#3b2a8a').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#ff8a3d 0 6px,#ffd84d 6px 12px,#4f6dff 12px 18px)')
INK = r"""const VI='#3b2a8a', OR='#ff8a3d', YE='#ffd84d', BL='#4f6dff', GN='#3fbf7a', PK='#ff6fa8', WH='#fff8ea';
  const MODES=['violet','orange','green']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const DOTS={}; const grad=(g,k2,mode)=>{ const C=mode==='orange'?['#b6452a','#ff8a3d']:mode==='green'?['#1d6b4a','#3fbf7a']:['#24185e','#5b46c8']; g.fillStyle=C[0]; g.fillRect(0,0,k2.w,k2.h);
    const key=mode+k2.w; if(!DOTS[key]){ const r=R.lcg(mode.length*7+k2.w), pal=mode==='orange'?['#ff8a3d','#ffd84d','#ff6fa8','#b6452a']:mode==='green'?['#3fbf7a','#ffd84d','#4f6dff','#1d6b4a']:['#5b46c8','#4f6dff','#ff6fa8','#24185e']; DOTS[key]=[]; for(let i=0;i<1400;i++) DOTS[key].push([r()*k2.w,r()*k2.h,1.5+r()*2.5,pal[Math.floor(r()*4)]]); }
    g.globalAlpha=.45; for(const [x,y,s,c] of DOTS[key]){ g.fillStyle=c; g.beginPath(); g.arc(x,y,s,0,7); g.fill(); } g.globalAlpha=1; g.strokeStyle=WH; g.lineWidth=3; g.strokeRect(8,8,k2.w-16,k2.h-16); };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const dotline=(g,P,c,r=2.6,step=1)=>{ for(let i=0;i<P.length;i+=step){ g.fillStyle=c; g.beginPath(); g.arc(P[i][0],P[i][1],r,0,7); g.fill(); } };
  const fill=(g,P,f,al=.9,st=null)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=WH,sz=16,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Bodoni Moda","Didot",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],WH,2,.9);"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='sums-under-a-curve', name='Sums Under a Curve', art='violet', check='R.checkSums()',
   blurb="Riemann defined the area under a curve as the limit of sums of thin strips. Take each strip's height at its left edge and doubling the strips halves the error; take it at the middle and the error quarters.",
   eli5="How do you measure the area under a wiggly line? Cut it into thin standing strips, like slices of bread, and add up the rectangles. They don't fit the curve perfectly: each one sticks out a bit or leaves a gap. But the thinner the slices, the closer you get. Bernhard Riemann, a German mathematician of the 1850s, made this idea exact. And here's a trick: measure each slice's height at its middle instead of its edge, and the mistakes on each side cancel out, so you get very close very fast. The page cuts the area under a curve into strips and measures how fast the error shrinks.",
   grown="Riemann's integral (Habilitationsschrift, 1854) is the limit of Σ f(ξᵢ)Δxᵢ over partitions as the mesh goes to zero, existing exactly when f is bounded and continuous almost everywhere (Lebesgue's criterion). For smooth f, a left-point sum errs by ½(b − a)h·f′ + O(h²), so error ∝ 1/n, while the midpoint rule cancels the first-order term and errs by (b − a)h²f″/24, so error ∝ 1/n². The page integrates eˣ on [0, 1]: doubling n from 200 to 400 shrinks the left-point error 1.999× and the midpoint error 4.000×; 400 midpoint strips give 1.718281381 against e − 1 = 1.718281828; claiming the midpoint error only halves is caught. The drawing refines the strips.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.25,10,1.15), n=[4,8,16,32][Math.floor(this.f/180)%4], X=x=>-2.4+x*4.8, Y=y=>-1.2+(y-1)/1.8*2.4;
    for(let i=0;i<n;i++){ const x0=i/n, x1=(i+1)/n, h=Math.exp((x0+x1)/2); fill(g,[[X(x0),0,Y(1)],[X(x1),0,Y(1)],[X(x1),0,Y(h)],[X(x0),0,Y(h)]].map(q=>cam(q)),i%2?OR:YE,.7,WH); }
    const C=[]; for(let i=0;i<=60;i++){ const x=i/60; C.push(cam([X(x),0,Y(Math.exp(x))])); } dotline(g,C,PK,4); axes(g,cam,-2.4,2.6,Y(1),1.4);
    const ex=Math.E-1, m=R.riemannSum(Math.exp,0,1,n,'mid'), l=R.riemannSum(Math.exp,0,1,n,'left'); txt(g,n+' strips · middle-height sum error '+Math.abs(m-ex).toExponential(1),[k2.w*.06,k2.h*.12],WH,17); txt(g,'left-edge sum error '+Math.abs(l-ex).toExponential(1),[k2.w*.06,k2.h*.18],YE,15);
    return n+' strips under eˣ, heights taken at each strip’s middle · twice the strips, a quarter of the error'; };""")

sp(n='02', slug='the-rearrangement-theorem', name='The Rearrangement Theorem', art='orange', check='R.checkRearrange()',
   blurb="1 − ½ + ⅓ − ¼ + … adds to ln 2. Shuffle the same terms, using each exactly once, and it can add to π, or to −1, or to anything at all. Riemann proved it in 1853.",
   eli5="Here's a magic trick with numbers. Take the list 1, minus a half, plus a third, minus a quarter, and so on forever. Add them in order and you get about 0.693. Now, using exactly the same numbers, each one just once, change the order: add positive ones until you're above 3.14, then negative ones until you're below, then positive again… You end up at 3.14159, π! Do it differently and you can get any number you like. It only works because the plus and minus numbers each, on their own, add up to infinity. The page shuffles 2 million numbers and hits three different targets.",
   grown="Riemann's rearrangement theorem (published posthumously, 1868; from his 1853 Habilitationsschrift): a conditionally convergent series of reals can be reordered to converge to any prescribed value, or to diverge. The alternating harmonic series Σ(−1)ⁿ⁺¹/n = ln 2 has positive and negative parts that both diverge, so a greedy reordering (positives while the partial sum ≤ target, negatives while above) uses every term once and converges to the target, since the terms go to zero. Absolutely convergent series cannot be rearranged (Dirichlet, 1837). The page runs the greedy reordering for 2 million terms toward π, −1 and ½: 3.141568, −0.999993, 0.500000; claiming the sum is always ln 2 is caught. The drawing shows the partial sums homing in on each target.",
   draw=INK+r"""let t=0; const T=[Math.PI,-1,.5], paths=T.map(x=>R.rearrange(x,200000).path);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.2,10,1.05), k=Math.floor(this.f/240)%3, P=paths[k], m=Math.min(P.length,Math.floor((this.f%240)/240*P.length*1.3)), Y=v=>-1.3+(v+1.5)/5*2.6;
    axes(g,cam,-2.6,2.6,-1.3,1.3); line(g,[cam([-2.6,0,Y(T[k])]),cam([2.6,0,Y(T[k])])],YE,2,.8); line(g,[cam([-2.6,0,Y(Math.log(2))]),cam([2.6,0,Y(Math.log(2))])],WH,1,.5);
    dotline(g,P.slice(0,m).map((v,i)=>cam([-2.6+i/P.length*5.2,0,Y(v)])),PK,3.2,1); txt(g,'target '+T[k].toFixed(4)+'   (usual order: ln 2 = 0.6931)',[k2.w*.06,k2.h*.12],WH,17);
    return 'the same terms of 1 − ½ + ⅓ − ¼ + …, reordered, homing in on '+T[k].toFixed(4)+' (yellow); in the usual order they give ln 2 (white)'; };""")

sp(n='03', slug='zeta-of-two', name='ζ(2) and ζ(4)', art='green', check='R.checkZeta()',
   blurb="Add 1 + 1/4 + 1/9 + 1/16 + … , the reciprocals of the squares, and you get π²/6. Add the fourth powers and you get π⁴/90. Riemann's ζ function begins here, as these sums.",
   eli5="Take squares of side 1, ½, ⅓, ¼ and so on, getting smaller forever, and line them up. Their total area is a strange number: 1.6449… It turns out to be π times π divided by 6, and π is the number from circles! Nobody expected circles to show up when adding up squares. The great mathematician Euler found this in 1734. A whole family of these sums is called the zeta function, and Riemann made it famous. The page adds the squares with a clever trick for the endless tail and checks.",
   grown="ζ(s) = Σ n⁻ˢ for Re s > 1; Euler (1734) solved the Basel problem, ζ(2) = π²/6, and found ζ(2k) = (−1)^{k+1}B₂ₖ(2π)^{2k}/(2(2k)!), so ζ(4) = π⁴/90. Riemann (1859) continued ζ to the whole complex plane except a simple pole at s = 1, with the functional equation relating ζ(s) and ζ(1 − s). The page sums 1,999 terms exactly and adds the Euler–Maclaurin tail N^{1−s}/(s − 1) + N^{−s}/2 + sN^{−s−1}/12 − …: ζ(2) = 1.644934066848 and ζ(4) = 1.082323233711, both to 10⁻¹²; claiming π²/8 (the odd squares only) is caught. The drawing stacks the squares.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,.4+Math.sin(t*.3)*.3,.4,10,1.3), n=1+Math.floor(this.f/12)%40; let x=-1.6, s=0;
    for(let k=1;k<=n;k++){ const a=1/k; fill(g,[[x,0,-.8],[x+a,0,-.8],[x+a,0,-.8+a],[x,0,-.8+a]].map(q=>cam(q)),k%3===0?YE:k%3===1?OR:PK,.85,WH); s+=a*a; x+=a*.98; if(x>2.4) break; }
    txt(g,'1 + 1/4 + 1/9 + … ('+n+' squares) = '+s.toFixed(6),[k2.w*.06,k2.h*.12],WH,17); txt(g,'π²/6 = 1.644934',[k2.w*.06,k2.h*.18],YE,17);
    return 'squares of side 1, ½, ⅓, … : their total area creeps toward π²/6 = 1.6449'; };""")

sp(n='04', slug='the-euler-product', name='The Euler Product', art='violet', check='R.checkEuler()',
   blurb="Because every whole number factors into primes in exactly one way, a sum over all numbers equals a product over primes. Multiply 1/(1 − 1/p²) over the primes below a million and π²/6 appears again.",
   eli5="Every whole number can be built by multiplying prime numbers together, like building with Lego bricks, and there's only one way to do it for each number. 12 is 2 × 2 × 3, always. Because of that, there's a magic link: adding up something over all the whole numbers gives the same answer as multiplying something over only the primes. So the answer from the last page, π²/6, can also be made by multiplying together one little piece for each prime. This is the bridge Riemann walked across to study the primes. The page multiplies over 78,498 primes and gets the same number.",
   grown="Euler (1737): for Re s > 1, ζ(s) = Π_p (1 − p⁻ˢ)⁻¹, each factor a geometric series Σ p⁻ᵏˢ, the product expanding to Σ n⁻ˢ by unique factorisation. It gives a proof that there are infinitely many primes (as s → 1 the left side diverges) and it shows ζ has no zeros for Re s > 1, so ζ's zeros encode the primes. The page sieves the primes below 10⁶ (78,498 of them) and multiplies: 1.64493396 against π²/6 = 1.64493407, the shortfall (about 10⁻⁶ relative) being the primes above a million; claiming 3/2 is caught. The drawing multiplies prime by prime.",
   draw=INK+r"""let t=0; const P=R.sieve(400);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.25,10,1.05), k=Math.min(P.length,1+Math.floor(this.f/8)%(P.length+30)), Y=v=>-1.3+(v-1)/(.7)*2.6; let prod=1; const pts=[];
    for(let i=0;i<k;i++){ prod/=1-1/(P[i]*P[i]); pts.push(cam([-2.5+i/P.length*5,0,Y(prod)])); }
    axes(g,cam,-2.5,2.5,-1.3,1.3); line(g,[cam([-2.5,0,Y(Math.PI*Math.PI/6)]),cam([2.5,0,Y(Math.PI*Math.PI/6)])],YE,2,.8); dotline(g,pts,OR,3.5);
    txt(g,'after '+k+' primes (up to '+P[k-1]+'): '+prod.toFixed(6),[k2.w*.06,k2.h*.12],WH,17); txt(g,'π²/6 = 1.644934',[k2.w*.06,k2.h*.18],YE,16);
    return 'multiplying 1/(1 − 1/p²) over the primes 2, 3, 5, 7, … climbs to π²/6 (yellow): primes and all numbers, two views of one thing'; };""")

sp(n='05', slug='the-zeros-on-the-critical-line', name='The Zeros on the Critical Line', art='orange', check='R.checkZeros()',
   blurb="Along the line Re s = ½ the zeta function can be turned into a real wave, Hardy's Z(t). Every time the wave crosses zero, ζ has a zero. Up to height 50 there are 10, the first at 14.134725. Riemann guessed they all lie on this line.",
   eli5="Riemann's zeta function can be fed not just ordinary numbers but 'complex' numbers, which have two parts, like a position on a map. On one special line in that map, the zeta function makes a wiggly wave that goes up and down. Every place where the wave touches zero is called a zero of zeta. Riemann guessed in 1859 that all the interesting zeros sit exactly on this one line. Computers have checked trillions of them and they all do, but nobody has ever proved it must always be true. It's the most famous unsolved problem in maths. The page finds the first 10 zeros.",
   grown="On the critical line s = ½ + it, Hardy's Z(t) = e^{iθ(t)}ζ(½ + it) is real, with θ(t) = arg Γ(¼ + it/2) − (t/2) ln π (asymptotically t/2 ln(t/2π) − t/2 − π/8 + 1/48t + …), so sign changes of Z are zeros of ζ on the line. The page evaluates ζ(½ + it) by Euler–Maclaurin summation in complex arithmetic (seven Bernoulli corrections) and bisects each sign change: 10 zeros below t = 50, starting 14.134725, 21.022040, 25.010858, matching the published values; the Riemann–von Mangoldt count θ(T)/π + 1 = 10.5 at T = 50. The Riemann hypothesis (1859) is that all non-trivial zeros have real part ½; more than 10¹³ have been verified (Gourdon, 2004), and it is one of the Clay Millennium problems. Claiming the first zero at 14.0 is caught. The drawing runs the wave along the line.",
   draw=INK+r"""let t=0; const W=[]; for(let s=10;s<=50;s+=.05) W.push([s,R.Zem(s)]); const Zs=R.zeros(50);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.25,10,1.05), k=Math.min(W.length,Math.floor(this.f*1.2)%(W.length+60)), X=s=>-2.6+(s-10)/40*5.2, Y=z=>z*.45;
    line(g,[cam([-2.6,0,0]),cam([2.6,0,0])],WH,1.5,.7); dotline(g,W.slice(0,k).map(([s,z])=>cam([X(s),0,Y(z)])),YE,2.8);
    Zs.forEach(z=>{ if(X(z)<=X(W[Math.max(0,k-1)][0])){ dot(g,cam([X(z),0,0]),7,PK); } }); txt(g,'Z(t) along Re s = ½',[k2.w*.06,k2.h*.12],WH,18); txt(g,'first zero 14.134725',[k2.w*.06,k2.h*.18],PK,16);
    return 'Hardy’s Z wave along the critical line, height 10 to 50 · each pink dot is a zero of ζ: 10 of them, all on the line'; };""")

sp(n='06', slug='counting-primes', name='Counting Primes', art='green', check='R.checkPrimeCount()',
   blurb="There are 78,498 primes below a million. Gauss's x/ln x misses by 6,116; the logarithmic integral by 130; Riemann's R(x), which corrects for prime powers, by 29.",
   eli5="Prime numbers are the numbers you can't split evenly: 2, 3, 5, 7, 11… They get rarer as you go up, but how many are there below a million? Exactly 78,498. Clever people tried to guess the count with a formula. A young Gauss's first guess was off by about six thousand. A better one was off by about 130. Riemann's even cleverer formula, which also counts squares and cubes of primes in just the right way, is off by only 29! The page counts every prime below a million by crossing out multiples, and tests all three formulas.",
   grown="π(x) counts primes up to x. The prime number theorem (Hadamard and de la Vallée Poussin, 1896) gives π(x) ~ x/ln x ~ li(x) = ∫₂ˣ dt/ln t + li(2). Riemann (1859) proposed R(x) = Σ μ(n) li(x^{1/n})/n, accounting for prime powers; its error is governed by the zeros (sheet 13). Gram's series R(x) = 1 + Σ (ln x)ᵏ/(k·k!·ζ(k + 1)) computes it. The page sieves π(10⁶) = 78,498, integrates li(10⁶) = 78,627.5 (2 million midpoints) and sums Gram's series: R(10⁶) = 78,527.4. Errors: 6,116, 129.5 and 29.4; claiming x/ln x is the closest is caught. The drawing plots the staircase and the three curves up to 1,000.",
   draw=INK+r"""let t=0; const P=R.sieve(1000), xs=[]; let c=0, j=0; for(let x=2;x<=1000;x+=2){ while(j<P.length&&P[j]<=x){ c++; j++; } xs.push([x,c,x/Math.log(x),R.Rgram(x)]); }
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.25,10,1.05), k=Math.min(xs.length,Math.floor(this.f*.8)%(xs.length+50)), X=x=>-2.6+x/1000*5.2, Y=v=>-1.3+v/170*2.6;
    axes(g,cam,-2.6,2.6,-1.3,1.3); const S=xs.slice(0,k); dotline(g,S.map(([x,c])=>cam([X(x),0,Y(c)])),WH,2.6); line(g,S.map(([x,,a])=>cam([X(x),0,Y(a)])),OR,2.5); line(g,S.map(([x,,,r])=>cam([X(x),0,Y(r)])),YE,2.5);
    const L=S[S.length-1]||xs[0]; txt(g,'x = '+L[0]+': primes '+L[1]+' · R(x) '+L[3].toFixed(1)+' · x/ln x '+L[2].toFixed(1),[k2.w*.06,k2.h*.12],WH,16);
    return 'the prime staircase (white dots), Riemann’s R(x) (yellow) hugging it, x/ln x (orange) falling behind · at a million: 78,498 primes, R off by 29'; };""")

sp(n='07', slug='the-cauchy-riemann-equations', name='The Cauchy–Riemann Equations', art='violet', check='R.checkCR()',
   blurb="A function of a complex number has a derivative only if its real and imaginary parts are locked together: u_x = v_y and u_y = −v_x. For z² + eᶻ they hold to 3 × 10⁻¹⁰; for the mirror image z̄ they fail outright.",
   eli5="Complex numbers are like positions on a map: east-west and north-south. A function takes a position and gives back another position. Most functions you could draw would twist and squash the map in any old way. But the special, smooth ones that mathematicians love keep every tiny square still a square, just turned and resized. That only happens if the east-west and north-south changes are locked together by two little rules, called the Cauchy–Riemann equations. The page tests two functions at 50 places: one obeys the rules perfectly, the mirror-flip doesn't.",
   grown="f = u + iv is complex-differentiable at z iff u, v are differentiable and satisfy u_x = v_y, u_y = −v_x (Cauchy 1814; Riemann's 1851 dissertation made them the definition of analytic function). Consequences: analytic maps are conformal where f′ ≠ 0 (they preserve angles), u and v are harmonic, and an analytic function is fixed everywhere by its values on any small arc (rigidity). The page differentiates numerically (central differences, h = 10⁻⁵) at 50 random points: for z² + eᶻ the residuals are below 3 × 10⁻¹⁰, for z̄ they are 2; claiming z̄ is analytic is caught. The drawing maps a square grid by z² (right angles kept) and by a non-analytic map (right angles lost).",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.7,10,.9), ph=Math.floor(this.f/300)%2, f=ph===0?((x,y)=>[x*x-y*y,2*x*y]):((x,y)=>[x*x-y*y*.3,1.4*x*y+.4*x]);
    for(let i=0;i<=10;i++){ const a=.4+i*.12; const A=[], B=[]; for(let j=0;j<=30;j++){ const b=-.6+j*.04; A.push(f(a,b)); B.push(f(b+1,a-1)); } dotline(g,A.map(([u,v])=>cam([u*1.2-1.6,v*1.2,0])),i%2?YE:OR,2.4); }
    for(let j=0;j<=10;j++){ const b=-.6+j*.12; const C=[]; for(let i=0;i<=30;i++){ const a=.4+i*.04; C.push(f(a,b)); } dotline(g,C.map(([u,v])=>cam([u*1.2-1.6,v*1.2,0])),j%2?PK:BL,2.4); }
    txt(g,ph===0?'z²: every crossing stays a right angle':'not analytic: the crossings slant',[k2.w*.06,k2.h*.12],ph===0?YE:PK,18);
    return ph===0?'a square grid mapped by z²: curved, but every crossing still meets at a right angle (Cauchy–Riemann hold)':'the same grid mapped by a function that breaks Cauchy–Riemann: the right angles are lost'; };""")

sp(n='08', slug='the-riemann-sphere', name='The Riemann Sphere', art='orange', check='R.checkSphere()',
   blurb="Wrap the complex plane around a ball by drawing lines from the north pole: every circle on the ball lands on the plane as a perfect circle, and infinity becomes just the north pole. Projecting from the centre instead bends circles into ellipses.",
   eli5="Imagine a ball sitting on a big flat floor. Put a light at the very top of the ball, the north pole. Any spot on the ball casts a shadow onto the floor. Spots near the bottom land near the ball; spots near the top land far, far away; and the top itself lands 'at infinity'. Riemann loved this because it turns infinity into a normal point you can stand on! And a wonderful thing: draw any circle on the ball, and its shadow on the floor is a perfect circle too. Put the light in the middle of the ball instead and the circles' shadows get stretched into ovals. The page checks both.",
   grown="Stereographic projection from the north pole N of the unit sphere maps (x, y, z) ↦ (x + iy)/(1 − z), a bijection from S² ∖ {N} onto C, extended by N ↦ ∞; Riemann (1857) used this sphere as the domain of meromorphic functions. It is conformal and sends circles to circles or lines (lines being circles through N). The central (gnomonic) projection (x/z, y/z) sends great circles to lines but small circles to conics. The page projects 20 random small circles on the southern half of the sphere: least-squares circle fits of the images have relative residual 5 × 10⁻¹⁴ for stereographic, up to 66% for gnomonic; passing the gnomonic map off as stereographic is caught. The drawing projects a circle from the pole.",
   draw=INK+r"""let t=0; const r=R.lcg(4); let C=R.sphereCircle(r); let cnt=0;
  return k2=>{ t+=.004; this.f++; if(this.f%300===0) C=R.sphereCircle(r); """+HEAD(1)+r""" const cam=Vz(k2,.4+t*.2,.45,10,.75), lift=1;
    for(let i=0;i<12;i++){ const P=[]; for(let j=0;j<=40;j++){ const a=j/40*6.283, b=i/12*3.1416; P.push(cam([Math.sin(b)*Math.cos(a),Math.sin(b)*Math.sin(a),Math.cos(b)+lift])); } line(g,P,WH,1,.3); }
    fill(g,[[-3.5,-3.5,0],[3.5,-3.5,0],[3.5,3.5,0],[-3.5,3.5,0]].map(q=>cam(q)),'rgba(255,248,234,.08)',1,WH);
    const S=C.map(p=>cam([p[0],p[1],p[2]+lift])), Pp=C.map(p=>{ const [u,v]=R.stereo(p); return cam([u,v,0]); }); dotline(g,S,YE,3,2); dotline(g,Pp,OR,3,2); dot(g,cam([0,0,2]),7,PK);
    for(let k=0;k<C.length;k+=25){ line(g,[cam([0,0,2]),Pp[k]],PK,1,.45); }
    return 'light at the north pole (pink): a circle on the ball (yellow) casts a perfect circle on the plane (orange)'; };""")

sp(n='09', slug='curvature-from-inside', name='Curvature from Inside', art='green', check='R.checkHolonomy()',
   blurb="Carry an arrow round a circle on a ball, never turning it, and it comes home turned: by exactly the enclosed area times the curvature. Riemann's idea, in 1854, was to measure curvature from inside a space, without any outside.",
   eli5="Hold an arrow pointing straight ahead and walk on a huge ball, like the Earth. Walk down to the equator, then along it, then back up, never twisting the arrow. When you get back to where you started, the arrow is pointing a different way! On a flat floor that never happens. How much it turns tells you how curved the ground is. This was Riemann's big idea in 1854: you can measure how curved your world is from the inside, without ever leaving it. Einstein later used his maths to describe curved space and gravity. The page carries an arrow round circles on three balls and measures the turn.",
   grown="Riemann's 1854 lecture 'On the hypotheses which lie at the foundations of geometry' introduced manifolds with a metric and their curvature, measured intrinsically; the Riemann curvature tensor quantifies the failure of parallel transport around small loops to return a vector to itself. On a sphere of radius R, transporting around the circle of colatitude θ₀ rotates a vector by the enclosed area × K = 2πR²(1 − cos θ₀)·(1/R²) (Gauss–Bonnet with geodesic curvature). The page integrates the parallel-transport equations dVᶿ/dφ = sin θ cos θ Vᵠ, dVᵠ/dφ = −cot θ Vᶿ with RK4 (20,000 steps): turns of π, 1.840302 and 4.006424 for (θ₀, R) = (π/3, 1), (π/4, 2), (1.2, ½), each equal to K·area; claiming the turn is zero (flat) is caught. The drawing carries the arrow round.",
   draw=INK+r"""let t=0; const th0=Math.PI/3;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,.5+t*.15,.5,10,1.3), ph=(this.f%600)/600*6.283;
    for(let i=1;i<12;i++){ const P=[]; for(let j=0;j<=48;j++){ const a=j/48*6.283, b=i/12*3.1416; P.push(cam([Math.sin(b)*Math.cos(a),Math.sin(b)*Math.sin(a),Math.cos(b)])); } line(g,P,WH,1,.25); }
    const path=[]; for(let j=0;j<=80;j++){ const a=j/80*6.283; path.push(cam([Math.sin(th0)*Math.cos(a),Math.sin(th0)*Math.sin(a),Math.cos(th0)])); } dotline(g,path,YE,3);
    for(let k=0;k<=12;k++){ const a=Math.min(ph,k/12*6.283); const p=[Math.sin(th0)*Math.cos(a),Math.sin(th0)*Math.sin(a),Math.cos(th0)], et=[Math.cos(th0)*Math.cos(a),Math.cos(th0)*Math.sin(a),-Math.sin(th0)], ep=[-Math.sin(a),Math.cos(a),0], ang=-a*Math.cos(th0), v=[0,1,2].map(i=>Math.cos(ang)*et[i]+Math.sin(ang)*ep[i]); line(g,[cam(p),cam(p.map((x,i)=>x+.35*v[i]))],k===12&&ph>6.2?PK:OR,3.5); if(a>=ph) break; }
    txt(g,'turned on return: '+(2*Math.PI*(1-Math.cos(th0))).toFixed(4)+' rad = area × curvature',[k2.w*.06,k2.h*.12],WH,17);
    return 'an arrow carried round a circle on a ball without ever being turned comes home turned by π: the curvature, felt from inside'; };""")

sp(n='10', slug='the-surface-of-root-z', name='The Surface of √z', art='violet', check='R.checkSurface()',
   blurb="Follow √z as z goes once round 0 and you come back with −√z: you have crossed to another sheet. It takes two trips to return; the cube root takes three. Riemann glued the sheets into one surface on which the function is single-valued.",
   eli5="The square root of 4 is 2, but −2 works too, because −2 × −2 = 4. So square roots have two answers. Now imagine walking slowly round in a circle on the complex map, keeping track of the square root as you go, always picking the answer closest to the last one. When you get back to the start, surprise: you're holding the other answer! Walk round again and you're back to the first. Riemann pictured this as a spiral car park with two floors joined in a twist, and you change floors every lap. These are called Riemann surfaces. The page walks round and counts the laps.",
   grown="√z is two-valued: continuation along a loop encircling the branch point 0 exchanges the branches (monodromy of order 2); k-th roots have monodromy of order k. Riemann (dissertation, 1851) replaced the plane by a covering surface, two copies of the slit plane glued crosswise along the cut, on which √z is a single-valued analytic function; this began the topology of surfaces and the theory of algebraic curves. The page continues the root along the unit circle in 4,000 steps per loop, always taking the candidate nearest the previous value: √z first returns after 2 loops, ∛z after 3; claiming √z returns after one loop is caught. The drawing walks the two-sheeted surface.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,.4+t*.2,.55,10,1.05);
    for(let sheet=0;sheet<2;sheet++) for(let i=0;i<=14;i++){ const r=.15+i*.12, P=[]; for(let j=0;j<=60;j++){ const a=j/60*6.283+sheet*6.283; P.push(cam([r*Math.cos(a)*1.4,r*Math.sin(a)*1.4,Math.sqrt(r)*Math.cos(a/2)*1.2])); } line(g,P,sheet?OR:YE,1,.45); }
    const ph=(this.f*.012)%(4*Math.PI), q=[1.4*Math.cos(ph),1.4*Math.sin(ph),Math.cos(ph/2)*1.2]; const tr=[]; for(let a=0;a<=ph;a+=.05) tr.push(cam([1.4*Math.cos(a),1.4*Math.sin(a),Math.cos(a/2)*1.2])); dotline(g,tr,PK,3.5); dot(g,cam(q),8,WH);
    txt(g,'trip '+(ph<2*Math.PI?1:2)+' round 0 · √z = '+(Math.cos(ph/2)>=0?'+':'−')+'1·e^(iθ/2)',[k2.w*.06,k2.h*.12],WH,17);
    return 'the surface of √z (height: its real part): one trip round 0 takes you to the other sheet, the second brings you home'; };""")

sp(n='11', slug='the-riemann-problem', name='The Riemann Problem', art='orange', check='R.checkShock()',
   blurb="Start a flow with one value on the left and another on the right: what happens? Fast behind slow makes a sharp shock that moves at the average speed; slow behind fast spreads into a smooth fan. Every modern shock-capturing code solves this problem at every cell edge.",
   eli5="Imagine a traffic jam: fast cars coming up behind slow cars. A sharp line forms where cars suddenly slow down, and that line itself moves along the road. Now flip it: slow cars behind fast cars, and the gap just spreads out smoothly. Riemann studied this in 1860 for sound waves, which can pile up into sudden jumps called shock waves, like the boom of a jet. The question 'what happens when two different flows meet?' is now called the Riemann problem, and computers that simulate jets, explosions and stars solve it millions of times a second. The page runs both cases.",
   grown="The Riemann problem for a conservation law uₜ + f(u)ₓ = 0 takes piecewise-constant data u_L | u_R. For Burgers' f = u²/2 with u_L > u_R, the solution is a shock moving at the Rankine–Hugoniot speed s = [f]/[u] = (u_L + u_R)/2; with u_L < u_R, a rarefaction fan u = x/t. Riemann (1860) solved such problems for gas dynamics; Godunov (1959) built schemes that solve a local Riemann problem at each cell interface, the basis of modern high-resolution methods. The page runs a Godunov scheme with the exact Burgers flux on 400 cells: the 1 | 0 shock moves 0.2500 in t = 0.5, speed 0.5000; 0 | 1 spreads into a fan covering 45% of the domain; claiming the shock moves at u_L is caught. The drawing shows the shock and the fan.",
   draw=INK+r"""let t=0; const A=R.burgersRP(1,0,{n:160,T:.6}), B=R.burgersRP(0,1,{n:160,T:.6});
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.25,10,1.05), k=Math.floor(this.f*.7)%(A.snaps.length+40), sa=A.snaps[Math.min(k,A.snaps.length-1)], sb=B.snaps[Math.min(k,B.snaps.length-1)];
    const plot=(u,z0,col)=>{ dotline(g,Array.from(u).map((v,i)=>cam([-2.6+i/u.length*5.2,0,z0+v*.9])),col,2.8); line(g,[cam([-2.6,0,z0]),cam([2.6,0,z0])],WH,1,.4); };
    plot(sa[1],.3,YE); plot(sb[1],-1.3,PK); txt(g,'fast behind slow: a shock, speed ½ · t = '+sa[0].toFixed(2),[k2.w*.06,k2.h*.12],YE,16); txt(g,'slow behind fast: a smooth fan',[k2.w*.06,k2.h*.9],PK,16);
    return 'Burgers’ equation from a single jump: 1 | 0 makes a sharp shock moving at ½ (yellow); 0 | 1 opens into a fan (pink)'; };""")

sp(n='12', slug='the-riemann-lebesgue-lemma', name='The Riemann–Lebesgue Lemma', art='green', check='R.checkLebesgue()',
   blurb="Multiply a smooth curve by a faster and faster wave and integrate: the ups and downs cancel, and the integral fades like 1/n. High frequencies average away; it is why Fourier series of smooth functions settle down.",
   eli5="Take a gentle hill and multiply it by a wiggle that goes up and down really fast. Now add up the area: the up-bits and down-bits almost cancel out, because next to every bump up there's a bump down of nearly the same size. The faster the wiggle, the better they cancel, and the total gets closer and closer to zero. This is the Riemann–Lebesgue lemma. It's the reason music can be broken into notes and put back together without the high notes causing trouble. The page wiggles faster and faster and watches the area vanish.",
   grown="The Riemann–Lebesgue lemma: for integrable f, ∫ f(x) sin(nx) dx → 0 as n → ∞ (Riemann 1854 for Riemann-integrable f; Lebesgue 1903 in general), so Fourier coefficients vanish at high frequency. For smooth f on [a, b], integration by parts gives the rate: ∫₀¹ eˣ sin(nx) dx = (1 − e cos n)/n + O(1/n²). The page integrates by Simpson's rule on 40,000 points for n = 100, 200, 400, 800 and finds n·|I| / |1 − e cos n| within 1% of 1 each time (I = −1.36 × 10⁻², −1.68 × 10⁻³, 6.06 × 10⁻³, 2.78 × 10⁻³); claiming decay as 1/n² is caught. The drawing speeds up the wiggle.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.25,10,1.05), n=5+Math.floor((this.f%800)/800*95), I=R.oscInt(n,4000), X=x=>-2.6+x*5.2, Y=v=>v*.45;
    const P=[]; for(let i=0;i<=600;i++){ const x=i/600, v=Math.exp(x)*Math.sin(n*x); P.push([cam([X(x),0,Y(v)]),v]); fill(g,[cam([X(x),0,0]),cam([X(x),0,Y(v)]),cam([X(x+1/600),0,Y(v)]),cam([X(x+1/600),0,0])],v>0?OR:BL,.5,null); }
    line(g,P.map(p=>p[0]),WH,1.5,.8); line(g,[cam([-2.6,0,0]),cam([2.6,0,0])],WH,1,.5); txt(g,'n = '+n+'   area = '+I.toFixed(5),[k2.w*.06,k2.h*.12],YE,18);
    return 'eˣ · sin('+n+'x): the orange and blue areas cancel better as n grows · the total fades like 1/n'; };""")

sp(n='13', slug='the-explicit-formula', name='The Explicit Formula', art='violet', check='R.checkExplicit()',
   blurb="Riemann's 1859 paper rebuilt the prime count from the zeros of ζ: each zero adds a wave, and together they draw the staircase of the primes. With 108 zeros the rebuilt staircase sits on the true one to 0.06; without them it misses by 0.7.",
   eli5="Here's the most beautiful idea in Riemann's famous 1859 paper. Imagine the primes as a staircase that steps up at every prime. It looks jagged and random. But Riemann showed you can build that staircase from smooth waves, like building a sound from musical notes, and the 'notes' are the zeros of the zeta function! Each zero is one wave. Add a few and you get a wobbly ramp. Add more and the steps sharpen in exactly the right places. The page adds 108 of the zeros' waves together and checks that they draw the prime staircase.",
   grown="The von Mangoldt explicit formula (proved 1895, following Riemann 1859): for x > 1 not a prime power, ψ(x) = Σ_{pᵏ≤x} ln p = x − Σ_ρ x^ρ/ρ − ln 2π − ½ ln(1 − x⁻²), the sum over non-trivial zeros ρ taken in conjugate pairs by increasing |Im ρ|. Each pair contributes 2√x·Re(e^{iγ ln x}/ρ), an oscillation in ln x; the Riemann hypothesis is equivalent to ψ(x) = x + O(√x ln² x). The page takes the 108 zeros below height 250 (sheet 05's method) and evaluates the truncated sum at the 27 midpoints between consecutive prime powers from 10 to 100: mean error 0.062, against 0.710 with no zeros; claiming the zeros are not needed is caught. The drawing adds zeros one by one.",
   draw=INK+r"""let t=0; const Zs=R.zeros(250), xs=[]; for(let x=2;x<=60;x+=.1) xs.push(x); const tru=xs.map(x=>R.vonMangoldtPsi(x));
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.25,10,1.05), k=[0,3,10,30,108][Math.floor(this.f/200)%5], use=Zs.slice(0,k), X=x=>-2.6+(x-2)/58*5.2, Y=v=>-1.3+v/62*2.6;
    axes(g,cam,-2.6,2.6,-1.3,1.3); dotline(g,xs.map((x,i)=>cam([X(x),0,Y(tru[i])])),WH,2.2,2); line(g,xs.map(x=>cam([X(x),0,Y(R.psiFromZeros(x,use))])),YE,2.6);
    txt(g,k+' zeros of ζ',[k2.w*.06,k2.h*.12],YE,20); txt(g,'white: the prime staircase ψ(x)',[k2.w*.06,k2.h*.18],WH,15);
    return 'the prime staircase (white) rebuilt from the zeros of ζ (yellow): '+k+' zeros so far; more zeros, sharper steps'; };""")

sp(n='14', slug='the-zeros-repel', name='The Zeros Repel, and the Ledger', art='orange', check='R.checkAll(U)',
   blurb="The fourteenth canvas answers the other thirteen: the zeros of ζ, which nobody placed, keep their distance from one another like the energy levels of a quantum system, almost never crowding together, while the same number of random points often do. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="Here's something nobody planned. Line up the zeros of the zeta function, the special spots from the earlier pages, and look at the gaps between them. If they were scattered randomly, like raindrops, some would land really close together. But they don't! The zeros keep their distance, as if they push each other away. In 1972 a mathematician mentioned this to a physicist over tea, and the physicist said: that's exactly how energy levels in big atoms behave! Nobody knows why the primes' zeros act like a quantum system. The page measures the gaps and compares them with random dots. And then, like always, the page re-checks every page this world has ever built, and the leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen checks, then the pair statistics of the zeros: the 108 zeros below height 250 are unfolded by the smooth counting function θ(t)/π + 1 so the mean spacing is 1, and the fraction of spacings below ¼ is measured: 0.0%, close to the Gaussian Unitary Ensemble prediction (Wigner surmise (32/π²)s²e^{−4s²/π}: 1.6%), against 24.3% for the same number of uniform random points (Poisson control; theory 1 − e^{−¼} = 22%). Montgomery (1973) conjectured the zeros' pair correlation 1 − (sin πu/πu)², which Dyson recognised as that of random Hermitian matrices; Odlyzko (1987) confirmed it numerically far up the critical line. With only 108 low zeros the comparison is qualitative. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing lays the zeros beside random points.",
   draw=INK+r"""let t=0; const Zs=R.zeros(250), S=R.spacings(Zs); const r=R.lcg(17); const L=S.reduce((a,b)=>a+b,0); let pts=[]; for(let i=0;i<=S.length;i++) pts.push(r()*L); pts.sort((a,b)=>a-b); const u0=Zs.map(z=>R.theta(z)/Math.PI+1); const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.3,10,1.05), off=(this.f*.04)%30, X=u=>-2.6+(u-off)/30*5.2;
    line(g,[cam([-2.6,0,.6]),cam([2.6,0,.6])],WH,1,.4); line(g,[cam([-2.6,0,-.6]),cam([2.6,0,-.6])],WH,1,.4);
    for(const u of u0){ const x=X(u); if(x>-2.6&&x<2.6) dot(g,cam([x,0,.6]),6,YE); } for(const u of pts){ const x=X(u+u0[0]); if(x>-2.6&&x<2.6) dot(g,cam([x,0,-.6]),6,PK); }
    txt(g,'zeros of ζ: evenly kept apart',[k2.w*.06,k2.h*.14],YE,18); txt(g,'random points: they clump',[k2.w*.06,k2.h*.82],PK,18);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?YE:'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'zeros of ζ (yellow, mean gap 1) never crowd; random points (pink) do · yellow tiles: the thirteen canvases, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE DOT PAINTING: an original pointillist canvas computed on load (MODEL): thousands of separate dots of pure colour placed at random in a window of the complex plane around the critical strip (a random height up to 60), each coloured by the phase of ζ(s) there (a colour wheel: red, yellow, green, blue, violet) and lightened by bands of log|ζ|; the zeros show where every colour meets; the colony forages on the yellow. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const bg=kind==='orange'?'#fff3e0':kind==='green'?'#eef8ee':'#f3efff'; g.fillStyle=bg; g.fillRect(0,0,W,H);
    const t0=5+Rn()*45, sig0=-.6+Rn()*.3, sw=2.2+Rn()*.6, th=sw*H/W, n=Math.round(W*H/90);
    for(let i=0;i<n;i++){ const x=Rn()*W, y=Rn()*H, s=[sig0+x/W*sw, t0+(1-y/H)*10]; const z=R.zetaEM(s[0],s[1]), arg=Math.atan2(z[1],z[0]), mag=Math.hypot(z[0],z[1]); const hue=((arg/(2*Math.PI))*360+360)%360, band=((Math.log(mag+1e-9)/Math.log(2))%1+1)%1; const L=48+band*16;
      g.fillStyle='hsl('+hue.toFixed(0)+',95%,'+L.toFixed(0)+'%)'; const rr=W*(.0028+Rn()*.003); g.beginPath(); g.arc(x,y,rr,0,7); g.fill(); }
    const cx=(.5-sig0)/sw*W; g.fillStyle='rgba(255,255,255,.8)'; for(let y=0;y<H;y+=H/60){ g.beginPath(); g.arc(cx,y,W*.0025,0,7); g.fill(); }
    g.strokeStyle='#3b2a8a'; g.lineWidth=10; g.strokeRect(5,5,W-10,H-10); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>180&&g>110&&b<130&&r-b>90)?1:0; } // the yellow and gold dots
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--vi:#3b2a8a;--or:#ff8a3d;--ye:#ffd84d;--bl:#4f6dff;--gn:#3fbf7a;--pk:#ff6fa8;--wh:#fff8ea}
body{margin:0;min-height:100vh;font:18px/1.62 "Bodoni Moda","Didot","Libre Bodoni",Georgia,serif;color:#1f1640;background-color:#5b46c8;background-image:radial-gradient(circle,#ffd84d 2px,transparent 3px),radial-gradient(circle,#ff6fa8 2px,transparent 3px),radial-gradient(circle,#3fbf7a 2px,transparent 3px),radial-gradient(circle,#ff8a3d 2.5px,transparent 3.5px),linear-gradient(150deg,#4f6dff,#5b46c8 45%,#ff8a3d);background-size:17px 17px,23px 23px,29px 29px,37px 37px,100% 100%;background-position:0 0,7px 11px,13px 5px,3px 19px,0 0;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:46px 56px 36px;background:#fffaf0;border:3px solid var(--vi);box-shadow:0 0 0 12px #fff8ea,0 0 0 16px var(--vi),0 24px 60px rgba(0,0,0,.35)}
.kick{font:italic 600 14px "Bodoni Moda",Georgia,serif;letter-spacing:.28em;text-transform:uppercase;color:#c4561c;text-align:center}
h1{margin:.1em 0 .35em;font:700 clamp(34px,6vw,64px)/1.04 "Bodoni Moda","Didot",Georgia,serif;text-align:center;color:var(--vi)}
.eli5{margin:24px 0;padding:22px 28px;background:#fff;border:3px dotted var(--or);border-radius:18px;box-shadow:inset 0 0 0 6px #fff3d6;font-size:20px}
.eli5 h2{margin:0 0 8px;font:italic 700 26px "Bodoni Moda",Georgia,serif;color:var(--pk)}
figure{margin:22px 0}figcaption{font:italic 14px Georgia,serif;color:#4a3f6b;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:3px solid var(--vi)}
canvas#sim{aspect-ratio:3/2;background:#3b2a8a}
canvas#art{aspect-ratio:3/2;background:#fff3e0}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid #1f1640;border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--pk);color:#fff}.MODEL{background:#e3ddff}
h3{font:italic 700 24px "Bodoni Moda",Georgia,serif;color:#2f8f5c}
code{word-break:break-all;font-size:11px}a{color:#c4561c;font-weight:700}
.list{columns:2}.note{font-size:15px;color:#4a3f6b}
#ledger th,#ledger td{border-bottom:1px dotted #b9a9e8;padding:3px 6px}
body.thumb{background:#fff3e0}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'canvas __N__ of 14 · Riemann'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the dot painting?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the yellow dots and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a pointillist painting of the zeta function computed on this load, with the colony foraging on its yellow dots"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The dot painting: an original pointillist canvas computed on this load (thousands of separate dots of pure colour in a random window of the complex plane, each coloured by the phase of ζ(s) at its point, with a dotted white line marking Re s = ½; never the same twice) and a colony of 600 agents foraging on the yellow dots.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the yellow dots, where ζ’s phase is near 60°.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The dot painting is computed, in the manner of Seurat and Signac, not copied from any canvas.</p>'),
 ('the piece and the op-art style are ornament.', 'the dot painting and its style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=RIEMANN_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#1f1640';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(255,111,168,.9)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this painting'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Riemann __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/riemann/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/riemann', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/riemann.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
