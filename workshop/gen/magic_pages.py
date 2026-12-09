exec(open('/home/claude/mayhem/chem3_pages.py',encoding='utf-8').read())
INK = INK.replace("sulfur:['#d8b400','#fff59a'],verdigris:['#0c4a46','#2fae96']};","sulfur:['#d8b400','#fff59a'],verdigris:['#0c4a46','#2fae96'],vaseline:['#7ac800','#eaff8a'],cherenkov:['#0a1a6a','#3a7aff']};")
INK = INK.replace("} else if(mode==='sulfur'){", "} else if(mode==='vaseline'){ g.globalAlpha=.25; g.strokeStyle='#2a6a00'; g.lineWidth=2; for(let i=0;i<9;i++){ g.beginPath(); g.arc(k2.w*.5,k2.h*.5,40+i*60,0,7); g.stroke(); } } else if(mode==='cherenkov'){ g.globalAlpha=.22; g.strokeStyle='#9ad0ff'; g.lineWidth=2; for(let i=0;i<14;i++){ const x=(i*173)%k2.w, y=(i*97)%k2.h; g.beginPath(); g.moveTo(x,y); g.lineTo(x+60,y-140); g.moveTo(x,y); g.lineTo(x-60,y-140); g.stroke(); } } else if(mode==='sulfur'){")
S = []
SLOTS = list(range(1,14))
TOK = ['×2 ×4','2·8·20','28·50','82|126','27','1636','Z=82','A=58','3³','232→208','42.65','54','50.07']
def T(m): return ('#1e3a00','#a8321a') if m=='vaseline' else ('#eaf2ff','#ffe08a')
PR='#ff5a3a'; NU='#4a8aff'; PB='#ffd06a'

sp(n='01', slot=1, when=2026, who='your chain', mode='cherenkov', slug='chain-to-lead', name='Your Chain Lands on Lead', check='R.checkChain()', zoom=1.35,
   blurb="13 tokens × 2 = 26, + a singlet = 27 (aluminium-27). 27 × 2 = 54, not 52 (flagged). But 26 × 2 = 52 and 52 × 4 = 208, lead-208 (= 13 × 2⁴); and 54 × 4 = 216, polonium-216, two alpha decays above lead-208 in the thorium chain. Either reading lands on lead.",
   eli5="Your recipe was: 13 things, doubled, plus one, makes 27. Then doubled again, then times 4, makes 208, and 208 is lead! One small slip: 27 doubled is 54, not 52. But here's the fun part: both numbers work. 52 times 4 is 208, which is lead. 54 times 4 is 216, which is a kind of polonium, and polonium-216 turns into lead-208 by throwing out two little helium bits (4 each, 8 in all). So either way, your chain ends at lead! The page builds every number as a tower.",
   grown="13 → 26 → 27 (²⁷Al: Z = 13, N = 14, the only stable aluminium); 27 × 2 = 54 ≠ 52 (flag); 26 × 2 = 52 (⁵²Cr, N = 28 magic), 52 × 4 = 208 = 13 × 2⁴ (²⁰⁸Pb, doubly magic); 54 × 4 = 216 (²¹⁶Po, half-life 0.145 s, in the ²³²Th series), which reaches ²⁰⁸Pb after two α (−8). Taking 27 × 2 as 52 is the planted fault. The drawing raises towers for 13, 26, 27, 52, 54, 208, 216 on a log scale, with the 216 → 208 drop.",
   draw=D('cherenkov',["const V=[13,26,27,52,54,208,216];",r"""
    V.forEach((v,i)=>{ const x=-2.2+i*.72, h=Math.log2(v)*.28; slab(g,cam,x-.2,x+.2,-.2,.2,0,h,v===208?'"""+PB+r"""':v===216?'#c58aff':'#3a7aff',.95); mono(g,String(v),cam([x-.12,0,h+.18]),A,15); });
    const a=cam([2.12,0,Math.log2(216)*.28]), b=cam([1.4,0,Math.log2(208)*.28+.1]), u=(this.f%120)/120; dot(g,[a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u],7,'#ffffff');
    """+TL('13 → 26 → 27 · 52 × 4 = 208 · 54 × 4 = 216 → 208','gold: lead-208, doubly magic · violet: polonium-216, two alpha decays above it · 27 × 2 is 54, not 52')+r"""
    return 'towers for each number in the chain, log scale; lead-208 in gold, and a white alpha dropping from polonium-216 down to it'; """]))

sp(n='02', slot=2, when=1932, who='the bowl', mode='cherenkov', slug='oscillator-bowl', name='The Bowl: First Guess at Nuclear Shells', check='R.checkOscillator()', zoom=1.35,
   blurb="Put the nucleons in a smooth 3D bowl (harmonic oscillator): shell N holds (N+1)(N+2) of each kind, so shells close at 2, 8, 20, 40, 70, 112, 168. Right for 2, 8, 20; wrong after: the real closures are 28, 50, 82, 126.",
   eli5="Inside a nucleus, protons and neutrons live on floors, like a building, and each floor only has so many rooms. The simplest guess is that the nucleus is like a round bowl, and the floors fill at 2, 8, 20, 40, 70... Those first three are right! But after that the real nucleus says 28, 50, 82 and 126, not 40 and 70. So the bowl is missing something. The page draws the bowl with its floors.",
   grown="3D isotropic oscillator: E_N = ħω(N + 3/2), degeneracy (N+1)(N+2) per nucleon kind (spin included); cumulative 2, 8, 20, 40, 70, 112, 168. Counting 2 per shell instead gives 2, 4, 6, … and is caught. The drawing spins a paraboloid bowl with its shell rings labelled by closure.",
   draw=D('cherenkov',["const CLS=[2,8,20,40,70,112,168];",r"""
    for(let a=0;a<6.3;a+=.39){ const P=[]; for(let r=0;r<=1.9;r+=.1) P.push(cam([r*Math.cos(a),r*Math.sin(a),-1+r*r*.5])); line(g,P,'#6aa0ff',1.5,.6); }
    CLS.forEach((c,i)=>{ const z=-1+((i+1.5)*.32), r=Math.sqrt((z+1)/.5); const P=[]; for(let a=0;a<=6.3;a+=.15) P.push(cam([r*Math.cos(a),r*Math.sin(a),z])); line(g,P,i<3?'#ffe08a':'#ff7a5a',4); mono(g,String(c),cam([r+.1,0,z]),A,14); });
    """+TL('the bowl closes at 2, 8, 20, 40, 70, 112, 168','gold: right · red: wrong (nature says 28, 50, 82, 126)')+r"""
    return 'a 3D bowl with rings where its shells close: the first three right (gold), the rest wrong (red)'; """]))

