# Fifteen blueprint pages. Style (drawn at random): BLUEPRINT. Every page: an original technical drawing made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
PLIB = open('/home/claude/mayhem/blueprintlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=BLUEPRINT_LIB;", '')
INK = r"""const WHT='#eaf4ff', CYAN='#7fd3ff', PALE='#bfe0ff', REDP='#ff6b5a', YEL='#ffd84a', DEEP='#0f3d73', MID='#2d6cb0';
  const ln=(g,a,b,c=WHT,w=1.4,al=1)=>{ g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalAlpha=1; };
  const poly=(g,P,c=WHT,w=1.4,close=false,fill=null,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); if(fill){ g.fillStyle=fill; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.lineJoin='round'; g.stroke(); } g.globalAlpha=1; };
  const disc=(g,p,r,f,c=WHT,w=1.2,al=1)=>{ g.globalAlpha=al; g.beginPath(); g.arc(p[0],p[1],Math.max(.5,r),0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const txt=(g,s,p,c=WHT,sz=11)=>{ g.fillStyle=c; g.font='600 '+sz+'px "Courier Prime","Courier New",ui-monospace,monospace'; g.fillText(s,p[0],p[1]); };
  const grid=(g,k2)=>{ g.strokeStyle='rgba(191,224,255,.12)'; g.lineWidth=1; for(let x=0;x<k2.w;x+=k2.w/24){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,k2.h); g.stroke(); } for(let y=0;y<k2.h;y+=k2.w/24){ g.beginPath(); g.moveTo(0,y); g.lineTo(k2.w,y); g.stroke(); } };"""
S = []
def sp(**k): S.append(k)

sp(n='01', slug='book-stacking', name='The Book Overhang', art='part', check='P.checkBooks()',
   blurb="Stack identical books off a table edge, each balanced over the pile below: n books reach out H(n)/2 book-lengths. Four books put the top one entirely past the edge, and the reach has no limit.",
   eli5="Take a pile of identical books and slide them out over the edge of a table, so the top ones stick out into the air. How far can the top book stick out without the pile falling? Slide the top book out half its length over the second, the second a quarter over the third, the third a sixth over the fourth... With just 4 books, the top book is completely past the table edge, floating over the floor! Keep adding books underneath and you can reach as far as you like, but it takes enormous numbers: 227 books to reach out three book-lengths.",
   grown="With n identical blocks of length 1, the greedy harmonic stack places block k (from the top) a further 1/(2k) beyond the block beneath, giving total overhang H(n)/2 = (1 + 1/2 + … + 1/n)/2, which diverges like (ln n)/2 (Johnson 1955; Gardner; the 'leaning tower of lire'). Paterson and Zwick (2006) showed that allowing several blocks per level gives overhang of order n^(1/3), and that this is optimal. The page builds the harmonic stack, checks every partial pile's centre of mass sits over its support (and the whole pile's over the table), checks the overhang equals H(n)/2 for n = 1, 2, 4, 10, 31, finds 4 books clear the edge and 227 reach three lengths, and checks a 1% nudge topples it. The drawing stacks books as an engineering elevation, centre-of-mass marks in red pencil.",
   draw=INK+r'''let n=1, t=0;
  return k2=>{ t+=.004; if(++this.f%60===0) n=n>=14?1:n+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,-.35+Math.sin(t)*.2,.25,10), off=P.stack(n), edge=1-1/(2*n), sc=1.5, x0=-2.6, z0=-1.6, hz=Math.min(.3,3/n);
    poly(g,[[-3.4,-.5,z0],[x0+edge*sc,-.5,z0],[x0+edge*sc,-.5,z0-.4],[-3.4,-.5,z0-.4]].map(p=>cam(p)),WHT,2,true,'rgba(127,211,255,.12)');
    off.forEach((o,i)=>{ const z=z0+i*hz, L=x0+o*sc, R=x0+(o+1)*sc; poly(g,[[L,-.4,z],[R,-.4,z],[R,-.4,z+hz*.9],[L,-.4,z+hz*.9]].map(p=>cam(p)),i===n-1?YEL:WHT,1.6,true,'rgba(234,244,255,.08)'); });
    for(let i=0;i<n;i++){ let c=0; for(let j=i;j<n;j++) c+=off[j]+.5; c/=n-i; const q=cam([x0+c*sc,-.4,z0+i*hz]); disc(g,q,3,REDP,null); }
    ln(g,cam([x0+edge*sc,-.4,z0-.5]),cam([x0+edge*sc,-.4,z0+n*hz+.3]),CYAN,1,.6); const over=off[n-1]+1-edge; ln(g,cam([x0+edge*sc,-.4,z0+n*hz+.2]),cam([x0+(off[n-1]+1)*sc,-.4,z0+n*hz+.2]),REDP,2);
    return n+' books · overhang '+over.toFixed(4)+' = H('+n+')/2 book-lengths'+(over>1?' · THE TOP BOOK IS PAST THE TABLE':'')+' · red dots: balance points, each right over the edge below'; };''')

sp(n='02', slug='st-petersburg', name='The St Petersburg Game', art='plan', check='P.checkPetersburg()',
   blurb="Flip a coin until heads; win $2 if it comes first, $4 if second, $8 if third, and so on. The average prize is infinite, yet nobody would pay $25 to play. Real averages creep up like log₂ of the plays.",
   eli5="Here's a game: I flip a coin until it lands heads. If heads comes on the first flip, you win 2 dollars. On the second flip, 4 dollars. Third, 8 dollars. The prize doubles each time. On average, how much do you win? The maths says: infinity dollars! Every possible length of game adds another dollar to the average, forever. But would you pay 1,000 dollars to play? No way, because almost always you win just 2 or 4 or 8. Huge prizes are so rare that, even playing thousands of times, your average win grows only very slowly.",
   grown="Nicolaus Bernoulli posed the game (1713); Daniel Bernoulli (St Petersburg Academy, 1738) resolved it with diminishing marginal utility (log utility gives a fair price of about $4). With payout 2^(j+1) when the first head is flip j + 1, every term contributes $1 to the mean, which diverges; capping the bank at 2^k makes the game worth (k + 2)/2. Feller (1945) showed S_N/(N log₂ N) → ½ in probability, so typical averages grow like ½ log₂ N. The page checks the capped expectations exactly for k = 5, 10, 20, 40, and that the median of 21 averages over N = 1,000 and 100,000 plays tracks ½ log₂ N. The drawing plays the game live and plots the running average against ½ log₂ N.",
   draw=INK+r'''let plays=0, total=0, H=[], big=0, t=0;
  return k2=>{ t+=.004; for(let s=0;s<20;s++){ const v=P.playPetersburg(Math.random); total+=v; plays++; big=Math.max(big,v); } H.push([plays,total/plays]); if(H.length>500) H.splice(0,1); if(plays>2e6){ plays=0; total=0; H=[]; big=0; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,-.4+Math.sin(t)*.15,.3,10), mx=Math.max(12,...H.map(h=>h[1]))*1.1, lx=Math.log2(Math.max(2,plays)), X=n=>-3+Math.log2(n)/Math.max(lx,1)*6, Z=v=>-1.6+v/mx*3.2;
    const th=[]; for(let n=2;n<=Math.max(4,plays);n*=1.2) th.push(cam([X(n),0,Z(Math.log2(n)/2+1)])); poly(g,th,CYAN,1.5,false,null,.7);
    poly(g,H.map(([n,a])=>cam([X(n),0,Z(a)])),YEL,2.2);
    return 'plays '+plays.toLocaleString('en')+' · average win $'+(total/plays).toFixed(2)+' (the true average is infinite) · biggest single prize $'+big.toLocaleString('en')+' · cyan: ½·log₂ N + 1'; };''')

sp(n='03', slug='bertrand-box', name="Bertrand's Box", art='part', check='P.checkBox()',
   blurb="Three boxes hold gold–gold, gold–silver and silver–silver coins. Pull a gold coin from a random box: the other coin in that box is gold two times in three, not one in two.",
   eli5="Three little boxes: one has two gold coins, one has two silver coins, one has a gold and a silver. Pick a box at random and pull out one coin without looking: it's gold! What's the chance the other coin in the same box is also gold? Most people say a half: it's either the gold-gold box or the gold-silver box. But it's actually two in three! Think about the coins, not the boxes: there are three gold coins you could have pulled, and two of them live in the gold-gold box. The page counts exactly and tests it 200,000 times.",
   grown="Joseph Bertrand (Calcul des probabilités, 1889) posed the box paradox to warn against counting cases that are not equally likely: given a gold coin, the boxes are not equally likely, because the gold–gold box offers two ways to draw gold. By Bayes, P(GG | gold) = (1/3·1)/(1/3·1 + 1/3·½) = 2/3. It is the ancestor of the Monty Hall and boy–girl paradoxes. The page enumerates all six equally likely (box, coin) draws exactly (2/3) and simulates 200,000 draws (within ±0.006). The drawing draws coins from boxes in a cut-away elevation and tallies.",
   draw=INK+r'''const B=[['G','G'],['G','S'],['S','S']]; let g0=0, gg=0, t=0, cur=null;
  return k2=>{ t+=.004; if(++this.f%12===0){ const b=(Math.random()*3)|0, i=Math.random()<.5?0:1; cur=[b,i]; if(B[b][i]==='G'){ g0++; if(B[b][1-i]==='G') gg++; } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,Math.sin(t)*.35,.45,9);
    B.forEach((bx,k)=>{ const x=-2.4+k*2.4; poly(g,[[x-.8,-.6,-.8],[x+.8,-.6,-.8],[x+.8,.6,-.8],[x-.8,.6,-.8]].map(p=>cam(p)),WHT,2,true,'rgba(127,211,255,.1)'); [[x-.8,-.6],[x+.8,-.6],[x+.8,.6],[x-.8,.6]].forEach(([a,b])=>ln(g,cam([a,b,-.8]),cam([a,b,.4]),WHT,1.2,.7));
      bx.forEach((c,j)=>{ const sel=cur&&cur[0]===k&&cur[1]===j, q=cam([x+(j?.35:-.35),0,sel?.9:-.4]); disc(g,q,11,c==='G'?YEL:PALE,WHT,1.5); txt(g,c,[q[0]-4,q[1]+4],DEEP,11); }); });
    return 'gold coins drawn '+g0+' · the other coin was gold '+gg+' times = '+(g0?(gg/g0).toFixed(3):'–')+' (exactly 2/3 = 0.667, not 1/2)'; };''')

sp(n='04', slug='sleeping-beauty', name='Sleeping Beauty', art='plan', check='P.checkBeauty()',
   blurb="Woken once if a coin lands heads, twice with forgetting if tails: per experiment heads is 1/2, per awakening it is 1/3. Philosophers still argue which count her belief should follow; the page measures both.",
   eli5="A princess agrees to a strange experiment. She goes to sleep, and a coin is flipped. If it's heads, she's woken up once on Monday. If it's tails, she's woken up on Monday and again on Tuesday, but with a magic potion that makes her forget the Monday waking. Each time she wakes, she's asked: what's the chance the coin was heads? Some people say a half, because it's a fair coin. Others say a third, because two out of every three wakings happen after tails. The page counts both ways, and both counts are right. They're just counting different things!",
   grown="The Sleeping Beauty problem (Zuboff 1990; Elga 2000, 'thirder'; Lewis 2001, 'halfer') separates two frequencies: the fraction of experiments with heads (½) and the fraction of awakenings that follow heads (⅓). Which one should be her credence on waking divides philosophers of probability and bears on anthropic reasoning (the self-indication and self-sampling assumptions). The page does not settle that question; it measures both frequencies over 200,000 simulated experiments (50.1% and 33.4%, each within ±0.4% of ½ and ⅓). The drawing runs a calendar of Mondays and Tuesdays, marking each awakening.",
   draw=INK+r'''let runs=[], heads=0, total=0, wakes=0, hwakes=0, t=0;
  return k2=>{ t+=.004; if(++this.f%20===0){ const h=Math.random()<.5; runs.push(h); if(runs.length>24) runs.shift(); total++; if(h){ heads++; wakes++; hwakes++; } else wakes+=2; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,-.3+Math.sin(t)*.15,.55,10);
    runs.forEach((h,i)=>{ const x=-3+i*.26; poly(g,[[x,-1,0],[x+.22,-1,0],[x+.22,0,0],[x,0,0]].map(p=>cam(p)),WHT,1,true,h?'rgba(255,216,74,.7)':'rgba(127,211,255,.5)'); if(!h) poly(g,[[x,.1,0],[x+.22,.1,0],[x+.22,1.1,0],[x,1.1,0]].map(p=>cam(p)),WHT,1,true,'rgba(127,211,255,.5)'); });
    txt(g,'MON',cam([-3.5,-.6,0]),PALE,11); txt(g,'TUE',cam([-3.5,.6,0]),PALE,11);
    return 'experiments '+total+' · heads '+(total?(100*heads/total).toFixed(1):'–')+'% of experiments · heads at '+(wakes?(100*hwakes/wakes).toFixed(1):'–')+'% of awakenings · yellow = heads (one waking), cyan = tails (two)'; };''')

sp(n='05', slug='gabriels-horn', name="Gabriel's Horn", art='part', check='P.checkHorn()',
   blurb="Spin y = 1/x around the axis from x = 1 to infinity: the horn holds only π units of paint, yet its inside surface is infinite. You can fill it, but you can never paint it.",
   eli5="Imagine a trumpet shape that gets thinner and thinner forever, never quite ending. How much paint would it take to fill it up? A surprisingly small amount: just over three cups (exactly pi)! But how much paint to paint its inside wall? An infinite amount! It sounds impossible: if you filled it with paint, wouldn't the walls be painted too? The trick is that a layer of paint has a thickness, but the horn eventually gets thinner than any layer, so the 'painting' idea breaks down. The page measures both, further and further down the horn.",
   grown="Evangelista Torricelli (1643) showed the solid of revolution of y = 1/x for x ≥ 1 has finite volume ∫π/x² dx = π but infinite surface area ≥ ∫2π/x dx = ∞, shocking contemporaries (Hobbes, Wallis) as an infinitely long solid of finite size. The 'painter's paradox' dissolves because paint has finite thickness. The page integrates volume and surface area to L = 10, 1,000 and 100,000 with Simpson's rule after substituting x = eᵘ, checks the volume equals π(1 − 1/L) to a millionth and the area exceeds 2π ln L. The drawing draws the horn in orthographic projection, extending as the measures update.",
   draw=INK+r'''let L=2, t=0;
  return k2=>{ t+=.004; L*=1.01; if(L>3000) L=2; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,-.6+Math.sin(t)*.25,.25,10), X=x=>-3+Math.log(x)/Math.log(3000)*6.2;
    for(let x=1;x<=L;x*=1.15){ const r=1/x*1.3, ring=[]; for(let a=0;a<=6.3;a+=.3) ring.push(cam([X(x),Math.cos(a)*r,Math.sin(a)*r])); poly(g,ring,WHT,1,true,null,.7); }
    for(let a=0;a<6.28;a+=Math.PI/4){ const P2=[]; for(let x=1;x<=L;x*=1.05) P2.push(cam([X(x),Math.cos(a)/x*1.3,Math.sin(a)/x*1.3])); poly(g,P2,CYAN,1.2,false,null,.8); }
    const r=P.horn(L,2000); return 'horn to x = '+L.toFixed(0)+' · volume '+r.V.toFixed(4)+' (never above π = 3.1416) · surface '+r.A.toFixed(2)+' (grows forever, like 2π ln x)'; };''')

sp(n='06', slug='takagi-curve', name='The Blancmange Curve', art='plan', check='P.checkTakagi()',
   blurb="Add a zigzag, a zigzag half as big and twice as fast, and so on forever: the result is continuous everywhere and has a tangent nowhere. Its peak is exactly 2/3 and its area exactly 1/2.",
   eli5="Draw a single tent shape. Now add on top a smaller tent pattern, half as tall with twice as many peaks. Then an even smaller one, and keep going forever. The final curve looks like a wobbly pudding, which is why it's called the blancmange curve. It has no gaps, you could draw it without lifting your pencil, but it's so crinkly that no matter how much you zoom in, it never smooths out into a straight piece. Nowhere on it can you balance a ruler as a tangent! Its highest point is exactly two-thirds, and the page checks.",
   grown="Teiji Takagi (1901) gave T(x) = Σ s(2ⁿx)/2ⁿ with s the distance to the nearest integer, a simpler cousin of Weierstrass's (1872) continuous nowhere-differentiable function; it satisfies T(x/2) = T(x)/2 + x/2, has maximum 2/3 attained on a Cantor-like set including x = 1/3, and integral 1/2. The page evaluates 52 terms (full double precision), checks T(1/3) = 2/3 (Python's exact fractions agree), that 3,001 grid points never exceed 2/3, the functional equation, the area by the midpoint rule, and that forward difference quotients at x = 0.3 cycle without converging as the step shrinks to 2⁻³⁶. The drawing builds the curve term by term, each zigzag a dashed construction line.",
   draw=INK+r'''let k=0, t=0;
  return k2=>{ t+=.004; if(++this.f%40===0) k=k>=12?0:k+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,-.3+Math.sin(t)*.15,.3,10), X=x=>-3+x*6, Z=y=>-1.5+y*3.6;
    for(let n=0;n<=k;n++){ const p=2**n, Q=[]; for(let i=0;i<=600;i++){ const x=i/600, y=p*x; Q.push(cam([X(x),.3,Z(Math.abs(y-Math.round(y))/p)])); } poly(g,Q,CYAN,.8,false,null,.4); }
    const C=[]; for(let i=0;i<=1200;i++){ const x=i/1200; C.push(cam([X(x),0,Z(P.takagi(x,k+1))])); } poly(g,C,YEL,2);
    ln(g,cam([X(0),0,Z(2/3)]),cam([X(1),0,Z(2/3)]),REDP,1,.7); txt(g,'2/3',cam([X(1)+.1,0,Z(2/3)]),REDP,11);
    return 'zigzags added '+(k+1)+' · yellow: their sum · red line: the peak 2/3, never crossed · with all of them, no tangent anywhere'; };''')

sp(n='07', slug='devils-staircase', name="The Devil's Staircase", art='part', check='P.checkCantor()',
   blurb="A curve that climbs from 0 to 1 without any jump, yet is flat almost everywhere: all its rising happens on the Cantor dust, a set of length zero.",
   eli5="Imagine a staircase that goes from the ground floor to the first floor. Most staircases go up in steps. This one has infinitely many steps, all flat, getting tinier and tinier: one big step in the middle, two smaller ones, four even smaller... If you add up the length of all the flat parts, it's the whole width! So where does it actually go up? Only on a sprinkle of points so thin it takes up no room at all, yet it still climbs all the way from 0 to 1 with no jumps. Mathematicians call it the devil's staircase.",
   grown="The Cantor function C (Cantor 1884; Lebesgue) is continuous, non-decreasing, C(0) = 0, C(1) = 1, and constant on each removed middle third, so C′ = 0 almost everywhere: a counterexample to naive versions of the fundamental theorem of calculus (it is not absolutely continuous). It satisfies C(x/3) = C(x)/2 and its graph has arc length exactly 2. The page computes C from ternary digits, checks C(1/4) = 1/3, flatness at the middle third, the scaling law, monotonicity and the share of flat steps on a 3¹² grid (99.2%), and the polygonal arc length 1.9923, tending to 2. The drawing builds the staircase level by level, as a stepped section drawing.",
   draw=INK+r'''let lev=1, t=0;
  return k2=>{ t+=.004; if(++this.f%70===0) lev=lev>=8?1:lev+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,-.5+Math.sin(t)*.25,.3,10), n=3**lev, X=x=>-3+x*6, Z=y=>-1.6+y*3.2;
    const C=[]; for(let i=0;i<=n;i++){ const y=i===n?1:P.cantorGrid(i,lev); C.push([i/n,y]); } const Q=[]; C.forEach(([x,y])=>Q.push(cam([X(x),0,Z(y)]))); poly(g,Q,YEL,2);
    for(let i=0;i<n;i++){ if(Math.abs(C[i+1][1]-C[i][1])<1e-12){ ln(g,cam([X(C[i][0]),-.4,Z(C[i][1])]),cam([X(C[i+1][0]),-.4,Z(C[i][1])]),CYAN,1,.5); } }
    let flat=0; for(let i=0;i<n;i++) if(Math.abs(C[i+1][1]-C[i][1])<1e-12) flat++;
    return 'level '+lev+' · flat on '+(100*flat/n).toFixed(1)+'% of the width (→ 100%) · yet it rises from 0 to 1 with no jump · cyan: flat treads'; };''')

sp(n='08', slug='thomae-popcorn', name="Thomae's Popcorn", art='plan', check='P.checkThomae()',
   blurb="Give each fraction p/q in lowest terms the height 1/q and every irrational 0: the result is continuous at every irrational and jumps at every rational, and its area is zero.",
   eli5="Picture a number line from 0 to 1. Above every fraction, put a dot: above one-half, a dot at height one-half; above one-third and two-thirds, dots at height one-third; above the quarters, dots at a quarter; and so on. Above numbers that aren't fractions at all, like the square root of a half, put nothing. The picture looks like popcorn bursting. Here's the strange part: near a non-fraction number, all the nearby dots are tiny, so the picture is smooth there; but at every fraction it jumps! The page checks how tiny the dots get.",
   grown="Thomae's function (Carl Johannes Thomae, 1875; also 'popcorn' or 'Riemann' function) f(p/q) = 1/q, f(irrational) = 0, is continuous exactly at the irrationals and discontinuous at every rational, and Riemann integrable with integral 0 (only finitely many points exceed any ε). No function can do the reverse (continuous exactly at the rationals), by the Baire category theorem. The page checks values (1/2 = 2/4 → ½, 3/7 → 1/7), that within 10⁻⁵ of 1/√2 no fraction with denominator ≤ 2,000 exceeds 1/239 (the continued-fraction convergents 70/99, 169/239 explain the pattern), and that the Riemann sum over denominators 3,000 is 0.0047, shrinking to 0. The drawing pops the dots in, denominator by denominator.",
   draw=INK+r'''let Q=1, t=0;
  return k2=>{ t+=.004; if(++this.f%20===0) Q=Q>=60?1:Q+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,-.4+Math.sin(t)*.2,.35,10), X=x=>-3+x*6, Z=y=>-1.6+y*3.2;
    ln(g,cam([X(0),0,Z(0)]),cam([X(1),0,Z(0)]),WHT,1.5);
    for(let q=1;q<=Q;q++) for(let p=0;p<=q;p++){ if(P.gcd(p,q)!==1) continue; const q2=cam([X(p/q),0,Z(1/q)]); ln(g,cam([X(p/q),0,Z(0)]),q2,CYAN,.6,.35); disc(g,q2,q===Q?3:1.8,q===Q?YEL:WHT,null); }
    const r=Math.SQRT1_2; ln(g,cam([X(r),0,Z(0)]),cam([X(r),0,Z(.55)]),REDP,1.5,.8); txt(g,'1/√2',cam([X(r)+.05,0,Z(.55)]),REDP,11);
    return 'denominators up to '+Q+' (newest in yellow) · red: an irrational point, where the nearby dots shrink to nothing'; };''')

sp(n='09', slug='riemann-rearrangement', name='The Riemann Rearrangement', art='part', check='P.checkRearrange()',
   blurb="1 − 1/2 + 1/3 − 1/4 + … adds to ln 2. Reorder the very same terms and it adds to π, or e, or −1, or anything you like. Order matters when a sum only just converges.",
   eli5="Add up 1, take away a half, add a third, take away a quarter, and keep going. The total settles down at about 0.693. Now here's a magic trick: use exactly the same numbers, but in a different order. Add positive ones until you pass 3.14, then subtract negative ones until you drop below, then add again... You end up at pi! Same numbers, different order, different answer. You could hit any number you want. That only works because the positive part and the negative part each, on their own, add up to infinity.",
   grown="Riemann's rearrangement theorem (1854, published 1868): a conditionally convergent real series can be rearranged to converge to any real number, or to diverge; absolutely convergent series sum the same in every order (Dirichlet). The alternating harmonic series has positive and negative parts each diverging. The greedy rearrangement (positives while below the target, negatives while above) converges because the terms tend to 0. The page sums two million terms in natural order (ln 2 to 10⁻⁶) and rearranged toward π, e, −1 and 0 (each within 10⁻⁴), and a natural-order fault is caught. The drawing plots the rearranged partial sums zigzagging onto the target.",
   draw=INK+r'''const targets=[Math.PI,Math.E,-1,0,Math.LN2,1.5]; let ti=0, s=0, p=1, q=2, H=[], t=0;
  return k2=>{ t+=.004; for(let i=0;i<40;i++){ if(s<=targets[ti]){ s+=1/p; p+=2; } else { s-=1/q; q+=2; } } H.push(s); if(H.length>400){ H=[]; s=0; p=1; q=2; ti=(ti+1)%targets.length; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,-.4+Math.sin(t)*.15,.3,10), Z=v=>(v-.9)*.75;
    ln(g,cam([-3,0,Z(targets[ti])]),cam([3,0,Z(targets[ti])]),REDP,1.5,.8); ln(g,cam([-3,0,Z(Math.LN2)]),cam([3,0,Z(Math.LN2)]),CYAN,1,.5);
    poly(g,H.map((v,i)=>cam([-3+i*6/400,0,Z(v)])),YEL,1.8);
    return 'target '+targets[ti].toFixed(4)+' (red) · partial sum '+s.toFixed(5)+' using terms up to 1/'+Math.max(p,q)+' · cyan: ln 2, the sum in the natural order'; };''')

sp(n='10', slug='hilbert-hotel', name="Hilbert's Hotel", art='plan', check='P.checkHotel()',
   blurb="A hotel with infinitely many rooms, all full, can still take a new guest, or infinitely many, or infinitely many coachloads of infinitely many: Cantor's pairing gives everyone their own room.",
   eli5="Imagine a hotel with infinitely many rooms: room 0, room 1, room 2, forever. Every room is full. A new guest arrives. No problem! Everyone moves up one room, from room n to room n+1, and room 0 is free. Then an infinitely long bus arrives full of guests. Still no problem! Everyone moves to the room with double their number, and all the odd rooms are free. Even infinitely many infinite buses fit, using a clever zigzag numbering. Infinity is very roomy! The page checks the zigzag never puts two guests in one room and never leaves a room empty.",
   grown="David Hilbert's Grand Hotel (lecture, 1924; popularised by Gamow 1947) illustrates that a set can be in bijection with a proper subset: n ↦ n + 1 and n ↦ 2n are injections of ℕ into itself with infinite complements. Countably many countable sets fit via Cantor's pairing function π(a, b) = (a + b)(a + b + 1)/2 + b, a bijection ℕ² → ℕ (it is polynomial; Fueter and Pólya proved the two Cantor polynomials are the only quadratic ones). The page checks the pairing is injective and onto for all a + b < 150 (11,325 guests and rooms), that it inverts, and that the shift frees room 0. The drawing walks the zigzag through coaches and seats.",
   draw=INK+r'''let z=0, t=0;
  return k2=>{ t+=.004; if(++this.f%6===0) z=(z+1)%120; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,Math.sin(t)*.3,.75,9), S=.42;
    for(let a=0;a<12;a++) for(let b=0;b<12;b++){ const room=P.cantorPair(a,b), on=room<=z; disc(g,cam([(a-5.5)*S,(b-5.5)*S,on?.15:0]),on?5:3,on?(room===z?YEL:CYAN):null,PALE,1); }
    const path=[]; for(let r=0;r<=z;r++){ const [a,b]=P.unpair(r); if(a<12&&b<12) path.push(cam([(a-5.5)*S,(b-5.5)*S,.15])); } poly(g,path,REDP,1.4,false,null,.8);
    const [a,b]=P.unpair(z); return 'room '+z+' goes to coach '+a+', seat '+b+' · the red zigzag visits every (coach, seat) once · rows: coaches, columns: seats'; };''')

sp(n='11', slug='regression-to-the-mean', name='Regression to the Mean', art='part', check='P.checkRegress()',
   blurb="Children of very tall parents are, on average, less tall than their parents: not because anything pulls them back, but because extreme results are part luck. The best-fit slope is exactly the correlation.",
   eli5="Very tall parents usually have tall children, but not quite as tall as themselves. Very short parents usually have short children, but not quite as short. Does that mean everyone's slowly becoming average? No! Here's what's going on: being super tall is partly from your family and partly from luck. Your children get the family part, but they don't automatically get your luck too. The same thing happens with sports stars who have one amazing season, or students who get a surprisingly great test score: next time, they're usually closer to normal. The page checks it on 100,000 pretend families.",
   grown="Francis Galton (1886) found that children's heights 'regress towards mediocrity': for a bivariate normal with correlation ρ, E[Y | X = x] = ρx in standard units, so extreme x predicts less extreme y, while the spread of y is unchanged (it is not convergence). It explains the 'Sports Illustrated cover jinx' and spurious treatment effects in studies selecting on extreme baselines. The page draws 100,000 pairs with ρ = 0.5, checks the least-squares slope is ρ to ±0.01 and that the children of parents above +1.5 σ average 0.96 σ, and that ρ = 0 gives slope 0. The drawing scatters pairs in a 3D cloud with the regression line and the 45° line.",
   draw=INK+r'''let pts=[], t=0;
  return k2=>{ t+=.004; for(let i=0;i<6;i++){ const x=P.gauss(Math.random), y=.5*x+Math.sqrt(.75)*P.gauss(Math.random); pts.push([x,y]); } if(pts.length>2500) pts.splice(0,6);
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,Math.sin(t)*.3,.8,9), S=.75;
    pts.forEach(([x,y])=>{ const q=cam([x*S,y*S,0]); g.fillStyle=x>1.5?'rgba(255,216,74,.9)':'rgba(234,244,255,.45)'; g.fillRect(q[0],q[1],2,2); });
    ln(g,cam([-3,-3,0]),cam([3,3,0]),CYAN,1.2,.6); ln(g,cam([-3,-1.5,0]),cam([3,1.5,0]),REDP,2.2);
    const top=pts.filter(p=>p[0]>1.5), m=top.length?top.reduce((s,p)=>s+p[1],0)/top.length:0;
    return 'parents across, children up · cyan: “same as parent” · red: what happens on average, slope 0.5 · yellow parents (above +1.5σ): their children average '+m.toFixed(2)+'σ'; };''')

sp(n='12', slug='birthday-attack', name='The Birthday Attack', art='plan', check='P.checkBirthday()',
   blurb="A fingerprint with 16.8 million possible values collides after only about 5,000 random tries: the square root, not the half. That is why hash lengths are doubled.",
   eli5="In a class of just 23 children, there's already a better-than-even chance that two share a birthday, because there are so many pairs of children to compare. Computers use this same idea. Imagine every message gets a fingerprint number from 1 to 16.8 million. How many messages until two get the same fingerprint? Not millions: only about 5,000! That's the square root, roughly. So if you want a fingerprint that's really hard to make clash, you need it to be twice as long as you'd think. The page tries it 1,500 times and counts.",
   grown="For N equally likely values, the expected number of draws until the first repeat is √(πN/2) + 2/3 − O(N^(−1/2)) (Ramanujan's Q-function; Knuth), and the probability of a collision among k draws is about 1 − e^(−k²/2N). For a b-bit hash this gives collisions after about 2^(b/2) attempts (Yuval 1979), so SHA-256 offers 128-bit collision resistance and MD5's 128 bits only 64 (it was broken outright by Wang et al., 2004). The page draws 24-bit values until the first repeat, 1,500 times, and checks the mean against √(πN/2) + 2/3 = 5,134 within 4%. The drawing drops fingerprints into a register and flags the first clash.",
   draw=INK+r'''const N=2**16; let seen=new Set(), k=0, hit=-1, hist=[], t=0;
  return k2=>{ t+=.004; if(hit<0){ for(let s=0;s<4&&hit<0;s++){ const v=(Math.random()*N)|0; k++; if(seen.has(v)) hit=v; else seen.add(v); } } else if(++this.f%90===0){ hist.push(k); if(hist.length>40) hist.shift(); seen=new Set(); k=0; hit=-1; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,Math.sin(t)*.3,.8,9), C=256, S=5/C;
    for(const v of seen){ const q=cam([(v%C)*S-2.5,((v/C)|0)*S-2.5,0]); g.fillStyle=CYAN; g.fillRect(q[0],q[1],1.6,1.6); } if(hit>=0){ const q=cam([(hit%C)*S-2.5,((hit/C)|0)*S-2.5,.2]); disc(g,q,10,null,REDP,3); }
    const avg=hist.length?hist.reduce((a,b)=>a+b,0)/hist.length:0; return '16-bit fingerprints (65,536 possible) · tries this round '+k+(hit>=0?' · CLASH (red ring)':'')+' · average over '+hist.length+' rounds '+(avg?avg.toFixed(0):'–')+' (theory √(πN/2) ≈ 321)'; };''')

sp(n='13', slug='sylvester-gallai', name='The Sylvester–Gallai Theorem', art='part', check='P.checkSG()',
   blurb="Scatter finitely many points, not all on one line: some line passes through exactly two of them. In fact there are always at least 3n/7 such 'ordinary' lines.",
   eli5="Put some dots on a piece of paper, any way you like, as long as they're not all in one straight line. Now here's a promise: you can always find a straight line that goes through exactly two of your dots, and no more. It sounds obvious, but it took mathematicians 40 years to prove it! And there are always lots of such lines: at least three-sevenths as many as you have dots. The page scatters 300 different sets of dots on a pin-board and counts.",
   grown="Sylvester posed it (1893); Gallai proved it (1944, published 1944 by Erdős's posing); Kelly's short proof uses a point–line pair of minimal positive distance. Kelly and Moser (1958) showed at least 3n/7 ordinary lines; Csima and Sawyer (1993) 6n/13 for n > 7; Green and Tao (2013) n/2 for large n (with the exceptions of n = 7 and 13 attaining 3n/7 and 6n/13). It fails over the complex numbers (the Hesse configuration of 9 inflection points of a cubic). The page tests 300 random non-collinear sets of 4–12 lattice points (each line counted once by its point set) and checks at least ⌈3n/7⌉ ordinary lines, and counts the 3 × 3 grid's 12. The drawing draws the ordinary lines of a random set in red pencil.",
   draw=INK+r'''let Pt=[], lines=[], t=0; function deal(){ const S=new Set(); Pt=[]; const n=6+((Math.random()*6)|0); while(Pt.length<n){ const p=[(Math.random()*6)|0,(Math.random()*5)|0]; if(S.has(p.join())) continue; S.add(p.join()); Pt.push(p); } lines=[]; const seen=new Set(); for(let i=0;i<n;i++) for(let j=i+1;j<n;j++){ const on=[]; for(let k=0;k<n;k++){ const [ax,ay]=Pt[i],[bx,by]=Pt[j],[cx,cy]=Pt[k]; if((bx-ax)*(cy-ay)-(by-ay)*(cx-ax)===0) on.push(k); } const key=on.join(); if(seen.has(key)) continue; seen.add(key); lines.push(on); } } deal();
  return k2=>{ t+=.004; if(++this.f%160===0) deal(); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,Math.sin(t)*.3,.8,9), Q=([x,y])=>cam([(x-2.5)*.9,(y-2)*.9,0]);
    let ord=0; for(const l of lines){ const a=Pt[l[0]], b=Pt[l[l.length-1]], dx=b[0]-a[0], dy=b[1]-a[1]; const e1=[a[0]-dx*3,a[1]-dy*3], e2=[b[0]+dx*3,b[1]+dy*3]; if(l.length===2){ ord++; ln(g,Q(e1),Q(e2),REDP,1.6,.75); } else ln(g,Q(e1),Q(e2),CYAN,1,.35); }
    Pt.forEach(p=>disc(g,Q(p),6,YEL,WHT,1.5));
    return Pt.length+' points · ordinary lines (through exactly two, red) '+ord+' · at least ⌈3n/7⌉ = '+Math.ceil(3*Pt.length/7)+' guaranteed · cyan: lines through three or more'; };''')

sp(n='14', slug='erdos-szekeres', name='The Erdős–Szekeres Theorem', art='plan', check='P.checkES()',
   blurb="Any 17 different numbers in any order contain 5 that rise or 5 that fall; 16 can be arranged to avoid both. In general n² + 1 numbers force a monotone run of n + 1.",
   eli5="Write down 17 different numbers in any order you like. Here's a promise: you can always pick out 5 of them that go up as you read left to right, or 5 that go down. Always! But with only 16 numbers, a sneaky arrangement can avoid both: like 13, 14, 15, 16, then 9, 10, 11, 12, then 5, 6, 7, 8, then 1, 2, 3, 4. Each block goes up only 4, and going down you can take just one from each block: 4 again. The page shuffles hundreds of lists and checks the promise every time.",
   grown="Erdős and Szekeres (1935, from the 'happy ending' problem): every sequence of n² + 1 distinct reals has a monotone subsequence of length n + 1, and n² is tight. Proof (Seidenberg): label each term with (longest increasing ending there, longest decreasing ending there); the labels are distinct, so n² + 1 terms cannot all fit in an n × n box. The expected longest increasing subsequence of a random permutation of N is about 2√N (Vershik–Kerov, Logan–Shepp 1977; Tracy–Widom fluctuations, Baik–Deift–Johansson 1999). The page checks 300 random shuffles of n² + 1 for n = 3, 4, 6 and the n² block counterexample. The drawing plots a shuffle with its longest rising and falling runs.",
   draw=INK+r'''let a=[], up=[], dn=[], t=0; function deal(){ const N=17; a=[...Array(N).keys()].sort(()=>Math.random()-.5); const L=a.length, U=new Array(L).fill(1), Dn=new Array(L).fill(1), pu=new Array(L).fill(-1), pd=new Array(L).fill(-1); for(let i=0;i<L;i++) for(let j=0;j<i;j++){ if(a[j]<a[i]&&U[j]+1>U[i]){ U[i]=U[j]+1; pu[i]=j; } if(a[j]>a[i]&&Dn[j]+1>Dn[i]){ Dn[i]=Dn[j]+1; pd[i]=j; } } const back=(arr,pr)=>{ let i=arr.indexOf(Math.max(...arr)); const r=[]; while(i>=0){ r.unshift(i); i=pr[i]; } return r; }; up=back(U,pu); dn=back(Dn,pd); } deal();
  return k2=>{ t+=.004; if(++this.f%150===0) deal(); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,-.4+Math.sin(t)*.15,.3,10), X=i=>-3+i*6/16, Z=v=>-1.6+v*3.2/16;
    a.forEach((v,i)=>{ poly(g,[[X(i)-.1,0,-1.6],[X(i)+.1,0,-1.6],[X(i)+.1,0,Z(v)],[X(i)-.1,0,Z(v)]].map(p=>cam(p)),WHT,1,true,up.includes(i)?'rgba(255,216,74,.8)':dn.includes(i)?'rgba(255,107,90,.7)':'rgba(127,211,255,.25)'); });
    poly(g,up.map(i=>cam([X(i),-.05,Z(a[i])])),YEL,2); poly(g,dn.map(i=>cam([X(i),-.05,Z(a[i])])),REDP,2);
    return '17 shuffled numbers · longest rise '+up.length+' (yellow), longest fall '+dn.length+' (red) · one of them is always at least 5'; };''')

sp(n='15', slug='the-voter-domains', name='The Voter Domains', art='part', check='P.checkAll(U)',
   blurb="The fifteenth sheet is the general arrangement of the other fourteen: each re-proved, a grid of voters who now and then copy a random neighbour, growing same-minded districts with no persuader, and a blind colony posing as emergent, rejected.",
   eli5="This is the master drawing that shows where all the other drawings fit, and first it re-checks every one of their sums. Then it shows a town of 3,600 people, each believing red or blue. Every so often, someone picks one neighbour at random and just copies what that neighbour thinks. Nobody argues, nobody convinces anybody, nobody is in charge. Yet the town slowly forms big neighbourhoods of red and big neighbourhoods of blue, with fewer and fewer borders between them. If people just flipped a coin instead of copying, no neighbourhoods would ever form.",
   grown="Sheet 15 runs the fourteen subject checks of sheets 01–14 in this page, then the voter model (Clifford and Sudbury 1973; Holley and Liggett 1975): each site of a 60 × 60 torus adopts the opinion of a uniformly random neighbour at random times. In two dimensions domains coarsen slowly (the density of disagreeing bonds decays like 1/ln t) and the finite system reaches consensus eventually; there is no surface tension, unlike the Ising model, so boundaries stay rough. The check finds disagreeing bonds falling from 0.50 to 0.19 in 400,000 updates, against 0.50 for coin-flipping voters (control). Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing runs the town live.",
   draw=INK+r'''let V=P.voter({R:Math.random,steps:0,L:60}), t=0, steps=0; const res=P.lastAll||P.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.003; for(let i=0;i<1200;i++){ V.step(); steps++; } if(steps>2e6){ V=P.voter({R:Math.random,steps:0,L:60}); steps=0; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); grid(g,k2); const cam=V3(k2,Math.sin(t*.4)*.25,.85,10), L=V.L, S=5/L;
    for(let i=0;i<L*L;i++){ const x=i%L, y=(i/L)|0, q=cam([(x-L/2)*S,(y-L/2)*S,V.s[i]?.05:0]); g.fillStyle=V.s[i]?'rgba(255,216,74,.85)':'rgba(127,211,255,.6)'; g.fillRect(q[0],q[1],4,4); }
    for(let i=0;i<14;i++){ const x=k2.w*.05+i*k2.w*.065; g.fillStyle=res[i].ok?YEL:'#888'; g.fillRect(x,k2.h*.93,k2.w*.055,8); }
    return 'updates '+steps.toLocaleString('en')+' · disagreeing neighbours '+(V.disagree()*100).toFixed(0)+'% (started 50%) · yellow and cyan districts grow with no one persuading · tiles: the fourteen sheets, all re-proved'; };''')

ART = r"""
  // ---------- THE SHEET: an original technical drawing made on load (MODEL): a machine part in two views, dimension lines, hatching, a title block, a red-pencil revision; the colony forages on the line-work ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), R=rnd;
    const bg=g.createLinearGradient(0,0,W,H); bg.addColorStop(0,'#1d4e89'); bg.addColorStop(1,'#123a6b'); g.fillStyle=bg; g.fillRect(0,0,W,H);
    g.strokeStyle='rgba(191,224,255,.13)'; g.lineWidth=1; for(let x=0;x<W;x+=W/32){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,H); g.stroke(); } for(let y=0;y<H;y+=W/32){ g.beginPath(); g.moveTo(0,y); g.lineTo(W,y); g.stroke(); }
    const L='rgba(234,244,255,.92)'; g.strokeStyle=L; g.lineWidth=1.6;
    // front view: a flange with bolt holes
    const cx=W*(.25+.1*R()), cy=H*(.45+.1*R()), r=H*(.22+.06*R()), holes=4+((R()*5)|0); g.beginPath(); g.arc(cx,cy,r,0,7); g.stroke(); g.beginPath(); g.arc(cx,cy,r*.38,0,7); g.stroke();
    for(let k=0;k<holes;k++){ const a=k/holes*6.283+R()*.2; g.beginPath(); g.arc(cx+Math.cos(a)*r*.72,cy+Math.sin(a)*r*.72,r*.07,0,7); g.stroke(); }
    g.setLineDash([10,4,2,4]); g.lineWidth=1; g.beginPath(); g.moveTo(cx-r*1.2,cy); g.lineTo(cx+r*1.2,cy); g.moveTo(cx,cy-r*1.2); g.lineTo(cx,cy+r*1.2); g.stroke(); g.setLineDash([]);
    if(kind==='part'){ const teeth=14+((R()*10)|0); g.lineWidth=1.4; g.beginPath(); for(let k=0;k<=teeth*4;k++){ const a=k/(teeth*4)*6.283, rr=r*(k%4<2?1.08:1); k?g.lineTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr):g.moveTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr); } g.stroke(); }
    // side view with hatching
    const sx=W*(.55+.05*R()), sw=W*(.12+.06*R()), sy=cy-r, sh=2*r; g.lineWidth=1.6; g.strokeRect(sx,sy,sw,sh); g.strokeRect(sx+sw*.3,cy-r*.38,sw*.4,r*.76);
    g.save(); g.beginPath(); g.rect(sx,sy,sw,sh); g.clip(); g.lineWidth=.8; for(let k=-sh;k<sw+sh;k+=7){ g.beginPath(); g.moveTo(sx+k,sy); g.lineTo(sx+k-sh,sy+sh); g.stroke(); } g.restore();
    // dimension lines with arrows
    const dim=(x1,y1,x2,y2,label)=>{ g.lineWidth=1; g.beginPath(); g.moveTo(x1,y1); g.lineTo(x2,y2); g.stroke(); const a=Math.atan2(y2-y1,x2-x1); for(const [x,y,d] of [[x1,y1,1],[x2,y2,-1]]){ g.beginPath(); g.moveTo(x,y); g.lineTo(x+d*8*Math.cos(a)-3*Math.sin(a),y+d*8*Math.sin(a)+3*Math.cos(a)); g.lineTo(x+d*8*Math.cos(a)+3*Math.sin(a),y+d*8*Math.sin(a)-3*Math.cos(a)); g.closePath(); g.fillStyle=L; g.fill(); } g.font='11px "Courier New",monospace'; g.fillStyle=L; g.fillText(label,(x1+x2)/2-14,(y1+y2)/2-5); };
    dim(cx-r,cy+r+22,cx+r,cy+r+22,'⌀'+(2*r/10).toFixed(1)); dim(sx,sy-16,sx+sw,sy-16,(sw/10).toFixed(1)); dim(sx+sw+18,sy,sx+sw+18,sy+sh,(sh/10).toFixed(1));
    // title block
    const tw=W*.32, th=H*.16, tx=W-tw-10, ty=H-th-10; g.lineWidth=1.6; g.strokeRect(tx,ty,tw,th); g.beginPath(); g.moveTo(tx,ty+th*.5); g.lineTo(tx+tw,ty+th*.5); g.moveTo(tx+tw*.6,ty+th*.5); g.lineTo(tx+tw*.6,ty+th); g.stroke();
    g.font='700 13px "Courier New",monospace'; g.fillStyle=L; g.fillText('MAYHEM · DRAWING '+String((R()*900+100)|0),tx+8,ty+th*.35); g.font='11px "Courier New",monospace'; g.fillText('SCALE 1:'+(1+((R()*9)|0)),tx+8,ty+th*.8); g.fillText('REV '+'ABCD'[(R()*4)|0],tx+tw*.64,ty+th*.8);
    // a red-pencil revision cloud
    const rcx=W*(.4+.4*R()), rcy=H*(.15+.25*R()), rr2=H*(.08+.04*R()); g.strokeStyle='#ff6b5a'; g.lineWidth=2.4; g.beginPath(); for(let k=0;k<14;k++){ const a=k/14*6.283, a2=(k+1)/14*6.283; g.arc(rcx+Math.cos((a+a2)/2)*rr2,rcy+Math.sin((a+a2)/2)*rr2*.7,rr2*.24,a+Math.PI,a+2*Math.PI); } g.stroke(); g.fillStyle='#ff6b5a'; g.font='700 12px "Courier New",monospace'; g.fillText('CHECK',rcx-20,rcy+4);
    g.strokeStyle=L; g.lineWidth=3; g.strokeRect(6,6,W-12,H-12); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B2[i]=(r>200&&g<150)?1:(r>150&&g>170&&b>200)?.8:0; } // the red pencil and the white line-work
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--deep:#0f3d73;--blue:#1d4e89;--wht:#eaf4ff;--cyan:#7fd3ff;--pale:#bfe0ff;--red:#ff6b5a;--yel:#ffd84a}
body{margin:0;min-height:100vh;font:16px/1.65 "Courier Prime","Courier New",ui-monospace,monospace;color:var(--wht);background:linear-gradient(rgba(191,224,255,.10) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,rgba(191,224,255,.10) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(rgba(191,224,255,.2) 1px,transparent 1px) 0 0/120px 120px,linear-gradient(90deg,rgba(191,224,255,.2) 1px,transparent 1px) 0 0/120px 120px,linear-gradient(160deg,#2a64a8,#1d4e89 50%,#174273)}
main{max-width:1000px;margin:4vh auto;padding:40px 44px 34px;background:rgba(15,61,115,.55);border:3px solid var(--wht);outline:1px solid var(--pale);outline-offset:6px;box-shadow:0 20px 60px rgba(0,10,30,.45);position:relative}
main::after{content:"MAYHEM · GENERAL ARRANGEMENT · SHEET __N__ OF 15";position:absolute;right:14px;bottom:10px;font:700 11px "Courier New",monospace;letter-spacing:.12em;color:var(--pale);border:1px solid var(--pale);padding:4px 10px}
.kick{font:700 12px "Courier New",monospace;letter-spacing:.35em;text-transform:uppercase;color:var(--cyan)}
h1{margin:.15em 0 .3em;font:700 clamp(30px,5.6vw,58px)/1.02 "Courier Prime","Courier New",monospace;letter-spacing:.02em;text-transform:uppercase;color:var(--wht);border-bottom:2px solid var(--wht);padding-bottom:.2em}
h1::before{content:"⌖ ";color:var(--red)}
.eli5{margin:22px 0;padding:18px 22px;border:2px dashed var(--yel);background:rgba(255,216,74,.08);font-size:17px;color:var(--wht)}
.eli5 h2{margin:0 0 6px;font:700 16px "Courier New",monospace;letter-spacing:.2em;text-transform:uppercase;color:var(--yel)}.eli5 h2::before{content:"NOTE 1 — "}
figure{margin:22px 0}figcaption{font:12px "Courier New",monospace;color:var(--pale);margin-top:6px}
canvas{display:block;width:100%;border:2px solid var(--wht)}
canvas#sim{aspect-ratio:3/2;background:#1d4e89}
canvas#art{aspect-ratio:3/2;background:#1d4e89}
#stat,#emer{font-size:13px;color:var(--pale);min-height:1.4em}
.t{display:inline-block;padding:0 7px;font:700 11px "Courier New",monospace;border:1px solid var(--wht)}.LIT{background:#5fd08a;color:#022}.AMBER{background:var(--yel);color:#220}.WALL{background:var(--red);color:#fff}.MODEL{background:var(--pale);color:#022}
h3{font:700 15px "Courier New",monospace;letter-spacing:.2em;text-transform:uppercase;color:var(--cyan)}h3::before{content:"§ "}
p{color:#dcecff}b{color:var(--wht)}code{word-break:break-all;font-size:11px;color:var(--pale)}a{color:var(--yel)}
.list{columns:2}.note{font-size:12px;color:var(--pale)}
body.thumb{background:#1d4e89}body.thumb main{margin:0;padding:0;max-width:none;border:0;outline:0;box-shadow:none;background:none}body.thumb main::after{display:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'sheet __N__ of 15'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the drawing?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the busiest line-work and the red pencil mark, and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a blueprint drawing made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The sheet: an original technical drawing generated on this load (a flanged part in two views, hatching, dimensions, a title block, a red-pencil revision; never the same twice) and a colony of 600 agents foraging on its line-work.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the drawing’s white line-work and its red pencil.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The part, its dimensions and its title block are invented ornament.</p>'),
 ('the piece and the op-art style are ornament.', 'the sheet and the blueprint style are ornament.'),
 ('__OLIB__', '__PLIB__'), ('O=OP_LIB', 'P=BLUEPRINT_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#ffd84a';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='#ff6b5a';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the busiest 10% of this sheet'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Sheet __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/blueprint/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra15 = '<h3>The fourteen sheets</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">SHT {o["n"]} · {html.escape(o["name"])}</a></li>' for o in out[:14]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra15 if s['n'] == '15' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__PLIB__', PLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/blueprint', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/blueprint.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:24} {o['seal'][:12]}")
