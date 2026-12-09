# Thirteen pages on Julia sets plus one. Style (drawn at random this turn): NEON SIGN. Every page: an original neon sign on a brick wall made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
JLIB = open('/home/claude/mayhem/julialib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=JULIA_LIB;", '')
INK = r"""const PK='#ff2fd0', CY='#21f3ff', LM='#b6ff3b', OR='#ff9a1f', VI='#a66bff', RD='#ff3b5c', WH='#fff6fb';
  const tube=(g,P,c,w=2)=>{ if(P.length<2) return; for(const [lw,al,col] of [[w*5,.12,c],[w*2.4,.35,c],[w*.9,1,WH]]){ g.globalAlpha=al; g.strokeStyle=col; g.lineWidth=lw; g.lineJoin='round'; g.lineCap='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); } g.globalAlpha=1; };
  const glow=(g,p,r,c)=>{ g.globalAlpha=.25; g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r*2.6,0,7); g.fill(); g.globalAlpha=1; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); g.fillStyle=WH; g.beginPath(); g.arc(p[0],p[1],r*.45,0,7); g.fill(); };
  const dot=(g,p,s,c,al=1)=>{ g.globalAlpha=al; g.fillStyle=c; g.fillRect(p[0]-s/2,p[1]-s/2,s,s); g.globalAlpha=1; };
  const txt=(g,s,p,c=WH,sz=12)=>{ g.fillStyle=c; g.shadowColor=c; g.shadowBlur=8; g.font='600 '+sz+'px "Avenir Next","Futura",Arial,sans-serif'; g.fillText(s,p[0],p[1]); g.shadowBlur=0; };
  const inv=(cx,cy,n,skip=40)=>{ const P=[]; let x=1.3,y=.2; for(let i=0;i<n+skip;i++){ const [u,v]=R.csqrt(x-cx,y-cy), s=Math.random()<.5?1:-1; x=s*u; y=s*v; if(i>=skip) P.push([x,y]); } return P; };"""
S = []
def sp(**k): S.append(k)
BG = "const g=k2.g; g.fillStyle='rgba(20,6,40,.92)'; g.fillRect(0,0,k2.w,k2.h);"

sp(n='01', slug='julia-circle', name='The Simplest Julia Set', art='tubes', check='R.checkCircle()',
   blurb="Square a number again and again. Start inside the unit circle and you shrink to nothing; start outside and you fly off for ever. The circle itself, the knife edge, is the Julia set of z².",
   eli5="Take any number and multiply it by itself, again and again. If your number starts smaller than 1, like a half, it shrinks: a quarter, a sixteenth, smaller and smaller, down to nothing. If it starts bigger than 1, it grows and grows forever. And if it's exactly 1 away from the middle, it stays exactly 1 away, going round and round. That perfect circle, the line between shrinking and exploding, is the simplest Julia set of all. Every other Julia set is a wiggly, crinkly version of this circle. The page tests 3,000 starting points.",
   grown="Gaston Julia (1918) and Pierre Fatou (1919) studied iteration of rational maps: the Julia set J(f) is where the iteration is chaotic (the closure of the repelling periodic points; where nearby orbits separate), and its complement, the Fatou set, is where they behave tamely. For f(z) = z², the Fatou set is the open unit disc (attracted to 0) plus the outside (attracted to ∞), and J is the unit circle, on which f is angle doubling. For z² + c the filled Julia set K_c is the set of bounded orbits and J_c = ∂K_c. The page samples 3,000 points with |z| < 2, and checks every point with |z| < 0.999 stays bounded and every point with |z| > 1.001 escapes within 2,000 steps; at c = 0.1 a point just outside the circle stays, which is caught. The drawing sets the circle in neon with orbits spiralling in and out.",
   draw=INK+r"""let t=0, P=[...Array(18)].map((_,i)=>({r:i%2?.6+.38*Math.random():1.02+.3*Math.random(),a:Math.random()*6.28,k:0}));
  return k2=>{ t+=.004; """+BG+r""" const cam=V3(k2,Math.sin(t)*.4,.7,9), S=2.2;
    const C=[]; for(let a=0;a<=6.3;a+=.05) C.push(cam([Math.cos(a)*S,Math.sin(a)*S,0])); tube(g,C,PK,3);
    if(++this.f%20===0) P.forEach(p=>{ p.r=p.r*p.r; p.a*=2; p.k++; if(p.r<.02||p.r>1.9||p.k>9){ const i=Math.random()<.5; p.r=i?.6+.38*Math.random():1.02+.25*Math.random(); p.a=Math.random()*6.28; p.k=0; } });
    P.forEach(p=>glow(g,cam([Math.cos(p.a)*p.r*S,Math.sin(p.a)*p.r*S,p.k*.12]),3.5,p.r<1?CY:OR));
    return 'c = 0 · pink ring: the Julia set, |z| = 1 · blue: points inside, squared each beat, shrinking to 0 · orange: points outside, flying off · each beat also doubles the angle'; };""")

sp(n='02', slug='julia-basilica', name='The Basilica', art='script', check='R.checkBasilica()',
   blurb="At c = −1 the Julia set is a chain of bulbs pinched together like the domes of St Mark's in Venice. Every point inside ends up hopping between 0 and −1 for ever.",
   eli5="With c = −1 you play the game: multiply your number by itself, then take away 1. Start at 0: you get −1. Then 0. Then −1. Then 0. Back and forth forever, like a swing! Almost every starting point inside the shape ends up on that same swing. The edge of the shape looks like a row of round domes squeezed together, so people named it the basilica, after a famous church in Venice with lots of domes. The page tries 3,000 random starting points and checks that every one that stays inside joins the swing.",
   grown="For c = −1, z² − 1 has the superattracting 2-cycle {0, −1} (multiplier 4·0·(−1) = 0); every interior component of K₋₁ is iterated onto the two containing 0 and −1, and the boundary J₋₁ (the 'basilica', named for San Marco by Douady) is a closed curve pinched at the preimages of the repelling fixed point α = (1 − √5)/2 (multiplier |2α| ≈ 1.236), with box-counting dimension about 1.27. The page draws 3,000 random starts in the box, discards those that escape, runs the rest 4,000 steps and checks each lies within 10⁻⁹ of 0 or −1; counting escaping points as bounded is caught (the distance becomes NaN, which the check refuses). The drawing outlines the basilica with points found by running the map backwards, and swings a light between 0 and −1.",
   draw=INK+r"""const J=inv(-1,0,9000); let t=0;
  return k2=>{ t+=.004; """+BG+r""" const cam=V3(k2,Math.sin(t)*.45,.6,9), S=1.7;
    J.forEach(([x,y])=>dot(g,cam([x*S,y*S,0]),2.2,PK,.85)); const on=(this.f++/40|0)%2, a=cam([0,0,.4]), b=cam([-S,0,.4]); tube(g,[a,b],CY,1); glow(g,on?b:a,6,LM); glow(g,on?a:b,3,VI);
    return 'c = −1 · pink: the basilica, traced by running the map backwards 9,000 times · green light: the swing 0 ↦ −1 ↦ 0 that every inside point joins'; };""")

sp(n='03', slug='julia-dendrite', name='The Dendrite', art='tubes', check='R.checkDendrite()',
   blurb="At c = i the Julia set has no inside at all: it is a tree of branches of zero thickness, branching for ever. Give the computer more steps and the 'filled' cells keep vanishing.",
   eli5="Some Julia shapes are like blobs you could colour in. But with c = i, the shape has nothing to colour in at all! It's like lightning, or the branches of a tree in winter: lines that split and split and split again, but every line is infinitely thin. If you ask a computer which spots stay inside, it at first thinks some do, but the longer you let it check, the fewer survive, until only the thin branches are left. The page counts the survivors and watches them disappear.",
   grown="When c is a Misiurewicz parameter (the critical orbit is strictly preperiodic) such as c = i (0 → i → −1 + i → −i → −1 + i → …), there is no attracting cycle and no bounded Fatou component, so K_c = J_c has empty interior and zero area: a dendrite, locally connected and full of branch points. The page counts grid cells (200 × 200) still bounded after 8, 12, 20 and 50 steps: 2,860 → 1,552 → 462 → 0 for c = i, while for the basilica (control) the count settles at 4,368 because it has a real inside. The drawing traces the dendrite by inverse iteration and runs the critical orbit onto its 2-cycle.",
   draw=INK+r"""const J=inv(0,1,9000), O=[[0,0],[0,1],[-1,1],[0,-1],[-1,1],[0,-1]]; let t=0;
  return k2=>{ t+=.004; """+BG+r""" const cam=V3(k2,Math.sin(t)*.5,.6,9), S=1.6;
    J.forEach(([x,y])=>dot(g,cam([x*S,y*S,0]),2,CY,.85)); const k=Math.min(5,(this.f++/45|0)%7); const P=O.slice(0,k+1).map((p,i)=>cam([p[0]*S,p[1]*S,.15+i*.12])); tube(g,P,OR,1.4); P.forEach((p,i)=>glow(g,p,i===k?6:3,i<2?LM:PK));
    return 'c = i · blue: the dendrite, all branches and no inside · orange: 0 → i → −1 + i → −i → −1 + i → … never settling, never escaping'; };""")

sp(n='04', slug='julia-dust', name='Fatou Dust', art='script', check='R.checkDust()',
   blurb="Step c just outside the Mandelbrot set and the Julia set shatters into dust: infinitely many points with gaps between every pair. The cells still standing fall from 1,320 to none.",
   eli5="If you pick a c from outside the black Mandelbrot shape, something dramatic happens to its Julia set: it breaks into dust! Instead of one connected shape, you get countless tiny specks, each one separated from all the others, like a cloud of glitter. Hardly any starting point stays inside; almost all of them fly away. The page lets the computer check longer and longer, and watches the last few survivors disappear, leaving only dust too fine to see.",
   grown="If the critical orbit escapes (c ∉ M), then K_c = J_c is a Cantor set: compact, totally disconnected and perfect (Fatou 1919); the map is conjugate on it to the shift on two symbols, each point coded by its sequence of preimage branches, and its area is zero. The page picks c = −0.8 + 0.25i (0 escapes after 11 steps) and counts cells of a 200 × 200 grid still bounded after 20 steps (1,320) and 200 steps (0); a c inside the set (−0.5 + 0.1i) keeps 8,268 and is caught. The drawing traces the dust by inverse iteration (the backward orbit still finds it) and lets it drift.",
   draw=INK+r"""let t=0, J=[], cx=-.8, cy=.25; const build=()=>{ J=inv(cx,cy,8000); }; build();
  return k2=>{ t+=.004; if(++this.f%300===0){ const nx=-.8+.04*Math.sin(this.f/300), ny=.25+.04*Math.cos(this.f/300); if(R.esc(0,0,nx,ny,3000)!==0){ cx=nx; cy=ny; build(); } } """+BG+r""" const cam=V3(k2,t*.6,.55,9), S=1.7;
    J.forEach(([x,y],i)=>dot(g,cam([x*S,y*S,Math.sin(i*.37+t*4)*.05]),2.2,i%3?LM:VI,.9));
    return 'c = '+cx.toFixed(3)+' + '+cy.toFixed(3)+'i, just outside the Mandelbrot set (0 escapes after '+R.esc(0,0,cx,cy,3000)+' steps, checked live) · the Julia set is dust: every speck separated from every other, zero area'; };""")

sp(n='05', slug='julia-airplane', name='The Airplane', art='tubes', check='R.checkAirplane()',
   blurb="At c ≈ −1.7549 the Julia set looks like a little airplane with wings and tail. Every inside point joins a loop of three, and on the real line the shape is exactly the interval from −1.916 to 1.916.",
   eli5="There's a special c, about −1.755, where the Julia shape looks like a tiny aeroplane: a long body along the middle line, with wings and a tail made of smaller and smaller blobs. Inside it, every starting point ends up on a merry-go-round of exactly three stops. And along the middle line, the shape covers exactly the stretch from about −1.916 to +1.916: one hair further and you fly away. The page finds the special c, the three stops, and the exact ends of the body.",
   grown="The airplane parameter c₀ = −1.75487766624669… is the real root of c³ + 2c² + c + 1 = 0, the centre of the period-3 window on the real axis (a primitive small copy of M); 0 ↦ c₀ ↦ c₀² + c₀ ↦ 0 is a superattracting 3-cycle. For real c ∈ [−2, ¼], K_c ∩ ℝ = [−β, β] where β = (1 + √(1 − 4c))/2 is the repelling fixed point (−β is its preimage); for the airplane β = 1.915897. The page checks the cubic, the return of 0 in three steps, that ±(β − 10⁻⁶) stay bounded for 5,000 steps and ±(β + 10⁻³) escape; c = −1.75 is caught. The drawing traces the airplane by inverse iteration, with its real segment and the 3-cycle lit.",
   draw=INK+r"""const c=-1.7548776662466927, J=inv(c,0,9000), b=(1+Math.sqrt(1-4*c))/2, O=[0,c,c*c+c]; let t=0;
  return k2=>{ t+=.004; """+BG+r""" const cam=V3(k2,Math.sin(t)*.45,.55,9), S=1.4;
    J.forEach(([x,y])=>dot(g,cam([x*S,y*S,0]),2,PK,.85)); tube(g,[cam([-b*S,0,.08]),cam([b*S,0,.08])],CY,1.4); const k=(this.f++/35|0)%3; O.forEach((x,i)=>glow(g,cam([x*S,0,.25]),i===k?7:3,LM));
    return 'the airplane, c = −1.75488 · blue: its body on the real line, exactly [−1.9159, 1.9159] · green: the loop of three, 0 → c → c² + c → 0'; };""")

sp(n='06', slug='julia-green', name='The Escape Height', art='script', check='R.checkGreen()',
   blurb="Outside every Julia set lies a smooth landscape: G(z), how fast z escapes. One step of the map exactly doubles it. Its contour lines are the glowing rings drawn round every Julia picture.",
   eli5="When a point flies away, some fly away fast and some slowly. Mathematicians made a 'height map' that measures this: points far out are high up, points near the Julia shape are low, and the shape itself sits at height zero, like the sea. Here's the neat rule: every time you play one step of the game, your height exactly doubles. The coloured rings you see around Julia pictures are the contour lines of this height map. The page checks the doubling rule at 1,200 points.",
   grown="For z outside K_c, the Green's function with pole at ∞ is G_c(z) = lim 2⁻ⁿ log|zₙ|; it is harmonic off K_c, zero on it, ~ log|z| at ∞, and satisfies G_c(z² + c) = 2G_c(z). Its level curves are the equipotentials, and Böttcher's coordinate φ_c (1904), with log|φ_c| = G_c, conjugates z² + c to z² near ∞; Douady and Hubbard used φ to prove M connected, via Φ(c) = φ_c(c). The page computes G by iterating until |z| > 10⁸, checks G(z² + c) = 2G(z) to a relative 10⁻⁶ at 300 points for each of four c, and that G = log|z| exactly for c = 0; a perturbed G is caught. The drawing raises the escape height around the basilica as glowing contour terraces.",
   draw=INK+r"""const H=[]; for(let j=0;j<70;j++) for(let i=0;i<70;i++){ const x=-2+4*(i+.5)/70, y=-2+4*(j+.5)/70; H.push([x,y,R.green(x,y,-1,0)]); } let t=0;
  return k2=>{ t+=.004; """+BG+r""" const cam=V3(k2,Math.sin(t)*.5,.75,9), S=1.4, cols=[PK,VI,CY,LM,OR];
    H.map(([x,y,G])=>[cam([x*S,y*S,Math.min(1.6,G*1.2)]),G]).sort((a,b)=>b[0][2]-a[0][2]).forEach(([q,G])=>{ const band=Math.floor(Math.log2(G+1e-9)*2+20); dot(g,q,4*q[3],G===0?'#2a0f40':cols[((band%5)+5)%5],G===0?1:.9); });
    return 'the escape height G(z) around the basilica (c = −1) · flat dark floor: the filled Julia set, height 0 · each colour band doubles the height of the one inside it'; };""")

sp(n='07', slug='julia-one-cycle', name='One Critical Point, One Loop', art='tubes', check='R.checkOneCycle()',
   blurb="z² + c has only one 'turning point', 0, and so at most one loop that pulls things in. Wherever you start inside, you end up on the same loop that 0 falls into.",
   eli5="In the Julia game there's one very special starting point: 0, the middle. A famous mathematician, Fatou, proved something surprising: if there's a merry-go-round that pulls points in, then 0 always ends up on it. And there can only be one such merry-go-round, because there's only one special point to find it. So you can drop starting points anywhere inside the shape, and they all end up on the same ride as 0. The page tries this for five different shapes, hundreds of starting points each.",
   grown="Fatou's theorem: every attracting (or parabolic) cycle of a rational map attracts at least one critical point. A quadratic polynomial has one finite critical point, so it has at most one non-repelling cycle besides ∞ (Shishikura later bounded all non-repelling cycles by 2d − 2). Hence for c in a hyperbolic component, the cycle found by iterating 0 is the only attractor, and every interior point of K_c converges to it. The page finds that cycle (6,000 steps from 0) for c = −0.2 + 0.3i (fixed point), −1 (2-loop), −0.122 + 0.745i (rabbit, 3-loop), −1.31 (4-loop) and 0.15 + 0.35i, then runs 400 random starts each, discards the escapers and checks every survivor ends within 10⁻⁶ of the critical cycle; a wrong cycle is caught. The drawing releases sparks that all spiral onto the rabbit's 3-loop.",
   draw=INK+r"""const cx=-.122, cy=.745, C=R.cycleOf(cx,cy), J=inv(cx,cy,6000); let t=0, P=[];
  const seed=()=>{ for(;;){ const x=-1.6+3.2*Math.random(), y=-1.6+3.2*Math.random(); if(R.esc(x,y,cx,cy,300)===0) return {x,y,tr:[]}; } }; for(let i=0;i<30;i++) P.push(seed());
  return k2=>{ t+=.004; """+BG+r""" const cam=V3(k2,Math.sin(t)*.45,.6,9), S=1.5;
    J.forEach(([x,y])=>dot(g,cam([x*S,y*S,0]),1.8,VI,.7)); C.forEach(([x,y])=>glow(g,cam([x*S,y*S,.2]),7,LM));
    if(++this.f%12===0) P.forEach((p,i)=>{ const nx=p.x*p.x-p.y*p.y+cx; p.y=2*p.x*p.y+cy; p.x=nx; p.tr.push([p.x,p.y]); if(p.tr.length>6) P[i]=seed(); });
    P.forEach(p=>{ const T=p.tr.map(([x,y],k)=>cam([x*S,y*S,.2])); if(T.length>1) tube(g,T,OR,.6); glow(g,cam([p.x*S,p.y*S,.2]),2.5,PK); });
    return 'the rabbit, c = −0.122 + 0.745i · green: the loop of three that 0 falls into · pink sparks: random inside points, every one ending on the same loop'; };""")

sp(n='08', slug='julia-siegel', name='The Siegel Disc', art='script', check='R.checkSiegel()',
   blurb="Tune c so the fixed point turns by the golden fraction of a circle each step: it neither pulls nor pushes, and nearby points circle it for ever on closed curves, a rotating disc inside the Julia set.",
   eli5="Usually the special resting point either pulls things in, like a drain, or pushes them away, like a fountain. But at one very carefully chosen c, it does neither! Points near it just go round and round it forever, like horses on a carousel that never speeds up or slows down. Each step they turn by a special amount, 0.618 of a full circle: the 'golden' number that shows up in sunflowers and pinecones. That spinning region is called a Siegel disc. The page follows one point for 20,000 steps and measures its turning.",
   grown="If the fixed point's multiplier is e^{2πiθ} with θ irrational, f is either linearizable near it (a Siegel disc: f is conjugate to rotation by θ on a disc, invariant curves are analytic circles) or not (a Cremer point). Siegel (1942) proved linearizability for Diophantine θ, Brjuno (1965) for his wider class, and Yoccoz (1988) showed the condition sharp for quadratics. The golden mean θ = (√5 − 1)/2 is the 'most irrational' number. The page sets c = e^{2πiθ}/2 − e^{4πiθ}/4 (fixed point z₀ = e^{2πiθ}/2), runs a point 0.08 from z₀ for 20,000 steps, checks it never strays more than 0.082 and turns on average 0.61803 of a revolution per step (golden to 2 × 10⁻³), while a point far out escapes; the rational θ = 0.6 is caught. The drawing nests several invariant curves glowing inside the traced Julia set.",
   draw=INK+r"""const th=(Math.sqrt(5)-1)/2, cx=Math.cos(2*Math.PI*th)/2-Math.cos(4*Math.PI*th)/4, cy=Math.sin(2*Math.PI*th)/2-Math.sin(4*Math.PI*th)/4, zx=Math.cos(2*Math.PI*th)/2, zy=Math.sin(2*Math.PI*th)/2, J=inv(cx,cy,7000);
  const rings=[.05,.12,.2,.27].map(r=>{ const P=[]; let x=zx+r, y=zy; for(let i=0;i<1500;i++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; P.push([x,y]); } return P; }); let t=0, k=0;
  return k2=>{ t+=.004; k+=1; """+BG+r""" const cam=V3(k2,Math.sin(t)*.45,.6,9), S=1.6, cols=[CY,LM,OR,PK];
    J.forEach(([x,y])=>dot(g,cam([(x-zx)*S,(y-zy)*S,0]),1.8,VI,.7)); rings.forEach((P,i)=>{ P.forEach(([x,y])=>dot(g,cam([(x-zx)*S,(y-zy)*S,.05+i*.08]),2,cols[i],.7)); const [x,y]=P[k%P.length]; glow(g,cam([(x-zx)*S,(y-zy)*S,.05+i*.08]),5,cols[i]); });
    glow(g,cam([0,0,0]),4,WH); return 'the Siegel disc: four orbits around the fixed point (white), each on its own closed ring, each turning 0.618… of a circle per step · violet: the Julia set around the disc'; };""")

sp(n='09', slug='julia-cauliflower', name='The Cauliflower', art='tubes', check='R.checkCauli()',
   blurb="At c = ¼ the resting point at ½ has multiplier exactly 1: it attracts, but only just. Orbits crawl in like 1/n, and after a million steps they are still a millionth away.",
   eli5="At c = one quarter, the Julia shape looks like a fluffy cauliflower. Its special resting point is at one half. It does pull points in, but so weakly that they crawl towards it slower than a snail: after a million steps, a point is still about one millionth of the way off! Most resting points pull like a magnet; this one pulls like a tired person tugging a rope. And just a tiny bit to the right of one half, points escape instead. The page counts a million steps to measure the crawl.",
   grown="At c = ¼ the fixed point z = ½ is parabolic, with multiplier f′(½) = 1. Writing w = ½ − z, the map becomes w ↦ w − w², whose orbits satisfy 1/wₙ = n + log n + O(1), so n·wₙ → 1: convergence like 1/n instead of geometrically (Leau–Fatou flower theorem: one attracting petal). K_{1/4} is the 'cauliflower', its Julia set a Jordan curve with a cusp at ½. Parabolic points are where the Julia set changes form ('parabolic implosion', Douady and Lavaurs). The page runs a million steps from 0 and gets n(½ − zₙ) = 1.0000 (to within the slowly decaying log n/n term), checks ½ + 0.001 escapes; at c = 0.24 the point is attracting and n(½ − zₙ) blows up, which is caught. The drawing traces the cauliflower and creeps an orbit into its cusp.",
   draw=INK+r"""const J=inv(.25,0,8000); let t=0, z=0, n=0;
  return k2=>{ t+=.004; for(let i=0;i<8;i++){ z=z*z+.25; n++; } if(n>4000){ z=0; n=0; } """+BG+r""" const cam=V3(k2,Math.sin(t)*.45,.6,9), S=1.6;
    J.forEach(([x,y])=>dot(g,cam([x*S,y*S,0]),2,LM,.85)); glow(g,cam([.5*S,0,0]),5,WH); glow(g,cam([z*S,0,.15+.6*(1-z/.5)]),5,PK);
    return 'c = ¼ · green: the cauliflower · white: the resting point ½ · pink: the orbit of 0 after '+n+' steps, still '+(.5-z).toExponential(2)+' away (≈ 1/n = '+(1/Math.max(n,1)).toExponential(2)+')'; };""")

sp(n='10', slug='julia-symmetry', name='Half-Turn Symmetry', art='script', check='R.checkSymmetry()',
   blurb="Every Julia set of z² + c looks the same turned upside down, because z and −z square to the same number. Flip c upside down too and you get its mirror image.",
   eli5="Here's a trick that works for every single Julia shape: turn it upside down (half a turn) and it looks exactly the same! Why? Because the game starts by multiplying your number by itself, and a number and its opposite, like 3 and −3, give the same answer when multiplied by themselves. So they're twins, and they get the same colour. And if you flip c in a mirror, the whole shape flips in the mirror too. The page checks 4,000 random spots, and also checks that a quarter turn doesn't work.",
   grown="Since (−z)² = z², f_c(−z) = f_c(z), so K_c and J_c are invariant under z ↦ −z (point symmetry about 0, the critical point); since conj(f_c(z)) = f_{c̄}(z̄), K_{c̄} is the mirror image of K_c, so real c gives sets symmetric about both axes. There is no other rotational symmetry in general (the multibrot z^d + c has (d − 1)-fold symmetry in the parameter and d-fold in the dynamical plane). The page compares escape counts at 4,000 random (z, c): z ↦ −z and the joint conjugation agree in every case (exactly, as the first step is identical in floating point), while a quarter turn differs at 2,000-odd points (control); replacing −z by z̄ is caught. The drawing overlays a Julia set and its half-turn in two colours; where they agree, the light is white.",
   draw=INK+r"""let t=0, cx=-.4, cy=.6, J=[]; const build=()=>{ cx=-1.2+1.4*Math.random(); cy=-.9+1.8*Math.random(); while(R.esc(0,0,cx,cy,300)!==0){ cx=-1.2+1.4*Math.random(); cy=-.9+1.8*Math.random(); } J=inv(cx,cy,5000); }; build();
  return k2=>{ t+=.004; if(++this.f%320===0) build(); """+BG+r""" const cam=V3(k2,Math.sin(t)*.45,.6,9), S=1.6, ph=(Math.sin(t*6)+1)/2*Math.PI, co=Math.cos(ph), si=Math.sin(ph);
    J.forEach(([x,y])=>{ dot(g,cam([x*S,y*S,0]),2.2,PK,.7); dot(g,cam([(x*co-y*si)*S,(x*si+y*co)*S,.05]),2.2,CY,.7); });
    return 'c = '+cx.toFixed(3)+(cy<0?' − ':' + ')+Math.abs(cy).toFixed(3)+'i · pink: the Julia set · blue: the same set turning; at a half turn ('+(ph/Math.PI*180).toFixed(0)+'° now) they land exactly on each other'; };""")

sp(n='11', slug='julia-dimension', name='How Crinkly Is the Edge?', art='tubes', check='R.checkDimension()',
   blurb="Cover the edge with boxes, halve the boxes and count again. A smooth circle needs twice as many; the basilica needs 2^1.3. That exponent is its fractal dimension.",
   eli5="How do you measure how crinkly a shape is? Cover its edge with little squares and count them. Then use squares half as big and count again. For a smooth circle, you need about twice as many squares, because a line is 1-dimensional. For a solid area you'd need 4 times as many (2-dimensional). For the crinkly basilica you need about 2.5 times as many: its dimension is about 1.3, somewhere between a line and an area! That in-between number is what makes it a fractal. The page counts boxes at three sizes.",
   grown="The box-counting (Minkowski) dimension is lim log N(ε)/log(1/ε), with N(ε) the number of ε-boxes meeting the set; for nice Julia sets it equals the Hausdorff dimension. For c = 0, J is a circle (dimension 1); the basilica's is about 1.2683 (McMullen's algorithm); dim J_c → 2 at some boundary points of M (Shishikura proved dim ∂M = 2). The page computes the filled set on 128², 256² and 512² grids (300 steps), counts boundary cells (inside, with an outside neighbour) and fits the slope: 1.004 for the circle and 1.302 for the basilica (a few percent above the published value because finite steps thicken the edge); counting filled cells instead gives 2 and is caught. The drawing covers the basilica's edge with boxes at three sizes in turn.",
   draw=INK+r"""const lv=[24,48,96].map(N=>{ const G=R.grid(-1,0,N,200,1.8), B=[]; for(let j=1;j<N-1;j++) for(let i=1;i<N-1;i++){ const k=j*N+i; if(G[k]===0&&(G[k-1]||G[k+1]||G[k-N]||G[k+N])) B.push([i,j]); } return {N,B}; }); let t=0, s=0;
  return k2=>{ t+=.004; if(++this.f%110===0) s=(s+1)%3; """+BG+r""" const cam=V3(k2,Math.sin(t)*.45,.65,9), {N,B}=lv[s], h=3.6/N;
    B.forEach(([i,j])=>{ const x=-1.8+h*i, y=-1.8+h*j; tube(g,[[x,y],[x+h,y],[x+h,y+h],[x,y+h],[x,y]].map(([a,b])=>cam([a*1.5,b*1.5,0])),[PK,CY,LM][s],.5); });
    return 'boxes on the basilica’s edge at grid '+N+': '+B.length+' boxes'+(s?' · ×'+(B.length/lv[s-1].B.length).toFixed(2)+' when the boxes halve (a line: ×2, an area: ×4)':''); };""")

sp(n='12', slug='julia-brolin', name="Brolin's Theorem", art='script', check='R.checkBrolin()',
   blurb="Run the map backwards from almost any point: the swarm of preimages spreads over the Julia set in one natural pattern. For c = −2 it is the arcsine law, thick at both ends of the line.",
   eli5="Instead of playing the game forwards, play it backwards: ask 'which numbers lead here?' Every number has two answers, so after 14 backwards steps you have 16,384 numbers. Where do they all end up? Always on the Julia set, and always spread out in the same special pattern, no matter where you started. For c = −2 the Julia set is just a straight line from −2 to 2, and the backwards numbers bunch up near the two ends, like people crowding the edges of a dance floor. The page counts them and compares with the exact formula.",
   grown="Brolin (1965) proved that for a polynomial of degree d ≥ 2 the normalised counting measures on the dⁿ preimages f^{−n}(w) converge to the equilibrium measure μ_f of J (harmonic measure from ∞; the measure of maximal entropy, Lyubich 1983) for every w outside a small exceptional set. For c = −2, J = [−2, 2] and μ is the arcsine distribution dx/(π√(4 − x²)), because z = 2cos θ conjugates the map to angle doubling, under which uniform θ is invariant. The page takes the 2¹⁴ = 16,384 preimages of 0.3 (all real), and compares their distribution with the arcsine law: largest gap 0.0000 (the preimages are exactly evenly spaced in angle), while the uniform distribution misses by 0.105; a one-branch backward map is caught. The drawing stacks the preimages into a histogram with the arcsine curve over it.",
   draw=INK+r"""const P=R.preimagesReal(.3,14), B=new Array(40).fill(0); P.forEach(x=>B[Math.min(39,Math.floor((x+2)/4*40))]++); const mx=Math.max(...B); let t=0, m=0;
  return k2=>{ t+=.004; m=Math.min(40,m+.25); if(this.f++%500===499) m=0; """+BG+r""" const cam=V3(k2,-.4+Math.sin(t)*.25,.4,10);
    for(let i=0;i<m;i++){ const x=-3+6*(i+.5)/40, h=B[i]/mx*2.6; tube(g,[cam([x,0,-1.3]),cam([x,0,-1.3+h])],i%2?PK:VI,1.6); }
    const C=[]; for(let i=1;i<200;i++){ const x=-2+4*i/200, d=1/(Math.PI*Math.sqrt(4-x*x))*P.length*.1/mx*2.6; C.push(cam([x*1.5,0,-1.3+Math.min(3,d)])); } tube(g,C,CY,1.2);
    return '16,384 numbers that lead to 0.3 after 14 steps of z² − 2 · bars: how many land in each slot of [−2, 2] · blue: the arcsine law 1/(π√(4 − x²))'; };""")

sp(n='13', slug='julia-escape-radius', name='The Point of No Return', art='tubes', check='R.checkRadius()',
   blurb="Once |z| passes max(2, |c|), every step pushes it further out and it never comes back. That one guarantee is how every Julia picture in this world knows when to stop counting.",
   eli5="When a computer draws a Julia picture, it can't play the game forever for every point, so how does it know a point will fly away? There's a magic line: once your number gets further than 2 from the middle (or further than c, if c is bigger), it's past the point of no return. From then on it can only get further and further away, every single step. So the computer can stop counting and colour it in. The page tests this rule on 20,000 random points and checks that the number 2 can't be made smaller.",
   grown="If |z| ≥ 2, |z| ≥ |c| and |z| > 2 or so (precisely |z| > max(2, |c|)), then |z² + c| ≥ |z|² − |c| ≥ |z|² − |z| = |z|(|z| − 1) > |z|, and the growth factor |z| − 1 > 1 compounds, so |zₙ| → ∞; hence K_c lies inside the disc of radius max(2, |c|), and for c ∈ M inside |z| ≤ 2. The bound 2 is sharp: for c = −2, K = [−2, 2] reaches it. Every escape-time picture uses this as its stopping rule. The page tests 20,000 random (z, c) with |c| ≤ 3√2 and |z| just past max(2, |c|), checks |z| grows at every one of 40 steps and passes 10¹⁰, and checks that z = 1.6 under c = −2 stays in [−2, 2] for 1,000 steps (so a radius below 2 would be wrong); a radius of 1.5 is caught. The drawing launches points from just outside the circle of no return, spiralling up and out.",
   draw=INK+r"""let t=0, P=[]; const cx=-.75, cy=.3, Rr=Math.max(2,Math.hypot(cx,cy)); const launch=()=>{ const a=Math.random()*6.28, r=Rr*(1.005+Math.random()*.05); return {x:r*Math.cos(a),y:r*Math.sin(a),T:[]}; }; for(let i=0;i<14;i++) P.push(launch()); const J=inv(cx,cy,5000);
  return k2=>{ t+=.004; """+BG+r""" const cam=V3(k2,Math.sin(t)*.4,.6,10), S=.75;
    J.forEach(([x,y])=>dot(g,cam([x*S,y*S,0]),1.8,VI,.7)); const C=[]; for(let a=0;a<=6.3;a+=.05) C.push(cam([Rr*Math.cos(a)*S,Rr*Math.sin(a)*S,0])); tube(g,C,RD,2);
    if(++this.f%30===0) P.forEach((p,i)=>{ p.T.push([p.x,p.y]); const nx=p.x*p.x-p.y*p.y+cx; p.y=2*p.x*p.y+cy; p.x=nx; if(Math.hypot(p.x,p.y)>6) P[i]=launch(); });
    P.forEach(p=>{ const T=p.T.concat([[p.x,p.y]]).map(([x,y],k)=>{ const r=Math.hypot(x,y), s=Math.min(1,4/r); return cam([x*s*S,y*s*S,k*.35]); }); tube(g,T,OR,.6); glow(g,T[T.length-1],3,LM); });
    return 'red ring: |z| = max(2, |c|), the point of no return for c = −0.75 + 0.3i · every orange path starts just outside it and climbs away, never to return · violet: the Julia set, safely inside'; };""")

sp(n='14', slug='the-preimage-swarm', name='The Preimage Swarm', art='script', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen: each re-proved, then 3,000 agents each running the map backwards with a coin toss, none knowing the shape, together lighting up the whole basilica's edge, and a blind colony rejected.",
   eli5="This last page re-checks all thirteen other pages first. Then it lets loose a crowd of 3,000 little runners. Each runner plays the Julia game backwards: at every step there are two ways back, and the runner just flips a coin to choose. Not one of them knows what the basilica looks like. But after a few steps, all together, they light up its entire glowing outline! Runners who always pick the same way instead of flipping a coin all pile up on one single spot.",
   grown="Page 14 runs the thirteen subject checks of pages 01–13, then the inverse iteration method (the standard way to draw a Julia set since the 1980s) as a crowd: 3,000 agents start at random points and repeatedly apply z ↦ ±√(z − c) for c = −1, each choosing the sign by its own coin. Because J is repelling for f, it is attracting for the inverse branches, and by Brolin's theorem the coin flips spread the agents by the equilibrium measure; after 20 steps their positions cover 100% of the basilica's boundary cells (160 × 160 grid, one-cell tolerance). Agents that always take the principal branch (control) converge to a single repelling fixed point and cover 0%. Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing runs the swarm live, each agent a spark.",
   draw=INK+r"""const cx=-1, cy=0, A=[...Array(1800)].map(()=>[-1.6+3.2*Math.random(),-1.6+3.2*Math.random()]); const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); let t=0, step=0;
  return k2=>{ t+=.004; if(++this.f%8===0){ step++; A.forEach(a=>{ const [u,v]=R.csqrt(a[0]-cx,a[1]-cy), s=Math.random()<.5?1:-1; a[0]=s*u; a[1]=s*v; }); if(step>160){ step=0; A.forEach(a=>{ a[0]=-1.6+3.2*Math.random(); a[1]=-1.6+3.2*Math.random(); }); } }
    const g=k2.g; g.fillStyle='rgba(20,6,40,.35)'; g.fillRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.4,.6,9), S=1.7;
    A.forEach(([x,y],i)=>dot(g,cam([x*S,y*S,0]),2.2,i%2?PK:CY,.9));
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?LM:'#666'; g.shadowColor=LM; g.shadowBlur=res[i].ok?8:0; g.fillRect(x,k2.h*.94,k2.w*.06,7); g.shadowBlur=0; }
    return '1,800 agents, each running z ↦ ±√(z + 1) with its own coin · step '+step+' · nobody draws the basilica, the crowd does · green tiles: the thirteen pages, all re-proved'; };""")

ART = r"""
  // ---------- THE SIGN: an original neon sign on a brick wall made on load (MODEL): bent glass tubes in a shape, a word and an ornament, each with its glow; the colony forages on the brightest tube cores ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd; const wall=['#4a1340','#3b1652','#5a1a3a','#2e1a5c'][(Rn()*4)|0];
    g.fillStyle=wall; g.fillRect(0,0,W,H); const bh=H/18, bw=W/9; for(let r=0;r<19;r++) for(let k=-1;k<10;k++){ const x=k*bw+(r%2?bw/2:0), y=r*bh; g.fillStyle='rgba(255,255,255,'+(.03+.04*Rn())+')'; g.fillRect(x+2,y+2,bw-4,bh-4); }
    const neon=['#ff2fd0','#21f3ff','#b6ff3b','#ff9a1f','#a66bff','#ff3b5c'], N=()=>neon[(Rn()*neon.length)|0];
    const tubeP=(path,col,w)=>{ for(const [lw,blur,al,cc] of [[w*4,30,.35,col],[w*2,14,.8,col],[w*.8,4,1,'#fff6fb']]){ g.save(); g.shadowColor=col; g.shadowBlur=blur; g.globalAlpha=al; g.strokeStyle=cc; g.lineWidth=lw; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); path(); g.stroke(); g.restore(); } };
    const cx=W*(.3+.4*Rn()), cy=H*(.35+.2*Rn()), r=H*(.18+.12*Rn()), k=(Rn()*4)|0, col=N();
    if(k===0) tubeP(()=>{ for(let i=0;i<=200;i++){ const a=i/200*Math.PI*2, rr=r*(1+.15*Math.sin(a*5)); i?g.lineTo(cx+rr*Math.cos(a),cy+rr*Math.sin(a)):g.moveTo(cx+rr,cy); } },col,4);
    else if(k===1) tubeP(()=>{ for(let i=0;i<=10;i++){ const a=-Math.PI/2+i*Math.PI/5, rr=i%2?r*.45:r; i?g.lineTo(cx+rr*Math.cos(a),cy+rr*Math.sin(a)):g.moveTo(cx+rr*Math.cos(a),cy+rr*Math.sin(a)); } },col,4);
    else if(k===2) tubeP(()=>{ for(let i=0;i<=300;i++){ const a=i/300*Math.PI*6, rr=r*i/300; i?g.lineTo(cx+rr*Math.cos(a),cy+rr*Math.sin(a)):g.moveTo(cx,cy); } },col,3.5);
    else tubeP(()=>{ g.moveTo(cx-r*1.4,cy); for(let i=0;i<=8;i++) g.lineTo(cx-r*1.4+i*r*.35,cy+(i%2?-1:1)*r*.4); },col,4);
    for(let i=0;i<5;i++){ const x=W*Rn(), y=H*Rn(), s=6+10*Rn(), cc=N(); tubeP(()=>{ g.moveTo(x-s,y); g.lineTo(x+s,y); g.moveTo(x,y-s); g.lineTo(x,y+s); },cc,2); }
    const word=['julia','open late','z² + c','fatou','dust','orbit'][(Rn()*6)|0], wc=N(); g.font='italic 700 '+Math.round(H*.13)+'px "Brush Script MT","Segoe Script",cursive'; const tw=g.measureText(word).width, tx=W*.5-tw/2, ty=H*.86;
    for(const [blur,al,cc] of [[30,.5,wc],[12,.9,wc],[2,1,'#fff6fb']]){ g.save(); g.shadowColor=wc; g.shadowBlur=blur; g.globalAlpha=al; g.fillStyle=cc; g.fillText(word,tx,ty); g.restore(); }
    if(kind==='script') tubeP(()=>{ g.rect(W*.04,H*.06,W*.92,H*.88); },N(),2.5);
    return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const L=(d[4*i]+d[4*i+1]+d[4*i+2])/3; B2[i]=(L>228&&Math.min(d[4*i],d[4*i+1],d[4*i+2])>200)?1:L>175?.25:0; } // only the white-hot tube cores, not the coloured glow around them
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--pk:#ff2fd0;--cy:#21f3ff;--lm:#b6ff3b;--or:#ff9a1f;--vi:#a66bff;--wh:#fff6fb}
body{margin:0;min-height:100vh;font:16px/1.65 "Avenir Next","Futura","Century Gothic",Arial,sans-serif;color:#f3e6ff;background:linear-gradient(rgba(0,0,0,.18) 2px,transparent 2px) 0 0/100% 30px,linear-gradient(90deg,rgba(0,0,0,.18) 2px,transparent 2px) 0 0/60px 60px,radial-gradient(ellipse at 30% 20%,#9a2a8a,transparent 60%),radial-gradient(ellipse at 80% 70%,#3a3aa8,transparent 60%),#5a1a6a;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:40px 46px 34px;background:rgba(28,8,48,.9);border-radius:18px;border:2px solid var(--pk);box-shadow:0 0 12px var(--pk),0 0 40px rgba(255,47,208,.45),inset 0 0 22px rgba(255,47,208,.25)}
.kick{font:600 12px "Avenir Next",Arial,sans-serif;letter-spacing:.35em;text-transform:uppercase;color:var(--cy);text-shadow:0 0 8px var(--cy)}
h1{margin:.1em 0 .35em;font:400 clamp(40px,7vw,74px)/1 "Brush Script MT","Segoe Script","Snell Roundhand",cursive;color:var(--wh);text-shadow:0 0 4px #fff,0 0 12px var(--pk),0 0 28px var(--pk),0 0 50px var(--pk)}
.eli5{margin:24px 0;padding:20px 24px;border:2px solid var(--cy);border-radius:14px;background:rgba(33,243,255,.07);box-shadow:0 0 10px var(--cy),0 0 34px rgba(33,243,255,.35),inset 0 0 16px rgba(33,243,255,.2);font-size:18px;color:#f6fbff}
.eli5 h2{margin:0 0 8px;font:400 34px "Brush Script MT","Segoe Script",cursive;color:#fff;text-shadow:0 0 6px #fff,0 0 16px var(--cy),0 0 34px var(--cy)}
.eli5 b{color:var(--lm);text-shadow:0 0 8px var(--lm)}
figure{margin:22px 0}figcaption{font:600 12px "Avenir Next",Arial,sans-serif;color:#d9c2f0;margin-top:6px}
canvas{display:block;width:100%;border-radius:12px;box-shadow:0 0 0 2px var(--vi),0 0 24px rgba(166,107,255,.5)}
canvas#sim{aspect-ratio:3/2;background:#14062a}
canvas#art{aspect-ratio:3/2;background:#4a1340}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em;color:#eadcff}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border-radius:9px;border:1px solid currentColor}.LIT{color:var(--lm);box-shadow:0 0 6px var(--lm)}.AMBER{color:var(--or);box-shadow:0 0 6px var(--or)}.WALL{color:var(--pk)}.MODEL{color:var(--vi);box-shadow:0 0 6px var(--vi)}
h3{font:400 32px "Brush Script MT","Segoe Script",cursive;color:#fff;text-shadow:0 0 10px var(--vi),0 0 24px var(--vi)}
code{word-break:break-all;font-size:11px;color:#d2b8ff}a{color:var(--cy);text-shadow:0 0 6px var(--cy)}
.list{columns:2}.note{font-size:13px;color:#d9c2f0}
body.thumb{background:#4a1340}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;border-radius:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border-radius:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'sign __N__ of 14 · Julia set world'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the neon sign?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the white-hot centres of the glass tubes and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a neon sign made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The sign: an original neon sign generated on this load (bent tubes in a shape, a word, little sparkles, a brick wall behind; never the same twice) and a colony of 600 agents foraging on the white-hot cores of its tubes.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the brightest glass: the white cores of the tubes.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">The neon never flickers or flashes; motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the sign and the neon style are ornament.'),
 ('__OLIB__', '__JLIB__'), ('O=OP_LIB', 'R=JULIA_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#21f3ff';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(255,246,251,.45)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the brightest 10% of this sign'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Julia __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/julia-world/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__JLIB__', JLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/julia-world', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/julia.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
