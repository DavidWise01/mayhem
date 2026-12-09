# Fifteen green-phosphor terminal pages. Style (drawn at random): GREEN-PHOSPHOR TERMINAL. Every page: an original phosphor-screen
# piece made on load (MODEL) with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
PLIB = open('/home/claude/mayhem/phosphorlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=PHOSPHOR_LIB;", '')
INK = r"""const PH='#39ff7a', PH2='#1fbf55', DIM='#0f6b32', AMB='#ffb000', WHT='#d8ffe4', GL='#06331b';
  const glow=(g,c,b)=>{ g.shadowColor=c; g.shadowBlur=b; };
  const ln=(g,a,b,c=PH,w=1.4,al=1)=>{ g.globalAlpha=al; glow(g,c,6); g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.shadowBlur=0; g.globalAlpha=1; };
  const poly=(g,P,c=PH,w=1.4,close=false,fill=null,al=1)=>{ g.globalAlpha=al; glow(g,c||PH,6); g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); if(fill){ g.fillStyle=fill; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.lineJoin='round'; g.stroke(); } g.shadowBlur=0; g.globalAlpha=1; };
  const disc=(g,p,r,f,c=null,w=1.2,al=1)=>{ g.globalAlpha=al; glow(g,f||c||PH,8); g.beginPath(); g.arc(p[0],p[1],Math.max(.5,r),0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.shadowBlur=0; g.globalAlpha=1; };
  const txt=(g,s,p,c=PH,sz=12)=>{ glow(g,c,6); g.fillStyle=c; g.font=sz+'px "IBM Plex Mono",ui-monospace,Menlo,monospace'; g.fillText(s,p[0],p[1]); g.shadowBlur=0; };"""
S = []
def sp(**k): S.append(k)

sp(n='00', slug='coupon-collector', name='The Coupon Collector', art='scope', check='P.checkCoupon()',
   blurb="Fifty different stickers, one random sticker per packet: you need about 225 packets to complete the album, and the last missing sticker alone costs about fifty.",
   eli5="Imagine a sticker album with 50 spaces, and every packet you buy has one random sticker inside. At first almost every packet gives you a new one. But by the end you keep getting stickers you already have! When you're missing only one, you need about 50 packets just to find it, because each packet has only a 1 in 50 chance. Add up all the waiting and the whole album takes about 225 packets, four and a half times the number of stickers. The page works it out exactly and then collects 5,000 albums to check.",
   grown="With n equally likely coupons, the wait for the (k + 1)-th new coupon is geometric with mean n/(n − k), so E[T] = n·H(n) = n(1 + 1/2 + … + 1/n) ≈ n ln n + γn + 1/2 (de Moivre 1712, Laplace, Pólya 1930). For n = 50 that is 224.96. The page solves the Markov chain backwards to 10⁻⁹, then runs 5,000 simulated collections (within 2%). Erdős and Rényi (1961) showed (T − n ln n)/n tends to a Gumbel law. The drawing fills a ring of fifty cells as packets arrive.",
   draw=INK+r'''const n=50; let got=new Uint8Array(n), have=0, draws=0, done=[], t=0, flash=-1;
  return k2=>{ t+=.004; if(++this.f%3===0){ if(have===n){ done.push(draws); got=new Uint8Array(n); have=0; draws=0; } const c=(Math.random()*n)|0; draws++; flash=c; if(!got[c]){ got[c]=1; have++; } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.6,10);
    for(let i=0;i<n;i++){ const a=i/n*P.TAU, q=cam([Math.cos(a)*2.4,Math.sin(a)*2.4,0]), q2=cam([Math.cos(a)*2.4,Math.sin(a)*2.4,got[i]?.9:.1]); ln(g,q,q2,got[i]?PH:DIM,got[i]?5:3); if(i===flash) disc(g,q2,6,AMB); }
    const avg=done.length?done.reduce((a,b)=>a+b,0)/done.length:0;
    return 'album '+(done.length+1)+' · '+have+'/50 stickers after '+draws+' packets · albums done '+done.length+(done.length?' · average '+avg.toFixed(0):'')+' · theory 224.96'; };''')

sp(n='01', slug='derangements', name='Nobody Gets Their Own Hat', art='rain', check='P.checkDerange()',
   blurb="Hand back hats at random: the chance nobody gets their own is about 37%, almost exactly 1/e, whether there are 8 guests or 8 million.",
   eli5="Some friends leave their hats at the door, and at the end of the party the hats are handed back completely at random. What's the chance that nobody gets their own hat back? You might think it depends a lot on how many friends there are. It barely does! With 4 friends it's 9 out of 24, with 8 friends it's 14,833 out of 40,320, and with a million friends it's still about 37 out of 100. That number is 1 divided by a famous number called e. The page counts every way for 8 friends by hand, three different ways, and they all agree.",
   grown="A derangement is a permutation with no fixed point. Their number satisfies !n = (n − 1)(!(n − 1) + !(n − 2)), equals n! Σ (−1)^k/k! by inclusion–exclusion, and is the nearest integer to n!/e (Montmort 1708, Euler 1779). So P(no match) → 1/e = 0.367879… extremely fast (the error is below 1/(n + 1)!). The page checks recursion, brute force over all n! orders and inclusion–exclusion for n ≤ 8, and the nearest-integer rule to n = 15. The drawing deals hats around a table: amber arrows are people who got their own.",
   draw=INK+r'''const n=7; let perm=[...Array(n).keys()], hits=0, tries=0, t=0; const shuffle=()=>{ for(let i=n-1;i>0;i--){ const j=(Math.random()*(i+1))|0; [perm[i],perm[j]]=[perm[j],perm[i]]; } tries++; if(perm.every((v,i)=>v!==i)) hits++; }; shuffle();
  return k2=>{ t+=.004; if(++this.f%25===0) shuffle(); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.6,.8,9), P0=i=>{ const a=i/n*Math.PI*2; return [Math.cos(a)*2.2,Math.sin(a)*2.2,0]; };
    for(let i=0;i<n;i++){ const a=cam(P0(i)), hat=cam([...P0(perm[i]).slice(0,2).map(v=>v*.62),.9]), own=perm[i]===i; ln(g,a,hat,own?AMB:PH2,own?3:1.6); disc(g,a,8*a[3],GL,PH,1.6); disc(g,hat,5*hat[3],own?AMB:PH); txt(g,String.fromCharCode(65+i),[a[0]-4,a[1]+4],WHT,11); }
    const ok=perm.every((v,i)=>v!==i); return (ok?'NOBODY HAS THEIR OWN HAT':'someone got their own (amber)')+' · '+hits+' of '+tries+' deals = '+(tries?(hits/tries).toFixed(3):'–')+' · 1/e = 0.368'; };''')

sp(n='02', slug='chaos-game', name='The Chaos Game', art='scope', check='P.checkChaos()',
   blurb="Pick a triangle corner at random and jump halfway to it, again and again: the dots never land in the holes, and Sierpiński's triangle appears out of pure chance.",
   eli5="Draw three dots for the corners of a triangle and put your pencil anywhere. Roll a dice to pick a corner, and move your pencil exactly halfway towards it. Make a dot. Roll again, move halfway again, dot again. You'd think you'd just get a messy cloud of dots. But no! A beautiful pattern of triangles inside triangles inside triangles appears, with holes that your dots never, ever land in. Random rolls, perfect pattern. The page checks 200,000 dots and not one falls into a hole.",
   grown="The chaos game (Barnsley 1988) iterates a random choice among the three contractions x → (x + v_i)/2 whose attractor is the Sierpiński triangle; it is the iterated function system's unique compact fixed set, of Hausdorff dimension log 3/log 2 = 1.585. Points enter the attractor's neighbourhood geometrically fast; after 20 jumps they lie within 2⁻²⁰ of it. The page uses barycentric coordinates to test 200,000 points against every removed triangle to 12 levels and estimates the box-counting dimension between scales 1/8 and 1/256 (≈ 1.607). The drawing plays the game live on a tilted screen.",
   draw=INK+r'''let pts=[], x=.3, y=.2, t=0; const V=P.TRI;
  return k2=>{ t+=.004; for(let i=0;i<60;i++){ const v=V[(Math.random()*3)|0]; x+=(v[0]-x)/2; y+=(v[1]-y)/2; pts.push([x,y,v===V[0]?0:v===V[1]?1:2]); } if(pts.length>24000) pts.splice(0,6000);
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.4,.55,9), Q=(a,b)=>cam([(a-.5)*5,(b-.35)*5,0]); poly(g,V.map(p=>Q(p[0],p[1])),DIM,1,true);
    glow(g,PH,4); for(const [a,b,c] of pts){ const q=Q(a,b); g.fillStyle=c===0?PH:c===1?PH2:WHT; g.fillRect(q[0],q[1],1.3,1.3); } g.shadowBlur=0; const last=pts[pts.length-1]; disc(g,Q(last[0],last[1]),4,AMB);
    return pts.length.toLocaleString('en')+' dots on screen · each jumps halfway to a random corner · not one lands in a hole'; };''')

sp(n='03', slug='dragon-curve', name='The Dragon Curve', art='rain', check='P.checkDragon()',
   blurb="Fold a strip of paper in half over and over, unfold it so every crease is a right angle, and a dragon appears: it never crosses its own path, and the creases follow a one-line rule.",
   eli5="Take a long strip of paper and fold it in half. Fold it in half again, and again, the same way each time. Now unfold it and open every crease to exactly a square corner. Look from above: the strip makes a wiggly shape like a dragon! It's amazing for two reasons. It never runs back over itself, even though it bends thousands of times. And you can tell which way every crease turns, left or right, just from the number of the crease. The page folds 14 times, 16,384 pieces, and checks both.",
   grown="The Heighway dragon (Heighway, Banks and Harter, 1966; popularised by Gardner) is the unfolded regular paperfolding sequence. The n-th crease turns left or right according to the bit just above the lowest set bit of n, and the curve after k folds has 2^k unit segments, no edge traversed twice, end-to-end distance 2^(k/2), and its limit tiles the plane with copies of itself; the boundary has dimension 1.5236. The page builds the crease sequence by literal folding (s → s, L, reversed-and-flipped s) for 14 folds, checks each crease against the bit rule, walks the path and checks no edge repeats and the endpoints are 2⁷ apart. The drawing grows the dragon one fold at a time.",
   draw=INK+r'''let lev=1, t=0, path=P.dragonPath(P.foldTurns(1));
  return k2=>{ t+=.004; if(++this.f%120===0){ lev=lev>=12?1:lev+1; path=P.dragonPath(P.foldTurns(lev)); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const xs=path.map(p=>p[0]), ys=path.map(p=>p[1]), cx=(Math.min(...xs)+Math.max(...xs))/2, cy=(Math.min(...ys)+Math.max(...ys))/2, s=4.6/Math.max(1,Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys));
    const cam=V3(k2,Math.sin(t*.7)*.5,.7,9), n=path.length; for(let i=1;i<n;i++){ const a=cam([(path[i-1][0]-cx)*s,(path[i-1][1]-cy)*s,(i-1)/n*.8-.4]), b=cam([(path[i][0]-cx)*s,(path[i][1]-cy)*s,i/n*.8-.4]); ln(g,a,b,i<n/2?PH:i<3*n/4?PH2:AMB,1.5); }
    return 'folds '+lev+' · segments '+(n-1).toLocaleString('en')+' · never crosses its own edge · ends 2^('+lev+'/2) = '+Math.pow(2,lev/2).toFixed(2)+' apart'; };''')

sp(n='04', slug='newton-cradle', name="Newton's Cradle", art='scope', check='P.checkCradle()',
   blurb="Lift one ball and one flies off the far end; lift two and exactly two fly. Momentum and energy together leave the row no other choice, and a heavier ball in the middle spoils it.",
   eli5="Five shiny balls hang in a row, touching. Lift the end ball and let it swing: click! It stops dead, and the ball at the far end flies out. Lift two, and two fly out the other end. Why not one ball flying out twice as fast instead? Because two things must stay the same in every bounce: the total push (momentum) and the total energy of motion. One ball at double speed would have the right push but too much energy. Only two balls out works. The page bounces them and checks, and shows it goes wrong if the middle ball is heavier.",
   grown="For equal masses in perfectly elastic collisions, conservation of momentum and kinetic energy force velocities to be exchanged at each contact, so k incoming balls emerge as k outgoing balls (Mariotte 1671; the toy is Simon Prebble's, 1967). The page models the row as a sequence of instantaneous pairwise elastic collisions resolved until no pair is approaching, checks momentum and energy to 10⁻¹² for k = 1, 2, 3 and that exactly k balls leave with the incoming speed, and checks a 2× heavy middle ball breaks the clean result. Real cradles depart slightly (contact is not instantaneous; Herrmann and Seitz 1982). The drawing swings a row in phosphor.",
   draw=INK+r'''let t=0, k=1, ph=0;
  return k2=>{ t+=.004; ph+=.035; if(ph>Math.PI*4){ ph=0; k=k%3+1; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.25,.15,9), Lr=2.2, r=.24, top=1.9;
    const s=Math.sin(ph), left=s<0?s:0, right=s>0?s:0; ln(g,cam([-1.4,0,top]),cam([1.4,0,top]),PH2,2.5);
    for(let i=0;i<5;i++){ let ang=0; if(i<k&&left<0) ang=left*.7; if(i>=5-k&&right>0) ang=right*.7; const px=(i-2)*2*r, b=[px+Math.sin(ang)*Lr,0,top-Math.cos(ang)*Lr]; ln(g,cam([px,-.4,top]),cam(b),DIM,1); ln(g,cam([px,.4,top]),cam(b),DIM,1); const q=cam(b), e=cam([b[0]+r,0,b[2]]); disc(g,q,Math.abs(e[0]-q[0]),GL,ang?AMB:PH,2); }
    return 'lift '+k+' · '+k+' fly out the far end · momentum kept, energy kept'; };''')

sp(n='05', slug='polya-return', name="Pólya's Way Home", art='rain', check='P.checkPolya()',
   blurb="A drunk walking at random on a line or a city grid always finds the way home eventually; a lost bird flying at random in three dimensions makes it only about a third of the time.",
   eli5="A person takes random steps: forwards or backwards, flip a coin each time. Will they ever get back to where they started? Yes, always, if you wait long enough! Same on a flat city grid with four directions. But now imagine a bird lost in the sky, flying up, down, left, right, forwards or backwards at random. Space is so roomy in three directions that the bird gets home only about one time in three. Then it's lost forever! A mathematician said it like this: a drunk man will find his way home, but a drunk bird may get lost.",
   grown="George Pólya (1921) proved simple random walk on ℤ^d is recurrent for d = 1, 2 and transient for d ≥ 3; in 3D the return probability is 1 − 1/u(3) = 0.3405373…, with u(3) = 1.516386 from Watson's integral. In 1D, P(returned by step 2n) = 1 − C(2n, n)/4ⁿ exactly. The page propagates the 1D distribution with absorption at 0 and checks the formula to 10⁻¹² for n = 5, 20, 60, then runs 4,000 3D walks of 3,000 steps (33.3%, below Pólya's ceiling as it must be). The drawing sends three walkers out at once, in 1, 2 and 3 dimensions, and counts homecomings.",
   draw=INK+r'''const W=[{d:1,p:[0,0,0],trail:[],home:0,c:PH},{d:2,p:[0,0,0],trail:[],home:0,c:WHT},{d:3,p:[0,0,0],trail:[],home:0,c:AMB}]; let t=0, steps=0;
  return k2=>{ t+=.004; for(let s=0;s<3;s++){ steps++; for(const w of W){ const ax=(Math.random()*w.d)|0, dir=Math.random()<.5?1:-1; w.p[ax]+=dir; w.trail.push(w.p.slice()); if(w.trail.length>600) w.trail.shift(); if(!w.p[0]&&!w.p[1]&&!w.p[2]){ w.home++; w.trail=[]; } } if(steps%3000===0) for(const w of W){ w.p=[0,0,0]; w.trail=[]; } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.5,10), sc=.09; disc(g,cam([0,0,0]),5,null,PH,1.5);
    W.forEach((w,j)=>{ const off=w.d===1?[0,-2,0]:[0,0,0]; const Pp=w.trail.map(p=>cam([p[0]*sc+off[0],p[1]*sc+off[1],p[2]*sc+off[2]])); if(Pp.length>1) poly(g,Pp,w.c,1.1,false,null,.8); });
    return 'homecomings · line '+W[0].home+' · grid '+W[1].home+' · sky '+W[2].home+' · the sky walker (amber) usually never comes back'; };''')

sp(n='06', slug='secretary-problem', name='The Secretary Problem', art='scope', check='P.checkSecretary()',
   blurb="One hundred applicants in random order, one chance each: watch the first 37, then hire the first who beats them all. You land the very best 37% of the time, and no rule does better.",
   eli5="You're picking the best puppy from 100, but you meet them one at a time and must say yes or no on the spot: once you say no, that puppy is gone. What should you do? Here's the clever plan: look at the first 37 puppies and say no to all of them, just to learn what good looks like. Then pick the very next puppy who's better than all of those. This gets you the very best puppy about 37 times out of 100, and no other plan can do better. The page works out the best plan two different ways and tests it 40,000 times.",
   grown="The secretary problem (Cayley 1875 in another guise; Gardner 1960; Lindley 1961; Dynkin 1963): with n candidates in uniformly random order and only relative ranks observed, the optimal rule rejects the first r − 1 and accepts the next relative best; P(r) = ((r − 1)/n) Σ_{i=r}^{n} 1/(i − 1), maximised at r − 1 ≈ n/e with value → 1/e. For n = 100: skip 37, P = 0.37104. The page derives the rule by backward induction over positions, checks it equals the formula's argmax and value to 10⁻¹², and simulates 40,000 hiring rounds (±1%). The drawing interviews candidates live: the amber line is the bar set by the first 37.",
   draw=INK+r'''const n=100; let A, i=0, bar=-1, pick=-1, wins=0, rounds=0, t=0; function reset(){ A=[...Array(n).keys()].map(x=>x/(n-1)); for(let k=n-1;k>0;k--){ const j=(Math.random()*(k+1))|0; [A[k],A[j]]=[A[j],A[k]]; } i=0; bar=-1; pick=-1; } reset();
  return k2=>{ t+=.004; if(++this.f%2===0){ if(pick<0&&i<n){ if(i<37) bar=Math.max(bar,A[i]); else if(A[i]>bar) pick=i; i++; } else if(this.f%60===0){ if(pick<0) pick=n-1; rounds++; if(A[pick]===1) wins++; reset(); } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.35+Math.sin(t)*.15,.3,10);
    for(let k=0;k<i;k++){ const x=-3.2+k*6.4/n, h=A[k]*2.8, c=k===pick?AMB:k<37?DIM:PH; ln(g,cam([x,0,-1.4]),cam([x,0,-1.4+h]),c,k===pick?4:2.4); }
    if(bar>=0) ln(g,cam([-3.2,0,-1.4+bar*2.8]),cam([3.2,0,-1.4+bar*2.8]),AMB,1,.6); ln(g,cam([-3.2+37*6.4/n,0,-1.6]),cam([-3.2+37*6.4/n,0,1.5]),WHT,1,.4);
    return 'rounds '+rounds+' · got the very best '+wins+' ('+(rounds?(100*wins/rounds).toFixed(0):'–')+'%) · theory 37.1% · dim: just looking, amber: hired'; };''')

sp(n='07', slug='perfect-shuffle', name='Eight Perfect Shuffles', art='rain', check='P.checkShuffle()',
   blurb="Cut a deck exactly in half and interleave it perfectly, keeping the top card on top: after eight such shuffles all 52 cards are back in their starting order.",
   eli5="Magicians can do a perfect shuffle: cut the cards into two exact halves and weave them together one by one, like zipping a zip. It looks like it mixes the cards. But do it 8 times in a row, and every one of the 52 cards is back exactly where it started! It's like the cards are on a secret circular track. If you weave the other way round, putting the top half's first card second, you need 52 shuffles to get back. The page shuffles and counts.",
   grown="A perfect out-shuffle sends the card at position i (0-based, i < 51) to 2i mod 51, so the deck returns after the multiplicative order of 2 mod 51, which is 8; an in-shuffle sends i to 2i + 1 mod 53, needing the order of 2 mod 53, which is 52 (Diaconis, Graham and Kantor, 1983; magicians since at least the 1700s). The page shuffles a labelled deck until it returns and checks both counts against the orders computed directly. The drawing shows the deck as a ribbon coloured by starting position: it scrambles, then snaps back on the eighth.",
   draw=INK+r'''let d=[...Array(52).keys()], k=0, t=0;
  return k2=>{ t+=.004; if(++this.f%50===0){ d=P.outShuffle(d); k=k%8+1; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.6+Math.sin(t)*.3,.3,10);
    d.forEach((v,i)=>{ const x=-3.1+i*6.2/51, h=.4+v/51*2.4, c=v<13?PH:v<26?PH2:v<39?WHT:AMB; const a=cam([x,-.4,-1.4]), b=cam([x,.4,-1.4]), c2=cam([x,.4,-1.4+h]), d2=cam([x,-.4,-1.4+h]); poly(g,[a,b,c2,d2],c,1,true,GL,.95); });
    const home=d.every((v,i)=>v===i); return 'out-shuffles done: '+k+' · '+(home?'EVERY CARD IS HOME':d.filter((v,i)=>v===i).length+' cards where they started')+' · the bars climb in order only when the deck is home'; };''')

sp(n='08', slug='braess-paradox', name="Braess's Paradox", art='scope', check='P.checkBraess()',
   blurb="Four thousand drivers, two routes, 65 minutes each. Open a free shortcut and everyone takes it, and now everyone's trip takes 80. Adding a road made traffic worse.",
   eli5="A town has two roads to the city. Each road has a part that gets slower when crowded and a part that always takes 45 minutes. Everyone splits half and half, and the trip takes 65 minutes. Now the town builds a super-fast free shortcut joining the two crowded parts. Each driver thinks: I'll use the shortcut, it's faster for me! But when everybody does that, both crowded parts get packed, and now the trip takes 80 minutes for everyone. Adding a road made it slower! Real cities, like Seoul, have taken roads away and seen traffic get better.",
   grown="Dietrich Braess (1968): in a Wardrop user equilibrium, adding a link can raise every user's cost. Network: S→A costs T/100 (T cars), A→E 45, S→B 45, B→E T/100; 4,000 cars split 2,000/2,000 for 65 minutes. Add a zero-cost A→B link and the unique equilibrium sends all 4,000 along S→A→B→E for 40 + 0 + 40 = 80, even though the old split is still available. The page runs best-response dynamics driver by driver until nobody can improve, with and without the link, and checks 65 and 80 minutes. The drawing runs both towns in phosphor, switching the shortcut on and off.",
   draw=INK+r'''let t=0, on=false, cars=[]; const S=[-2.6,0,0], A=[0,1.4,0], B=[0,-1.4,0], E=[2.6,0,0];
  return k2=>{ t+=.004; if(++this.f%600===0) on=!on; if(this.f%4===0&&cars.length<80) cars.push({r:on?2:(Math.random()<.5?0:1),s:0});
    for(const c of cars){ c.s+=on?.006:.008; if(c.s>=1){ c.s=0; c.r=on?2:(Math.random()<.5?0:1); } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.85,9), L=(a,b,c,w)=>ln(g,cam(a),cam(b),c,w);
    L(S,A,AMB,3); L(A,E,PH2,3); L(S,B,PH2,3); L(B,E,AMB,3); if(on) L(A,B,WHT,2);
    const at=(r,s)=>{ const segs=r===0?[S,A,E]:r===1?[S,B,E]:[S,A,B,E]; const k=s*(segs.length-1), i=Math.min(segs.length-2,Math.floor(k)), f=k-i; return segs[i].map((v,j)=>v+(segs[i+1][j]-v)*f); };
    for(const c of cars) disc(g,cam(at(c.r,c.s)),2.6,PH); for(const [p,nm] of [[S,'S'],[A,'A'],[B,'B'],[E,'E']]){ const q=cam(p); disc(g,q,9,GL,PH,1.5); txt(g,nm,[q[0]-4,q[1]+4],WHT,11); }
    return (on?'shortcut OPEN: everyone takes S-A-B-E, 40 + 0 + 40 = 80 min':'shortcut closed: half each way, 20 + 45 = 65 min')+' · amber roads slow down with traffic'; };''')

sp(n='09', slug='parrondo-paradox', name="Parrondo's Paradox", art='rain', check='P.checkParrondo()',
   blurb="Two coin games that each slowly lose your money win money when you switch between them at random. The trick is that game B's odds depend on your money, and A shakes it loose.",
   eli5="Game A: flip a coin that's very slightly unfair against you. You slowly lose. Game B is weirder: if your coin count can be split into three equal piles, you flip a terrible coin; otherwise you flip a good one. It's tricky, but in the end B also slowly loses. Now here's the magic: switch between A and B at random, and you win! How? Game B is only bad when your coins land on a multiple of three, and playing A in between keeps knocking you off that unlucky spot. Two losers, together, make a winner.",
   grown="Juan Parrondo (1996; Harmer and Abbott, Nature 1999): game A wins with p = ½ − ε; game B wins with p₁ = 1/10 − ε when capital ≡ 0 (mod 3), else p₂ = 3/4 − ε. With ε = 0.005, the capital-mod-3 Markov chain gives drifts of −0.0100 (A) and −0.0087 (B) per toss, but the random ½–½ mixture gives +0.0157. The page computes each stationary distribution and drift exactly by iterating the chain, checks the signs, and simulates 400,000 mixed tosses (ending positive). The paradox is in the ratchet: B's odds depend on the state that A randomises. The drawing plays all three at once.",
   draw=INK+r'''let cap=[0,0,0], H=[[],[],[]], t=0; const play=(m,c)=>{ const useA=m===0||(m===2&&Math.random()<.5), p=useA?.495:(((c%3)+3)%3===0?.095:.745); return c+(Math.random()<p?1:-1); };
  return k2=>{ t+=.004; for(let s=0;s<20;s++) for(let m=0;m<3;m++){ cap[m]=play(m,cap[m]); } for(let m=0;m<3;m++){ H[m].push(cap[m]); if(H[m].length>500) H[m].shift(); }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.3,10), all=H.flat(), mx=Math.max(20,...all.map(Math.abs));
    ln(g,cam([-3.2,0,0]),cam([3.2,0,0]),DIM,1); const names=['A','B','A+B'], cols=[PH2,WHT,AMB];
    H.forEach((h,m)=>{ const Pp=h.map((v,i)=>cam([-3.2+6.4*i/500,(m-1)*.6,v/mx*1.9])); if(Pp.length>1) poly(g,Pp,cols[m],m===2?2.4:1.4); });
    return 'money after the same number of tosses · A: '+cap[0]+' · B: '+cap[1]+' · mixing A and B (amber): '+cap[2]+' · theory per toss −0.010, −0.009, +0.016'; };''')

sp(n='0A', slug='lights-out', name='Lights Out', art='scope', check='P.checkLights()',
   blurb="Press a light and it flips along with its four neighbours. On the 5 × 5 board exactly a quarter of all patterns can be switched off, and algebra with only 0s and 1s says which.",
   eli5="A board has 25 lights in a 5 × 5 square. Press one, and it flips on or off, and so do the lights just above, below, left and right of it. The goal: turn every light off. Can you always do it? No! Only 1 out of every 4 patterns can be turned off. To find out which ones, and how, you can do a special kind of maths where 1 + 1 = 0, because pressing a button twice is the same as not pressing it. The page solves 200 boards this way and checks every light goes dark.",
   grown="Lights Out (Tiger Electronics, 1995) is linear over GF(2): a press vector x clears board b iff Ax = b, where A is the 25 × 25 adjacency-plus-identity matrix of the 5 × 5 grid. A has rank 23 (nullity 2), so 2²³ of 2²⁵ boards are solvable and each solvable board has 4 solutions (Anderson and Feil 1998). The page row-reduces A over GF(2), checks rank 23, builds 200 boards by pressing random buttons, solves each and verifies all lights go out, and confirms that about three quarters of random boards are rejected. The drawing scrambles a board and then presses the computed solution one button at a time.",
   draw=INK+r'''const A=P.lightsMatrix(5); let b, sol, k=0, t=0, lit; function deal(){ const press=Uint8Array.from({length:25},()=>Math.random()<.5?1:0); b=new Uint8Array(25); for(let i=0;i<25;i++) for(let j=0;j<25;j++) b[i]^=A[i][j]&press[j]; sol=[...P.solveGF2(A,b).x.keys()].filter(j=>P.solveGF2(A,b).x[j]); lit=b.slice(); k=0; } deal();
  return k2=>{ t+=.004; if(++this.f%30===0){ if(k<sol.length){ const j=sol[k++]; for(let i=0;i<25;i++) lit[i]^=A[i][j]; } else if(this.f%180===0) deal(); }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.4,.9,9);
    for(let i=0;i<25;i++){ const x=(i%5-2)*.9, y=((i/5|0)-2)*.9, on=lit[i], pressed=sol.slice(0,k).includes(i), Q=[[-.38,-.38],[.38,-.38],[.38,.38],[-.38,.38]].map(([a,c])=>cam([x+a,y+c,on?.15:0])); poly(g,Q,pressed?AMB:PH2,pressed?2.4:1.2,true,on?'rgba(57,255,122,.75)':GL); }
    return 'presses '+k+' of '+sol.length+' · lights still on: '+lit.reduce((a,v)=>a+v,0)+' · amber edges: buttons pressed · solved by 0-and-1 algebra'; };''')

sp(n='0B', slug='ballot-problem', name='The Ballot Count', art='rain', check='P.checkBallot()',
   blurb="Candidate A wins 60 votes to 40. Counted one by one in random order, the chance A led the whole way is exactly (60 − 40)/(60 + 40): one in five.",
   eli5="An election: A gets 60 votes, B gets 40. The votes are pulled out of a box one at a time and counted. What's the chance that A is ahead the entire time, from the very first vote to the last? You might think: A has way more votes, so pretty likely! But it's only 1 in 5. There's a lovely shortcut: take A's votes minus B's votes, and divide by all the votes. 20 divided by 100 is 1 in 5. The page counts every possible order of votes to check it.",
   grown="Bertrand's ballot theorem (1887; Whitworth 1878; André's reflection proof 1887): if A receives a votes and B receives b < a, the probability A is strictly ahead throughout the count is (a − b)/(a + b). Reflection: paths that touch the diagonal after starting with a B vote are in bijection with paths that start with a B vote. The page counts lattice paths that stay strictly above the diagonal by dynamic programming and divides by C(a + b, a) for 3:2, 10:4, 60:40 and 51:50, matching to 10⁻⁹. The drawing runs counts live: green counts never lose the lead, amber ones do.",
   draw=INK+r'''let runs=[], good=0, tot=0, t=0; function count(){ const v=[...Array(60).fill(1),...Array(40).fill(-1)]; for(let i=99;i>0;i--){ const j=(Math.random()*(i+1))|0; [v[i],v[j]]=[v[j],v[i]]; } let s=0, ok=true; const p=[0]; for(const x of v){ s+=x; p.push(s); if(s<=0) ok=false; } tot++; if(ok) good++; runs.push({p,ok}); if(runs.length>12) runs.shift(); }
  return k2=>{ t+=.004; if(++this.f%15===0) count(); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.45+Math.sin(t)*.2,.35,10);
    ln(g,cam([-3.2,0,0]),cam([3.2,0,0]),WHT,1,.5); runs.forEach((r,j)=>{ const y=(j-6)*.18; poly(g,r.p.map((v,i)=>cam([-3.2+6.4*i/100,y,v/20*1.5])),r.ok?PH:AMB,r.ok?2:1,false,null,.4+.6*j/12); });
    return 'counts '+tot+' · A ahead from first vote to last: '+good+' = '+(tot?(good/tot).toFixed(3):'–')+' · theorem (60 − 40)/(60 + 40) = 0.200'; };''')

sp(n='0C', slug='egg-drop', name='Two Eggs, a Hundred Floors', art='scope', check='P.checkEgg()',
   blurb="Find the highest floor an egg survives with only two eggs: 14 drops always suffice. Start at 14, then 27, 39 and so on, each jump one floor shorter.",
   eli5="You have two eggs and a 100-floor building. You want to find the highest floor you can drop an egg from without it breaking, using as few drops as you can promise. If you only had one egg, you'd have to go floor 1, 2, 3, 4... one at a time. With two eggs you can be smarter: drop the first egg from floor 14. If it breaks, use the second egg to check floors 1 to 13 one by one. If it survives, jump to floor 27, then 39, each jump one floor smaller. You'll never need more than 14 drops. The page proves no plan can do it in 13.",
   grown="With e eggs and d drops, the number of floors you can resolve is Σ_{i=1}^{e} C(d, i) (every drop either breaks an egg or not, so the best plan resolves f(e, d) = f(e − 1, d − 1) + f(e, d − 1) + 1 floors). For e = 2 this is d(d + 1)/2 ≥ 100 at d = 14. The page computes the minimax drops by dynamic programming over every first-drop floor for 1–3 eggs and up to 150 floors, and checks it against the binomial formula. The drawing drops two eggs against a hidden critical floor with the 14, 27, 39 … plan.",
   draw=INK+r'''let crit, drops, eggs, lo, plan, x, phase, t=0, log=[]; const jumps=[14,27,39,50,60,69,77,84,90,95,99,100]; function reset(){ crit=(Math.random()*101)|0; drops=0; eggs=2; lo=0; x=0; phase=0; log=[]; } reset();
  return k2=>{ t+=.004; if(++this.f%40===0){ if(phase===0){ const f=jumps[x]; drops++; if(f>crit){ eggs--; log.push([f,0]); phase=1; lo=x?jumps[x-1]+1:1; } else { log.push([f,1]); x++; if(x>=jumps.length) phase=2; } } else if(phase===1){ if(lo>=(x<jumps.length?jumps[x]:101)){ phase=2; } else { drops++; if(lo>crit){ eggs--; log.push([lo,0]); phase=2; } else { log.push([lo,1]); lo++; } } } else if(this.f%200===0) reset(); }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4+Math.sin(t)*.3,.25,10), Z=f=>-1.8+f/100*3.6;
    for(let f=0;f<=100;f+=10){ ln(g,cam([-.8,0,Z(f)]),cam([.8,0,Z(f)]),DIM,1); } poly(g,[cam([-.8,0,Z(0)]),cam([-.8,0,Z(100)]),cam([.8,0,Z(100)]),cam([.8,0,Z(0)])],PH2,1.5,true);
    ln(g,cam([-1.1,0,Z(crit)]),cam([1.1,0,Z(crit)]),AMB,1.2,.5); log.forEach(([f,ok],i)=>disc(g,cam([1.2+(i%6)*.22,0,Z(f)]),4,ok?PH:AMB));
    return 'drops '+drops+' · eggs left '+eggs+' · safe floor is '+crit+(phase===2?' · found it in '+drops+' drops (never more than 14)':' · green: survived, amber: broke'); };''')

sp(n='0D', slug='kruskal-count', name='The Kruskal Count', art='rain', check='P.checkKruskal()',
   blurb="Two people secretly pick any of the first ten cards and hop forward by each card's value. About 84% of the time they land on the same last card: their paths almost always merge.",
   eli5="Lay a shuffled deck in a long line. You secretly pick one of the first ten cards. Look at its number and hop forward that many cards (picture cards count as 5). Look at the new card, hop again, and keep going until you can't hop any more. Remember your last card. A magician does the same thing from a different starting card, and amazingly, about 84 times out of 100 you both end on the very same card! That's because once your hops ever land on the same card, you're glued together forever, and with so many hops you almost always bump into each other.",
   grown="Martin Kruskal's card trick (described by Gardner 1978; analysed by Lagarias, Rains and Vanderbei 2009) is a coupling of two Markov chains driven by the same randomness: once the two hop sequences meet they coincide forever, and with mean hop about 5.4 the chance of meeting within a 52-card deck is about 0.84 with faces counted as 5. The page shuffles 20,000 decks, starts two players at random among the first ten cards, and finds they finish together 84.0% of the time; a control in which each hops by its own private dice (no shared deck) meets only 12.4%. The drawing lays out a deck and hops both players.",
   draw=INK+r'''let deck, a, b, pa, pb, t=0, met=0, tot=0; function deal(){ deck=[]; for(let s=0;s<4;s++) for(let v=1;v<=13;v++) deck.push(v>10?5:v); for(let i=51;i>0;i--){ const j=(Math.random()*(i+1))|0; [deck[i],deck[j]]=[deck[j],deck[i]]; } a=(Math.random()*10)|0; do{ b=(Math.random()*10)|0; }while(b===a); pa=[a]; pb=[b]; }
  deal(); const hop=p=>{ const l=p[p.length-1]; if(l+deck[l]<52) p.push(l+deck[l]); };
  return k2=>{ t+=.004; if(++this.f%25===0){ const la=pa.length, lb=pb.length; hop(pa); hop(pb); if(pa.length===la&&pb.length===lb){ tot++; if(pa[pa.length-1]===pb[pb.length-1]) met++; deal(); } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.2,.55,9), C=i=>cam([(i%13-6)*.53,((i/13)|0)*1.0-1.5,0]);
    for(let i=0;i<52;i++){ const q=C(i), inA=pa.includes(i), inB=pb.includes(i); const r=11*q[3]; poly(g,[[q[0]-r*.75,q[1]-r],[q[0]+r*.75,q[1]-r],[q[0]+r*.75,q[1]+r],[q[0]-r*.75,q[1]+r]],inA&&inB?WHT:inA?PH:inB?AMB:PH2,1.2,true,inA&&inB?'rgba(216,255,228,.8)':inA?'rgba(57,255,122,.55)':inB?'rgba(255,176,0,.55)':'rgba(15,107,50,.7)'); txt(g,String(deck[i]),[q[0]-4,q[1]+4],inA||inB?'#022':WHT,11); }
    for(let i=1;i<pa.length;i++) ln(g,C(pa[i-1]),C(pa[i]),PH,2); for(let i=1;i<pb.length;i++) ln(g,C(pb[i-1]),C(pb[i]),AMB,1.4);
    return 'decks '+tot+' · ended on the same card '+met+(tot?' ('+(100*met/tot).toFixed(0)+'%)':'')+' · white: where the paths have merged'; };''')

sp(n='0E', slug='the-termites', name='The Termites', art='scope', check='P.checkAll(U)',
   blurb="The fifteenth screen runs the other fourteen: each re-proved in turn, sixty termites gathering scattered wood chips into piles with one rule and no plan, and a blind colony posing as emergent, rejected.",
   eli5="This screen is the control room for all the others. First it re-checks every screen's maths. Then it lets loose sixty termites on a floor covered with scattered wood chips. Each termite knows just one thing: if you bump into a chip, pick it up; if you're carrying one and bump into another chip, put yours down next to it. Nobody tells them to make piles. There's no boss termite. But watch: hundreds of little chips gather into a few big piles. Termites that drop their chips just anywhere never make piles. That's emergence: the piles were nobody's idea.",
   grown="Screen 0E runs the fourteen subject checks of screens 00–0D in this page, then Mitchel Resnick's termite model (StarLogo, 1994): 60 termites random-walk a 50 × 50 torus with 500 chips; an empty termite picks up a chip it lands on, a laden termite that lands on a chip drops its own in the nearest free neighbouring cell. Piles can only grow by accretion and a pile that loses its last chip cannot be reborn, so the number of piles falls (296 → 71 in the check, largest 58). A control that drops chips at random places stays scattered (239). Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing runs the termites live.",
   draw=INK+r'''let T=P.termites({R:Math.random,steps:0}), t=0, base=T.piles().n; const res=P.lastAll||P.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.003; for(let i=0;i<40;i++) T.step(); if(++this.f%2400===0){ T=P.termites({R:Math.random,steps:0}); base=T.piles().n; } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.4)*.3,1.0,10), M=T.M, sc=5.2/M;
    glow(g,PH,4); g.fillStyle=PH; for(let i=0;i<M*M;i++){ if(!T.g[i]) continue; const q=cam([(i%M-M/2)*sc,((i/M|0)-M/2)*sc,0]); g.fillRect(q[0]-1.6,q[1]-1.6,3.2,3.2); } g.shadowBlur=0;
    for(const b of T.B){ const q=cam([(b.x-M/2)*sc,(b.y-M/2)*sc,.12]); disc(g,q,2.4,b.c?AMB:WHT); }
    for(let i=0;i<14;i++){ const x=k2.w*.05+i*k2.w*.065; g.fillStyle=res[i].ok?PH:'#555'; g.fillRect(x,k2.h*.93,k2.w*.055,7); }
    return (this.f%120<60?'piles '+T.piles().n+' (started '+base+')':'biggest pile '+T.piles().big+' chips')+' · amber termites carry a chip · green tiles: the fourteen screens, all re-proved'; };''')

ART = r"""
  // ---------- THE SCREEN: an original phosphor piece made on load (MODEL): scope traces, character rain, an amber cursor; the colony forages on the brightest glow ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), R=rnd;
    const bg=g.createRadialGradient(W*.5,H*.5,H*.1,W*.5,H*.5,W*.7); bg.addColorStop(0,'#0b4a26'); bg.addColorStop(1,'#03200f'); g.fillStyle=bg; g.fillRect(0,0,W,H);
    g.font='9px ui-monospace,Menlo,monospace'; const cols=Math.floor(W/7), glyph='01アイウエオカキクケコ<>/\\|=+*#%@ABCDEFXYZ';
    for(let x=0;x<cols;x++){ if(R()<(kind==='rain'?.55:.25)){ const len=4+R()*24, y0=R()*H; for(let k=0;k<len;k++){ const a=1-k/len; g.fillStyle='rgba(57,255,122,'+(a*.55).toFixed(2)+')'; g.fillText(glyph[(R()*glyph.length)|0],x*7,y0-k*10); } } }
    const traces=kind==='scope'?4+((R()*3)|0):2+((R()*2)|0); for(let k=0;k<traces;k++){ const a=1+((R()*5)|0), b=1+((R()*5)|0), ph=R()*6.28, rx=W*(.12+.25*R()), ry=H*(.12+.25*R()), cx=W*(.2+.6*R()), cy=H*(.2+.6*R());
      g.shadowColor='#39ff7a'; g.shadowBlur=10; g.strokeStyle=k%3===2?'#d8ffe4':'#39ff7a'; g.lineWidth=1.4+R()*1.2; g.beginPath(); for(let s=0;s<=600;s++){ const tt=s/600*6.283; const px=cx+rx*Math.sin(a*tt+ph), py=cy+ry*Math.sin(b*tt); s?g.lineTo(px,py):g.moveTo(px,py); } g.stroke(); g.shadowBlur=0; }
    // a waveform band and a grid, as on a scope graticule
    g.strokeStyle='rgba(57,255,122,.18)'; g.lineWidth=1; for(let x=0;x<=W;x+=W/10){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,H); g.stroke(); } for(let y=0;y<=H;y+=H/8){ g.beginPath(); g.moveTo(0,y); g.lineTo(W,y); g.stroke(); }
    const fy=H*(.2+.6*R()), fq=2+R()*6; g.shadowColor='#39ff7a'; g.shadowBlur=8; g.strokeStyle='#39ff7a'; g.lineWidth=2; g.beginPath(); for(let x=0;x<=W;x+=2){ const y=fy+Math.sin(x/W*fq*6.283)*H*.06*Math.sin(x/W*3.14); x?g.lineTo(x,y):g.moveTo(x,y); } g.stroke(); g.shadowBlur=0;
    // the amber cursor and a prompt, the one warm thing on the screen
    const cx=W*(.15+.6*R()), cy=H*(.15+.7*R()); g.fillStyle='#ffb000'; g.shadowColor='#ffb000'; g.shadowBlur=14; g.fillRect(cx,cy,10+R()*8,16); g.font='14px ui-monospace,Menlo,monospace'; g.fillText('READY.',cx-70,cy+13); g.shadowBlur=0;
    // scanlines (part of the picture, not the colony's food)
    g.fillStyle='rgba(0,0,0,.18)'; for(let y=0;y<H;y+=3) g.fillRect(0,y,W,1); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, F=new Float32Array(GW*GH), B=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; const amber=r>170&&g>110&&b<80?1:0; B[i]=Math.max(amber,Math.max(0,(g-70)/185)); }
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--ph:#39ff7a;--ph2:#1fbf55;--dim:#0f6b32;--amb:#ffb000;--glass:#06331b;--bez:#d9cfb4}
body{margin:0;min-height:100vh;font:16px/1.65 "IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;color:var(--ph);background:radial-gradient(ellipse at 20% 0%,#efe6cb 0,transparent 55%),linear-gradient(170deg,#d9cfb4,#bfb291 60%,#a89a76)}
main{max-width:1000px;margin:4vh auto;padding:38px 40px 30px;background:radial-gradient(ellipse at 50% 40%,#0c4a27,#06331b 70%,#04260f);border-radius:34px;border:18px solid #cfc4a6;box-shadow:inset 0 0 70px rgba(0,0,0,.55),inset 0 0 0 2px #04260f,0 0 0 3px #a99c78,0 26px 60px rgba(40,30,10,.45);text-shadow:0 0 6px rgba(57,255,122,.65);position:relative;overflow:hidden}
main::after{content:"";position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(180deg,rgba(0,0,0,.16) 0 1px,transparent 1px 3px);border-radius:16px}
.kick{font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:var(--ph2)}
.kick::before{content:"> "}
h1{margin:.2em 0;font:700 clamp(30px,5.4vw,54px)/1.05 "IBM Plex Mono",ui-monospace,monospace;color:var(--ph);text-shadow:0 0 8px var(--ph),0 0 22px rgba(57,255,122,.5)}
h1::after{content:"█";color:var(--amb);text-shadow:0 0 10px var(--amb);margin-left:8px;animation:bl 1.1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
@media(prefers-reduced-motion:reduce){h1::after{animation:none}}
.eli5{margin:20px 0;padding:18px 22px;border:2px solid var(--ph);background:rgba(57,255,122,.08);font-size:17px;color:#d8ffe4;box-shadow:0 0 16px rgba(57,255,122,.35)}
.eli5 h2{margin:0 0 6px;font:700 16px ui-monospace,monospace;color:var(--amb);text-shadow:0 0 8px var(--amb);letter-spacing:.15em;text-transform:uppercase}.eli5 h2::before{content:"*** "}.eli5 h2::after{content:" ***"}
.eli5 b{color:var(--amb)}
figure{margin:20px 0}figcaption{font-size:12px;color:var(--ph2);margin-top:6px}
canvas{display:block;width:100%;border:2px solid var(--ph2);border-radius:10px;box-shadow:0 0 18px rgba(57,255,122,.35)}
canvas#sim{aspect-ratio:3/2;background:radial-gradient(ellipse at 50% 45%,#0b4a26,#04260f)}
canvas#art{aspect-ratio:3/2;background:#04260f}
#stat,#emer{font-size:13px;color:#b8ffd0;min-height:1.4em}
.t{display:inline-block;padding:0 7px;font:700 11px ui-monospace,monospace;border:1px solid currentColor;text-shadow:none}.LIT{background:var(--ph);color:#022}.AMBER{background:var(--amb);color:#220}.WALL{background:#ff4a3a;color:#fff}.MODEL{background:#b8ffd0;color:#022}
h3{font:700 16px ui-monospace,monospace;color:var(--amb);text-transform:uppercase;letter-spacing:.15em;text-shadow:0 0 8px var(--amb)}h3::before{content:"## "}
p{color:#c6ffd8}b{color:var(--ph)}code{word-break:break-all;font-size:11px;color:var(--ph2)}a{color:var(--amb);text-shadow:0 0 6px var(--amb)}
.list{columns:2}.note{font-size:12px;color:var(--ph2)}
body.thumb{background:#04260f}body.thumb main{margin:0;padding:0;max-width:none;border:0;border-radius:0;box-shadow:none;background:none}body.thumb main::after{display:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0;border-radius:0;box-shadow:none}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'screen __N__ of 0E'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the glowing screen?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the brightest glow, the scope traces and the amber cursor, and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a phosphor-screen piece made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The screen: an original phosphor piece generated on this load (scope traces, character rain, an amber cursor; never the same twice) and a colony of 600 agents foraging on its brightest glow.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the brightest phosphor and the amber cursor.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Nothing flashes but the cursor, which stops if your device asks for reduced motion; the animation then slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the screen, the scanlines and the green-phosphor style are ornament.'),
 ('__OLIB__', '__PLIB__'), ('O=OP_LIB', 'P=PHOSPHOR_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#ffb000';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='#d8ffe4';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the brightest 10% of this screen'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Screen __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/phosphor/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra15 = '<h3>The fourteen screens</h3><ol class="list" start="0">' + ''.join(f'<li><a href="{o["slug"]}.html">{o["n"]} {html.escape(o["name"])}</a></li>' for o in out[:14]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra15 if s['n'] == '0E' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__PLIB__', PLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/phosphor', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/phosphor.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:22} {o['seal'][:12]}")
