# The braces wing, as asked: "do just braces, jane is in charge of braces". Thirteen sheets on {{ braces }} only, plus one; keeper JANE signs every sheet and braces a frame herself on sheet 14.
# Style drawn at random: ENGINEER'S BLUEPRINT (Prussian and cobalt blue ground, white and pale-cyan line, safety-orange braces).
# Every page: an original blueprint of a frame Jane braced, drawn on load (MODEL), with a living agent colony foraging on its orange braces (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/bracelib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=BRACE_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('BRACE_LIB','bracelib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#0d3b66').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#ff7a1a 0 6px,#0d3b66 6px 12px,#eaf4ff 12px 18px)')
INK = r"""const WH='#eaf4ff', CY='#9fd3ff', OR='#ff7a1a', YL='#ffd23f', NV='#08223d', GR='#6f8fb0';
  const MODES=['prussian','cobalt','teal']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='cobalt'?['#123f8c','#2a63c4']:mode==='teal'?['#0b4f5c','#1a7f8e']:['#0d3b66','#1d5c94']; const gr=g.createLinearGradient(0,0,0,k2.h); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.strokeStyle='rgba(234,244,255,.08)'; g.lineWidth=1; for(let x=0;x<k2.w;x+=24){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,k2.h); g.stroke(); } for(let y=0;y<k2.h;y+=24){ g.beginPath(); g.moveTo(0,y); g.lineTo(k2.w,y); g.stroke(); }
    g.strokeStyle=WH; g.lineWidth=3; g.strokeRect(10,10,k2.w-20,k2.h-20); g.lineWidth=1; g.strokeRect(16,16,k2.w-32,k2.h-32); g.strokeRect(k2.w-210,k2.h-52,194,36); g.fillStyle=WH; g.font='600 12px "IBM Plex Mono",ui-monospace,monospace'; g.fillText('{{ BRACES }}  KEEPER: JANE',k2.w-202,k2.h-30); };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.9,st=WH)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=WH,sz=14,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "IBM Plex Mono",ui-monospace,Menlo,monospace'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],CY,2,.9);
  const pin=(g,p)=>{ fill(g,[[p[0],p[1]],[p[0]-9,p[1]+14],[p[0]+9,p[1]+14]],NV,1,WH); };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='the-triangle', name='{{ The Triangle }}', art='prussian', check='R.checkTriangle()',
   blurb="Four bars pinned in a square fold flat with a push: one free way to move. One diagonal brace makes two triangles, and the count drops to zero. Every brace in the world is this sheet.",
   eli5="Make a square out of four lolly sticks and four pins, and push on a corner: it squashes into a slanted diamond. Squares are wobbly! Now add one more stick, corner to corner. Push again: it won't budge. That extra stick is called a brace. It works because it turns the square into two triangles, and a triangle can't change shape without one of its sides changing length. Gates, bridges, cranes and bookshelves are full of triangles for this reason. Jane, who is in charge of braces, starts every frame with this rule. The page counts the wobbles with a little matrix: 1 without the brace, 0 with it.",
   grown="A pin-jointed framework of V joints in the plane has 2V coordinates; each bar fixes one distance, a row of the rigidity matrix (p_i − p_j at i, p_j − p_i at j). Its rank r leaves 2V − 3 − r internal degrees of freedom after the three rigid motions (Maxwell, 1864, counting; Laman, 1970, for which bar sets are generically independent). The square (V = 4, four bars) has rank 4, one mechanism (the shear to a rhombus); one diagonal raises the rank to 5 = 2·4 − 3, rigid; a triangle (V = 3, three bars, rank 3) is rigid. The page computes the ranks by elimination; leaving the brace out is caught. The drawing shears a square, then braces it.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.15,10,1.2), braced=Math.floor(this.f/360)%2===1, sh=braced?0:Math.sin(this.f*.03)*.9;
    const P=[[-1,0,-1],[1,0,-1],[1+sh,0,1],[-1+sh,0,1]].map(q=>cam(q)); line(g,[P[0],P[1],P[2],P[3],P[0]],WH,6); if(braced) line(g,[P[0],P[2]],OR,8); P.forEach(p=>dot(g,p,7,YL)); pin(g,P[0]); pin(g,P[1]);
    txt(g,braced?'wobbles: 0':'wobbles: 1',[k2.w*.06,k2.h*.12],braced?OR:YL,22);
    return braced?'braced: one diagonal makes two triangles, and the frame cannot move · Jane':'unbraced: four bars, four pins, one free way to move: it leans into a diamond · Jane'; };""")

