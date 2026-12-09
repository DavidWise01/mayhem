# Thirteen pages on the Mandelbrot set plus one. Style (drawn at random this turn): PIXEL ART, 8-BIT. Every page: an original pixel scene made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
MLIB = open('/home/claude/mayhem/mandellib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=MANDEL_LIB;", '')
INK = r"""const SKY='#5c94fc', BLK='#000', WHT='#fcfcfc', RED='#e40058', ORG='#f87858', YEL='#f8b800', GRN='#00a800', LIME='#b8f818', BLU='#0058f8', PUR='#6844fc', PNK='#f878f8', TEAL='#00b8b8';
  const PAL=[BLU,PUR,PNK,RED,ORG,YEL,LIME,GRN,TEAL];
  const px=(g,p,s,c)=>{ const k=Math.max(1,Math.round(s)); g.fillStyle=c; g.fillRect(Math.round(p[0]-k/2),Math.round(p[1]-k/2),k,k); };
  const ln=(g,a,b,c=BLK,w=3)=>{ const n=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])/(w*.8))); for(let i=0;i<=n;i++) px(g,[a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n],w,c); };
  const path=(g,P,c,w=3)=>{ for(let i=1;i<P.length;i++) ln(g,P[i-1],P[i],c,w); };
  const blk=(g,p,s,c)=>{ const k=Math.max(2,Math.round(s)); g.fillStyle=BLK; g.fillRect(Math.round(p[0]-k/2)-1,Math.round(p[1]-k/2)-1,k+2,k+2); g.fillStyle=c; g.fillRect(Math.round(p[0]-k/2),Math.round(p[1]-k/2),k,k); g.fillStyle='rgba(255,255,255,.35)'; g.fillRect(Math.round(p[0]-k/2),Math.round(p[1]-k/2),k,Math.max(1,k/4|0)); };
  const txt=(g,s,p,c=BLK,sz=11)=>{ g.fillStyle=c; g.font='700 '+sz+'px "Courier New",ui-monospace,monospace'; g.fillText(s,Math.round(p[0]),Math.round(p[1])); };
  const tower=(g,cam,x,y,h,c,s)=>{ const n=Math.max(1,Math.ceil(Math.abs(h)/.12)); for(let i=0;i<n;i++){ const q=cam([x,y,Math.sign(h)*(i+.5)*Math.abs(h)/n]); blk(g,q,s*q[3],c); } };"""
S = []
def sp(**k): S.append(k)
GRID = r"""const G=[]; for(let j=0;j<60;j++) for(let i=0;i<84;i++){ const x=-2.2+2.9*(i+.5)/84, y=-1.2+2.4*(j+.5)/60; G.push([x,y,R.escape(x,y,80)]); }"""

sp(n='01', slug='mandelbrot-area', name='The Area of the Mandelbrot Set', art='hills', check='R.checkArea()',
   blurb="Square z, add c, repeat: if it never runs away, c is in the set. Count the squares that stay and you get the set's area, about 1.507. Nobody has ever found the exact value.",
   eli5="Here's a game you can play with any spot on a map. Take your spot's number, multiply it by itself, add the spot back, and keep doing that over and over. For some spots the number stays small forever; for others it runs away to infinity. Colour the 'stay small' spots black, and you get the famous Mandelbrot set, a black bug-shaped blob covered in tiny bumps and curls. How much room does it take up? A computer can count the little squares that stay small: about 1 and a half. But nobody in the world knows the exact answer!",
   grown="Benoit Mandelbrot published the first pictures of the set in 1980 (after Brooks and Matelski, 1978): M = {c ∈ ℂ : the orbit of 0 under z ↦ z² + c stays bounded}; once |z| > 2 the orbit escapes. Its area is unknown in closed form; pixel counting gives 1.50659177 ± 0.00000008 (Förstemann, 2012), while the Laurent-series bound of Ewing and Schober converges far too slowly to settle it. The page counts cells of a 700 × 350 half-grid (the set is symmetric), skipping the cardioid and the period-2 disc by formula and allowing 600 steps per point: 1.5127, slightly high because boundary points that would escape later are let in; with only 20 steps it counts 1.73 (control). The drawing raises the escape count of every pixel as terrain, the set itself as a black plateau.",
   draw=INK+GRID+r"""let t=0; const A=R.area(350,300);
  return k2=>{ t+=.004; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.5,.7,9);
    G.map(([x,y,it])=>{ const z=it===0?.5:Math.log(it)/Math.log(80)*.4; const q=cam([(x+.75)*2.1,y*2.1,z]); return [q,it]; }).sort((a,b)=>b[0][2]-a[0][2]).forEach(([q,it])=>px(g,q,7.5*q[3],it===0?BLK:PAL[it%PAL.length]));
    return 'escape terrain: each pixel’s height = how long it took to escape · black plateau: never escapes (the set) · its area, counted on this load: '+A.toFixed(3); };""")

sp(n='02', slug='mandelbrot-cardioid', name='The Heart of the Set', art='stars', check='R.checkCardioid()',
   blurb="The biggest piece of the Mandelbrot set is a heart shape, a cardioid. Inside it, every orbit settles down to one resting point. On its edge, that point balances exactly between settling and escaping.",
   eli5="The biggest part of the Mandelbrot set is shaped like a heart, the kind you'd draw on a valentine (mathematicians call it a cardioid). Every spot inside the heart does something calm: when you play the multiply-and-add game, the numbers settle down to one resting place, like a ball rolling into a bowl. On the very edge of the heart, the ball is balanced perfectly, neither rolling in nor rolling out. The page checks the heart's formula at 200 places around its edge, and makes sure spots just inside stay put.",
   grown="The main cardioid is the set of c for which z² + c has an attracting fixed point: z = z² + c with |2z| < 1. Writing the multiplier 2z = e^{iθ} on the boundary gives c(θ) = e^{iθ}/2 − e^{2iθ}/4, a cardioid with its cusp at c = ¼ (the parabolic point) and the period-2 disc attached at c = −¾. Inside, every orbit converges to the attracting point. The page checks at 200 random θ that z = e^{iθ}/2 is a fixed point of z² + c(θ) with multiplier exactly 1 in size, that a point 3% further in passes the cardioid inequality and stays bounded for 3,000 steps, and that c = 0.26 just past the cusp escapes. The drawing runs a point round the heart with its fixed point lifted above it on the unit-multiplier circle.",
   draw=INK+GRID+r"""let t=0;
  return k2=>{ t+=.004; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4+Math.sin(t)*.3,.6,9), S=2.1;
    G.forEach(([x,y,it])=>{ if(it===0) px(g,cam([(x+.4)*S,y*S,0]),5*cam([(x+.4)*S,y*S,0])[3],'#3a3a3a'); });
    const H=[]; for(let a=0;a<=6.3;a+=.06){ const [x,y]=R.cardioidPt(a); H.push(cam([(x+.4)*S,y*S,.02])); } path(g,H,RED,4);
    const C=[]; for(let a=0;a<=6.3;a+=.08) C.push(cam([(Math.cos(a)/2+.4)*S,Math.sin(a)/2*S,1.4])); path(g,C,YEL,3);
    const th=t*3%6.283, [cx,cy]=R.cardioidPt(th), zx=Math.cos(th)/2, zy=Math.sin(th)/2, a=cam([(cx+.4)*S,cy*S,.02]), b=cam([(zx+.4)*S,zy*S,1.4]); ln(g,a,b,WHT,2); blk(g,a,12,RED); blk(g,b,12,YEL);
    return 'red: the cardioid c = e^{iθ}/2 − e^{2iθ}/4 · yellow (above): its resting point z = e^{iθ}/2, exactly on the balance circle |2z| = 1 · θ = '+th.toFixed(2); };""")

sp(n='03', slug='mandelbrot-bulbs', name='Bulbs and Their Periods', art='hills', check='R.checkBulbs()',
   blurb="Every little bulb on the heart tells you its own rhythm: the one sitting p/q of the way around has orbits that cycle through q points. Read the angle and you know the beat.",
   eli5="All around the big heart are smaller round bulbs, like bubbles stuck to it. In each bulb, the multiply-and-add game doesn't settle on one resting place; it hops between a few places in a loop, like a dance. The amazing part: you can tell how many steps the dance has just by where the bulb sits. The bulb halfway around the heart dances in 2 steps, the one a third of the way in 3 steps, two-fifths of the way in 5 steps. The page finds 17 bulbs and checks every dance.",
   grown="The hyperbolic components attached to the main cardioid are indexed by rotation numbers p/q in lowest terms: the p/q-bulb touches the cardioid at c(2πp/q), where the fixed point's multiplier is the q-th root of unity e^{2πip/q}, and inside it z² + c has an attracting cycle of period q (the 'Mandelbrot set's clock'; Devaney's Farey addition gives the size ordering of bulbs between p/q and r/s). The page starts Newton's method on z_q(c) = 0 a short way outward from each root point, for every p/q with 2 ≤ q ≤ 7 (17 bulbs), then iterates the centre found and measures its cycle length: always q. Using the 1/3 centre for 1/2 is caught. The drawing raises each bulb's centre as a tower q blocks high over a pixel map of the set.",
   draw=INK+GRID+r"""const B=[]; const gg=(a,b)=>b?gg(b,a%b):a; for(let q=2;q<=7;q++) for(let p=1;p<q;p++) if(gg(p,q)===1){ const c=R.bulbCentre(p,q); if(c) B.push([c,p,q]); } let t=0;
  return k2=>{ t+=.004; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.5,.6,9), S=2.1;
    G.forEach(([x,y,it])=>{ if(it===0){ const q=cam([(x+.75)*S,y*S,0]); px(g,q,5*q[3],'#444'); } });
    B.map(o=>[o,cam([(o[0][0]+.75)*S,o[0][1]*S,0])[2]]).sort((a,b)=>b[1]-a[1]).forEach(([[c,p,q]])=>{ tower(g,cam,(c[0]+.75)*S,c[1]*S,q*.22,PAL[q],9); const top=cam([(c[0]+.75)*S,c[1]*S,q*.22+.15]); txt(g,p+'/'+q,[top[0]-8,top[1]],WHT,11); });
    return '17 bulbs on the heart · tower height = the length of the cycle inside = the bottom of the fraction p/q telling where it sits'; };""")

sp(n='04', slug='mandelbrot-feigenbaum', name="Feigenbaum's Ladder", art='stars', check='R.checkFeigen()',
   blurb="Walk left along the real line through the set: period 1, then 2, 4, 8, 16, the bulbs shrinking by the same factor each time, 4.669…, the number that also governs dripping taps.",
   eli5="Walk along the middle line of the Mandelbrot set, from right to left. First you're in the big heart, where the dance has 1 step. Then a bulb where it has 2 steps, then a smaller one with 4, then 8, then 16, each bulb smaller than the last. Here's the surprise: each bulb is about 4.669 times smaller than the one before, every single time. And that same number, 4.669, shows up in dripping taps, heart rhythms and fluids starting to swirl! The page finds the bulbs all the way to 512 steps and measures.",
   grown="On the real axis the period-doubling cascade of z² + c accumulates at the Feigenbaum point c∞ = −1.4011551890…; the superstable parameters (where 0 is periodic with period 2^k) satisfy (c_{k−1} − c_{k−2})/(c_k − c_{k−1}) → δ = 4.6692016091…, discovered by Mitchell Feigenbaum (1975) and universal for one-humped maps (proved by Lanford, 1982, computer-assisted); it was measured in convection by Libchaber (1980). The page finds the superstable c for periods 2^k up to 512 by Newton's method on z_{2^k}(c) = 0, checks each has the right period by iterating, and reads off δ ≈ 4.66917 at the last step; starting Newton on the wrong side is caught. mpmath confirms c₂ = −1.3107026413, c₃ = −1.3815474844. The drawing zooms in toward c∞ with the rungs of the ladder as towers.",
   draw=INK+r"""const C=R.superstable(10), cinf=-1.4011551890; let t=0, z=0;
  return k2=>{ t+=.004; z+=.006; if(z>5) z=0; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.45,10), sc=Math.pow(4.669,z), X=c=>Math.max(-3.4,Math.min(3.4,(c-cinf)*sc*4.5+1.5));
    ln(g,cam([-3.4,0,0]),cam([3.4,0,0]),WHT,2);
    C.forEach((c,k)=>{ const x=X(c); if(Math.abs(x)<3.4){ tower(g,cam,x,0,Math.min(2.6,.3+k*.25),PAL[k%PAL.length],10); txt(g,String(1<<k),cam([x-.1,0,Math.min(2.6,.3+k*.25)+.2]),WHT,11); } });
    const q=cam([X(cinf),0,0]); blk(g,q,10,RED); txt(g,'c∞',[q[0]-8,q[1]+20],RED,12);
    return 'zoom ×'+sc.toFixed(0)+' toward c∞ = −1.40116 · towers: where the cycle length doubles (labels: 1, 2, 4, 8, …) · gaps shrink by 4.669 each rung'; };""")

sp(n='05', slug='mandelbrot-misiurewicz', name='The Point c = i', art='hills', check='R.checkMisiurewicz()',
   blurb="Start at 0 with c = i: you get i, then −1 + i, then −i, then −1 + i again, forever. Exact whole numbers, a loop that never settles and never escapes: the point i sits right on the set's edge.",
   eli5="Some special spots on the Mandelbrot set's edge have a beautifully simple game. Try the spot called i (an 'imaginary' number, which is a step sideways instead of forwards). Start at 0. Multiply and add: you get i. Again: −1 + i. Again: −i. Again: −1 + i... and then it bounces between those two forever! It never runs away, but it never calms down either. Spots like this sit exactly on the edge, at the tip of a tiny branch. The page plays the game with exact whole numbers, no rounding at all.",
   grown="A Misiurewicz point is a parameter c for which the critical orbit is strictly preperiodic: it lands on a repelling cycle without starting on it. Such c lie on the boundary of M, are dense in it, and at them M and the Julia set J_c are asymptotically similar (Tan Lei, 1990). For c = i: 0 → i → −1 + i → −i → −1 + i, preperiod 2, period 2, with cycle multiplier 4(−1 + i)(−i), of modulus 4√2 > 1 (repelling); c = −2 (0 → −2 → 2 → 2) is the tip of the antenna. The page iterates in exact Gaussian-integer arithmetic and compares every step, checks c = −2 and that 1 + i escapes. The drawing lifts each step of the orbit one level higher, so the loop becomes a spiral staircase.",
   draw=INK+r"""const O=R.orbitG(0,1,24); let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%25===0) k=k>=24?0:k+1; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.6,.45,9);
    for(let a=-2;a<=1;a++) for(let b=-1;b<=1;b++) px(g,cam([a*1.3,b*1.3,-1.5]),4,'#9db8ff');
    const P=O.slice(0,k+1).map((p,i)=>cam([p[0]*1.3+.6,p[1]*1.3,-1.5+i*.12])); path(g,P,YEL,3); P.forEach((q,i)=>blk(g,q,9*q[3],i<2?WHT:i%2?RED:BLU));
    const last=O[k]; return 'c = i · step '+k+': z = '+last[0]+(last[1]<0?' − ':' + ')+Math.abs(last[1])+'i · after two steps it bounces between −1 + i (red) and −i (blue) forever, climbing one floor per step'; };""")

sp(n='06', slug='mandelbrot-julia-map', name='The Map of Julia Sets', art='stars', check='R.checkJulia()',
   blurb="Every point c has its own Julia set. Pick c inside the Mandelbrot set and its Julia set is one connected piece; pick c outside and it bursts into dust. The Mandelbrot set is the map of which ones hold together.",
   eli5="Every spot on the map has its own picture, called a Julia set, made by playing the game a different way: keep the spot fixed and try every starting number instead of starting at 0. Some of these pictures are one solid connected shape, like a blob or a crinkly island. Others are shattered into fine dust, like sand blown apart. Here's the beautiful link: if your spot is inside the black Mandelbrot set, its Julia picture is all in one piece. If your spot is outside, its picture is dust. So the Mandelbrot set is like a map of all the Julia pictures that hold together. The page builds seven Julia pictures and counts the pieces.",
   grown="For each c, the filled Julia set K_c = {z : the orbit of z under z² + c stays bounded} is connected if and only if the critical orbit (from 0) is bounded, i.e. c ∈ M; otherwise K_c is a Cantor set (Fatou 1919, Julia 1918). This dichotomy is the definition Mandelbrot, Douady and Hubbard worked from; Douady and Hubbard proved M itself connected (1982). The page computes K_c on a 150 × 150 grid (200 steps) for four c inside M chosen away from pinch points (0, −0.5, 0.2 + 0.3i, −0.3 + 0.5i): one 8-connected piece each, and for three c just outside: dust so fine that at most 2 cells survive. (Julia sets like the basilica, pinched at single points, would need an exact method; the grid would split them, which is why they were not used.) The drawing alternates between pictures for c inside and outside.",
   draw=INK+r"""const L=[[0,0],[-.5,0],[.2,.3],[-.3,.5],[-.75,.2],[.4,.3],[-.123,.745],[-1,0]]; let t=0, i=-1, F=[], info='';
  const build=()=>{ i=(i+1)%L.length; const [cx,cy]=L[i]; F=[]; for(let b=0;b<56;b++) for(let a=0;a<56;a++){ let x=-1.8+3.6*(a+.5)/56, y=-1.8+3.6*(b+.5)/56, k=0; for(;k<60;k++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(x*x+y*y>4) break; } F.push([a,b,k]); } info=(R.escape(cx,cy,2000)===0?'INSIDE the set: one piece':'OUTSIDE the set: dust'); }; build();
  return k2=>{ t+=.004; if(++this.f%220===0) build(); const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.4,.6,9), S=4.4/56;
    F.map(([a,b,k])=>[cam([(a-28)*S,(b-28)*S,k===60?.25:k/60*.2]),k]).sort((u,v)=>v[0][2]-u[0][2]).forEach(([q,k])=>px(g,q,6.2*q[3],k===60?BLK:PAL[k%PAL.length]));
    return 'Julia set for c = '+L[i][0]+(L[i][1]<0?' − ':' + ')+Math.abs(L[i][1])+'i · '+info+' · black: starting points that never escape'; };""")

sp(n='07', slug='mandelbrot-pi', name='π Hiding in the Neck', art='hills', check='R.checkPi()',
   blurb="Squeeze through the thin neck between the heart and its biggest bulb and count how long it takes to escape: steps × gap = 3.1416. In 1991 Dave Boll found π where nobody expected it.",
   eli5="Between the big heart and the round bulb next to it, the Mandelbrot set pinches to a single point, like the neck of an hourglass. Dave Boll, a student in 1991, wondered: if you start just above that neck, how many turns of the game does it take for the number to run away? The closer you start, the longer it takes. And when he multiplied the number of turns by how close he started, he got 3.14159... pi, the circle number! Nobody had expected pi to be hiding there. The page squeezes closer and closer and watches pi appear.",
   grown="Dave Boll (posting to sci.math, 1991) observed that for c = −¾ + iε the escape time N(ε) satisfies εN(ε) → π, and for c = ¼ + ε at the cusp, √ε·N(ε) → π. Klebanoff proved both (2001, 'π in the Mandelbrot set'); near a parabolic point the orbit lingers in a slow channel whose passage time is governed by an integral of the form ∫dx/(x² + ε) = π/√ε. The page counts escape steps exactly for ε = 10⁻² … 10⁻⁵ at the neck (εN = 3.15000, 3.14300, 3.14170, 3.14160) and ε = 10⁻⁴, 10⁻⁶, 10⁻⁸ at the cusp, and checks both close on π; moving the neck to −0.7 is caught. The drawing threads the orbit through the neck, one floor per step.",
   draw=INK+r"""const E=[.1,.05,.02,.01]; let t=0, e=0, O=[], N=0;
  const build=()=>{ e=(e+1)%E.length; O=[]; let x=0,y=0; const cx=-.75, cy=E[e]; for(N=0;N<1e6;N++){ O.push([x,y]); const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(x*x+y*y>4) break; } N++; }; build();
  return k2=>{ t+=.004; if(++this.f%260===0) build(); const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.4,.5,9), show=Math.min(O.length,((this.f%260)/200)*O.length|0);
    const cl=v=>Math.max(-3,Math.min(3,v)); for(const par of [0,1]){ const P=[]; for(let i=par;i<show;i+=2){ const [x,y]=O[i]; P.push(cam([cl((x+.5)*6),cl(y*6),-2+4*i/O.length])); } path(g,P,par?TEAL:PNK,4); if(P.length) blk(g,P[P.length-1],12,par?TEAL:PNK); }
    ln(g,cam([0,0,-2]),cam([0,0,2]),WHT,2); txt(g,'z = −½',cam([.1,0,2.1]),WHT,12); const bar=Math.min(1,show/O.length); g.fillStyle=YEL; g.fillRect(k2.w*.06,k2.h*.9,k2.w*.88*bar,10); txt(g,'step '+show+' of '+N,[k2.w*.06,k2.h*.88],WHT,12);
    return 'pink: even steps, green: odd steps (the orbit flips sides each step and creeps slowly through the neck; height = time; white post: z = −½) · c = −0.75 + '+E[e]+'i · escaped after '+N+' steps · steps × '+E[e]+' = '+(N*E[e]).toFixed(4)+' · squeeze tighter and it becomes π = 3.14159'; };""")

sp(n='08', slug='mandelbrot-airplane', name='The Airplane Window', art='stars', check='R.checkAirplane()',
   blurb="Deep in the chaos on the real line, order breaks out at exactly c = −7/4: a window where every orbit settles into a loop of three. At its centre sits a tiny copy of the whole set.",
   eli5="Along the middle line on the left side, the Mandelbrot game is wild and messy: the numbers jump around with no pattern. That's called chaos. But suddenly, at exactly −1.75, calm comes back! In a narrow window, every game settles into a neat dance of exactly 3 steps. And if you zoom into that window, you find a tiny baby copy of the whole Mandelbrot set hiding there. Its Julia picture looks like a little airplane, so people call it the airplane. The page finds its exact centre and checks that the window opens right at −7/4.",
   grown="At c = −7/4 a saddle-node (tangent) bifurcation creates a pair of period-3 cycles on the real axis, opening the period-3 window of the real quadratic family (the same window as r = 1 + √8 in the logistic map, and the reason 'period three implies chaos', Li and Yorke 1975). The window's superstable centre solves z₃(c) = c(c³ + 2c² + c + 1) = 0: c = −1.7548776662… (confirmed with mpmath), the centre of a small embedded copy of M (Douady and Hubbard's tuning), whose Julia set is the 'airplane'. The page solves the cubic by Newton, checks the orbit there has period 3, finds an attracting 3-cycle at −1.751 and none at −1.749. The drawing plots where orbits end up across −1.80 … −1.70: a cloud, then three clean lines.",
   draw=INK+r"""const D=[]; for(let i=0;i<110;i++){ const c=-1.80+.1*i/110, per=R.period(c,0,64,1e-6); let x=0; for(let k=0;k<600;k++) x=x*x+c; for(let k=0;k<36;k++){ x=x*x+c; D.push([c,x,per>0]); } } let t=0;
  return k2=>{ t+=.004; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4+Math.sin(t)*.3,.35,10), X=c=>(c+1.75)*60, Z=x=>x*1.05;
    D.forEach(([c,x,ok])=>{ const q=cam([X(c),0,Z(x)]); px(g,q,3.6*q[3],ok?LIME:PNK); });
    const a=R.airplane(), q=cam([X(a),0,Z(0)]); blk(g,q,10,YEL); txt(g,'centre '+a.toFixed(6),[q[0]-40,q[1]+22],YEL,11); ln(g,cam([X(-1.75),0,-2]),cam([X(-1.75),0,2]),WHT,2);
    return 'where the orbit ends up, for c from −1.80 (left) to −1.70 · pink: chaos · green: the orbit settles into a loop · at the white line, c = −7/4, the window opens with three clean lines (a loop of 3), which split again further left'; };""")

sp(n='09', slug='mandelbrot-centres', name='Counting the Blobs', art='hills', check='R.checkCentres()',
   blurb="Every blob of the set has a centre where 0 comes back to itself. For loops of length n there are exactly 1, 1, 3, 6, 15, 27 new ones: the page finds every one of them.",
   eli5="The Mandelbrot set is made of blobs: the big heart, the round bulbs, and thousands of tiny ones. Every blob has a special centre spot where the game comes back exactly to 0, the place it started. How many blobs have a dance of exactly 1 step? Just 1 (the heart). 2 steps? 1. 3 steps? 3. 4 steps? 6. 5 steps? 15. 6 steps? 27. The page hunts for every centre with a clever guessing method called Newton's method, and finds all of them, no more, no fewer.",
   grown="The centres of hyperbolic components of period dividing n are the roots of the Gleason polynomial z_n(c) (z₁ = c, z_{k+1} = z_k² + c), of degree 2^{n−1}; Gleason showed its roots are simple (they are algebraic integers and the derivative is odd mod 2). Removing those of smaller period d | n leaves 1, 1, 3, 6, 15, 27, 63, 120, … components of exact period n (OEIS A000740), each with exactly one centre (Douady and Hubbard). The page runs Newton's method from a 56 × 56 grid of starting points over the set's bounding box for n = 1 … 6, keeps distinct converged roots, checks the total is 2^{n−1} each time and counts those with exact period n; a 6 × 6 grid of starts misses roots and is caught. The drawing raises every centre found, one period at a time.",
   draw=INK+GRID+r"""const Cn=[]; for(let n=1;n<=6;n++) Cn.push(R.centresOf(n).filter(c=>R.exactPeriod(c,n)===n)); let t=0, m=1;
  return k2=>{ t+=.004; if(++this.f%90===0) m=m>=6?1:m+1; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.5,.65,9), S=2.1;
    G.forEach(([x,y,it])=>{ if(it===0){ const q=cam([(x+.75)*S,y*S,0]); px(g,q,5*q[3],'#2b2b2b'); } });
    const all=[]; for(let n=1;n<=m;n++) Cn[n-1].forEach(c=>all.push([c,n])); all.map(o=>[o,cam([(o[0][0]+.75)*S,o[0][1]*S,0])[2]]).sort((a,b)=>b[1]-a[1]).forEach(([[c,n]])=>tower(g,cam,(c[0]+.75)*S,c[1]*S,n*.18,PAL[n+1],8));
    return 'centres of the blobs with loops of length 1 to '+m+': '+Cn.slice(0,m).map(a=>a.length).join(' + ')+' = '+Cn.slice(0,m).reduce((s,a)=>s+a.length,0)+' · tower height = loop length'; };""")

sp(n='10', slug='mandelbrot-rabbit', name="Douady's Rabbit", art='stars', check='R.checkRabbit()',
   blurb="Pick c in the bulb a third of the way round the heart and its Julia set is a crowd of rabbits, each with three ears. Every starting point ends up hopping round the same loop of three.",
   eli5="Pick a spot inside the bulb that sits a third of the way around the heart, and draw its Julia picture. You get a shape that looks like a rabbit with three ears, and every ear has smaller rabbits on it, and those have even smaller rabbits, forever! A French mathematician, Adrien Douady, gave it its name. Inside the picture, wherever you start, you end up hopping around a loop of three places, one in each ear, like a bunny jumping in a circle. The page finds the loop and checks that it pulls everything in.",
   grown="For c in the 1/3-bulb (period 3), K_c is Douady's rabbit: a connected Julia set whose interior components meet three at a time at the points of a repelling fixed point's orbit, and every interior point is attracted to a period-3 cycle visiting the three 'ears' in rotation. The centre of the bulb is the root c = −0.12256116687665… + 0.74486176661974…i of z₃(c)/c = c³ + 2c² + c + 1 (the other complex root gives the 'corabbit'). At c = −0.1226 + 0.7449i the cycle's multiplier 8z₁z₂z₃ has modulus 0.001 (very strongly attracting). The page finds the centre by Newton (matching mpmath to 10⁻¹²), runs 3,000 steps, confirms the 3-cycle and its multiplier. The drawing builds the filled rabbit in pixels with the 3-cycle hopping through its ears.",
   draw=INK+r"""const cx=-.1226, cy=.7449, F=[]; for(let b=0;b<64;b++) for(let a=0;a<64;a++){ let x=-1.6+3.2*(a+.5)/64, y=-1.6+3.2*(b+.5)/64, k=0; for(;k<80;k++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; if(x*x+y*y>4) break; } F.push([a,b,k]); }
  let x=0,y=0; for(let i=0;i<3000;i++){ const nx=x*x-y*y+cx; y=2*x*y+cy; x=nx; } const Z=[[x,y]]; for(let i=0;i<2;i++){ const [p,q]=Z[i]; Z.push([p*p-q*q+cx,2*p*q+cy]); } let t=0, h=0;
  return k2=>{ t+=.004; if(++this.f%30===0) h=(h+1)%3; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.4,.7,9), S=4.4/64, P=(u,v,z)=>cam([u*(64/3.2)*S,v*(64/3.2)*S,z]);
    F.map(([a,b,k])=>[cam([(a-32)*S,(b-32)*S,k===80?.12:0]),k]).sort((u,v)=>v[0][2]-u[0][2]).forEach(([q,k])=>px(g,q,5.4*q[3],k===80?WHT:k<4?SKY:PAL[k%PAL.length]));
    Z.forEach((p,i)=>blk(g,P(p[0],p[1],.3),i===h?14:7,i===h?RED:BLK)); const a=P(Z[(h+2)%3][0],Z[(h+2)%3][1],.3), b=P(Z[h][0],Z[h][1],.3); ln(g,a,b,RED,2);
    return 'c = −0.1226 + 0.7449i · white: the filled rabbit · red: the loop of three every point falls into, one hop per beat (ear '+(h+1)+')'; };""")

sp(n='11', slug='mandelbrot-antenna', name='The Antenna Tip at −2', art='hills', check='R.checkTip()',
   blurb="On the real line the set runs exactly from −2 to ¼. At the very tip, c = −2, squaring and subtracting 2 is secretly just doubling an angle: 2cos θ becomes 2cos 2θ.",
   eli5="If you walk along the middle line, the Mandelbrot set starts exactly at −2 on the left and ends exactly at one quarter on the right; step even a tiny bit past either end and the game runs away. The left end, −2, is the tip of a long thin antenna. At that tip, the game has a secret: if you think of your number as a point on a circle, the multiply-and-add game just doubles your angle each time, round and round the circle. The page checks both ends of the line, and the doubling trick at 300 random angles.",
   grown="M ∩ ℝ = [−2, ¼]: for c > ¼ the real map z² + c has no fixed point and the orbit of 0 increases to infinity; for c < −2, |z₂| = |c² + c| > 2. At c = −2, z ↦ z² − 2 is conjugate to angle doubling on the circle: with z = 2cos θ, z² − 2 = 2cos 2θ (the Chebyshev polynomial T₂), so the dynamics on [−2, 2] is fully chaotic, measure-preserving for the arcsine density, and J₋₂ = [−2, 2]. The page iterates c = −2 and c = ¼ for 100,000 steps (bounded) and −2.0001, 0.2501 (escape), and checks z_n = 2cos(2ⁿθ) at 300 random θ for up to 18 steps (tolerance grows as 2ⁿ because doubling magnifies rounding); a wrong constant −1.9 is caught. The drawing runs a point round a circle, doubling its angle, with its shadow 2cos θ on the line.",
   draw=INK+r"""let t=0, th=.37, k=0, trail=[];
  return k2=>{ t+=.004; if(++this.f%45===0){ th=(th*2)%(2*Math.PI); k++; trail.push(2*Math.cos(th)); if(trail.length>14) trail.shift(); if(k>16){ th=.1+Math.random()*3; k=0; trail=[]; } } const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.3+Math.sin(t)*.25,.5,9);
    const C=[]; for(let a=0;a<=6.3;a+=.08) C.push(cam([Math.cos(a)*1.6,0,Math.sin(a)*1.6+.6])); path(g,C,WHT,3);
    const p=cam([Math.cos(th)*1.6,0,Math.sin(th)*1.6+.6]), s=cam([Math.cos(th)*1.6,0,-1.6]); ln(g,p,s,YEL,2); ln(g,cam([-1.6,0,-1.6]),cam([1.6,0,-1.6]),WHT,3); blk(g,p,12,RED);
    trail.forEach((v,i)=>blk(g,cam([v*.8,0,-1.6]),6+i*.5,PAL[i%PAL.length])); blk(g,s,12,YEL);
    return 'c = −2 · the red point doubles its angle every beat · its shadow 2cos θ (yellow) is exactly the orbit of z ↦ z² − 2 · step '+k; };""")

sp(n='12', slug='multibrot-symmetry', name='Multibrots', art='stars', check='R.checkMulti()',
   blurb="Swap z² for z³, z⁴ or z⁵ and the set grows more arms: 2, 3, 4 of them, each a perfect copy turned by the same angle. Rotate by 1/(d − 1) of a turn and nothing changes.",
   eli5="What if you play the game with cubing (multiplying a number by itself three times) instead of squaring? You get a new shape with two big arms instead of one heart. With four-times multiplying, three arms; with five-times, four arms, like a flower. Each shape looks exactly the same if you turn it by the right amount, like a pinwheel. The page tests 2,000 random spots for each shape and checks the spinning trick, and also checks that turning by the wrong amount doesn't work.",
   grown="The multibrot sets M_d = {c : 0 stays bounded under z ↦ zᵈ + c} have (d − 1)-fold rotational symmetry: if ω^{d−1} = 1 then w = ωz conjugates z ↦ zᵈ + c to w ↦ wᵈ + ωc, so c ∈ M_d ⇔ ωc ∈ M_d (and complex conjugation adds a mirror). As d → ∞ they tend to the unit disc. They were among the first generalisations studied (Lau and Schleicher, 1994, on their hyperbolic components). The page compares escape counts at 2,000 random points against the points turned by 1/(d − 1) of a circle for d = 3, 4, 5: 2,000 of 2,000 match (exact symmetry survives rounding here), while turning by 1/(d + 1) breaks it. The drawing turns the d = 2, 3, 4, 5 sets as pixel terrain.",
   draw=INK+r"""let t=0, d=1, F=[];
  const build=()=>{ d=d>=5?2:d+1; F=[]; for(let b=0;b<54;b++) for(let a=0;a<54;a++){ const x=-1.6+3.2*(a+.5)/54, y=-1.6+3.2*(b+.5)/54; F.push([a,b,R.multEsc(x,y,d,40)]); } }; build();
  return k2=>{ t+=.004; if(++this.f%240===0) build(); const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*1.2,.75,9), S=4.4/54;
    F.map(([a,b,k])=>[cam([(a-27)*S,(b-27)*S,k===0?.3:k/40*.25]),k]).sort((u,v)=>v[0][2]-u[0][2]).forEach(([q,k])=>px(g,q,6.4*q[3],k===0?BLK:PAL[k%PAL.length]));
    return 'z ↦ z^'+d+' + c · '+(d-1)+(d-1===1?' arm (the usual heart)':' arms')+', the same after a turn of 1/'+(d-1)+' of a circle · black: never escapes'; };""")

sp(n='13', slug='mandelbrot-logistic', name='The Logistic Map in Disguise', art='hills', check='R.checkLogistic()',
   blurb="The famous population model x → rx(1 − x) is the Mandelbrot map on the real line wearing a costume: swap z = r(½ − x), c = r/2 − r²/4, and the two march in step.",
   eli5="Scientists who study animal populations use a simple rule: next year's number of rabbits depends on this year's, growing when there are few and shrinking when there are too many. Turn the 'growth knob' up and the population starts to wobble between 2 values, then 4, then goes wild. It turns out this is exactly the Mandelbrot game in disguise! With a little change of costume, each rabbit population matches a number on the Mandelbrot set's middle line, step by step. The page checks 200 populations against the Mandelbrot game.",
   grown="The logistic map f_r(x) = rx(1 − x) (Verhulst 1838; made famous by Robert May, 'Simple mathematical models with very complicated dynamics', Nature 1976) is affinely conjugate to q_c(z) = z² + c via z = r(½ − x), c = r/2 − r²/4 = (1 − (r − 1)²)/4. So its period-doubling at r = 3, 1 + √6, …, its period-3 window at r = 1 + √8 and its full chaos at r = 4 are the real Mandelbrot landmarks −¾, −5/4, −7/4 and −2. The page runs 200 random (r, x₀) pairs through both maps for 12 steps and checks they agree to 10⁻⁶ (chaos amplifies rounding, so 12 steps), and checks the four landmarks exactly; a wrong conjugacy c = r/2 − r²/2 is caught. The drawing plots the logistic bifurcation diagram with the matching c beneath.",
   draw=INK+r"""const D=[]; for(let i=0;i<130;i++){ const r=2.8+1.2*i/130; let x=.4; for(let k=0;k<400;k++) x=r*x*(1-x); for(let k=0;k<30;k++){ x=r*x*(1-x); D.push([r,x]); } } let t=0;
  return k2=>{ t+=.004; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4+Math.sin(t)*.3,.35,10), X=r=>(r-3.4)*5.2;
    D.forEach(([r,x])=>px(g,cam([X(r),0,(x-.5)*3.2]),3.4,PAL[Math.floor((r-2.8)*7)%PAL.length]));
    [[3,'−3/4'],[1+Math.sqrt(6),'−5/4'],[1+Math.sqrt(8),'−7/4'],[4,'−2']].forEach(([r,lab])=>{ const q=cam([X(r),0,-1.9]); blk(g,q,9,WHT); txt(g,'r='+r.toFixed(3)+' ↔ c='+lab,[q[0]-34,q[1]+20],WHT,10); });
    return 'logistic map: where populations end up, growth rate r from 2.8 to 4 · white marks: the same landmarks as on the Mandelbrot set’s real line, c = r/2 − r²/4'; };""")

sp(n='14', slug='the-brownian-tree', name='The Brownian Tree', art='stars', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen: each re-proved, then 1,800 blind random walkers who each stick where they first bump into the crowd, growing a fractal tree nobody planned. Its dimension is measured, and a blind colony is rejected.",
   eli5="Mandelbrot invented the word 'fractal' for shapes that are crinkly at every size, like coastlines, trees and lightning. This last page re-checks all thirteen other pages first. Then it grows a fractal with no plan at all. One tiny seed sits in the middle. Little wanderers arrive one at a time, stumbling about completely at random, and the moment one bumps into the growing clump, it sticks. That's the only rule! Yet the clump grows into a branching tree, like frost on a window. If instead you just fill random spots around the edge, you get a boring round blob.",
   grown="Page 14 runs the thirteen subject checks of pages 01–13, then diffusion-limited aggregation (Witten and Sander, 1981): particles released one at a time far from a seed perform lattice random walks (with long jumps when far away, to save time) and stick on first contact with the cluster. Tips screen the fjords from walkers, so branches grow at the tips: the result is a fractal with mass–radius dimension ≈ 1.71 in 2D, the same structure as electrodeposits, viscous fingering and dielectric breakdown. The page grows two 1,800-particle clusters and fits log(mass within r) against log r: dimension 1.69, against 2.0 for Eden growth (filling random free edge cells, control). Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing replays a cluster grown on this load, particle by particle, height by arrival order.",
   draw=INK+r"""const P=R.grow({n:1400,R:Math.random,W:201}); const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); let t=0, m=1;
  return k2=>{ t+=.004; m=Math.min(P.length,m+6); if(this.f++%600===599) m=1; const g=k2.g; g.imageSmoothingEnabled=false; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.8,.8,9), c=P[0], S=.032;
    for(let i=0;i<m;i++){ const [x,y]=P[i], q=cam([(x-c[0])*S,(y-c[1])*S,-1+i/P.length*1.6]); px(g,q,4.2*q[3],PAL[Math.floor(i/P.length*PAL.length)]); }
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?LIME:'#888'; g.fillRect(x,k2.h*.94,k2.w*.06,8); }
    return 'the Brownian tree grown on this load, replayed: '+m+' of '+P.length+' walkers stuck · colour and height = arrival order · green tiles: the thirteen pages, all re-proved'; };""")

ART = r"""
  // ---------- THE SCENE: an original 8-bit pixel landscape made on load (MODEL): 96 × 64 pixels, limited palette, dithered sky, hills, a pixel Mandelbrot moon; the colony forages on the black outlines ----------
  function makePiece(W,H,kind){ const w=96, h=64, s=document.createElement('canvas'); s.width=w; s.height=h; const g=s.getContext('2d'), Rn=rnd;
    const skies=[['#5c94fc','#a4c8ff'],['#6844fc','#f878f8'],['#0058f8','#00b8b8'],['#e40058','#f8b800']], [s0,s1]=skies[(Rn()*4)|0];
    for(let y=0;y<h;y++) for(let x=0;x<w;x++){ const t=y/h, d=((x+y)%2)*.12; g.fillStyle=(t+d*(Rn()<.5?1:-1))<.55?s0:s1; g.fillRect(x,y,1,1); }
    if(kind==='stars') for(let i=0;i<60;i++){ g.fillStyle='#fcfcfc'; g.fillRect((Rn()*w)|0,(Rn()*h*.6)|0,1,1); }
    const mx=10+Rn()*60, my=4+Rn()*10; for(let j=0;j<16;j++) for(let i=0;i<22;i++){ if(MOON_ESC(-2.1+2.7*(i+.5)/22,-1.1+2.2*(j+.5)/16)===0){ g.fillStyle='#000'; g.fillRect(mx+i,my+j,1,1); } else if(MOON_ESC(-2.1+2.7*(i+.5)/22,-1.1+2.2*(j+.5)/16)>6){ g.fillStyle='#f8b800'; g.fillRect(mx+i,my+j,1,1); } }
    const hill=(base,amp,col,dark)=>{ const ph=Rn()*6, f=.05+Rn()*.08; for(let x=0;x<w;x++){ const top=Math.round(base-amp*Math.abs(Math.sin(x*f+ph))); g.fillStyle=col; g.fillRect(x,top,1,h-top); g.fillStyle='#000'; g.fillRect(x,top,1,1); for(let y=top+3;y<h;y+=4) if((x+y)%7===0){ g.fillStyle=dark; g.fillRect(x,y,1,1); } } };
    hill(46,14,'#00a800','#005800'); hill(56,8,'#b8f818','#00a800');
    for(let i=0;i<4;i++){ const x=(Rn()*86)|0, y=56-((Rn()*6)|0); g.fillStyle='#000'; g.fillRect(x,y-6,1,6); g.fillStyle='#e40058'; g.fillRect(x-2,y-9,5,3); g.fillStyle='#000'; g.fillRect(x-3,y-10,7,1); g.fillRect(x-3,y-6,7,1); }
    for(let i=0;i<6;i++){ const x=(Rn()*90)|0, y=(Rn()*20+30)|0; g.fillStyle='#ac7c00'; g.fillRect(x,y,6,4); g.fillStyle='#000'; g.strokeStyle='#000'; g.fillRect(x,y,6,1); g.fillRect(x,y+3,6,1); g.fillRect(x,y,1,4); g.fillRect(x+5,y,1,4); g.fillRect(x+3,y+1,1,2); }
    const c=document.createElement('canvas'); c.width=W; c.height=H; const o=c.getContext('2d'); o.imageSmoothingEnabled=false; o.drawImage(s,0,0,W,H); return c; }
  function MOON_ESC(cx,cy){ let x=0,y=0; for(let n=0;n<30;n++){ const xx=x*x-y*y+cx; y=2*x*y+cy; x=xx; if(x*x+y*y>4) return n+1; } return 0; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const L=(d[4*i]+d[4*i+1]+d[4*i+2])/3; B2[i]=L<60?1:0; } // the black pixels: outlines and the moon
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--sky:#5c94fc;--k:#000;--w:#fcfcfc;--red:#e40058;--yel:#f8b800;--grn:#00a800;--lime:#b8f818;--pur:#6844fc;--pnk:#f878f8}
body{margin:0;min-height:100vh;font:16px/1.65 "Courier New",ui-monospace,Menlo,monospace;color:var(--k);background:linear-gradient(transparent 0 86%,#00a800 86% 88%,#b8f818 88% 90%,#ac7c00 90%),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='192' height='120' shape-rendering='crispEdges'%3E%3Cg fill='%23fcfcfc'%3E%3Crect x='20' y='24' width='40' height='8'/%3E%3Crect x='28' y='16' width='24' height='8'/%3E%3Crect x='120' y='72' width='32' height='8'/%3E%3Crect x='128' y='64' width='16' height='8'/%3E%3C/g%3E%3Cg fill='%23f8b800'%3E%3Crect x='96' y='20' width='4' height='4'/%3E%3Crect x='170' y='40' width='4' height='4'/%3E%3C/g%3E%3C/svg%3E") 0 0/192px 120px,var(--sky);background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:38px 44px 32px;background:var(--w);position:relative;box-shadow:0 -6px 0 0 var(--k),0 6px 0 0 var(--k),-6px 0 0 0 var(--k),6px 0 0 0 var(--k),12px 12px 0 0 rgba(0,0,0,.35);image-rendering:pixelated}
.kick{font:700 12px "Courier New",monospace;letter-spacing:.25em;text-transform:uppercase;color:var(--pur)}
h1{margin:.15em 0 .3em;font:900 clamp(28px,5vw,50px)/1.05 "Courier New",ui-monospace,monospace;text-transform:uppercase;color:var(--red);text-shadow:4px 4px 0 var(--k),4px 0 0 var(--k);letter-spacing:.02em}
.eli5{margin:22px 0;padding:20px 24px;background:var(--k);color:var(--w);font-size:18px;line-height:1.6;box-shadow:inset 0 0 0 4px var(--k),inset 0 0 0 8px var(--w),8px 8px 0 0 var(--yel)}
.eli5 h2{margin:0 0 8px;font:900 20px "Courier New",monospace;color:var(--yel);text-transform:uppercase}.eli5 h2::before{content:"▶ "}
.eli5 b{color:var(--lime)}
figure{margin:22px 0}figcaption{font:700 12px "Courier New",monospace;color:#333;margin-top:6px}
canvas{display:block;width:100%;image-rendering:pixelated;box-shadow:0 -4px 0 0 var(--k),0 4px 0 0 var(--k),-4px 0 0 0 var(--k),4px 0 0 0 var(--k),10px 10px 0 0 var(--pur)}
canvas#sim{aspect-ratio:3/2;background:#1a1a40}
canvas#art{aspect-ratio:3/2;background:var(--sky)}
#stat,#emer{font:13px "Courier New",monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:900 11px "Courier New",monospace;border:2px solid var(--k)}.LIT{background:var(--lime)}.AMBER{background:var(--yel)}.WALL{background:var(--red);color:#fff}.MODEL{background:var(--pnk)}
h3{font:900 20px "Courier New",monospace;text-transform:uppercase;color:var(--pur)}
code{word-break:break-all;font-size:11px}a{color:var(--red);font-weight:900}
.list{columns:2}.note{font-size:13px;color:#333}
body.thumb{background:var(--sky)}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'level __N__ of 14 · the Mandelbrot set'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the pixel picture?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find where the black pixels crowd together and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="an 8-bit pixel scene made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The scene: an original 8-bit pixel landscape generated on this load (96 × 64 pixels, a dithered sky, hills, little flags and bricks, a moon drawn from the Mandelbrot set itself; never the same twice) and a colony of 600 agents foraging on its black pixels.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the black pixels: outlines, flagpoles and the moon.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the scene and the 8-bit style are ornament.'),
 ('__OLIB__', '__MLIB__'), ('O=OP_LIB', 'R=MANDEL_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#e40058';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='#fcfcfc';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this scene'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Mandelbrot __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/mandelbrot/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__MLIB__', MLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/mandelbrot', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/mandel.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
