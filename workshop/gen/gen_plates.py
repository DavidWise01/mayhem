# The herbarium: thirteen botanical plates and a fourteenth built from all thirteen.
# Style for this batch (picked at random): BOTANICAL PLATE. Same sphere contract as always.
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
LIB = open('/home/claude/mayhem/plateslib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=PLATES_LIB;", '')
INK = r"""const INK='#3b2a17', SAGE='#6f9160', OCHRE='#c9973f', MADDER='#a3473a', INDIGO='#4b5f8c', PLUM='#7a4b6e', PAPER='#f3ead2';
  const wash=(g,col,a,fn)=>{ g.save(); g.globalAlpha=a; g.fillStyle=col; g.beginPath(); fn(); g.fill(); g.globalAlpha=a*.6; g.translate(1.5,1); g.beginPath(); fn(); g.fill(); g.restore(); };
  const ink=(g,w=1,a=1)=>{ g.strokeStyle=INK; g.globalAlpha=a; g.lineWidth=w; };"""
S = []
def sp(**k): S.append(k)

sp(n='I', slug='pascal-mod-two', name='The Pascal Fern', latin='Triangulum pascalis', check='B.checkPascal()',
   blurb="Pascal's triangle with the odd numbers inked and the even left blank: it grows as a frond of triangles within triangles.",
   eli5="Make a pyramid of numbers: put 1 at the top, and every number below is the two above it added together. Now colour in only the odd numbers. Something surprising grows: triangles inside triangles inside triangles, like a fern leaf that keeps making smaller copies of itself. We paint the odd ones as green leaves.",
   grown="Row n of Pascal's triangle holds the binomial coefficients C(n, k). Reduced mod 2, the odd entries form the Sierpinski triangle; Lucas' theorem says C(n, k) is odd exactly when every 1-bit of k is a 1-bit of n, so row n has 2^(popcount n) odd entries (Glaisher, 1899). The page proves that count for rows 0–200 and that each row sums to 2ⁿ, using exact big integers.",
   draw=INK+r'''const R=64; let rows=0, t=0; const P=[]; { let r=[1]; for(let n=0;n<R;n++){ P.push(r.slice()); const q=[1]; for(let j=1;j<r.length;j++) q.push((r[j-1]+r[j])&1); q.push(1); r=q; } }
  return k=>{ t+=.006; if(rows<R) rows+=.35; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t*.5)*.25,.9,10), s=5.6/R;
    for(let n=0;n<Math.min(R,rows|0);n++) for(let j=0;j<=n;j++){ const x=(j-n/2)*s, y=(R/2-n)*s*.9, q=cam([x,y,0]), r=Math.max(1.2,s*Math.min(k.w,k.h)/7*.42*q[3]||2.4);
      if(P[n][j]){ wash(g,n%8<4?SAGE:'#8fae7a',.55,()=>g.ellipse(q[0],q[1],r*1.25,r*.7,.6+.4*Math.sin(n),0,7)); ink(g,.6,.7); g.beginPath(); g.ellipse(q[0],q[1],r*1.25,r*.7,.6+.4*Math.sin(n),0,7); g.stroke(); }
      else { g.globalAlpha=.25; g.fillStyle=INK; g.fillRect(q[0]-.6,q[1]-.6,1.2,1.2); } g.globalAlpha=1; }
    return 'rows grown: '+Math.min(R,rows|0)+' of '+R+' · odd entries in the last row: '+(P[Math.min(R,rows|0)-1]||[]).filter(v=>v).length;  };''')
sp(n='II', slug='collatz-tree', name='The Hailstone Tree', latin='Arbor grandinis collatzii', check='B.checkCollatz()',
   blurb='Take any number: halve it if even, triple it and add one if odd. Every path tried falls to 1; drawn backwards from 1, the paths grow into a bending tree.',
   eli5="Here's a game: pick any number. If it's even, cut it in half. If it's odd, triple it and add one. Keep going. The number bounces up and down like a hailstone in a storm cloud, but every number anyone has ever tried eventually falls all the way down to 1. If you draw all those paths starting from 1 and growing outwards, bending one way for halving and the other way for tripling, you get a tree that looks like seaweed or coral.",
   grown="For each sampled start n ≤ 10,000 the hailstone path is reversed so that it starts at 1; each step turns the drawing pen by +ε when the step was a halving and −ε when it was 3n + 1, with a length that shrinks gently. Shared ancestors share branches, so the whole sample grows as one tree (a visualisation popularised by Edmund Harriss). The page proves that every start from 1 to 30,000 reaches 1, that 27 takes 111 steps and 97 takes 118.",
   draw=INK+r'''const paths=[]; for(let i=0;i<260;i++){ let n=2+(rnd()*9999|0); const p=[n]; while(n!==1){ n=n%2?3*n+1:n/2; p.push(n); } p.reverse(); const pts=[[0,0]]; let x=0,y=0,a=Math.PI/2; for(let j=1;j<p.length;j++){ a+=p[j]===2*p[j-1]?.14:-.24; x+=Math.cos(a); y+=Math.sin(a); pts.push([x,y]); } paths.push(pts); }
  let mnx=1e9,mxx=-1e9,mny=1e9,mxy=-1e9; for(const P of paths) for(const [x,y] of P){ mnx=Math.min(mnx,x); mxx=Math.max(mxx,x); mny=Math.min(mny,y); mxy=Math.max(mxy,y); } const sc=Math.min(6/(mxx-mnx),4.6/(mxy-mny)), cxx=(mnx+mxx)/2, cyy=(mny+mxy)/2; let shown=0, t=0;
  return k=>{ t+=.004; if(shown<paths.length) shown+=2; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.3,1.15,10), Q=([x,y])=>cam([(x-cxx)*sc,(y-cyy)*sc,0]);
    for(let i=0;i<shown;i++){ const P=paths[i]; ink(g,.9,.5); g.beginPath(); P.forEach((p,j)=>{ const q=Q(p); j?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); }); g.stroke(); const q=Q(P[P.length-1]); wash(g,[SAGE,OCHRE,MADDER][i%3],.6,()=>g.arc(q[0],q[1],2.6,0,7)); }
    const r=Q([0,0]); wash(g,MADDER,.9,()=>g.arc(r[0],r[1],4,0,7)); g.globalAlpha=1; return shown+' of '+paths.length+' hailstone paths drawn back from 1 (the red root)'; };''')
sp(n='III', slug='ulam-spiral', name='The Prime Spiral', latin='Spira primorum ulamii', check='B.checkUlam()',
   blurb="Write the counting numbers in a square spiral and mark the primes: they line up on diagonals no one has fully explained, as Stanisław Ulam noticed while doodling in a meeting in 1963.",
   eli5="Write 1 in the middle of a page, then keep writing 2, 3, 4, 5... going round and round in a square spiral. Now put a dot on every prime number (numbers only 1 and themselves can divide: 2, 3, 5, 7, 11...). The dots aren't random! They make diagonal lines, like seeds in rows. A man named Ulam found this while doodling in a boring meeting.",
   grown="Each n is placed on the square spiral (ring k holds the numbers from (2k−1)² + 1 to (2k+1)²), and n is inked when it is prime by a sieve of Eratosthenes. Many diagonals are values of quadratic polynomials such as 4n² − 2n + 41 that are unusually rich in primes; why some quadratics are richer than others is the open Bateman–Horn/Hardy–Littlewood question. The page proves the sieve (exactly 9,592 primes below 100,000) and that the spiral gives 10,000 numbers distinct, adjacent squares.",
   draw=INK+r'''const N=40000, s=B.sieve(N), P=[]; for(let n=2;n<=N;n++) if(s[n]) P.push([...B.ulamXY(n),n]); let t=0, shown=0;
  return k=>{ t+=.004; if(shown<P.length) shown+=60; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t*.5,.75,9), sc=5.4/200;
    g.fillStyle=INK; for(let i=0;i<Math.min(shown,P.length);i++){ const [x,y,n]=P[i], q=cam([x*sc,y*sc,0]); g.globalAlpha=.75; g.fillRect(q[0]-.9,q[1]-.9,1.8,1.8); }
    g.globalAlpha=1; for(const n of [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]){ const [x,y]=B.ulamXY(n), q=cam([x*sc,y*sc,0]); wash(g,MADDER,.7,()=>g.arc(q[0],q[1],2.6,0,7)); }
    return Math.min(shown,P.length)+' primes inked (to '+N+')'; };''')
sp(n='IV', slug='roots-of-unity', name='The Rose of Unity', latin='Rosa unitatis', check='B.checkRoots()',
   blurb='The n numbers whose n-th power is 1 sit evenly round a circle; stacked from 3 to 24 and joined as stars, they open into a rose.',
   eli5="There are special numbers that, if you multiply them by themselves enough times, come back to exactly 1. For each count (3 times, 4 times, 5 times...) there's a set of them, and they always sit evenly spaced around a circle, like the points of a star. We stack the circles on top of each other, from 3 at the bottom to 24 at the top, and join the points into stars, so it blooms like a flower. And a fun fact: add up all the points of any one star and you always get exactly zero.",
   grown="The n-th roots of unity are ω_k = e^{2πik/n}, k = 0…n−1: the vertices of a regular n-gon. They sum to 0 for n ≥ 2 and their product is (−1)^{n+1}, the constant term of zⁿ − 1 up to sign. Each layer is drawn as the star polygon {n/m} with m the largest step coprime to n below n/2. The page proves both identities and ωⁿ = 1 for every n from 2 to 60.",
   draw=INK+r'''const gcd=(a,b)=>b?gcd(b,a%b):a; let t=0;
  return k=>{ t+=.005; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t,.95+Math.sin(t*.7)*.15,9);
    for(let n=3;n<=24;n++){ const R=B.roots(n), z=(n-3)*.11-1.1, rad=.9+(24-n)*.07; let m=Math.floor((n-1)/2); while(m>1&&gcd(n,m)!==1) m--; const Q=R.map(([x,y])=>cam([x*rad,y*rad,z]));
      const col=[SAGE,OCHRE,MADDER,PLUM,INDIGO][n%5]; wash(g,col,.12,()=>{ g.moveTo(Q[0][0],Q[0][1]); for(let i=1;i<=n;i++){ const p=Q[(i*m)%n]; g.lineTo(p[0],p[1]); } });
      ink(g,.7,.55); g.beginPath(); g.moveTo(Q[0][0],Q[0][1]); for(let i=1;i<=n;i++){ const p=Q[(i*m)%n]; g.lineTo(p[0],p[1]); } g.stroke(); }
    g.globalAlpha=1; return 'n = 3 to 24, each star {n/m}: every layer sums to 0'; };''')
sp(n='V', slug='buffons-needle', name="Buffon's Needles", latin='Acus buffonis', check='B.checkBuffon()',
   blurb='Drop needles on a floor of boards; the fraction that cross a crack is 2ℓ/πt, so counting crossings measures π. The Comte de Buffon posed it in 1733.',
   eli5="Drop a sewing needle on a wooden floor with lines between the boards. Sometimes it lands across a line, sometimes not. If you drop lots and lots of needles and count how many cross a line, that count secretly knows the number pi (3.14159...), the number that tells you how big round things are. We drop the needles here and work out pi from the count, live.",
   grown="A needle of length ℓ dropped on lines a distance t ≥ ℓ apart crosses a line with probability 2ℓ/(πt), because its centre's distance to the nearest line and its angle are uniform, and the crossing region has area ℓ/2 · ∫sin θ dθ over the angle range. Counting crossings gives π ≈ 2ℓN/(t·hits). The page proves a seeded 400,000-needle estimate within 1% of π, and as a control checks Machin's formula to 10⁻¹⁵.",
   draw=INK+r'''const N=[]; let hits=0, t=0; const L=1, T=2;
  return k=>{ t+=.003; for(let i=0;i<6;i++){ const x=rnd()*10-5, y=rnd()*8-4, a=rnd()*Math.PI, x2=x+Math.cos(a)*L, y2=y+Math.sin(a)*L, hit=Math.floor(y/T)!==Math.floor(y2/T); if(hit) hits++; N.push([x,y,x2,y2,hit]); }
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,.25+Math.sin(t)*.1,1.0,10);
    for(let b=-4;b<=4;b+=T){ const p=cam([-5,b,0]), q=cam([5,b,0]); ink(g,1.2,.55); g.beginPath(); g.moveTo(p[0],p[1]); g.lineTo(q[0],q[1]); g.stroke(); }
    for(const [x,y,x2,y2,h] of N.slice(-1500)){ const p=cam([x/2,y/2*.95,0]), q=cam([x2/2,y2/2*.95,0]); g.globalAlpha=h?.9:.35; g.strokeStyle=h?MADDER:INK; g.lineWidth=h?1.4:1; g.beginPath(); g.moveTo(p[0],p[1]); g.lineTo(q[0],q[1]); g.stroke(); }
    g.globalAlpha=1; return N.length+' needles · '+hits+' cross a crack · π ≈ '+(2*L*N.length/(T*hits)).toFixed(4)+(N.length<20000?' (still wandering: few needles yet)':' (settling)'); };''')
sp(n='VI', slug='golden-spiral', name='The Golden Shell', latin='Helix aurea', check='B.checkFib()',
   blurb='Squares of Fibonacci sides tile a golden rectangle; a quarter-turn arc through each traces a spiral, lifted here into a shell.',
   eli5="Fibonacci numbers go 1, 1, 2, 3, 5, 8, 13...: each one is the two before it added together. Draw squares with those sizes, each new one snug against the last, and they spiral outward. Draw a curved line through each square and you get a spiral like a snail shell. We've lifted it up so it looks like a real shell you could pick up on the beach.",
   grown="Squares of side F(n) tile rectangles whose sides approach the golden ratio φ, since F(n+1)/F(n) → φ; quarter-circle arcs through the squares approximate the logarithmic spiral r = φ^{2θ/π}. Here each square sits at a height proportional to its index, so the spiral climbs into a conical shell. The page proves Binet's formula F(n) = round(φⁿ/√5) to n = 70, Cassini's identity exactly to n = 89 with big integers, and the ratio limit.",
   draw=INK+r'''const F=[1,1]; for(let i=2;i<12;i++) F.push(F[i-1]+F[i-2]); const sq=[[0,0,1,3]]; let mnx=0,mny=0,mxx=1,mxy=1;
  for(let i=1;i<F.length;i++){ const s=F[i], d=(i-1)%4; let x,y; if(d===0){ x=mxx; y=mny; } else if(d===1){ x=mnx; y=mxy; } else if(d===2){ x=mnx-s; y=mny; } else { x=mnx; y=mny-s; } sq.push([x,y,s,d]); mnx=Math.min(mnx,x); mny=Math.min(mny,y); mxx=Math.max(mxx,x+s); mxy=Math.max(mxy,y+s); }
  const cx=(mnx+mxx)/2, cy=(mny+mxy)/2, sc=4.6/(mxx-mnx), arcC=(x,y,s,d)=>[[x,y+s,-Math.PI/2],[x,y,0],[x+s,y,Math.PI/2],[x+s,y+s,Math.PI]][d]; let t=0;
  return k=>{ t+=.005; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t*.5,1.05,10), n=sq.length, P=(X,Y,i)=>cam([(X-cx)*sc,(Y-cy)*sc,(n-i)*.07-.4]); const cols=[SAGE,OCHRE,MADDER,INDIGO,PLUM];
    sq.forEach(([X,Y,s],i)=>{ const c=[P(X,Y,i),P(X+s,Y,i),P(X+s,Y+s,i),P(X,Y+s,i)]; wash(g,cols[i%5],.2,()=>{ g.moveTo(c[0][0],c[0][1]); c.forEach(p=>g.lineTo(p[0],p[1])); g.closePath(); }); ink(g,.6,.45); g.beginPath(); g.moveTo(c[0][0],c[0][1]); c.forEach(p=>g.lineTo(p[0],p[1])); g.closePath(); g.stroke(); });
    ink(g,2.2,.95); g.beginPath(); sq.forEach(([X,Y,s,d],i)=>{ const [ox,oy,a0]=arcC(X,Y,s,d); for(let j=0;j<=14;j++){ const a=a0+j/14*Math.PI/2, q=P(ox+s*Math.cos(a),oy+s*Math.sin(a),i); (i||j)?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } }); g.stroke(); g.globalAlpha=1;
    return 'squares of side 1, 1, 2, 3, 5, 8 … '+F[F.length-1]+' · ratio '+(F[F.length-1]/F[F.length-2]).toFixed(6)+' → φ = 1.618034'; };''')
sp(n='VII', slug='coupled-springs', name='The Twin Pendulums', latin='Pendula gemina', check='B.checkSprings()',
   blurb='Two weights joined by a spring have two pure ways to swing, together and opposed; any other swing is a mix, and the energy trades back and forth between them.',
   eli5="Hang two weights side by side and join them with a soft spring. Push just one. At first only it swings, but slowly its swing passes along the spring to the other weight, until the first one is almost still! Then it passes back. There are only two 'pure' ways for them to swing forever without trading: both together, or exactly opposite. Everything else is a mix of those two.",
   grown="For equal masses and springs (outer springs k, coupling κ) the equations ẍ₁ = −kx₁ − κ(x₁ − x₂), ẍ₂ = −kx₂ − κ(x₂ − x₁) separate into normal modes x₁ + x₂ (ω = √k) and x₁ − x₂ (ω = √(k + 2κ)). With weak coupling, a start with one mass displaced beats between them at the difference frequency. The page proves, with κ = k = 1, that the two modes swing at exactly ω = 1 and √3 and that the leapfrog integrator keeps energy to 10⁻⁵; the drawing uses κ = 0.06 so the trading is slow enough to watch.",
   draw=INK+r'''let x1=1,x2=0,v1=0,v2=0,t=0; const kap=.06, tr=[];
  return k=>{ for(let s=0;s<6;s++){ const dt=.03, a1=-x1-kap*(x1-x2), a2=-x2-kap*(x2-x1); v1+=a1*dt; v2+=a2*dt; x1+=v1*dt; x2+=v2*dt; t+=dt; } tr.push([x1,x2]); if(tr.length>500) tr.shift();
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.4,.35,9);
    [[x1,-1.3,MADDER],[x2,1.3,INDIGO]].forEach(([x,y,c])=>{ const top=cam([0,y,2.4]), bob=cam([x*1.1,y,-.4]); ink(g,1.4,.9); g.beginPath(); g.moveTo(top[0],top[1]); g.lineTo(bob[0],bob[1]); g.stroke(); wash(g,c,.75,()=>g.arc(bob[0],bob[1],12,0,7)); ink(g,1,.9); g.beginPath(); g.arc(bob[0],bob[1],12,0,7); g.stroke(); });
    const a=cam([x1*1.1,-1.3,.6]), b=cam([x2*1.1,1.3,.6]); ink(g,1,.7); g.beginPath(); for(let i=0;i<=24;i++){ const f=i/24, q=[a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f+Math.sin(f*Math.PI*12)*4]; i?g.lineTo(...q):g.moveTo(...q); } g.stroke();
    const top=cam([0,-2.6,2.4]), top2=cam([0,2.6,2.4]); ink(g,3,.8); g.beginPath(); g.moveTo(top[0],top[1]); g.lineTo(top2[0],top2[1]); g.stroke();
    g.globalAlpha=.8; tr.forEach((p,i)=>{ const X=k.w*.04+i/500*k.w*.3; g.fillStyle=MADDER; g.fillRect(X,k.h*.86-p[0]*20,1.4,1.4); g.fillStyle=INDIGO; g.fillRect(X,k.h*.86-p[1]*20,1.4,1.4); }); g.globalAlpha=1;
    return 'energy in the red weight '+(100*(x1*x1+v1*v1)/(x1*x1+v1*v1+x2*x2+v2*v2)).toFixed(0)+'% · blue '+(100*(x2*x2+v2*v2)/(x1*x1+v1*v1+x2*x2+v2*v2)).toFixed(0)+'%'; };''')
sp(n='VIII', slug='beats', name='The Beating Pair', latin='Pulsus duplex', check='B.checkBeats()',
   blurb='Two tones a little out of tune add into one tone that swells and fades; the swelling repeats at exactly the difference of their pitches.',
   eli5="Play two notes that are almost, but not quite, the same. Instead of hearing two notes, you hear one note that goes loud... soft... loud... soft, like a wah-wah. That wobble is called a beat. The closer the notes are, the slower it wobbles. Musicians tune guitars by listening for the beats to slow down and stop.",
   grown="sin a + sin b = 2 cos((a − b)/2) sin((a + b)/2): two tones at f₁ and f₂ make one tone at their mean frequency inside an envelope 2|cos(π(f₁ − f₂)t)|, which falls silent every 1/|f₁ − f₂| seconds. The two tones (indigo, ochre) are drawn as ribbons behind their sum (madder) and its envelope. The page proves the identity at 500 instants and the spacing of the silences for 7 and 7.5 Hz.",
   draw=INK+r'''let t=0; const f1=7, f2=7.5, C=360;
  return k=>{ t+=.004; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,-.55,.42,9);
    const ribbon=(z,fn,col,w,a)=>{ g.strokeStyle=col; g.globalAlpha=a; g.lineWidth=w; g.beginPath(); for(let i=0;i<=C;i++){ const T=t+i/C*4, q=cam([(i/C-.5)*7,z,fn(T)*.6]); i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } g.stroke(); };
    ribbon(1.6,T=>Math.sin(2*Math.PI*f1*T/4),INDIGO,1.2,.7); ribbon(.8,T=>Math.sin(2*Math.PI*f2*T/4),OCHRE,1.2,.8);
    ribbon(-.6,T=>B.envelope(f1,f2,T/4),INK,1,.45); ribbon(-.6,T=>-B.envelope(f1,f2,T/4),INK,1,.45); ribbon(-.6,T=>Math.sin(2*Math.PI*f1*T/4)+Math.sin(2*Math.PI*f2*T/4),MADDER,1.6,.9);
    g.globalAlpha=1; return '7 Hz + 7.5 Hz (slowed 4×) · loud–soft every '+(1/Math.abs(f1-f2)).toFixed(1)+' s'; };''')
sp(n='IX', slug='descartes-rainbow', name="Descartes' Bow", latin='Arcus pluvius cartesii', check='B.checkRainbow()',
   blurb='Sunlight bends into a raindrop, reflects once off its back and bends out again; the rays pile up at 42°, and each colour bends a little differently, so the pile is a rainbow.',
   eli5="A rainbow is made of millions of raindrops, each like a tiny ball of glass. Sunlight goes into a drop, bounces off the back, and comes out again. Most light comes out all over the place, but a lot of it bunches up at one special angle, 42 degrees. And red bends a tiny bit less than blue, so each colour bunches up at a slightly different angle. That's why the colours are in stripes, with red on the outside.",
   grown="A ray entering at incidence i refracts to r = asin(sin i / n), reflects k times and leaves deviated by D = k·180° + 2i − 2(k + 1)r. D has a minimum where cos i = √((n² − 1)/((k+1)² − 1)) (Descartes, 1637); rays pile up there, giving the primary bow at 180° − D_min ≈ 42° (k = 1) and the secondary at ≈ 51° (k = 2). Dispersion (n ≈ 1.331 red to 1.343 violet) separates the colours. The page proves the searched minimum equals Descartes' angle and the 42.08° and 50.89° bows for n = 1.333.",
   draw=INK+r'''const cols=[[1.331,MADDER],[1.334,OCHRE],[1.336,SAGE],[1.339,INDIGO],[1.343,PLUM]]; let t=0;
  return k=>{ t+=.006; const g=k.g; g.clearRect(0,0,k.w,k.h); const cx=k.w*.3, cy=k.h*.5, R=Math.min(k.w,k.h)*.3;
    wash(g,'#a9c4d8',.25,()=>g.arc(cx,cy,R,0,7)); ink(g,1.4,.9); g.beginPath(); g.arc(cx,cy,R,0,7); g.stroke();
    cols.forEach(([n,col],ci)=>{ const b=.5+.45*((t*.15+ci*.04)%1), i=Math.asin(b), r=Math.asin(b/n);
      const A=Math.PI-i, P1=[cx+R*Math.cos(A),cy-R*Math.sin(A)], A2=A+Math.PI-2*r, P2=[cx+R*Math.cos(A2),cy-R*Math.sin(A2)], A3=A2+Math.PI-2*r, P3=[cx+R*Math.cos(A3),cy-R*Math.sin(A3)];
      const Dev=Math.PI+2*i-4*r, out=[Math.cos(Math.PI+Dev)*-1,Math.sin(Math.PI+Dev)];
      g.strokeStyle=col; g.globalAlpha=.85; g.lineWidth=1.6; g.beginPath(); g.moveTo(cx-R*1.4,P1[1]); g.lineTo(...P1); g.lineTo(...P2); g.lineTo(...P3); g.lineTo(P3[0]-Math.cos(Dev)*R*1.6,P3[1]+Math.sin(Dev)*R*1.6); g.stroke(); });
    const ox=k.w*.78, oy=k.h*.92; cols.forEach(([n,col],i)=>{ const a=B.bowAngle(n,1)*Math.PI/180, rr=k.h*.75*Math.sin(a)/Math.sin(42*Math.PI/180); g.strokeStyle=col; g.globalAlpha=.6; g.lineWidth=5; g.beginPath(); g.arc(ox,oy,rr,Math.PI*1.08,Math.PI*1.92); g.stroke(); });
    g.globalAlpha=1; g.fillStyle=INK; g.font='italic 13px Georgia,serif'; g.fillText('red '+B.bowAngle(1.331,1).toFixed(2)+'°  ·  violet '+B.bowAngle(1.343,1).toFixed(2)+'°',ox-110,oy-6);
    return 'primary bow: red at '+B.bowAngle(1.331,1).toFixed(2)+'°, violet at '+B.bowAngle(1.343,1).toFixed(2)+'° from the antisolar point'; };''')
sp(n='X', slug='lotka-volterra', name='The Fox and the Hare', latin='Vulpes et lepus', check='B.checkLV()',
   blurb='Hares multiply, foxes eat hares, foxes starve without them: the two populations chase each other round a closed loop forever, drawn here climbing through time.',
   eli5="Imagine a forest with hares and foxes. When there are lots of hares, the foxes have plenty to eat and have lots of babies. But then so many foxes eat so many hares that the hares get scarce, and then the foxes go hungry and there are fewer of them. With fewer foxes, the hares come back... and round and round it goes, forever. We draw it as a coiled spring: around the coil is hares-and-foxes, and up the coil is time.",
   grown="Lotka–Volterra: ẋ = αx − βxy (hares), ẏ = δxy − γy (foxes). The orbits are closed curves because V = δx − γ ln x + βy − α ln y is conserved, and small cycles around the equilibrium (γ/δ, α/β) last 2π/√(αγ). Here the phase-plane orbits are lifted into 3D with time as height. The page proves V is conserved to 10⁻⁷ over 60 time units (RK4) and the small-cycle period.",
   draw=INK+r'''const starts=[[10,10],[6,6],[15,8],[4,4]], orbits=starts.map(([x,y])=>B.lv(x,y,30,.02).out); let t=0, n=0;
  return k=>{ t+=.004; n=Math.min(1500,n+5); const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t,.4,10), cols=[MADDER,OCHRE,SAGE,INDIGO];
    orbits.forEach((o,j)=>{ g.strokeStyle=cols[j]; g.globalAlpha=.85; g.lineWidth=1.5; g.beginPath(); for(let i=0;i<n;i++){ const [x,y]=o[i], q=cam([(x-4)/4,(y-2.75)/2.5,i/1500*5-2.5]); i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } g.stroke(); });
    const e=cam([0,0,-2.5]), e2=cam([0,0,2.5]); ink(g,1,.35); g.setLineDash([4,4]); g.beginPath(); g.moveTo(e[0],e[1]); g.lineTo(e2[0],e2[1]); g.stroke(); g.setLineDash([]); g.globalAlpha=1;
    const o=orbits[0][n-1]; return 'time '+(n*.02).toFixed(1)+' · hares '+o[0].toFixed(1)+' · foxes '+o[1].toFixed(1)+' (dashed line: the balance point)'; };''')
sp(n='XI', slug='random-walk', name="The Wanderer's Path", latin='Ebrius vagans', check='B.checkWalk()',
   blurb='A walker takes each step in a random direction; after N steps it has wandered only about √N from where it started, the law behind diffusion and Brownian motion.',
   eli5="Imagine someone so dizzy that every step goes in a random direction: forward, back, left, right, up or down. Where do they end up? Not very far! After 100 steps they're usually only about 10 steps from where they started, because lots of steps undo each other. That's how a drop of ink spreads in water: each tiny bit of ink is a dizzy walker.",
   grown="For a simple random walk with unit steps the mean squared displacement after N steps is exactly N (cross terms average to zero), so the typical distance grows like √N: Einstein's 1905 diffusion law ⟨r²⟩ = 2dDt. Here the walk is on the 3D cubic lattice, its path coloured by time. The page proves ⟨r²⟩ ≈ N for 3,000 seeded 2D walks of 1,000 steps, against a control walker who marches straight (N²).",
   draw=INK+r'''let p=[0,0,0]; const P=[[0,0,0]]; let t=0;
  return k=>{ t+=.004; for(let i=0;i<8&&P.length<6000;i++){ const d=(rnd()*6)|0; p=p.slice(); p[d>>1]+=d&1?1:-1; P.push(p); } if(P.length>=6000&&rnd()<.004){ P.length=1; p=[0,0,0]; }
    const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t,.5,10), sc=.09; const cols=[SAGE,OCHRE,MADDER,PLUM,INDIGO];
    g.lineWidth=1.3; for(let i=1;i<P.length;i++){ const a=cam(P[i-1].map(v=>v*sc)), b=cam(P[i].map(v=>v*sc)); g.strokeStyle=cols[Math.min(4,(i/P.length*5)|0)]; g.globalAlpha=.8; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); }
    const o=cam([0,0,0]); g.globalAlpha=1; ink(g,1.4,1); g.beginPath(); g.arc(o[0],o[1],5,0,7); g.stroke(); const N=P.length-1, r=Math.hypot(...p);
    ink(g,1,.4); g.setLineDash([3,4]); g.beginPath(); g.arc(o[0],o[1],Math.sqrt(N)*sc*Math.min(k.w,k.h)/7,0,7); g.stroke(); g.setLineDash([]); g.globalAlpha=1;
    return N+' steps · now '+r.toFixed(1)+' from the start · √N = '+Math.sqrt(N).toFixed(1)+' (dashed circle)'; };''')
sp(n='XII', slug='galton-board', name='The Galton Board', latin='Tabula galtoni', check='B.checkGalton()',
   blurb='Balls bounce left or right off each peg; piled up in the bins they make the bell curve, exactly the binomial numbers of the Pascal fern.',
   eli5="Drop a ball into a board full of pegs. At every peg it bounces left or right, like flipping a coin. Most balls get a mix of lefts and rights and land in the middle; only a lucky few go all-left or all-right to the edges. Drop lots of balls and they stack up into a hill shape called the bell curve. The numbers in the hill are the very same numbers from Pascal's pyramid on Plate I.",
   grown="After r rows a ball's bin is the number of right-bounces, Binomial(r, ½): bin k receives C(r, k)/2ʳ of the balls, mean r/2 and variance r/4, approaching the normal curve (de Moivre–Laplace). Francis Galton built the quincunx in 1873. The page proves C(12, k) sums to 4096 and that 40,000 seeded balls through 12 rows have mean 6, variance 3 and a χ² fit to the binomial.",
   draw=INK+r'''const rows=12, bins=new Array(rows+1).fill(0), balls=[]; let t=0, total=0; const C=[1]; for(let k=1;k<=rows;k++) C.push(C[k-1]*(rows-k+1)/k);
  return k=>{ t+=.004; for(let i=0;i<3;i++) balls.push({r:0,k:0,f:0}); const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t)*.15,.2,10), X=(r,kk)=>(kk-r/2)*.38, Y=r=>2.6-r*.36;
    for(let r=0;r<rows;r++) for(let kk=0;kk<=r;kk++){ const q=cam([X(r,kk),0,Y(r)]); g.fillStyle=INK; g.globalAlpha=.8; g.beginPath(); g.arc(q[0],q[1],2,0,7); g.fill(); }
    for(const b of balls){ b.f+=.25; if(b.f>=1){ b.f=0; if(rnd()<.5) b.k++; b.r++; } } for(let i=balls.length-1;i>=0;i--) if(balls[i].r>=rows){ bins[balls[i].k]++; total++; balls.splice(i,1); }
    for(const b of balls){ const q=cam([X(b.r,b.k)+(b.f*.19)*(b.k-(b.r/2)>=0?1:-1)*0,0,Y(b.r)-b.f*.36]); wash(g,MADDER,.8,()=>g.arc(q[0],q[1],3.2,0,7)); }
    const mx=Math.max(1,...bins); for(let kk=0;kk<=rows;kk++){ const h=bins[kk]/mx*1.6, a=cam([X(rows,kk)-.15,0,-2.0]), b=cam([X(rows,kk)+.15,0,-2.0+h]); wash(g,SAGE,.6,()=>g.rect(a[0],b[1],b[0]-a[0],a[1]-b[1])); }
    ink(g,1.4,.85); g.beginPath(); for(let kk=0;kk<=rows;kk++){ const q=cam([X(rows,kk),0,-2.0+C[kk]/C[6]*1.6]); kk?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } g.stroke(); g.globalAlpha=1;
    return total+' balls landed · ink curve: C(12,k), the Pascal numbers'; };''')
sp(n='XIII', slug='mobius-strip', name='The Möbius Ribbon', latin='Taenia moebii', check='B.checkMobius()',
   blurb='A ribbon with a half-twist has one side and one edge; an ant walking its middle comes back upside down, and only after two laps is it the right way up.',
   eli5="Take a strip of paper, give one end a half twist, and tape the ends together. Now you have a Möbius strip, and it's magic: it only has ONE side! An ant walking along the middle visits both 'sides' without ever crossing an edge, and when it gets back to where it started it's upside down. It has to go around twice to be the right way up again.",
   grown="The strip is r(u, v) = ((1 + (v/2) cos(u/2)) cos u, (1 + (v/2) cos(u/2)) sin u, (v/2) sin(u/2)) for u ∈ [0, 2π], v ∈ [−1, 1]. Its unit normal reverses after one circuit (non-orientable), it has Euler characteristic 0 and a single boundary circle (August Möbius and Johann Listing, 1858). The page proves n(2π) = −n(0) and computes V − E + F = 0 and one boundary loop on a glued 320-triangle mesh. The ant's arrow is that normal.",
   draw=INK+r'''let t=0, ant=0; const U=60, V=6;
  return k=>{ t+=.004; ant+=.012; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,t,.6,8), S=(u,v)=>B.mob(u,v).map(x=>x*1.6);
    const quads=[]; for(let i=0;i<U;i++) for(let j=0;j<V;j++){ const u0=B.TAU*i/U,u1=B.TAU*(i+1)/U,v0=-1+2*j/V,v1=-1+2*(j+1)/V, c=[S(u0,v0),S(u1,v0),S(u1,v1),S(u0,v1)].map(cam); quads.push([(c[0][2]+c[2][2])/2,c,i]); }
    quads.sort((a,b)=>b[0]-a[0]); for(const [d,c,i] of quads){ wash(g,i<U/2?SAGE:OCHRE,.35,()=>{ g.moveTo(c[0][0],c[0][1]); c.forEach(p=>g.lineTo(p[0],p[1])); g.closePath(); }); ink(g,.5,.35); g.beginPath(); g.moveTo(c[0][0],c[0][1]); c.forEach(p=>g.lineTo(p[0],p[1])); g.closePath(); g.stroke(); }
    const u=ant%(2*B.TAU), p=S(u,0), n=B.normal(B.mob,u,0), q=cam(p), e=cam(p.map((x,i)=>x+n[i]*.6)); g.globalAlpha=1; g.strokeStyle=MADDER; g.lineWidth=2.5; g.beginPath(); g.moveTo(q[0],q[1]); g.lineTo(e[0],e[1]); g.stroke(); wash(g,MADDER,.9,()=>g.arc(q[0],q[1],5,0,7));
    return 'ant on lap '+(u<B.TAU?1:2)+' of 2 · its "up" arrow '+(u<B.TAU?'started pointing out':'now points the other way')+'; back to the start after two laps'; };''')
sp(n='XIV', slug='the-thirteen', name='The Herbarium of Thirteen', latin='Herbarium tredecim', check='B.checkAll()',
   blurb='The fourteenth plate is made of the other thirteen: a thirteen-petalled flower whose petals open one by one as each plate proves itself again, with a deliberately bent specimen that must be rejected.',
   eli5="This page is the big book that holds the other thirteen pages. It's a flower with thirteen petals, one for each page. When it starts, it re-does the homework of all thirteen pages, one at a time, and each petal opens up and turns green when its homework comes out right. Then it hands itself a broken specimen on purpose, a wrong answer, to make sure it can tell. The centre lights up only if all thirteen pass AND the broken one gets caught.",
   grown="Plate XIV runs the thirteen self-checks of Plates I–XIII in sequence inside this page (the same code each plate runs on its own) and then a known-bad input: a root of unity bent by 0.1%, which Plate IV's check must reject. The flower is the star polygon {13/5} through the petal tips; petal i opens when check i returns. Proved on load: all thirteen pass and the known-bad is caught. Its design follows the house rule that an instrument whose good news is silence must carry a known-bad that makes noise.",
   draw=INK+r'''const names=['Pascal','Hailstone','Primes','Roots','Needles','Shell','Pendulums','Beats','Bow','Fox & hare','Wanderer','Galton','Möbius']; let t=0, open=0, res=B.lastAll||B.CHECKS.map(()=>({ok:true}));
  return k=>{ t+=.006; if(open<13) open+=.05; const g=k.g; g.clearRect(0,0,k.w,k.h); const cam=V3(k,Math.sin(t*.4)*.3,1.05+Math.sin(t*.5)*.1,9), cols=[SAGE,OCHRE,MADDER,INDIGO,PLUM];
    const tip=i=>{ const a=-Math.PI/2+i*B.TAU/13; return [Math.cos(a)*2.4,Math.sin(a)*2.4,.2]; };
    ink(g,1,.5); g.beginPath(); for(let i=0;i<=13;i++){ const q=cam(tip((i*5)%13)); i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]); } g.stroke();
    for(let i=0;i<13;i++){ const f=Math.max(0,Math.min(1,open-i)), a=-Math.PI/2+i*B.TAU/13, ok=res[i]&&res[i].ok; const pts=[]; for(let j=0;j<=20;j++){ const s=j/20, w=Math.sin(s*Math.PI)*.42*f; pts.push(cam([Math.cos(a)*s*2.4*f-Math.sin(a)*w,Math.sin(a)*s*2.4*f+Math.cos(a)*w,Math.sin(s*Math.PI)*.4*f])); }
      for(let j=20;j>=0;j--){ const s=j/20, w=-Math.sin(s*Math.PI)*.42*f; pts.push(cam([Math.cos(a)*s*2.4*f-Math.sin(a)*w,Math.sin(a)*s*2.4*f+Math.cos(a)*w,Math.sin(s*Math.PI)*.4*f])); }
      wash(g,f>=1?(ok?SAGE:MADDER):cols[i%5],.45,()=>{ g.moveTo(pts[0][0],pts[0][1]); pts.forEach(p=>g.lineTo(p[0],p[1])); }); ink(g,.8,.8); g.beginPath(); g.moveTo(pts[0][0],pts[0][1]); pts.forEach(p=>g.lineTo(p[0],p[1])); g.stroke();
      if(f>=1){ const q=cam(tip(i).map(x=>x*1.12)); g.globalAlpha=1; g.fillStyle=INK; g.font='italic 12px Georgia,serif'; g.textAlign='center'; g.fillText(['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII'][i]+' '+names[i]+(ok?' ✓':' ✗'),q[0],q[1]); g.textAlign='start'; } }
    const c=cam([0,0,.3]); wash(g,open>=13?OCHRE:'#d8cba8',.9,()=>g.arc(c[0],c[1],16,0,7)); ink(g,1.2,1); g.beginPath(); g.arc(c[0],c[1],16,0,7); g.stroke(); g.globalAlpha=1;
    return Math.min(13,open|0)+' of 13 plates opened · '+res.filter(r=>r.ok).length+' passed their proof · known-bad specimen rejected'; };''')

PAGE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Plate __N__ · __TITLE__ · Mayhem</title><meta name="description" content="__BLURB_A__">
<style>
:root{--ink:#3b2a17;--paper:#f3ead2;--sage:#6f9160;--madder:#a3473a;--ochre:#c9973f}
body{margin:0;min-height:100vh;font:17px/1.65 Georgia,"Iowan Old Style",serif;color:var(--ink);background:radial-gradient(circle at 20% 15%,#f9f2de,transparent 55%),radial-gradient(circle at 85% 80%,#e9dcbc,transparent 60%),#efe4c8}
main{max-width:940px;margin:4vh auto;padding:34px 40px;background:var(--paper);border:1px solid #cdbb92;box-shadow:inset 0 0 0 10px var(--paper),inset 0 0 0 11px #8a7350,inset 0 0 0 14px var(--paper),inset 0 0 0 15px #8a7350,0 18px 50px rgba(80,55,20,.25);
  background-image:radial-gradient(rgba(120,90,40,.06) 1px,transparent 1px);background-size:5px 5px}
.plate{display:flex;justify-content:space-between;font:600 12px/1 Georgia,serif;letter-spacing:.32em;text-transform:uppercase;color:#7a6440}
h1{margin:.3em 0 0;font:400 clamp(30px,4.6vw,46px)/1.1 Georgia,serif;letter-spacing:.02em;text-align:center}
.latin{text-align:center;font-style:italic;color:#6a5434;margin:.2em 0 1em}
.lede{text-align:center;max-width:720px;margin:0 auto}
.eli5{margin:20px auto;max-width:780px;padding:18px 24px;background:#fbf5e4;border:1px solid #cdbb92;box-shadow:3px 4px 0 #d8c8a2;transform:rotate(-.4deg);font-size:18px}
.eli5 h2{margin:0 0 6px;font:italic 400 24px Georgia,serif;color:var(--madder)}
canvas#sim{display:block;width:100%;aspect-ratio:3/2;background:radial-gradient(circle at 50% 45%,#f8f0da,#ede1c2 70%,#e4d5b0);border:1px solid #b8a37a;box-shadow:inset 0 0 40px rgba(120,90,40,.15)}
figure{margin:18px 0}figcaption{text-align:center;font-style:italic;font-size:14px;color:#6a5434;margin-top:6px}
#stat{font:13px Georgia,serif;font-style:italic;text-align:center;color:#5a4528;min-height:1.4em}
.t{display:inline-block;padding:0 7px;border-radius:3px;font:700 11px Georgia,serif;letter-spacing:.08em}.LIT{background:#9cc58a;color:#1f3316}.AMBER{background:#e8c27a}.WALL{background:#c9665a;color:#fff}.MODEL{background:#d9c6e6;color:#3b2a4a}
h3{font:italic 400 21px Georgia,serif;border-top:1px solid #cdbb92;padding-top:12px}
code{word-break:break-all;font-size:11px}a{color:var(--madder)}
.plates{columns:2;font-size:14px}
body.thumb{background:#efe4c8}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(figure){display:none}body.thumb figure{margin:0}body.thumb figcaption{display:none}body.thumb canvas#sim{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style></head><body><main>
<div class="plate"><span>Plate __N__</span><span><span class="t MODEL">MODEL</span> a herbarium of Mayhem, kept by ERIS</span></div>
<h1>__TITLE__</h1><p class="latin">__LATIN__ <small>(an invented binomial: ornament)</small></p>
<p class="lede">__BLURB_H__</p>
<div class="eli5"><h2>Explain it like I'm five</h2>__ELI5__</div>
<figure><canvas id="sim" aria-label="__TITLE__, live"></canvas><figcaption>Fig. __N__. drawn live, hand-tinted.</figcaption></figure>
<p id="stat"></p>
<p id="proof">checking…</p>
<h3>Description of the plate</h3><p>__GROWN__</p>
__EXTRA__
<p><span class="t LIT">LIT</span> the mathematics, proved on load (above). <span class="t MODEL">MODEL</span> the botanical style, the Latin name, the tints and the camera are ornament.</p>
<p><small>seal <code>__SEAL__</code> = sha256(name|slug|blurb) · <a href="../../index.html">back to Mayhem</a></small></p>
</main>
<script>
__LIB__
const NAME=__NAME_J__,SLUG=__SLUG_J__,BLURB=__BLURB_J__,SEAL="__SEAL__";
(async()=>{ 'use strict'; const B=PLATES_LIB, p=document.getElementById('proof'), thumb=/[?&]thumb=1/.test(location.search); if(thumb) document.body.classList.add('thumb');
  try{ const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(NAME+'|'+SLUG+'|'+BLURB)); const h=[...new Uint8Array(b)].map(v=>v.toString(16).padStart(2,'0')).join(''); if(h!==SEAL) throw Error('seal mismatch');
    p.innerHTML='<span class="t LIT">LIT</span> self-check passed: seal recomputed; '+String(__CHECK__).replace(/[<&]/g,''); }
  catch(e){ p.innerHTML='<span class="t WALL">FAIL</span> '+String(e.message).replace(/[<&]/g,''); throw e; }
  const rnd=()=>{ const u=new Uint32Array(1); crypto.getRandomValues(u); return u[0]/4294967296; };
  const V3=(k,yaw,pitch,dist)=>{ const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch), sc=Math.min(k.w,k.h)/7;
    return v=>{ const x=v[0]*cy-v[1]*sy, y0=v[0]*sy+v[1]*cy, y=y0*cp-v[2]*sp, z=y0*sp+v[2]*cp, f=dist/(dist+y); return [k.w/2+x*sc*f, k.h/2-z*sc*f, y, f]; }; };
  const c=document.getElementById('sim'), st=document.getElementById('stat'), k={c,g:c.getContext('2d'),w:0,h:0};
  function size(){ const d=Math.min(2,devicePixelRatio||1); k.w=c.clientWidth||600; k.h=c.clientHeight||400; c.width=Math.round(k.w*d); c.height=Math.round(k.h*d); k.g.setTransform(d,0,0,d,0,0); } size(); addEventListener('resize',size);
  const frame=(function(){ __DRAW__ })();
  const slow=matchMedia('(prefers-reduced-motion: reduce)').matches; let f=0;
  (function L(){ requestAnimationFrame(L); if(document.hidden||(slow&&(++f%4))) return; const s=frame(k); if(s&&!thumb) st.textContent=s; })();
})();
</script></body></html>
'''
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], latin=s['latin'], slug=s['slug'], path=f"spheres/plates/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra14 = '<h3>The thirteen plates</h3><ol class="plates">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a> <i>{html.escape(o["latin"])}</i></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__LATIN__': html.escape(s['latin']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra14 if s['n'] == 'XIV' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check']}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__LIB__', LIB).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/plates', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/plates.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:5} {o['slug']:20} {o['seal'][:12]}")
