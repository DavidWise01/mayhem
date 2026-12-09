exec(open('/home/claude/mayhem/cellwar_pages.py',encoding='utf-8').read())
INK = INK.replace("agar:['#c98a1a','#ffe39a'],felt:['#0c4a30','#2f9a5a']};","agar:['#c98a1a','#ffe39a'],felt:['#0c4a30','#2f9a5a'],flask:['#0f3a6a','#3a9ae0'],litmus:['#d86aa8','#ffd6ec']};")
INK = INK.replace("} else if(mode==='agar'){", "} else if(mode==='flask'){ g.globalAlpha=.2; g.strokeStyle='#cfeaff'; g.lineWidth=2; for(let i=0;i<12;i++){ const x=(i*211)%k2.w, y=(i*137)%k2.h; g.beginPath(); g.moveTo(x-14,y-30); g.lineTo(x-14,y); g.lineTo(x-34,y+40); g.lineTo(x+34,y+40); g.lineTo(x+14,y); g.lineTo(x+14,y-30); g.stroke(); } for(let i=0;i<80;i++){ g.beginPath(); g.arc((i*97.3)%k2.w,(i*53.1)%k2.h,2+(i%4),0,7); g.stroke(); } } else if(mode==='litmus'){ g.globalAlpha=.25; for(let i=0;i<16;i++){ g.fillStyle=['#7a3ab8','#e83a6a','#3a6ae8'][i%3]; g.fillRect((i*173)%k2.w,0,18,k2.h); } } else if(mode==='agar'){")
S = []
SLOTS = list(range(1,14))
TOK = ['(1)','[2]','(3|','|4)','(5|','|6)','(7)','[8]','(9)','[1|0]','⇌','ΔH','Eₐ']
CPK = {'H':'#f4f4f4','He':'#7ae8ff','Li':'#b87aff','Be':'#3ac87a','B':'#ffb08a','C':'#404048','N':'#3a6ae8','O':'#e8302a','F':'#7ae83a','Ne':'#ff6a2a','Cl':'#3ad84a'}
def T(m): return ('#3a0a2a','#5a1a8a') if m=='litmus' else ('#eaf6ff','#ffe08a')
BALL = STK + r"""const BALL=(g,p,r,c)=>{ const gr=g.createRadialGradient(p[0]-r*.35,p[1]-r*.4,r*.1,p[0],p[1],r); gr.addColorStop(0,'#ffffff'); gr.addColorStop(.35,c); gr.addColorStop(1,'#101018'); g.fillStyle=gr; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const MOL=(g,cam,at,bo,sc=1)=>{ for(const [i,j,n] of bo){ const a=cam(at[i][1]), b=cam(at[j][1]); for(let k=0;k<(n||1);k++){ const o=(k-((n||1)-1)/2)*5; line(g,[[a[0]+o,a[1]+o],[b[0]+o,b[1]+o]],'#d8d8e0',4); } } const P=at.map(([e,q],i)=>[cam(q),e]); P.sort((x,y)=>y[0][2]-x[0][2]); for(const [p,e] of P) BALL(g,p,(e==='H'?10:15)*sc,CPKJ[e]); };
  const CPKJ="""+str(CPK).replace("'",'"')+r""";
  """
def D(mode, body, yaw='t*.3', pitch='.5'):
    a,b=T(mode)
    return (r"""let t=0; """+body[0]+r"""
  return k2=>{ t+=.004; this.f++; """+HEAD(mode)+BALL+r""" const cam=Vz(k2,"""+yaw+","+pitch+r""",10,__Z__); const A='"""+a+"', B='"+b+"';"+body[1]+" };")
def TL(a,b): return r"""txt(g,'"""+a+r"""',[k2.w*.07,k2.h*.12],A,20); mono(g,'"""+b+r"""',[k2.w*.07,k2.h*.19],B,14);"""

sp(n='01', slot=1, when=1766, who='(1) hydrogen', mode='flask', slug='hydrogen-shares-and-burns', name='Hydrogen: Share to Look Like Helium, Then Burn', check='R.checkHydrogen()', zoom=1.35,
   blurb="(1) · one electron short of helium's [2], so two hydrogens share a pair and both look full. 2H₂ + O₂ → 2H₂O breaks 2 H–H and 1 O=O and makes 4 O–H: −482 kJ by bond energies (measured −483.6 for steam).",
   eli5="Hydrogen has just one electron, but it's happiest with two, like helium. So two hydrogen atoms hold hands and share their electrons, and both feel full. That's H₂. When hydrogen meets oxygen and a spark, the atoms swap partners to make water, and the new handholds are stronger than the old ones. The extra energy bursts out as fire! The page counts the handholds broken and made and gets 482 units of energy out, almost exactly what's measured.",
   grown="Average bond enthalpies (kJ/mol): H–H 436, O=O 498, O–H 463. ΔH ≈ Σ(broken) − Σ(made) = (2·436 + 498) − 4·463 = −482; measured ΔH for 2H₂(g) + O₂(g) → 2H₂O(g) is −483.6. Cavendish isolated hydrogen in 1766. Leaving the O=O bond out gives −980 and is caught. The drawing turns two H₂ and an O₂ into two water molecules, with the energy staircase beside it.",
   draw=D('flask',["",r"""
    const ph=(this.f%480)/480, s=ph<.5?0:1, sp=1-Math.min(1,Math.abs(ph-.5)*6);
    if(!s){ MOL(g,cam,[['H',[-1.6,0,.3]],['H',[-1.2,0,.3]]],[[0,1]]); MOL(g,cam,[['H',[-1.6,.8,-.3]],['H',[-1.2,.8,-.3]]],[[0,1]]); MOL(g,cam,[['O',[-.3,.4,0]],['O',[.2,.4,0]]],[[0,1,2]]); }
    else { MOL(g,cam,[['O',[-.9,0,.2]],['H',[-1.3,.3,.2]],['H',[-.5,.3,.2]]],[[0,1],[0,2]]); MOL(g,cam,[['O',[.0,.8,-.2]],['H',[-.4,1.1,-.2]],['H',[.4,1.1,-.2]]],[[0,1],[0,2]]); }
    if(sp>0){ g.globalAlpha=sp; dot(g,cam([-.6,.4,0]),60*sp,'#ffd06a'); g.globalAlpha=1; }
    slab(g,cam,1.3,1.6,-.2,.2,0,1.37,'#ff6a5a',.9); slab(g,cam,1.8,2.1,-.2,.2,0,1.85,'#5ab0ff',.9); mono(g,'break 1370',cam([1.2,0,1.55]),A,12); mono(g,'make 1852',cam([1.8,0,2.0]),A,12);
    """+TL('2H₂ + O₂ → 2H₂O · ΔH = −482 kJ','break 2 H–H + O=O (1370) · make 4 O–H (1852) · measured −483.6 for steam')+r"""
    return 'two hydrogen molecules and an oxygen molecule flash into two waters; bars compare the bond energy broken and made'; """]))