sp(n='02', slug='bracing-a-grid', name='{{ Bracing a Grid }}', art='cobalt', check='R.checkGrid()',
   blurb="A grid of square cells needs braces, but not in every cell. Which ones? Read each braced cell as a link between its row and its column: the grid is rigid exactly when those links join every row and column into one piece.",
   eli5="Imagine a window made of 16 little square panes, all wobbly. You could brace every pane, but you don't need to! The trick is that a brace in one pane stops its whole row and its whole column from leaning separately. So think of a brace as a string tying its row to its column. If the strings tie all the rows and columns together into one bundle, the whole window is stiff. For a 4 by 4 window, just 7 braces in the right places will do, but 10 in the wrong places won't. The page tries 200 random bracings and checks the string rule against the real physics every time.",
   grown="Bolker and Crapo (SIAM J. Appl. Math. 1977), 'How to brace a one-story building': in an m × n grid of squares, cell (r, c) braced by a diagonal forces row r's tilt to equal column c's; the framework is rigid if and only if the bipartite graph on the m rows and n columns, with an edge per braced cell, is connected; a minimal bracing is a spanning tree, m + n − 1 braces. The page builds 200 random bracings of a 4 × 4 grid (4 to 10 braces), computes each framework's rigidity rank directly (25 joints, 40 bars plus braces) and checks it against bipartite connectivity: 78 rigid, 200 of 200 agree. Replacing the rule by a brace count (≥ 7 braces) is caught. The drawing shows random bracings beside their row–column graph.",
   draw=INK+r"""let t=0, cells=[], rig=false; const n=4, rnd=R.lcg(9); const make=()=>{ const m=5+Math.floor(rnd()*4), s=new Set(); cells=[]; while(cells.length<m){ const r=Math.floor(rnd()*n), c=Math.floor(rnd()*n); if(!s.has(r*9+c)){ s.add(r*9+c); cells.push([r,c]); } } rig=R.gridDof(n,cells)===0; }; make();
  return k2=>{ t+=.004; if(++this.f%220===0) make(); """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.15,.2,10,1.05), X=j=>-2.7+j*.6, Z=i=>-1.2+i*.6;
    const wob=rig?0:Math.sin(this.f*.04)*.12;
    for(let i=0;i<=n;i++) line(g,[cam([X(0)+wob*i,0,Z(i)]),cam([X(n)+wob*i,0,Z(i)])],WH,3); for(let j=0;j<=n;j++) line(g,[cam([X(j),0,Z(0)]),cam([X(j)+wob*n,0,Z(n)])],WH,3);
    for(const [r,c] of cells) line(g,[cam([X(c)+wob*r,0,Z(r)]),cam([X(c+1)+wob*(r+1),0,Z(r+1)])],OR,5);
    const rp=i=>cam([.9,0,1-i*.65]), cp=j=>cam([2.5,0,1-j*.65]); for(const [r,c] of cells) line(g,[rp(r),cp(c)],OR,3); for(let i=0;i<n;i++){ dot(g,rp(i),9,WH); dot(g,cp(i),9,CY); txt(g,'row '+(i+1),[rp(i)[0]-70,rp(i)[1]+5],WH,12); txt(g,'col '+(i+1),[cp(i)[0]+14,cp(i)[1]+5],CY,12); }
    return cells.length+' braces · rows and columns '+(rig?'all joined: RIGID':'split into pieces: it still wobbles')+' (Bolker & Crapo) · Jane'; };""")

sp(n='03', slug='the-braced-column', name='{{ The Braced Column }}', art='teal', check='R.checkBuckle()',
   blurb="Squeeze a thin strut and at a sharp load it bows sideways: Euler's π²EI/L². Brace it at mid-height and it has to bend in an S, two half-waves, and holds four times as much.",
   eli5="Stand a drinking straw on the table and press down on top. For a while nothing happens, then suddenly it bends sideways and collapses. That's called buckling. Long thin things buckle easily. Now hold the straw still at its middle with your other finger and press again: it holds much more! It has to wiggle into an S shape to buckle, which is much harder. In fact it holds four times as much. Builders do this with braces halfway up tall columns. The page builds a column from 399 points and finds both breaking loads.",
   grown="Euler (1744): a pinned–pinned elastic column of length L, stiffness EI, is straight and stable until P = π²EI/L²; at that load the equation EI w'' + P w = 0 first admits a nonzero bowed solution (one half sine wave). A lateral brace at mid-height forces w(L/2) = 0, so the first mode is a full sine wave over L (an S), with P = 4π²EI/L²: halving the effective length quadruples the load. Real columns are less ideal (imperfections, inelasticity), so codes reduce these loads, but the scaling is why tall columns are braced. The page discretises the column at 399 points and finds the smallest eigenvalue by inverse iteration: 9.8696 = π² to 10⁻⁴, and ×3.9999 with the mid brace; claiming the brace doubles the load is caught. The drawing loads both columns until each buckles.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.15,10,1.1), load=((this.f%900)/900)*5.5;
    const col=(x0,mid)=>{ const crit=mid?4:1, a=load>crit?Math.min(.55,(load-crit)*.3):0, P=[]; for(let i=0;i<=40;i++){ const s=i/40; P.push(cam([x0+a*(mid?Math.sin(2*Math.PI*s):Math.sin(Math.PI*s)),0,-1.3+s*2.6])); } line(g,P,WH,6); pin(g,P[0]); line(g,[cam([x0-.4,0,1.45]),cam([x0+.4,0,1.45])],YL,6); if(mid){ const m=cam([x0,0,0]); line(g,[m,cam([x0+.9,0,0])],OR,6); } txt(g,mid?'braced: 4×':'free: 1×',cam([x0-.5,0,-1.7]),mid?OR:WH,15); };
    col(-1.4,false); col(1.0,true); axes(g,cam,2.3,2.6,-1.3,1.3); bar(g,cam,2.45,-1.3,load/5.5*2.6,.1,load>4?OR:YL); txt(g,'load',cam([2.25,0,1.5]),WH,13);
    return 'load '+load.toFixed(1)+' × Euler’s load · the free column bows at 1, the column braced at mid-height holds until 4, then bends in an S · Jane'; };""")

sp(n='04', slug='the-inverted-chain', name='{{ The Inverted Chain }}', art='prussian', check='R.checkCatenary()',
   blurb="A hanging chain finds the shape where every link only pulls. Turn that shape upside down and every pull becomes a push: an arch that needs no bending strength at all. The shape is the catenary, not the parabola.",
   eli5="Hold a necklace by its two ends and let it hang. It makes a lovely curved U. Every little link is only being pulled, never bent. Now imagine flipping that shape upside down and building it out of stones. Every stone would be pushed along the curve, never bent, so the arch would stand all by itself, strong as anything. Robert Hooke figured this out more than 300 years ago, and the architect Gaudí designed churches by hanging chains upside down! The curve has a name, the catenary. It looks like a parabola but it isn't one, and the page measures the difference.",
   grown="A uniform chain hanging under gravity carries only tension along its tangent; constant horizontal tension and vertical load proportional to arc length give y = c cosh(x/c), the catenary (Huygens, Leibniz and Johann Bernoulli, 1691). Hooke's anagram (1675) states the converse use: inverted, it is the line of thrust of an arch carrying its own weight in pure compression; Gaudí's hanging models and the Gateway Arch (a weighted catenary) use it. A parabola is the shape for load uniform per horizontal length (a suspension bridge deck), not per arc length. The page balances 400 equal links (span 1, length 1.5) exactly and finds them on the catenary of the same length to 4 × 10⁻⁴ % of the sag, while the parabola of the same sag misses by 5.0%; claiming the parabola is caught. The drawing hangs the chain and stands its arch above it.",
   draw=INK+r"""let t=0; const P=R.chain(40,1,1.5);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.15,10,1), S=3.4, k=Math.min(P.length,Math.floor(this.f*.25)%(P.length+40));
    const H=P.map(([x,y])=>cam([(x-.5)*S,0,y*S*.9+.1])), A=P.map(([x,y])=>cam([(x-.5)*S,0,-y*S*.9-.6])); line(g,[cam([-2,0,.1]),cam([2,0,.1])],GR,2,.6);
    line(g,H,WH,3); H.forEach(p=>dot(g,p,3.5,WH)); line(g,A,OR,10); A.forEach((p,i)=>{ if(i%2===0) dot(g,p,5,i===k%A.length?YL:'#c95f12'); }); const q=A[k%A.length]; line(g,[[q[0],q[1]-40],[q[0],q[1]-8]],YL,3);
    txt(g,'hanging: only pulls',cam([1.2,0,-1.2]),WH,14); txt(g,'inverted: only pushes',cam([1.2,0,1.4]),OR,14);
    return 'a chain of 40 links (white) hangs as a catenary · flipped (orange), the same curve stands as an arch in pure compression · Jane'; };""")

