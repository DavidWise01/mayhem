# Thirteen pages on Hilbert plus one. Style (drawn at random): RISOGRAPH. Every page: an original riso print made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
HLIB = open('/home/claude/mayhem/hilbertlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=HILBERT_LIB;", '')
INK = r"""const PINK='#ff48b0', BLUE='#0078bf', YEL='#ffe800', TEAL='#00a95c', ORNG='#ff6c2f', PAPER='#f6f1e7', INKK='#2a2a35';
  const mis=1.6; // the misregistration of a two-drum print: every stroke is laid twice, slightly off
  const ln=(g,a,b,c=BLUE,w=2,al=1)=>{ g.globalAlpha=al*.85; g.globalCompositeOperation='multiply'; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalCompositeOperation='source-over'; g.globalAlpha=1; };
  const poly=(g,P,c=BLUE,w=2,close=false,fill=null,al=1)=>{ g.globalCompositeOperation='multiply'; if(fill){ g.globalAlpha=al*.8; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0]+mis,p[1]+mis):g.moveTo(p[0]+mis,p[1]+mis)); if(close) g.closePath(); g.fillStyle=fill; g.fill(); } if(c){ g.globalAlpha=al*.9; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); g.strokeStyle=c; g.lineWidth=w; g.lineJoin='round'; g.stroke(); } g.globalCompositeOperation='source-over'; g.globalAlpha=1; };
  const disc=(g,p,r,f,c=null,w=1.4,al=1)=>{ g.globalCompositeOperation='multiply'; g.globalAlpha=al*.85; g.beginPath(); g.arc(p[0]+(c?mis:0),p[1]+(c?mis:0),Math.max(.5,r),0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.beginPath(); g.arc(p[0],p[1],Math.max(.5,r),0,7); g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalCompositeOperation='source-over'; g.globalAlpha=1; };
  const txt=(g,s,p,c=INKK,sz=12)=>{ g.fillStyle=c; g.font='700 '+sz+'px "Space Grotesk","Helvetica Neue",Arial,sans-serif'; g.fillText(s,p[0],p[1]); };"""
S = []
def sp(**k): S.append(k)

sp(n='01', slug='hilbert-locality', name="Hilbert's Curve Keeps Neighbours", art='dots', check='H.checkCurve()',
   blurb="Hilbert's curve threads through every cell of a grid, one step at a time, and stays local: any 256 consecutive steps fit in a patch 21 cells across, where a back-and-forth snake spreads the whole width.",
   eli5="Imagine you have to walk through every square of a big chessboard exactly once, always stepping to a square that touches the one you're on. You could go row by row, back and forth, like mowing a lawn. Or you could follow David Hilbert's wiggly path, which folds itself into little squares inside bigger squares. The magic of Hilbert's path: squares that are close together on your walk are also close together on the board. That's why computers use it to store maps and pictures so that nearby things are stored near each other. The page walks a 128 × 128 board and measures.",
   grown="David Hilbert (1891) gave a continuous surjection [0, 1] → [0, 1]² as the limit of recursively nested U-shaped paths (after Peano's 1890 curve). The discrete curve of order k visits all 4ᵏ cells with unit steps and has strong locality: cells within index distance d lie within O(√d) of each other. It is used for spatial indexing (database Z-order alternatives), image dithering and cache-friendly matrix layouts. The page maps every index of the order-7 curve to its cell with the standard bit-twiddling d2xy routine, checks it is a bijection with unit steps, and compares the worst spread of 256-step windows (21.2 cells) with a boustrophedon snake (127). The drawing builds the curve order by order and lifts each step in z by its index.",
   draw=INK+r'''let o=1, t=0;
  return k2=>{ t+=.004; if(++this.f%120===0) o=o>=6?1:o+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.4,.7,9), n=1<<o, N=n*n, S=4.6/n;
    let prev=null; for(let d=0;d<N;d++){ const [x,y]=H.d2xy(o,d), q=cam([(x-n/2+.5)*S,(y-n/2+.5)*S,d/N*1.2-.6]); if(prev) ln(g,prev,q,d/N<.33?PINK:d/N<.66?BLUE:TEAL,Math.max(1,6/o)); prev=q; }
    return 'order '+o+' · '+N+' cells, one walk, every step to a touching cell · colour and height follow the walk'; };''')

sp(n='02', slug='hilbert-matrix', name='The Hilbert Matrix', art='bands', check='H.checkMatrix()',
   blurb="The table of fractions 1/(i + j − 1) looks gentle, but it is nearly impossible to invert by computer. Its exact inverse has only whole numbers, as large as 4.2 billion for the 8 × 8 case.",
   eli5="Make a table where the top-left box holds 1, then 1/2, 1/3, 1/4 along the top row, and each next row starts one step further along: 1/2, 1/3, 1/4, 1/5, and so on. It looks so simple! But try to undo it, to solve equations with it, and computers get confused, because tiny rounding errors blow up into huge mistakes. The funny thing is that the exact 'undo' table is made entirely of whole numbers, some of them in the billions. The page checks the whole-number answer exactly, then shows an ordinary computer calculation going wrong.",
   grown="Hilbert (1894) studied the matrix H_ij = 1/(i + j − 1), the Gram matrix of the monomials on [0, 1]; it is positive definite with condition number growing like e^(3.5n) (about 10¹⁶ at n = 12). Its inverse has integer entries given by a closed form in binomial coefficients, (−1)^(i+j)(i + j − 1)C(n+i−1, n−j)C(n+j−1, n−i)C(i+j−2, i−1)² (Choi, 'Tricks or treats with the Hilbert matrix', 1983). The page builds the 8 × 8 inverse from the formula in BigInt, multiplies by H using a common denominator and checks the identity exactly, then solves the 12 × 12 system Hx = H·1 with pivoted floating-point elimination and shows the answer missing 1 by more than 10⁻⁴. The drawing raises the inverse's entries as signed towers on a log scale.",
   draw=INK+r'''const n=8, Inv=H.hilbertInverse(n); let t=0;
  return k2=>{ t+=.004; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.5,.55,10), S=.55;
    for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const v=Number(Inv[i][j]), h=Math.sign(v)*Math.log10(Math.abs(v)+1)*.28, x=(j-n/2+.5)*S, y=(i-n/2+.5)*S; poly(g,[[x-.2,y-.2,0],[x+.2,y-.2,0],[x+.2,y-.2,h],[x-.2,y-.2,h]].map(p=>cam(p)),INKK,1,true,v>0?PINK:BLUE); poly(g,[[x-.2,y-.2,h],[x+.2,y-.2,h],[x+.2,y+.2,h],[x-.2,y+.2,h]].map(p=>cam(p)),INKK,1,true,v>0?'#ff9fd3':'#7ab8e6'); }
    return 'the exact inverse of the 8 × 8 Hilbert matrix · tower height = log₁₀ of the entry · pink positive, blue negative · biggest 4,249,941,696'; };''')

sp(n='03', slug='hilbert-legendre', name='Hilbert Space and Legendre', art='dots', check='H.checkLegendre()',
   blurb="Treat functions as arrows in an infinite-dimensional space and straighten 1, x, x², … to be mutually perpendicular: out come Legendre's polynomials, and any function is a sum of them.",
   eli5="Think of a function, like a wiggly line on a graph, as an arrow pointing in some direction, in a world with infinitely many directions instead of just three. Some arrows point at right angles to each other, like the corner of a box. Hilbert's idea was to treat functions just like arrows. If you take the simplest functions (1, x, x squared, x cubed...) and straighten them so they're all at right angles, you get special curves called Legendre polynomials. Then any function can be built from them, like a Lego model. The page does the straightening and checks.",
   grown="Hilbert space, the complete inner-product space L²[−1, 1] with ⟨f, g⟩ = ∫fg, grew from Hilbert's work on integral equations (1904–1910) and was axiomatised by von Neumann (1929) for quantum mechanics. Gram–Schmidt on the monomials yields the normalised Legendre polynomials √((2n + 1)/2)·Pₙ(x), a complete orthonormal basis; Bessel's inequality Σ⟨f, eₙ⟩² ≤ ‖f‖² becomes Parseval's equality in the limit. The page integrates with 40-point Gauss–Legendre quadrature (exact for these degrees), checks orthonormality of degrees 0–6 to 10⁻¹⁰, matches degree 3 to (5x³ − 3x)/2 scaled, and checks that the energy of |x| left outside the first n basis functions never increases. The drawing lays the first six basis functions in stacked planes.",
   draw=INK+r'''const G=H.gramSchmidt(5); let t=0;
  return k2=>{ t+=.004; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.6+Math.sin(t)*.3,.35,10), cols=[INKK,PINK,BLUE,TEAL,ORNG,PINK];
    G.basis.forEach((c,k)=>{ const y=-1.6+k*.65, f=G.ev(c), P=[]; for(let x=-1;x<=1.0001;x+=.02) P.push(cam([x*2.8,y,f(x)*.55])); ln(g,cam([-2.8,y,0]),cam([2.8,y,0]),INKK,.6,.4); poly(g,P,cols[k],2.6); txt(g,'e'+k,cam([3,y,0]),cols[k],12); });
    return 'the first six Legendre directions of Hilbert space, each perpendicular to all the others (overlap integral 0 to 10⁻¹⁰)'; };''')

sp(n='04', slug='hilbert-transform', name='The Hilbert Transform', art='bands', check='H.checkTransform()',
   blurb="Shift every frequency in a signal by a quarter turn: cosines become sines. Pair a signal with its Hilbert transform and it becomes a spiral whose radius is the envelope.",
   eli5="A sound wave goes up and down like a swing. The Hilbert transform makes a twin wave that's a quarter of a swing behind, so when one is at the top, the other is in the middle. Put the wave and its twin together, one going sideways and one going up, and instead of a wobbly line you get a beautiful spiral, like a spring. The size of the spiral tells you exactly how loud the sound is at each moment. Radios use this trick to pull voices out of radio waves.",
   grown="The Hilbert transform (Hilbert 1905, for boundary values of analytic functions) is convolution with 1/(πt), equivalently multiplication by −i·sign(ω) in frequency. It maps cos ωt to sin ωt, satisfies H² = −I, and x + iHx is the analytic signal (Gabor 1946), whose modulus is the instantaneous amplitude and whose phase derivative is the instantaneous frequency (Bedrosian's theorem for separated spectra). It underlies single-sideband radio, envelope detection and seismology. The page applies it through a 256-point FFT, checks H[cos] = sin at 1, 5 and 17 cycles to 10⁻¹⁰, H² = −I, and recovers the envelope 1 + 0.5 cos of an AM tone exactly. The drawing winds the analytic signal into a spiral along time.",
   draw=INK+r'''const n=256; let t=0, k=3;
  return k2=>{ t+=.004; if(++this.f%300===0) k=k>=7?2:k+1; const x=[...Array(n)].map((_,j)=>Math.cos(2*Math.PI*k*j/n+t*3)*(1+.5*Math.cos(2*Math.PI*j/n))), hx=H.hilbertT(x); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.2,.35,10);
    const P=x.map((v,j)=>cam([-3+6*j/n,hx[j]*.8,v*.8])), env=x.map((v,j)=>cam([-3+6*j/n,0,Math.hypot(v,hx[j])*.8+.05])); poly(g,P,PINK,2.4); poly(g,env,BLUE,2); poly(g,x.map((v,j)=>cam([-3+6*j/n,-1.6,v*.8])),TEAL,1.4,false,null,.7);
    return 'green (back): the signal · pink: signal + i·(its Hilbert transform), a spiral · blue: the spiral’s radius, the envelope 1 + ½cos'; };''')

sp(n='05', slug='hilbert-tenth', name="Hilbert's Tenth Problem", art='dots', check='H.checkTenth()',
   blurb="Is there a method to decide whether any whole-number equation has a solution? No, proved Matiyasevich in 1970, and a key step was that x² − xy − y² = ±1 is solved exactly by neighbouring Fibonacci numbers.",
   eli5="In 1900, Hilbert asked: can we invent one recipe that looks at any equation using whole numbers and tells us, yes or no, whether it has a whole-number answer? Seventy years later, a young Russian mathematician proved that no such recipe can ever exist. One clever piece of his proof was about the famous Fibonacci numbers, 1, 1, 2, 3, 5, 8, 13..., where each is the sum of the two before. He used a simple-looking equation whose only answers are pairs of neighbouring Fibonacci numbers. The page searches millions of pairs and finds only Fibonacci ones.",
   grown="Hilbert's tenth problem asked for an algorithm deciding solvability of Diophantine equations. Davis, Putnam and Robinson (1961) reduced it to showing exponentiation is Diophantine; Yuri Matiyasevich (1970) did so using Fibonacci numbers, giving the MRDP theorem: every recursively enumerable set is Diophantine, so the problem is undecidable. The identity F²ₙ₊₁ − Fₙ₊₁Fₙ − F²ₙ = (−1)ⁿ, and its converse for positive integers, is the starting point. The page searches all 2,001,000 pairs with 1 ≤ y ≤ x ≤ 2,000 for x² − xy − y² = ±1 and checks the solutions are exactly the consecutive Fibonacci pairs. The drawing plots the hyperbolas and walks the Fibonacci points out along them.",
   draw=INK+r'''const F=[1,1]; while(F.length<12) F.push(F[F.length-1]+F[F.length-2]); let k=1, t=0;
  return k2=>{ t+=.004; if(++this.f%50===0) k=k>=10?1:k+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.75,9), M=F[k+1]*1.15, S=4.6/M;
    for(const sgn of [1,-1]){ const P=[]; for(let y=0;y<=M;y+=M/200){ const x=(y+Math.sqrt(5*y*y+4*sgn))/2; if(isFinite(x)) P.push(cam([x*S-2.3,y*S-2.3,0])); } poly(g,P,sgn>0?PINK:BLUE,2); }
    for(let i=1;i<=k;i++){ const q=cam([F[i+1]*S-2.3,F[i]*S-2.3,.1]); disc(g,q,6,YEL,INKK,1.5); txt(g,'('+F[i+1]+','+F[i]+')',[q[0]+8,q[1]-6],INKK,11); }
    return 'pink: x² − xy − y² = +1 · blue: = −1 · the only whole-number points on them are neighbouring Fibonacci numbers (yellow)'; };''')

sp(n='06', slug='hilbert-third-dehn', name="Hilbert's Third Problem", art='bands', check='H.checkDehn()',
   blurb="A cube and a regular tetrahedron of equal volume cannot be cut into matching pieces. Dehn's invariant tells them apart: the cube's right angles are a rational part of π, the tetrahedron's arccos(1/3) is not.",
   eli5="In two dimensions there's a lovely fact: any two flat shapes with the same area can be cut into pieces and rearranged into each other, like a puzzle. Hilbert asked: is the same true for solid shapes? Can you cut a pyramid into pieces and rebuild them into a cube of the same size? Just months later, his student Max Dehn said no! He invented a secret score, using the angles where the faces meet, that cutting and rearranging can never change. The cube scores zero. The pyramid doesn't. So no amount of cutting can turn one into the other.",
   grown="Hilbert's third problem (1900) asked whether two tetrahedra of equal volume are always scissors-congruent; Max Dehn (1900, the first of the 23 to be solved) said no. The Dehn invariant Σ ℓₑ ⊗ θₑ ∈ ℝ ⊗ ℝ/πℚ over edges (length ⊗ dihedral angle) is preserved by dissection; it vanishes for the cube (θ = π/2) but not for the regular tetrahedron, since arccos(1/3)/π is irrational. Sydler (1965) showed volume and Dehn invariant together are a complete invariant. The page checks π/2, π/3, 2π/5 and π/7 are found as rational multiples of π and that arccos(1/3)/π is no fraction with denominator up to 100,000. The drawing turns a cube and a tetrahedron of equal volume, marking a dihedral angle on each.",
   draw=INK+r'''const s=1.5, Cv=[]; for(const a of [-1,1]) for(const b of [-1,1]) for(const c of [-1,1]) Cv.push([a,b,c].map(v=>v*s/2)); const Ce=[]; for(let i=0;i<8;i++) for(let j=i+1;j<8;j++){ const d=Cv[i].reduce((q,v,k)=>q+Math.abs(v-Cv[j][k]),0); if(Math.abs(d-s)<1e-9) Ce.push([i,j]); }
  const L=Math.cbrt(6*Math.SQRT2*s**3), Tv=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]].map(p=>p.map(v=>v*L/(2*Math.SQRT2))), Te=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]; let t=0;
  return k2=>{ t+=.005; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.4,10);
    const C=Cv.map(p=>cam([p[0]-1.6,p[1],p[2]])); Ce.forEach(([a,b])=>ln(g,C[a],C[b],BLUE,3)); const T=Tv.map(p=>cam([p[0]+1.6,p[1],p[2]])); Te.forEach(([a,b])=>ln(g,T[a],T[b],PINK,3));
    txt(g,'90° = π/2',[C[0][0]-20,C[0][1]+24],BLUE,12); txt(g,'70.53° = arccos(1/3)',[T[0][0]-40,T[0][1]-14],PINK,12);
    return 'same volume, different Dehn invariant: the cube’s edge angles are a whole fraction of π, the tetrahedron’s are not, so no cutting turns one into the other'; };''')

sp(n='07', slug='hilbert-polya', name='The Hilbert–Pólya Idea', art='dots', check='H.checkPolya()',
   blurb="The zeros of Riemann's zeta function repel each other like the energy levels of a quantum system. Hilbert and Pólya guessed they are the eigenvalues of some self-adjoint operator; the page finds 202 of them and measures the repulsion.",
   eli5="There's a famous unsolved puzzle about prime numbers, called the Riemann hypothesis, and it's about some special numbers called the zeros of the zeta function. Hilbert's eighth problem included it, and it's still unsolved! Here's a fascinating clue: if you line up these zeros, they keep a polite distance from each other, never bunching up too close, exactly like the energy levels of atoms in quantum physics. Hilbert and a mathematician named Pólya guessed that the zeros might secretly be the energy levels of some quantum system. The page finds 202 of them and checks the spacing.",
   grown="The Riemann hypothesis (part of Hilbert's eighth problem) states that the nontrivial zeros of ζ(s) lie on Re s = ½. The Hilbert–Pólya conjecture (folklore, c. 1912–14) proposes that they are ½ + iγ with γ the eigenvalues of a self-adjoint operator. Montgomery (1973) and Odlyzko (1987) found that normalised spacings follow the GUE random-matrix statistics, which show level repulsion. The page evaluates ζ(½ + it) by Euler–Maclaurin summation in complex arithmetic, finds sign changes of Z(t) = e^{iθ(t)}ζ(½ + it) to height 400 (the first two match 14.134725, 21.022040, and the count of 202 matches mpmath's nzeros(400)), and checks that under 6% of unfolded spacings fall below 0.25 (it finds none; a Poisson process gives 22%). The drawing plots Z(t) and marks its zeros.",
   draw=INK+r'''let t0=10, t=0; const Z=H.Z;
  return k2=>{ t+=.004; t0+=.05; if(t0>140) t0=10; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.5+Math.sin(t)*.15,.3,10), W=30, X=v=>-3.2+(v-t0)/W*6.4;
    ln(g,cam([-3.2,0,0]),cam([3.2,0,0]),INKK,1,.6); const P=[]; let prev=null; const zs=[]; for(let s=t0;s<=t0+W;s+=.05){ const z=Z(s); P.push(cam([X(s),0,Math.max(-1.8,Math.min(1.8,z*.5))])); if(prev!==null&&prev*z<0) zs.push(s); prev=z; }
    poly(g,P,BLUE,2.2); zs.forEach(s=>{ disc(g,cam([X(s),0,0]),6,PINK,INKK,1.5); }); for(let i=1;i<zs.length;i++){ const a=cam([X(zs[i-1]),0,-.25]), b=cam([X(zs[i]),0,-.25]); ln(g,a,b,TEAL,3,.7); }
    return 'Z(t) for t from '+t0.toFixed(1)+' to '+(t0+W).toFixed(1)+' · pink: zeros of zeta on the critical line · green bars: the gaps, never tiny (repulsion)'; };''')

sp(n='08', slug='hilbert-eighteenth', name="Hilbert's Eighteenth Problem", art='bands', check='H.checkPacking()',
   blurb="How tightly can equal balls be packed? The greengrocer's stack fills π/√18 = 74.05% of space, each ball touching twelve; Kepler guessed it in 1611 and Hales proved it in 1998.",
   eli5="Imagine stacking oranges in a fruit shop. You make a flat layer where each orange sits in a little nest of six around it. Then the next layer sits in the dips of the first, and so on. This way the oranges fill about 74 out of every 100 bits of space, and every orange touches exactly 12 others. Is that the very best possible? A famous astronomer, Kepler, guessed yes 400 years ago, and Hilbert asked for a proof in 1900. It finally came in 1998, with the help of a computer! The page measures the stack and compares it with worse ways.",
   grown="Part of Hilbert's eighteenth problem asks for the densest packing of congruent spheres. The face-centred cubic (and hexagonal close) packings achieve π/√18 ≈ 0.74048 (Kepler 1611; Gauss proved optimality among lattices, 1831); Thomas Hales proved no packing does better (1998, computer-assisted; formalised in the Flyspeck project, 2014). In 2D the hexagonal packing π/√12 is optimal (Thue, Fejes Tóth). The page counts the kissing number 12 in the FCC lattice, computes its density exactly, confirms it with 60,000 random points, and compares body-centred (0.6802) and simple cubic (0.5236). The drawing builds the FCC stack layer by layer.",
   draw=INK+r'''let layers=1, t=0; const pts=[]; for(let z=0;z<4;z++) for(let x=-2;x<=2;x++) for(let y=-2;y<=2;y++){ const ox=(z%3)*.5, oy=(z%3)*.5/Math.sqrt(3)*1.0; pts.push([x+(y%2?.5:0)+ox,(y*Math.sqrt(3)/2)+oy,z*Math.sqrt(2/3),z]); }
  return k2=>{ t+=.004; if(++this.f%90===0) layers=layers>=4?1:layers+1; const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.6,.45,10), S=.62, cols=[PINK,BLUE,YEL,TEAL];
    const Q=pts.filter(p=>p[3]<layers).map(p=>[cam([p[0]*S,p[1]*S,p[2]*S-.8]),p[3]]).sort((a,b)=>b[0][2]-a[0][2]); Q.forEach(([q,z])=>disc(g,q,S*30*q[3]/1.2,cols[z],INKK,1.2,.85));
    return layers+' layer'+(layers>1?'s':'')+' of the greengrocer’s stack · each new layer sits in the dips of the one below · density π/√18 = 74.05%, the most possible (Hales, 1998)'; };''')

sp(n='09', slug='hilbert-seventh', name="Hilbert's Seventh Problem", art='dots', check='H.checkSeventh()',
   blurb="Is 2^√2 transcendental, a root of no whole-number polynomial? Hilbert thought it harder than the Riemann hypothesis; Gelfond and Schneider proved it in 1934. No small polynomial even comes close.",
   eli5="Some numbers, like the square root of 2, are 'tame': they solve a simple equation, x times x equals 2. Other numbers are 'wild', like pi, and solve no such equation at all. Hilbert asked: what about 2 raised to the power of the square root of 2? He thought it was so hard that it might not be solved in his lifetime. But just 34 years later, two mathematicians proved it's wild. The page tries over a million small equations and shows none of them even gets close to it, while a tame number gets caught at once.",
   grown="Hilbert's seventh problem asks whether a^b is transcendental for algebraic a ≠ 0, 1 and irrational algebraic b; Gelfond and Schneider proved it independently (1934), so 2^√2, e^π = (−1)^(−i) and log₂3 are transcendental. Baker's theorem (1966) extended it to linear forms in logarithms. Transcendence cannot be checked numerically, but its shadow can: the page evaluates every integer polynomial of degree ≤ 4 with coefficients in [−8, 8] (1,419,856 non-zero ones) at 2^√2 = 2.665144143 and finds none within 10⁻⁶ of zero, while the same search finds 1 + √2 exactly as a root of x² − 2x − 1. The drawing zooms the number line in on 2^√2 and shows the nearest small-polynomial roots never landing on it.",
   draw=INK+r'''const v=Math.pow(2,Math.SQRT2); let zoom=0, t=0; const roots=[]; for(let a=-6;a<=6;a++) for(let b=-6;b<=6;b++) for(let c=1;c<=6;c++){ const D=b*b-4*c*a; if(D<0) continue; for(const s of [1,-1]){ const r=(-b+s*Math.sqrt(D))/(2*c); if(r>2&&r<3.3) roots.push([r,c+Math.abs(b)+Math.abs(a)]); } }
  return k2=>{ t+=.004; zoom+=.01; if(zoom>4) zoom=0; const w=Math.pow(10,-zoom)*.6, g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.3+Math.sin(t)*.15,.35,10), X=r=>(r-v)/w*3;
    ln(g,cam([-3.2,0,0]),cam([3.2,0,0]),INKK,1.5); roots.forEach(([r,h])=>{ const x=X(r); if(Math.abs(x)<3.2){ ln(g,cam([x,0,0]),cam([x,0,1.6/h*4]),BLUE,1.6,.8); disc(g,cam([x,0,1.6/h*4]),3,BLUE,null); } });
    disc(g,cam([0,0,0]),8,PINK,INKK,2); txt(g,'2^√2',cam([.1,0,-.3]),PINK,13);
    return 'zoomed in ×'+Math.pow(10,zoom).toFixed(0)+' around 2^√2 = 2.665144143 · blue: roots of small whole-number quadratics, taller for simpler ones · none ever lands on the pink point'; };''')

sp(n='10', slug='hilbert-first-diagonal', name="Hilbert's First Problem", art='bands', check='H.checkDiagonal()',
   blurb="Hilbert's first problem was Cantor's continuum hypothesis. Behind it lies the diagonal argument: from any list of endless binary strings, build one that is on no line of the list.",
   eli5="Imagine a list, as long as you like, of endless strings of 0s and 1s. Can the list contain every possible string? Cantor showed no, with a beautiful trick: make a new string by looking at the first digit of the first string and flipping it, the second digit of the second string and flipping it, and so on down the diagonal. Your new string is different from every string on the list in at least one place! So some infinities are bigger than others. Hilbert's very first problem was about exactly how much bigger, and the answer turned out to be: maths can't decide!",
   grown="Cantor (1891) proved |ℝ| > |ℕ| by diagonalisation; the continuum hypothesis (no cardinality strictly between) headed Hilbert's 1900 list. Gödel (1940) showed it consistent with ZFC using the constructible universe, Cohen (1963) its negation via forcing, so it is independent of the usual axioms. The diagonal method also gives Russell's paradox, Gödel's incompleteness and Turing's halting theorem. The page lists 500 random 500-bit strings, flips the diagonal, and checks the result differs from every row in its own position; it also checks that Cantor's pairing fits 3,600 pairs of naturals into 3,600 distinct numbers (countable sets stay countable). The drawing scrolls a list of binary rows with the flipped diagonal glowing.",
   draw=INK+r'''const n=24; let rows=[...Array(n)].map(()=>[...Array(n)].map(()=>Math.random()<.5?1:0)), k=0, t=0;
  return k2=>{ t+=.004; if(++this.f%14===0){ k++; if(k>n+10){ rows=[...Array(n)].map(()=>[...Array(n)].map(()=>Math.random()<.5?1:0)); k=0; } } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.25,.85,9), S=.19;
    for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const on=i===j&&i<k, q=cam([(j-n/2)*S,(i-n/2)*S,on?.15:0]); disc(g,q,on?5:3,rows[i][j]?(on?PINK:BLUE):(on?YEL:'#c9c3b6'),null); }
    for(let j=0;j<Math.min(k,n);j++){ const q=cam([(j-n/2)*S,(n/2+1.3)*S,.15]); disc(g,q,5,rows[j][j]?YEL:PINK,INKK,1); }
    return 'rows: a list of binary strings · the diagonal is read and flipped into the bottom row ('+Math.min(k,n)+' digits so far) · it disagrees with row i at place i, for every i'; };''')

sp(n='11', slug='hilbert-entscheidung', name='The Entscheidungsproblem', art='dots', check='H.checkBeaver()',
   blurb="Hilbert hoped a machine could decide every mathematical statement. Turing proved none can, and the busy beaver shows why: of all 20,736 two-state machines, the champion writes 4 ones in 6 steps, but the champions soon outgrow any proof.",
   eli5="Hilbert dreamed of a magic machine that could answer every maths question with a simple yes or no. Alan Turing proved that such a machine can never exist. Here's a taste of why: imagine tiny robot machines that read and write 0s and 1s on a long tape, following a little rule card. Some stop, some run forever. The 'busy beaver' is the machine that writes the most 1s before stopping. With two rule cards, the page tries all 20,736 machines: the winner writes 4 ones in 6 steps. With five cards, it took people 60 years to find the winner, and with a few more cards, no proof can ever find it!",
   grown="Hilbert and Ackermann (1928) posed the Entscheidungsproblem: an effective procedure deciding validity in first-order logic. Church and Turing (1936) proved none exists, via the undecidability of the halting problem. Tibor Radó's busy beaver function (1962), BB(n), the most steps of a halting n-state, 2-symbol machine, grows faster than any computable function; BB(2) = 6 (4 ones), BB(3) = 21, BB(4) = 107, BB(5) = 47,176,870 (proved in Coq by the bbchallenge collaboration, 2024), and BB(n) is unprovable in ZFC beyond some modest n. The page runs all 12⁴ = 20,736 two-state machines with a 100-step cap and checks the halting champions (4 ones, 6 steps; a cap of 4 steps is caught as a fault). The drawing runs the champion on its tape.",
   draw=INK+r'''const T=[[[1,1,1],[1,-1,1]],[[1,-1,0],[1,1,2]]]; let tape, pos, st, steps, t=0, wait=0; function reset(){ tape=new Map(); pos=0; st=0; steps=0; wait=0; } reset();
  return k2=>{ t+=.004; if(++this.f%40===0){ if(st!==2){ const s=tape.get(pos)||0, [w,mv,nx]=T[st][s]; tape.set(pos,w); pos+=mv; st=nx; steps++; } else if(++wait>4) reset(); }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.3+Math.sin(t)*.2,.45,10);
    for(let c=-5;c<=5;c++){ const v=tape.get(c)||0, x=c*.5; poly(g,[[x-.22,-.3,0],[x+.22,-.3,0],[x+.22,.3,0],[x-.22,.3,0]].map(p=>cam(p)),INKK,1.5,true,v?PINK:PAPER); txt(g,String(v),cam([x-.06,0,.05]),INKK,13); }
    const h=cam([pos*.5,-.7,.6]); disc(g,h,12,st===2?TEAL:YEL,INKK,2); txt(g,st===2?'H':'ABC'[st],[h[0]-4,h[1]+4],INKK,13); ln(g,h,cam([pos*.5,-.3,0]),INKK,1.5);
    let ones=0; for(const v of tape.values()) ones+=v; return 'the two-state champion · step '+steps+' · ones on the tape '+ones+(st===2?' · HALTED after 6 steps with 4 ones, the most any two-state machine can do':''); };''')

sp(n='12', slug='hilbert-inequality', name="Hilbert's Inequality", art='bands', check='H.checkInequality()',
   blurb="For any list of numbers, the double sum Σ aₘaₙ/(m + n) never exceeds π times Σ aₙ², and π cannot be lowered. The page measures the stretch of the matrix 1/(m + n) climbing toward π.",
   eli5="Take a list of numbers, any numbers you like. Now do a special kind of mixing: multiply every pair together and divide by the sum of their positions, then add all of that up. Hilbert found that this total can never be bigger than pi times the sum of your numbers squared. Pi again! And pi is the best possible: you can get as close to it as you want with longer and longer lists, but never past it. The page tries bigger and bigger lists and watches the score creep toward pi without ever getting there.",
   grown="Hilbert's inequality (in his lectures, published by Weyl 1908; the sharp constant π by Schur 1911) states Σₘ,ₙ aₘaₙ/(m + n) ≤ π Σ aₙ² for real sequences (indices from 1), with π optimal; equivalently the infinite Hilbert matrix 1/(m + n) is a bounded operator on ℓ² of norm π, and its finite sections' norms approach π only like π − π²/(2 ln N). It underlies the study of Hankel operators and the Carleman inequality. The page finds the largest eigenvalue of the N × N section by power iteration for N = 25, 100, 400 (1.5566, 1.8800, 2.1213) and checks it rises and stays below π. The drawing plots the norm against log N with the ceiling at π.",
   draw=INK+r'''const sizes=[4,8,16,32,64,128,256], vals=[]; let i=0, t=0;
  return k2=>{ t+=.004; if(i<sizes.length&&++this.f%30===0){ vals.push(H.hilbertNorm(sizes[i],80)); i++; } else if(i>=sizes.length&&++this.f%300===0){ vals.length=0; i=0; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4+Math.sin(t)*.15,.3,10), X=k=>-3+k/6*6, Z=v=>-1.6+v/Math.PI*3;
    ln(g,cam([-3.2,0,Z(Math.PI)]),cam([3.2,0,Z(Math.PI)]),PINK,2.5); txt(g,'π',cam([3.3,0,Z(Math.PI)]),PINK,15);
    vals.forEach((v,k)=>{ poly(g,[[X(k)-.25,0,-1.6],[X(k)+.25,0,-1.6],[X(k)+.25,0,Z(v)],[X(k)-.25,0,Z(v)]].map(p=>cam(p)),INKK,1.2,true,k%2?BLUE:TEAL); txt(g,String(sizes[k]),cam([X(k)-.1,0,-1.85]),INKK,10); });
    return 'size of the table 1/(m + n): '+sizes.slice(0,vals.length).join(', ')+' · its biggest stretch '+(vals.length?vals[vals.length-1].toFixed(4):'…')+' · creeping toward π, never past it'; };''')

sp(n='13', slug='hilbert-cube', name='The Hilbert Cube', art='dots', check='H.checkCube()',
   blurb="A box with infinitely many sides, of lengths 1, ½, ⅓, ¼ …: it has infinitely many directions, yet its longest diagonal is only π/√6 ≈ 1.28, and it is compact.",
   eli5="Imagine a box that has not three directions (length, width, height) but infinitely many, one after another. The first side is 1 long, the next is a half, then a third, a quarter, and so on, each one shorter. How long is the longest line you could fit inside, from one corner to the opposite? You might think infinity! But it's only about 1.28, because the sides shrink fast enough. In fact it's pi divided by the square root of 6. Mathematicians love this box because it's infinitely roomy, yet everything in it stays close together.",
   grown="The Hilbert cube [0, 1] × [0, ½] × [0, ⅓] × … ⊂ ℓ² (Hilbert's work on infinite-dimensional geometry, c. 1906) is compact (Tychonoff), infinite-dimensional and homeomorphic to the countable product [0, 1]^ℕ; every compact metric space embeds in it, and by Keller's theorem every infinite-dimensional compact convex subset of ℓ² is homeomorphic to it. Its diameter is √(Σ1/n²) = π/√6 by Euler's Basel sum. The page sums a million terms (from the small end, for accuracy) to get 1.282549 against π/√6 = 1.282550, and checks 2,000 random point pairs in its first 200 dimensions never exceed the diameter. The drawing shows the first three sides as a real box, with the next ones as shrinking bars.",
   draw=INK+r'''let pts=[], t=0;
  return k2=>{ t+=.004; if(pts.length<400) pts.push([Math.random(),Math.random()/2,Math.random()/3]); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.5,.45,10), S=3;
    const B=[[0,0,0],[1,0,0],[1,.5,0],[0,.5,0],[0,0,1/3],[1,0,1/3],[1,.5,1/3],[0,.5,1/3]].map(p=>cam([(p[0]-.5)*S,(p[1]-.25)*S,(p[2]-1/6)*S])); [[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]].forEach(([a,b])=>ln(g,B[a],B[b],BLUE,2.2)); ln(g,B[0],B[6],PINK,2.5);
    pts.forEach(p=>disc(g,cam([(p[0]-.5)*S,(p[1]-.25)*S,(p[2]-1/6)*S]),2,TEAL,null,1,.8));
    for(let k=1;k<=30;k++){ const q1=cam([1.9,-1.6+k*.1,-1.2]), q2=cam([1.9+1/k*1.2,-1.6+k*.1,-1.2]); ln(g,q1,q2,k<4?BLUE:ORNG,2); }
    let s=0; for(let k=1;k<=30;k++) s+=1/(k*k); return 'the first three sides (1, ½, ⅓) as a box · orange bars: sides 4 to 30 · diagonal through 30 sides '+Math.sqrt(s).toFixed(4)+' → π/√6 = 1.2826 with all of them'; };''')

sp(n='14', slug='the-entscheidung-swarm', name='The Entscheidung Swarm', art='bands', check='H.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen: each re-proved, then a colony of ants choosing between a short and a long bridge with no ant measuring either, settling on the short one by scent alone, and a blind colony rejected.",
   eli5="Hilbert wanted a machine that could always make the right decision. This last page re-checks all thirteen other pages first. Then it shows a crowd that makes a smart decision with no machine and no leader: an ant colony. Between the nest and some food there are two bridges, one short and one long. Each ant just picks a bridge, a bit more likely the one that smells more of other ants. Ants on the short bridge get back sooner, so it gets smelly faster, so more ants pick it... Soon nearly everyone uses the short bridge! Ants that can't smell just pick at random, half and half, forever.",
   grown="Page 14 runs the thirteen subject checks of pages 01–13, then Deneubourg, Aron, Goss and Pasteels's double-bridge model (1990), the experiment behind ant colony optimisation (Dorigo 1992): each ant chooses a branch with probability (k + Sᵢ)²/((k + S₁)² + (k + S₂)²), S the pheromone so far (k = 20), laying half its mark on the way out and the rest when its round trip completes, which takes twice as long on the long branch. Across five colonies of 4,000 ants the last 1,000 choices go to the short branch almost always, against 50% for scentless ants (control). Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing sends ants over the two bridges, the trail thickening where they choose.",
   draw=INK+r'''let s=0, l=0, ants=[], t=0, picks=[], tick=0; const res=H.lastAll||H.CHECKS.map(()=>({ok:true}));
  const path=(short,u)=>{ const x=-2.6+5.2*u; return short?[x,-.7-Math.sin(Math.PI*u)*.4,0]:[x,.9+Math.sin(Math.PI*u)*1.3,0]; };
  return k2=>{ t+=.004; tick++; if(tick%3===0){ const ps=(20+s)**2/((20+s)**2+(20+l)**2), sh=Math.random()<ps; ants.push({sh,u:0,back:false}); if(sh) s+=.5; else l+=.5; picks.push(sh?1:0); if(picks.length>200) picks.shift(); }
    for(const a of ants){ a.u+=a.sh?.012:.006; if(a.u>=1&&!a.back){ a.back=true; a.u=0; } else if(a.u>=1&&a.back){ a.done=true; if(a.sh) s+=.5; else l+=.5; } } ants=ants.filter(a=>!a.done); if(tick>6000){ s=0; l=0; ants=[]; picks=[]; tick=0; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.4)*.2,.85,9);
    for(const sh of [true,false]){ const P=[]; for(let u=0;u<=1.001;u+=.04) P.push(cam(path(sh,u))); const tr=sh?s:l; poly(g,P,sh?PINK:BLUE,2+Math.min(14,tr/40)); }
    disc(g,cam([-2.6,0,0]),14,YEL,INKK,2); disc(g,cam([2.6,0,0]),14,TEAL,INKK,2); for(const a of ants){ const u=a.back?1-a.u:a.u; disc(g,cam(path(a.sh,u)),2.4,INKK,null); }
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?PINK:'#999'; g.fillRect(x,k2.h*.93,k2.w*.06,8); }
    const share=picks.length?picks.reduce((a,b)=>a+b,0)/picks.length:0; return 'nest (yellow) to food (green) · recent choices of the short bridge '+(share*100).toFixed(0)+'% · trail width = scent · pink tiles: the thirteen pages, all re-proved'; };''')

ART = r"""
  // ---------- THE PRINT: an original two- or three-colour risograph made on load (MODEL): halftone shapes, overprints, misregistration, grain; the colony forages on the overprints ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), R=rnd; const inks=[['#ff48b0','#0078bf'],['#ff48b0','#ffe800'],['#0078bf','#ffe800'],['#ff6c2f','#0078bf'],['#00a95c','#ff48b0']][(R()*5)|0];
    g.fillStyle='#f6f1e7'; g.fillRect(0,0,W,H); g.globalCompositeOperation='multiply';
    const layer=(ink,dx,dy)=>{ g.fillStyle=ink; g.strokeStyle=ink; const shapes=5+((R()*4)|0); for(let s=0;s<shapes;s++){ const x=W*R()+dx, y=H*R()+dy, r=H*(.08+.22*R()), k=R();
        if(kind==='dots'||k<.4){ // halftone disc: dot size falls off from the centre
          const step=7; for(let yy=y-r;yy<y+r;yy+=step) for(let xx=x-r;xx<x+r;xx+=step){ const d=Math.hypot(xx-x,yy-y)/r; if(d>1) continue; g.beginPath(); g.arc(xx,yy,step*.55*(1-d*.8),0,7); g.fill(); } }
        else if(k<.7){ g.globalAlpha=.85; g.beginPath(); g.arc(x,y,r,0,7); g.fill(); g.globalAlpha=1; }
        else { g.globalAlpha=.85; g.save(); g.translate(x,y); g.rotate(R()*3); g.fillRect(-r,-r*.3,2*r,r*.6); g.restore(); g.globalAlpha=1; } }
      if(kind==='bands'){ g.lineWidth=10+R()*14; for(let b=0;b<3;b++){ g.beginPath(); const y0=H*R(); g.moveTo(0+dx,y0+dy); g.bezierCurveTo(W*.3,y0+H*(R()-.5),W*.6,y0+H*(R()-.5),W+dx,y0+dy+H*(R()-.5)*.4); g.stroke(); } } };
    layer(inks[0],0,0); layer(inks[1],3+R()*3,-2-R()*3); // second drum, off-register
    g.globalCompositeOperation='source-over';
    const im=g.getImageData(0,0,W,H); for(let i=0;i<im.data.length;i+=4){ const n=(R()-.5)*22; im.data[i]+=n; im.data[i+1]+=n; im.data[i+2]+=n; } g.putImageData(im,0,0); // paper grain
    g.font='800 '+Math.round(H*.09)+'px "Space Grotesk","Helvetica Neue",Arial,sans-serif'; g.fillStyle='rgba(42,42,53,.85)'; g.fillText('HILBERT',W*.05,H*.95); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2], L=(r+g+b)/3; B2[i]=L<120?1:L<180?.5:0; } // overprints, where two inks stack, print darkest
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--pink:#ff48b0;--blue:#0078bf;--yel:#ffe800;--teal:#00a95c;--orng:#ff6c2f;--paper:#f6f1e7;--ink:#2a2a35}
body{margin:0;min-height:100vh;font:17px/1.6 "Space Grotesk","Helvetica Neue",Arial,sans-serif;color:var(--ink);background:radial-gradient(circle,rgba(0,120,191,.55) 30%,transparent 32%) 0 0/16px 16px,radial-gradient(circle,rgba(255,72,176,.6) 30%,transparent 32%) 8px 8px/16px 16px,linear-gradient(135deg,#ffe800,#ff9fd3)}
main{max-width:1000px;margin:4vh auto;padding:42px 46px 34px;background:var(--paper);box-shadow:8px 8px 0 var(--pink),5px 5px 0 var(--blue);position:relative}
main::before{content:"";position:absolute;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23n)' opacity='.08'/%3E%3C/svg%3E")}
.kick{font:800 12px "Space Grotesk",Arial,sans-serif;letter-spacing:.3em;text-transform:uppercase;color:var(--blue)}
h1{margin:.1em 0 .3em;font:800 clamp(34px,6vw,64px)/.98 "Space Grotesk","Helvetica Neue",Arial,sans-serif;color:var(--pink);text-shadow:3px 2px 0 rgba(0,120,191,.75);letter-spacing:-.01em}
.eli5{margin:22px 0;padding:20px 24px;background:var(--yel);box-shadow:4px 4px 0 var(--pink);font-size:18px;mix-blend-mode:multiply}
.eli5 h2{margin:0 0 6px;font:800 20px "Space Grotesk",Arial,sans-serif;color:var(--blue);text-shadow:2px 1px 0 rgba(255,72,176,.6)}
figure{margin:22px 0}figcaption{font:600 12px "Space Grotesk",Arial,sans-serif;color:#555;margin-top:6px}
canvas{display:block;width:100%;box-shadow:5px 5px 0 var(--blue)}
canvas#sim{aspect-ratio:3/2;background:var(--paper)}
canvas#art{aspect-ratio:3/2;background:var(--paper)}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:800 11px "Space Grotesk",Arial,sans-serif;border:2px solid var(--ink)}.LIT{background:#7fe0a8}.AMBER{background:var(--yel)}.WALL{background:var(--pink);color:#fff}.MODEL{background:#a9d3f0}
h3{font:800 20px "Space Grotesk",Arial,sans-serif;color:var(--blue);text-shadow:2px 1px 0 rgba(255,72,176,.5)}
code{word-break:break-all;font-size:11px}a{color:var(--blue);font-weight:800}
.list{columns:2}.note{font-size:13px;color:#555}
body.thumb{background:var(--paper)}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none}body.thumb main::before{display:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'page __N__ of 14 · on Hilbert'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the print?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find where the two inks overprint darkest and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a risograph print made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The print: an original two-drum risograph generated on this load (halftone discs, bands, off-register overprints, paper grain; never the same twice) and a colony of 600 agents foraging on its overprints.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is where the two inks overprint.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The misregistration is deliberate.</p>'),
 ('the piece and the op-art style are ornament.', 'the print and the risograph style are ornament.'),
 ('__OLIB__', '__HLIB__'), ('O=OP_LIB', 'H=HILBERT_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#2a2a35';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='#ffe800';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this print'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Hilbert __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/hilbert/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__HLIB__', HLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/hilbert', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/hilbert.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:24} {o['seal'][:12]}")