sp(n='02', slot=2, when=1927, who='[2] helium', mode='flask', slug='helium-fortress', name='Helium [2]: The Fortress With No Gap', check='R.checkHelium()', zoom=1.4,
   blurb="[2] · two electrons fill the first shell. Each partly hides the nucleus from the other; the variational guess Z_eff = 27/16 gives a ground state of −77.5 eV and an ionisation energy of 23.1 eV (measured 24.6, the highest of any element).",
   eli5="Helium has two electrons and they fill its very first shell completely, like a castle with all its walls built. Nothing can get in, and its electrons are very hard to pull out: helium holds them tighter than any other element. That's why helium never fights or joins anything. The two electrons even shield each other a little from the middle, which the page works out to find how hard it is to steal one: 23 units, close to the real 24.6.",
   grown="Variational helium with a product of hydrogenic 1s orbitals: E(Z') = (Z'² − 2ZZ' + 5Z'/8)·E_h, minimised at Z' = Z − 5/16 = 27/16, E = −(27/16)² E_h = −2.848 E_h = −77.5 eV (exact −79.0). He⁺ has −54.4 eV, so IE ≈ 23.1 eV (measured 24.587). With no screening (Z' = 2) the estimate is 54.4 eV and is caught. The drawing circles two electrons in a closed shell round a fortress nucleus.",
   draw=D('flask',["",r"""
    const ring=[]; for(let a=0;a<6.3;a+=.1) ring.push(cam([1.1*Math.cos(a),1.1*Math.sin(a),0])); line(g,ring,'#7ae8ff',3,.7); const ring2=[]; for(let a=0;a<6.3;a+=.1) ring2.push(cam([1.1*Math.cos(a),0,1.1*Math.sin(a)])); line(g,ring2,'#7ae8ff',3,.4);
    BALL(g,cam([0,0,0]),26,'#ff9a5a'); BALL(g,cam([1.1*Math.cos(t*5),1.1*Math.sin(t*5),0]),9,'#7ae8ff'); BALL(g,cam([-1.1*Math.cos(t*5.3),0,-1.1*Math.sin(t*5.3)]),9,'#7ae8ff');
    for(let i=0;i<8;i++){ const a=i*.785; slab(g,cam,1.6*Math.cos(a)-.1,1.6*Math.cos(a)+.1,1.6*Math.sin(a)-.1,1.6*Math.sin(a)+.1,-.3,.3,'#5a7a9a',.9); }
    """+TL('He [2] · ionisation 23.1 eV (measured 24.6)','Z_eff = 27/16: each electron hides the nucleus from the other · highest of all elements')+r"""
    return 'two electrons circling a helium nucleus inside a ring of battlements: the first shell, closed'; """]))