sp(n='03', slot=3, when=1949, who='the twist', mode='cherenkov', slug='spin-orbit-magic', name='The Twist: Spin-Orbit Makes the Magic', check='R.checkSpinOrbit()', zoom=1.3,
   blurb="A nucleon spinning with its orbit is bound tighter than one spinning against it. Each level splits; the high-j halves fall into the shell below, and the gaps move to 2, 8, 20, 28, 50, 82, 126, the magic numbers (Mayer & Jensen, 1949).",
   eli5="Protons and neutrons spin like tops while they go around. If a particle spins the same way it's travelling round, it sits a little lower and holds on tighter; spinning the other way, a little higher. That splits every floor of the building in two, and some of the lower halves slide down into the floor below. Suddenly the full floors come at 28, 50, 82 and 126: the magic numbers! Lead has 82 protons and 126 neutrons, both magic. The page draws the floors splitting.",
   grown="Spherical Nilsson levels E = ħω[N + 3/2 − 2κ l·s − κμ(l² − ⟨l²⟩_N)], κ = 0.0637, μ = 0.35, l·s = l/2 (j = l + ½) or −(l+1)/2 (j = l − ½); gaps > 0.35ħω at 2, 8, 20, 28, 50, 82, 126. Maria Goeppert Mayer and J. Hans D. Jensen, 1949 (Nobel 1963). With κ = 0 the bowl's 40, 70, 112 return and are caught. The drawing plots each level as a 3D slab, oscillator on the left, split on the right.",
   draw=D('cherenkov',["const L=R.levels(0.0637,0.35).filter(l=>l.N<=6); const H=R.levels(0,0.35).filter(l=>l.N<=6); const MG=[2,8,20,28,50,82,126];",r"""
    const sc=.33, z=E=>-1.6+(E-1.5)*sc; let c=0; L.forEach(l=>{ c+=l.d; const zz=z(l.E); slab(g,cam,.3,1.6,-.15,.15,zz,zz+.035,MG.includes(c)?'"""+PB+r"""':'#6aa0ff',.95); if(MG.includes(c)) mono(g,String(c),cam([1.7,0,zz+.05]),A,14); });
    for(let N=0;N<=6;N++){ const zz=z(N+1.5); slab(g,cam,-1.6,-.3,-.15,.15,zz,zz+.035,'#9a9ab0',.9); mono(g,'N='+N,cam([-2.2,0,zz]),B,12); }
    """+TL('split levels → gaps at 2, 8, 20, 28, 50, 82, 126','left: the plain bowl · right: with spin-orbit (κ = 0.0637) · gold: the level that completes a magic number')+r"""
    return 'nuclear energy levels: the plain bowl on the left, split by spin-orbit on the right, with the magic numbers marked in gold'; """], yaw='-.5+Math.sin(t*.4)*.25', pitch='.25'))

sp(n='04', slot=4, when=1949, who='82 | 126', mode='cherenkov', slug='doubly-magic-chart', name='Doubly Magic: Lead-208 and Its Family', check='R.checkDoubly()', zoom=1.3,
   blurb="Closed shells of protons and neutrons at once: He-4, O-16, Ca-40, Ca-48, Ni-56, Sn-132, Pb-208. Lead-208, 82 + 126 = 208, is the heaviest stable one, the end of the thorium chain, the most tightly closed nucleus in nature.",
   eli5="'Doubly' is right, and the proper name is doubly magic: a nucleus where both the protons and the neutrons have full floors. There are only a few: helium-4, oxygen-16, calcium-40 and 48, nickel-56, tin-132, and the biggest of all, lead-208, with 82 protons and 126 neutrons. It's so tightly locked that it's the end of the line: heavier things fall apart until they become lead and then they stop. The page lights them up on a map of all nuclei.",
   grown="Doubly magic: Z and N both in {2, 8, 20, 28, 50, 82, 126}. Listed: ⁴He, ¹⁶O, ⁴⁰Ca, ⁴⁸Ca, ⁵⁶Ni (unstable), ¹³²Sn (unstable), ²⁰⁸Pb (stable; first excited state at 2.614 MeV, unusually high). Calling 40 magic instead of 28 is caught. The drawing spreads a Z–N chart with magic lines and raises the doubly magic nuclei as gold towers.",
   draw=D('cherenkov',["const MG=[2,8,20,28,50,82,126], DM=[[2,2,'He-4'],[8,8,'O-16'],[20,20,'Ca-40'],[20,28,'Ca-48'],[28,28,'Ni-56'],[50,82,'Sn-132'],[82,126,'Pb-208']];",r"""
    const X=n=>-2+n/126*4, Y=z=>-1.4+z/82*2.8; fill(g,[cam([-2,-1.4,0]),cam([2,-1.4,0]),cam([2,1.4,0]),cam([-2,1.4,0])],'#102a6a',.7);
    const P=[]; for(let z=1;z<=82;z++){ const n=Math.round(z*(1+.0153*Math.pow(2*z,2/3))); if(n<=126) P.push(cam([X(n),Y(z),.01])); } line(g,P,'#6aa0ff',5,.7);
    for(const m of MG){ if(m<=126) line(g,[cam([X(m),-1.4,.01]),cam([X(m),1.4,.01])],'#ff7a5a',1.5,.6); if(m<=82) line(g,[cam([-2,Y(m),.01]),cam([2,Y(m),.01])],'#ff7a5a',1.5,.6); }
    for(const [z,n,l] of DM){ const h=l==='Pb-208'?1.1:.45; slab(g,cam,X(n)-.06,X(n)+.06,Y(z)-.06,Y(z)+.06,0,h,'"""+PB+r"""',.95); mono(g,l,cam([X(n)+.08,Y(z),h+.05]),A,12); }
    """+TL('doubly magic: Z and N both closed','blue: the valley of stable nuclei · red: magic lines · gold towers: the seven, lead-208 tallest')+r"""
    return 'a chart of nuclei by protons and neutrons, with red magic lines and gold towers where two cross: He-4 up to lead-208'; """]))

