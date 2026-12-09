exec(open('/home/claude/mayhem/mutiny_pages.py',encoding='utf-8').read())
INK = INK.replace("crt:['#0b3a33','#1f6b5a'],beige:['#b3a582','#efe5c8']};","crt:['#0b3a33','#1f6b5a'],beige:['#b3a582','#efe5c8'],lapis:['#122a66','#3566c8'],marble:['#c9c1b2','#faf6ee']};")
INK = INK.replace("} else if(mode==='crt'){", "} else if(mode==='lapis'){ g.globalAlpha=.55; for(let i=0;i<160;i++){ const x=(i*137.5)%k2.w, y=(i*89.3)%k2.h; g.fillStyle=i%3?'#f3c64a':'#fff3c0'; g.fillRect(x,y,i%5?1.6:2.6,i%5?1.6:2.6); } g.globalAlpha=.12; g.strokeStyle='#9fc0ff'; g.lineWidth=14; for(let i=0;i<5;i++){ g.beginPath(); g.moveTo(0,k2.h*(.1+i*.22)); g.bezierCurveTo(k2.w*.3,k2.h*(.2+i*.2),k2.w*.6,k2.h*(i*.18),k2.w,k2.h*(.15+i*.2)); g.stroke(); } } else if(mode==='marble'){ g.globalAlpha=.22; g.strokeStyle='#8a8378'; for(let i=0;i<9;i++){ g.lineWidth=1+(i%3); g.beginPath(); let x=(i*173)%k2.w, y=0; g.moveTo(x,y); while(y<k2.h){ x+=Math.sin(y*.013+i)*14+4; y+=18; g.lineTo(x,y); } g.stroke(); } } else if(mode==='crt'){")
GD='#f3c64a'; WH='#eaf0ff'
S = []
SLOTS = [1748,1774,1809,1865,1888,1908,1916,1922,1934,1949,1955,1982,1986]
def ttl(mode): return (GD,WH) if mode=='lapis' else ('#2a1a0e','#b5321a')

sp(n='01', slot=1809, when=1809, who='Gauss, Salamin and Brent', mode='lapis', slug='pi-by-the-agm', name='π: Digits That Double', check='R.checkAGM()', zoom=1.75,
   blurb="1809 · π by the arithmetic-geometric mean: average two numbers, take the square root of their product, repeat. Checked against Machin's formula in 210-digit integers, the correct digits after six steps are 2, 7, 18, 40, 83, 170: they roughly double every step.",
   eli5="Pi, about 3.14159, is the number you get when you divide the distance around any circle by the distance across it. It's the same for every circle that ever was or ever will be, which makes it an 'eternal'. People have found many ways to calculate it. This one is magic: take two numbers, find their average and another kind of average, and repeat. Each time you do it, you get about twice as many correct digits! After just six rounds you have 170 digits right. The page checks every digit against a completely different method.",
   grown="Gauss–Legendre (Brent–Salamin, 1976) iteration: a₀ = 1, b₀ = 1/√2, t₀ = 1/4, p₀ = 1; a ← (a+b)/2, b ← √(ab), t ← t − p(a − a′)², p ← 2p; π ≈ (a+b)²/4t. Computed in 210-digit fixed-point integers (Newton integer square root), compared with Machin's 16 arctan(1/5) − 4 arctan(1/239) computed independently: agreement 2, 7, 18, 40, 83, 170 digits (quadratic convergence). Dropping the t update converges to a wrong value and is caught. The drawing stacks each step's correct digits as a golden tower.",
   draw=r"""let t=0; const D=[2,7,18,40,83,170];
  return k2=>{ t+=.004; this.f++; """+HEAD('lapis')+r""" const cam=Vz(k2,-.5+Math.sin(t*.3)*.25,.42,10,__Z__), k=Math.min(6,1+Math.floor(this.f/50)%8);
    for(let i=0;i<6;i++){ const x=-2.2+i*.85, on=i<k, h=on?.12+D[i]/170*2.2:.05; slab(g,cam,x-.28,x+.28,-.28,.28,-1.1,-1.1+h,on?'"""+GD+r"""':'#2a4a8a',.95); if(on) mono(g,D[i]+' digits',cam([x-.3,0,-1.0+h]),'"""+WH+r"""',13); }
    const L=[]; for(let i=0;i<6;i++) L.push(cam([-2.2+i*.85,.4,-1.1+.12+D[i]/170*2.2])); line(g,L.slice(0,k),'#ffffff',4,.8);
    txt(g,'step '+k+': π correct to '+D[k-1]+' places',[k2.w*.07,k2.h*.12],'"""+GD+r"""',20); mono(g,'average, root of product, repeat · digits double',[k2.w*.07,k2.h*.19],'"""+WH+r"""',15);
    return 'six golden towers, one per step, each as tall as the number of correct digits of π it has found'; };""")

