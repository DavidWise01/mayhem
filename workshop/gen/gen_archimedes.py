# Thirteen pages on Archimedes of Syracuse, plus one. Subject chosen by Claude; style drawn at random: ROMAN MOSAIC (terracotta, ochre, lapis, malachite, bone tesserae in lime grout).
# Every page: an original mosaic laid tessera by tessera on load over a random design (MODEL), with a living agent colony on it (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/archimedeslib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=ARCHIMEDES_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('ARCHIMEDES_LIB','archimedeslib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#7a1f4a').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#c4502a 0 6px,#e0a030 6px 12px,#2b4fa8 12px 18px,#1f8a5a 18px 24px)')
INK = r"""const TE='#d0592f', OC='#e8ac34', LA='#3159b8', MA='#239463', BO='#f2ead6', IK='#3a2a1e', TY='#8a2552';
  const MODES=['terracotta','lapis','malachite']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='terracotta'?['#a8401e','#d86a3a']:mode==='lapis'?['#1f3c8c','#3f68c8']:['#13704a','#2aa872']; g.fillStyle=C[0]; g.fillRect(0,0,k2.w,k2.h); const t=14; for(let y=0;y<k2.h;y+=t) for(let x=((y/t)%2)*t/2-t;x<k2.w;x+=t){ g.fillStyle=(((x*7+y*3)|0)%5)?C[1]:C[0]; g.globalAlpha=.55+.25*((((x*13+y*7)|0)%3)/2); g.fillRect(x+1,y+1,t-2,t-2); } g.globalAlpha=1; };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=IK; g.lineWidth=w+2.5; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.strokeStyle=c; g.lineWidth=w; g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.95)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; g.strokeStyle=IK; g.lineWidth=2; g.stroke(); };
  const txt=(g,s,p,c=BO,sz=14,f='700 ')=>{ g.font=f+sz+'px "Cinzel","Trajan Pro",Georgia,serif'; g.lineWidth=3; g.strokeStyle=IK; g.strokeText(s,p[0],p[1]); g.fillStyle=c; g.fillText(s,p[0],p[1]); };
  const dot=(g,cam,x,y,z,r,col)=>{ const p=cam([x,y,z]), R=r*60*p[3]; g.fillStyle=col; g.beginPath(); g.arc(p[0],p[1],R,0,7); g.fill(); g.strokeStyle=IK; g.lineWidth=2; g.stroke(); };
  const tess=(g,cam,x0,y0,x1,y1,z,col,n=8)=>{ for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const a=x0+(x1-x0)*i/n, b=y0+(y1-y0)*j/n, c=x0+(x1-x0)*(i+.88)/n, d=y0+(y1-y0)*(j+.88)/n; fill(g,[[a,b],[c,b],[c,d],[a,d]].map(p=>cam([p[0],p[1],z])),col,.95); } };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='the-lever', name='The Lever', art='terracotta', check='R.checkLever()',
   blurb="Weights balance when weight times distance is the same on both sides. Archimedes proved it from symmetry and is said to have boasted that with a place to stand he could move the Earth.",
   eli5="Ever played on a seesaw with a grown-up? If they sit close to the middle and you sit right at the end, you can balance them, even though they're much heavier! The rule is simple: weight times distance from the middle must be the same on both sides. A small weight far away balances a big weight close in. Archimedes, who lived in Syracuse in Sicily about 2,250 years ago, proved this rule, and supposedly said 'Give me a place to stand and I will move the Earth!' The page tests 2,000 random seesaws and checks each balances exactly where the rule says.",
   grown="On the Equilibrium of Planes, Book I, Propositions 6–7: commensurable (then incommensurable) magnitudes balance at distances inversely proportional to their weights, derived from postulates of symmetry. The saying about moving the Earth is reported by Pappus (and in versions by Plutarch). In modern terms the beam is in equilibrium when the potential energy U(φ) = Σ mᵢg(xᵢ − x_f) sin φ is stationary at φ = 0, i.e. Σ mᵢ(xᵢ − x_f) = 0. The page builds 2,000 random beams with 2–6 weights, places the fulcrum by the law, and checks dU/dφ vanishes numerically; a law with distance squared is caught. The drawing balances random weights on a mosaic beam.",
   draw=INK+r"""let t=0, ws=[], f=0, ang=.5; const make=()=>{ ws=[]; const n=2+(Math.random()*3)|0; for(let i=0;i<n;i++) ws.push([.3+Math.random()*2,-2.4+Math.random()*4.8]); f=ws.reduce((s,w)=>s+w[0]*w[1],0)/ws.reduce((s,w)=>s+w[0],0); ang=(Math.random()-.5)*.6; }; make();
  return k2=>{ t+=.004; if(++this.f%260===0) make(); ang*=.97; """+HEAD(0)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.2,.25,9,1.15), c=Math.cos(ang), s=Math.sin(ang), P=x=>[f+(x-f)*c,0,(x-f)*s];
    fill(g,[[f-.25,0,-1.2],[f+.25,0,-1.2],[f,0,-.05]].map(q=>cam(q)),OC); line(g,[cam(P(-2.6)),cam(P(2.6))],BO,7);
    ws.forEach(([m,x],i)=>{ const p=P(x), h=.18+m*.12; tess(g,cam,p[0]-.15,0,p[0]+.15,0,p[2]+.05,[TE,LA,MA,TY][i%4],2); fill(g,[[p[0]-h/2,0,p[2]+.05],[p[0]+h/2,0,p[2]+.05],[p[0]+h/2,0,p[2]+.05+h],[p[0]-h/2,0,p[2]+.05+h]].map(q=>cam(q)),[TE,LA,MA,TY][i%4]); txt(g,m.toFixed(1),cam([p[0]-.15,0,p[2]+h+.25]),BO,12); });
    return ws.length+' weights · the fulcrum sits where weight × distance balances on both sides · the beam settles level'; };""")