sp(n='03', slot=3, when=1817, who='(3| lithium', mode='flask', slug='lithium-gives-away', name='Lithium: Give the One Away', check='R.checkLithium()', zoom=1.35,
   blurb="(3| · one electron past [2], lithium would rather lose it than fight for five more. 2Li + 2H₂O → 2LiOH + H₂: one gram of lithium frees 0.0720 mol of hydrogen, 1.615 litres at 0 °C and 1 atm.",
   eli5="Lithium has 3 electrons: 2 in a full inner shell and 1 lonely one outside. Rather than collect 5 more, it just gives the lonely one away! Drop lithium in water and it hands electrons to the water, which lets hydrogen gas bubble out while the lithium fizzes around. One gram of lithium, about a paperclip's weight, makes a litre and a half of hydrogen. The page counts the bubbles.",
   grown="Stoichiometry: 2 mol Li → 1 mol H₂. 1 g / 6.941 g/mol = 0.1441 mol Li → 0.0720 mol H₂ → × 22.414 L/mol = 1.615 L at STP. Lithium was discovered in 1817 (Arfwedson). Taking one H₂ per Li doubles it to 3.229 L and is caught. The drawing floats a lithium lump on a water slab, its outer electron leaving, with hydrogen bubbles rising and a litre counter.",
   draw=D('flask',["const r=R.lcg(3); let bub=[];",r"""
    if(r()<.4) bub.push({x:(r()-.5)*.6,y:(r()-.5)*.6,z:0,v:.01+r()*.015}); bub=bub.filter(b=>(b.z+=b.v)<2);
    slab(g,cam,-2,2,-1.2,1.2,-.6,0,'rgba(90,170,255,.55)',.6); const lx=.2*Math.sin(t*3); BALL(g,cam([lx,0,.15]),24,'#b87aff'); const e=(this.f%120)/120; BALL(g,cam([lx+e*1.2,0,.15+e*.8]),7,'#ffe08a');
    for(const b of bub){ g.strokeStyle='#eaf6ff'; g.lineWidth=2; const p=cam([lx+b.x,b.y,b.z]); g.beginPath(); g.arc(p[0],p[1],5,0,7); g.stroke(); }
    const L=((this.f%1200)/1200*1.615).toFixed(3);
    """+TL("1 g lithium → '+L+' L of hydrogen (of 1.615)",'2Li + 2H₂O → 2LiOH + H₂ · its one outer electron (gold) leaves')+r"""
    return 'a lump of lithium skating on water, giving away its outer electron, with hydrogen bubbles rising and a litre counter'; """]))

sp(n='04', slot=4, when=1957, who='|4) beryllium', mode='flask', slug='beryllium-shapes', name='Beryllium: Shapes From the War Between Pairs', check='R.checkBeryllium()', zoom=1.35,
   blurb="|4) · two outer electrons, two bonds. Electron pairs push apart like charges on a ball; letting 2, 3 and 4 settle gives 180°, 120° and 109.47°: BeCl₂ straight, BF₃ flat, CH₄ a tetrahedron (VSEPR).",
   eli5="Electrons in pairs don't like each other: they push apart as far as they can. Beryllium makes 2 bonds, and two things pushing apart end up on opposite sides, in a straight line. Three bonds spread out flat like a peace sign, and four make a little pyramid with 4 corners, like a camping stool. The page lets the pairs fight on a ball until they stop and measures the angles: 180, 120 and 109.5 degrees. A molecule's shape is the treaty they agree on.",
   grown="Valence-shell electron-pair repulsion (Gillespie & Nyholm, 1957). Thomson-problem relaxation of n unit vectors under 1/r² repulsion: n = 2 → 180.00°, 3 → 120.00°, 4 → 109.47° (arccos(−1/3)). Squeezing to 2, 4, 6 domains gives 90° at 6 and is caught. The drawing turns BeCl₂, BF₃ and CH₄ in 3D.",
   draw=D('flask',["",r"""
    const td=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]].map(v=>v.map(c=>c*.5));
    MOL(g,cam,[['Be',[-1.8,0,0]],['Cl',[-2.5,0,0]],['Cl',[-1.1,0,0]]],[[0,1],[0,2]],.9);
    MOL(g,cam,[['B',[0,0,0]],...[0,1,2].map(k=>['F',[.7*Math.cos(k*2.094),.7*Math.sin(k*2.094),0]])],[[0,1],[0,2],[0,3]],.9);
    MOL(g,cam,[['C',[1.9,0,0]],...td.map(v=>['H',[1.9+v[0]*1.3,v[1]*1.3,v[2]*1.3]])],[[0,1],[0,2],[0,3],[0,4]],.9);
    mono(g,'180°',cam([-1.8,0,-.7]),A,15); mono(g,'120°',cam([0,0,-.7]),A,15); mono(g,'109.47°',cam([1.9,0,-.9]),A,15);
    """+TL('2, 3, 4 pairs → 180°, 120°, 109.47°','BeCl₂ line · BF₃ triangle · CH₄ tetrahedron · pairs pushing apart set the shape')+r"""
    return 'BeCl₂, BF₃ and CH₄ turning in 3D: a line, a flat triangle and a tetrahedron'; """], yaw='-.35+Math.sin(t*.5)*.3', pitch='.4'))

sp(n='05', slot=5, when=1932, who='(5| boron', mode='flask', slug='boron-neutron-shield', name='Boron: The Neutron Eater', check='R.checkBoron()', zoom=1.35,
   blurb="(5| · 19.9% boron-10 and 80.1% boron-11 average to 10.811. Boron-10 swallows slow neutrons (about 3,840 barns) and splits into helium and lithium: boron rods stop reactors and boron shields stop neutrons.",
   eli5="Boron comes in two kinds: a lighter kind (boron-10) and a heavier kind (boron-11). Mixed together like they are in nature, they average out to 10.81. The light kind is a superhero shield: it catches neutrons, the invisible particles that keep a nuclear reactor running, and breaks into a tiny helium and a tiny lithium. So boron rods are pushed into reactors to slow them down safely. The page fires neutrons at a boron wall and averages the two kinds.",
   grown="Atomic weight 0.199·10.0129 + 0.801·11.0093 = 10.811. ¹⁰B(n,α)⁷Li: thermal capture cross-section ≈ 3,840 b; Q = 2.79 MeV. Chadwick found the neutron in 1932. Taking the isotopes 50:50 gives 10.511 and is caught. The drawing fires neutrons at a boron wall, where most stop and flash into an alpha and a lithium.",
   draw=D('flask',["const r=R.lcg(5); let nn=[];",r"""
    if(r()<.3) nn.push({x:-2.2,y:(r()-.5)*1.6,z:(r()-.5)*1.2,hit:0}); nn=nn.filter(n=>{ if(n.hit) return ++n.hit<20; n.x+=.04; if(n.x>.4){ if(r()<.8){ n.hit=1; } } return n.x<2.2; });
    slab(g,cam,.4,.7,-1,1,-.8,.8,'#ffb08a',.75);
    for(const n of nn){ if(n.hit){ BALL(g,cam([.5+n.hit*.03,n.y+n.hit*.02,n.z]),6,'#ffe08a'); BALL(g,cam([.5-n.hit*.02,n.y-n.hit*.03,n.z]),8,'#b87aff'); } else BALL(g,cam([n.x,n.y,n.z]),6,'#9aa0b0'); }
    """+TL('B = 19.9% ¹⁰B + 80.1% ¹¹B = 10.811','grey: neutrons · at the wall ¹⁰B + n → ⁴He (gold) + ⁷Li (violet) · ~3,840 barns')+r"""
    return 'neutrons (grey) flying at a boron wall, most caught and split into helium and lithium'; """]))