sp(n='02', slot=1748, when=1748, who='Euler', mode='marble', slug='euler-identity', name='e^{iπ} = −1: Interest at an Imaginary Rate', check='R.checkEuler()', zoom=1.35,
   blurb="1748 · Euler's identity as compound interest: multiply 1 by (1 + iπ/n) a million times and you land 4.71 × 10⁻⁶ from −1, exactly the π²/2n the theory predicts. Each small step turns the number a little; π of turning is half a circle.",
   eli5="This is called the most beautiful equation: e to the power i-pi plus 1 equals 0. It links five special numbers in one line. Here's a way to see it: imagine a little arrow, and each tick you turn it a tiny bit and stretch it a tiny bit. If you do it the right way, a million times, the arrow ends up pointing exactly backwards, at minus one! It's like walking halfway round a circle with tiny steps. The page does the million steps and checks where the arrow lands.",
   grown="e^{iπ} = lim (1 + iπ/n)ⁿ. With n = 2²⁰ by repeated squaring, z = −1.0000047 + 9.4×10⁻¹²i; |z + 1| = 4.71×10⁻⁶ matches the leading error π²/(2n) (the modulus (1 + π²/n²)^{n/2} − 1 ≈ π²/2n while the argument n·atan(π/n) → π). A real rate (1 + π/n)ⁿ → e^π = 23.14 and is caught. The drawing walks the points (1 + iπ/n)^k for small n on the complex plane, spiralling out and round to −1.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('marble')+r""" const cam=Vz(k2,Math.sin(t*.25)*.3,.85,10,__Z__), n=[4,8,16,32,64][Math.floor(this.f/150)%5];
    const C=[]; for(let u=0;u<=6.29;u+=.05) C.push(cam([1.4*Math.cos(u),1.4*Math.sin(u),0])); line(g,C,'#8a8378',2.5,.8); line(g,[cam([-2,0,0]),cam([2,0,0])],'#8a8378',2,.6); line(g,[cam([0,-1.8,0]),cam([0,1.8,0])],'#8a8378',2,.6);
    let re=1, im=0; const P=[cam([1.4,0,0])]; for(let k=0;k<n;k++){ const a=re-im*Math.PI/n, b=im+re*Math.PI/n; re=a; im=b; P.push(cam([1.4*re,1.4*im,.02])); } line(g,P,RD,5); P.forEach(p=>dot(g,p,4,RD)); dot(g,cam([-1.4,0,.02]),11,LA);
    txt(g,'(1 + iπ/'+n+')^'+n+' = '+re.toFixed(3)+(im>=0?' + ':' − ')+Math.abs(im).toFixed(3)+'i',[k2.w*.07,k2.h*.12],BK,20); mono(g,'n → ∞: exactly −1 · a million steps miss by 4.7 × 10⁻⁶',[k2.w*.07,k2.h*.19],RD,15);
    return 'the points (1 + iπ/n)^k walk round the unit circle; as n grows the last one lands on −1 (blue)'; };""")

sp(n='03', slot=1955, when=1955, who='a game of chance', mode='lapis', slug='e-from-random-draws', name='e: How Many Draws to Pass One?', check='R.checkDraws()', zoom=1.35,
   blurb="e from a game: add random numbers between 0 and 1 until the total passes 1. Over 300,000 games the average number of draws is 2.7183, because the chance of still being under 1 after n draws is 1/n!, and 1 + 1 + 1/2 + 1/6 + … = e.",
   eli5="Here's a game. Pick a random number between 0 and 1, like 0.4. Pick another, like 0.3, and add them: 0.7. Keep going until your total is bigger than 1. How many picks did it take? Sometimes 2, sometimes 3 or more. If you play thousands of times and average it, you always get the same strange number: 2.718..., called e, the number that also shows up in compound interest and growing populations. The page plays 300,000 games.",
   grown="Let N be the number of U(0,1) draws until the sum exceeds 1. P(N > n) = P(U₁+…+Uₙ ≤ 1) = 1/n! (the volume of the unit simplex), so E[N] = Σ_{n≥0} 1/n! = e. Simulation: 300,000 games, mean 2.7183. The series to 25 terms equals e to double precision. Playing to a total of 2 gives E[N] = e² − e ≈ 4.67 and is caught. The drawing stacks draws in columns until each crosses the line at 1.",
   draw=r"""let t=0; const r=R.lcg(9); let games=[], cur=[], tot=0, sumN=0, nG=0;
  return k2=>{ t+=.004; this.f++; if(this.f%3===0){ const u=r(); cur.push(u); tot+=u; if(tot>1){ games.push(cur); sumN+=cur.length; nG++; cur=[]; tot=0; if(games.length>24) games.shift(); } }
    """+HEAD('lapis')+r""" const cam=Vz(k2,-.45+Math.sin(t*.3)*.2,.4,10,__Z__);
    const cols=games.concat([cur]); cols.forEach((col,ci)=>{ const x=-2.4+ci*.2; let z=-1.1; col.forEach((u,j)=>{ const h=u*1.1; slab(g,cam,x-.07,x+.07,-.07,.07,z,z+h,['"""+GD+r"""','#7fb0ff','#ffffff','#f39a4a','#9a7aff'][j%5],.92); z+=h; }); });
    fill(g,[cam([-2.6,-.3,0]),cam([2.6,-.3,0]),cam([2.6,.3,0]),cam([-2.6,.3,0])],'#ff5a5a',.25); line(g,[cam([-2.6,0,0]),cam([2.6,0,0])],'#ff5a5a',3);
    txt(g,'games '+nG+' · average draws '+(nG?(sumN/nG).toFixed(3):'-'),[k2.w*.07,k2.h*.12],'"""+GD+r"""',20); mono(g,'the red line is 1 · the average tends to e = 2.71828',[k2.w*.07,k2.h*.19],'"""+WH+r"""',15);
    return 'each column is one game: random lengths stacked until they pass the red line at 1; the average count tends to e'; };""")

sp(n='04', slot=1922, when=1922, who='the Dottie number', mode='marble', slug='dottie-number', name='The Dottie Number: Press Cos Forever', check='R.checkDottie()', zoom=1.8,
   blurb="Start anywhere from −10 to 10 and press cos (radians) again and again: all 60 random starts end exactly on 0.7390851332151607, the one solution of cos x = x. Cos pulls every point toward it (Banach's fixed-point idea, 1922).",
   eli5="Get a calculator, set it to radians, type any number, and press the 'cos' button again and again and again. Whatever number you started with, the screen settles on 0.739085... and stops changing! It's like a marble rolling into the bottom of a bowl: no matter where you drop it, it ends up in the same spot. Mathematicians call that a fixed point. The page tries 60 random starting numbers, and they all end on exactly the same digits.",
   grown="Fixed point of cos: x* = 0.739085133215160641655…, the unique real solution of cos x = x (named the Dottie number by S. Kaplan, 2007). |cos′(x*)| = sin x* = 0.674 < 1, so iteration converges locally, and after one step any real start lies in [−1, 1], where cos maps into [cos 1, 1] ⊂ a contraction region; 60 random starts in [−10, 10] land on x* exactly in double precision after 400 steps. Iterating 2cos x does not settle (period-2 / chaotic) and is caught. The drawing runs cobwebs between y = cos x and y = x in 3D.",
   draw=r"""let t=0; const r=R.lcg(3); const starts=[...Array(7)].map(()=>-3+6*r());
  return k2=>{ t+=.004; this.f++; """+HEAD('marble')+r""" const cam=Vz(k2,-.35+Math.sin(t*.25)*.25,.3,10,__Z__), S=.62, steps=Math.min(40,Math.floor(this.f/6)%60);
    const cv=[]; for(let x=-3.2;x<=3.2;x+=.05) cv.push(cam([x*S,0,Math.cos(x)*S])); line(g,cv,LA,5); line(g,[cam([-3.2*S,0,-3.2*S*.35]),cam([2.2*S,0,2.2*S*.35])].map((p,i)=>p),'#8a8378',1,.01);
    line(g,[cam([-1.6*S,0,-1.6*S]),cam([1.6*S,0,1.6*S])],'#8a8378',3.5,.9);
    starts.forEach((x0,si)=>{ let x=x0; const P=[cam([x*S,(si-3)*.12,0])]; for(let k=0;k<steps;k++){ const y=Math.cos(x); P.push(cam([x*S,(si-3)*.12,y*S])); P.push(cam([y*S,(si-3)*.12,y*S])); x=y; } line(g,P,['#b5321a','#d9a21b','#1fa39a','#7a3aa0','#1f3fa0','#c86a2a','#2a7a3a'][si],3,.85); });
    dot(g,cam([R.DOTTIE*S,0,R.DOTTIE*S]),10,RD);
    txt(g,'cos, cos, cos, … → 0.7390851332',[k2.w*.07,k2.h*.12],BK,20); mono(g,'seven starts, seven cobwebs, one point',[k2.w*.07,k2.h*.19],RD,15);
    return 'cobweb paths bounce between the cos curve (blue) and the line y = x; every one spirals into the same red point'; };""")

sp(n='05', slot=1774, when=1774, who='de Moivre and Laplace', mode='lapis', slug='gaussian-integral', name='The Bell Curve Hides π', check='R.checkGauss()', zoom=1.4,
   blurb="1774 · the whole area under e^{−x²} is 1.7724538509055 by Simpson's rule, against √π = 1.7724538509055: a curve with no π in it hides π in its area. Turned into a 3D bell (two dimensions), its volume is exactly π.",
   eli5="The bell curve is the shape you get when you measure lots of things, like people's heights: most are in the middle, a few are very short or very tall. Its formula has no circles in it at all. But if you work out the total area under it, you get the square root of pi, the circle number! Why? Because if you spin the bell curve around into a 3D hill, its shape is perfectly round, and its volume is exactly pi. The page measures the area with thousands of thin strips.",
   grown="∫_{−∞}^{∞} e^{−x²} dx = √π: square it to ∬ e^{−(x²+y²)} dx dy and switch to polar coordinates, ∫₀^{2π}∫₀^∞ e^{−r²} r dr dθ = π. Simpson's rule on [−9, 9] with 4,000 strips gives 1.7724538509055 (error below 10⁻¹²). Integrating e^{−x²/2} gives √(2π) = 2.5066 and is caught. The drawing shades the 3D bell e^{−(x²+y²)}, whose volume is π.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('lapis')+r""" const cam=Vz(k2,t*.35,.55,10,__Z__), n=22, Lx=2.2; const Q=[];
    for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const x0=-Lx+2*Lx*i/n, x1=x0+2*Lx/n, y0=-Lx+2*Lx*j/n, y1=y0+2*Lx/n, f=(x,y)=>1.8*Math.exp(-(x*x+y*y)/1.1)-1; const pts=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]].map(([x,y])=>cam([x,y,f(x,y)])); const zc=f((x0+x1)/2,(y0+y1)/2); Q.push({pts,d:pts.reduce((s,p)=>s+p[2],0),zc}); }
    Q.sort((a,b)=>b.d-a.d); for(const q of Q){ const s=(q.zc+1)/1.8; fill(g,q.pts,`rgb(${Math.round(40+215*s)},${Math.round(80+130*s)},${Math.round(200-120*s)})`,.92,'rgba(255,240,180,.35)'); }
    txt(g,'∫ e^(−x²) dx = √π = 1.7724538509',[k2.w*.07,k2.h*.12],'"""+GD+r"""',20); mono(g,'spun round, the bell holds exactly π of volume',[k2.w*.07,k2.h*.19],'"""+WH+r"""',15);
    return 'the bell e^−(x²+y²) as a shaded hill; its volume is π, which is why the 1D area is √π'; };""")

sp(n='06', slot=1934, when=1934, who='Khinchin', mode='marble', slug='khinchin-constant', name="Khinchin's Constant: Every Number's Hidden Average", check='R.checkKhinchin()', zoom=1.35,
   blurb="1934 · write almost any number as a continued fraction and the geometric mean of its terms tends to 2.68545…, whatever the number. For 40 random 300-digit fractions (23,145 terms) it comes out at 2.692; the golden ratio, all 1s, is one of the rare exceptions.",
   eli5="Any number can be written as a 'continued fraction', a tower of fractions inside fractions, which gives a list of whole numbers. Pi's list starts 3, 7, 15, 1, 292... Here's the spooky part: for almost every number you could pick at random, if you average those whole numbers in a special way (multiply them and take a root), you get the same answer: 2.685... A mathematician named Khinchin proved it. The page builds 40 random numbers and checks.",
   grown="Khinchin (1934): for almost every real x with continued fraction [a₀; a₁, a₂, …], (a₁a₂…aₙ)^{1/n} → K₀ = 2.6854520010…; the terms follow the Gauss–Kuzmin law P(a = k) = −log₂(1 − 1/(k+1)²). Here: 40 random rationals p/q with 300-digit q, Euclid's algorithm in BigInt, 23,145 terms (last term of each dropped), geometric mean 2.692 (sampling error a few parts in a thousand). Exceptions have measure zero (quadratic irrationals like φ = [1; 1, 1, …] give 1; e is another). Feeding the golden ratio is caught. The drawing raises the observed term frequencies beside the Gauss–Kuzmin bars.",
   draw=r"""let t=0; const r=R.lcg(23); const cnt=new Array(11).fill(0); let tot=0;
  return k2=>{ t+=.004; this.f++; if(this.f%2===0&&tot<25000){ let q=1n, p=0n; for(let i=0;i<120;i++) q=q*10n+BigInt(Math.floor(r()*10)); p=q*BigInt(Math.floor(r()*1e6))/1000000n; for(const a of R.cf(p,q).slice(1,-1)){ const k=Number(a)>10?10:Number(a); cnt[k]++; tot++; } }
    """+HEAD('marble')+r""" const cam=Vz(k2,-.45+Math.sin(t*.3)*.2,.42,10,__Z__);
    for(let k=1;k<=10;k++){ const x=-2.4+(k-1)*.52, gk=k<10?-Math.log2(1-1/((k+1)*(k+1))):(1-[1,2,3,4,5,6,7,8,9].reduce((s,j)=>s-Math.log2(1-1/((j+1)*(j+1))),0)), ob=tot?cnt[k]/tot:0;
      slab(g,cam,x-.2,x-.02,-.15,.15,-1.1,-1.1+gk*4.5,'#9a9488',.85); slab(g,cam,x+.02,x+.2,-.15,.15,-1.1,-1.1+ob*4.5,k===1?RD:LA,.95); mono(g,k<10?String(k):'10+',cam([x-.1,0,-1.25]),BK,13); }
    txt(g,'terms counted '+tot.toLocaleString('en-US')+' · grey: Gauss–Kuzmin law',[k2.w*.07,k2.h*.12],BK,19); mono(g,'geometric mean → 2.685, for almost every number',[k2.w*.07,k2.h*.19],RD,15);
    return 'how often each term 1, 2, 3 … appears in random continued fractions (colour) beside the law that forces Khinchin\'s constant (grey)'; };""")

sp(n='07', slot=1986, when=1986, who='Conway', mode='lapis', slug='conway-look-and-say', name="Conway's Constant: Read It Aloud", check='R.checkConway()', zoom=1.35,
   blurb="1986 · read each look-and-say term aloud to get the next (1, 11, 21, 1211, 111221, …). The 45th term has 310,036 digits and the lengths grow by ×1.304 a step, Conway's λ = 1.303577…; every seed but 22 grows at the same rate.",
   eli5="Start with 1. Say what you see: 'one 1', so write 11. Now say that: 'two 1s', so write 21. Then 'one 2, one 1': 1211. Keep going! The numbers get longer and longer, and they always grow by the same amount each step, about 30% longer every time, a number called Conway's constant. Start with almost anything and you get the same growth. Only 22 is stuck: it says 'two 2s', which is 22 again, forever. The page grows 45 terms.",
   grown="Look-and-say: each term describes the run-lengths of the previous one. Conway (1986) showed every sequence (except the fixed point 22) eventually decomposes into 92 'elements' and grows by λ = 1.303577269034…, the unique positive real root of a degree-71 polynomial. From 1: term 45 has 310,036 digits; L₄₅/L₄₄ = 1.30406; from 3, the same rate. Seed 22 never grows (ratio 1) and is caught. The drawing raises term lengths on a log scale with the λⁿ line.",
   draw=r"""let t=0; let s='1'; const L=[1]; for(let i=0;i<40;i++){ s=R.say(s); L.push(s.length); } let cur='1', ci=0;
  return k2=>{ t+=.004; this.f++; if(this.f%40===0){ ci=(ci+1)%10; cur=ci?R.say(cur):'1'; } """+HEAD('lapis')+r""" const cam=Vz(k2,-.5+Math.sin(t*.3)*.25,.4,10,__Z__), k=Math.min(40,Math.floor(this.f/4)%50);
    for(let i=0;i<=k;i++){ const x=-2.5+i*.125, h=Math.log10(L[i])/Math.log10(L[40])*2.3; slab(g,cam,x-.05,x+.05,-.12,.12,-1.1,-1.1+h+.03,i%5?'#7fb0ff':'"""+GD+r"""',.92); }
    const Ln=[]; for(let i=0;i<=40;i++) Ln.push(cam([-2.5+i*.125,.3,-1.1+Math.log10(1.0*Math.pow(1.303577,i))/Math.log10(L[40])*2.3])); line(g,Ln,'#ffffff',3,.7);
    txt(g,cur.length<26?cur:cur.slice(0,24)+'…',[k2.w*.07,k2.h*.12],'"""+GD+r"""',20); mono(g,'lengths grow ×1.3036 a step (log scale; white line λⁿ)',[k2.w*.07,k2.h*.19],'"""+WH+r"""',15);
    return 'the length of each look-and-say term on a log scale; the white line grows by Conway\'s λ each step'; };""")

sp(n='08', slot=1949, when=1949, who='Kaprekar', mode='marble', slug='kaprekar-6174', name="6174: The Number Everything Falls Into", check='R.checkKaprekar()', zoom=1.4,
   blurb="1949 · arrange a 4-digit number's digits largest-first and smallest-first and subtract; every one of the 8,991 four-digit numbers with at least two different digits reaches 6174 and stays there (7641 − 1467 = 6174), within 7 steps.",
   eli5="Pick any four-digit number whose digits aren't all the same, like 3524. Arrange its digits from biggest to smallest (5432) and smallest to biggest (2345), and subtract: 5432 − 2345 = 3087. Do it again with 3087. Keep going, and within seven goes you'll always land on 6174. And 6174 turns into itself: 7641 − 1467 = 6174! An Indian maths teacher, Kaprekar, found it. The page tries all 8,991 numbers.",
   grown="Kaprekar's routine K(n) = (digits descending) − (digits ascending), with leading zeros kept (4 digits). D. R. Kaprekar (1949): 6174 is the unique nontrivial fixed point; all 8,991 four-digit numbers with ≥2 distinct digits reach it in ≤7 iterations (counts by steps 0–7: 1, 356, 519, 2,124, 1,124, 1,379, 1,508, 1,980). With 5 digits there is no single fixed point (cycles) and it is caught. The drawing drops numbers down a funnel ring by ring into 6174.",
   draw=r"""let t=0; const r=R.lcg(11); const balls=[];
  return k2=>{ t+=.004; this.f++; for(let i=balls.length-1;i>=0;i--){ if(this.f-balls[i].born>30*balls[i].path.length+60) balls.splice(i,1); } if(balls.length<70&&this.f%3===0){ let n; do{ n=1000+Math.floor(r()*9000); }while(new Set(String(n)).size<2); const path=[n]; while(path[path.length-1]!==6174&&path.length<9) path.push(R.kap(path[path.length-1],4)); balls.push({path,born:this.f,a:r()*6.28}); }
    """+HEAD('marble')+r""" const cam=Vz(k2,t*.3,.55,10,__Z__);
    for(let s=0;s<=7;s++){ const rr=2.2-s*.28, z=1-s*.27, P=[]; for(let u=0;u<=6.3;u+=.1) P.push(cam([rr*Math.cos(u),rr*Math.sin(u),z])); line(g,P,s===7?RD:'#8a8378',s===7?4:2,.8); }
    for(const b of balls){ const st=Math.min(b.path.length-1,Math.floor((this.f-b.born)/30)); const s=7-(b.path.length-1-st), rr=2.2-s*.28, z=1-s*.27, a=b.a+(this.f-b.born)*.01; const p=cam([rr*Math.cos(a),rr*Math.sin(a),z]); dot(g,p,b.path[st]===6174?9:8,b.path[st]===6174?RD:LA); }
    dot(g,cam([0,0,1-7*.27-.1]),14,RD); txt(g,'every 4-digit number falls to 6174',[k2.w*.07,k2.h*.12],BK,20); mono(g,'7641 − 1467 = 6174 · at most 7 steps',[k2.w*.07,k2.h*.19],RD,15);
    return 'numbers ride a funnel down one ring per Kaprekar step; all of them end at 6174 at the bottom'; };""")

sp(n='09', slot=1916, when=1916, who='Sommerfeld', mode='lapis', slug='fine-structure-constant', name='1/137: The Number With No Units', check='R.checkAlpha()', zoom=1.35,
   blurb="1916 · the fine-structure constant α = e²/(4π ε₀ ħ c) from the electron's charge, Planck's constant, the speed of light and the vacuum permittivity: 1/α = 137.035999, a pure number with no units, the same in every system of measurement.",
   eli5="Most numbers in physics come with units, like metres or seconds, so they change if you measure in feet instead. But a few special numbers have no units at all, so every alien civilisation would get exactly the same value. The most famous is about 1/137. It tells you how strongly light and electrons grab each other. In the simplest picture of a hydrogen atom, its electron goes 137 times slower than light! The page builds it from four measured constants.",
   grown="α = e²/(4πε₀ħc) with e = 1.602176634×10⁻¹⁹ C, h = 6.62607015×10⁻³⁴ J s (both exact in the 2019 SI), c exact, ε₀ = 8.8541878128×10⁻¹² F/m (CODATA 2018): 1/α = 137.035999. In the Bohr model the ground-state electron speed is αc. Using h for ħ gives 861.02 and is caught. The drawing circles an electron at αc while a light ray laps it 137 times.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('lapis')+r""" const cam=Vz(k2,Math.sin(t*.2)*.3,.7,10,__Z__), a=this.f*.002, b=a*137.036/40;
    for(let i=0;i<137;i++){ const u=i/137*6.2832; dot(g,cam([1.9*Math.cos(u),1.9*Math.sin(u),0]),2.2,i%10?'#7fb0ff':'"""+GD+r"""'); }
    const P=[]; for(let u=0;u<=6.3;u+=.05) P.push(cam([1.1*Math.cos(u),1.1*Math.sin(u),0])); line(g,P,'#3a5ab0',3); dot(g,cam([0,0,0]),12,'#ff7a5a');
    dot(g,cam([1.1*Math.cos(a),1.1*Math.sin(a),0]),9,'"""+GD+r"""'); const L=[]; for(let k=0;k<12;k++){ const u=b-k*.06; L.push(cam([1.9*Math.cos(u),1.9*Math.sin(u),.05])); } line(g,L,'#ffffff',5,.9);
    txt(g,'1/α = 137.035999',[k2.w*.07,k2.h*.12],'"""+GD+r"""',22); mono(g,'e² / 4π ε₀ ħ c · no units, the same everywhere',[k2.w*.07,k2.h*.19],'"""+WH+r"""',15);
    return 'a gold electron circles the nucleus while a white streak of light races round the outer ring of 137 beads (speeds not to scale)'; };""")

sp(n='10', slot=1865, when=1865, who='Maxwell', mode='marble', slug='light-from-coils-and-capacitors', name='Light Is Electricity and Magnetism', check='R.checkLight()', zoom=1.35,
   blurb="1865 · the speed of an electromagnetic wave is 1/√(μ₀ ε₀), from two constants measured with coils and capacitors, and it comes out at 299,792,458.0 m/s, the speed of light: light is electricity and magnetism chasing each other.",
   eli5="Long ago, scientists measured how strongly magnets and electric charges push on things, using coils of wire and metal plates. James Clerk Maxwell put those two numbers into his equations and discovered something amazing: a wave of electricity and magnetism would travel at exactly the speed of light. So light IS a wave of electricity and magnetism! The page multiplies the two measured numbers and gets light's speed, to the metre.",
   grown="Maxwell's equations in vacuum give a wave equation with speed c = 1/√(μ₀ε₀). With μ₀ = 1.25663706212×10⁻⁶ N/A² and ε₀ = 8.8541878128×10⁻¹² F/m (CODATA 2018), c = 299,792,458.0 m/s, matching the defined value (exact since 1983). Using μ₀ a thousand times too large gives 9.48×10⁶ m/s and is caught. The drawing sends crossed electric (red) and magnetic (blue) waves down the axis.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('marble')+r""" const cam=Vz(k2,-.6+Math.sin(t*.25)*.2,.35,10,__Z__), ph=this.f*.08; const E=[], B=[];
    for(let x=-2.6;x<=2.6;x+=.04){ const v=Math.sin(x*3-ph); E.push(cam([x,0,v*.9])); B.push(cam([x,v*.9,0])); if(Math.abs((x*10)%3)<.3){ line(g,[cam([x,0,0]),cam([x,0,v*.9])],RD,2,.45); line(g,[cam([x,0,0]),cam([x,v*.9,0])],LA,2,.45); } }
    line(g,[cam([-2.7,0,0]),cam([2.8,0,0])],BK,2.5); line(g,E,RD,5); line(g,B,LA,5);
    txt(g,'c = 1/√(μ₀ε₀) = 299,792,458 m/s',[k2.w*.07,k2.h*.12],BK,20); mono(g,'electric (red) and magnetic (blue), each making the other',[k2.w*.07,k2.h*.19],RD,15);
    return 'a light wave: the electric field (red) and magnetic field (blue) rise and fall at right angles as the wave runs along'; };""")

sp(n='11', slot=1888, when=1888, who='Rydberg and Bohr', mode='lapis', slug='rydberg-red-line', name="Hydrogen's Red Line, From Five Constants", check='R.checkRydberg()', zoom=1.35,
   blurb="1888 · the Rydberg constant R∞ = α² mₑ c / 2h = 10,973,731.57 per metre; corrected for the proton's recoil, the jump from level 3 to 2 predicts hydrogen's red line at 656.470 nm in vacuum (measured 656.46): the colour of every hydrogen glow in the universe.",
   eli5="When hydrogen gas glows, as it does in pink nebulas in space, it shines a very particular red. Not just any red: always exactly the same shade, everywhere in the universe, for billions of years. That's because the electron in hydrogen can only sit on certain 'steps', and the red light comes from jumping from step 3 to step 2. Using just a handful of the universe's fixed numbers, the page works out the exact colour of that red.",
   grown="R∞ = α²mₑc/(2h) = 10,973,731.57 m⁻¹ (CODATA 10,973,731.568160). Hydrogen: R_H = R∞/(1 + mₑ/mₚ) = 10,967,758 m⁻¹; Balmer Hα (n = 3 → 2): 1/λ = R_H(1/4 − 1/9), λ = 656.470 nm in vacuum (measured 656.46 nm; 656.28 nm in air). Rydberg's empirical formula (1888) was explained by Bohr's model (1913). Omitting the reduced-mass correction gives 656.112 nm and is caught. The drawing stacks the energy levels and drops an electron 3 → 2, emitting a red photon.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('lapis')+r""" const cam=Vz(k2,-.4+Math.sin(t*.25)*.2,.35,10,__Z__), lv=n=>-1.1+2.2*(1-1/(n*n)), ph=(this.f%160)/160;
    for(let n=1;n<=6;n++) slab(g,cam,-1.6,1.6,-.25,.25,lv(n),lv(n)+.03,n===2||n===3?'"""+GD+r"""':'#7fb0ff',.9);
    for(let n=1;n<=4;n++) mono(g,'n = '+n,cam([-2.1,0,lv(n)]),'"""+WH+r"""',13);
    const ez=ph<.5?lv(3):lv(2); dot(g,cam([0,0,ez+.1]),11,'#ffffff');
    if(ph>.45){ const P=[]; for(let x=0;x<=2.6*(ph-.45)/.55;x+=.03) P.push(cam([x+.2,0,lv(2.5)+.12*Math.sin(x*18)])); line(g,P,'#ff2a2a',5); }
    const sx=k2.w*.62, sw=k2.w*.32, sy=k2.h*.86; const gr=g.createLinearGradient(sx,0,sx+sw,0); ['#7a00ff','#0040ff','#00c0ff','#00ff60','#ffff00','#ff8000','#ff0000'].forEach((c,i)=>gr.addColorStop(i/6,c)); g.fillStyle=gr; g.globalAlpha=.35; g.fillRect(sx,sy,sw,16); g.globalAlpha=1; [656.47,486.27,434.17,410.29].forEach(l=>{ const x=sx+(l-400)/300*sw; g.fillStyle='#fff'; g.fillRect(x-1.5,sy-4,3,24); });
    txt(g,'3 → 2: 656.470 nm',[k2.w*.07,k2.h*.12],'"""+GD+r"""',22); mono(g,'R∞ = α² mₑ c / 2h · with the proton\'s recoil',[k2.w*.07,k2.h*.19],'"""+WH+r"""',15);
    return 'hydrogen\'s energy steps; the electron drops from 3 to 2 and throws out a red photon; below, the four visible Balmer lines on the spectrum'; };""")

sp(n='12', slot=1908, when=1908, who='Minkowski', mode='marble', slug='spacetime-interval', name='The One Length Everyone Agrees On', check='R.checkInterval()', zoom=1.4,
   blurb="1908 · for 5,000 random events seen from observers moving at up to 99% of light speed, times and distances change (clocks slow, rulers shrink) but c²t² − x² stays the same to 3 × 10⁻¹³ (relative): the spacetime interval.",
   eli5="Einstein discovered that if you zoom past someone very fast, you'll disagree about how much time passed and how far apart things were: your clocks tick differently! It sounds like nothing is fixed. But there's one special combination that everyone agrees on: time-squared minus distance-squared (in the right units). Minkowski called it the interval. It's like the shadow of a stick: the shadow changes as you turn it, but the stick's length doesn't. The page checks 5,000 events from fast-moving viewpoints.",
   grown="Lorentz boost: t′ = γ(t − βx), x′ = γ(x − βt), γ = 1/√(1 − β²) (c = 1). The interval s² = t² − x² is invariant: s′² = s² identically. 5,000 random events, |β| < 0.99: maximum relative change 2.8×10⁻¹³ (rounding). A Galilean change of frame (t′ = t, x′ = x − βt) changes s² by up to 41× relative and is caught. The drawing turns the light cone with a hyperbola of fixed interval along which a boosted event slides.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('marble')+r""" const cam=Vz(k2,t*.25,.45,10,__Z__);
    for(let k=0;k<24;k++){ const u=k/24*6.2832; fill(g,[cam([0,0,0]),cam([1.8*Math.cos(u),1.8*Math.sin(u),1.8]),cam([1.8*Math.cos(u+.262),1.8*Math.sin(u+.262),1.8])],'#e8c87a',.28,null); fill(g,[cam([0,0,0]),cam([1.8*Math.cos(u),1.8*Math.sin(u),-1.8]),cam([1.8*Math.cos(u+.262),1.8*Math.sin(u+.262),-1.8])],'#e8c87a',.18,null); }
    const H=[]; for(let r=-1.6;r<=1.6;r+=.04) H.push(cam([r,0,Math.sqrt(.64+r*r)])); line(g,H,RD,5);
    const b=Math.sin(t*1.5)*.9, gg=1/Math.sqrt(1-b*b), T=gg*.8, X=gg*b*.8; dot(g,cam([X,0,T]),11,LA); line(g,[cam([0,0,0]),cam([X,0,T])],LA,3,.8);
    txt(g,'t² − x² = 0.64 for every observer',[k2.w*.07,k2.h*.12],BK,20); mono(g,'β = '+b.toFixed(2)+' · t = '+T.toFixed(2)+', x = '+X.toFixed(2)+' · interval unchanged',[k2.w*.07,k2.h*.19],RD,15);
    return 'the light cone (gold) and a hyperbola of fixed interval (red); seen from different speeds the event (blue) slides along it, never off it'; };""")

sp(n='13', slot=1982, when=1982, who='Fredkin and Toffoli', mode='lapis', slug='reversible-automaton', name='Nothing Is Ever Lost: A Reversible World', check='R.checkReversible()', zoom=1.35,
   blurb="1980s · each new row is rule 30 of the last row XOR the row before it. 128 cells run forward 600 steps into apparent chaos, then, with the last two rows swapped, the same rule runs them back to the exact starting rows, 0 cells wrong: no information is destroyed.",
   eli5="Imagine a row of 128 little lights that change by a rule each tick. After 600 ticks it looks like total random mess. Surely you could never work out how it started? But this rule has a secret: it's reversible. Swap the last two rows and run the same rule again, and the mess un-mixes itself, tick by tick, all the way back to exactly the starting pattern. Not one light wrong! Physicists think our universe is like this too: information never really disappears. The page runs it forward and back.",
   grown="Second-order cellular automaton (Fredkin; Toffoli and Margolus, 1980s): xₜ₊₁ = f(xₜ) ⊕ xₜ₋₁, here f = elementary rule 30 on a 128-cell ring. The map (xₜ₋₁, xₜ) → (xₜ, xₜ₊₁) is a bijection with inverse obtained by swapping the pair, so any f gives a reversible dynamics. 600 steps forward, 600 back: 0 cells differ. Without the XOR (plain rule 30, irreversible) the backward run leaves 118 cells wrong and is caught. The drawing builds the spacetime diagram forward, then unbuilds it.",
   draw=r"""let t=0; const N=64, T=60, r=R.lcg(31); const a0=new Uint8Array(N).map(()=>r()<.5?1:0), b0=new Uint8Array(N); b0.set(a0); const rows=[a0,b0]; for(let i=0;i<T;i++){ rows.push(R.step(rows[rows.length-2],rows[rows.length-1],30,true)); }
  return k2=>{ t+=.004; this.f++; """+HEAD('lapis')+r""" const cam=Vz(k2,-.5+Math.sin(t*.25)*.25,.6,10,__Z__), ph=(this.f%400)/200, k=ph<1?Math.floor(ph*T):Math.floor((2-ph)*T);
    for(let j=0;j<=Math.min(k,T);j++){ const row=rows[j+1], y=-1.5+j*3/T; for(let i=0;i<N;i++) if(row[i]){ const x=-2.4+i*4.8/N; slab(g,cam,x,x+4.8/N*.9,y,y+3/T*.9,0,j===k?.18:.06,j===k?'#ffffff':(j<3?'"""+GD+r"""':'#7fb0ff'),.92); } }
    txt(g,(ph<1?'forward ':'backward ')+'step '+k+' of '+T,[k2.w*.07,k2.h*.12],'"""+GD+r"""',20); mono(g,'xₜ₊₁ = rule30(xₜ) XOR xₜ₋₁ · runs back to the exact start',[k2.w*.07,k2.h*.19],'"""+WH+r"""',15);
    return 'the history of a reversible automaton building up row by row, then unwinding to its golden starting rows'; };""")

sp(n='14', slot=None, when=None, who='all thirteen', mode='marble', slug='hopfield-memory', name='Memory That Persists, and the Ledger', check='R.checkAll(U)', zoom=1.5,
   blurb="120 on/off neurons store 6 random patterns in their wiring by Hebb's rule. Given each pattern with a quarter of its cells flipped, the network settles back onto the original (overlaps 1.00). The same neurons with random wiring recall nothing. Then a blind colony, and the ledger.",
   eli5="How does a brain remember? One idea: memories live in the connections between brain cells. When two cells fire together, their link gets stronger. This page builds a tiny brain of 120 cells and teaches it 6 pictures that way. Then it shows the brain a damaged version of each picture, with a quarter of the dots wrong, and the brain fixes it all by itself, settling back to the perfect original, like a ball rolling back into its valley. A brain with random links can't do it. Then, like always, the page re-checks every page this world has ever built.",
   grown="Hopfield (1982): N = 120 ±1 neurons, symmetric weights W = (1/N) Σ_μ ξ^μ ξ^μᵀ (zero diagonal), P = 6 patterns (load 0.05, below the 0.138N capacity); asynchronous updates sᵢ ← sign(Σⱼ Wᵢⱼ sⱼ) decrease the energy E = −½ sᵀWs, so stored patterns are attractors. Cues with 25% flipped bits recall overlaps 1.00 for all six. Control: random symmetric weights of the same scale give mean overlap 0.14 (no memory); caught as blind. Then the thirteen checks, a blind colony rejected, and the cumulative ledger below. The drawing rolls a state down an energy landscape into a valley while a 12×10 grid cleans itself up.",
   draw=r"""let t=0; const H=R.hopfield(120,6,41,false); let k=0, s=null, tgt=null; const r=R.lcg(77), res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; this.f++; if(!s||this.f%180===0){ k=(k+1)%6; tgt=H.pats[k]; s=Int8Array.from(tgt).map(v=>r()<.3?-v:v); } if(this.f%3===0){ const i=Math.floor(r()*120); let h=0; for(let j=0;j<120;j++) h+=H.W[i*120+j]*s[j]; s[i]=h>=0?1:-1; }
    """+HEAD('marble')+r""" const cam=Vz(k2,t*.2,.6,10,__Z__); let m=0; for(let i=0;i<120;i++) m+=s[i]*tgt[i]; m/=120;
    const Q=[]; const n=20; for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const f=(x,y)=>-.9*Math.exp(-((x-1)**2+(y-.6)**2)*1.2)-.8*Math.exp(-((x+1.1)**2+(y+.4)**2)*1.4)-.7*Math.exp(-((x+.2)**2+(y-1.4)**2)*1.6)+.25*Math.sin(x*2)*Math.cos(y*2); const x0=-2.2+4.4*i/n, y0=-2.2+4.4*j/n, d=4.4/n; const pts=[[x0,y0],[x0+d,y0],[x0+d,y0+d],[x0,y0+d]].map(([x,y])=>cam([x,y,f(x,y)])); const z=f(x0+d/2,y0+d/2); Q.push({pts,z,dd:pts.reduce((s,p)=>s+p[2],0)}); }
    Q.sort((a,b)=>b.dd-a.dd); for(const q of Q){ const v=Math.max(0,Math.min(1,(q.z+1)/1.4)); fill(g,q.pts,`rgb(${Math.round(60+180*v)},${Math.round(90+120*v)},${Math.round(170+40*v)})`,.9,'rgba(255,255,255,.25)'); }
    const bx=1-(1-m)*1.6, by=.6-(1-m)*.8; dot(g,cam([bx,by,-.9*Math.exp(-((bx-1)**2+(by-.6)**2)*1.2)+.15]),12,RD);
    const gx=k2.w*.72, gy=k2.h*.3, cs=k2.w*.018; for(let i=0;i<120;i++){ g.fillStyle=s[i]>0?'#2a1a0e':'#f3ead8'; g.fillRect(gx+(i%12)*cs,gy+Math.floor(i/12)*cs,cs-1,cs-1); }
    txt(g,'recall: overlap '+m.toFixed(2)+' with memory '+(k+1)+' of 6',[k2.w*.07,k2.h*.12],BK,19);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#b5321a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'a damaged memory (the 12×10 grid) repairs itself as the state, the red ball, rolls into its valley · red tiles: the thirteen pages, re-proved · the ledger of every batch is below'; };""")

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
ART = ART.replace("const P={crt:","const P={lapis:['#3566c8','#122a66','#081433'],marble:['#faf6ee','#c9c1b2','#3a3428'],crt:")
ART = ART.replace("||kind==='crt'||kind==='beige'){","||kind==='crt'||kind==='beige'||kind==='lapis'||kind==='marble'){")
assert "lapis:['#3566c8'" in ART and "kind==='lapis'" in ART

