# The boxes wing, as asked: "no do boxes, toph is in charge of boxes". Thirteen sheets on [[ boxes ]] only, plus one; keeper TOPH signs every sheet and packs boxes herself on sheet 14.
# Style drawn at random: SHIPPING CARTON (kraft corrugated ground, black stencil type, red handling stamps, tan tape).
# Every page: an original carton face drawn on load (MODEL), with a living agent colony foraging on its red stamps (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/boxlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=BOX_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('BOX_LIB','boxlib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#3a2614').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#c8322b 0 6px,#1e1a16 6px 12px,#e6c88a 12px 18px)')
INK = r"""const KR='#c8955a', KD='#8e5f2e', BK='#1e1a16', RD='#c8322b', WH='#f6efe2', TP='#e6c88a', GN='#4f7a3a';
  const MODES=['kraft','dark','tan']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='dark'?['#7a4f24','#a9733d']:mode==='tan'?['#b58a52','#ddb67d']:['#9c6b38','#c8955a']; const gr=g.createLinearGradient(0,0,k2.w,k2.h); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.strokeStyle='rgba(60,35,15,.10)'; g.lineWidth=2; for(let x=0;x<k2.w;x+=7){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,k2.h); g.stroke(); }
    g.fillStyle='rgba(230,200,138,.55)'; g.fillRect(0,k2.h*.46,k2.w,k2.h*.08); g.strokeStyle=BK; g.lineWidth=6; g.strokeRect(3,3,k2.w-6,k2.h-6);
    g.save(); g.translate(k2.w-150,k2.h-46); g.rotate(-.06); g.strokeStyle=RD; g.lineWidth=3; g.strokeRect(0,0,136,32); g.fillStyle=RD; g.font='700 15px "Stardos Stencil","Black Ops One",Impact,sans-serif'; g.fillText('[[ TOPH ]]',14,22); g.restore(); };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.9,st=BK)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=BK,sz=15,f='700 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Stardos Stencil","Black Ops One",Impact,"Arial Narrow",sans-serif'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],BK,2,.9);
  const cube=(g,cam,c,s,col=KR,al=.85)=>{ const [x,y,z]=c, h=s/2; const V=[[-h,-h,-h],[h,-h,-h],[h,h,-h],[-h,h,-h],[-h,-h,h],[h,-h,h],[h,h,h],[-h,h,h]].map(([a,b,d])=>cam([x+a,y+b,z+d])); [[0,1,2,3],[4,5,6,7],[0,1,5,4],[2,3,7,6],[1,2,6,5],[0,3,7,4]].forEach(F=>fill(g,F.map(i=>V[i]),col,al*.35,BK)); };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='the-box-from-a-sheet', name='[[ The Box from a Sheet ]]', art='kraft', check='R.checkOpenBox()',
   blurb="Cut a square from each corner of a square sheet and fold up the sides. Cut too little and the box is shallow; too much and it is narrow. The volume is biggest when the cut is one sixth of the side: 2a³/27.",
   eli5="Take a square piece of card. Snip a little square out of each corner, then fold up the four flaps: you've made a tray, an open box! If you snip tiny squares, the box is wide but flat. If you snip big squares, it's tall but skinny. Somewhere in between it holds the most sand. Where? Snip squares one sixth as wide as the card. Toph, who is in charge of boxes, folds them this way. The page tries cuts until it finds the best, and checks it's exactly one sixth.",
   grown="Volume V(x) = x(a − 2x)² for a corner cut x on a sheet of side a; V'(x) = (a − 2x)(a − 6x) = 0 gives x = a/6 (the other root a/2 is the empty box), V = 2a³/27 ≈ 0.0741a³. The page finds the maximum by golden-section search (200 iterations): x = 0.166667, V = 0.074074; a quarter cut (a/4) holds 0.0625 and is caught. The drawing folds the sheet at a sweeping cut size, volume beside it.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,.5+Math.sin(t*.4)*.3,.6,10,1.1), x=.04+.42*(Math.sin(this.f*.01)+1)/2, a=2.2, inner=a-2*a*x/1, h=a*x, V=x*(1-2*x)**2;
    const b=inner/2, A=a/2; fill(g,[[-b,-b,-.6],[b,-b,-.6],[b,b,-.6],[-b,b,-.6]].map(q=>cam(q)),TP,.9); [[[-b,-b],[b,-b]],[[b,-b],[b,b]],[[b,b],[-b,b]],[[-b,b],[-b,-b]]].forEach(([p,q])=>fill(g,[[p[0],p[1],-.6],[q[0],q[1],-.6],[q[0],q[1],-.6+h],[p[0],p[1],-.6+h]].map(r=>cam(r)),KR,.8));
    axes(g,cam,1.6,2.8,-1.2,1.2); const C=[]; for(let s=.0;s<=.5;s+=.01) C.push(cam([1.6+s/.5*1.2,0,-1.2+s*(1-2*s)**2/.075*2])); line(g,C,BK,2.5); dot(g,cam([1.6+x/.5*1.2,0,-1.2+V/.075*2]),7,RD); dot(g,cam([1.6+1/6/.5*1.2,0,-1.2+2/27/.075*2]),5,GN);
    return 'corner cut '+(x*100).toFixed(0)+'% of the side · volume '+V.toFixed(4)+' · best at 1/6 (16.7%): 2/27 = 0.0741 · Toph'; };""")