sp(n='05', slot=5, when=1949, who='aluminium-27', mode='vaseline', slug='odd-one-decides', name='The Odd One Decides the Spin', check='R.checkSpins()', zoom=1.35,
   blurb="Aluminium-27's 13th proton lands in the d5/2 level, so its spin is 5/2, as measured. The same model gives O-17, P-31, K-39, Ca-41, Y-89, Zr-91, Pb-207, Pb-209: nine of nine. One honest miss: bismuth-209 (measured 9/2, model 7/2).",
   eli5="Protons and neutrons like to pair up, and each pair's spins cancel out, like two tops spinning opposite ways. So in aluminium-27, with 13 protons, twelve are paired and one is left over. That lonely one decides how the whole nucleus spins! The model says it sits on a floor with spin 5/2, and that's exactly what's measured. It gets nine nuclei right. It gets bismuth wrong, and the page says so. It shows the 26 paired-up particles and the one that spins alone.",
   grown="Extreme single-particle shell model: ground-state spin = j of the last unpaired nucleon (or hole). With κ = 0.0637, μ = 0.35: ¹⁷O 5/2, ²⁷Al 5/2, ³¹P 1/2, ³⁹K 3/2 (hole), ⁴¹Ca 7/2, ⁸⁹Y 1/2, ⁹¹Zr 5/2, ²⁰⁷Pb 1/2 (hole), ²⁰⁹Pb 9/2; all measured. ²⁰⁹Bi is measured 9/2 (h9/2) but this one-scheme model gives 7/2: protons above 82 need their own μ. Without spin-orbit five of nine go wrong (caught). The drawing builds a 27-nucleon cluster with one glowing proton orbiting and its spin arrow.",
   draw=D('vaseline',["const r=R.lcg(27); const P=[]; for(let i=0;i<26;i++){ const a=r()*6.28, b=Math.acos(2*r()-1), rr=.55*Math.cbrt(r()); P.push([rr*Math.sin(b)*Math.cos(a),rr*Math.sin(b)*Math.sin(a),rr*Math.cos(b),i<12]); }",r"""
    const Q=P.map(p=>[cam(p),p[3]]).sort((a,b)=>b[0][2]-a[0][2]); for(const [p,pr] of Q) BALL(g,p,13,pr?'"""+PR+r"""':'"""+NU+r"""');
    const a=t*4, op=[1.1*Math.cos(a),1.1*Math.sin(a),.3*Math.sin(a*.5)]; g.shadowColor='#ffff60'; g.shadowBlur=24; BALL(g,cam(op),14,'#ffe060'); g.shadowBlur=0; line(g,[cam(op),cam([op[0],op[1],op[2]+.6])],'#1e3a00',4); 
    """+TL('Al-27: 12 proton pairs + 1 left over → spin 5/2','red: protons · blue: neutrons · gold: the 13th proton in d5/2 · 9 of 9 right, Bi-209 the honest miss')+r"""
    return 'an aluminium-27 nucleus: 26 paired nucleons and the 13th proton orbiting alone, setting the spin'; """]))