sp(n='06', slot=6, when=1875, who='|6) carbon', mode='flask', slug='carbon-skeletons', name='Carbon: 18 Ways to Build Eight', check='R.checkCarbon()', zoom=1.3,
   blurb="|6) · four outer electrons, four bonds, the builder. Counting every different skeleton of n carbons (trees, no carbon with more than 4 bonds): 1, 1, 1, 2, 3, 5, 9, 18 for n = 1 to 8: 18 octanes (Cayley, 1875).",
   eli5="Carbon is the great builder: it can hold hands with 4 others. So carbons can join in chains, and the chains can branch like little trees. With 4 carbons there are 2 different trees, with 5 there are 3, and with 8 carbons there are 18 different shapes, all called octane! Petrol has some of them. The page builds every tree with a computer, making sure no carbon holds more than 4 hands, counts them, and spins one of the octanes in 3D.",
   grown="Alkane C_nH_{2n+2} constitutional isomers = unlabelled trees on n vertices with maximum degree 4 (Cayley 1875): 1, 1, 1, 2, 3, 5, 9, 18 (OEIS A000602). Computed by growing trees leaf by leaf and deduplicating by an AHU canonical form taken at the tree's centre. Allowing degree 5 gives 6, 10, 21 at n = 6, 7, 8 and is caught. The drawing raises count bars for n = 1 to 8 and spins 2,2,4-trimethylpentane (iso-octane).",
   draw=D('flask',["const CT=[1,1,1,2,3,5,9,18];",r"""
    for(let n=1;n<=8;n++){ const x=-2.3+(n-1)*.36; slab(g,cam,x-.13,x+.13,1.0,1.26,0,CT[n-1]*.09,n===8?'#ffd06a':'#5ab0ff',.95); mono(g,String(CT[n-1]),cam([x-.1,1.1,CT[n-1]*.09+.12]),A,13); }
    const C=[[-.9,0,0],[-.3,0,.4],[.3,0,0],[.9,0,.4],[1.5,0,0],[-.3,.6,.7],[-.3,-.6,.7],[.9,.6,.8]]; const at=C.map(q=>['C',q]); MOL(g,cam,at,[[0,1],[1,2],[2,3],[3,4],[1,5],[1,6],[3,7]],.9);
    """+TL('alkane skeletons: 1, 1, 1, 2, 3, 5, 9, 18','no carbon holds more than 4 · gold: the 18 octanes · spinning: 2,2,4-trimethylpentane')+r"""
    return 'bars counting carbon skeletons for 1 to 8 carbons, and one of the 18 octanes turning in 3D'; """]))

sp(n='07', slot=7, when=1909, who='(7) nitrogen', mode='flask', slug='nitrogen-triple-bond', name='Nitrogen: The Triple Bond Behind Every Blast', check='R.checkNitrogen()', zoom=1.35,
   blurb="(7) · three short of the octet, two nitrogens share three pairs: N≡N, 945 kJ/mol. Explosives are crammed with nitrogen that wants to fall back into N₂. Ammonia, N₂ + 3H₂ → 2NH₃: −93 kJ by bond energies (measured −92).",
   eli5="Nitrogen needs 3 more electrons, so two nitrogens share 3 pairs at once: a triple handhold, one of the strongest grips in all of chemistry. That's what the air is mostly made of. Explosives are full of nitrogen atoms held loosely in other molecules; when they get the chance, they snap back into those super-strong N₂ pairs, and all the spare energy blasts out at once. The gentle version is making ammonia for fertiliser, which the page works out from the handholds.",
   grown="N≡N 945 kJ/mol; N–H 391; ΔH(N₂ + 3H₂ → 2NH₃) ≈ 945 + 3·436 − 6·391 = −93 (measured −92.2; Haber, 1909). Taking a double bond (418) gives −620 and is caught. The drawing spins N≡N beside an ammonia pyramid and bursts a cluster of nitrogens into N₂ pairs.",
   draw=D('flask',["",r"""
    MOL(g,cam,[['N',[-1.6,0,0]],['N',[-.9,0,0]]],[[0,1,3]]); MOL(g,cam,[['N',[.8,0,.3]],['H',[.3,.4,-.2]],['H',[1.3,.4,-.2]],['H',[.8,-.6,-.2]]],[[0,1],[0,2],[0,3]]);
    const b=(this.f%300)/300; for(let i=0;i<6;i++){ const a=i*1.047, d=.2+b*1.2; MOL(g,cam,[['N',[1.9+d*Math.cos(a)-.15,d*Math.sin(a),-.9+d*.3]],['N',[1.9+d*Math.cos(a)+.15,d*Math.sin(a),-.9+d*.3]]],[[0,1,3]],.6); }
    """+TL('N≡N 945 kJ/mol · N₂ + 3H₂ → 2NH₃: −93 kJ','left: the triple bond · middle: ammonia · right: a blast, nitrogens snapping back into N₂')+r"""
    return 'a nitrogen molecule with its triple bond, an ammonia pyramid, and a burst of N₂ pairs flying out of an explosion'; """]))