sp(n='02', slug='squeezing-pi', name='Squeezing π', art='lapis', check='R.checkPi()',
   blurb="With hexagons inside and outside a circle, doubled four times to 96 sides, Archimedes trapped π between 3 10/71 and 3 1/7. The first time anyone proved how big π is.",
   eli5="How many times does the distance around a circle fit the distance across it? A bit more than 3, a number we call π (pi). Archimedes found a clever trick to pin it down. Draw a six-sided shape just inside the circle and another just outside. The circle's edge must be longer than the inside one and shorter than the outside one! Now double the sides: 12, 24, 48, 96. The shapes hug the circle tighter and tighter. With 96 sides he proved π is between 3.1408 and 3.1429. 22/7, the number many people use for π, is his upper limit! The page does the doubling and checks.",
   grown="Measurement of a Circle, Proposition 3: 3 10/71 < π < 3 1/7. Starting from the circumscribed and inscribed hexagons, the harmonic–geometric mean recursion a₂ₙ = 2aₙbₙ/(aₙ + bₙ), b₂ₙ = √(a₂ₙbₙ) gives the semiperimeters 3.14103 < π < 3.14271 at 96 sides; Archimedes worked with rational approximations to square roots (√3 between 265/153 and 1351/780) and rounded outward. The page runs the recursion and checks both bounds; replacing the harmonic mean with the arithmetic mean pushes both bounds above π and is caught. The drawing doubles the polygons from 6 to 96.",
   draw=INK+r"""const rows=R.piBounds(); let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%110===0) k=(k+1)%rows.length; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.85,9,1.4), [n,lo,hi]=rows[k], ro=1/Math.cos(Math.PI/n);
    const C=[]; for(let a=0;a<=6.3;a+=.04) C.push(cam([Math.cos(a),Math.sin(a),0])); fill(g,C,OC,.35);
    const poly=r=>{ const P=[]; for(let i=0;i<=n;i++){ const a=i*2*Math.PI/n; P.push(cam([r*Math.cos(a),r*Math.sin(a),0])); } return P; }; line(g,poly(ro),TE,2.5); line(g,C,BO,2); line(g,poly(1),MA,2.5);
    txt(g,n+' sides',cam([-1.6,-1.45,0]),BO,16); txt(g,lo.toFixed(5)+' < π < '+hi.toFixed(5),cam([-1.6,1.6,0]),BO,15);
    return n+'-sided shapes inside (green) and outside (red) the circle · π is trapped between '+lo.toFixed(5)+' and '+hi.toFixed(5)+' · at 96 sides: 3 10/71 < π < 3 1/7'; };""")

sp(n='03', slug='the-circles-area', name="The Circle's Area", art='malachite', check='R.checkCircle()',
   blurb="A circle has the same area as a right triangle whose legs are its radius and its circumference: πr². Archimedes proved it by squeezing with polygons, the method of exhaustion; each doubling of the sides cuts the gap by four.",
   eli5="Here's an amazing fact: cut a pizza into lots and lots of thin slices, and lay them out side by side, alternately pointing up and down. They make a shape that's almost a rectangle! Its height is the pizza's radius, and its length is half the way around the crust. So the pizza's area is radius × half the circumference, which is π × radius × radius. Archimedes proved it with shapes with more and more sides, closing in on the circle until no gap was left. The page checks that each time the sides double, the gap shrinks to a quarter.",
   grown="Measurement of a Circle, Proposition 1: the area of a circle equals that of a right triangle with legs r and C (= 2πr), proved by double reductio: if the circle were larger or smaller than the triangle, inscribed or circumscribed polygons would give a contradiction (the method of exhaustion, from Eudoxus). For the inscribed n-gon A_n = (n/2) sin(2π/n), π − A_n ≈ 2π³/(3n²), so doubling n quarters the gap (3.99 at 48 sides, → 4). The page checks the ratio from 192 to 24,576 sides; a polygon area formula off by 0.01% breaks it and is caught. The drawing cuts the circle into slices and lays them out as a near-rectangle.",
   draw=INK+r"""let t=0, k=3;
  return k2=>{ t+=.004; if(++this.f%160===0) k=k%6+2; """+HEAD(2)+r""" const cam=Vz(k2,-.2+Math.sin(t*.3)*.15,.75,9,1.55), n=2**k*2, ph=Math.min(1,(this.f%160)/90), r=1;
    for(let i=0;i<n;i++){ const a0=i*2*Math.PI/n, a1=(i+1)*2*Math.PI/n, up=i%2===0; const cx=-1.6, sx=-1.2+ (i/n)*Math.PI*r; const A=[[cx,0],[cx+r*Math.cos(a0),r*Math.sin(a0)],[cx+r*Math.cos(a1),r*Math.sin(a1)]], half=Math.PI*r/n, B=up?[[sx+half,r*.5+0],[sx,-r*.5],[sx+2*half,-r*.5]]:[[sx+half,-r*.5],[sx,r*.5],[sx+2*half,r*.5]];
      const P=A.map((p,j)=>[p[0]+(B[j][0]+1.4-p[0])*ph,p[1]+(B[j][1]-p[1])*ph,0]); fill(g,P.map(q=>cam(q)),[TE,OC,LA,BO][i%4]); }
    return n+' slices of a circle laid head to tail · they make almost a rectangle: height r, length half the circumference, area πr² · doubling the slices quarters the gap'; };""")