sp(n='06', slot=6, when=1935, who='the drop', mode='vaseline', slug='liquid-drop-lead', name='The Liquid Drop Weighs Lead-208', check='R.checkBinding()', zoom=1.35,
   blurb="Volume 15.75A − surface 17.8A^⅔ − Coulomb 0.711Z(Z−1)/A^⅓ − asymmetry 23.7(N−Z)²/A + pairing: lead-208 is bound by 1,634.3 MeV (7.857 per nucleon), against 1,636.4 measured, within 0.13% (Weizsäcker, 1935).",
   eli5="A nucleus is like a drop of very strange liquid. Every particle inside is glued to its neighbours (that's the big plus). But particles on the surface have fewer neighbours, so they're glued less. The protons all push each other apart. Having too many neutrons compared to protons costs a bit too. And pairs get a bonus. Add it all up for lead-208 and you get almost exactly the real glue energy, off by only about 1 part in 750! The page stacks the five parts as blocks.",
   grown="Semi-empirical mass formula (von Weizsäcker 1935, Bethe–Bacher): a_V = 15.75, a_S = 17.8, a_C = 0.711, a_A = 23.7, a_P = 11.18 MeV. For ²⁰⁸Pb: +3276.0 volume, −623.6 surface, −796.9 Coulomb, −221.1 asymmetry, +0.8 pairing → 1634.3 MeV; AME value 1636.43. Dropping the surface term gives 2259.1 and is caught. The drawing stacks the five terms as 3D blocks.",
   draw=D('vaseline',["const A_=208,Z_=82,N_=126; const T_=[['volume',15.75*A_,'#5aa000'],['surface',-17.8*Math.pow(A_,2/3),'#ff7a5a'],['Coulomb',-.711*Z_*(Z_-1)/Math.pow(A_,1/3),'#ff3a3a'],['asymmetry',-23.7*(N_-Z_)**2/A_,'#c86a1a'],['pairing',11.18/Math.sqrt(A_),'#1a6ae8']];",r"""
    let z=0; const sc=1/1500; T_.forEach(([n,v,c],i)=>{ const x=-1.8+i*.8, z0=v>0?z:z+v, h=Math.abs(v); slab(g,cam,x-.25,x+.25,-.25,.25,z0*sc,(z0+h)*sc,c,.92); mono(g,n+' '+(v>0?'+':'')+v.toFixed(0),cam([x-.3,0,(z0+h)*sc+.15]),A,12); z+=v; });
    slab(g,cam,2.1,2.5,-.25,.25,0,z*sc,'"""+PB+r"""',.95); mono(g,'= '+z.toFixed(1)+' MeV',cam([2.0,0,z*sc+.2]),A,15);
    """+TL('Pb-208: 1,634.3 MeV (measured 1,636.4)','five terms of the liquid drop, stacked · gold: the total, within 0.13%')+r"""
    return 'the five liquid-drop terms for lead-208 as climbing and falling blocks, ending at the total binding energy'; """]))

sp(n='07', slot=7, when=1936, who='the valley', mode='vaseline', slug='valley-of-stability', name='The Valley: Why 27 Is Aluminium and 208 Is Lead', check='R.checkValley()', zoom=1.3,
   blurb="For each mass the drop picks the best balance of protons and neutrons: asymmetry wants N = Z, Coulomb wants fewer protons. A = 27 → Z = 13 (aluminium); A = 208 → Z = 82 (lead, with 44 spare neutrons). Your 27 and your 208 both sit on the valley floor.",
   eli5="If you have 27 particles to build a nucleus with, how many should be protons? Too many protons and they push each other apart; too few and the nucleus is lopsided. The best answer for 27 is 13 protons: that's aluminium! For 208 particles, the best is 82 protons: that's lead! Big nuclei need extra neutrons as padding between the pushy protons. The page draws the valley floor where the best choices lie, with your two numbers on it.",
   grown="Maximise B(A, Z) over Z at fixed A with the SEMF above: Z*(27) = 13, Z*(208) = 82 (continuous estimate Z₀ = A/(2 + (a_C/2a_A)A^⅔): 12.65 and 82.32). Removing the asymmetry term sends Z* to 1 and 2 and is caught. The drawing traces the valley floor Z*(A) for A = 4…240 as a 3D trench, with A = 27 and A = 208 marked.",
   draw=D('vaseline',["const V=[]; for(let A=4;A<=240;A+=4) V.push([A,R.bestZ(A)]);",r"""
    const X=a=>-2.2+a/240*4.4, Y=z=>-1.2+z/95*2.4; const P=V.map(([a,z])=>cam([X(a),Y(z),0])); const Pn=V.map(([a,z])=>cam([X(a),Y(a/2),0])); line(g,Pn,'#1e3a00',2,.5); line(g,P,'#ff5a3a',6);
    for(const [a,z,l] of [[27,13,'27 → Al (13)'],[208,82,'208 → Pb (82)']]){ slab(g,cam,X(a)-.05,X(a)+.05,Y(z)-.05,Y(z)+.05,0,.7,'"""+PB+r"""',.95); mono(g,l,cam([X(a),Y(z),.85]),A,14); }
    """+TL('valley floor: 27 → 13, 208 → 82','red: best Z for each mass · dark line: Z = A/2 · heavy nuclei need spare neutrons (208 has 44)')+r"""
    return 'the valley of stability traced as a red line of best proton number against mass, with aluminium-27 and lead-208 marked in gold'; """]))

sp(n='08', slot=8, when=1938, who='the iron peak', mode='vaseline', slug='iron-peak', name='The Iron Peak: Everything Falls Toward It', check='R.checkPeak()', zoom=1.35,
   blurb="Binding per nucleon peaks at A = 58, Z = 26 (8.86 MeV; measured peak iron-56 to nickel-62). Lighter nuclei gain by fusing, heavier by splitting or shedding alphas: why heavy elements fall downhill towards lead.",
   eli5="Some nuclei are glued tighter per particle than others. The champion is around iron: it has the most glue per piece. Small nuclei, like hydrogen, give out energy when they join together (that's how the Sun shines). Big nuclei, like uranium, give out energy when they break apart or throw off bits. So everything is rolling downhill towards iron, from both sides! Lead can't get all the way there, but it's where the heavy ones get stuck. The page draws the hill upside down so iron sits at the top.",
   grown="Max of B/A from the SEMF over all (A, Z): 8.86 MeV at A = 58, Z = 26 (⁵⁸Fe); measured maximum ⁶²Ni 8.795, ⁵⁸Fe 8.792, ⁵⁶Fe 8.790 MeV. A tenfold Coulomb term shifts the peak to A = 20 and is caught. The drawing plots B/A along the valley as a 3D ribbon with arrows sliding in from both ends.",
   draw=D('vaseline',["const V=[]; for(let A=4;A<=240;A+=2){ const z=R.bestZ(A); V.push([A,R.B0(A,z)/A]); }",r"""
    const X=a=>-2.2+a/240*4.4, Z=b=>(b-5)*.45; const P=V.map(([a,b])=>cam([X(a),0,Z(b)])), P2=V.map(([a,b])=>cam([X(a),.3,Z(b)])); for(let i=0;i<P.length-1;i++) fill(g,[P[i],P[i+1],P2[i+1],P2[i]],'#5aa000',.8);
    slab(g,cam,X(58)-.05,X(58)+.05,-.05,.35,0,Z(8.86),'"""+PB+r"""',.95); mono(g,'A = 58 · 8.86 MeV',cam([X(58),0,Z(8.86)+.2]),A,14);
    const u=(this.f%300)/300; dot(g,cam([X(4+u*54),.15,Z(V[Math.round((4+u*54-4)/2)][1])+.1]),8,'#ffffff'); dot(g,cam([X(240-u*182),.15,Z(V[Math.round((240-u*182-4)/2)][1])+.1]),8,'#ffffff');
    """+TL('binding per nucleon peaks at A = 58','fusion climbs from the left, decay and fission from the right · measured peak Fe-56 to Ni-62')+r"""
    return 'binding energy per nucleon as a green ribbon peaking at iron, with balls climbing toward it from both ends'; """]))