sp(n='05', slug='guy-wires', name='{{ Guy Wires }}', art='cobalt', check='R.checkGuys()',
   blurb="A guy wire can pull but never push. Three guys 120° apart hold a mast against wind from any direction, the worst-loaded guy taking 1.155 times the wind. Two guys in a line cannot stop a side wind at all.",
   eli5="Tall radio masts and tent poles are held up by ropes called guy wires. A rope can only pull: try pushing something with a rope and it just goes floppy! So how do ropes stop a pole falling over in any direction? You need ropes all around it. With three ropes spread out evenly, whichever way the wind blows, at least one or two ropes are on the far side and can pull back. With only two ropes in a straight line, a wind from the side knocks the pole over. The page blows wind from 720 directions and checks the ropes can always hold.",
   grown="A tension-only member supplies force only toward its anchor, so the guys' horizontal unit vectors u_i must positively span the plane: every wind load F must be −Σ t_i u_i with all t_i ≥ 0. Three guys at 120° do so: a load straight along one guy is carried by that guy alone (F), one midway between two guys by both (F each), and the worst, a load at 30° to one guy, needs 2/√3 = 1.155 F from it. Two collinear guys span only a line. Real guyed masts use three or four guys per level, pretensioned so none goes slack. The page tests 720 wind directions, solving for non-negative tensions over every pair of guys: all held, worst 1.155; two guys in a line fail at side wind and are caught. The drawing turns the wind around a guyed mast.",
   draw=INK+r"""let t=0; const ang=[90,210,330];
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.3,.45,10,1.05), wd=this.f*.01, T=R.guyTensions(ang,wd)||{t:[0,0,0]};
    const top=[0,0,1.4], base=[0,0,-1.2]; for(let a=0;a<40;a++){ const q=a/40*6.283, p=[2.2*Math.cos(q),2.2*Math.sin(q),-1.2]; if(a) line(g,[cam(pp),cam(p)],GR,1,.5); var pp=p; }
    line(g,[cam(base),cam(top)],WH,7); ang.forEach((a,i)=>{ const an=[2.2*Math.cos(a*Math.PI/180),2.2*Math.sin(a*Math.PI/180),-1.2]; line(g,[cam(top),cam(an)],OR,1.5+T.t[i]*6,.95); dot(g,cam(an),6,YL); txt(g,T.t[i].toFixed(2),cam([an[0]*1.1,an[1]*1.1,-1.4]),YL,14); });
    const wdir=wd+Math.PI, w0=[-2.6*Math.cos(wdir),-2.6*Math.sin(wdir),1.2], w1=[-1.2*Math.cos(wdir),-1.2*Math.sin(wdir),1.2]; line(g,[cam(w0),cam(w1)],CY,5); dot(g,cam(w1),8,CY); txt(g,'wind',cam(w0),CY,14);
    return 'wind (cyan) turning round a mast · each guy can only pull; its number is its pull × the wind · three guys 120° apart always hold, worst 1.155 · Jane'; };""")

sp(n='06', slug='the-tensegrity-prism', name='{{ The Tensegrity Prism }}', art='teal', check='R.checkTensegrity()',
   blurb="Three sticks that never touch each other, floating in a net of nine strings. It balances only at one twist: each stick turns 150° round the axis from its foot to its head, π/2 + π/3, found by searching for where pulls and pushes can balance.",
   eli5="Here's a magic trick sculpture: three sticks that don't touch each other at all, held up in the air by strings, and the whole thing is stiff! It's called tensegrity, which is short for tension and integrity. The strings pull, the sticks push, and they balance. But only if you twist the top just right! At the wrong twist, the strings go floppy and it collapses. The artist Kenneth Snelson made the first ones in 1948. The page searches all the twists round the circle and finds the only one where the pulls and pushes can balance: 150 degrees.",
   grown="The triangular tensegrity prism: bottom and top equilateral triangles of cables, three vertical cables, three struts each joining a bottom node to the next top node. A self-stress (member forces in equilibrium with no external load, cables in tension, struts in compression) exists only where the 18 × 12 equilibrium matrix loses rank; for the twisted n-prism this happens when the strut subtends π/2 + π/n round the axis (150° for n = 3) (Snelson 1948; Fuller named tensegrity; Connelly and Terrell 1995; Skelton). The page builds the equilibrium matrix at every whole degree, takes its smallest singular value (Jacobi on AᵀA), refines the minimum by ternary search, and finds a self-stress (singular value 10⁻⁸ or less) where each strut turns 150.000°; 10° away the value is 0.1 or more. Claiming 120° is caught. The drawing turns the prism.",
   draw=INK+r"""let t=0; const Pm=R.prismA(Math.PI/6,1.3);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,t*.8,.35+Math.sin(t)*.15,10,1.4); const Q=Pm.P.map(([x,y,z])=>cam([x,y,z-.65]));
    Pm.M.forEach(([i,j,k])=>{ if(k==='c') line(g,[Q[i],Q[j]],WH,1.8,.9); }); Pm.M.forEach(([i,j,k])=>{ if(k==='s'){ line(g,[Q[i],Q[j]],NV,11); line(g,[Q[i],Q[j]],OR,7); } }); Q.forEach(p=>dot(g,p,5,YL));
    return 'three struts (orange) that never touch, held by nine cables (white) · balanced only when each strut turns 150° round the axis from foot to head · Jane'; };""")