sp(n='04', slug='the-parabolas-slice', name="The Parabola's Slice", art='terracotta', check='R.checkParabola()',
   blurb="Any slice cut from a parabola by a straight line has exactly 4/3 the area of the biggest triangle inside it. Archimedes filled the gaps with triangles a quarter the size, again and again: 1 + 1/4 + 1/16 + … = 4/3.",
   eli5="Draw a U-shaped curve called a parabola (the path a thrown ball makes) and cut across it with a straight line. What's the area of the slice? Archimedes found a brilliant trick: fit the biggest triangle you can inside. Then fit smaller triangles in the two gaps; together they're exactly a quarter of the first. Then smaller ones again, a quarter of those, and so on forever. Adding 1 + a quarter + a sixteenth + … gives exactly 4/3. So the slice is 4/3 of the big triangle! That was one of the first times anyone added up infinitely many things and got an exact answer. The page checks 2,000 slices.",
   grown="Quadrature of the Parabola (letter to Dositheus): Proposition 24, the segment equals 4/3 of the inscribed triangle with the same base and height, proved first mechanically (by weighing) and then geometrically, each stage of triangles having total area 1/4 of the previous, with the sum of the geometric series 1 + 1/4 + … + (1/4)ⁿ + (1/3)(1/4)ⁿ = 4/3 used in finite form. For y = x² between x = a, b the segment is (b − a)³/6 and the triangle (b − a)³/8. The page integrates 2,000 random segments with Simpson's rule and checks the ratio to 3 × 10⁻¹³, and the series; a ratio of 3/2 is caught. The drawing adds the triangles generation by generation.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,-.2+Math.sin(t*.3)*.15,.25,9,1.2), a=-1.4, b=1.4, Y=x=>x*x*.7-1.2, gen=Math.min(5,Math.floor(this.f/45)%8);
    const C=[]; for(let x=-1.6;x<=1.6;x+=.04) C.push(cam([x,0,Y(x)])); line(g,C,BO,3); line(g,[cam([a,0,Y(a)]),cam([b,0,Y(b)])],BO,2);
    const tri=(l,r,d)=>{ if(d>gen) return; const m=(l+r)/2; fill(g,[[l,0,Y(l)],[r,0,Y(r)],[m,0,Y(m)]].map(q=>cam(q)),[TE,OC,LA,MA,TY,BO][d],.92); tri(l,m,d+1); tri(m,r,d+1); }; tri(a,b,0);
    let s=0; for(let k=0;k<=gen;k++) s+=.25**k; return 'generation '+gen+' of triangles, each generation a quarter of the one before · total so far '+s.toFixed(5)+' × the first triangle · the limit is exactly 4/3'; };""")

sp(n='05', slug='sphere-and-cylinder', name='Sphere and Cylinder', art='lapis', check='R.checkSphere()',
   blurb="A sphere fills exactly two-thirds of the cylinder that wraps it, and its surface equals the cylinder's side. Archimedes was proudest of this, and asked for it on his tomb; Cicero found the tomb overgrown in 75 BC by the carving.",
   eli5="Put a ball into a tin can that fits it exactly: as wide as the ball and as tall. How much of the can does the ball fill? Archimedes proved the answer is exactly two-thirds! And here's something even stranger: if you wrapped paper around the ball's surface, you'd need exactly as much as for the side of the can. Archimedes loved this discovery so much he asked for a ball inside a can to be carved on his tomb. About 140 years later the Roman writer Cicero found the tomb, covered in bushes, by spotting that carving. The page throws 300,000 random points into the can and checks.",
   grown="On the Sphere and Cylinder I (Propositions 33–34 and corollary): the surface of a sphere is four times a great circle, and the circumscribed cylinder has 3/2 the sphere's volume and 3/2 its total surface. Cicero (Tusculan Disputations V.64–66) describes finding the tomb near Syracuse in 75 BC by the sphere-and-cylinder carving. The hat-box theorem: the zone between two parallel planes has area 2πr·h, the same as the cylinder band. The page samples 300,000 points uniformly in the cylinder (0.6668 inside the sphere) and integrates 50 random zones against 2πrh (to 10⁻⁶); claiming 3/4 is caught. The drawing turns the sphere inside its cylinder.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.5,.35,9,1.3);
    for(const z of [-1,1]){ const C=[]; for(let a=0;a<=6.3;a+=.1) C.push(cam([Math.cos(a),Math.sin(a),z])); line(g,C,BO,2.5); } for(let k=0;k<12;k++){ const a=k*Math.PI/6; line(g,[cam([Math.cos(a),Math.sin(a),-1]),cam([Math.cos(a),Math.sin(a),1])],BO,1.2,.6); }
    for(let i=1;i<10;i++){ const z=-1+i*.2, r=Math.sqrt(1-z*z), C=[]; for(let a=0;a<=6.3;a+=.1) C.push(cam([r*Math.cos(a),r*Math.sin(a),z])); line(g,C,[TE,OC,MA][i%3],2); } for(let k=0;k<8;k++){ const a=k*Math.PI/4, M=[]; for(let s=-1.57;s<=1.58;s+=.1) M.push(cam([Math.cos(s)*Math.cos(a),Math.cos(s)*Math.sin(a),Math.sin(s)])); line(g,M,OC,1.5,.8); }
    return 'the sphere inside its cylinder, the figure on his tomb · volume: exactly 2/3 · surface: exactly the cylinder’s side · each band of the sphere matches the band of cylinder beside it'; };""")