sp(n='09', slot=9, when=1911, who='3³', mode='cherenkov', slug='twenty-seven-cube', name='27 = 3³: Nuclei Have One Density', check='R.checkRadius()', zoom=1.35,
   blurb="R = 1.2 A^⅓ fm: aluminium-27 has radius 3.60 fm (27 = 3³, a 3 × 3 × 3 cube of nucleons), lead-208 7.11 fm, and both hold 0.138 nucleons per fm³: every nucleus is a drop of one fixed density, about 2 × 10¹⁷ kg/m³.",
   eli5="Here's your 27 again: 27 is 3 × 3 × 3, a little cube, like a Rubik's cube made of protons and neutrons. A nucleus grows like a snowball: double the particles and it doesn't get twice as wide, only a bit wider, because they pack the same tightly no matter how many there are. Aluminium-27 and lead-208 have exactly the same squeeze inside. A teaspoon of that stuff would weigh as much as a mountain! The page puts the 27-cube beside the lead ball.",
   grown="R = r₀A^⅓, r₀ = 1.2 fm: R(27) = 3.60, R(208) = 7.11 fm; n = A/(4πR³/3) = 0.138 fm⁻³ for every A (≈ 2.3 × 10¹⁷ kg/m³). Rutherford found the nucleus in 1911. R ∝ A^½ would make density fall with size and is caught. The drawing builds a 3 × 3 × 3 cube of 27 nucleons beside a 208-ball sphere with its radius ring.",
   draw=D('cherenkov',["const r=R.lcg(208); const BIG=[]; for(let i=0;i<208;i++){ const a=r()*6.28, b=Math.acos(2*r()-1), rr=.95*Math.cbrt(r()); BIG.push([1.1+rr*Math.sin(b)*Math.cos(a),rr*Math.sin(b)*Math.sin(a),rr*Math.cos(b),i<82]); }",r"""
    const C=[]; for(let i=0;i<3;i++) for(let j=0;j<3;j++) for(let k=0;k<3;k++) C.push([-1.6+(i-1)*.24,(j-1)*.24,(k-1)*.24,(i+j+k)%2===0&&C.length<26]);
    const all=[...C,...BIG].map(p=>[cam(p),p[3],p[0]>0]).sort((a,b)=>b[0][2]-a[0][2]); for(const [p,pr,big] of all) BALL(g,p,big?7:11,pr?'"""+PR+r"""':'"""+NU+r"""');
    const ring=[]; for(let a=0;a<6.3;a+=.1) ring.push(cam([1.1+1.0*Math.cos(a),0,1.0*Math.sin(a)])); line(g,ring,'"""+PB+r"""',2,.8);
    """+TL('Al-27 (3 × 3 × 3) 3.60 fm · Pb-208 7.11 fm','same density inside both: 0.138 nucleons per fm³ · radius grows as the cube root')+r"""
    return 'a 3 × 3 × 3 cube of 27 nucleons beside a ball of 208, both packed to the same density'; """]))