sp(n='08', slot=8, when=1916, who='[8] oxygen, the octet', mode='litmus', slug='oxygen-octet', name='Oxygen [8]: The Octet, Counted', check='R.checkOxygen()', zoom=1.35,
   blurb="[8] · two short of the octet, oxygen pulls two electrons in. Counting each shared pair as two electrons for each atom and lone pairs as two, the centre of H₂O, NH₃, CH₄, CO₂, HF and O₂ lands on 8 every time (Lewis, 1916).",
   eli5="Most atoms are happiest with 8 electrons in their outer shell: that's called the octet, and it's the [8] in your code. Oxygen has 6, so it grabs 2 more by sharing with two hydrogens: that's water! Count the electrons around the oxygen in water: 2 shared pairs (that's 4) plus 2 pairs of its own (that's 4 more) equals 8. The page counts the electrons around the middle atom of six molecules, and every one comes out to 8. The octet wins every war.",
   grown="Lewis (1916) octet counting: central-atom electrons = 2·(shared pairs) + 2·(lone pairs): H₂O 2+2 → 8, NH₃ 3+1, CH₄ 4+0, CO₂ 2 double bonds + 0, HF 1+3, O₂ (double bond) 2+2. Counting each shared pair as one electron gives 6, 5, 4, 4, 7, 6 and is caught. Note: oxygen is Z = 8 but not closed; [8] read as the octet, not a closure. The drawing spins water with its 8 electrons as dots around the oxygen.",
   draw=D('litmus',["",r"""
    MOL(g,cam,[['O',[0,0,0]],['H',[-.75,0,-.55]],['H',[.75,0,-.55]]],[[0,1],[0,2]],1.3);
    for(let i=0;i<4;i++){ const a=t*2+i*1.571; for(const o of [-.08,.08]) BALL(g,cam([.62*Math.cos(a)+o,.62*Math.sin(a),.25]),5,i<2?'#5a1a8a':'#ffd06a'); }
    const L=['H₂O 8','NH₃ 8','CH₄ 8','CO₂ 8','HF 8','O₂ 8']; L.forEach((s,i)=>{ slab(g,cam,-2.3+i*.8,-2.0+i*.8,1.2,1.5,0,.8,'#7a3ab8',.85); mono(g,s,cam([-2.4+i*.8,1.3,1.0]),A,13); });
    """+TL('the octet: 8 around every centre','water: 2 shared pairs (gold) + 2 lone pairs (violet) = 8 · oxygen is Z = 8, but the [8] is the octet')+r"""
    return 'a water molecule with its four electron pairs circling the oxygen, and six molecules each scoring 8'; """]))

sp(n='09', slot=9, when=1886, who='(9) fluorine', mode='litmus', slug='fluorine-takes', name='Fluorine: Cheap to Start, Violent to Finish', check='R.checkFluorine()', zoom=1.35,
   blurb="(9) · one electron short of [1|0], fluorine takes from almost anything. Its F–F bond is oddly weak (159 kJ/mol, below chlorine's 242) and H–F very strong (570), so H₂ + F₂ → 2HF releases 545 kJ by bond energies (measured 546.6).",
   eli5="Fluorine is the fiercest atom of all. It's only one electron away from being like neon, so it snatches one from almost anything it touches. Two fluorine atoms hold each other only weakly, so they're easy to pull apart, but when fluorine grabs hydrogen it grips super tight. Weak to break, strong to make: that difference comes out as a big bang of energy. The page does the sums and gets 545 units, almost exactly the real 546.6.",
   grown="ΔH(H₂ + F₂ → 2HF) ≈ 436 + 159 − 2·570 = −545 kJ (measured −546.6). The F–F bond is anomalously weak because of lone-pair repulsion at its short bond length; Cl–Cl is 242. Fluorine was isolated by Moissan in 1886. Using chlorine's 242 gives −462 and is caught. The drawing collides H₂ and F₂, flashes, and sends two HF apart.",
   draw=D('litmus',["",r"""
    const ph=(this.f%300)/300, d=ph<.5?1.4*(1-ph*2):0, s=ph>=.5?(ph-.5)*3:0;
    if(ph<.5){ MOL(g,cam,[['H',[-.5-d,0,0]],['H',[-.5-d,.4,0]]],[[0,1]],1.1); MOL(g,cam,[['F',[.5+d,0,0]],['F',[.5+d,.45,0]]],[[0,1]],1.1); }
    else { g.globalAlpha=Math.max(0,1-s); dot(g,cam([0,.2,0]),90*s+10,'#ffe08a'); g.globalAlpha=1; MOL(g,cam,[['H',[-.2-s,0,s*.4]],['F',[.3-s,0,s*.4]]],[[0,1]],1.1); MOL(g,cam,[['H',[-.2+s,.45,-s*.4]],['F',[.3+s,.45,-s*.4]]],[[0,1]],1.1); }
    """+TL('H₂ + F₂ → 2HF · −545 kJ (measured −546.6)','break H–H 436 + F–F 159 (weak) · make 2 × H–F 570 (strong)')+r"""
    return 'a hydrogen molecule and a fluorine molecule collide, flash, and fly apart as two hydrogen fluorides'; """]))