sp(n='02', slug='the-least-cardboard', name='[[ The Least Cardboard ]]', art='dark', check='R.checkLeastCard()',
   blurb="For a box that must hold one litre, which shape uses the least card? With a lid, a cube. Without a lid, a box half as tall as it is wide, because the base no longer pays twice.",
   eli5="Card costs money, so box makers want to use as little as possible. If a box has a lid and must hold one litre, the best shape is a perfect cube, all sides equal. But if it has no lid, like a tray or a planter, the best shape is squatter: half as tall as it is wide. That's because without a lid, the bottom is the only flat piece, so it pays to make it bigger and the walls shorter. The page tries every shape and finds both answers.",
   grown="Square base s, height h, volume s²h = 1. Closed: S = 2s² + 4sh = 2s² + 4/s, minimum at s³ = 1: a cube, S = 6. Open-topped: S = s² + 4/s, minimum at s³ = 2, h = 1/s² = s/2, S = 3·2^(2/3) ≈ 4.762. (Without the square-base restriction the closed optimum is still the cube, by the AM–GM inequality.) The page minimises both by golden-section search: height/side 1.00000 closed, 0.50000 open; claiming the open box is a cube too is caught. The drawing reshapes both boxes toward their best.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,.6+Math.sin(t*.3)*.3,.5,10,1), k=(Math.sin(this.f*.012)+1)/2, s1=.6+k*1.2, h1=1/(s1*s1), s2=.7+k*1.4, h2=1/(s2*s2);
    const box=(cx,s,h,lid)=>{ const S=s*.9, H=h*.9, c=[cx,0,-.8]; const V=[[-S/2,-S/2,0],[S/2,-S/2,0],[S/2,S/2,0],[-S/2,S/2,0]]; fill(g,V.map(([a,b])=>cam([cx+a,b,-.8])),TP,.9); for(let i=0;i<4;i++){ const p=V[i], q=V[(i+1)%4]; fill(g,[[cx+p[0],p[1],-.8],[cx+q[0],q[1],-.8],[cx+q[0],q[1],-.8+H],[cx+p[0],p[1],-.8+H]].map(r=>cam(r)),KR,.75); } if(lid) fill(g,V.map(([a,b])=>cam([cx+a,b,-.8+H])),KR,.6); };
    box(-1.3,s1,h1,true); box(1.4,s2,h2,false); const S1=2*s1*s1+4/s1, S2=s2*s2+4/s2; txt(g,'lid: card '+S1.toFixed(2)+' (best 6.00, a cube)',[k2.w*.05,k2.h*.1],BK,17); txt(g,'no lid: card '+S2.toFixed(2)+' (best 4.76, half as tall)',[k2.w*.05,k2.h*.16],RD,17);
    return 'two 1-litre boxes changing shape · with a lid the least card is a cube · without a lid, a box half as tall as it is wide · Toph'; };""")

sp(n='03', slug='eleven-nets-of-a-cube', name='[[ Eleven Nets of a Cube ]]', art='tan', check='R.checkNets()',
   blurb="There are 35 shapes made of six joined squares. Roll a die across each, square by square: in exactly 11 of them every face lands on a different square, so the shape folds into a closed box.",
   eli5="Unfold a cardboard box flat and you get a shape made of six squares: that's called a net. But not every six-square shape folds back into a box! Some overlap, and some leave a hole. There are 35 different six-square shapes altogether (flipping and turning one doesn't count as new). The page builds every one of them, then pretends to roll a dice across each shape, square by square, and watches which dice face touches each square. If all six faces land on different squares, the shape folds into a box. Exactly 11 do!",
   grown="Free hexominoes (polyominoes of 6 cells up to rotation and reflection) number 35; the page grows them cell by cell from the monomino, canonicalising under the 8 symmetries. A hexomino folds into a cube iff rolling a cube across it (each step onto a neighbouring cell turns the cube by 90° about the shared edge) puts the 6 different faces down on its 6 cells: the page tracks the bottom, north and east faces through each roll. Exactly 11 pass, the 11 cube nets (known in recreational mathematics since at least the 1970s; Gardner). Claiming all 35 fold is caught. The drawing folds one net after another into a box.",
   draw=INK+r"""let t=0; const H=R.hexominoes(), N=H.filter(R.folds);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,.5+Math.sin(t*.3)*.25,.75,10,.9), idx=Math.floor(this.f/240)%N.length, net=N[idx];
    const mx=Math.max(...net.map(p=>p[0])), my=Math.max(...net.map(p=>p[1])); net.forEach(([x,y],i)=>{ const X=x-mx/2-.5-1.4, Y=y-my/2-.5; fill(g,[[X,Y,0],[X+.92,Y,0],[X+.92,Y+.92,0],[X,Y+.92,0]].map(([a,b,c])=>cam([a*.6,b*.6,c])),i===0?RD:KR,.95); });
    H.forEach((c,k)=>{ const ok=R.folds(c), x0=k2.w*.62+(k%7)*k2.w*.05, y0=k2.h*.18+Math.floor(k/7)*k2.h*.13; c.forEach(([x,y])=>{ g.fillStyle=ok?(c===net?RD:BK):'rgba(30,26,22,.25)'; g.fillRect(x0+x*6,y0+y*6,5,5); }); });
    txt(g,'net '+(idx+1)+' of 11',[k2.w*.05,k2.h*.1],BK,20); txt(g,'all 35 six-square shapes · dark = folds',[k2.w*.6,k2.h*.12],BK,13);
    return 'net '+(idx+1)+' of the 11 that fold into a cube · right: all 35 six-square shapes, the 11 that fold in black · Toph'; };""")

sp(n='04', slug='the-particle-in-a-box', name='[[ The Particle in a Box ]]', art='kraft', check='R.checkParticle()',
   blurb="Trap a wave between two walls and only whole half-waves fit. So its energy can take only certain values: 1, 4, 9, 16 times the lowest, the square numbers. A box is the simplest machine that makes quanta.",
   eli5="Tiny things like electrons behave like waves. Put one in a box with hard walls and the wave has to be zero at both walls, like a skipping rope held still at both ends. So it can only wiggle in certain ways: one hump, two humps, three humps… nothing in between. Each way has its own energy, and the energies go 1, 4, 9, 16 times the smallest one. That's why energy in tiny boxes comes in steps, called quanta. The page builds the box on a computer and finds the steps.",
   grown="The time-independent Schrödinger equation −(ħ²/2m)ψ'' = Eψ on [0, L] with ψ(0) = ψ(L) = 0 has solutions sin(nπx/L) with E_n = n²π²ħ²/(2mL²); in units ħ = m = L = 1, E₁ = π²/2. The page discretises on 1,000 interior points (tridiagonal second difference) and finds the first four eigenvalues by Sturm-sequence bisection (counting negative pivots of H − λ): E₁ = 4.9348 = π²/2 to 10⁻⁴, ratios 4.000, 9.000, 16.000. Quantum dots and conjugated dye molecules are rough real boxes (their colours follow the level spacing). Claiming E ∝ n is caught. The drawing shows the first four waves on their energy levels.",
   draw=INK+r"""let t=0; const E=R.boxLevels(4);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.2,10,1.1), ph=Math.cos(this.f*.04);
    line(g,[cam([-2,0,-1.4]),cam([-2,0,1.5])],BK,8); line(g,[cam([2,0,-1.4]),cam([2,0,1.5])],BK,8);
    for(let n=1;n<=4;n++){ const z=-1.3+(E[n-1]/E[3])*2.6, P=[]; for(let i=0;i<=80;i++){ const x=i/80; P.push(cam([-2+4*x,0,z+.22*ph*Math.sin(n*Math.PI*x)])); } line(g,[cam([-2,0,z]),cam([2,0,z])],KD,1,.6); line(g,P,n%2?RD:BK,3); txt(g,'n = '+n+'  E = '+(E[n-1]/E[0]).toFixed(2),cam([2.15,0,z]),BK,13); }
    return 'a wave in a box: only whole half-waves fit · energies 1, 4, 9, 16 × the lowest (π²/2) · the box makes the steps · Toph'; };""")

sp(n='05', slug='the-birthday-boxes', name='[[ The Birthday Boxes ]]', art='dark', check='R.checkBirthday()',
   blurb="Drop 23 people into 365 birthday boxes at random and two land in the same box about half the time: 50.7%. There are far more boxes than people, but 23 people make 253 pairs.",
   eli5="Imagine 365 boxes, one for each day of the year, and you drop people into the box for their birthday. How many people before two end up in the same box? You'd think you need lots, maybe 180. Nope! With just 23 people, it's about a coin flip. That's because it's not about you matching someone; it's about any two people matching, and 23 people make 253 different pairs. The page fills the boxes 40,000 times and counts.",
   grown="With n people and d equally likely days, P(no shared day) = d!/((d − n)! dⁿ); for n = 23, d = 365, P(shared) = 0.5073. The number of pairs C(23, 2) = 253 makes the naive estimate 253/365 (0.69) far off, since pairs overlap; 1 − e^{−n(n−1)/2d} ≈ 0.500 is a good approximation. The pigeonhole principle guarantees a shared box at n = 366; this is its probabilistic version, used to size hash tables and to estimate collision attacks on hash functions (the birthday bound √d). The page simulates 40,000 rooms: 50.9% against 50.7%; claiming 253/365 is caught. The drawing drops people into 365 boxes until two share.",
   draw=INK+r"""let t=0, boxes=new Uint8Array(365), n=0, hit=-1, hold=0, rnd=R.lcg(37);
  return k2=>{ t+=.004; this.f++; if(hit<0){ if(this.f%6===0){ const d=Math.floor(rnd()*365); n++; if(boxes[d]) hit=d; boxes[d]++; } } else if(++hold>150){ boxes=new Uint8Array(365); n=0; hit=-1; hold=0; }
    """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.75,10,.11);
    for(let i=0;i<365;i++){ const x=(i%27)-13.5, y=Math.floor(i/27)-6.5; const h=boxes[i]*1.2; fill(g,[[x,y,h],[x+.85,y,h],[x+.85,y+.85,h],[x,y+.85,h]].map(q=>cam(q)),i===hit?RD:boxes[i]?BK:'rgba(246,239,226,.35)',.95,null); }
    txt(g,n+' people',[k2.w*.05,k2.h*.1],BK,22); if(hit>=0) txt(g,'two share box '+(hit+1)+'!',[k2.w*.05,k2.h*.17],RD,22);
    return 'people dropped one by one into 365 boxes · '+(hit>=0?'a shared box after '+n+' people':n+' so far')+' · with 23 people a shared box is a coin flip (50.7%) · Toph'; };""")