def slot_svg(slot, when, who):
    W=620; H=96; x0=40; x1=W-40; xs=lambda y: x0+(y-1730)/270*(x1-x0)
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="%s">'%(W,H,('thirteen eternals, 1748 to 1986' if slot is None else '%s, %d'%(who,int(when))))]
    s.append('<rect x="%d" y="40" width="%d" height="14" fill="#122a66"/>'%(x0-6,x1-x0+12))
    for y in range(1730,2001,10):
        x=xs(y); s.append('<rect x="%.1f" y="40" width="1.5" height="%d" fill="#f3c64a"/>'%(x-0.75, 14 if y%50==0 else 6))
    for y in SLOTS:
        x=xs(y); on=(slot is None) or (y==slot)
        s.append('<rect x="%.1f" y="%d" width="3" height="%d" fill="%s"/>'%(x-1.5,30 if on else 36,(30 if on else 22),'#b5321a' if on else '#3566c8'))
    if slot is not None:
        x=xs(slot); s.append('<text x="%.1f" y="24" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#b5321a">%d</text>'%(min(max(x,60),W-60),int(when)))
        s.append('<text x="%d" y="88" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#122a66">%s</text>'%(W//2,who))
    else: s.append('<text x="%d" y="88" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#122a66">thirteen things that never change, 1748 → 1986</text>'%(W//2))
    s.append('<text x="%d" y="52" font-size="10" font-family="Georgia,serif" fill="#f3c64a">1730</text><text x="%d" y="52" font-size="10" font-family="Georgia,serif" fill="#f3c64a" text-anchor="end">2000</text>'%(x0-2,x1+2))
    s.append('</svg>'); return ''.join(s)