sp(n='10', slot=10, when=1898, who='[1|0] neon, the closure', mode='litmus', slug='ten-at-war', name='Neon [1|0]: How Far Each of the Ten Must Go', check='R.checkNeon()', zoom=1.35,
   blurb="[1|0] · shells close at 2 and 10, so each of the ten is at war for the distance to its nearest closure: H to Ne need 1, 0, 1, 2, 3, 4, 3, 2, 1, 0 electrons gained or lost, exactly their usual valences. Reading [8] as a closure would make oxygen inert.",
   eli5="This is your code, (1)[2](3|4)(5|6)(7)[8](9)[1|0], drawn as ten towers. Helium [2] and neon [1|0] are full and need nothing: they sit out every war. Everyone else is trying to get to the nearest full shell, either by grabbing electrons or giving them away. Hydrogen and fluorine need just 1, carbon in the middle needs 4 whichever way it goes. The tower height is how hard each one fights: its number of bonds!",
   grown="Distance to nearest closed shell (0, 2, 10) for Z = 1…10: 1, 0, 1, 2, 3, 4, 3, 2, 1, 0 = the common valence. The user's string brackets 2, 8 and 10: 2 and 10 are closures (He, Ne); 8 is the octet count, oxygen's own Z, but oxygen is two short of a closure, not one. Treating 8 as a closure gives 1, 0, 1, 2, 3, 2, 1, 0, 1, 2 and is caught. The drawing raises ten towers under the bracket string.",
   draw=D('litmus',["const TK=['(1)','[2]','(3|','|4)','(5|','|6)','(7)','[8]','(9)','[1|0]'], EL=['H','He','Li','Be','B','C','N','O','F','Ne'], ND=[1,0,1,2,3,4,3,2,1,0];",r"""
    for(let i=0;i<10;i++){ const x=-2.25+i*.5, h=.05+ND[i]*.35; slab(g,cam,x-.17,x+.17,-.17,.17,0,h,"""+str(list(CPK.values())).replace("'",'"')+r"""[["H","He","Li","Be","B","C","N","O","F","Ne"].indexOf(EL[i])]||'#888',.95); BALL(g,cam([x,0,h+.2]),ND[i]?8:14,ND[i]?'#ffffff':'#ffd06a'); mono(g,TK[i],cam([x-.15,-.5,0]),A,14); mono(g,EL[i]+' '+ND[i],cam([x-.15,.4,h+.45]),B,12); }
    """+TL('(1)[2](3|4)(5|6)(7)[8](9)[1|0]','tower = electrons to win or lose = bonds · gold: He and Ne, closed, out of the war')+r"""
    return 'ten towers for hydrogen to neon under the bracket string, each as tall as the electrons it must win or lose'; """]))

sp(n='11', slot=11, when=1789, who='⇌ balancing', mode='flask', slug='tnt-balanced', name='TNT Balanced: Atoms Are Never Made', check='R.checkBalance()', zoom=1.3,
   blurb="TNT, C₇H₅N₃O₆, has too little oxygen to burn itself fully. The smallest whole numbers that balance its decomposition: 2 C₇H₅N₃O₆ → 3 N₂ + 5 H₂O + 7 CO + 7 C: soot for the black smoke, and three triple-bonded N₂ for the blast.",
   eli5="In any reaction, even an explosion, atoms are never created or destroyed: they just swap partners. So the same atoms must appear on both sides. TNT is a famous explosive, and the page tries every small number until both sides match: 2 TNT make 3 nitrogen, 5 water, 7 carbon monoxide and 7 plain carbon. That leftover carbon is the black soot in the smoke! The page piles up the atoms on each side so you can see they're equal.",
   grown="Element balance for C, H, N, O over integer coefficients 1–7 by exhaustive search: (2; 3, 5, 7, 7). C: 14 = 7 + 7; H: 10 = 10; N: 6 = 6; O: 12 = 5 + 7. Lavoisier (1789) on the conservation of mass. With seven oxygens per TNT no balance exists in range and is caught. The drawing stacks each element's atoms as twin towers, before and after.",
   draw=D('flask',["",r"""
    const E=[['C',14],['H',10],['N',6],['O',12]]; const sw=Math.floor(this.f/240)%2;
    E.forEach(([e,n],i)=>{ for(let k=0;k<n;k++){ BALL(g,cam([-1.8+i*.35,-.3,.1+k*.17]),7,CPKJ[e]); BALL(g,cam([.8+i*.35,-.3,.1+k*.17]),7,CPKJ[e]); } mono(g,e+' '+n,cam([-1.9+i*.35,-.7,0]),A,12); mono(g,e+' '+n,cam([.7+i*.35,-.7,0]),A,12); });
    mono(g,'2 C₇H₅N₃O₆',cam([-1.9,.3,2.7]),A,15); mono(g,'3 N₂ + 5 H₂O + 7 CO + 7 C',cam([.4,.3,2.7]),A,15);
    """+TL('2 TNT → 3 N₂ + 5 H₂O + 7 CO + 7 C','every element’s tower is the same height before (left) and after (right)')+r"""
    return 'twin piles of carbon, hydrogen, nitrogen and oxygen atoms, before and after TNT decomposes: equal on both sides'; """]))