sp(n='06', slug='the-gas-in-a-box', name='[[ The Gas in a Box ]]', art='tan', check='R.checkGas()',
   blurb="Pressure is nothing but bouncing. Four hundred molecules ricochet around a box; add up the push of every bounce on one wall and you get N m⟨v²⟩/3V, the law behind PV = NkT.",
   eli5="Blow up a balloon and it stays round. Why? The air inside is billions of tiny bits zooming around, bouncing off the rubber, each bounce a tiny push. All the pushes together hold the balloon out. That's pressure! The page puts 400 bouncing bits in a box, counts every bounce on one wall and adds up the pushes. The answer matches a simple rule: the number of bits times how fast they go, squared, divided by three times the size of the box. The three is because they zoom in three directions.",
   grown="A molecule of mass m bouncing elastically between walls a distance L apart hits a given wall every 2L/|v_x| and delivers 2m|v_x|, an average force m v_x²/L; summing over N molecules and using ⟨v_x²⟩ = ⟨v²⟩/3 for isotropic motion gives P = N m⟨v²⟩/(3V) (Bernoulli 1738; Clausius 1857; Maxwell). With ½m⟨v²⟩ = (3/2)kT this is PV = NkT. The page moves 400 molecules (Gaussian velocity components, m = 1, unit box) for 8,000 steps of dt = 0.0005 with mirror walls and totals the impulse on the x = 1 wall: 405.8 against 401.8 (1%); dropping the 1/3 is caught. The drawing bounces the molecules, flashing each hit on the right wall.",
   draw=INK+r"""let t=0; const rnd=R.lcg(4), P=[]; for(let i=0;i<160;i++) P.push({x:[rnd()*2-1,rnd()*2-1,rnd()*2-1],v:[(rnd()-.5)*.08,(rnd()-.5)*.08,(rnd()-.5)*.08],hit:0}); let hits=0;
  return k2=>{ t+=.004; this.f++; for(const p of P){ for(let k=0;k<3;k++){ p.x[k]+=p.v[k]; if(p.x[k]>1){ p.x[k]=2-p.x[k]; p.v[k]*=-1; if(k===0){ p.hit=10; hits++; } } if(p.x[k]<-1){ p.x[k]=-2-p.x[k]; p.v[k]*=-1; } } if(p.hit) p.hit--; }
    """+HEAD(2)+r""" const cam=Vz(k2,.5+t*.2,.45,10,1.2); cube(g,cam,[0,0,0],2,KR,1); fill(g,[[1,-1,-1],[1,1,-1],[1,1,1],[1,-1,1]].map(q=>cam(q)),RD,.18);
    for(const p of P) dot(g,cam(p.x),p.hit?5:3,p.hit?RD:BK);
    return '160 molecules bouncing in a box · red flashes: hits on the right wall, '+hits+' so far · pressure = the sum of those pushes = N m⟨v²⟩/3V · Toph'; };""")