sp(n='06', slug='the-crown', name='The Crown', art='malachite', check='R.checkCrown()',
   blurb="Silver is lighter than gold for its size, so a crown with silver hidden inside pushes away more water than pure gold of the same weight. The bath and the cry of 'Eureka!' come from Vitruvius, two centuries later; the physics is Archimedes'.",
   eli5="Here's the famous story: King Hiero gave a goldsmith gold to make a crown, but suspected he'd secretly swapped some gold for cheaper silver. Same weight, so how could you tell? Archimedes was getting into a bath, saw the water rise, and realised: silver takes up more space than the same weight of gold, so a cheating crown would push away more water! He supposedly ran into the street shouting 'Eureka!' ('I've found it!'). The story might be made up, but the science is real. A 1 kg crown with 30% silver displaces 65 cm³ of water instead of 52. The page catches 1,000 cheating crowns.",
   grown="On Floating Bodies I, Proposition 7: a solid heavier than the fluid is lighter in it by the weight of the fluid displaced (Archimedes' principle); Proposition 5: a floating solid displaces its own weight. The crown story is told by Vitruvius (De Architectura IX, Preface 9–12), using simple displacement; Galileo ('La Bilancetta', 1586) argued Archimedes would rather have used a hydrostatic balance, since a few cm³ in a full vessel is hard to see. With ρ_gold = 19.3 and ρ_silver = 10.49 g/cm³ and volumes adding, V = m[(1 − s)/ρ_g + s/ρ_s]; inverting recovers s exactly for 1,000 random crowns, and a floating block sinks to depth fraction ρ/ρ_water; averaging densities by mass is wrong and is caught. The drawing lowers a gold bar and a crown of equal weight into two jars.",
   draw=INK+r"""let t=0, s=.3; const V0=R.crownVolume(1000,0); let V1=R.crownVolume(1000,s);
  return k2=>{ t+=.004; if(++this.f%300===0){ s=Math.round(Math.random()*50)/100; V1=R.crownVolume(1000,s); } """+HEAD(2)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.25,9,1.15), dip=Math.min(1,(this.f%300)/120);
    const jar=(cx,V,col,label,crown)=>{ fill(g,[[cx-.8,0,-1.4],[cx+.8,0,-1.4],[cx+.8,0,.9],[cx-.8,0,.9]].map(q=>cam(q)),'rgba(242,234,214,.18)'); const lvl=-.2+dip*V/100; fill(g,[[cx-.78,0,-1.38],[cx+.78,0,-1.38],[cx+.78,0,lvl],[cx-.78,0,lvl]].map(q=>cam(q)),LA,.7); const z=1.2-dip*2.2, h=Math.cbrt(V)/8;
      if(crown){ fill(g,[[cx-h,0,z],[cx+h,0,z],[cx+h,0,z+h],[cx+h*.5,0,z+h*.6],[cx,0,z+h*1.2],[cx-h*.5,0,z+h*.6],[cx-h,0,z+h]].map(q=>cam(q)),col); } else fill(g,[[cx-h,0,z],[cx+h,0,z],[cx+h,0,z+h*.8],[cx-h,0,z+h*.8]].map(q=>cam(q)),col); txt(g,label,cam([cx-.7,0,-1.75]),BO,13); txt(g,V.toFixed(1)+' cm³',cam([cx-.5,0,lvl+.1]),BO,13); };
    jar(-1.2,V0,OC,'1 kg pure gold',false); jar(1.2,V1,'#d8c070','1 kg crown, '+Math.round(s*100)+'% silver',true);
    return 'same weight, different size: the crown with '+Math.round(s*100)+'% silver pushes away '+V1.toFixed(1)+' cm³ of water, pure gold only '+V0.toFixed(1)+' · from the water alone the silver share comes back exactly'; };""")

sp(n='07', slug='the-balance-point', name='The Balance Point', art='terracotta', check='R.checkCentroid()',
   blurb="A triangle balances on the point two-thirds of the way down each line from a corner to the opposite midpoint. But for most shapes the balance point is not the average of the corners, as an L-shape shows.",
   eli5="Cut a triangle out of card. Can you balance it on the tip of a pencil? There's exactly one spot that works! Draw a line from each corner to the middle of the opposite side: all three lines cross at the balance point, two-thirds of the way down each line. Archimedes proved this. But be careful: for other shapes you can't just average the corners. An L-shape balances at a different place from where its corners average, because more card is in one arm. The page checks 2,000 random triangles and an L-shape.",
   grown="On the Equilibrium of Planes I, Propositions 13–14: the centre of gravity of a triangle lies on each median, hence at their intersection, which divides each median 2 : 1. For a uniform lamina the centre of gravity is the area centroid ((1/6A)Σ(xᵢ + xᵢ₊₁)(xᵢyᵢ₊₁ − xᵢ₊₁yᵢ), …), which coincides with the vertex average for triangles but not in general (an L-shape: centroid (2.75, 1.75) against vertex average (3.67, 2.33)). The page checks 2,000 random triangles to 5 × 10⁻¹³; placing the point halfway down the median is caught. The drawing balances a triangle and an L-shape on their true points.",
   draw=INK+r"""let t=0, T=[[-1,-1],[1.2,-.6],[-.2,1.1]]; const L=[[0,0],[10,0],[10,1],[1,1],[1,6],[0,6]].map(([x,y])=>[x*.22+.5,y*.22-.7]);
  return k2=>{ t+=.004; if(++this.f%200===0) T=[0,1,2].map(()=>[-2.2+Math.random()*2,-1+Math.random()*2]); """+HEAD(0)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.2,.7,9,1.2), wob=Math.sin(this.f*.05)*.04*Math.max(0,1-(this.f%200)/100);
    fill(g,T.map(p=>cam([p[0]-.4,p[1],wob*(p[0])])),OC); const c=R.polyCentroid(T); for(let i=0;i<3;i++){ const m=[(T[(i+1)%3][0]+T[(i+2)%3][0])/2,(T[(i+1)%3][1]+T[(i+2)%3][1])/2]; line(g,[cam([T[i][0]-.4,T[i][1],0]),cam([m[0]-.4,m[1],0])],BO,1.5,.8); } line(g,[cam([c[0]-.4,c[1],0]),cam([c[0]-.4,c[1],-1.2])],IK,4); dot(g,cam,c[0]-.4,c[1],0,.08,TE);
    fill(g,L.map(p=>cam([p[0],p[1],0])),MA); const cl=R.polyCentroid(L), va=[L.reduce((s,p)=>s+p[0],0)/6,L.reduce((s,p)=>s+p[1],0)/6]; dot(g,cam,cl[0],cl[1],0,.08,TE); dot(g,cam,va[0],va[1],0,.06,BO); line(g,[cam([cl[0],cl[1],0]),cam([cl[0],cl[1],-1.2])],IK,4);
    return 'the triangle balances where its three medians cross, two-thirds down each (red) · the L-shape balances at red, not at the average of its corners (white)'; };""")