sp(n='10', slot=10, when=1905, who='232 → 208', mode='cherenkov', slug='thorium-staircase', name='The Thorium Staircase Down to Lead', check='R.checkThorium()', zoom=1.15,
   blurb="Thorium-232 loses 24 in mass, which only alphas can do: 6 alpha decays. They remove 12 protons but thorium has only 8 more than lead, so 4 beta decays put protons back. The chain passes radium-224, radon-220 and polonium-216 (your 216).",
   eli5="Thorium is a heavy, wobbly nucleus. Over billions of years it takes a staircase down to lead. On some steps it throws out an alpha (a helium bit: 2 protons and 2 neutrons, 4 in all), so it gets 4 lighter. On other steps a neutron turns into a proton (a beta), so it stays the same weight but moves one place up the table. Six alphas and four betas later, it reaches lead-208 and stops for good. Your 216 is one of the stairs. The page walks the staircase.",
   grown="²³²Th →α ²²⁸Ra →β ²²⁸Ac →β ²²⁸Th →α ²²⁴Ra →α ²²⁰Rn →α ²¹⁶Po →α ²¹²Pb →β ²¹²Bi →β ²¹²Po →α ²⁰⁸Pb (the ²¹²Bi α branch to ²⁰⁸Tl →β also ends at ²⁰⁸Pb). Counting: ΔA = 24 = 4·6 α; ΔZ = −8 = −2·6 + 4 β. Alphas of mass 2 would need 12 and 16 and is caught. The drawing steps a glowing nucleus down the Z–N staircase.",
   draw=D('cherenkov',["const CH=[[232,90,'Th-232'],[228,88,'Ra-228'],[228,89,'Ac-228'],[228,90,'Th-228'],[224,88,'Ra-224'],[220,86,'Rn-220'],[216,84,'Po-216'],[212,82,'Pb-212'],[212,83,'Bi-212'],[212,84,'Po-212'],[208,82,'Pb-208']];",r"""
    const X=n=>-3.2+(n-124)/20*6.4, Y=z=>-2+(z-81)/10*4; for(let i=0;i<CH.length-1;i++){ const [a,z]=CH[i],[b,y]=CH[i+1]; line(g,[cam([X(a-z),Y(z),.05]),cam([X(b-y),Y(y),.05])],a!==b?'#ff7a5a':'#6aa0ff',4); }
    CH.forEach(([a,z,l],i)=>{ slab(g,cam,X(a-z)-.07,X(a-z)+.07,Y(z)-.07,Y(z)+.07,0,l==='Pb-208'?.6:l==='Po-216'?.4:.15,l==='Pb-208'?'"""+PB+r"""':l==='Po-216'?'#c58aff':'#cfe6ff',.95); mono(g,l,cam([X(a-z)+.1,Y(z),.3]),A,12); });
    const k=Math.floor((this.f%660)/60), [a,z]=CH[Math.min(k,10)]; g.shadowColor='#fff'; g.shadowBlur=20; BALL(g,cam([X(a-z),Y(z),.5]),11,'#ffffff'); g.shadowBlur=0;
    """+TL('Th-232 → Pb-208: 6 α (red) + 4 β (blue)',"neutrons across, protons up · violet: your 216 · gold: lead-208, where it stops")+r"""
    return 'the thorium decay staircase drawn on a proton–neutron grid, a glowing nucleus stepping down to lead-208'; """]))

sp(n='11', slot=11, when=1920, who='42.65 MeV', mode='vaseline', slug='chain-weighed', name='Weigh the Chain: 42.65 MeV a Thorium', check='R.checkQ()', zoom=1.35,
   blurb="Thorium-232 (232.0380553 u) minus lead-208 (207.9766521 u) minus six helium-4 (4.0026032 u each) leaves 0.04578 u: × 931.494 MeV/u = 42.65 MeV per atom, the heat that keeps the Earth's inside warm.",
   eli5="Put thorium on one side of a balance. On the other side, put the lead it ends up as plus the six helium bits it threw out. The thorium side is a tiny bit heavier! That missing weight didn't disappear: it turned into energy, using Einstein's E = mc². For each thorium atom, it's 42.65 million electron-volts. Billions of billions of thorium atoms in the rocks are doing this right now, and it's part of what keeps the inside of the Earth hot. The page weighs it.",
   grown="Q = [M(²³²Th) − M(²⁰⁸Pb) − 6M(⁴He)]c² with atomic masses (electron masses cancel; betas included) = 0.045784 u × 931.494 MeV/u = 42.65 MeV. Aston's mass spectrograph (1920s) made such weighings possible. Five alphas instead of six give 3,771 MeV, absurd, and are caught. The drawing tips a 3D balance with thorium on one pan, lead + six alphas on the other, and the missing mass flying off as light.",
   draw=D('vaseline',["",r"""
    const tilt=.08+.03*Math.sin(t*2); line(g,[cam([0,0,-1]),cam([0,0,.6])],'#1e3a00',5); const L=[-1.4,0,.6-tilt*1.4], Rr=[1.4,0,.6+tilt*1.4]; line(g,[cam(L),cam(Rr)],'#1e3a00',5);
    slab(g,cam,L[0]-.4,L[0]+.4,-.4,.4,L[2]-.5,L[2]-.45,'#c8c8c8',.95); slab(g,cam,Rr[0]-.4,Rr[0]+.4,-.4,.4,Rr[2]-.5,Rr[2]-.45,'#c8c8c8',.95);
    BALL(g,cam([L[0],0,L[2]-.2]),26,'#9a7aff'); mono(g,'Th-232',cam([L[0]-.3,0,L[2]+.25]),A,14); BALL(g,cam([Rr[0],0,Rr[2]-.25]),22,'"""+PB+r"""'); for(let i=0;i<6;i++) BALL(g,cam([Rr[0]-.3+(i%3)*.3,(Math.floor(i/3)-.5)*.3,Rr[2]-.1]),7,'#ff7a5a'); mono(g,'Pb-208 + 6 He-4',cam([Rr[0]-.4,0,Rr[2]+.25]),A,14);
    const u=(this.f%90)/90; g.shadowColor='#ffff80'; g.shadowBlur=20; dot(g,cam([L[0]+u*.8,0,L[2]+u*1.2]),5,'#ffffa0'); g.shadowBlur=0;
    """+TL('missing mass 0.04578 u = 42.65 MeV per thorium','E = mc² · the light flying off is the heat of the Earth\\u2019s interior, one thorium at a time')+r"""
    return 'a balance with thorium-232 on one pan and lead-208 plus six alphas on the other; the thorium pan is heavier by 42.65 MeV, flying off as light'; """]))