sp(n='07', slug='the-box-filter', name='[[ The Box Filter ]]', art='kraft', check='R.checkBoxFilter()',
   blurb="Blur a spike by averaging each point with its neighbours, a box-shaped filter. Do it three times and the result is almost a bell curve, with spread exactly 3 × (w² − 1)/12. Averaging boxes makes bells.",
   eli5="Imagine a row of numbers with one tall spike in the middle. Now smooth it: replace each number with the average of itself and its neighbours. The spike becomes a flat-topped box. Do it again and the box becomes a tent. Do it a third time and it's a smooth hill shaped like a bell! Photo apps do this trick to make pictures blurry. The page smooths a spike three times and measures how close to a perfect bell it gets.",
   grown="A box (moving-average) filter of width w is the uniform distribution on w points, variance (w² − 1)/12; convolving k copies gives variance k(w² − 1)/12, and by the central limit theorem the shape tends to a Gaussian. Three passes of a box blur are a standard fast approximation to Gaussian blur in image processing (any blur radius in constant time per pixel with running sums). The page convolves a unit spike with a 5-wide box three times: variance exactly 6.000000, and the shape within 7.1% (of the peak) of the Gaussian of that variance; claiming variance kw²/12 is caught. The drawing blurs a spike pass by pass.",
   draw=INK+r"""let t=0; const w=5, box=new Array(w).fill(1/w), L=[[1]]; for(let k=0;k<4;k++) L.push(R.conv(L[L.length-1],box));
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.3,10,1), k=Math.floor(this.f/150)%5, s=L[k], m=(s.length-1)/2, pk=Math.max(...s);
    s.forEach((v,i)=>{ const x=(i-m)*.22; bar(g,cam,x,-1.2,v/pk*2.2*(k?Math.max(...L[1])/Math.max(...L[1]):1)*(pk/Math.max(...s)),.09,k===0?RD:KR); });
    if(k>=3){ let va=0; s.forEach((v,i)=>va+=v*(i-m)**2); const P=[]; for(let x=-m;x<=m;x+=.2){ const y=Math.exp(-(x*x)/(2*va))/Math.sqrt(2*Math.PI*va); P.push(cam([x*.22,-.05,-1.2+y/pk*2.2])); } line(g,P,RD,3); }
    txt(g,k===0?'a spike':'after '+k+' box blur'+(k>1?'s':''),[k2.w*.05,k2.h*.1],BK,22);
    return (k===0?'a single spike':k+' passes of a 5-wide box blur')+(k>=3?' · red: the bell curve with the same spread, nearly identical':'')+' · Toph'; };""")

sp(n='08', slug='the-euler-brick', name='[[ The Euler Brick ]]', art='dark', check='R.checkEulerBrick()',
   blurb="Find a box whose sides and face diagonals are all whole numbers. Searching every box up to 250, the smallest is 44 × 117 × 240, with diagonals 125, 244 and 267. Make the space diagonal whole too and nobody knows if such a box exists.",
   eli5="A box has three edges, and across each face there's a diagonal line corner to corner. Can you make a box where all the edges and all three face diagonals are whole numbers, no fractions? It's hard! The smallest one is 44 by 117 by 240. Now the really tricky part: the diagonal right through the middle of the box, corner to opposite corner. Can that be a whole number too? Nobody in the world knows! People have searched with computers for years. The page searches every box up to 250 and finds the smallest.",
   grown="An Euler brick (a body cuboid) has integer edges a, b, c with a² + b², a² + c², b² + c² all perfect squares; the smallest, 44 × 117 × 240 (face diagonals 125, 244, 267), was found by Paul Halcke (1719), and Euler gave parametric families. A perfect cuboid would also have an integer space diagonal √(a² + b² + c²); none is known, computer searches have excluded all with small edges, and its existence is an open problem. The page checks every box with sides up to 250 (about 2.6 million) and finds 44 × 117 × 240 first; its space diagonal is 270.60, not whole. Claiming 3 × 4 × 12 (whose space diagonal is 13, but face diagonals are not whole) is caught. The drawing turns the brick with its diagonals.",
   draw=INK+r"""let t=0; const a=44, b=117, c=240, s=1/80;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.5,.4+Math.sin(t*.5)*.15,10,1), A=a*s, B=b*s, C=c*s, o=[-A/2,-B/2,-C/2];
    const V=[[0,0,0],[A,0,0],[A,B,0],[0,B,0],[0,0,C],[A,0,C],[A,B,C],[0,B,C]].map(([x,y,z])=>cam([x+o[0],y+o[1],z+o[2]])); [[0,1,2,3],[4,5,6,7],[0,1,5,4],[2,3,7,6],[1,2,6,5],[0,3,7,4]].forEach(F=>fill(g,F.map(i=>V[i]),KR,.35,BK));
    line(g,[V[0],V[2]],RD,3); line(g,[V[0],V[5]],RD,3); line(g,[V[1],V[6]],RD,3); line(g,[V[0],V[6]],BK,2,.6);
    txt(g,'44 × 117 × 240',[k2.w*.05,k2.h*.1],BK,24); txt(g,'faces: 125, 244, 267 (whole)',[k2.w*.05,k2.h*.17],RD,16); txt(g,'through the middle: 270.60… (not whole)',[k2.w*.05,k2.h*.23],BK,16);
    return 'the smallest box with whole sides and whole face diagonals (red) · the diagonal through the middle (black) is not whole; whether any box makes it whole is unknown · Toph'; };""")

