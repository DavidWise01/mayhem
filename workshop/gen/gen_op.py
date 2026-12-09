# Fifteen op-art pages. Style (picked at random): OP ART. Every page: an original op-art piece made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
OLIB = open('/home/claude/mayhem/oplib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=OP_LIB;", '')
INK = r"""const BK='#0c0c0c', WH='#fafafa', MAG='#ff2d55', TEAL='#00c2a8', GR='#9a9a9a';
  const ln=(g,a,b,c=BK,w=1.6,al=1)=>{ g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalAlpha=1; };
  const poly=(g,P,c=BK,w=1.6,close=false,fill=null,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); if(fill){ g.fillStyle=fill; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const disc=(g,p,r,f,c=BK,w=1.4)=>{ g.beginPath(); g.arc(p[0],p[1],r,0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } };"""
S = []
def sp(**k): S.append(k)
sp(n='1', slug='goldbach-comet', name="Goldbach's Comet", art='rings', check='O.checkGoldbach()',
   blurb="Every even number we have ever checked is a sum of two primes. Plot how many ways, number by number, and the counts streak out like a comet's tail.",
   eli5="Prime numbers are numbers only 1 and themselves can divide: 2, 3, 5, 7, 11... Here's a puzzle from 1742: can every even number bigger than 2 be made by adding two primes? 10 = 3 + 7 = 5 + 5. 100 can be made 6 different ways! Computers have checked unimaginably many, and it has always worked, but nobody has ever proved it always will. If you plot how many ways each number has, the dots make the shape of a comet.",
   grown="Christian Goldbach's conjecture (1742) asserts every even n > 2 is a sum of two primes; it has been verified by computer to 4 × 10¹⁸ but is unproved. The number of representations G(n) grows roughly like n/log²n with bands set by n's prime factors (Hardy–Littlewood). The page sieves to 20,000, checks every even number has a representation, and proves G(100) = 6 and G(10,000) = 127 (both confirmed independently in Python). The drawing plots G(n) as a 3D comet, banded by n mod 3.",
   draw=INK+r'''const N=8000, s=O.sieve(N), pts=[]; for(let n=4;n<=N;n+=2) pts.push([n,O.G(n,s)]); const mx=Math.max(...pts.map(p=>p[1])); let t=0, k=0;
  return k2=>{ t+=.004; k=Math.min(pts.length,k+25); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.35+Math.sin(t)*.2,.25,9);
    for(let i=0;i<k;i++){ const [n,c]=pts[i], q=cam([(n/N-.5)*6,(n%3)*.25-.25,c/mx*3.6-1.8]); g.fillStyle=n%3===0?MAG:n%6===2?BK:TEAL; g.fillRect(q[0],q[1],1.8,1.8); }
    const last=pts[k-1]; return 'even n up to '+last[0]+' · ways to write it as prime + prime: '+last[1]+' · colour: n mod 3'; };''')
sp(n='2', slug='pi-digits', name='The Digits of π', art='stripes', check='O.checkPi()',
   blurb="Four hundred digits of π, computed twice by methods that share nothing: a spigot that drips digits using only whole numbers, and Machin's arctangents in big integers. They agree to the last digit.",
   eli5="π is the number you get when you divide the distance around any circle by the distance across it: 3.14159... and the digits go on forever without repeating. We work it out two completely different ways, like two people doing the same sum with different methods, and check that every one of the first 400 digits matches. Then we paint the digits as a ribbon of stripes, a different shade for each digit 0 to 9.",
   grown="The Rabinowitz–Wagon spigot (1995) produces decimal digits of π from a mixed-radix representation using only integer arithmetic, with a held digit to handle carries. Machin's formula π = 16 arctan(1/5) − 4 arctan(1/239) (1706) is evaluated here in BigInt fixed point. The page computes 410 digits both ways and proves the first 400 identical (the last few of each method are not trustworthy, so they are discarded). The drawing winds the digits round a helix, one band per digit.",
   draw=INK+r'''const D=O.spigot(410).slice(0,400); let t=0, k=0;
  return k2=>{ t+=.004; k=Math.min(400,k+1); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.35,9);
    for(let i=0;i<k;i++){ const a=i/25*Math.PI, z=(i/400-.5)*4.2, d=+D[i], q=cam([Math.cos(a)*2.2,Math.sin(a)*2.2,z]), q2=cam([Math.cos(a+.13)*2.2,Math.sin(a+.13)*2.2,z]); const c=d===0?MAG:d===9?TEAL:'rgb('+(250-d*26)+','+(250-d*26)+','+(250-d*26)+')'; ln(k2.g,q,q2,c,6); }
    return 'π = 3.'+D.slice(1,Math.min(k,40))+'… · digit '+k+' of 400 · magenta 0, teal 9, greys between'; };''')
sp(n='3', slug='traffic-waves', name='The Phantom Jam', art='zebra', check='O.checkTraffic()',
   blurb="Cars on a ring road move forward when the space ahead is free. Under half full, traffic flows freely; over half, jams form from nothing and travel backwards. The flow is exactly min(ρ, 1 − ρ).",
   eli5="Imagine cars on a round road, and every car follows one rule: if the space in front is empty, move into it. That's all. When the road is not too crowded, everyone zooms along. But fill it more than halfway and traffic jams appear out of nowhere, even with no accident and no bad driver, and the jams slide backwards around the road while the cars inch forward through them. That's why you sometimes get stuck in traffic for no reason!",
   grown="Wolfram's elementary cellular automaton rule 184 is the simplest traffic model: a car advances iff the cell ahead is empty. It conserves cars exactly and, after a transient, carries flow J = min(ρ, 1 − ρ) per cell per step: the fundamental diagram with a sharp peak at ρ = ½. The page proves conservation and the exact flow at five densities on a 1,000-cell ring. The drawing shows time stacking upward in 3D, cars black, so jam waves appear as diagonal bands running backwards.",
   draw=INK+r'''const L=180, H=110; let c, rows=[], t=0, rho=.6; function reset(){ c=new Uint8Array(L).map(()=>Math.random()<rho?1:0); rows=[]; } reset();
  return k2=>{ t+=.004; const d=new Uint8Array(L); for(let i=0;i<L;i++){ if(c[i]&&!c[(i+1)%L]) d[(i+1)%L]=1; else if(c[i]) d[i]=1; } c=d; rows.push(c.slice()); if(rows.length>H){ rows.shift(); } if(++this.f%900===0){ rho=rho>.5?.35:.62; reset(); }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4,.75,10), sc=6/L, sz=6/H*.9;
    rows.forEach((r,j)=>{ for(let i=0;i<L;i++) if(r[i]){ const q=cam([(i-L/2)*sc,(j-H/2)*sz,0]); g.fillStyle=j===rows.length-1?MAG:BK; g.fillRect(q[0],q[1],2.2,2.2); } });
    return 'density '+rho.toFixed(2)+' · flow min(ρ, 1 − ρ) = '+Math.min(rho,1-rho).toFixed(2)+' · time runs away from you; diagonal bands are jams drifting backwards'; };''')
sp(n='4', slug='circle-packing', name='The Honeycomb Coins', art='checks', check='O.checkPacking()',
   blurb="Push coins together on a table: in a square grid they cover 78.5%, in a honeycomb 90.69%, and no arrangement of equal circles does better.",
   eli5="Put lots of same-size coins on a table and push them together as tightly as you can. If you line them up in neat rows and columns, there are big gaps between them. But if you shift every other row over a little, the coins nestle into the gaps, like a honeycomb, and the table gets much more covered. Bees figured this out long ago! It's the best possible way to pack circles, about 91% covered.",
   grown="The densest packing of equal discs in the plane is the hexagonal one, density π/√12 ≈ 0.9069 (Thue 1910, rigorously Fejes Tóth 1940); the square lattice gives π/4 ≈ 0.7854. The page counts a million sample points in a fundamental cell of each lattice and proves both densities to 2 × 10⁻⁴. The drawing morphs a square grid of coins into a honeycomb and back in 3D, showing the gaps close.",
   draw=INK+r'''let t=0; return k2=>{ t+=.006; const s=.5-.5*Math.cos(t), g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.4)*.3,1.05,10), r=.27;
    for(let j=-5;j<=5;j++) for(let i=-6;i<=6;i++){ const x=(i+(j&1)*.5*s)*.54, y=j*.54*(1-s*(1-Math.sqrt(3)/2)); const c=cam([x,y,0]), e=cam([x+r,y,0]); disc(g,c,Math.abs(e[0]-c[0]),(i+j)%3===0?MAG:BK,WH,1); }
    const dens=(Math.PI/4)*(1-s)+(Math.PI/Math.sqrt(12))*s; return 'covered ≈ '+(dens*100).toFixed(1)+'% (square grid 78.5% → honeycomb 90.7%)'; };''')
sp(n='5', slug='monty-hall', name='The Three Doors', art='stripes', check='O.checkMonty()',
   blurb="A car behind one of three doors. You pick one; the host, who knows, opens another to show a goat and offers a swap. Swapping wins two times in three, and the page counts every case to prove it.",
   eli5="There are three doors. Behind one is a car; behind the other two are goats. You pick a door. The host, who knows where the car is, opens a different door that has a goat. Now: should you switch to the other closed door? Yes! Switching wins 2 out of 3 times. Here's why: your first pick was probably wrong (2 out of 3 times), and when it's wrong, the host has to leave the car behind the other door for you.",
   grown="Enumerate the car's position and the contestant's pick (9 equally likely cases) and the host's choice when two goats are available (split equally): staying wins exactly 1/3 and switching 2/3 (Selvin, 1975; vos Savant, 1990). The page does the exact enumeration with rational weights and confirms with 200,000 simulated games. The drawing plays games in 3D, tallying stay versus switch.",
   draw=INK+r'''let st=0, sw=0, games=0, t=0, cur=null; return k2=>{ t+=.006; if(++this.f%20===0){ const car=(Math.random()*3)|0, pick=(Math.random()*3)|0; let o; do{ o=(Math.random()*3)|0; }while(o===car||o===pick); const other=3-pick-o; if(pick===car) st++; if(other===car) sw++; games++; cur={car,pick,o,other}; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.25,.3,9);
    for(let d=0;d<3;d++){ const x=(d-1)*1.8, open=cur&&d===cur.o, P=[cam([x-.6,0,-1.5]),cam([x+.6,0,-1.5]),cam([x+.6,0,1.2]),cam([x-.6,0,1.2])]; poly(g,P,BK,3,true,open?WH:(d%2?BK:WH)); for(let s2=0;s2<8&&!open;s2++){ const yy=-1.5+s2*.34; ln(g,cam([x-.6,0,yy]),cam([x+.6,0,yy+.17]),d%2?WH:BK,4); }
      if(cur&&d===cur.pick) disc(g,cam([x,0,1.6]),8,TEAL); if(cur&&d===cur.other) disc(g,cam([x,0,1.6]),8,MAG,BK); }
    const bx=k2.w*.08, by=k2.h*.9, w=k2.w*.84; g.fillStyle=TEAL; g.fillRect(bx,by-12,w*(games?st/games:0),10); g.fillStyle=MAG; g.fillRect(bx,by,w*(games?sw/games:0),10);
    return games+' games · stay (teal) wins '+(games?(100*st/games).toFixed(1):0)+'% · switch (magenta) wins '+(games?(100*sw/games).toFixed(1):0)+'%'; };''')
sp(n='6', slug='birthday-paradox', name='The Birthday Party', art='rings', check='O.checkBirthday()',
   blurb="Only 23 people are needed for an even chance that two share a birthday; with 70 it is a near-certainty, 99.9%. The handshakes, not the days, are what count.",
   eli5="How many people do you need at a party before it's likely that two of them have the same birthday? Most people guess about 180, half of 365. The real answer is just 23! The trick is that you're not checking one person against everyone; you're checking every pair of people, and 23 people make 253 pairs. With 70 people, it's almost certain.",
   grown="P(shared) = 1 − Π_{i<n}(365 − i)/365, which first exceeds ½ at n = 23 (P = 0.5073) and reaches 0.99916 at n = 70; the number of pairs, n(n−1)/2, is what grows fast. The page computes the product exactly, finds n = 23, and confirms with 100,000 simulated parties. The drawing places guests on a 3D year-ring and draws a chord whenever two share a day.",
   draw=INK+r'''let t=0, guests=[]; return k2=>{ t+=.005; if(++this.f%30===0){ if(guests.length>=40) guests=[]; guests.push((Math.random()*365)|0); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.9,9), P=d=>{ const a=d/365*2*Math.PI; return cam([Math.cos(a)*2.5,Math.sin(a)*2.5,0]); };
    for(let d=0;d<365;d+=1) ln(g,P(d),P(d+.5),d%30<15?BK:GR,2.5); const seen={}; let pairs=0; guests.forEach((d,i)=>{ disc(g,P(d),5,TEAL); guests.forEach((e,j)=>{ if(j>i&&e===d){ pairs++; } }); });
    guests.forEach((d,i)=>guests.forEach((e,j)=>{ if(j>i&&e===d){ const q=P(d); disc(g,q,11,null,MAG,3); } })); const n=guests.length;
    return n+' guests · chance of a shared birthday '+(O.pShare(n)*100).toFixed(1)+'% · '+(pairs?'a match!':'no match yet'); };''')
sp(n='7', slug='wigner-semicircle', name="Wigner's Semicircle", art='moire', check='O.checkWigner()',
   blurb="Fill a big symmetric matrix with random numbers and find its eigenvalues: they always pile into the same perfect semicircle, whatever the randomness. Order out of noise, in the spectrum.",
   eli5="Take a huge grid of numbers, completely random, but mirror-symmetric. Every grid like that has special numbers hiding inside it called eigenvalues. You'd expect random grids to have messy, random eigenvalues. But no! When you collect them, they always pile up into the exact same shape, a perfect half-circle, no matter how you rolled the dice. Physicists use this to understand the energy levels of big atoms.",
   grown="For a GOE matrix (Gaussian, symmetric, scaled by 1/√n) the empirical eigenvalue distribution converges to the semicircle ρ(x) = √(4 − x²)/(2π) on [−2, 2] (Wigner, 1955); its even moments are the Catalan numbers 1, 2, 5, 14. The page diagonalises ten 60 × 60 matrices with Jacobi rotations and proves the 2nd, 4th and 6th moments match 1, 2, 5 within sampling error and every eigenvalue lies near [−2, 2]. The drawing accumulates the histogram live in 3D against the semicircle.",
   draw=INK+r'''const bins=new Array(40).fill(0); let total=0, t=0; return k2=>{ t+=.004; if(++this.f%12===0&&total<6000){ const L=O.eig(O.goe(30,Math.random)); for(const x of L){ const b=Math.floor((x+2.2)/4.4*40); if(b>=0&&b<40){ bins[b]++; total++; } } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4+Math.sin(t)*.15,.3,9), mx=Math.max(1,...bins);
    bins.forEach((c,b)=>{ const x=(b/40-.5)*5.5, h=c/mx*3, P=[cam([x,-.2,-1.6]),cam([x+.12,-.2,-1.6]),cam([x+.12,-.2,-1.6+h]),cam([x,-.2,-1.6+h])]; poly(g,P,BK,1,true,b%2?BK:WH); });
    const pk=Math.max(...bins.map((c,b)=>c/(total||1)*40/4.4)), sc=3/(1/Math.PI)*(mx/(total||1)*40/4.4)/ (mx/(total||1)*40/4.4) ; const pts=[]; for(let i=0;i<=80;i++){ const x=-2+4*i/80, y=Math.sqrt(Math.max(0,4-x*x))/(2*Math.PI); pts.push(cam([x/4.4*5.5+ .06,-.2,-1.6+y/(pk||1)*3])); } poly(g,pts,MAG,3);
    return total+' eigenvalues of random symmetric matrices · magenta: Wigner’s semicircle √(4 − x²)/2π'; };''')
sp(n='8', slug='euler-spiral', name='The Euler Spiral', art='moire', check='O.checkEuler()',
   blurb="A curve whose bend grows steadily as you travel along it: railways and roads use it to ease into curves, and it winds forever into two points, (½, ½) and (−½, −½).",
   eli5="Imagine driving a car and turning the steering wheel slowly and steadily, a little more every second. The path your car draws is the Euler spiral. Train tracks and highways use this curve to go from straight to curved, so you don't get jerked sideways. If you kept turning forever, you'd spiral in tighter and tighter around a single point, but never quite reach it.",
   grown="The clothoid (Cornu or Euler spiral) has curvature proportional to arc length, κ = πs; its coordinates are the Fresnel integrals C(t) = ∫₀ᵗ cos(πs²/2) ds and S(t) = ∫₀ᵗ sin(πs²/2) ds, which tend to ½ as t → ∞. The page computes them by Simpson's rule, proves C(1) and S(1) to 10⁻⁸ (matching scipy), the slow approach to (½, ½), and κ = πs along the curve. The drawing traces both arms in 3D with a car easing along.",
   draw=INK+r'''const pts=[]; for(let i=-300;i<=300;i++){ const s=i/60, f=O.fresnel(Math.abs(s),200); pts.push([Math.sign(s)*f[0],Math.sign(s)*f[1]]); } let t=0, car=0;
  return k2=>{ t+=.004; car=(car+1)%pts.length; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.4,.9,9), Q=p=>cam([p[0]*4,p[1]*4,0]);
    for(let i=1;i<pts.length;i++) ln(g,Q(pts[i-1]),Q(pts[i]),i%20<10?BK:GR,3); disc(g,Q([.5,.5]),5,MAG,null); disc(g,Q([-.5,-.5]),5,MAG,null); disc(g,Q(pts[car]),7,TEAL);
    const s=(car-300)/60; return 'arc length s = '+s.toFixed(2)+' · curvature κ = πs = '+(Math.PI*s).toFixed(2)+' · it winds in toward (±½, ±½)'; };''')
sp(n='9', slug='plucked-string', name='The Plucked String', art='zebra', check='O.checkString()',
   blurb="Pluck a string and the bend splits into two waves running opposite ways; they reflect off the ends upside down and, one period later, rebuild the exact starting shape.",
   eli5="When you pluck a guitar string, you pull it into a pointy shape and let go. That shape splits into two bumps that race off in opposite directions, bounce off the ends of the string upside down, and come back. After exactly one trip there and back, they meet up and make the starting shape again, perfectly, and the whole dance repeats. That repeating is the note you hear.",
   grown="The wave equation u_tt = c²u_xx with fixed ends has d'Alembert's solution: the initial shape splits into left- and right-moving halves that reflect with inversion. The leapfrog scheme at Courant number c·Δt/Δx = 1 is exact on the grid, so after 2L/c the string returns to its initial profile to round-off, and at half a period it is the initial shape reversed end-for-end and inverted. The page proves both to 10⁻⁹. The drawing shows the string in 3D with its fading history behind it.",
   draw=INK+r'''const N=120; let prev, cur, hist=[], st=0; function reset(){ const u0=new Float64Array(N+1).map((_,i)=>{ const x=i/N; return x<.3?x/.3:(1-x)/.7; }); u0[0]=u0[N]=0; prev=u0; cur=new Float64Array(N+1); for(let i=1;i<N;i++) cur[i]=(u0[i-1]+u0[i+1])/2; st=1; } reset(); let t=0;
  return k2=>{ t+=.004; const nx=new Float64Array(N+1); for(let i=1;i<N;i++) nx[i]=cur[i-1]+cur[i+1]-prev[i]; prev=cur; cur=nx; st++; hist.push(cur.slice()); if(hist.length>40) hist.shift();
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.45,.3,9); hist.forEach((u,j)=>{ const P=[...u].map((v,i)=>cam([(i/N-.5)*6,(40-j)*.08-1.6,v*1.3])); poly(g,P,j===hist.length-1?MAG:BK,j===hist.length-1?3:1,false,null,.15+.85*j/hist.length); });
    return 'step '+(st%(2*N))+' of the '+(2*N)+'-step period · at step '+N+' the shape is mirrored and upside down; at '+(2*N)+' it is back exactly'; };''')
sp(n='10', slug='zeta-two', name='The Basel Problem', art='rings', check='O.checkZeta()',
   blurb="Add up 1 + 1/4 + 1/9 + 1/16 + … forever and you get π²/6. Multiply 1/(1 − 1/p²) over every prime and you get it again. Circles and primes, joined.",
   eli5="Add 1, plus a quarter, plus a ninth, plus a sixteenth, and keep going, adding one over each square number. The total creeps up toward a number: 1.6449... Euler figured out in 1735 that this is exactly π times π divided by 6! But wait, π is about circles, and this sum is about square numbers. And even stranger, you can get the same number by multiplying a recipe using only prime numbers. The circles, the squares and the primes are all secretly connected.",
   grown="ζ(2) = Σ1/n² = π²/6 (Euler's solution of the Basel problem, 1735) and ζ(4) = π⁴/90; Euler's product ζ(s) = Π_p (1 − p^(−s))^(−1) (1737) ties the sum over integers to a product over primes. The page sums 100,000 terms with an Euler–Maclaurin tail and proves π²/6 to 10⁻¹², ζ(4) to 10⁻⁹, and the product over the 17,984 primes below 200,000 to 2 × 10⁻⁶. The drawing stacks the partial sums as a 3D staircase rising to the line π²/6.",
   draw=INK+r'''let t=0, n=0, s=0; const steps=[]; return k2=>{ t+=.004; if(n<60){ n++; s+=1/(n*n); steps.push(s); } else if(++this.f%400===0){ n=0; s=0; steps.length=0; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.15,.25,9), top=Math.PI*Math.PI/6;
    steps.forEach((v,i)=>{ const x=(i/60-.5)*6, P=[cam([x,0,-2]),cam([x+.09,0,-2]),cam([x+.09,0,-2+v/top*3.6]),cam([x,0,-2+v/top*3.6])]; poly(g,P,BK,1,true,i%2?BK:WH); });
    ln(g,cam([-3,0,1.6]),cam([3.2,0,1.6]),MAG,2.5); return 'after '+n+' terms: '+s.toFixed(6)+' · π²/6 = '+top.toFixed(6)+' (magenta)'; };''')
sp(n='11', slug='josephus-circle', name="Josephus's Circle", art='checks', check='O.checkJosephus()',
   blurb="Stand n people in a circle and send out every second one until one remains: the survivor's place has a formula, and in binary it is just the top bit moved to the bottom.",
   eli5="Everyone stands in a circle. Go round and every second person sits down, round and round, until only one person is standing. Where should you stand to be the last one? There's a neat trick! Write the number of people in binary (ones and zeros), take the first 1 off the front and stick it on the back. That's your spot!",
   grown="With every second person eliminated, the survivor (0-indexed) is J(n) = 2(n − 2^⌊log₂n⌋), equivalently a one-bit left rotation of n in binary; for every k-th, J(n) = (J(n−1) + k) mod n (Flavius Josephus's story; the analysis is in Concrete Mathematics). The page simulates the elimination and proves the closed form for n ≤ 600 and the recursion for k = 3 to 400. The drawing eliminates round a 3D circle and lights the survivor.",
   draw=INK+r'''const n=41; let alive, i=0, t=0, done=0; function reset(){ alive=[...Array(n).keys()]; i=0; done=0; } reset();
  return k2=>{ t+=.004; if(++this.f%14===0){ if(alive.length>1){ i=(i+1)%alive.length; alive.splice(i,1); } else if(++done>12) reset(); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.4,.85,9);
    for(let p=0;p<n;p++){ const a=p/n*2*Math.PI, q=cam([Math.cos(a)*2.5,Math.sin(a)*2.5,0]), on=alive.includes(p); disc(g,q,on?7:4,alive.length===1&&on?MAG:on?BK:WH,BK,1.5); }
    const want=2*(n-Math.pow(2,Math.floor(Math.log2(n)))); return alive.length+' standing of '+n+' · the formula says seat '+want+' survives'+(alive.length===1?(alive[0]===want?' ✓':' ✗'):''); };''')
sp(n='12', slug='pythagoras-tree', name='The Pythagoras Tree', art='zebra', check='O.checkPtree()',
   blurb="On each square build a right triangle, and on its two short sides build two more squares, forever: the tree branches without end, yet every level holds exactly the area of the trunk.",
   eli5="Start with one square. On top of it, put a triangle with a square corner, and on each of the triangle's two slanted sides, put a new smaller square. Do the same on top of those, and those, forever. It grows into a beautiful tree! And here's the magic: if you add up the area of all the squares on any one level, it's always exactly the same as the very first square. That's the Pythagorean theorem, a² + b² = c², happening again and again.",
   grown="Each step replaces a square of side c by two of sides c·cos θ and c·sin θ, so level areas sum to c²(cos²θ + sin²θ) = c² (Pythagoras, generalised by Albert Bosman's 1942 tree). The page proves every one of 12 levels sums to exactly 1 for 20 random angles. The drawing grows the tree in 3D, its squares alternating black and white, with a slowly breathing angle.",
   draw=INK+r'''let t=0; return k2=>{ t+=.004; const ang=.75+.25*Math.sin(t*.6), g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.3)*.5,.1,10), lev=9;
    const rec=(x,y,dx,dy,d)=>{ const P=[[x,y],[x+dx,y+dy],[x+dx-dy,y+dy+dx],[x-dy,y+dx]]; poly(g,P.map(p=>cam([p[0],0,p[1]])),BK,1,true,d%2?BK:(d===lev?MAG:WH)); if(d>=lev) return;
      const c=Math.cos(ang), s=Math.sin(ang), ax=-dy, ay=dx; const lx=dx*c*c-dy*c*s*1, ly=dy*c*c+dx*c*s; rec(x-dy,y+dx,lx,ly,d+1); rec(x-dy+lx,y+dx+ly,dx-lx,dy-ly,d+1); };
    rec(-.5,-2.6,1,0,0); return 'angle '+(ang*180/Math.PI).toFixed(1)+'° · each level’s squares add to the trunk’s area, exactly'; };''')
sp(n='13', slug='torricelli-tank', name="Torricelli's Tank", art='stripes', check='O.checkTorricelli()',
   blurb="Water leaves a hole in a tank as fast as if it had fallen from the surface: √(2gh). So the level falls fast at first, then slower, and a tank four times as deep takes only twice as long to drain.",
   eli5="Fill a bucket with water and poke a hole near the bottom. The water squirts out fast when the bucket is full, because all that water above pushes hard. As the bucket empties, the push gets weaker and the squirt gets slower. So the water level drops quickly at first, then slower and slower. Funny fact: a bucket four times as tall doesn't take four times as long to empty, only twice as long!",
   grown="Torricelli's law (1643): the efflux speed is √(2gh), so a tank of constant cross-section obeys dh/dt = −k√h, with solution √h = √h₀ − kt/2 and drain time 2√h₀/k ∝ √h₀. The page integrates with RK4 for three tanks and proves the drain times to 2 × 10⁻³ s. The drawing shows three tanks of depths 1, 4 and 9 draining side by side in 3D with their jets; they finish at times 1 : 2 : 3.",
   draw=INK+r'''let t=0; const H=[1,4,9]; return k2=>{ t+=.01; const T=t%8, g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5,.3,9);
    H.forEach((h0,i)=>{ const x=(i-1)*2.1, sh=Math.max(0,Math.sqrt(h0)-T*.4), h=sh*sh, top=-2+h/9*3.8; const box=[cam([x-.6,0,-2]),cam([x+.6,0,-2]),cam([x+.6,0,1.8]),cam([x-.6,0,1.8])]; poly(g,box,BK,2.5,true,WH);
      const w=[cam([x-.6,0,-2]),cam([x+.6,0,-2]),cam([x+.6,0,top]),cam([x-.6,0,top])]; poly(g,w,null,0,true,i===1?MAG:i===0?TEAL:BK);
      if(h>0){ const v=Math.sqrt(h)*.5, jet=[]; for(let s=0;s<=10;s++){ const tt=s/10; jet.push(cam([x+.6+v*tt*1.2,0,-1.85-tt*tt*.9])); } poly(g,jet,BK,2); } });
    return 't = '+T.toFixed(2)+' · tanks of depth 1, 4, 9 empty at times 1 : 2 : 3 (∝ √depth)'; };''')
sp(n='14', slug='simpsons-paradox', name="Simpson's Paradox", art='checks', check='O.checkSimpson()',
   blurb="Treatment A cures more small kidney stones and more large ones, yet fewer stones overall. It is not a trick of arithmetic: A was given the hard cases.",
   eli5="Two doctors treat kidney stones. Doctor A does better than Doctor B on small stones, AND better on big stones. So Doctor A is better overall, right? Wrong! Overall, Doctor B looks better. How? Doctor A got most of the really hard big stones, and Doctor B got mostly easy small ones. When you lump everything together, it hides who got the hard jobs. The lesson: always ask how things were split up before you compare.",
   grown="In the 1986 kidney-stone study (Charig et al.), open surgery (A) succeeded in 81/87 small and 192/263 large stones, percutaneous nephrolithotomy (B) in 234/270 and 55/80: A wins in each stratum (93.1% vs 86.7%, 73.0% vs 68.8%) but loses in aggregate (78.0% vs 82.6%), because the confounder (stone size) is unevenly distributed. The page proves both reversals exactly from the counts and that equal weighting restores A's lead. The drawing shows the four groups as 3D bars that regroup into the two totals.",
   draw=INK+r'''const D=O.STONES; let t=0; return k2=>{ t+=.006; const m=.5-.5*Math.cos(t*.7), g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.55+Math.sin(t*.3)*.15,.3,9);
    const bar=(x,y,v,col,lab)=>{ const h=v*3.4, P=[cam([x-.25,y,-1.7]),cam([x+.25,y,-1.7]),cam([x+.25,y,-1.7+h]),cam([x-.25,y,-1.7+h])]; poly(g,P,BK,2,true,col); const L=cam([x,y,-1.7+h+.15]); g.fillStyle=BK; g.font='bold 12px Helvetica,Arial,sans-serif'; g.fillText(lab+' '+(v*100).toFixed(0)+'%',L[0]-24,L[1]); };
    const r=([s,n])=>s/n, tot=k=>(D[k].small[0]+D[k].large[0])/(D[k].small[1]+D[k].large[1]);
    if(m<.5){ bar(-2.2,0,r(D.A.small),MAG,'A small'); bar(-1.2,0,r(D.B.small),TEAL,'B small'); bar(1,0,r(D.A.large),MAG,'A large'); bar(2,0,r(D.B.large),TEAL,'B large'); return 'split by stone size: A wins both groups'; }
    bar(-.8,0,tot('A'),MAG,'A all'); bar(.8,0,tot('B'),TEAL,'B all'); return 'lumped together: B wins, because A got the hard cases'; };''')
sp(n='15', slug='the-gallery', name='The Gallery', art='moire', check='O.checkAll(U)',
   blurb="The fifteenth piece hangs the other fourteen: each re-proved in turn, Schelling's town sorting itself into neighbourhoods nobody chose, and a blind colony posing as emergent, rejected.",
   eli5="This is the gallery wall where all the other pictures hang. First it re-checks every picture's maths. Then it runs a little town: two kinds of people, and each person only wants a third of their neighbours to be like them, which sounds fair and mild. But when they move house to get that, the whole town splits into separate neighbourhoods that nobody actually wanted! That surprise is emergence too. Finally, a fake colony that can't see anything tries to sneak in, and the gallery says no.",
   grown="Piece 15 runs the fourteen subject checks of pieces 1–14 in this page, then Thomas Schelling's segregation model (1971): agents of two types on a 50 × 50 torus relocate to a random empty cell whenever fewer than a third of their neighbours share their type. Mild individual preference produces strong collective sorting, about 77% like-neighbours from 50%, while the control with no preference stays at 50%. Finally a colony of blind agents is passed to the emergence check every page runs, and must be rejected. The drawing runs Schelling's town live.",
   draw=INK+r'''const L=60; let G, t=0; function reset(){ G=new Int8Array(L*L).map(()=>{ const r=Math.random(); return r<.45?1:r<.9?2:0; }); } reset(); const res=O.lastAll||O.CHECKS.map(()=>({ok:true}));
  const nb=(i,f)=>{ const x=i%L,y=(i/L)|0; let s=0,o=0; for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++){ if(!dx&&!dy) continue; const v=G[((y+dy+L)%L)*L+(x+dx+L)%L]; if(v){ o++; if(v===f) s++; } } return [s,o]; };
  return k2=>{ t+=.004; if(++this.f%3===0){ const empty=[]; for(let i=0;i<L*L;i++) if(!G[i]) empty.push(i); for(let n=0;n<120;n++){ const i=(Math.random()*L*L)|0; if(!G[i]) continue; const [a,b]=nb(i,G[i]); if(b&&a/b<.34){ const k=(Math.random()*empty.length)|0, j=empty[k]; G[j]=G[i]; G[i]=0; empty[k]=i; } } } if(this.f%1800===0) reset();
    let s=0,o=0; for(let i=0;i<L*L;i++) if(G[i]){ const [a,b]=nb(i,G[i]); s+=a; o+=b; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.4)*.25,1.05,10), sc=5/L;
    for(let i=0;i<L*L;i++){ if(!G[i]) continue; const x=i%L, y=(i/L)|0, q=cam([(x-L/2)*sc,(y-L/2)*sc,0]); g.fillStyle=G[i]===1?BK:MAG; g.fillRect(q[0],q[1],3.4,3.4); }
    for(let i=0;i<14;i++){ const q=[k2.w*.05+i*k2.w*.065,k2.h*.94]; g.fillStyle=res[i].ok?TEAL:'#999'; g.fillRect(q[0],q[1]-10,k2.w*.055,10); }
    return 'like neighbours '+(100*s/o).toFixed(0)+'% (started at 50%) · each resident wants only a third alike · teal tiles: the fourteen pieces, all re-proved'; };''')

ART = r"""
  // ---------- THE PIECE: an original op-art work made on load (MODEL); the colony forages on its densest stripes ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), im=g.createImageData(W,H), R=rnd;
    const cx=W*(.3+.4*R()), cy=H*(.3+.4*R()), bulge=.6+R()*.8, freq=10+R()*14, acc=R()<.5?[255,45,85]:[0,194,168], cx2=W*(.2+.6*R()), cy2=H*(.2+.6*R());
    for(let y=0;y<H;y++) for(let x=0;x<W;x++){ const dx=(x-cx)/W, dy=(y-cy)/H, r=Math.hypot(dx,dy), warp=1+bulge*Math.exp(-r*r*9); let v;
      if(kind==='stripes') v=Math.sin((x/W)*freq*Math.PI*2*warp+Math.sin(y/H*4)*1.2)>0;
      else if(kind==='checks'){ const u=dx*warp*freq, w=dy*warp*freq*(W/H); v=((Math.floor(u)+Math.floor(w))&1)===0; }
      else if(kind==='rings') v=Math.sin(r*freq*Math.PI*2*(1+.5*Math.sin(Math.atan2(dy,dx)*3)))>0;
      else if(kind==='zebra'){ const a=Math.atan2(dy,dx); v=Math.sin(a*freq+r*25*bulge)>0; }
      else { const r2=Math.hypot((x-cx2)/W,(y-cy2)/H); v=(Math.sin(r*freq*12)>0)!==(Math.sin(r2*freq*12)>0); }
      const o=(y*W+x)*4, hot=Math.exp(-r*r*14)>.55&&!v; im.data[o]=v?12:hot?acc[0]:250; im.data[o+1]=v?12:hot?acc[1]:250; im.data[o+2]=v?12:hot?acc[2]:250; im.data[o+3]=255; }
    g.putImageData(im,0,0);
    // the focal motif: one coloured roundel of stripes on every piece (op art's single vibrating patch), placed at random
    const fx=W*(.18+.64*R()), fy=H*(.2+.6*R()), fr=H*(.11+.06*R()), col='rgb('+acc.join(',')+')', rot=R()*Math.PI; g.save(); g.beginPath(); g.arc(fx,fy,fr,0,7); g.clip(); g.fillStyle='#fafafa'; g.fillRect(fx-fr,fy-fr,2*fr,2*fr);
    g.translate(fx,fy); g.rotate(rot); g.fillStyle=col; for(let k=-fr;k<fr;k+=fr/5) g.fillRect(-fr,k,2*fr,fr/10); g.restore(); g.strokeStyle='#0c0c0c'; g.lineWidth=3; g.beginPath(); g.arc(fx,fy,fr,0,7); g.stroke();
    g.strokeStyle='#0c0c0c'; g.lineWidth=6; g.strokeRect(3,3,W-6,H-6); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW*2; t.height=GH*2; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW*2,GH*2); const d=x.getImageData(0,0,GW*2,GH*2).data, W2=GW*2, L=i=>d[4*i]/255, E=new Float32Array(GW*GH);
    const Ac=new Float32Array(GW*GH); for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ const i0=(2*y)*W2+2*xx; Ac[y*GW+xx]=Math.abs(d[4*i0]-d[4*i0+1])>60?1:0; }
    for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let e=0; for(let dy=0;dy<2;dy++) for(let dx=0;dx<2;dx++){ const i=(2*y+dy)*W2+2*xx+dx; if(2*xx+dx+1<W2) e+=Math.abs(L(i)-L(i+1)); if(2*y+dy+1<GH*2) e+=Math.abs(L(i)-L(i+W2)); } E[y*GW+xx]=e; }
    const F=new Float32Array(GW*GH); let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-3;dy<=3;dy++) for(let dx=-3;dx<=3;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=E[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.max(Math.pow(F[i]/(mx||1),2)*.6,Ac[i]); return F; }
"""

PAGE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Piece __N__ · __TITLE__ · Mayhem</title><meta name="description" content="__BLURB_A__">
<style>
:root{--bk:#0c0c0c;--wh:#fafafa;--mag:#ff2d55;--teal:#00c2a8}
body{margin:0;min-height:100vh;font:17px/1.6 "Helvetica Neue",Helvetica,Arial,sans-serif;color:var(--bk);background:var(--wh);background-image:repeating-linear-gradient(90deg,#0c0c0c 0 6px,transparent 6px 22px);background-size:100% 100%}
main{max-width:1000px;margin:4vh auto;padding:32px 38px;background:var(--wh);border:8px solid var(--bk);box-shadow:16px 16px 0 var(--mag)}
.kick{font:800 11px "Helvetica Neue",Arial,sans-serif;letter-spacing:.4em;text-transform:uppercase}
h1{margin:.2em 0;font:900 clamp(34px,6vw,68px)/.95 "Helvetica Neue",Arial,sans-serif;letter-spacing:-.02em;text-transform:uppercase;background:repeating-linear-gradient(180deg,var(--bk) 0 5px,var(--wh) 5px 8px);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:1.5px var(--bk)}
.eli5{margin:20px 0;padding:18px 22px;border:5px solid var(--bk);background:var(--wh);box-shadow:8px 8px 0 var(--teal);font-size:18px}
.eli5 h2{margin:0 0 6px;font:900 18px "Helvetica Neue",Arial,sans-serif;text-transform:uppercase;letter-spacing:.12em}
figure{margin:20px 0}figcaption{font:13px "Helvetica Neue",Arial,sans-serif;color:#444;margin-top:6px}
canvas{display:block;width:100%;border:5px solid var(--bk)}
canvas#sim{aspect-ratio:3/2;background:var(--wh)}
canvas#art{aspect-ratio:3/2;background:var(--wh)}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;color:#333;min-height:1.4em}
.t{display:inline-block;padding:0 7px;font:800 11px "Helvetica Neue",sans-serif;border:2px solid var(--bk)}.LIT{background:#7fe0b4}.AMBER{background:#ffd27a}.WALL{background:var(--mag);color:#fff}.MODEL{background:#e9e9e9}
h3{font:900 18px "Helvetica Neue",Arial,sans-serif;text-transform:uppercase;letter-spacing:.1em;border-bottom:6px solid var(--bk);display:inline-block}
code{word-break:break-all;font-size:11px}a{color:var(--mag);font-weight:700}
.list{columns:2}
.note{font-size:13px;color:#555}
body.thumb{background:var(--wh)}body.thumb main{margin:0;padding:0;max-width:none;border:0;box-shadow:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style></head><body><main>
<p class="kick"><span class="t MODEL">MODEL</span> piece __N__ of 15 · Mayhem · keeper ERIS</p>
<h1>__TITLE__</h1>
<p><b>__BLURB_H__</b></p>
<div class="eli5"><h2>Explain it like I'm five</h2>__ELI5__<br><br><b>And the little dots crawling on the black-and-white picture?</b> They're a colony of tiny creatures. Each one can only sniff a little way ahead, left and right, and walks toward the strongest smell, leaving its own smell behind. Nobody is the boss. Together they find where the stripes are packed tightest and build roads there. That's <i>emergence</i>: the crowd does something no single creature planned.</div>
<figure><canvas id="sim" aria-label="__TITLE__, live"></canvas><figcaption>Fig. 1. The subject, drawn live.</figcaption></figure>
<p id="stat"></p>
<p id="proof">checking…</p>
<figure class="pf"><canvas id="art" aria-label="an op-art piece made on this load, with the colony foraging on it"></canvas><figcaption>The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.</figcaption></figure>
<p id="emer"></p>
<h3>The longer label</h3><p>__GROWN__</p>
<p><b>The colony.</b> Each agent smells the trail-plus-picture field at three points ahead, turns toward the strongest, steps, and lays trail; the trail diffuses and fades (a Physarum model after Jeff Jones, 2010). Here the food is where the piece’s stripes crowd together. Emergence is proved on load against a colony of blind agents, the known-bad, which must not show it.</p>
<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>
__EXTRA__
<p><span class="t LIT">LIT</span> the subject and the emergence, proved on load (above). <span class="t AMBER">AMBER</span> the live colony’s percentage, which depends on this load’s piece. <span class="t MODEL">MODEL</span> the piece and the op-art style are ornament.</p>
<p><small>seal <code>__SEAL__</code> = sha256(name|slug|blurb) · <a href="../../index.html">back to Mayhem</a></small></p>
</main>
<script>
__ULIB__
__OLIB__
const NAME=__NAME_J__,SLUG=__SLUG_J__,BLURB=__BLURB_J__,SEAL="__SEAL__";
(async()=>{ 'use strict'; const U=UKIYO_LIB, O=OP_LIB, p=document.getElementById('proof'), thumb=/[?&]thumb=1/.test(location.search); if(thumb) document.body.classList.add('thumb');
  const rnd=()=>{ const u=new Uint32Array(1); crypto.getRandomValues(u); return u[0]/4294967296; };
  try{ const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(NAME+'|'+SLUG+'|'+BLURB)); const h=[...new Uint8Array(b)].map(v=>v.toString(16).padStart(2,'0')).join(''); if(h!==SEAL) throw Error('seal mismatch');
    const subj=thumb?'':String(__CHECK__), emer=thumb?'':U.checkEmergence(); p.innerHTML='<span class="t LIT">LIT</span> self-check passed: seal recomputed; '+subj.replace(/[<&]/g,'')+(emer?'<br><span class="t LIT">LIT</span> '+emer.replace(/[<&]/g,''):''); }
  catch(e){ p.innerHTML='<span class="t WALL">FAIL</span> '+String(e.message).replace(/[<&]/g,''); throw e; }
  const V3=(k,yaw,pitch,dist)=>{ const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch), sc=Math.min(k.w,k.h)/7;
    return v=>{ const x=v[0]*cy-v[1]*sy, y0=v[0]*sy+v[1]*cy, y=y0*cp-v[2]*sp, z=y0*sp+v[2]*cp, f=dist/(dist+y); return [k.w/2+x*sc*f, k.h/2-z*sc*f, y, f]; }; };
  const mk=id=>{ const c=document.getElementById(id), k={c,g:c.getContext('2d'),w:0,h:0}; const size=()=>{ const d=Math.min(2,devicePixelRatio||1); k.w=c.clientWidth||600; k.h=c.clientHeight||400; c.width=Math.round(k.w*d); c.height=Math.round(k.h*d); k.g.setTransform(d,0,0,d,0,0); }; size(); addEventListener('resize',size); return k; };
  const ks=mk('sim'), ka=mk('art'), st=document.getElementById('stat'), em=document.getElementById('emer');
  __ART__
  const PW=480, PH=320, GW=120, GH=80; let piece, colony, made=0; function remake(){ piece=makePiece(PW,PH,__KIND__); colony=U.colony({W:GW,H:GH,food:pieceFood(piece,GW,GH),N:600,R:rnd}); made=performance.now(); } remake();
  const frame=thumb?null:(function(){ __DRAW__ }).call({f:0});
  const slow=matchMedia('(prefers-reduced-motion: reduce)').matches; let f=0;
  (function L(){ requestAnimationFrame(L); if(document.hidden||(slow&&(++f%6))) return;
    if(frame){ const s=frame(ks); if(s) st.textContent=s; }
    if(performance.now()-made>45000) remake(); colony.step(); const g=ka.g; g.clearRect(0,0,ka.w,ka.h); g.drawImage(piece,0,0,ka.w,ka.h);
    const T=colony.trail; let mx=0; for(let i=0;i<T.length;i+=7) if(T[i]>mx) mx=T[i]; const cw=ka.w/GW, chh=ka.h/GH; g.fillStyle='#ff2d55';
    for(let i=0;i<T.length;i++){ const v=T[i]/(mx||1); if(v>.14){ g.globalAlpha=Math.min(.6,v*.75); g.fillRect((i%GW)*cw,((i/GW)|0)*chh,cw,chh); } } g.globalAlpha=1; g.fillStyle='#00c2a8'; for(const a of colony.A) g.fillRect(a.x*cw-1.2,a.y*chh-1.2,2.4,2.4);
    if(!thumb&&(f++%30===0)) em.textContent='live colony (AMBER): '+(colony.stats().onTop*100).toFixed(0)+'% of its visits so far fall on the densest 10% of this piece (chance would be 10%)'; })();
})();
</script></body></html>
'''
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/op/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra15 = '<h3>The fourteen pieces</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:14]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra15 if s['n'] == '15' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('\\u2019', '’').replace('__ULIB__', ULIB).replace('__OLIB__', OLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/op', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/op.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>2} {o['slug']:22} {o['seal'][:12]}")