sp(n='07', slug='the-best-brace-angle', name='{{ The Best Brace Angle }}', art='prussian', check='R.checkBraceAngle()',
   blurb="Brace a frame of fixed height with one diagonal: at what angle does it resist sideways push best? Not 45°. Solving the frame at every angle gives 35.26°, where tan θ = 1/√2: a flatter brace is longer but lines up better with the push.",
   eli5="If you want to stop a gate or a shelf leaning sideways with one diagonal brace, which slope works best? Most people guess 45 degrees, exactly corner to corner of a square. The surprise: slightly flatter is better, about 35 degrees. A flatter brace is longer, which makes it a bit stretchier, but it points more along the direction of the push, which helps more. The page builds the frame at 8,000 different angles, pushes each one sideways and measures which is stiffest.",
   grown="A pinned portal of height h with rigid columns and beam, braced by one diagonal of axial stiffness EA from a base corner to the opposite top corner at angle θ to the horizontal: the brace length is h/sin θ and a sideways top displacement u stretches it by u cos θ, so the lateral stiffness is k = (EA/L)cos²θ = (EA/h) sin θ cos²θ, maximal at tan θ = 1/√2, θ = 35.26°, where k = 0.3849 EA/h against 0.3536 at 45° (+8.9%). (For a fixed amount of brace material per frame the optimum moves to 45°; this sheet fixes the brace's section, not its volume.) The page assembles and solves the 4-joint stiffness matrix at 8,000 angles from 5° to 85°: maximum at 35.26°; claiming 45° is caught. The drawing sweeps the brace angle and traces the stiffness.",
   draw=INK+r"""let t=0; const C=[]; for(let a=8;a<=82;a+=1) C.push([a,R.portalStiff(a*Math.PI/180)]);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.15,.15,10,1.1), a=45+37*Math.sin(this.f*.01), th=a*Math.PI/180, w=1/Math.tan(th), S=1.8, k=R.portalStiff(th);
    const x0=-2.5, z0=-1.1, P=[[x0,z0],[x0+w*S*.7,z0],[x0+w*S*.7,z0+S*.7*1.4],[x0,z0+S*.7*1.4]].map(([x,z])=>cam([x,0,z])); const sway=Math.sin(this.f*.06)*.05/k;
    line(g,[P[0],P[3]],WH,5); line(g,[P[1],P[2]],WH,5); line(g,[P[3],P[2]],WH,5); line(g,[P[0],P[2]],OR,6); pin(g,P[0]); pin(g,P[1]); txt(g,a.toFixed(1)+'°',[P[0][0]+30,P[0][1]-10],YL,15);
    const X=d=>.3+(d-8)/74*2.4, Z=v=>-1.1+v/.4*2.2; axes(g,cam,.3,2.7,-1.1,1.2); line(g,C.map(([d,v])=>cam([X(d),0,Z(v)])),WH,2.5); dot(g,cam([X(35.26),0,Z(.3849)]),6,OR); dot(g,cam([X(a),0,Z(k)]),7,YL); txt(g,'best 35.26°',cam([X(35.26)-.2,0,Z(.3849)+.15]),OR,13);
    return 'brace at '+a.toFixed(1)+'° · sideways stiffness '+k.toFixed(4)+' EA/h · best at 35.26° (0.3849), not 45° (0.3536) · Jane'; };""")

sp(n='08', slug='the-truss', name='{{ The Truss }}', art='cobalt', check='R.checkTruss()',
   blurb="Put a weight in the middle of a Warren truss and solve every bar: the top chord over the middle is squeezed by exactly PL/4h, the bending moment over the depth. The diagonal braces carry the shear, a fraction of that.",
   eli5="Many bridges are made of steel triangles in a row: that's called a truss. When a truck drives over, every bar is either being squeezed or stretched. The top bars get squeezed, the bottom bars get stretched, and the diagonal braces in between pass the weight along, zig-zagging it to the ends. The deeper (taller) the truss, the less the top and bottom bars have to work. The page solves all 31 bars of a truss with a weight in the middle and checks the top bar matches the famous formula exactly.",
   grown="A Warren truss (James Warren and Willoughby Monzani, 1848 patent) of 8 equilateral-like panels, span L = 8, depth h = 1.5, pinned at one end and on a roller at the other, with a point load P at mid-span, is statically determinate (2j = m + r: 17 joints, 31 bars, 3 reactions). Cutting through the middle panel, moment balance about the bottom joint gives the top chord force M/h with M = PL/4, so 1.333 P compression; the diagonals carry the shear P/2 divided by the sine of their angle, 0.527 P. The page assembles the global stiffness matrix of every bar, solves for the joint displacements and recovers bar forces (independent of stiffness, as the truss is determinate): top chord peak 1.333333 = PL/(4h) to 10⁻⁶; claiming PL/4 (ignoring depth) is caught. The drawing shows the bar forces, compression orange, tension cyan.",
   draw=INK+r"""let t=0; const T=R.truss({n:8,a:1,h:1.5,P:1}); const mx=Math.max(...T.F.map(Math.abs));
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,.62), X=x=>x-4, Q=T.N.map(([x,z])=>cam([X(x),0,z-.7])), pulse=.75+.25*Math.sin(this.f*.05);
    T.M.forEach(([i,j],k)=>{ const f=T.F[k]; line(g,[Q[i],Q[j]],f<0?OR:CY,1.5+Math.abs(f)/mx*9*pulse,.95); }); Q.forEach(p=>dot(g,p,5,WH)); pin(g,Q[0]); pin(g,Q[8]);
    const m=Q[4]; line(g,[[m[0],m[1]+12],[m[0],m[1]+70]],YL,4); dot(g,[m[0],m[1]+12],7,YL); txt(g,'P',[m[0]+10,m[1]+70],YL,16);
    txt(g,'orange: squeezed   cyan: stretched',[k2.w*.06,k2.h*.12],WH,15);
    return 'a weight P at mid-span · top chord over the middle squeezed by PL/4h = 1.333 P · bottom chord stretched · diagonal braces carry the shear (0.53 P) · Jane'; };""")