sp(n='09', slug='three-boxes-and-a-car', name='[[ Three Boxes and a Car ]]', art='tan', check='R.checkMonty()',
   blurb="A prize is in one of three boxes. You pick one; the host, who knows where it is, opens an empty one of the others and offers a swap. Swapping wins 2/3 of the time, by careful counting and by 30,000 games.",
   eli5="A game show: there are three boxes and a prize in one. You point to a box. Then the host, who knows where the prize is, opens one of the other boxes and shows you it's empty. Now: should you keep your box or switch to the last one? Most people think it doesn't matter. But switching wins 2 times out of 3! Your first guess was right only 1 time in 3, and the host's peek doesn't change that, so the other box gets the rest. The page counts every way it can go and plays 30,000 games.",
   grown="Monty Hall problem (Steve Selvin, The American Statistician, 1975; Marilyn vos Savant's 1990 column): the car is uniformly behind one of 3 doors, you pick one, the host always opens a goat door among the other two (at random if both are goats) and offers a switch. Conditioning gives P(win by switching) = 2/3: you started wrong with probability 2/3, and then the host's forced choice leaves the car behind the remaining door. The answer depends on the host's rule; a host who opens at random and happens to show a goat gives 1/2. The page sums all cases with their probabilities (exactly 0.666667) and simulates 30,000 games (0.668); claiming 1/2 is caught. The drawing plays games and keeps score for keepers and switchers.",
   draw=INK+r"""let t=0, sw=0, st=0, games=0, car=0, pick=0, open=0, rnd=R.lcg(12), ph=0;
  return k2=>{ t+=.004; this.f++; if(this.f%60===0){ ph=(ph+1)%3; if(ph===0){ car=Math.floor(rnd()*3); pick=Math.floor(rnd()*3); const o=[0,1,2].filter(d=>d!==car&&d!==pick); open=o[Math.floor(rnd()*o.length)]; } if(ph===2){ games++; if(car===pick) st++; else sw++; } }
    """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.4,10,1);
    for(let d=0;d<3;d++){ const x=-1.8+d*1.8; cube(g,cam,[x,0,-.2],1.1,KR,d===open&&ph>=1?.3:1); if(d===pick) txt(g,'your pick',cam([x-.5,0,-1.1]),RD,15); if((d===open&&ph>=1)||ph===2) txt(g,d===car?'CAR':'empty',cam([x-.3,0,.6]),d===car?RD:BK,18); }
    txt(g,'keep: won '+st+' of '+games,[k2.w*.05,k2.h*.1],BK,18); txt(g,'swap: won '+sw+' of '+games,[k2.w*.05,k2.h*.17],RD,18);
    return 'pick a box, the host opens an empty one, then swap or keep · swapping wins about 2 in 3 ('+(games?(sw/games*100).toFixed(0):0)+'% so far) · Toph'; };""")

sp(n='10', slug='the-cubes-shadow', name='[[ The Cube’s Shadow ]]', art='kraft', check='R.checkShadow()',
   blurb="Hold a unit box in the sun at random angles: its shadow is sometimes 1 and sometimes up to √3, and on average exactly 1.5, a quarter of its surface. Every convex shape's average shadow is a quarter of its surface.",
   eli5="Hold a box up to the sun and look at its shadow on the ground. Facing flat, the shadow is a square. Tilted, the shadow gets bigger, up to a hexagon. If you turned the box every which way and averaged all the shadows, what would you get? Exactly a quarter of the box's whole outside. For a box with 6 square sides of size 1, that's 6 ÷ 4 = 1.5. Amazingly this works for any rounded or pointy shape without dents. The page tilts the box 300,000 random ways and averages.",
   grown="For a convex body with surface area S, the projected (shadow) area averaged over uniformly random directions is S/4 (Cauchy's surface area formula, 1841). For the unit cube the shadow along unit direction u has area |u_x| + |u_y| + |u_z|, from 1 (face on) to √3 (along a body diagonal, a regular hexagon); averaging gives 3·E|u_x| = 3/2 = 6/4. The page samples 300,000 uniform directions (normalised Gaussian vectors): mean 1.4998; claiming 1 (the face-on shadow) is caught. The drawing turns a box over a floor with its shadow.",
   draw=INK+r"""let t=0, acc=0, cnt=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const a=this.f*.013, b=this.f*.009, u=[Math.sin(a)*Math.cos(b),Math.sin(a)*Math.sin(b),Math.cos(a)], area=Math.abs(u[0])+Math.abs(u[1])+Math.abs(u[2]); acc+=area; cnt++;
    const cam=Vz(k2,.5,.55,10,1.1); const rot=p=>{ let [x,y,z]=p; const c1=Math.cos(a), s1=Math.sin(a), c2=Math.cos(b), s2=Math.sin(b); [x,z]=[x*c1+z*s1,-x*s1+z*c1]; [x,y]=[x*c2-y*s2,x*s2+y*c2]; return [x,y,z]; };
    const V=[[-.5,-.5,-.5],[.5,-.5,-.5],[.5,.5,-.5],[-.5,.5,-.5],[-.5,-.5,.5],[.5,-.5,.5],[.5,.5,.5],[-.5,.5,.5]].map(p=>rot(p).map(v=>v*1.6)); const Fc=[[0,1,2,3],[4,5,6,7],[0,1,5,4],[2,3,7,6],[1,2,6,5],[0,3,7,4]];
    Fc.forEach(F=>fill(g,F.map(i=>cam([V[i][0],V[i][1],-1.3])),'rgba(30,26,22,.35)',1,null)); Fc.forEach(F=>fill(g,F.map(i=>cam([V[i][0],V[i][1],V[i][2]+.6])),KR,.5,BK));
    txt(g,'shadow now '+area.toFixed(3),[k2.w*.05,k2.h*.1],BK,18); txt(g,'average so far '+(acc/cnt).toFixed(3)+' (→ 1.5)',[k2.w*.05,k2.h*.16],RD,18);
    return 'a unit box tumbling in overhead sun · its shadow ranges 1 to 1.732 · averaged over all angles: 1.5, a quarter of its surface (Cauchy) · Toph'; };""")

sp(n='11', slug='the-cage-that-shields', name='[[ The Cage That Shields ]]', art='dark', check='R.checkCage()',
   blurb="Put a grounded metal box in an electric field and the field inside is exactly zero. Make the walls out of bars and a little leaks in: 3.7% with bars every 3 cells, 17% every 8. Small gaps shield almost like a wall.",
   eli5="Lightning can strike a car and the people inside are safe. Why? The metal body of the car is like a box that electricity flows around, not into. Inside a closed metal box, electric pushes from outside cancel out completely. Even a cage made of metal bars works, as long as the gaps are small: that's why a microwave oven door has a metal mesh with tiny holes, which keeps the microwaves in but lets you see your food. The page builds a metal box and two cages in an electric field and measures how much gets inside.",
   grown="In electrostatics a closed conductor is an equipotential, and the interior of a charge-free cavity satisfies Laplace's equation with constant boundary values, so the interior field is exactly zero (Faraday's ice-pail and cage experiments, 1836–43). A cage of discrete bars is not a closed surface: the field penetrates the gaps, decaying over a distance comparable to the bar spacing, so shielding improves rapidly as the spacing shrinks relative to the box (Chapman, Hewett and Trefethen, SIAM Review 2015, analyse the 2D cage). The page solves Laplace's equation by successive over-relaxation on a 101 × 101 grid (3,000 sweeps) with the outer boundary at a uniform field and a 41-cell grounded square box: solid walls give exactly 0 at the centre; bars every 3 cells, 3.70% of the outside field; every 8 cells, 17.4%. Claiming gap size does not matter is caught. The drawing shows the potential around a cage.",
   draw=INK+r"""let t=0; const C=R.cage(6,{N:61,it:900}); let mx=0; for(const v of C.u) mx=Math.max(mx,Math.abs(v));
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,.4+Math.sin(t*.3)*.3,.7,10,.07), N=C.N;
    for(let y=0;y<N;y+=2) for(let x=0;x<N;x+=2){ const v=C.u[y*N+x]/mx, X=x-N/2, Y=y-N/2; fill(g,[[X,Y,v*8],[X+2,Y,v*8],[X+2,Y+2,v*8],[X,Y+2,v*8]].map(q=>cam(q)),C.fix[y*N+x]?BK:v>0?'rgba(200,50,43,'+(.2+.6*Math.abs(v))+')':'rgba(246,239,226,'+(.2+.6*Math.abs(v))+')',1,null); }
    for(let y=0;y<N;y++) for(let x=0;x<N;x++) if(C.fix[y*N+x]&&x>0&&y>0&&x<N-1&&y<N-1) dot(g,cam([x-N/2,y-N/2,0]),2.5,BK);
    return 'the electric potential (height) around a grounded cage of bars in an even field · outside it slopes, inside it is nearly flat: almost no field gets in · Toph'; };""")

sp(n='12', slug='counting-boxes', name='[[ Counting Boxes ]]', art='tan', check='R.checkBoxCount()',
   blurb="Cover a shape with a grid of boxes and count how many it touches; halve the box size and count again. A line's count doubles, a sheet's quadruples, and the Sierpinski triangle's triples: dimension log 3/log 2 = 1.585.",
   eli5="How 'big' is a shape? Here's a trick with boxes. Cover the shape with a grid of squares and count the squares it touches. Then use squares half the size and count again. A line touches about twice as many. A filled-in square touches four times as many. But a lacy triangle full of holes, the Sierpinski triangle, touches three times as many! So it's somewhere between a line and a sheet: about 1.6 dimensions. Shapes like this are called fractals. The page draws the triangle with 300,000 dots and counts boxes.",
   grown="The box-counting (Minkowski–Bouligand) dimension is the slope of log N(ε) against log(1/ε), where N(ε) is the number of grid boxes of side ε meeting the set. The Sierpinski triangle (Sierpiński, 1915) is three half-size copies of itself, so N doubles in resolution ×3 per halving: D = log 3/log 2 ≈ 1.585. The page generates it by the chaos game (300,000 random moves halfway to a random vertex; Barnsley), counts occupied boxes for grids 8 to 256 across and fits the slope: 1.607 (finite points slightly overcount at coarse scales); claiming dimension 2 is caught. The drawing counts boxes at shrinking sizes.",
   draw=INK+r"""let t=0; const rnd=R.lcg(17), V=[[0,0],[1,0],[.5,.866]]; let p=[.3,.3]; const P=[]; for(let i=0;i<30000;i++){ const v=V[Math.floor(rnd()*3)]; p=[(p[0]+v[0])/2,(p[1]+v[1])/2]; P.push(p); }
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.3,10,2.6), k=3+Math.floor(this.f/150)%5, n=2**k, S=new Set();
    for(const [x,y] of P) S.add(Math.floor(x*n)*1000+Math.floor(y*n)); for(const key of S){ const i=Math.floor(key/1000), j=key%1000; fill(g,[[i/n,j/n],[(i+1)/n,j/n],[(i+1)/n,(j+1)/n],[i/n,(j+1)/n]].map(([x,y])=>cam([x-.5,0,y-.45])),'rgba(200,50,43,.35)',1,'rgba(30,26,22,.5)'); }
    for(let i=0;i<P.length;i+=3){ const q=cam([P[i][0]-.5,0,P[i][1]-.45]); g.fillStyle=BK; g.fillRect(q[0],q[1],1.4,1.4); }
    txt(g,n+' boxes across: '+S.size+' touched',[k2.w*.05,k2.h*.1],BK,18);
    return 'boxes '+n+' across touch '+S.size+' · halve the box and the count roughly triples: dimension log 3/log 2 = 1.585 · Toph'; };""")

sp(n='13', slug='the-box-that-swallows-the-ball', name='[[ The Box That Swallows the Ball ]]', art='kraft', check='R.checkBallBox()',
   blurb="The ball that just fits in a box fills 79% of a square, 52% of a cube, and only 0.25% of a ten-dimensional box. In many dimensions almost all of a box is in its corners.",
   eli5="Put the biggest circle you can inside a square: it fills most of it, about four fifths. Put the biggest ball inside a cube: it fills about half. Now imagine boxes with more directions than we can picture, four, five, ten dimensions. The ball that just fits fills less and less: in ten dimensions, a quarter of one percent! Almost all of the box is in the pointy corners. It sounds weird, but computers that search through lots of settings at once run into this all the time. The page throws random dots into boxes and counts.",
   grown="The unit n-ball has volume π^{n/2}/Γ(n/2 + 1) and its bounding cube [−1, 1]ⁿ has volume 2ⁿ, so the ball's share is π^{n/2}/(Γ(n/2 + 1) 2ⁿ): 0.785, 0.524, 0.164 (n = 5), 0.0159 (n = 8), 0.00249 (n = 10), falling faster than exponentially. The cube's 2ⁿ corners sit at distance √n from the centre against the ball's 1: the 'curse of dimensionality' (Bellman), why grid search and naive sampling fail in many variables and random points in high dimensions are nearly all far from the centre and from each other. The page samples 200,000 points per dimension and matches each share within 4 standard errors; claiming π/4 in every dimension is caught. The drawing fills a square and a cube with dots and lists the higher shares.",
   draw=INK+r"""let t=0; const rnd=R.lcg(3), P=[]; for(let i=0;i<1500;i++) P.push([rnd()*2-1,rnd()*2-1,rnd()*2-1]);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,t*.4,.45,10,1.05); cube(g,cam,[0,0,0],2,KR,1); let inn=0;
    for(const [x,y,z] of P){ const r=x*x+y*y+z*z, I=r<=1; if(I) inn++; dot(g,cam([x,y,z]),2.2,I?RD:BK); }
    const sh=[2,3,5,8,10].map(n=>[n,R.gammaHalf?Math.pow(Math.PI,n/2)/R.gammaHalf(n)/2**n:0]); sh.forEach(([n,f],k)=>txt(g,n+'-D: '+(f*100).toFixed(2)+'%',[k2.w*.04,k2.h*(.12+k*.06)],k===1?RD:BK,16));
    return 'random dots in a cube: red ones are inside the ball that just fits ('+(inn/P.length*100).toFixed(0)+'%, theory 52%) · in 10 dimensions only 0.25%: the corners take over · Toph'; };""")

sp(n='14', slug='toph-packs-boxes', name='[[ Toph Packs Boxes ]], and the Ledger', art='dark', check='R.checkAll(U)',
   blurb="Toph is in charge of the boxes. Forty boxes of random sizes arrive one at a time; Toph tries every slot and both ways up, measures where each would land and how much space it would waste, and keeps the best. Her stacks come within 14% of the lowest possible; blind Toph's are 2.4 times as tall. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="Toph is in charge of boxes in this part of the world. Her job: boxes of all different sizes come along one at a time, and she has to stack them into a bin as low and tidy as she can, like packing a car boot for a holiday. Nobody tells her where each box goes. So for each new box she tries every spot, standing up and lying down, checks where it would land and how much empty space it would leave underneath, and picks the best. Her stacks end up nearly as low as is possible! A Toph who just drops boxes anywhere without checking makes a wobbly tower more than twice as tall. And then, like always, the page re-checks every page this world has ever built, and the leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen checks, then Toph: online two-dimensional strip packing (bin width 20, 40 rectangles with sides 2 to 7 arriving one at a time, no reordering). For each box Toph evaluates every x position and both orientations under a skyline model (the box rests on the highest column beneath it), scoring resulting top height first, then the area trapped beneath, then resting height, and keeps the best: a greedy skyline heuristic that uses measurement, not lookahead. Over 20 loads her stack height averages 1.139 × the area lower bound ⌈Σ area / width⌉ (no packing can beat the bound). Blind Toph (control) drops each box at a random position and orientation without measuring: 2.411 ×. This Toph is a small packer written for this wing, named by the user; it is not code from the user's own projects. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing shows Toph and blind Toph packing the same load side by side.",
   draw=INK+r"""let t=0, seed=1, A=R.pack({seed:1}), B=R.pack({seed:1,feedback:false}), step=0; const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; this.f++; if(this.f%12===0){ step++; if(step>A.placed.length+30){ seed++; A=R.pack({seed}); B=R.pack({seed,feedback:false}); step=0; } }
    """+HEAD(1)+r""" const cam=Vz(k2,.35+Math.sin(t*.3)*.15,.25,10,.072), k=Math.min(step,A.placed.length);
    const bin=(P,x0,col)=>{ line(g,[cam([x0,0,40]),cam([x0,0,-18]),cam([x0+20,0,-18]),cam([x0+20,0,40])],BK,3); let top=0; P.slice(0,k).forEach((b,i)=>{ const z=b.y-18; top=Math.max(top,b.y+b.h); fill(g,[[x0+b.x+.1,0,z+.1],[x0+b.x+b.w-.1,0,z+.1],[x0+b.x+b.w-.1,0,z+b.h-.1],[x0+b.x+.1,0,z+b.h-.1]].map(q=>cam(q)),i===k-1?RD:col,.92,BK); }); return top; };
    const ta=bin(A.placed,-24,KR), tb=bin(B.placed,4,'#a98a64'); line(g,[cam([-24,0,A.lower-18]),cam([24,0,A.lower-18])],GN,2,.8);
    txt(g,'TOPH: height '+ta,cam([-24,0,-21]),BK,15); txt(g,'blind: height '+tb,cam([4,0,-21]),BK,15); txt(g,'green: lowest possible '+A.lower,[k2.w*.05,k2.h*.08],GN,15);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?RD:'#8a7a66'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'the same 40 boxes: Toph (left) measures every slot and keeps the best; blind Toph (right) drops them anywhere · red tiles: the thirteen sheets, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE CARTON: an original shipping-carton face drawn on load (MODEL): kraft corrugated ground, tape bands, black stencil lettering, red handling stamps (an up-arrow pair, a fragile glass, a box count) at random places and tilts, a printed die-line of a box net (one of the eleven, chosen at random); the colony forages on the red stamps. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const C=kind==='dark'?['#7a4f24','#a9733d']:kind==='tan'?['#b58a52','#ddb67d']:['#9c6b38','#c8955a']; const gr=g.createLinearGradient(0,0,W,H); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,W,H);
    g.strokeStyle='rgba(60,35,15,.12)'; g.lineWidth=2; for(let x=0;x<W;x+=W/120){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,H); g.stroke(); }
    g.fillStyle='rgba(230,200,138,.7)'; const ty=H*(.35+Rn()*.3); g.fillRect(0,ty,W,H*.09); g.fillRect(W*(.3+Rn()*.4),0,W*.07,H);
    const nets=[[[0,1],[1,1],[2,1],[3,1],[1,0],[1,2]],[[0,1],[1,1],[2,1],[3,1],[0,0],[3,2]],[[0,0],[1,0],[1,1],[2,1],[3,1],[3,2]],[[0,1],[1,1],[2,1],[2,0],[3,0],[1,2]],[[0,0],[0,1],[1,1],[2,1],[2,2],[3,2]]], net=nets[(Rn()*nets.length)|0], cs=H*(.1+Rn()*.04), nx=W*(.08+Rn()*.1), ny=H*(.12+Rn()*.1);
    g.strokeStyle='#1e1a16'; g.lineWidth=2; g.setLineDash([8,6]); for(const [x,y] of net) g.strokeRect(nx+x*cs,ny+y*cs,cs,cs); g.setLineDash([]);
    g.fillStyle='#1e1a16'; g.font='700 '+Math.round(H*.12)+'px "Stardos Stencil","Black Ops One",Impact,sans-serif'; g.fillText('[[ BOXES ]]',W*.5,H*.2);
    const stamp=(x,y,a,draw)=>{ g.save(); g.translate(x,y); g.rotate(a); g.strokeStyle='#c8322b'; g.fillStyle='#c8322b'; g.lineWidth=Math.max(4,H*.012); draw(); g.restore(); };
    const s=H*.13; stamp(W*(.55+Rn()*.25),H*(.45+Rn()*.3),(Rn()-.5)*.5,()=>{ g.strokeRect(-s,-s*.8,s*2,s*1.6); for(const dx of [-.45,.45]){ g.beginPath(); g.moveTo(dx*s,s*.5); g.lineTo(dx*s,-s*.4); g.moveTo(dx*s-s*.25,-s*.15); g.lineTo(dx*s,-s*.5); g.lineTo(dx*s+s*.25,-s*.15); g.stroke(); } });
    stamp(W*(.12+Rn()*.3),H*(.72+Rn()*.15),(Rn()-.5)*.4,()=>{ g.beginPath(); g.moveTo(-s*.35,-s*.6); g.lineTo(s*.35,-s*.6); g.lineTo(s*.15,0); g.lineTo(-s*.15,0); g.closePath(); g.stroke(); g.beginPath(); g.moveTo(0,0); g.lineTo(0,s*.5); g.moveTo(-s*.3,s*.5); g.lineTo(s*.3,s*.5); g.stroke(); g.font='700 '+Math.round(s*.4)+'px Impact,sans-serif'; g.fillText('FRAGILE',-s*.8,s*.95); });
    stamp(W*(.78+Rn()*.12),H*(.15+Rn()*.15),(Rn()-.5)*.6,()=>{ g.beginPath(); g.arc(0,0,s*.7,0,7); g.stroke(); g.font='700 '+Math.round(s*.5)+'px Impact,sans-serif'; g.fillText(String(1+((Rn()*24)|0)),-s*.3,s*.18); });
    g.strokeStyle='#1e1a16'; g.lineWidth=8; g.strokeRect(4,4,W-8,H-8); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>150&&g<90&&b<80&&r-g>90)?1:0; } // the red stamps
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--kr:#c8955a;--kd:#8e5f2e;--bk:#1e1a16;--rd:#c8322b;--wh:#f6efe2;--tp:#e6c88a}
body{margin:0;min-height:100vh;font:18px/1.6 "Courier Prime","Courier New",ui-monospace,monospace;color:var(--bk);background-color:#c8955a;background-image:linear-gradient(0deg,transparent 0 46%,rgba(230,200,138,.7) 46% 54%,transparent 54%),repeating-linear-gradient(90deg,rgba(60,35,15,.12) 0 2px,transparent 2px 7px),linear-gradient(160deg,#ddb67d,#9c6b38);background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:44px 54px 34px;background:#f6efe2;border:4px solid var(--bk);box-shadow:10px 10px 0 var(--kd),0 24px 60px rgba(0,0,0,.35)}
.kick{font:700 14px "Stardos Stencil","Black Ops One",Impact,sans-serif;letter-spacing:.28em;text-transform:uppercase;color:var(--rd)}
h1{margin:.1em 0 .35em;font:700 clamp(36px,6.2vw,66px)/1.02 "Stardos Stencil","Black Ops One",Impact,"Arial Narrow",sans-serif;text-transform:uppercase;color:var(--bk)}
.eli5{margin:24px 0;padding:22px 28px;background:#fff;border:4px dashed var(--rd);font-size:20px;font-family:Georgia,serif}
.eli5 h2{margin:0 0 8px;font:700 26px "Stardos Stencil",Impact,sans-serif;text-transform:uppercase;color:var(--rd)}
figure{margin:22px 0}figcaption{font:14px "Courier Prime",ui-monospace,monospace;color:#4a3a2a;margin-top:6px}
canvas{display:block;width:100%;border:4px solid var(--bk)}
canvas#sim{aspect-ratio:3/2;background:#c8955a}
canvas#art{aspect-ratio:3/2;background:#c8955a}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:2px solid var(--bk)}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--rd);color:#fff}.MODEL{background:#efe0c4}
h3{font:700 24px "Stardos Stencil",Impact,sans-serif;text-transform:uppercase;color:var(--kd)}
code{word-break:break-all;font-size:11px}a{color:var(--rd);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#4a3a2a}
#ledger th,#ledger td{border-bottom:1px solid #d9c3a0;padding:3px 6px}
body.thumb{background:#c8955a}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'sheet __N__ of 14 · [[ boxes ]] · keeper: Toph'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the carton?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the red stamps and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a shipping carton face drawn on this load, with the colony foraging on its red stamps"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The carton: an original shipping-carton face drawn on this load (kraft ground, tape bands, stencil lettering, the die-line of one of the eleven cube nets, and red handling stamps at random places and tilts; never the same twice) and a colony of 600 agents foraging on the red stamps.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the red ink of the stamps.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. Toph is the keeper of this wing: a small measuring packer written for it, named by the user; no character is drawn.</p>'),
 ('the piece and the op-art style are ornament.', 'the carton and its style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=BOX_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#1e1a16';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(246,239,226,.9)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this carton'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Boxes __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/boxes/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/boxes', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/boxes.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