sp(n='12', slot=12, when=1913, who='54 · two magics', mode='cherenkov', slug='two-kinds-of-magic', name='Two Wars, Two Sets of Truces', check='R.checkTwoMagics()', zoom=1.3,
   blurb="Electrons in the atom close at 2, 10, 18, 36, 54, 86 (helium to radon; your 54 is xenon); nucleons at 2, 8, 20, 28, 50, 82, 126. They share only 2: electrons feel a point-charge pull and almost no spin-orbit, nucleons a flat-bottomed well with a strong twist.",
   eli5="There are two separate wars going on in every atom. Outside, electrons fill their floors and are happy at 2, 10, 18, 36, 54 and 86: those are the noble gases, and your 54 is xenon! Inside, in the tiny nucleus, protons and neutrons fill different floors and are happy at 2, 8, 20, 28, 50, 82 and 126. Only the number 2 is magic in both. Different glue makes different floors. The page puts the two lists side by side as towers.",
   grown="Atomic closures from Madelung filling: 2, 10, 18, 36, 54, 86 (Bohr's 1913 atom began the shell picture). Nuclear closures from the spin-orbit scheme of page 3. Common only at 2. With nuclear spin-orbit off, the nuclear list becomes 2, 8, 20, 40, 70, 112 and is caught. The drawing raises two rows of towers on a 0–130 axis.",
   draw=D('cherenkov',["const E=[2,10,18,36,54,86], N=[2,8,20,28,50,82,126], EN=['He','Ne','Ar','Kr','Xe','Rn'];",r"""
    const X=v=>-2.2+v/130*4.4; line(g,[cam([-2.2,0,0]),cam([2.2,0,0])],'#9ad0ff',2);
    E.forEach((v,i)=>{ slab(g,cam,X(v)-.06,X(v)+.06,.3,.42,0,.6+i*.1,v===54?'"""+PB+r"""':'#7ae8ff',.95); mono(g,EN[i]+' '+v,cam([X(v),.36,.75+i*.1]),A,12); });
    N.forEach((v,i)=>{ slab(g,cam,X(v)-.06,X(v)+.06,-.42,-.3,0,.6+i*.1,v===82||v===126?'"""+PB+r"""':'#ff7a5a',.95); mono(g,String(v),cam([X(v),-.36,.75+i*.1]),A,12); });
    """+TL('electrons: 2 10 18 36 54 86 · nucleons: 2 8 20 28 50 82 126','back row (cyan): atomic shells, noble gases (54 = xenon) · front row (red): nuclear magic numbers · shared: only 2')+r"""
    return 'two rows of towers on one number line: the electron closures of the noble gases and the nuclear magic numbers, sharing only 2'; """]))

sp(n='13', slot=13, when=1939, who='50.07', mode='vaseline', slug='drop-splits', name='Why Lead Holds and Uranium Splits', check='R.checkFissility()', zoom=1.35,
   blurb="Stretch a charged drop: surface tension pulls it back, proton repulsion pushes it apart. It splits by itself when Z²/A exceeds 2a_S/a_C = 50.07 (Bohr & Wheeler, 1939). Lead-208 sits at 32.3 (65% of the limit), uranium-238 at 35.6 (71%).",
   eli5="Imagine squeezing a water balloon so it gets long. Its skin wants to pull it back round. But inside a nucleus, the protons push each other apart, and stretching helps them get further from each other. For small nuclei, the skin always wins. For very heavy ones, the pushing gets close to winning, and a little nudge (like a neutron bumping in) can make uranium wobble and split in two. Lead is further from the edge, so it just stays put. The page stretches both drops.",
   grown="Bohr–Wheeler: fissility x = E_C/(2E_S) = (Z²/A)/(2a_S/a_C); limit Z²/A = 2·17.8/0.711 = 50.07. ²⁰⁸Pb: 32.3 (x = 0.65); ²³⁸U: 35.6 (x = 0.71); spontaneous fission becomes fast near Z²/A ≈ 47. Swapping a_S and a_C puts the limit at 0.08 and is caught. The drawing stretches a lead drop and a uranium drop, the uranium one necking.",
   draw=D('vaseline',["",r"""
    const drop=(cx,st,col,neck)=>{ for(let i=0;i<50;i++){ const u=i/49*6.2832; for(let k=0;k<12;k++){ const v=k/11*3.1416, sx=Math.sin(v), w=1-neck*Math.exp(-((Math.cos(v))**2)/.05); const p=[cx+.55*st*Math.cos(v),.45*sx*w*Math.cos(u)/Math.sqrt(st),.45*sx*w*Math.sin(u)/Math.sqrt(st)]; if(i%3===0&&k%2===0) dot(g,cam(p),3,col); } } };
    const s=1+.35*(.5+.5*Math.sin(t*3)); drop(-1.2,1+(s-1)*.6,'"""+PB+r"""',0); drop(1.2,s,'#ff5a3a',.45*(s-1)/.35);
    const bar=(x,v,c)=>{ slab(g,cam,x-.1,x+.1,1,1.2,-1,-1+v/50.07*1.6,c,.95); }; bar(-1.2,32.3,'"""+PB+r"""'); bar(1.2,35.6,'#ff5a3a'); line(g,[cam([-1.6,1.1,.6]),cam([1.6,1.1,.6])],'#1e3a00',3);
    """+TL('Z²/A: lead 32.3, uranium 35.6, limit 50.07','gold: lead-208 wobbles and holds · red: uranium-238 stretches and starts to neck · bars against the limit line')+r"""
    return 'a lead drop and a uranium drop stretching; the uranium one starts to pinch in the middle, with Z²/A bars against the 50.07 limit'; """]))