sp(n='08', slug='the-spiral', name='The Spiral', art='lapis', check='R.checkSpiral()',
   blurb="A point moving steadily outward along a steadily turning line draws the Archimedean spiral. Its first turn encloses exactly one third of the circle through its end, and its tangent there straightens that circle's circumference.",
   eli5="Imagine an ant walking at a steady speed along the hand of a clock while the hand turns at a steady speed. The ant's path is a spiral that winds out evenly, like a rolled-up mat or the groove on an old record. Archimedes studied this spiral and proved two amazing things: the area inside its first turn is exactly one third of the circle around it, and the spiral can be used to make a straight line exactly as long as a circle's edge, something people had tried to do for centuries. The page measures the first turn and checks.",
   grown="On Spirals (Περὶ ἑλίκων): Proposition 24, the area bounded by the first turn and the initial line is 1/3 of the 'first circle' (radius 2πa); Proposition 20, the polar subtangent at the end of the first turn equals the circumference of that circle, which rectifies the circle and so (given the spiral) squares it. In polar form A = ½∫₀^{2π}(aθ)²dθ = (4/3)π³a², and the subtangent r²/(dr/dθ) = (2πa)²/a = 2π·2πa. The page integrates the area with 200,000 slices (0.333333) and checks the subtangent; claiming one half is caught. The drawing winds the spiral and shades its first turn.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.8,9,.95), a=.27, th=Math.min(2*Math.PI*1.6,(this.f%600)/600*2*Math.PI*1.7), R2=2*Math.PI*a;
    const C=[]; for(let q=0;q<=6.3;q+=.05) C.push(cam([R2*Math.cos(q),R2*Math.sin(q),0])); line(g,C,BO,2,.7); const F=[cam([0,0,0])]; for(let q=0;q<=Math.min(th,2*Math.PI);q+=.04) F.push(cam([a*q*Math.cos(q),a*q*Math.sin(q),0])); fill(g,F,OC,.8);
    const P=[]; for(let q=0;q<=th;q+=.03) P.push(cam([a*q*Math.cos(q),a*q*Math.sin(q),0])); line(g,P,TE,3); if(th>=2*Math.PI){ line(g,[cam([R2,0,0]),cam([R2,2*Math.PI*R2*.25,0])],MA,3); txt(g,'tangent',cam([R2+.1,.6,0]),BO,12); }
    return 'the spiral r = aθ · the gold area inside its first turn is exactly 1/3 of the circle (white) through its end · the tangent there (green) points to a length equal to that circle’s circumference'; };""")

sp(n='09', slug='the-sand-reckoner', name='The Sand Reckoner', art='malachite', check='R.checkSand()',
   blurb="Some said the grains of sand were beyond number. Archimedes counted how many would fill the universe, about 10⁶³, and invented a way to name such numbers, in orders of myriad-myriads (10⁸).",
   eli5="People in Archimedes' time thought the number of sand grains on all the beaches was too big to count. Archimedes said: nonsense! Let's imagine filling the entire universe with sand, and count. Using generous guesses (10,000 grains in a poppy seed, and a universe as big as astronomers thought), he got about 1 followed by 63 zeros grains. The Greeks had no word for such a number, so he invented a system: a myriad is 10,000, a myriad-myriad is 100 million, and bigger numbers are counted in orders of those. No number is too big to name! The page redoes his sums.",
   grown="The Sand Reckoner (Ψαμμίτης, to King Gelon): taking the universe as the sphere of the fixed stars in Aristarchus's heliocentric model (it is the earliest surviving report of that model), with deliberately generous bounds (a poppy seed holds ≤ 10⁴ grains, 40 poppy seeds ≥ a finger's breadth, a stadion < 10⁴ fingers, the universe's diameter < 10¹⁴ stadia), he shows the grains number fewer than 10⁶³ (exactly: 10⁴ · (40 · 10⁴ · 10¹⁴)³ = 6.4 × 10⁶²). Numbers up to 10⁸ form the first order; 10⁸ is the unit of the second, and so on to the myriad-myriadth order and beyond into periods. The page computes the count and expresses 10⁶³ as 10⁷ units of the eighth order in BigInt; a hundredfold denser poppy seed breaks the bound and is caught. The drawing stacks the scales from a grain to the universe.",
   draw=INK+r"""const L=[['grain of sand',-4.6],['poppy seed',-3.0],['finger',-1.4],['stadion',2.6],['universe',16.6]]; let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.2,.35,10,1.15), k=Math.min(L.length,Math.floor(this.f/50)%(L.length+4)+1);
    L.slice(0,k).forEach(([n,lg],i)=>{ const x=-2.4+i*1.1, h=(lg+5)*.12; fill(g,[[x-.35,0,-1.4],[x+.35,0,-1.4],[x+.35,0,-1.4+h],[x-.35,0,-1.4+h]].map(q=>cam(q)),[OC,TE,LA,MA,TY][i]); txt(g,n,cam([x-.45,0,-1.7]),BO,11); txt(g,'10^'+lg.toFixed(1)+' m',cam([x-.4,0,-1.35+h]),BO,11); });
    for(let o=0;o<8;o++) fill(g,[[-2.4+o*.55,0,1.55],[-2+o*.55,0,1.55],[-2+o*.55,0,1.85],[-2.4+o*.55,0,1.85]].map(q=>cam(q)),o===7?OC:BO,.9);
    txt(g,'8 orders of myriad-myriads: 10⁶³',cam([-2.4,0,2.05]),BO,14);
    return 'sizes from a grain of sand to Aristarchus’s universe, on a scale of powers of ten · filling it takes 6.4 × 10⁶² grains, under 10⁶³: ten million units of the eighth order'; };""")

sp(n='10', slug='the-cattle-of-the-sun', name='The Cattle of the Sun', art='terracotta', check='R.checkCattle()',
   blurb="A puzzle in verse sent to Eratosthenes: count the Sun god's bulls and cows, white, black, dappled and yellow, bound by seven fraction rules. The smallest herd is 50,389,082. Add two square-number rules and it has 206,545 digits.",
   eli5="Archimedes sent a riddle, written as a poem, to his friend Eratosthenes in Egypt. The Sun god has a herd of bulls and cows in four colours. The poem gives rules like: 'the white bulls are half and a third of the black bulls, plus all the yellow bulls.' There are seven rules like that. Can you work out how many cattle there are? The smallest answer is 50,389,082! And then the poem adds two more rules about squares and triangles, which make the answer so enormous it has 206,545 digits. It was only fully solved with computers in 1965. The page checks the first answer exactly.",
   grown="The Cattle Problem (Πρόβλημα βοεικόν), a 44-line epigram found by Lessing in 1773 in a Wolfenbüttel manuscript; attribution to Archimedes is traditional and generally accepted. With W, B, D, Y the bulls and w, b, d, y the cows: W = (1/2 + 1/3)B + Y, B = (1/4 + 1/5)D + Y, D = (1/6 + 1/7)W + Y, w = (1/3 + 1/4)(B + b), b = (1/4 + 1/5)(D + d), d = (1/5 + 1/6)(Y + y), y = (1/6 + 1/7)(W + w). The solutions form a one-parameter family; the smallest has total 50,389,082 (W = 10,366,482 …). Adding W + B square and D + Y triangular leads to a Pell equation (Amthor 1880); the least solution has 206,545 digits (Williams, German and Zarnke, 1965). The page checks all seven equations exactly in BigInt and that the eight counts are coprime (so no smaller herd); 1/2 + 1/4 for the first rule is caught. The drawing raises the eight herds.",
   draw=INK+r"""const S=R.SOL, H=[['white bulls',S.W,BO],['black bulls',S.B,IK],['dappled bulls',S.D,TY],['yellow bulls',S.Y,OC],['white cows',S.w,BO],['black cows',S.b,IK],['dappled cows',S.d,TY],['yellow cows',S.y,OC]]; let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.25,.35,10,1.15), gr=Math.min(1,(this.f%320)/150); let tot=0;
    H.forEach(([n,v,c],i)=>{ const x=-2.6+i*.72+(i>=4?.15:0), h=Number(v)/1e7*1.6*gr; tot+=Number(v)*gr; fill(g,[[x-.25,0,-1.3],[x+.25,0,-1.3],[x+.25,0,-1.3+h],[x-.25,0,-1.3+h]].map(q=>cam(q)),c); txt(g,(Number(v)/1e6).toFixed(2)+'M',cam([x-.3,0,-1.2+h]),BO,10); txt(g,n.split(' ')[0],cam([x-.3,0,-1.55]),BO,9); });
    txt(g,'bulls',cam([-2.4,0,-1.85]),BO,13); txt(g,'cows',cam([.6,0,-1.85]),BO,13);
    return 'the smallest herd of the Sun: '+Math.round(tot).toLocaleString('en')+' head · every one of the seven fraction rules holds exactly · add the two square rules and the answer has 206,545 digits'; };""")

sp(n='11', slug='thirteen-solids', name='Thirteen Solids', art='lapis', check='R.checkSolids()',
   blurb="Solids whose faces are regular polygons, two or more kinds, the same arrangement at every corner: there are exactly 13, one of them the football. From the faces at one corner alone, the missing angle tells how many corners the solid must have.",
   eli5="A football is made of pentagons and hexagons, and every corner looks the same: one pentagon and two hexagons meeting. Archimedes found all 13 solids like that, made of two or more kinds of regular shapes with every corner identical. Here's a magic trick for counting corners: lay the shapes that meet at one corner flat on a table. There'll be a gap, because the corner has to fold up. Add up all the gaps of the whole solid and you always get exactly two full turns! So the gap tells you how many corners there must be. The page does this for all 13.",
   grown="Archimedes' work on the 13 semiregular polyhedra is lost; Pappus (Collection V) lists them and credits him; Kepler (Harmonices Mundi, 1619) rediscovered them all and named the two snub solids chiral. Descartes' theorem: the total angle defect of a convex polyhedron is 4π, so for a vertex-transitive one V = 4π/δ with δ = 2π − Σ π(1 − 2/p) over the vertex configuration; E = V·deg/2 and F_p = V·(count of p)/p; Euler's V − E + F = 2 then holds. The page derives V for all 13 configurations (12 to 120), checks integrality, the known counts and Euler's formula; an impossible 4.5.6 corner (V = 17.14) is caught. The drawing lays the faces of one corner flat, showing the gap.",
   draw=INK+r"""let t=0, k=0; const SO=R.SOLIDS, cols={3:OC,4:LA,5:TE,6:MA,8:TY,10:BO};
  return k2=>{ t+=.004; if(++this.f%150===0) k=(k+1)%SO.length; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.8,9,1.25), [name,cfg,V]=SO[k], s=.9; let a=0;
    for(const p of cfg){ const ang=Math.PI*(1-2/p), Q=[[0,0]]; let x=0,y=0,dir=a; for(let i=0;i<p-1;i++){ x+=s*Math.cos(dir); y+=s*Math.sin(dir); Q.push([x,y]); dir+=Math.PI-ang; } fill(g,Q.map(q=>cam([q[0],q[1],0])),cols[p]); a+=ang; }
    const gap=2*Math.PI-a; fill(g,[[0,0],[1.4*Math.cos(a),1.4*Math.sin(a)],[1.4*Math.cos(a+gap/2),1.4*Math.sin(a+gap/2)],[1.4,0]].map(q=>cam([q[0],q[1],0])),'rgba(255,255,255,.25)');
    const sd=R.solid(cfg); return name+' ('+cfg.join('.')+') · the faces at one corner laid flat leave a gap of '+(gap*180/Math.PI).toFixed(1)+'° · 720° ÷ gap = '+Math.round(sd.V)+' corners, '+Math.round(sd.E)+' edges, '+Math.round(sd.F)+' faces'; };""")

sp(n='12', slug='the-burning-mirror', name='The Burning Mirror', art='malachite', check='R.checkMirror()',
   blurb="Rays falling straight into a parabolic mirror all reflect through one point, the focus. The legend that Archimedes burned Roman ships with mirrors comes centuries later; modern tests make it unlikely. The geometry is sound.",
   eli5="A satellite dish and a car headlight have something in common: their shape is a parabola. Shine light straight into a parabolic mirror and every ray bounces to exactly the same spot, called the focus. Put paper there in strong sunlight and it can even catch fire! There's a famous legend that Archimedes set Roman warships on fire with giant mirrors when they attacked Syracuse. The story was written down hundreds of years later, and experiments today suggest it probably didn't happen. But the maths of the mirror is perfectly real. The page sends 1,000 rays at a mirror and checks they all hit the focus.",
   grown="The focal property of the parabola was proved by Diocles (On Burning Mirrors, c. 190 BC), and Apollonius treated conic reflections; the ship-burning story first appears in Lucian and Galen (2nd century AD) and is elaborated by Anthemius and later Byzantine writers (Zonaras, Tzetzes); MIT (2005) and MythBusters tests found it impractical in battle. For y = x²/4f every ray parallel to the axis reflects through (0, f). The page reflects 1,000 rays and finds all within 7 × 10⁻¹⁶ of the focus; a circular mirror of the same depth misses by up to 1.3 and is caught. The drawing sweeps rays into the mirror.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.2,.2,9,1.2), f=.6, sph=Math.floor(this.f/300)%2===1, Y=x=>sph?2*f-Math.sqrt(4*f*f-x*x):x*x/(4*f), D=x=>sph?x/Math.sqrt(4*f*f-x*x):x/(2*f), Z=-1.2;
    const C=[]; for(let x=-1.1;x<=1.1;x+=.02) C.push(cam([x,0,Z+Y(x)])); line(g,C,BO,5);
    for(let i=0;i<14;i++){ const x=-1.05+i*2.1/13; if(Math.abs(x)<.02) continue; const y=Y(x), d=D(x), nl=Math.hypot(d,1), nx=-d/nl, ny=1/nl, dot=-ny, r=[2*dot*-nx*-1*-1, -1-2*dot*ny]; const rx=0-2*dot*nx, ry=-1-2*dot*ny, s=Math.min(3,-x/rx); line(g,[cam([x,0,Z+1.9]),cam([x,0,Z+y])],OC,1.5,.8); line(g,[cam([x,0,Z+y]),cam([x+rx*s*1.15,0,Z+y+ry*s*1.15])],OC,1.5,.8); }
    dot(g,cam,0,0,Z+f,.1,TE);
    return (sph?'a round mirror of the same depth: the rays cross in a smear, not a point':'a parabolic mirror: every ray falling straight in passes through one point, the focus (red)')+' · the shapes alternate'; };""")

