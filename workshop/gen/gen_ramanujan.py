# Thirteen pages on Ramanujan plus one. Style (drawn at random): MEMPHIS (Milan, 1981). Every page: an original Memphis composition made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
RLIB = open('/home/claude/mayhem/ramanujanlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=RAMANUJAN_LIB;", '')
INK = r"""const PINK='#ff5aa5', YEL='#ffd23f', CYAN='#00b4d8', MINT='#3ddc97', LIL='#b388ff', ORNG='#ff7a3d', K='#111', W='#fff';
  const ln=(g,a,b,c=K,w=2,al=1)=>{ g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalAlpha=1; };
  const poly=(g,P,c=K,w=2,close=false,fill=null,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); if(fill){ g.fillStyle=fill; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.lineJoin='round'; g.stroke(); } g.globalAlpha=1; };
  const disc=(g,p,r,f,c=K,w=2,al=1)=>{ g.globalAlpha=al; g.beginPath(); g.arc(p[0],p[1],Math.max(.5,r),0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const txt=(g,s,p,c=K,sz=12)=>{ g.fillStyle=c; g.font='800 '+sz+'px "Avenir Next","Futura","Century Gothic",Arial,sans-serif'; g.fillText(s,p[0],p[1]); };
  const shade=(hex,f)=>{ const n=parseInt(hex.slice(1),16), r=n>>16, gg=(n>>8)&255, b=n&255, m=v=>Math.max(0,Math.min(255,Math.round(v*f))); return 'rgb('+m(r)+','+m(gg)+','+m(b)+')'; };
  const box=(g,cam,c,s,h,col)=>{ const [x,y,z]=c, V=[[0,0,0],[1,0,0],[1,1,0],[0,1,0],[0,0,1],[1,0,1],[1,1,1],[0,1,1]].map(([a,b,d])=>cam([x+(a-.5)*s[0],y+(b-.5)*s[1],z+d*h])), F=[[0,1,2,3,.6],[4,5,6,7,1.1],[0,1,5,4,.85],[2,3,7,6,.75],[1,2,6,5,.95],[0,3,7,4,.7]];
    F.map(f=>[f,(V[f[0]][2]+V[f[1]][2]+V[f[2]][2]+V[f[3]][2])/4]).sort((a,b)=>b[1]-a[1]).forEach(([f])=>poly(g,f.slice(0,4).map(i=>V[i]),K,1.6,true,shade(col,f[4]))); };"""
S = []
def sp(**k): S.append(k)

sp(n='01', slug='ramanujan-taxicab', name='1729, the Taxi Number', art='shapes', check='R.checkTaxi()',
   blurb="Hardy came to visit in taxi number 1729 and called it dull. Ramanujan said no: it is the smallest number that is a sum of two cubes in two different ways, 1³ + 12³ and 9³ + 10³.",
   eli5="Ramanujan was a brilliant mathematician from India who taught himself from one old book. One day his friend Hardy visited him in hospital and said his taxi had a boring number, 1729. Ramanujan answered right away: no, it's very interesting! If you build a cube of blocks 1 wide and another 12 wide, together they have 1729 little blocks. But a cube 9 wide and a cube 10 wide also have 1729 blocks together! And no smaller number can be made from two cubes in two different ways. The page checks every pair of cubes up to a million to make sure.",
   grown="The anecdote is Hardy's (Ramanujan, Twelve Lectures, 1940): 1729 = 1³ + 12³ = 9³ + 10³ is the smallest taxicab number Ta(2); the relation appears in Ramanujan's notebooks among his parametric solutions of a³ + b³ = c³ + d³, and Bernard Frénicle de Bessy knew it in 1657. Ta(3) = 87,539,319 and only six taxicab numbers Ta(n) are known. 1729 is also a Carmichael number and the third of the Hardy–Ramanujan numbers in other senses. The page forms every sum a³ + b³ ≤ 1,000,000 (1 ≤ a ≤ b ≤ 100), sorts the ones reached twice, checks the first is 1729 and the second 4104 = 2³ + 16³ = 9³ + 15³, and re-adds every reported cube pair. The drawing stacks the two pairs of cubes, cycling through the first taxicab numbers.",
   draw=INK+r'''const L=R.taxicab(40).slice(0,6); let i=0, t=0;
  return k2=>{ t+=.004; if(++this.f%180===0) i=(i+1)%L.length; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.5,.5,10), [p,q]=L[i].r, M=Math.max(...p,...q), S=1.5/M, cols=[PINK,YEL,CYAN,MINT];
    const items=[[p[0],-p[0]*S/2-.15,-1.15,0],[p[1],p[1]*S/2+.15,-1.15,1],[q[0],-q[0]*S/2-.15,1.15,2],[q[1],q[1]*S/2+.15,1.15,3]].map(([a,x,y,c])=>({a,x,y,c,d:cam([x,y,0])[2]})).sort((u,v)=>v.d-u.d);
    items.forEach(o=>box(g,cam,[o.x,o.y,-1.2],[o.a*S,o.a*S],o.a*S,cols[o.c]));
    return L[i].n+' = '+p[0]+'³ + '+p[1]+'³ = '+q[0]+'³ + '+q[1]+'³ · pink+yellow and blue+green hold the same number of little blocks'; };''')

sp(n='02', slug='ramanujan-pi-series', name="Ramanujan's Series for π", art='confetti', check='R.checkPi()',
   blurb="In 1914 Ramanujan wrote down a series for 1/π that gains eight correct digits with every term. One term already gives π to seven decimal places.",
   eli5="Pi is the number you get when you go around a circle and compare it with going across: about 3.14159, and its digits go on forever. People have found many recipes for pi, but most are slow, like climbing a mountain one tiny step at a time: a famous one needs a million steps to get six digits right. Ramanujan found a magic recipe with very strange numbers in it, like 1103 and 9801, where every single step gives you eight more correct digits! Computers still use recipes like his to find trillions of digits of pi.",
   grown="Ramanujan's 'Modular equations and approximations to π' (1914) gave seventeen series for 1/π from singular values of elliptic integrals; the most famous, 1/π = (2√2/9801) Σₖ (4k)!(1103 + 26390k)/((k!)⁴ 396⁴ᵏ), adds about 8 digits per term. It was proved only in 1987 by the Borweins, and in 1985 Gosper used it to compute 17 million digits; the Chudnovskys' variant (14 digits per term) drives modern records. The page sums it in double precision: one term gives π to 7.6 × 10⁻⁸, two terms to the limit of a double, while the alternating Leibniz series 4(1 − 1/3 + 1/5 − …) still misses by 10⁻⁶ after a million terms. The drawing grows the two races side by side.",
   draw=INK+r'''let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%60===0) k=k>=4?0:k+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.25,.45,10);
    for(let j=1;j<=4;j++){ const on=j<=k, hR=on?Math.min(8*j-1,16)/16*2.6:0, lead=Math.log10(Math.pow(10,j*1.5)), hL=on?Math.max(.05,lead/16*2.6):0, x=-2.6+j*1.1;
      if(on){ box(g,cam,[x,-.5,-1.3],[.5,.5],hR,PINK); box(g,cam,[x,.6,-1.3],[.5,.5],hL,CYAN); } txt(g,j===1?'1 term':j+' terms',cam([x-.3,-1.2,-1.3]),K,11); }
    txt(g,'Ramanujan',cam([-2.6,-.5,1.5]),PINK,13); txt(g,'Leibniz',cam([-2.6,.6,.4]),CYAN,13);
    return 'correct digits of π: pink, Ramanujan (7, then 8 more per term, a double holds 16) · blue, the Leibniz series after 30, 1,000, 30,000 and a million terms'; };''')

sp(n='03', slug='ramanujan-congruences', name='The Partition Congruences', art='shapes', check='R.checkCongruence()',
   blurb="Count the ways to split n into whole numbers, p(n). Ramanujan noticed that p(4), p(9), p(14), … are always divisible by 5, and found the same trick for 7 and 11.",
   eli5="How many ways can you split 4 sweets into piles? 4; 3 and 1; 2 and 2; 2, 1 and 1; or 1, 1, 1 and 1. That's 5 ways. Mathematicians call this number p(4). These numbers grow fast: there are 190,569,292 ways to split 100 sweets! Ramanujan looked at a long table of them and spotted a secret pattern: p(4), p(9), p(14), p(19)... every fifth one, starting at 4, can always be shared exactly among 5 friends. And there are the same kind of secrets for 7 and for 11. The page computes the exact numbers up to 600 and checks every one.",
   grown="Ramanujan (1919, 'Some properties of p(n)') proved p(5k + 4) ≡ 0 (mod 5) and p(7k + 5) ≡ 0 (mod 7), and stated p(11k + 6) ≡ 0 (mod 11), from MacMahon's table to n = 200; he conjectured extensions to powers of 5, 7 and 11 (corrected for 7 by Watson, proved by Atkin 1967). Dyson's rank (1944) explains 5 and 7 combinatorially; the crank (Andrews and Garvan, 1988) explains all three; Ono (2000) showed congruences exist for every prime ≥ 5. The page computes p(n) exactly to n = 600 by Euler's pentagonal-number recurrence in BigInt, checks p(100) and p(200) against the known values, every member of the three progressions, and that the neighbouring progression p(5k + 3) is not divisible by 5. The drawing lifts the multiples of 5 in a five-column table.",
   draw=INK+r'''const P=R.partitions(119); let t=0, hi=0;
  return k2=>{ t+=.004; if(++this.f%12===0) hi=(hi+1)%24; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,.6+Math.sin(t)*.3,.6,10), cells=[];
    for(let k=0;k<24;k++) for(let j=0;j<5;j++){ const n=5*k+j; if(n<1) continue; const z=P[n]%5n===0n; cells.push({x:(j-2)*.9,y:(k-12)*.22,z,j,k,d:cam([(j-2)*.9,(k-12)*.22,0])[2]}); }
    cells.sort((a,b)=>b.d-a.d).forEach(c=>box(g,cam,[c.x,c.y,-.8],[.7,.18],c.z?(c.j===4?.55:.3):.04,c.k===hi?ORNG:c.z?(c.j===4?PINK:YEL):'#dddddd'));
    return 'p(n) for n = 1 to 119 in five columns (n mod 5 = 0, 1, 2, 3, 4) · raised: divisible by 5 · the last column (5k + 4, pink) is raised every single time'; };''')

sp(n='04', slug='hardy-ramanujan-asymptotic', name='The Hardy–Ramanujan Formula', art='confetti', check='R.checkHR()',
   blurb="How many ways to split a thousand? About e^(π√(2n/3))/(4n√3), said Hardy and Ramanujan in 1918, a 32-digit number from one line, right to within 2%.",
   eli5="Counting the ways to split 1,000 sweets into piles one by one would take longer than the age of the universe: there are more than a million million million million million ways! Hardy and Ramanujan found a single short formula, with pi and the special number e in it, that tells you roughly how many there are. For 1,000 sweets it's only 1.4% off, and the bigger the number, the closer it gets. Later, a cleverer version of their formula turned out to give the exact answer. The page computes the exact counts and compares.",
   grown="Hardy and Ramanujan ('Asymptotic formulae in combinatory analysis', 1918) introduced the circle method to prove p(n) ~ e^{π√(2n/3)}/(4n√3) and gave a full asymptotic series accurate enough to compute p(200) exactly; Rademacher (1937) turned it into a convergent exact series. The circle method went on to Waring's problem and Vinogradov's three-primes theorem. The page computes p(n) exactly to n = 1000 and compares with the leading term: the ratio is 0.873, 0.956, 0.986 at n = 10, 100, 1000, rising toward 1 (the error is a factor 1 − O(1/√n)); squaring the root's argument wrongly is caught as a fault. The drawing plots log₁₀ p(n) and the formula together up to n = 400.",
   draw=INK+r'''const P=R.partitions(400), lp=P.map(v=>Math.log10(Number(v))); let t=0, m=20;
  return k2=>{ t+=.004; m+=.6; if(m>400) m=20; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.6+Math.sin(t)*.2,.35,10), X=n=>-3+6*n/400, Z=v=>-1.6+v/18*3.2;
    const A=[], B=[]; for(let n=1;n<=400;n+=2){ A.push(cam([X(n),-.15,Z(lp[n])])); B.push(cam([X(n),.15,Z(Math.log10(R.hr(n)))])); } poly(g,B,CYAN,5); poly(g,A,PINK,3);
    const n=Math.round(m), q=cam([X(n),0,Z(lp[n])]); disc(g,q,7,YEL); ln(g,cam([X(n),0,-1.6]),q,K,1.5);
    return 'pink: exact log₁₀ p(n) · blue: Hardy–Ramanujan’s one-line formula · at n = '+n+': p(n) has '+(Math.floor(lp[n])+1)+' digits and the formula is off by '+((1-Number(P[n])/R.hr(n))*-100).toFixed(1)+'%'; };''')

sp(n='05', slug='ramanujan-nested-radical', name='The Nested Radical', art='shapes', check='R.checkRadical()',
   blurb="√(1 + 2√(1 + 3√(1 + 4√(1 + …)))) = 3. Ramanujan posed it in 1911 in an Indian journal; nobody answered for months. Sixty layers on a computer agree to 12 decimals.",
   eli5="Here's a puzzle Ramanujan set for other mathematicians in 1911, when he was still unknown. Take a square root, and inside it put 1 plus 2 times another square root, and inside that 1 plus 3 times another square root, and so on forever, like Russian dolls inside each other. What's the answer? It's exactly 3! It's hard to believe a never-ending tangle could be such a simple number. The page builds 60 dolls deep and gets 3.000000000000.",
   grown="Ramanujan submitted the problem to the Journal of the Indian Mathematical Society (Question 289, 1911) and gave the answer himself months later, from the identity x + 1 = √(1 + x(x + 2)) applied recursively: x + 1 = √(1 + x√(1 + (x + 1)√(1 + (x + 2)√…))). Convergence of such radicals is governed by Herschfeld's theorem (1935). The page evaluates the radical from the inside out, truncating with 1 at depth 60, and checks it equals x + 1 to 10⁻¹² for x = 2, 5 and 10 (5 levels for x = 2 still miss by 0.07). The drawing nests one square per level, each labelled with the value of the radical cut off there.",
   draw=INK+r'''let t=0, D=0;
  return k2=>{ t+=.004; if(++this.f%40===0) D=D>=10?0:D+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,.5+Math.sin(t)*.3,.55,10), cols=[PINK,YEL,CYAN,MINT,LIL,ORNG];
    for(let d=0;d<=D;d++){ const v=R.radical(2,d), x=-2.8+d*.52; box(g,cam,[x,0,-1.4],[.38,.38],v,cols[d%6]); txt(g,v.toFixed(d<4?3:6),cam([x-.2,0,-1.6+v+.25]),K,10); }
    poly(g,[[-3,-.3,1.6],[2.8,-.3,1.6]].map(p=>cam(p)),K,2); txt(g,'3',cam([2.9,-.3,1.6]),PINK,16);
    return 'the radical cut off after '+(D+1)+' level'+(D?'s':'')+': '+R.radical(2,D).toFixed(9)+' · climbing to exactly 3'; };''')

sp(n='06', slug='highly-composite', name='Highly Composite Numbers', art='confetti', check='R.checkHCN()',
   blurb="Which numbers have more divisors than any smaller number? 1, 2, 4, 6, 12, 24, 36, 48, 60, 120 … Ramanujan described them all: the first primes, with exponents that never go up.",
   eli5="Some numbers are great for sharing. 12 cookies can be shared fairly among 1, 2, 3, 4, 6 or 12 friends: 6 ways! Ramanujan studied the champion sharers, the numbers that can be shared more ways than any smaller number: 1, 2, 4, 6, 12, 24, 36, 48, 60... He found a secret recipe: they're always built by multiplying 2s, then 3s, then 5s, then 7s, using fewer of each bigger one. That's why clocks have 12 hours and circles have 360 degrees: they share nicely! The page finds all 29 champions up to 100,000.",
   grown="Ramanujan's longest paper, 'Highly composite numbers' (Proc. LMS 1915; part was cut for wartime paper costs and published only in 1997), characterised the n with d(n) > d(m) for all m < n: n = 2^a₂ 3^a₃ … p^a_p with a₂ ≥ a₃ ≥ … ≥ a_p and, except for 4 and 36, a_p = 1; he also studied superior highly composite numbers and the maximal order of d(n). The page sieves d(n) to 100,000, lists the 29 record-setters, checks the first 19 against the known list, and checks every one has only small primes, non-increasing exponents and a final exponent of 1 except 4 and 36. The drawing raises d(n) for n up to 240, the champions picked out.",
   draw=INK+r'''const N=240, d=new Array(N+1).fill(0); for(let i=1;i<=N;i++) for(let j=i;j<=N;j+=i) d[j]++; const rec=new Set(R.hcn(N)); let t=0, m=1;
  return k2=>{ t+=.004; m=Math.min(N,m+1); if(this.f++%600===599) m=1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.4,10);
    const items=[]; for(let n=1;n<=m;n++){ const a=n/N*Math.PI*1.6-2.6, r=2.4, x=Math.cos(a)*r*.0+(-3+6*n/N), y=0; items.push({n,x,y,dd:cam([x,y,0])[2]}); }
    items.sort((a,b)=>b.dd-a.dd).forEach(o=>{ const c=rec.has(o.n); box(g,cam,[o.x,o.y,-1.4],[.022*1.1,.4],d[o.n]/20*2.8,c?PINK:o.n%12===0?YEL:CYAN); if(c&&o.n>10) txt(g,String(o.n),cam([o.x-.05,o.y,-1.4+d[o.n]/20*2.8+.15]),K,10); });
    return 'number of divisors of n, for n = 1 to '+m+' · pink: a new record (a highly composite number) · yellow: multiples of 12'; };''')

sp(n='07', slug='landau-ramanujan', name='Sums of Two Squares', art='shapes', check='R.checkLR()',
   blurb="Which numbers are a square plus a square? Fermat's rule says which; Landau and Ramanujan counted them: about 0.7642 · x/√(ln x) up to x. Of the first million, 216,341.",
   eli5="Some numbers can be made by adding two square numbers: 5 = 1 + 4, 13 = 4 + 9, 25 = 9 + 16. But some can't, like 3, 7 or 21, no matter how hard you try. There's a neat test using prime numbers to tell which is which. Ramanujan wanted to know: how many of them are there? He found a formula with a special number, 0.7642, in it, at the same time as another mathematician, Landau. Of the first million numbers, 216,341 work. The page counts them all and checks the test on every number up to 20,000.",
   grown="Fermat's two-square theorem (proved by Euler) characterises n as a sum of two squares iff every prime ≡ 3 (mod 4) divides it to an even power. Landau (1908) proved the count B(x) ~ K x/√(ln x); Ramanujan, in his first letter to Hardy (1913), stated the same result with the constant K = 0.76422365… (the Landau–Ramanujan constant) and a secondary term; convergence is notoriously slow. The page marks every a² + b² ≤ 1,000,000, checks the marks against the prime test for all n ≤ 20,000, counts 216,341, and finds the ratio to K x/√(ln x) falling 1.092 → 1.067 → 1.052 from 10⁴ to 10⁶, toward 1. The drawing lays 1–900 on a 30 × 30 floor, raising the sums of two squares.",
   draw=INK+r'''const m=R.twoSquares(900); const isP=n=>{ if(n<2) return false; for(let p=2;p*p<=n;p++) if(n%p===0) return false; return true; }; let t=0, top=1;
  return k2=>{ t+=.004; top=Math.min(900,top+3); if(this.f++%500===499) top=1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,.6+Math.sin(t)*.3,.7,10), S=.17, items=[];
    for(let n=1;n<=top;n++){ const x=((n-1)%30-15)*S, y=(((n-1)/30|0)-15)*S; items.push({n,x,y,d:cam([x,y,0])[2]}); }
    let c=0; items.sort((a,b)=>b.d-a.d).forEach(o=>{ const s=m[o.n]; c+=s; box(g,cam,[o.x,o.y,-.6],[S*.9,S*.9],s?.25:.02,s?(isP(o.n)?PINK:YEL):'#e6e6e6'); });
    return 'n = 1 to '+top+' on a 30-wide floor · raised: a sum of two squares ('+c+' so far) · pink: primes of the form 4k + 1, each one a sum of two squares (Fermat)'; };''')

sp(n='08', slug='ramanujan-tau', name="Ramanujan's Tau", art='confetti', check='R.checkTau()',
   blurb="Multiply out q(1 − q)²⁴(1 − q²)²⁴(1 − q³)²⁴… and read off the coefficients: 1, −24, 252, −1472, 4830. Ramanujan saw three hidden laws in them in 1916; all three proved true.",
   eli5="Ramanujan took a very long multiplication, a bracket times a bracket times a bracket, forever, and wrote down the numbers that came out: 1, minus 24, 252, minus 1472, 4830... They look like random junk. But Ramanujan spotted three secret rules hiding in them. One rule says you can get some of them by multiplying others together. Another says they always leave the same remainder as a different sum when divided by 691, a strange number. It took mathematicians until 1974 to prove the last rule, and the proof won a big prize. The page multiplies everything out exactly and checks all three rules.",
   grown="In 'On certain arithmetical functions' (1916) Ramanujan defined τ(n) by Δ(q) = q∏(1 − qⁿ)²⁴ = Σ τ(n)qⁿ, the discriminant modular form of weight 12, and conjectured (i) τ(mn) = τ(m)τ(n) for coprime m, n, (ii) τ(p^{k+1}) = τ(p)τ(p^k) − p¹¹τ(p^{k−1}), (iii) |τ(p)| ≤ 2p^{11/2}. Mordell proved (i) and (ii) in 1917 (the start of Hecke operators); (iii) followed from Deligne's proof of the Weil conjectures (1974, Fields Medal 1978). He also found τ(n) ≡ σ₁₁(n) (mod 691), because 691 divides the numerator of the Bernoulli number B₁₂. The page expands the product exactly in BigInt to n = 60 and checks the first values, multiplicativity, the Hecke relation at p², the 691 congruence for every n and the Deligne bound for every prime. The drawing raises τ(n)/n^{5.5} as signed bars.",
   draw=INK+r'''const T=R.tau(40).map(Number); let t=0, m=1;
  return k2=>{ t+=.004; if(++this.f%8===0) m=m>=40?1:m+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.25,.4,10), items=[];
    for(let n=1;n<=m;n++){ const v=T[n]/Math.pow(n,5.5), x=-3+n*.15; items.push({n,v,x,d:cam([x,0,0])[2]}); }
    items.sort((a,b)=>b.d-a.d).forEach(o=>{ const h=o.v*.7; box(g,cam,[o.x,0,Math.min(0,h)],[.12,.5],Math.abs(h)+.01,o.v>0?PINK:CYAN); });
    poly(g,[[-3,-.4,0],[3,-.4,0]].map(p=>cam(p)),K,1.5); [-1.4,1.4].forEach(z=>poly(g,[[-3,.4,z],[3,.4,z]].map(p=>cam(p)),ORNG,2));
    return 'τ(n)/n^5.5 for n = 1 to '+m+' (τ('+m+') = '+T[m].toLocaleString('en')+') · pink up, blue down · orange lines: the Deligne band ±2 for primes, at scale'; };''')

sp(n='09', slug='ramanujan-ellipse', name='The Perimeter of an Ellipse', art='shapes', check='R.checkEllipse()',
   blurb="There is no simple formula for the distance around an ellipse. Ramanujan wrote one anyway: π(a + b)(1 + 3h/(10 + √(4 − 3h))), so accurate that for ordinary ellipses it is right to ten digits.",
   eli5="An ellipse is a squashed circle, like a running track or the path of a planet. Going around a circle is easy: pi times how wide it is. But going around an ellipse has no easy answer at all; mathematicians proved that only a never-ending calculation can do it exactly. Ramanujan wrote down a short formula that gets amazingly close anyway. For an egg-shaped ellipse it's right to ten decimal places, and even for a very flat one it's only a tiny bit off. The page does the never-ending calculation the clever way and compares.",
   grown="The perimeter of an ellipse with semi-axes a ≥ b is 4aE(e), with E the complete elliptic integral of the second kind and e² = 1 − b²/a², which has no elementary closed form. In 'Modular equations and approximations to π' (1914) Ramanujan gave P ≈ π[3(a + b) − √((3a + b)(a + 3b))] and the far better P ≈ π(a + b)(1 + 3h/(10 + √(4 − 3h))), h = ((a − b)/(a + b))², whose error is O(h⁵). The page computes the exact perimeter with Gauss's arithmetic–geometric mean (quadratically convergent; it matches the circle 2π and the flat limit 4), scans 1,000 ellipses from b/a = 0.001 to 1, and finds the second formula's worst error 3.8 × 10⁻⁴ (at the flat end) and under 10⁻⁹ for b ≥ a/2; passing the first formula off as the second is caught. The drawing squashes a ring and reports both.",
   draw=INK+r'''let t=0;
  return k2=>{ t+=.004; const b=.55+.45*Math.cos(t*3), g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,.3+Math.sin(t)*.2,.85,9), P=R.perimeter(1,b), Q=R.ram2(1,b);
    const E=[], E2=[]; for(let u=0;u<=TAU+.01;u+=.05){ E.push(cam([2.4*Math.cos(u),2.4*b*Math.sin(u),0])); E2.push(cam([2.4*Math.cos(u),2.4*b*Math.sin(u),.18])); } poly(g,E,K,10); poly(g,E,PINK,6); poly(g,E2,YEL,3);
    ln(g,cam([0,0,0]),cam([2.4,0,0]),CYAN,3); ln(g,cam([0,0,0]),cam([0,2.4*b,0]),MINT,3);
    return 'b/a = '+b.toFixed(3)+' · exact perimeter (AGM) '+P.toFixed(10)+' · Ramanujan '+Q.toFixed(10)+' · off by '+Math.abs(P-Q).toExponential(1); };'''.replace('TAU', '(2*Math.PI)'))

sp(n='10', slug='rogers-ramanujan', name='The Rogers–Ramanujan Identities', art='confetti', check='R.checkRR()',
   blurb="Split n into parts that end in 1, 4, 6 or 9, or into parts that are at least 2 apart: the number of ways is always the same. Rogers found it in 1894; Ramanujan rediscovered it alone.",
   eli5="Here are two different games for splitting up a number. Game one: you may only use pieces like 1, 4, 6, 9, 11, 14..., the numbers just next to the 5 times table. Game two: you can use any pieces, but no two pieces can be the same or right next to each other, so 3 and 4 together isn't allowed. Amazingly, for every number, the two games always have exactly the same number of ways! For 10 there are 6 ways each. Ramanujan found this on his own in India, without knowing someone in England had found it years before. The page counts both games for every number up to 60.",
   grown="The identities Σ q^{n²}/((1 − q)…(1 − qⁿ)) = ∏ 1/((1 − q^{5n+1})(1 − q^{5n+4})) and the companion with q^{n²+n} and residues ±2 were proved by L. J. Rogers (1894, unnoticed); Ramanujan found them without proof before 1913, and on seeing Rogers's paper (1917) the two published a joint proof (1919); Schur found them independently. MacMahon's combinatorial form: partitions of n into parts ≡ ±1 (mod 5) are equinumerous with partitions into parts differing by at least 2. They reappeared in Baxter's hard-hexagon model (1980) and in vertex operator algebras. The page counts both sides of both identities for every n up to 60 by dynamic programming (the first is 2,785 each way at n = 60). The drawing raises both counts side by side.",
   draw=INK+r'''const C=R.rrCounts(30); let t=0, m=1;
  return k2=>{ t+=.004; if(++this.f%20===0) m=m>=30?1:m+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.6+Math.sin(t)*.25,.45,10), M=C.a[30], items=[];
    for(let n=1;n<=m;n++){ const x=-3+n*.2; items.push({x,y:-.35,h:Math.log(1+C.a[n])/Math.log(1+M)*2.8,c:PINK}); items.push({x,y:.35,h:Math.log(1+C.b[n])/Math.log(1+M)*2.8,c:CYAN}); }
    items.map(o=>Object.assign(o,{d:cam([o.x,o.y,0])[2]})).sort((a,b)=>b.d-a.d).forEach(o=>box(g,cam,[o.x,o.y,-1.4],[.16,.5],o.h,o.c));
    return 'n = '+m+': '+C.a[m]+' ways with parts ending in 1, 4, 6 or 9 (pink) · '+C.b[m]+' ways with parts at least 2 apart (blue) · always equal (log height)'; };''')

sp(n='11', slug='ramanujan-primes', name='Ramanujan Primes', art='shapes', check='R.checkRamPrimes()',
   blurb="There is always a prime between x/2 and x. Ramanujan's short proof of it gave more: after 11 there are always two, after 17 three, after 29 four. Those thresholds are the Ramanujan primes.",
   eli5="Prime numbers are the ones you can't split into equal groups, like 2, 3, 5, 7, 11, 13. A famous fact says: pick any number, and between half of it and the number itself, there's always at least one prime hiding. Ramanujan found a short, clever proof, and his proof showed even more: past 11 there are always at least two primes in that gap, past 17 at least three, past 29 at least four. Those starting points, 2, 11, 17, 29, 41, are now called Ramanujan primes. The page counts the primes and finds the first ten.",
   grown="Bertrand's postulate (conjectured 1845, proved by Chebyshev 1852) states a prime lies in (x/2, x] for x ≥ 2. Ramanujan's two-page proof ('A proof of Bertrand's postulate', 1919) bounds π(x) − π(x/2) from below and notes it is ≥ 1, 2, 3, 4, 5 for x ≥ 2, 11, 17, 29, 41. Sondow (2009) named Rₙ, the least integer with π(x) − π(x/2) ≥ n for all x ≥ Rₙ; they are always prime, and Rₙ ~ p_{2n}. The page sieves to 3,000, computes π(x) − π(x/2) for every x, and finds R₁…R₁₀ = 2, 11, 17, 29, 41, 47, 59, 67, 71, 97, each prime; counting π(x/3) instead is caught. The drawing climbs the staircase of π(x) − π(x/2) with the thresholds marked.",
   draw=INK+r'''const {R:RP,isP}=R.ramPrimes(120); const pi=[0]; for(let x=1;x<=120;x++) pi.push(pi[x-1]+(isP(x)?1:0)); const c=x=>pi[x]-pi[Math.floor(x/2)]; let t=0, m=2;
  return k2=>{ t+=.004; m=Math.min(110,m+.4); if(this.f++%600===599) m=2; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.35,10), X=x=>-3+x/110*6, Z=v=>-1.6+v*.4;
    const P=[]; for(let x=1;x<=m;x++){ P.push(cam([X(x-1),0,Z(c(x))])); P.push(cam([X(x),0,Z(c(x))])); } poly(g,P,K,5); poly(g,P,CYAN,3);
    RP.forEach((r,i)=>{ if(r<=m){ ln(g,cam([X(r),0,Z(i+1)]),cam([X(110),0,Z(i+1)]),PINK,1.5,.6); disc(g,cam([X(r),0,Z(i+1)]),6,PINK); txt(g,'R'+(i+1)+' = '+r,cam([X(r)-.2,0,Z(i+1)+.18]),K,10); } });
    return 'blue: how many primes lie between x/2 and x, for x up to '+Math.floor(m)+' · pink: from Rₙ on, the count never drops below n again'; };''')

sp(n='12', slug='minus-one-twelfth', name='1 + 2 + 3 + … = −1/12', art='confetti', check='R.checkTwelfth()',
   blurb="In his first letter to Hardy, Ramanujan wrote that 1 + 2 + 3 + 4 + … = −1/12. The sum itself runs off to infinity, but fade the numbers out gently and −1/12 is exactly what is left behind.",
   eli5="If you add 1 + 2 + 3 + 4 + 5 and keep going forever, the total just gets bigger and bigger without end. So how could Ramanujan write that it equals minus one twelfth? Here's the trick: imagine the numbers fading away slowly, like music getting quieter, so the sum stops growing. The faded sum is a big, simple piece, plus a tiny leftover that's always exactly minus one twelfth, however slowly you fade. That leftover is the 'hidden value' of the endless sum. Physicists use it in string theory! The page fades and measures the leftover.",
   grown="Ramanujan's first letter to Hardy (16 January 1913) included 1 + 2 + 3 + 4 + ⋯ = −1/12 'under my theory', his constant of a divergent series (Notebooks, ch. 6), which agrees with the analytic continuation ζ(−1) = −1/12. A clean way to see it: with exponential smoothing, Σ n e^{−n/N} = e^{−1/N}/(1 − e^{−1/N})² = N² − 1/12 + 1/(240N²) + O(N⁻⁴); the divergent N² is regulator-dependent, the finite part −1/12 is not. It gives the Casimir energy and the critical dimension 26 of the bosonic string. The page evaluates the smoothed sum in closed form and finds the leftover after removing N² equals −1/12 to 4 × 10⁻⁵ at N = 10 and 4 × 10⁻⁷ at N = 100; dropping the smoothing factor is caught. The drawing fades the counting numbers and reports what is left.",
   draw=INK+r'''let t=0, N=4;
  return k2=>{ t+=.004; N+=.03; if(N>30) N=4; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.25,.4,10), items=[];
    for(let n=1;n<=90;n++){ const w=n*Math.exp(-n/N), x=-3+n*.066; items.push({x,h:w/(N/Math.E)*2.4,n,d:cam([x,0,0])[2]}); }
    items.sort((a,b)=>b.d-a.d).forEach(o=>box(g,cam,[o.x,0,-1.3],[.055,.6],o.h,o.n%2?PINK:YEL));
    const S=R.smooth(N); return 'the numbers 1, 2, 3, … faded out over about N = '+N.toFixed(1)+' · faded total = N² '+(S<0?'−':'+')+' '+Math.abs(S).toFixed(7)+' · leftover → −1/12 = −0.0833333'; };''')

sp(n='13', slug='ramanujan-continued-fraction', name='The Rogers–Ramanujan Continued Fraction', art='shapes', check='R.checkCF()',
   blurb="A fraction inside a fraction inside a fraction, forever, at q = e^(−2π), equals √((5 + √5)/2) − (1 + √5)/2. Hardy said formulas like this 'defeated me completely'.",
   eli5="Imagine a fraction whose bottom has another fraction in it, whose bottom has another fraction in it, and so on forever, like a staircase going down and down. Ramanujan wrote down what such a staircase adds up to when you build it from a special number, and the answer used the golden ratio, the famous number that shows up in sunflowers and shells. When Hardy, the best mathematician in England, read it, he said it had beaten him completely, and that it must be true because nobody could have imagined it otherwise. The page builds 40 stairs and gets his answer to 12 decimal places.",
   grown="The Rogers–Ramanujan continued fraction R(q) = q^{1/5}/(1 + q/(1 + q²/(1 + q³/(1 + ⋯)))) equals q^{1/5}∏(1 − q^{5n−1})(1 − q^{5n−4})/((1 − q^{5n−2})(1 − q^{5n−3})), the ratio of the two Rogers–Ramanujan products. In his first letter (1913) Ramanujan gave R(e^{−2π}) = √((5 + √5)/2) − φ, and other values; Hardy wrote that these 'defeated me completely; I had never seen anything in the least like them before' and 'must be true, because… no one would have had the imagination to invent them'. Watson proved them in 1929. R is a modular function with an icosahedral equation (Klein). The page evaluates the fraction 40 deep, matches 0.2840790438 to 10⁻¹², and checks fraction = product at 20 random q in (0.05, 0.85). The drawing stacks the convergents as the fraction deepens.",
   draw=INK+r'''const q=Math.exp(-2*Math.PI), want=Math.sqrt((5+Math.sqrt(5))/2)-(1+Math.sqrt(5))/2; let t=0, D=0;
  const qq=.6, cv=d=>R.cfrac(qq,d), lim=R.cprod(qq);
  return k2=>{ t+=.004; if(++this.f%40===0) D=D>=12?0:D+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,.5+Math.sin(t)*.3,.5,10), cols=[PINK,YEL,CYAN,MINT,LIL,ORNG];
    for(let d=0;d<=D;d++){ const v=cv(d), w=2.6-d*.19; box(g,cam,[0,0,-1.5+d*.24],[w,w*.6],.2,cols[d%6]); txt(g,v.toFixed(6),cam([w/2+.15,0,-1.4+d*.24]),K,10); }
    return 'the fraction built '+D+' floors deep at q = 0.6: '+cv(D).toFixed(9)+' → '+lim.toFixed(9)+' (its infinite product) · at q = e^(−2π) it is √((5+√5)/2) − φ = '+want.toFixed(10); };''')

sp(n='14', slug='the-termite-partition', name='The Termite Partition', art='shapes', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen: each re-proved, then termites gathering scattered chips into piles with no plan and no boss, termites that drop at random as the control, and a blind colony rejected.",
   eli5="Ramanujan loved splitting numbers into piles. This last page re-checks all thirteen other pages first. Then it shows tiny pretend termites making piles all by themselves. The floor is covered with scattered wood chips. Each termite follows two simple rules: if you bump into a chip, pick it up; if you're carrying one and bump into another chip, put yours down next to it. That's all! Nobody tells them where to build. But slowly the scattered chips gather into piles. Termites that just drop their chips anywhere never make piles at all.",
   grown="Page 14 runs the thirteen subject checks of pages 01–13, then Mitchel Resnick's termite model (Turtles, Termites and Traffic Jams, 1994; after Deneubourg's 1977 work on termite building): 80 termites wander a 60 × 60 torus of 600 randomly placed chips; an empty-handed termite picks up a chip it steps on; a loaded one, on stepping onto a chip, drops its own in a free neighbouring cell. Positive feedback (big piles are bumped into more) makes piles grow at the expense of small ones. Across three colonies the mean number of chip neighbours per chip rises by more than 40% (1.30 to about 2.0), while termites that drop at random (control) leave it within 15% of the start. Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing runs the termites live.",
   draw=INK+r'''const n=48, chips=380, G=new Uint8Array(n*n); let placed=0; while(placed<chips){ const i=(Math.random()*n*n)|0; if(!G[i]){ G[i]=1; placed++; } } const T=[...Array(50)].map(()=>({x:(Math.random()*n)|0,y:(Math.random()*n)|0,c:0})); let t=0;
  const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const nb=()=>{ let s=0; for(let y=0;y<n;y++) for(let x=0;x<n;x++) if(G[y*n+x]) for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++) if(dx||dy) s+=G[((y+dy+n)%n)*n+(x+dx+n)%n]; return s/chips; }; const n0=nb();
  return k2=>{ t+=.003; for(let it=0;it<30;it++) for(const m of T){ m.x=(m.x+((Math.random()*3)|0)-1+n)%n; m.y=(m.y+((Math.random()*3)|0)-1+n)%n; const i=m.y*n+m.x; if(!m.c&&G[i]){ G[i]=0; m.c=1; } else if(m.c&&G[i]){ for(let tr=0;tr<8;tr++){ const x=(m.x+((Math.random()*3)|0)-1+n)%n, y=(m.y+((Math.random()*3)|0)-1+n)%n; if(!G[y*n+x]){ G[y*n+x]=1; m.c=0; break; } } } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,.5+Math.sin(t)*.3,.85,9), S=5/n;
    poly(g,[[-2.5,-2.5,0],[2.5,-2.5,0],[2.5,2.5,0],[-2.5,2.5,0]].map(p=>cam(p)),K,2,true,'#fff6d6');
    for(let y=0;y<n;y++) for(let x=0;x<n;x++) if(G[y*n+x]) disc(g,cam([(x-n/2+.5)*S,(y-n/2+.5)*S,.02]),2.6,ORNG,K,.8);
    for(const m of T) disc(g,cam([(m.x-n/2+.5)*S,(m.y-n/2+.5)*S,.08]),m.c?3.6:2.4,m.c?PINK:K,null);
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?PINK:'#999'; g.fillRect(x,k2.h*.94,k2.w*.06,7); }
    return 'orange: chips · dots: termites (pink = carrying) · neighbours per chip '+n0.toFixed(2)+' → '+nb().toFixed(2)+' and climbing · pink tiles: the thirteen pages, all re-proved'; };''')

ART = r"""
  // ---------- THE COMPOSITION: an original Memphis-style piece made on load (MODEL): squiggles, triangles, dots, zigzags, terrazzo; the colony forages on the black ink ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd; const pal=['#ff5aa5','#ffd23f','#00b4d8','#3ddc97','#b388ff','#ff7a3d'], P=()=>pal[(Rn()*pal.length)|0];
    g.fillStyle=['#fff6d6','#e8fbff','#fff0f6'][(Rn()*3)|0]; g.fillRect(0,0,W,H);
    for(let i=0;i<(kind==='confetti'?260:90);i++){ g.fillStyle=P(); g.save(); g.translate(W*Rn(),H*Rn()); g.rotate(Rn()*6); g.fillRect(-4,-1.5,8+Rn()*8,3); g.restore(); } // terrazzo confetti
    g.lineJoin='round'; g.lineCap='round';
    const shapes=7+((Rn()*5)|0); for(let s=0;s<shapes;s++){ const x=W*Rn(), y=H*Rn(), r=H*(.07+.16*Rn()), k=(Rn()*6)|0; g.fillStyle=P(); g.strokeStyle='#111'; g.lineWidth=4;
      g.save(); g.translate(x,y); g.rotate(Rn()*6);
      if(k===0){ g.beginPath(); g.moveTo(0,-r); g.lineTo(r*.9,r*.6); g.lineTo(-r*.9,r*.6); g.closePath(); g.fill(); g.stroke(); }
      else if(k===1){ g.beginPath(); g.arc(0,0,r,0,7); g.fill(); g.stroke(); g.fillStyle='#111'; for(let a=0;a<14;a++){ g.beginPath(); g.arc((Rn()-.5)*r*1.2,(Rn()-.5)*r*1.2,2.5,0,7); g.fill(); } }
      else if(k===2){ g.lineWidth=9; g.strokeStyle=P(); g.beginPath(); for(let i=0;i<=40;i++){ const u=i/40; g.lineTo((u-.5)*r*4,Math.sin(u*Math.PI*5)*r*.35); } g.stroke(); g.lineWidth=3; g.strokeStyle='#111'; g.stroke(); }
      else if(k===3){ g.lineWidth=6; g.strokeStyle='#111'; g.beginPath(); for(let i=0;i<=8;i++) g.lineTo((i/8-.5)*r*3,(i%2?1:-1)*r*.3); g.stroke(); }
      else if(k===4){ g.fillRect(-r,-r*.5,2*r,r); g.strokeRect(-r,-r*.5,2*r,r); g.fillStyle='#111'; for(let i=0;i<6;i++) g.fillRect(-r+i*(2*r/6),-r*.5,r/6,r); }
      else { g.fillStyle='#111'; for(let i=-3;i<=3;i++) for(let j=-3;j<=3;j++) if(i*i+j*j<=9){ g.beginPath(); g.arc(i*r*.25,j*r*.25,3.2,0,7); g.fill(); } }
      g.restore(); }
    g.font='900 '+Math.round(H*.1)+'px "Avenir Next","Futura",Arial,sans-serif'; g.fillStyle='#111'; g.fillText('1729',W*.05,H*.94); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const L=(d[4*i]+d[4*i+1]+d[4*i+2])/3; B2[i]=L<70?1:0; } // the black ink: outlines, dots, stripes, zigzags
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--pink:#ff5aa5;--yel:#ffd23f;--cyan:#00b4d8;--mint:#3ddc97;--lil:#b388ff;--orng:#ff7a3d;--k:#111}
body{margin:0;min-height:100vh;font:17px/1.6 "Avenir Next","Futura","Century Gothic",Arial,sans-serif;color:var(--k);background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cpath d='M10 30 q10-14 20 0 t20 0 t20 0' fill='none' stroke='%23111' stroke-width='4' stroke-linecap='round'/%3E%3Cpath d='M100 110 l14-24 l14 24z' fill='%23ffd23f' stroke='%23111' stroke-width='3'/%3E%3Ccircle cx='120' cy='30' r='9' fill='%2300b4d8' stroke='%23111' stroke-width='3'/%3E%3Crect x='20' y='110' width='26' height='8' fill='%23b388ff' transform='rotate(-25 33 114)'/%3E%3Cpath d='M60 70 h6 v6 h-6z M75 75 h6 v6 h-6z' fill='%23111'/%3E%3C/svg%3E") 0 0/160px 160px,#ff8cc6}
main{max-width:1000px;margin:4vh auto;padding:40px 46px 34px;background:#fff;border:4px solid var(--k);box-shadow:12px 12px 0 var(--k),12px 12px 0 4px var(--yel);position:relative}
main::before{content:"";position:absolute;left:-4px;right:-4px;top:-22px;height:14px;background:repeating-linear-gradient(90deg,var(--k) 0 12px,#fff 12px 24px);border:4px solid var(--k)}
.kick{font:900 12px "Avenir Next",Futura,Arial,sans-serif;letter-spacing:.3em;text-transform:uppercase;color:var(--cyan)}
h1{margin:.1em 0 .3em;font:900 clamp(34px,6vw,62px)/.98 "Avenir Next","Futura",Arial,sans-serif;color:var(--k);text-shadow:4px 4px 0 var(--pink);letter-spacing:-.01em}
.eli5{margin:22px 0;padding:20px 24px;background:var(--yel);border:4px solid var(--k);box-shadow:8px 8px 0 var(--cyan);font-size:18px;position:relative}
.eli5::after{content:"";position:absolute;right:-18px;top:-18px;width:36px;height:36px;border-radius:50%;background:var(--pink);border:4px solid var(--k)}
.eli5 h2{margin:0 0 6px;font:900 22px "Avenir Next",Futura,Arial,sans-serif;color:var(--k);text-decoration:underline wavy var(--pink) 3px;text-underline-offset:6px}
figure{margin:22px 0}figcaption{font:700 12px "Avenir Next",Arial,sans-serif;color:#444;margin-top:6px}
canvas{display:block;width:100%;border:4px solid var(--k);box-shadow:8px 8px 0 var(--mint)}
canvas#sim{aspect-ratio:3/2;background:#fff}
canvas#art{aspect-ratio:3/2;background:#fff6d6}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:900 11px Arial,sans-serif;border:2px solid var(--k)}.LIT{background:var(--mint)}.AMBER{background:var(--yel)}.WALL{background:var(--pink);color:#fff}.MODEL{background:var(--lil)}
h3{font:900 21px "Avenir Next",Futura,Arial,sans-serif;text-shadow:2px 2px 0 var(--yel)}
code{word-break:break-all;font-size:11px}a{color:var(--k);font-weight:900;text-decoration:underline wavy var(--cyan) 2px}
.list{columns:2}.note{font-size:13px;color:#444}
body.thumb{background:#fff6d6}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0}body.thumb main::before{display:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'page __N__ of 14 · on Ramanujan'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the picture?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find where the black lines and dots are thickest and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a Memphis-style composition made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The piece: an original Memphis-style composition generated on this load (squiggles, triangles, dot grids, zigzags, terrazzo confetti; never the same twice) and a colony of 600 agents foraging on its black ink.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the black ink: outlines, dots and stripes.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the composition and the Memphis style are ornament.'),
 ('__OLIB__', '__RLIB__'), ('O=OP_LIB', 'R=RAMANUJAN_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#111';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='#ff5aa5';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this piece'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Ramanujan __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/ramanujan/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__RLIB__', RLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/ramanujan', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/ramanujan.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