sp(n='14', slot=None, when=None, who='all thirteen', mode='cherenkov', slug='fall-to-lead', name='Every Fall Ends at Lead, and the Ledger', check='R.checkAll(U)', zoom=1.3,
   blurb="60 heavy nuclei each take, step by step, whichever of α, β⁻, β⁺ releases the most energy (α only above 4 MeV). With a shell bonus at 50, 82, 126 (8 MeV, hand-set, AMBER): 75% end on lead or bismuth. Random decays (control) 18%; no shells (second control) 7%. Then a blind colony, and the ledger.",
   eli5="Sixty heavy, wobbly nuclei start somewhere above lead. Each turn, every one picks the change that lets out the most energy: throw an alpha, or turn a neutron into a proton, or the other way round. Nobody tells them where to go, but three out of four end up at lead (or right next door at bismuth), because lead's magic numbers make it a deep, safe hollow to land in. If they pick changes at random, or if there's no magic, they scatter all over. Then, like always, the page re-checks every page this world has ever built.",
   grown="Mass model: SEMF B(A, Z) plus a shell bonus S·[g(Z−82) + g(N−126) + g(Z−50) + g(N−82)], g(x) = e^(−(x/1.5)²), S = 8 MeV (hand-set, AMBER; real shell corrections are of this size). Moves: α if Q_α > 4 MeV (Geiger–Nuttall: below this, lifetimes exceed the age of the universe), β⁻ if Q > 0 (+0.782 n–p), β⁺/EC if Q > 0; greedy by Q. 60 starts at A 212–241 within ±2 of the valley (seed 5): 75% end at Z = 82–83; random moves for the same number of steps (control) 18%; S = 0 (second control) 7%; caught as blind. Then the thirteen checks, a blind colony rejected, and the cumulative ledger below. The drawing replays the falls live on the Z–N plane.",
   draw=D('cherenkov',["const ST=R.starts(5,60), rr=R.lcg(5); const W=ST.map(([A,Z])=>R.walk(A,Z,'sense',8,rr)); const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));",r"""
    const X=n=>-2.2+(n-118)/38*4.4, Y=z=>-1.3+(z-78)/16*2.6; fill(g,[cam([-2.2,-1.3,0]),cam([2.2,-1.3,0]),cam([2.2,1.3,0]),cam([-2.2,1.3,0])],'#0a1a5a',.7);
    g.shadowColor='"""+PB+r"""'; g.shadowBlur=16; line(g,[cam([-2.2,Y(82),.01]),cam([2.2,Y(82),.01])],'"""+PB+r"""',4); line(g,[cam([X(126),-1.3,.01]),cam([X(126),1.3,.01])],'"""+PB+r"""',4); g.shadowBlur=0;
    const k=Math.floor((this.f%900)/20); let lead=0; W.forEach(w=>{ const P=w.path.slice(0,k+1).map(([A,Z])=>cam([X(A-Z),Y(Z),.05])); line(g,P,'rgba(160,200,255,.5)',1.5); const [A,Z]=w.path[Math.min(k,w.path.length-1)]; if(k>=w.path.length-1&&(Z===82||Z===83)) lead++; BALL(g,cam([X(A-Z),Y(Z),.08]),5,(Z===82||Z===83)&&k>=w.path.length-1?'"""+PB+r"""':'#9ad0ff'); });
    mono(g,'Z = 82',cam([2.25,Y(82),.05]),A,13); mono(g,'N = 126',cam([X(126),1.35,.05]),A,13);
    txt(g,'step '+k+' · landed on lead or bismuth: '+lead+' of 60',[k2.w*.07,k2.h*.12],A,20); mono(g,'each nucleus takes the decay that releases most energy · gold lines: Z = 82, N = 126 · 75% land (random 18%, no shells 7%)',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'"""+PB+r"""':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return '60 heavy nuclei falling step by step on the proton–neutron plane, most coming to rest on the gold lead lines · gold tiles: the thirteen pages, re-proved · the ledger of every batch is below'; """], pitch='.75'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
ART = ART.replace("const P={sulfur:","const P={vaseline:['#eaff8a','#7ac800','#1e3a00'],cherenkov:['#3a7aff','#0a1a6a','#040a30'],sulfur:")
ART = ART.replace("||kind==='sulfur'||kind==='verdigris'){","||kind==='sulfur'||kind==='verdigris'||kind==='vaseline'||kind==='cherenkov'){")
assert "vaseline:['#eaff8a'" in ART and "kind==='cherenkov'" in ART

def slot_svg(slot, when, who):
    W=620; H=96; x0=30; x1=W-30; X=lambda v: x0+v/130*(x1-x0)
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="%s">'%(W,H,('nuclear magic numbers 2 to 126 and your chain 13 to 216' if slot is None else who))]
    s.append('<rect x="%d" y="44" width="%d" height="8" fill="#0a1a6a"/>'%(x0-6,x1-x0+12))
    for m in [2,8,20,28,50,82,126]:
        s.append('<rect x="%.1f" y="30" width="3" height="30" fill="#ffd06a"/><text x="%.1f" y="26" font-size="10" font-family="Courier New,monospace" text-anchor="middle" fill="#7a5a00">%d</text>'%(X(m)-1.5,X(m),m))
    for v in [13,26,27,52,54]:
        s.append('<circle cx="%.1f" cy="48" r="3.5" fill="#ff5a3a"/>'%X(v))
    lab=TOK[slot-1] if slot else 'doubly magic'
    s.append('<text x="%d" y="78" font-size="13" font-family="Courier New,monospace" font-weight="700" text-anchor="middle" fill="#ff5a3a">%s</text>'%(W//2,lab))
    s.append('<text x="%d" y="93" font-size="12" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#0a1a6a">%s</text>'%(W//2,(who if slot else 'gold: the magic numbers · red: your chain 13, 26, 27, 52, 54 (208 and 216 lie past 126 in mass)')))
    s.append('</svg>'); return ''.join(s)