sp(n='12', slot=12, when=1840, who='ΔH Hess', mode='flask', slug='hess-two-roads', name='Hess: One Battle or Two, the Same Spoils', check='R.checkHess()', zoom=1.35,
   blurb="Carbon burnt straight to CO₂ gives −393.5 kJ/mol; burnt first to CO (−110.5) and the CO then to CO₂ (−283.0) gives −393.5. Energy is a state, not a route (Hess, 1840).",
   eli5="Imagine walking down a hill. You can take the steep path straight down, or stop at a bench halfway. Either way, you end at the same bottom, the same distance down. Burning carbon works the same: straight to carbon dioxide, or first to carbon monoxide then on to carbon dioxide, and the total energy released is exactly the same, 393.5 units. The page draws both staircases side by side.",
   grown="ΔH_f(CO) = −110.5, ΔH(CO + ½O₂ → CO₂) = −283.0, sum −393.5 = ΔH_f(CO₂). Germain Hess, 1840: enthalpy is a state function. Flipping a sign gives +172.5 and is caught. The drawing builds two 3D staircases, one step and two steps, to the same floor.",
   draw=D('flask',["",r"""
    const sc=1/150; slab(g,cam,-1.6,-.9,-.3,.3,0,393.5*sc,'#ff7a5a',.9); slab(g,cam,-.4,.3,-.3,.3,283*sc,393.5*sc,'#ffb05a',.9); slab(g,cam,.3,1.0,-.3,.3,0,283*sc,'#ffd06a',.9);
    mono(g,'C + O₂',cam([-1.6,0,393.5*sc+.2]),A,14); mono(g,'CO (−110.5)',cam([.2,0,283*sc+.2]),A,14); mono(g,'CO₂ (−393.5)',cam([-.1,0,-.3]),A,14);
    const b=(this.f%300)/300; BALL(g,cam([-1.25,0,393.5*sc*(1-b)]),10,'#ffffff'); BALL(g,cam([b<.5?-.05:.65,0,b<.5?393.5*sc-b*2*110.5*sc:283*sc*(2-b*2)]),10,'#ffffff');
    """+TL('one step −393.5 = two steps −110.5 − 283.0','energy is where you end, not how you get there (Hess, 1840)')+r"""
    return 'two staircases from carbon and oxygen down to carbon dioxide, one in a single step, one via carbon monoxide, landing at the same floor'; """]))

sp(n='13', slot=13, when=1889, who='Eₐ Arrhenius', mode='flask', slug='arrhenius-ten-degrees', name='Ten Degrees Doubles the Battle', check='R.checkArrhenius()', zoom=1.35,
   blurb="A reaction goes only when a collision carries at least the activation energy Eₐ, a fraction e^(−Eₐ/RT) of them. With Eₐ = 52.9 kJ/mol, 25 °C to 35 °C multiplies that fraction by 2.00: why fire spreads by heating its neighbours (Arrhenius, 1889).",
   eli5="Molecules bump into each other all the time, but most bumps are too gentle to make anything happen. Only the really hard crashes, the ones with enough energy to get over a hill, make a reaction. Warm things up a little, just 10 degrees, and the molecules move faster, so twice as many crashes make it over the hill! That's why warm food goes bad faster and why fire spreads: its heat speeds up the reactions next door. The page draws the energy hill and the fast molecules that clear it.",
   grown="k ∝ e^(−Eₐ/RT); k(308.15)/k(298.15) = exp[(Eₐ/R)(1/298.15 − 1/308.15)] = 2.00 at Eₐ = 52.9 kJ/mol. Reading kJ as J makes the factor 1.00 and is caught. The drawing plots Maxwell–Boltzmann energy tails at two temperatures with the activation barrier as a 3D wall.",
   draw=D('flask',["",r"""
    const curve=(T)=>{ const P=[]; for(let e=0;e<=4;e+=.04) P.push([e,2*Math.sqrt(e/Math.PI)*Math.pow(1/T,1.5)*Math.exp(-e/T)]); return P; };
    const c1=curve(.6), c2=curve(.62*1.08); line(g,c1.map(([e,f])=>cam([-2+e,0,f*2.2])),'#5ab0ff',4); line(g,c2.map(([e,f])=>cam([-2+e,.3,f*2.2])),'#ff7a5a',4);
    slab(g,cam,.4,.5,-.4,.7,0,1.2,'#ffd06a',.7); for(const [e,f] of c2) if(e>2.4) line(g,[cam([-2+e,.3,0]),cam([-2+e,.3,f*2.2])],'#ff7a5a',2,.6);
    const b=(this.f%200)/200; BALL(g,cam([-1.2+b*2.4,.15,b<.5?b*2.4:1.2]),9,'#ffffff');
    """+TL('+10 °C → ×2.00 rate (Eₐ = 52.9 kJ/mol)','blue: 25 °C · red: 35 °C · gold wall: the activation energy · only the tail gets over')+r"""
    return 'energy curves at two temperatures with a gold activation wall; the hotter curve sends twice as many molecules over'; """]))