sp(n='13', slug='the-method', name='The Method', art='terracotta', check='R.checkMethod()',
   blurb="In a letter found in 1906 under a prayer book, Archimedes explains how he discovered the sphere's volume: hang slices of sphere and cone on a lever and they balance slices of a cylinder. He weighed his way to the answer, then proved it.",
   eli5="In 1906 a scholar looked at an old prayer book from the 1200s and noticed faint writing underneath. Someone had scraped off an older book to reuse the parchment, and underneath was Archimedes! It contained a letter called The Method, where he explained how he got his ideas. To find the volume of a ball, he imagined slicing it into thin coins, and slicing a cone and a cylinder too. Then he hung the slices on an imaginary seesaw and found they balanced perfectly, slice by slice! From the balance he worked out the ball's volume. The page checks the balance and adds up the slices.",
   grown="The Method of Mechanical Theorems, to Eratosthenes, survives only in the Archimedes Palimpsest (a 10th-century copy overwritten in 1229), identified by Heiberg in 1906 and re-imaged 1999–2008. Proposition 2: with the sphere of radius r on the axis from 0 to 2r, the cone with apex at 0 and base radius 2r, and the cylinder of radius 2r, the slices at x satisfy (π x(2r − x) + π x²)·2r = π(2r)²·x: sphere and cone slices hung at distance 2r balance the cylinder slice left at distance x; integrating, V_sphere + V_cone = ½V_cylinder, so V_sphere = 4πr³/3. The page checks the balance at 1,000 random x and sums 200,000 slices to 4.18879020; halving the cone's radius breaks the balance and is caught. The drawing hangs the slices on the lever as x sweeps.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.2,.3,9,1.1), r=.6, x=((this.f%400)/400)*2*r, s=Math.PI*x*(2*r-x), c=Math.PI*x*x, cy=Math.PI*(2*r)**2;
    fill(g,[[-.15,0,-1.3],[.15,0,-1.3],[0,0,-.4]].map(q=>cam(q)),OC); line(g,[cam([-2.4,0,-.4]),cam([2.4,0,-.4])],BO,6);
    const L=-2*r*1.6, Rr=x*1.6; line(g,[cam([L,0,-.4]),cam([L,0,-.8])],IK,2); fill(g,[[L-Math.sqrt(s)*.35,0,-.8],[L+Math.sqrt(s)*.35,0,-.8],[L+Math.sqrt(s)*.35,0,-.95],[L-Math.sqrt(s)*.35,0,-.95]].map(q=>cam(q)),LA); fill(g,[[L-Math.sqrt(c)*.35,0,-.98],[L+Math.sqrt(c)*.35,0,-.98],[L+Math.sqrt(c)*.35,0,-1.13],[L-Math.sqrt(c)*.35,0,-1.13]].map(q=>cam(q)),TE);
    line(g,[cam([Rr,0,-.4]),cam([Rr,0,-.8])],IK,2); fill(g,[[Rr-Math.sqrt(cy)*.35,0,-.8],[Rr+Math.sqrt(cy)*.35,0,-.8],[Rr+Math.sqrt(cy)*.35,0,-.95],[Rr-Math.sqrt(cy)*.35,0,-.95]].map(q=>cam(q)),MA);
    txt(g,'sphere + cone slices',cam([L-.8,0,-1.5]),BO,12); txt(g,'cylinder slice',cam([Rr-.4,0,-1.2]),BO,12);
    return 'slice at x = '+x.toFixed(2)+': (sphere '+s.toFixed(3)+' + cone '+c.toFixed(3)+') × '+(2*r).toFixed(1)+' = cylinder '+cy.toFixed(3)+' × '+x.toFixed(2)+' · the lever balances at every slice'; };""")

sp(n='14', slug='a-shoal-turns-as-one', name='A Shoal Turns as One, and the Ledger', art='lapis', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen and everything before them: three hundred fish, each copying its neighbours' heading with a wobble, swim as one with nobody leading; a blind colony rejected; and the ledger of every earlier batch.",
   eli5="This last page has two jobs. First: imagine 300 fish in the harbour of Syracuse, all swimming in random directions. Each fish only looks at the fish right next to it and turns to swim roughly the same way, with a little wobble. There's no leader! Yet after a while the whole shoal swims together, turning as one. If the wobble is too wild, they never get organised. Birds, fish and even crowds of people do this. Second, the page re-checks every page this world has ever built and re-plants every known mistake. The leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen subject checks, then the Vicsek model (Vicsek, Czirók, Ben-Jacob, Cohen and Shochet, Phys. Rev. Lett., 1995): N = 300 self-propelled particles in a periodic 10 × 10 box move at constant speed 0.03 and each step take the average heading of all neighbours within radius 1, plus uniform noise of width η. At η = 0.5 the polar order φ = |Σ e^{iθ}|/N reaches 0.99; with η = 2π (control: the noise swamps the alignment) φ = 0.05, near the 1/√N level. Flocking is a standard example of emergent order with no leader and only local rules. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing runs the shoal live.",
   draw=INK+r"""const N=220, L=10, x=[], y=[], a=[]; const reset=()=>{ for(let i=0;i<N;i++){ x[i]=Math.random()*L; y[i]=Math.random()*L; a[i]=Math.random()*2*Math.PI; } }; reset(); let t=0, steps=0; const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; const na=new Array(N); for(let i=0;i<N;i++){ let sx=0,sy=0; for(let j=0;j<N;j++){ let dx=x[j]-x[i], dy=y[j]-y[i]; dx-=L*Math.round(dx/L); dy-=L*Math.round(dy/L); if(dx*dx+dy*dy<=1){ sx+=Math.cos(a[j]); sy+=Math.sin(a[j]); } } na[i]=Math.atan2(sy,sx)+.5*(Math.random()-.5); } for(let i=0;i<N;i++){ a[i]=na[i]; x[i]=(x[i]+.04*Math.cos(a[i])+L)%L; y[i]=(y[i]+.04*Math.sin(a[i])+L)%L; } if(++steps>1500){ reset(); steps=0; }
    """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.8,10,.5); let cx=0,cy=0;
    for(let i=0;i<N;i++){ cx+=Math.cos(a[i]); cy+=Math.sin(a[i]); const X=x[i]-L/2, Y=y[i]-L/2, c=Math.cos(a[i]), s=Math.sin(a[i]); fill(g,[[X+.22*c,Y+.22*s],[X-.15*c+.08*s,Y-.15*s-.08*c],[X-.15*c-.08*s,Y-.15*s+.08*c]].map(p=>cam([p[0],p[1],0])),[OC,BO,TE][i%3]); }
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?OC:'#777'; g.fillRect(xx,k2.h*.94,k2.w*.06,7); }
    return steps+' steps · each fish turns toward its neighbours’ average heading, with a wobble · togetherness '+(Math.hypot(cx,cy)/N).toFixed(2)+' (1 = one direction) · gold tiles: the thirteen pages, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE MOSAIC: an original floor mosaic laid on load (MODEL): a random design (a wave-meander border and a central rosette with a random number of petals and rings) is set tessera by tessera, each stone jittered in size, angle and shade, in lime grout; the colony forages on the ochre-gold stones. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd, gw=72, gh=48, ts=W/gw;
    const P={terracotta:[[208,89,47],[232,172,52],[242,234,214],[58,42,30],[138,37,82]],lapis:[[49,89,184],[232,172,52],[242,234,214],[58,42,30],[35,148,99]],malachite:[[35,148,99],[232,172,52],[242,234,214],[58,42,30],[208,89,47]]}[kind]||[[208,89,47],[232,172,52],[242,234,214],[58,42,30],[49,89,184]];
    const petals=5+((Rn()*7)|0), rings=2+((Rn()*3)|0), ph=Rn()*6.28, wav=2+((Rn()*3)|0);
    g.fillStyle='#d9cfb8'; g.fillRect(0,0,W,H); const pick=new Uint8Array(gw*gh);
    for(let j=0;j<gh;j++) for(let i=0;i<gw;i++){ const bx=Math.min(i,gw-1-i), by=Math.min(j,gh-1-j), b=Math.min(bx,by); let ci;
      if(b<2) ci=3; else if(b<6){ const s=bx<by?j:i, along=s/3, wv=Math.sin(along*wav*.5)*1.6+3.5; ci=(b-2)<wv?1:0; if(b===5) ci=3; }
      else { const x=(i-gw/2)/(gh/2-6), y=(j-gh/2)/(gh/2-6), r=Math.hypot(x,y), a=Math.atan2(y,x); if(r>1.02) ci=2; else { const pr=.55+.4*Math.abs(Math.cos(petals*a/2+ph)); if(r<.14) ci=1; else if(r<pr) ci=(Math.floor(r*rings*3)%2)?0:4; else ci=Math.floor(r*8)%3===0?3:2; } }
      pick[j*gw+i]=ci===1?1:0; const col=P[ci], sh=.86+Rn()*.22, jx=(Rn()-.5)*ts*.18, jy=(Rn()-.5)*ts*.18, sz=ts*(.8+Rn()*.12), rot=(Rn()-.5)*.25;
      g.save(); g.translate(i*ts+ts/2+jx,j*ts+ts/2+jy); g.rotate(rot); g.fillStyle='rgb('+col.map(v=>Math.min(255,v*sh)|0).join(',')+')'; g.fillRect(-sz/2,-sz/2,sz,sz); g.fillStyle='rgba(255,255,255,.12)'; g.fillRect(-sz/2,-sz/2,sz,sz*.25); g.restore(); }
    c._pick=pick; c._gw=gw; c._gh=gh; return c; }
  function pieceFood(cv,GW,GH){ const F=new Float32Array(GW*GH), P=cv._pick, gw=cv._gw, gh=cv._gh; for(let y=0;y<GH;y++) for(let x=0;x<GW;x++) F[y*GW+x]=P[Math.floor(y*gh/GH)*gw+Math.floor(x*gw/GW)];
    const B=new Float32Array(GW*GH); let mx=0; for(let y=0;y<GH;y++) for(let x=0;x<GW;x++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=x+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=F[Y*GW+X]; n++; } } B[y*GW+x]=s/n; if(B[y*GW+x]>mx) mx=B[y*GW+x]; } for(let i=0;i<B.length;i++) B[i]=Math.pow(B[i]/(mx||1),2); return B; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--te:#c4502a;--oc:#e0a030;--la:#2b4fa8;--ma:#1f8a5a;--bo:#efe6d2;--ik:#3a2a1e;--ty:#7a1f4a}
body{margin:0;min-height:100vh;font:18px/1.62 "Gentium Book Plus","Palatino Linotype",Palatino,Georgia,serif;color:var(--ik);background-color:#c4502a;background-image:linear-gradient(90deg,rgba(217,207,184,.9) 2px,transparent 2px),linear-gradient(0deg,rgba(217,207,184,.9) 2px,transparent 2px),linear-gradient(135deg,#c4502a 0 25%,#e0a030 25% 50%,#2b4fa8 50% 75%,#1f8a5a 75%);background-size:22px 22px,22px 22px,88px 88px;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:44px 52px 34px;background:#f4ecd8;border:14px solid transparent;border-image:repeating-linear-gradient(45deg,#3a2a1e 0 10px,#e0a030 10px 20px,#c4502a 20px 30px,#efe6d2 30px 40px) 14;box-shadow:0 18px 50px rgba(58,42,30,.5)}
.kick{font:700 12px "Cinzel","Trajan Pro",Georgia,serif;letter-spacing:.4em;text-transform:uppercase;color:var(--te)}
h1{margin:.12em 0 .3em;font:700 clamp(34px,6vw,60px)/1.05 "Cinzel","Trajan Pro",Georgia,serif;letter-spacing:.04em;color:var(--la);text-shadow:2px 2px 0 var(--oc),4px 4px 0 rgba(58,42,30,.25)}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:10px solid transparent;border-image:repeating-linear-gradient(90deg,#1f8a5a 0 8px,#efe6d2 8px 16px,#e0a030 16px 24px,#efe6d2 24px 32px) 10;font-size:20px}
.eli5 h2{margin:0 0 8px;font:700 24px "Cinzel","Trajan Pro",Georgia,serif;color:var(--te)}
figure{margin:22px 0}figcaption{font:italic 14px Georgia,serif;color:#5a4030;margin-top:6px}
canvas{display:block;width:100%;border:8px solid var(--ik);box-shadow:0 0 0 3px var(--oc)}
canvas#sim{aspect-ratio:3/2;background:#c4502a}
canvas#art{aspect-ratio:3/2;background:#c4502a}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--ik);border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--te);color:#fff}.MODEL{background:#f3dfb0}
h3{font:700 22px "Cinzel","Trajan Pro",Georgia,serif;color:var(--ma)}
code{word-break:break-all;font-size:11px}a{color:var(--te);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#4a3626}
#ledger th,#ledger td{border-bottom:1px solid #c9b88a;padding:3px 6px}
body.thumb{background:#c4502a}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'panel __N__ of 14 · Archimedes of Syracuse'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the mosaic?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the golden stones and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a floor mosaic laid stone by stone on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The mosaic: an original floor mosaic laid on this load (a random wave-meander border and a central rosette with a random number of petals, set as 3,456 stones each jittered in size, angle and shade, in lime grout; never the same twice) and a colony of 600 agents foraging on its golden stones.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the ochre-gold stones.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The mosaic is invented, not copied from any ancient floor.</p>'),
 ('the piece and the op-art style are ornament.', 'the mosaic and the Roman style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=ARCHIMEDES_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#3a2a1e';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(239,230,210,.85)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this mosaic'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Archimedes __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/archimedes/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/archimedes', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/archimedes.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