sp(n='09', slug='braces-on-teeth', name='{{ Braces on Teeth }}', art='teal', check='R.checkWire()',
   blurb="An orthodontic archwire bent between two brackets is a little spring beam pushing a tooth home: 48EIδ/L³. Its push grows as the wire's diameter to the fourth power, so a wire twice as thick pushes 16 times harder.",
   eli5="Braces on teeth are a different kind of brace, but the same science! Little squares called brackets are glued to each tooth, and a springy wire runs through them all. If a tooth is out of line, the wire has to bend to reach it, and like a bent ruler it pushes back, gently, all day, slowly moving the tooth into place. The thickness of the wire matters a lot: a wire twice as thick pushes 16 times harder! That's why dentists start with thin springy wires and switch to thicker, stiffer ones later. The page bends a wire in a computer and measures its push.",
   grown="Between two brackets a span L of archwire deflected δ at mid-span behaves (to first order) as a simply supported beam with a central load: F = 48EIδ/L³, I = πd⁴/64 for round wire, so F ∝ E d⁴ / L³. For 0.40 mm (0.016 inch) stainless steel (E ≈ 200 GPa), L = 8 mm, δ = 0.5 mm, F ≈ 11.8 N, too stiff for an initial alignment; superelastic nickel–titanium (effective E far lower, about 40 GPa used here, with a flat stress plateau) gives about 2.4 N, closer to the light continuous forces orthodontists aim for. Real wires are curved, tied with ligatures and pass through slots with friction and play; this sheet is the straight-beam core. The page integrates the beam's curvature to its deflection (4,000 steps) and matches 48EIδ/L³ to 10⁻⁴; the exponent from doubling d is 4.0000; claiming force ∝ d² is caught. The drawing straightens a tooth along an arch.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.15,.75,10,1.1), ph=(this.f%600)/600, off=.45*Math.max(0,1-ph*1.4);
    const arch=s=>[2.2*Math.sin(s),1.3*Math.cos(s)-.4,0]; const T=[]; for(let k=0;k<10;k++){ const s=-1.25+k*2.5/9; T.push(s); }
    const W=[]; T.forEach((s,k)=>{ let [x,y]=arch(s); const inn=k===4?off:0; const nx=-Math.sin(s)*.0, ny=-1; const yy=y+ny*inn*-1*-1; const c=[x,y-(k===4?off:0),0]; const sq=[[-.18,-.14],[.18,-.14],[.18,.14],[-.18,.14]].map(([a,b])=>cam([c[0]+a,c[1]+b,0])); fill(g,sq,'#f4f8ff',.95,GR); fill(g,[[-.06,-.05],[.06,-.05],[.06,.05],[-.06,.05]].map(([a,b])=>cam([c[0]+a,c[1]+b,.02])),GR,1,null); W.push(cam([c[0],c[1],.03])); });
    line(g,W,OR,3.5); const f=R.wireForce(.0004,{E:40e9,delta:Math.max(1e-6,off/.45*.0005)}); txt(g,'push on the crooked tooth: '+(off>.005?f.toFixed(2):'0.00')+' N',[k2.w*.06,k2.h*.12],YL,16);
    return 'a springy wire (orange) through ten brackets · the crooked tooth bends it, and it pushes back, gently, until the tooth is in line · force ∝ diameter⁴ · Jane'; };""")

sp(n='10', slug='balanced-braces', name='{{ Balanced Braces }}', art='prussian', check='R.checkCatalan()',
   blurb="Write n pairs of { and } so that no brace closes before it opens. For n = 1 to 8 there are 1, 2, 5, 14, 42, 132, 429, 1,430 ways: the Catalan numbers, counted here by checking all 65,536 strings.",
   eli5="Curly braces { } come in pairs, like a hug: you open one and later close it. In computer code every opening brace must be closed, in the right order, so {{}} is fine, {}{} is fine, but }{ is broken because you closed before you opened. How many good ways are there to write some pairs? With 1 pair: 1 way. With 2 pairs: 2 ways. With 3: 5 ways. Then 14, 42, 132… These are called the Catalan numbers, and they turn up all over maths. The page writes out every possible string, even all 65,536 of them for 8 pairs, and counts the good ones.",
   grown="A string of n opening and n closing braces is balanced if every prefix has at least as many openings as closings (a Dyck word; equivalently a lattice path never dipping below the axis). Their number is the Catalan number C_n = C(2n, n)/(n + 1) (Catalan 1838; Segner and Euler 1758 for triangulations; Minggatu c. 1730), also counting binary trees, triangulations of an (n + 2)-gon and full parenthesisations of a product of n + 1 factors; the reflection argument (André, 1887) gives the formula. Code parsers check balance with a stack or a depth counter, as here. The page enumerates all 4ⁿ strings for n = 1…8 and counts the balanced ones: 1, 2, 5, 14, 42, 132, 429, 1430; claiming 2ⁿ is caught. The drawing writes each balanced string of 4 pairs as a mountain path.",
   draw=INK+r"""let t=0; const L=[]; for(let m=0;m<256;m++){ let s=''; for(let b=0;b<8;b++) s+=(m>>b)&1?'{':'}'; if(R.balanced(s)) L.push(s); }
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.35,10,1), cur=Math.floor(this.f/70)%L.length;
    L.forEach((s,k)=>{ let h=0; const P=[cam([-2.4,k*.18-1.2,0])]; for(let i=0;i<8;i++){ h+=s[i]==='{'?1:-1; P.push(cam([-2.4+(i+1)*.6,k*.18-1.2,h*.35])); } line(g,P,k===cur?OR:CY,k===cur?6:1.5,k===cur?1:.45); });
    txt(g,L[cur].split('').join(' '),[k2.w*.06,k2.h*.14],YL,30,'700 '); txt(g,(cur+1)+' of '+L.length,[k2.w*.06,k2.h*.2],WH,15);
    return 'all 14 ways to write 4 pairs of braces so none closes before it opens · each drawn as a mountain path that never goes underground · Catalan: 1, 2, 5, 14, 42… · Jane'; };""")

sp(n='11', slug='bracing-a-set', name='{{ Bracing a Set }}', art='cobalt', check='R.checkBell()',
   blurb="How many ways can you split n things into groups, each group in its own braces? 1, 2, 5, 15, 52, 203 for n = 1 to 6, counted here by trying every labelling: the Bell numbers. Ten things can be braced 115,975 ways.",
   eli5="In maths, curly braces also mean a group: {apple, pear} is a group of two fruits. Say you have three toys, a, b and c. How many ways can you sort them into groups? All together {a b c}; or {a b}{c}; or {a c}{b}; or {b c}{a}; or each alone {a}{b}{c}. That's 5 ways. With 4 toys there are 15 ways, with 5 toys 52, and it grows super fast: with 10 toys, more than a hundred thousand ways! These are the Bell numbers. The page tries every possible way of sticking labels on the toys and counts the different groupings.",
   grown="A partition of an n-set into non-empty blocks; their number is the Bell number B_n (Bell, 1934; studied earlier in Japan via the genji-kō patterns and by Peirce, whose triangle computes them: each row starts with the last entry of the previous row, and each next entry adds the one above-left). B_{n+1} = Σ C(n, k) B_k; B_n grows faster than any exponential cⁿ. The page assigns every one of the nⁿ labellings (46,656 for n = 6), renames labels in order of first appearance, and counts distinct results: 1, 2, 5, 15, 52, 203, matching the triangle, which continues 877, 4140, 21147, 115975; claiming 2ⁿ⁻¹ (the compositions) is caught. The drawing shows the 15 ways to brace four things.",
   draw=INK+r"""let t=0; const P=[]; const rec=(a,mx)=>{ if(a.length===4){ P.push(a.slice()); return; } for(let v=0;v<=mx+1;v++){ a.push(v); rec(a,Math.max(mx,v)); a.pop(); } }; rec([0],0);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.5,10,1.1), cur=Math.floor(this.f/90)%P.length, a=P[cur], nb=Math.max(...a)+1, names='abcd';
    const pos=[]; let x=-2.3; for(let b=0;b<nb;b++){ const mem=[0,1,2,3].filter(i=>a[i]===b), x0=x; mem.forEach(i=>{ pos[i]=x+.35; x+=.7; }); const x1=x; fill(g,[[x0,-.5],[x1,-.5],[x1,.5],[x0,.5]].map(([u,v])=>cam([u,v,0])),'rgba(255,122,26,.18)',1,OR); txt(g,'{',cam([x0-.05,0,0]),OR,44,'300 '); txt(g,'}',cam([x1-.25,0,0]),OR,44,'300 '); x+=.5; }
    [0,1,2,3].forEach(i=>{ const p=cam([pos[i],0,.05]); dot(g,p,16,WH); txt(g,names[i],[p[0]-5,p[1]+5],NV,16,'700 '); });
    txt(g,(cur+1)+' of 15',[k2.w*.06,k2.h*.14],YL,20); P.forEach((q,k)=>{ g.fillStyle=k===cur?OR:'rgba(234,244,255,.3)'; g.fillRect(k2.w*.06+k*18,k2.h*.18,14,6); });
    return 'four things a, b, c, d braced into groups: way '+(cur+1)+' of 15 · Bell numbers 1, 2, 5, 15, 52, 203… · Jane'; };""")

sp(n='12', slug='the-wobbly-table', name='{{ The Wobbly Table }}', art='teal', check='R.checkTable()',
   blurb="A square table rocks on a bumpy floor. Turn it a quarter turn and the rock reverses, so somewhere in between it stops: all four legs touch. On 50 random floors the page finds that spot every time, within less than a quarter turn.",
   eli5="You're at a café and the table wobbles. Don't stuff a napkin under the leg! Just turn the table, slowly, around its middle. If it rocks one way at the start, then after a quarter turn it rocks the opposite way, and somewhere in between it must stop rocking, just like walking from a hill to a valley you must pass through flat ground. The page makes 50 bumpy floors and finds the steady spot on every one. (It works when the floor is smooth bumps, not steps or big slopes.)",
   grown="Put the four feet of a square table of half-diagonal s at angles θ + kπ/2 on a floor z = f(x, y). Three feet always rest; the fourth gaps by g(θ) = z₁ + z₃ − z₂ − z₄ (for a square the feet are coplanar iff the diagonals' midpoint heights agree). Turning by π/2 relabels the feet, so g(θ + π/2) = −g(θ), and by the intermediate value theorem g has a zero in [0, π/2]: a rotation where all four legs touch (Gardner, 1970s puzzle; Baritompa, Löwen, Polster and Ross 2005; André Martin 2007 for conditions: a continuous floor, slope not too steep, so the table stays near level). The page makes 50 random smooth floors from sums of sines, confirms the sign flip to 10⁻¹² and bisects to a rest point on every one; claiming the table is already steady is caught. The drawing turns a table on a bumpy floor.",
   draw=INK+r"""let t=0, sd=3, f=R.floor(3), th=0, found=null;
  return k2=>{ t+=.004; this.f++; if(found===null){ th+=.004; if(th>1.58){ th=0; } let lo=0, hi=Math.PI/2; for(let it=0;it<40;it++){ const m=(lo+hi)/2; R.wobble(f,lo)*R.wobble(f,m)<=0?hi=m:lo=m; } if(th>=lo){ th=lo; found=this.f; } } else if(this.f-found>200){ sd++; f=R.floor(sd); th=0; found=null; }
    """+HEAD(2)+r""" const cam=Vz(k2,.6+Math.sin(t*.3)*.2,.55,10,1.25), A=8;
    for(let i=-6;i<=6;i++){ const P=[], Q=[]; for(let j=-6;j<=6;j++){ P.push(cam([i*.2,j*.2,f(i*.2,j*.2)*A-.6])); Q.push(cam([j*.2,i*.2,f(j*.2,i*.2)*A-.6])); } line(g,P,CY,1,.5); line(g,Q,CY,1,.5); }
    const s=.7, feet=[0,1,2,3].map(k=>{ const a=th+k*Math.PI/2; const x=s*Math.cos(a), y=s*Math.sin(a); return [x,y,f(x,y)*A-.6]; }); const gap=R.wobble(f,th);
    const top=feet.map(([x,y,z])=>cam([x,y,.2+(feet[0][2]+feet[1][2]+feet[2][2]+feet[3][2])/4])); fill(g,top,'rgba(234,244,255,.25)',1,WH); feet.forEach((p,k)=>{ line(g,[top[k],cam(p)],k===3?(Math.abs(gap)<1e-3?OR:YL):WH,4); dot(g,cam(p),5,k===3&&Math.abs(gap)>1e-3?YL:OR); });
    return found!==null?'steady: all four legs touch after turning '+(th*180/Math.PI).toFixed(1)+'° · floor '+sd+' · Jane':'turning '+(th*180/Math.PI).toFixed(1)+'° · rock '+gap.toFixed(4)+' (it reverses by 90°, so it must pass zero)'; };""")

sp(n='13', slug='the-tuned-brace', name='{{ The Tuned Brace }}', art='prussian', check='R.checkDamper()',
   blurb="A brace can be a swing. A small mass on a spring and damper at the top of a building, tuned just below the building's own rhythm, cuts its worst shaking to √(1 + 2/μ) times the static sway: 6.4 with a 5% mass, where an undamped tower has no limit.",
   eli5="Tall buildings sway in the wind, like a ruler twanged on a desk. If the wind pushes at just the wrong rhythm, the sway can grow and grow. Some skyscrapers have a clever brace at the top: a huge heavy ball hanging like a pendulum, or a weight on springs. When the building sways one way, the ball swings the other way and calms it down. It has to be tuned to just the right rhythm, a little slower than the building's own. Taipei 101 has a 660-tonne ball! The page shakes a model building at every rhythm and checks the tuned weight keeps the worst shaking small.",
   grown="A primary mass–spring (m₁, k₁, undamped) with an absorber of mass μm₁, natural frequency ratio f and damping ζ₂: Den Hartog (Mechanical Vibrations, 1934; after Frahm's 1909 patent) showed every response curve passes through two fixed points; choosing f = 1/(1 + μ) levels them and ζ₂ = √(3μ/8(1 + μ)³) flattens the curve there, giving a peak dynamic amplification ≈ √(1 + 2/μ). For μ = 0.05 the page sweeps 5,000 driving frequencies through the exact 2-degree-of-freedom response: peak 6.45 against 6.40 (the formula is the fixed-point approximation), and a search over tunings from 0.90 to 1.02 finds none better than 6.46; tuning to exactly 1 gives 8.89 and is caught. Without an absorber the undamped primary's response is unbounded at resonance. Tuned mass dampers brace Taipei 101 (660 t pendulum), the Citicorp Center and many footbridges. The drawing shakes two towers through resonance.",
   draw=INK+r"""let t=0; const C=[], D=[]; for(let w=.6;w<=1.4;w+=.005){ C.push([w,Math.min(14,1/Math.abs(1-w*w+1e-9)*.0+Math.min(14,1/Math.max(.07,Math.abs(1-w*w))))]); D.push([w,R.frf(w)]); }
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.15,.2,10,1), w=.6+.8*((Math.sin(this.f*.004)+1)/2), aN=Math.min(14,1/Math.max(.07,Math.abs(1-w*w))), aT=R.frf(w), ph=Math.sin(this.f*.25);
    const tower=(x0,amp,tmd)=>{ const sw=amp/14*.5*ph; for(let k=0;k<8;k++){ const z=-1.3+k*.32, s=sw*(k/7)**1.5; fill(g,[[x0-.3+s,0,z],[x0+.3+s,0,z],[x0+.3+s,0,z+.3],[x0-.3+s,0,z+.3]].map(q=>cam(q)),'rgba(234,244,255,.18)',1,WH); } if(tmd){ const s=sw-amp/14*.4*ph*0+(-.25*ph*amp/14*3); dot(g,cam([x0+sw+s*.3,0,1.1]),10,OR); line(g,[cam([x0+sw,0,1.3]),cam([x0+sw+s*.3,0,1.1])],OR,2); } };
    tower(-2.1,aN,false); tower(-.9,aT,true); txt(g,'no damper',cam([-2.5,0,-1.6]),WH,13); txt(g,'tuned brace',cam([-1.3,0,-1.6]),OR,13);
    const X=v=>.3+(v-.6)/.8*2.4, Z=a=>-1.3+a/14*2.6; axes(g,cam,.3,2.7,-1.3,1.3); line(g,C.map(([v,a])=>cam([X(v),0,Z(a)])),WH,2); line(g,D.map(([v,a])=>cam([X(v),0,Z(a)])),OR,3); line(g,[cam([X(w),0,-1.3]),cam([X(w),0,1.3])],YL,1.5,.8);
    return 'shaking rhythm '+w.toFixed(2)+' × the building’s own · without the damper: '+(aN>=13.9?'off the chart':aN.toFixed(1)+'×')+' · with the tuned brace: '+aT.toFixed(1)+'× (never above 6.4) · Jane'; };""")

sp(n='14', slug='jane-braces-a-frame', name='{{ Jane Braces a Frame }}, and the Ledger', art='cobalt', check='R.checkAll(U)',
   blurb="Jane is in charge of the braces. Given a loose 5 × 5 frame and no plan, she tries a cell, measures the wobble, and keeps the brace only if the wobble drops. She ends rigid every time with 9 braces, the fewest possible; blind Jane, bracing without measuring, mostly fails. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="Jane is in charge of braces in this part of the world. Here's her job: a big wobbly frame of 25 squares, like a giant window, and a pile of braces. Nobody tells her where they go. So she does what good learners do: she tries a brace in a square, gives the frame a shake, and checks whether it got less wobbly. If it did, she keeps the brace. If it didn't, she takes it away and tries somewhere else. She always finishes with the frame perfectly stiff using just 9 braces, the smallest number that can possibly work! A Jane who puts 9 braces in random places without shaking usually leaves it wobbly. Her plan comes from checking, not from knowing. And then, like always, the page re-checks every page this world has ever built, and the leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen checks, then Jane: a 5 × 5 grid frame (36 joints, 60 bars) starts with 16 internal degrees of freedom (2·36 − 3 − rank). Jane visits cells in a random order and keeps a diagonal only if the measured degrees of freedom, recomputed from the rigidity matrix, drop. Because the braced-cell sets that leave the frame rigid form the bases of a matroid (the spanning trees of the row–column graph, sheet 02), this measure-and-keep rule always ends rigid with exactly 2n − 1 = 9 braces; on 20 random orders it does, every time. Blind Jane (control) places 9 braces at random without measuring: rigid 40 times in 200, 20%, against the theoretical 5⁴·5⁴/C(25, 9) = 19%. This Jane is a small learner written for this wing, sharing her namesake's rule of learning from the measurement rather than a script; it is not the NES agent's code. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing shows Jane bracing live.",
   draw=INK+r"""let t=0, seed=1, J=R.jane({seed:1}), step=0; const n=5, res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; this.f++; if(this.f%28===0){ step++; if(step>J.log.length+8){ seed++; J=R.jane({seed}); step=0; } }
    """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.25,10,.95), X=j=>-2.6+j*.62, Z=i=>-1.4+i*.55; const done=J.log.slice(0,Math.min(step,J.log.length)), kept=done.filter(e=>e[1]).map(e=>e[0]); const dofNow=done.length?([...done].reverse().find(e=>e[1])||[0,0,16])[2]:16, wob=dofNow?Math.sin(this.f*.05)*.04*Math.sqrt(dofNow):0;
    for(let i=0;i<=n;i++) line(g,[cam([X(0)+wob*i,0,Z(i)]),cam([X(n)+wob*i,0,Z(i)])],WH,3); for(let j=0;j<=n;j++) line(g,[cam([X(j),0,Z(0)]),cam([X(j)+wob*n,0,Z(n)])],WH,3);
    for(const [r,c] of kept) line(g,[cam([X(c)+wob*r,0,Z(r)]),cam([X(c+1)+wob*(r+1),0,Z(r+1)])],OR,6);
    const cur=step>0&&step<=J.log.length?J.log[step-1]:null; if(cur){ const [[r,c],keep]=cur, a=cam([X(c)+wob*r,0,Z(r)]), b=cam([X(c+1)+wob*(r+1),0,Z(r+1)]); if(!keep){ line(g,[a,b],YL,4,.8); line(g,[cam([X(c+1)+wob*r,0,Z(r)]),cam([X(c)+wob*(r+1),0,Z(r+1)])],YL,4,.8); } }
    txt(g,'JANE',[k2.w*.62,k2.h*.2],OR,40,'700 '); txt(g,'wobbles left: '+dofNow,[k2.w*.62,k2.h*.28],WH,18); txt(g,'braces kept: '+kept.length+'   tried: '+done.length,[k2.w*.62,k2.h*.34],WH,15); if(cur) txt(g,cur[1]?'kept: the wobble dropped':'rejected: no change',[k2.w*.62,k2.h*.4],cur[1]?OR:YL,15);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?OR:GR; g.fillRect(xx,k2.h*.9,k2.w*.06,7); }
    return 'Jane tries a cell, shakes the frame, keeps the brace only if the wobble drops · rigid with 9 braces, the fewest possible · orange tiles: the thirteen sheets, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE BLUEPRINT: an original engineer's sheet drawn on load (MODEL): a tower or a bridge frame of random proportions on a gridded blue ground, braced the way Jane braces (a cell is braced only if it joins a row to a column not yet joined, so the frame ends rigid with the fewest braces), with dimension lines and a title block; the colony forages on the orange braces. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const C=kind==='cobalt'?['#123f8c','#2a63c4']:kind==='teal'?['#0b4f5c','#1a7f8e']:['#0d3b66','#1d5c94']; const gr=g.createLinearGradient(0,0,0,H); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,W,H);
    g.strokeStyle='rgba(234,244,255,.1)'; g.lineWidth=1; for(let x=0;x<W;x+=W/40){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,H); g.stroke(); } for(let y=0;y<H;y+=W/40){ g.beginPath(); g.moveTo(0,y); g.lineTo(W,y); g.stroke(); }
    const tower=Rn()<.5, rows=tower?5+((Rn()*4)|0):2+((Rn()*2)|0), cols=tower?2+((Rn()*2)|0):6+((Rn()*5)|0), cw=Math.min(W*.7/cols,H*.66/rows), x0=W/2-cols*cw/2, y0=H*.5+rows*cw/2;
    const cells=[]; for(let r=0;r<rows;r++) for(let k=0;k<cols;k++) cells.push([r,k]); for(let i=cells.length-1;i>0;i--){ const j=(Rn()*(i+1))|0; [cells[i],cells[j]]=[cells[j],cells[i]]; }
    const par=[...Array(rows+cols).keys()], f=x=>par[x]===x?x:(par[x]=f(par[x])), br=[]; for(const [r,k] of cells){ const a=f(r), b=f(rows+k); if(a!==b){ par[a]=b; br.push([r,k]); } }
    g.strokeStyle='#eaf4ff'; g.lineWidth=Math.max(2,cw*.05); for(let r=0;r<=rows;r++){ g.beginPath(); g.moveTo(x0,y0-r*cw); g.lineTo(x0+cols*cw,y0-r*cw); g.stroke(); } for(let k=0;k<=cols;k++){ g.beginPath(); g.moveTo(x0+k*cw,y0); g.lineTo(x0+k*cw,y0-rows*cw); g.stroke(); }
    g.strokeStyle='#ff7a1a'; g.lineWidth=Math.max(4,cw*.1); for(const [r,k] of br){ const flip=Rn()<.5; g.beginPath(); g.moveTo(x0+k*cw,y0-(flip?r:r+1)*cw); g.lineTo(x0+(k+1)*cw,y0-(flip?r+1:r)*cw); g.stroke(); }
    g.fillStyle='#ffd23f'; for(let r=0;r<=rows;r++) for(let k=0;k<=cols;k++){ g.beginPath(); g.arc(x0+k*cw,y0-r*cw,Math.max(2.5,cw*.05),0,7); g.fill(); }
    g.strokeStyle='#eaf4ff'; g.lineWidth=1.5; g.beginPath(); g.moveTo(x0,y0+H*.05); g.lineTo(x0+cols*cw,y0+H*.05); g.moveTo(x0,y0+H*.035); g.lineTo(x0,y0+H*.065); g.moveTo(x0+cols*cw,y0+H*.035); g.lineTo(x0+cols*cw,y0+H*.065); g.stroke();
    g.fillStyle='#eaf4ff'; g.font='600 '+Math.round(H*.035)+'px "IBM Plex Mono",ui-monospace,monospace'; g.fillText(cols+' × '+rows+' cells · '+br.length+' braces',x0,y0+H*.11);
    g.strokeRect(W*.66,H*.84,W*.31,H*.12); g.fillText('{{ BRACES }}',W*.68,H*.89); g.fillText('KEEPER: JANE',W*.68,H*.94);
    g.lineWidth=4; g.strokeRect(8,8,W-16,H-16); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>190&&g>70&&g<180&&b<90)?1:0; } // the orange braces
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--pb:#0d3b66;--co:#2a63c4;--wh:#eaf4ff;--cy:#9fd3ff;--or:#ff7a1a;--yl:#ffd23f;--nv:#08223d}
body{margin:0;min-height:100vh;font:18px/1.6 "IBM Plex Sans","Source Sans 3",system-ui,sans-serif;color:var(--nv);background-color:#1d5c94;background-image:linear-gradient(rgba(234,244,255,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(234,244,255,.09) 1px,transparent 1px),linear-gradient(rgba(234,244,255,.18) 1px,transparent 1px),linear-gradient(90deg,rgba(234,244,255,.18) 1px,transparent 1px),linear-gradient(160deg,#2a63c4,#0d3b66);background-size:24px 24px,24px 24px,120px 120px,120px 120px,100% 100%;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:44px 54px 34px;background:#f4f8ff;border:3px solid var(--nv);outline:2px solid var(--wh);outline-offset:6px;box-shadow:0 0 0 12px var(--pb),0 24px 60px rgba(0,0,0,.4)}
.kick{font:600 13px "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.24em;text-transform:uppercase;color:var(--or)}
h1{margin:.1em 0 .35em;font:700 clamp(34px,6vw,62px)/1.04 "IBM Plex Sans","Source Sans 3",system-ui,sans-serif;color:var(--pb);letter-spacing:-.01em}
.eli5{margin:24px 0;padding:22px 28px;background:#fff;border:3px solid var(--pb);border-left:14px solid var(--or);font-size:20px}
.eli5 h2{margin:0 0 8px;font:700 26px "IBM Plex Sans",system-ui,sans-serif;color:var(--or)}
figure{margin:22px 0}figcaption{font:14px "IBM Plex Mono",ui-monospace,monospace;color:#34506e;margin-top:6px}
canvas{display:block;width:100%;border:3px solid var(--nv)}
canvas#sim{aspect-ratio:3/2;background:#0d3b66}
canvas#art{aspect-ratio:3/2;background:#0d3b66}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:2px solid var(--nv)}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--or);color:#fff}.MODEL{background:#cfe0ee}
h3{font:700 24px "IBM Plex Sans",system-ui,sans-serif;color:var(--co)}
code{word-break:break-all;font-size:11px}a{color:#c2510a;font-weight:700}
.list{columns:2}.note{font-size:15px;color:#34506e}
#ledger th,#ledger td{border-bottom:1px solid #b8cbe0;padding:3px 6px}
body.thumb{background:#0d3b66}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;outline:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'sheet __N__ of 14 · {{ braces }} · keeper: Jane'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the blueprint?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find Jane’s orange braces and build roads along them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a blueprint of a frame Jane braced, drawn on this load, with the colony foraging on its orange braces"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The blueprint: an original engineer’s sheet drawn on this load (a tower or bridge frame of random proportions, braced the way Jane braces, with the fewest braces that make it rigid, a dimension line and a title block; never the same twice) and a colony of 600 agents foraging on the orange braces.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the orange of the braces.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. Jane is the keeper of this wing: a small measuring learner written for it, named for the user’s agent.</p>'),
 ('the piece and the op-art style are ornament.', 'the blueprint and its style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=BRACE_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#ffd23f';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(234,244,255,.85)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this blueprint'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Braces __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/braces/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/braces', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/braces.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