sp(n='14', slot=None, when=None, who='all thirteen', mode='litmus', slug='molecules-assemble', name='Chemical Warfare: Valence Builds Molecules, and the Ledger', check='R.checkAll(U)', zoom=1.35,
   blurb="44 atoms (32 H, 6 O, 2 C, 2 N, 2 F) wander a 16 × 16 board for 1,500 turns, bonding on contact only while both still have a free valence: 76% end in finished molecules with every shell closed (H₂, H₂O, HF, …). Bonding blindly on every contact (control): 0%. Then a blind colony, and the ledger.",
   eli5="Here is the chemical war. Atoms wander around a board. When two bump, they grab hands, but only if both still have a free hand: hydrogen has 1, oxygen 2, nitrogen 3, carbon 4. Once every hand is holding another, the molecule is finished and stops fighting. Three out of four atoms end up in finished molecules like water and hydrogen fluoride! But if atoms grab hands with everyone they bump into, ignoring the rule, they glue into messy blobs and almost nothing is finished. The rule of hands builds chemistry. Then, like always, the page re-checks every page this world has ever built.",
   grown="Rules: 16 × 16 torus; groups move as rigid bodies one cell a turn if unfinished; on side contact two atoms of different groups bond iff both have free valence (H 1, C 4, N 3, O 2, F 1); finished = every atom's bonds equal its valence. Over seeds 50–59: 76% of atoms finished with the rule, 0% bonding blindly (control); caught as blind. The rule counts bonds, not energies, so it also makes rare H₂O₂ and H₂O₃ (real, but unstable): AMBER for chemistry, LIT for the counting. Then the thirteen checks, a blind colony rejected, and the cumulative ledger below. The drawing runs the soup live.",
   draw=D('litmus',["let Sx=null, seed=50; const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const V={H:1,C:4,N:3,O:2,F:1};",r"""
    if(!Sx||Sx.turn>1500){ Sx=R.soup(seed++,true,true); } if(this.f%2===0) Sx.step();
    const N=Sx.N, sz=.28; BRD(g,cam,N,sz,'#f0b8d8','#f8cce4'); const A0=Sx.A, P=(a)=>cam([(a.x-N/2+.5)*sz,(a.y-N/2+.5)*sz,.15]);
    for(let i=0;i<A0.length;i++) for(const j of A0[i].nb) if(j>i){ const a=A0[i], b=A0[j]; if(Math.abs(a.x-b.x)+Math.abs(a.y-b.y)===1) line(g,[P(a),P(b)],'#3a0a2a',4); }
    const fin=new Map(); A0.forEach((a,i)=>{ const f=Sx.find(i); if(!fin.has(f)) fin.set(f,true); if(a.b!==V[a.e]) fin.set(f,false); });
    const L=A0.map((a,i)=>[a,i]).sort((x,y)=>P(y[0])[2]-P(x[0])[2]); for(const [a,i] of L){ const done=fin.get(Sx.find(i))&&a.nb.length>0; if(done){ g.shadowColor='#ffd06a'; g.shadowBlur=14; } BALL(g,P(a),a.e==='H'?7:11,CPKJ[a.e]); g.shadowBlur=0; }
    const f=Sx.finished(); txt(g,'turn '+Sx.turn+' · '+(f.frac*100).toFixed(0)+'% of atoms in finished molecules',[k2.w*.07,k2.h*.12],A,20); mono(g,'bond only with a free hand · glowing: shells closed · over 10 runs 76% (blind bonding 0%)',[k2.w*.07,k2.h*.19],B,14);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7a3ab8':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'a live soup of hydrogen, oxygen, carbon, nitrogen and fluorine bonding by valence; finished molecules glow · violet tiles: the thirteen pages, re-proved · the ledger of every batch is below'; """], pitch='.7'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
ART = ART.replace("const P={agar:","const P={flask:['#3a9ae0','#0f3a6a','#06182a'],litmus:['#ffd6ec','#d86aa8','#3a0a2a'],agar:")
ART = ART.replace("||kind==='agar'||kind==='felt'){","||kind==='agar'||kind==='felt'||kind==='flask'||kind==='litmus'){")
assert "flask:['#3a9ae0'" in ART and "kind==='litmus'" in ART

def slot_svg(slot, when, who):
    W=620; H=96; x0=30; x1=W-30; xs=lambda k: x0+(k-.5)/13*(x1-x0)
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="%s">'%(W,H,('the bracket string (1)[2](3|4)(5|6)(7)[8](9)[1|0] and three laws of reaction' if slot is None else who))]
    s.append('<rect x="%d" y="40" width="%d" height="22" fill="#0f3a6a"/>'%(x0-6,x1-x0+12))
    for k in SLOTS:
        x=xs(k); on=(slot is None) or (k==slot); br=TOK[k-1].startswith('[') or TOK[k-1]=='[1|0]'
        s.append('<text x="%.1f" y="57" font-size="%d" font-family="Courier New,monospace" font-weight="700" text-anchor="middle" fill="%s">%s</text>'%(x,15 if on else 12,'#ffd06a' if on else ('#ff9ad0' if br else '#cfeaff'),TOK[k-1]))
    if slot is not None:
        s.append('<text x="%d" y="88" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#3a0a2a">%s</text>'%(W//2,who))
    else: s.append('<text x="%d" y="88" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#3a0a2a">H to Ne in your brackets (pink: [2], [8], [1|0]) · then ⇌ ΔH Eₐ, three laws of reaction</text>'%(W//2))
    s.append('</svg>'); return ''.join(s)
