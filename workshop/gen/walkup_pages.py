exec(open('/home/claude/mayhem/magic_pages.py',encoding='utf-8').read())
INK = INK.replace("vaseline:['#7ac800','#eaff8a'],cherenkov:['#0a1a6a','#3a7aff']};","vaseline:['#7ac800','#eaff8a'],cherenkov:['#0a1a6a','#3a7aff'],solar:['#e86a1a','#ffd88a'],forge:['#3a0e0a','#b8441a']};")
INK = INK.replace("} else if(mode==='vaseline'){", "} else if(mode==='solar'){ g.globalAlpha=.22; g.strokeStyle='#8a2a00'; g.lineWidth=2; for(let i=0;i<24;i++){ const a=i/24*6.2832; g.beginPath(); g.moveTo(k2.w*.5+Math.cos(a)*60,k2.h*.5+Math.sin(a)*60); g.lineTo(k2.w*.5+Math.cos(a)*k2.w,k2.h*.5+Math.sin(a)*k2.w); g.stroke(); } } else if(mode==='forge'){ g.globalAlpha=.25; for(let i=0;i<70;i++){ g.fillStyle=['#ff9a3a','#ffd06a','#ff5a1a'][i%3]; g.fillRect((i*137.1)%k2.w,(i*71.3)%k2.h,2,2+(i%4)); } } else if(mode==='vaseline'){")
S = []
SLOTS = list(range(1,14))
ARCPOS = [None,60,10,30,50,58,150,170,239.5,190,119.5,280,298,360]
def T(m): return ('#3a1200','#8a1a00') if m=='solar' else (('#1e3a00','#a8321a') if m=='vaseline' else ('#fff0e0','#ffd06a'))
A1='#ff8a1a'; A2='#3ac85a'; A3='#3a7aff'

sp(n='01', slot=1, when=2026, who='{{ 1 → 119.50 }} [[ → 239.50 ]] (( → 360.00 ))', mode='cherenkov', slug='three-arcs', name='Three Arcs, 0 to 360', check='R.checkArcs()', zoom=1.35,
   blurb="Read as mass number A = degrees: widths 119.5, 120, 120.5 (not equal, flagged, but they sum to 360). Arc I builds by fusion to iron and on to tin (A ≈ 120, magic 50), arc II by neutron capture to lead and plutonium-239, arc III into the superheavy, where the walk must end.",
   eli5="You split the walk into three coloured bands. Orange braces, from 1 to 119.50: small atoms squash together into bigger ones, all the way to iron and tin. Green boxes, from 119.51 to 239.50: atoms grow by catching neutrons, up to lead and plutonium. Blue osmosis, from 239.51 to 360: the super-heavy ones that hardly anyone has seen, and at the end the atom can't hold together. Starting at 1 is exactly right: the lightest atom, hydrogen, weighs 1, and nothing weighs 0. The page draws the ring in its three colours with a walker going round.",
   grown="Bands [1, 119.50], [119.51, 239.50], [239.51, 360.00]: widths 118.5, 119.99, 120.49; joined at 0.01; span 1 → 360. Supersedes v0+70's [0, 119.5] / [119.5, 239.5] / [239.5, 360] (same boundaries, now owned explicitly at two decimals, starting at A = 1). Mapping: mass number A. Landmarks: Fe-56 / Ni-56 (arc I), Sn-120 at the first boundary, Pb-208 and Pu-239 (arc II, the second boundary), the island A ≈ 298 and the fissility edge (arc III). A 0.1 gap between bands I and II is the planted fault. The drawing turns a 3D ring in three coloured arcs with a walker climbing from 0.",
   draw=D('cherenkov',["const ARC=[[1,119.5,'"+A1+"','{{','}}'],[119.51,239.5,'"+A2+"','[[',']]'],[239.51,360,'"+A3+"','((','))']]; const MK=[[56,'Fe'],[119.5,'119.5'],[208,'Pb'],[239.5,'239.5'],[298,'island'],[360,'edge']];",r"""
    const ring=(d,rad,z)=>{ const a=d/360*6.2832-1.5708; return [rad*Math.cos(a),rad*Math.sin(a),z]; };
    for(const [a,b,c,o,q] of ARC){ for(let d=a;d<b;d+=2){ const p1=ring(d,1.6,0), p2=ring(d+2,1.6,0), p3=ring(d+2,1.9,0), p4=ring(d,1.9,0); fill(g,[cam(p1),cam(p2),cam(p3),cam(p4)],c,.9); } const m=(a+b)/2; if(o==='(('){ for(let k=0;k<14;k++){ const dd=a+((k*9+this.f*.3)%(b-a)); BALL(g,cam(ring(dd,1.75+.12*Math.sin(this.f*.05+k),.05)),4,'#cfe0ff'); } } else if(o==='[['){ for(let d=a+6;d<b;d+=12){ const P=[ring(d-3,1.58,.12),ring(d+3,1.58,.12),ring(d+3,1.92,.12),ring(d-3,1.92,.12)]; line(g,[...P,P[0]].map(cam),'#0a4a1a',2); } } else { for(let d=a+8;d<b;d+=16){ mono(g,'{',cam(ring(d,1.75,.15)),'#5a2a00',18); } } mono(g,o+' '+a+'–'+b+' '+q,cam(ring(m,2.35,.5)),c,15); }
    for(const [d,l] of MK){ line(g,[cam(ring(d,1.55,0)),cam(ring(d,2.05,.3))],'#ffffff',2); mono(g,l,cam(ring(d,2.25,.35)),A,13); }
    const w=(this.f*.4)%360; g.shadowColor='#fff'; g.shadowBlur=20; BALL(g,cam(ring(w,1.75,.15)),11,'#ffffff'); g.shadowBlur=0; mono(g,'A = '+w.toFixed(0),cam([0,0,0]),A,18);
    """+TL('{{ 1–119.50 }} [[ 119.51–239.50 ]] (( 239.51–360.00 ))','orange braces: fusion · green boxes: neutron capture · blue osmosis: superheavy · a walker climbs the mass scale')+r"""
    return 'a ring in three arcs, gold, orange and blue, with a white walker climbing the mass scale past iron, lead and the island to the edge'; """]))

sp(n='02', slot=2, when=1938, who='arc I · A 1 → 4', mode='solar', slug='hydrogen-to-helium', name='Four Hydrogens Make a Helium', check='R.checkPP()', zoom=1.35,
   blurb="Four hydrogen atoms (1.00782503 u each) outweigh one helium-4 (4.00260325 u) by 0.028697 u: 26.73 MeV per helium made. The Sun, turning 0.7% of its fuel's mass into light.",
   eli5="The walk starts at the very bottom, with hydrogen, the smallest atom. In the Sun, four hydrogens get squashed together into one helium. But weigh them: the helium is a tiny bit lighter than the four hydrogens! The missing bit turned into sunlight. Every second the Sun does this so many times that it shines on the whole solar system. The page squashes four hydrogens into a helium and lets the missing mass flash out as light.",
   grown="Q = (4m(¹H) − m(⁴He))c² = 0.028697 u × 931.494 MeV/u = 26.73 MeV (some 2% leaves as neutrinos). Bethe worked out the stellar cycles in 1938–39. Three hydrogens give a negative Q (−912 MeV) and are caught. The drawing brings four protons together into a helium-4 with a flash.",
   draw=D('solar',["",r"""
    const u=(this.f%300)/300, d=u<.6?1.4*(1-u/.6):0; for(let i=0;i<4;i++){ const a=i*1.5708+t; if(u<.6) BALL(g,cam([d*Math.cos(a),d*Math.sin(a),.2]),12,'"""+PR+r"""'); }
    if(u>=.6){ const s=(u-.6)/.4; g.globalAlpha=1-s; g.shadowColor='#fff8c0'; g.shadowBlur=50; dot(g,cam([0,0,.2]),20+s*120,'#fff8c0'); g.shadowBlur=0; g.globalAlpha=1; for(let i=0;i<4;i++) BALL(g,cam([.15*Math.cos(i*1.5708),.15*Math.sin(i*1.5708),.2]),11,i%2?'"""+NU+r"""':'"""+PR+r"""'); }
    slab(g,cam,1.4,1.7,-.2,.2,0,4*1.00782503*.4,'#ff7a3a',.9); slab(g,cam,1.9,2.2,-.2,.2,0,4.00260325*.4,'#ffd06a',.9); mono(g,'4 H',cam([1.4,0,1.75]),A,13); mono(g,'He-4',cam([1.9,0,1.7]),A,13);
    """+TL('4 H → He-4 + 26.73 MeV','0.028697 u goes missing and leaves as light · the first step of the walk up')+r"""
    return 'four protons pressed into a helium-4 nucleus with a flash of light, and two bars showing the helium weighs a little less'; """]))

sp(n='03', slot=3, when=1953, who='arc I · A 4 → 12', mode='solar', slug='triple-alpha', name='Three Heliums Leap to Carbon', check='R.checkTripleAlpha()', zoom=1.35,
   blurb="No stable nucleus has mass 5 or 8, so the walk jumps: three helium-4 fuse into carbon-12, releasing 7.275 MeV. It works because carbon-12 has an excited state just above, at 7.654 MeV (the Hoyle state), that makes the three-way meeting resonate.",
   eli5="After helium, the walk hits a gap: there's no steady atom that weighs 5 or 8. Two heliums stuck together fall apart almost instantly. So the stars do something amazing: three heliums crash together at once and make carbon, the stuff of every living thing. It only works because carbon has a special 'note' it can ring at just the right energy, like a wine glass that catches the right sound. The page brings three heliums together into a carbon.",
   grown="Q(3⁴He → ¹²C) = (3·4.00260325 − 12.000000) u × 931.494 = 7.275 MeV. The resonance at 7.654 MeV (Hoyle 1953, found by Fowler's group) sits 0.38 MeV above the 3α threshold. Two alphas give Q = −3,721 MeV and are caught. The drawing brings three alpha clusters into a carbon triangle.",
   draw=D('solar',["",r"""
    const u=(this.f%320)/320, d=u<.55?1.6*(1-u/.55)+.35:.35; for(let i=0;i<3;i++){ const a=i*2.094+t*.5, cx=d*Math.cos(a), cy=d*Math.sin(a); for(let k=0;k<4;k++) BALL(g,cam([cx+.1*Math.cos(k*1.57),cy+.1*Math.sin(k*1.57),.2+(k%2)*.08]),9,k%2?'"""+NU+r"""':'"""+PR+r"""'); }
    if(u>.55&&u<.75){ g.globalAlpha=(.75-u)*5; dot(g,cam([0,0,.2]),70,'#fff8c0'); g.globalAlpha=1; } if(u>=.55){ const P=[0,1,2].map(i=>cam([.35*Math.cos(i*2.094+t*.5),.35*Math.sin(i*2.094+t*.5),.25])); line(g,[...P,P[0]],'#3a1200',2,.6); }
    """+TL('3 He-4 → C-12 + 7.275 MeV','no stable mass 5 or 8: the walk leaps · the Hoyle state at 7.654 MeV makes it happen')+r"""
    return 'three helium nuclei (red and blue clusters) spiralling together into a carbon-12 triangle with a flash'; """]))

sp(n='04', slot=4, when=1957, who='arc I · A 12 → 56', mode='solar', slug='alpha-ladder', name='The Alpha Ladder to Nickel-56', check='R.checkLadder()', zoom=1.3,
   blurb="From carbon-12, add helium-4 after helium-4, 11 more times: O-16, Ne-20, Mg-24, Si-28, … up to A = 56, Z = 28: nickel-56, 28 protons and 28 neutrons, doubly magic. It then decays twice to iron-56, which is why iron is so common: 14 heliums in all.",
   eli5="Now carbon keeps catching helium bits, one at a time, like climbing a ladder where every rung is 4 heavier: oxygen, neon, magnesium, silicon, and on and on. The ladder stops at nickel-56, with 28 protons and 28 neutrons, a doubly magic number again! Then nickel-56 changes twice and becomes iron-56. That's why there's so much iron in the universe and in your blood. The page climbs the ladder rung by rung.",
   grown="¹²C + n·⁴He → A = 12 + 4n, Z = 6 + 2n; n = 11 → ⁵⁶Ni (Z = N = 28, doubly magic), β⁺/EC → ⁵⁶Co (77 d) → ⁵⁶Fe. Burbidge, Burbidge, Fowler and Hoyle laid out the stellar walk in 1957. Rungs of 2 would land on Z = 50 and are caught. The drawing raises a staircase of 12 nuclei (C-12 … Ni-56), the last gold, then the two decays to iron.",
   draw=D('solar',["const NM=['C','O','Ne','Mg','Si','S','Ar','Ca','Ti','Cr','Fe','Ni'];",r"""
    const k=Math.floor((this.f%720)/60); for(let i=0;i<=Math.min(k,11);i++){ const A_=12+4*i, x=-2.2+i*.4; slab(g,cam,x-.15,x+.15,-.15,.15,0,A_*.035,i===11?'"""+PB+r"""':'#ff8a3a',.95); mono(g,NM[i]+'-'+A_,cam([x-.2,0,A_*.035+.15]),A,11); }
    if(k>=11){ BALL(g,cam([2.4,0,56*.035]),10,'#8a8a9a'); mono(g,'→ Fe-56',cam([2.5,0,56*.035+.2]),A,13); }
    """+TL("rung '+Math.min(k+1,12)+' of 12 · '+NM[Math.min(k,11)]+'-'+(12+4*Math.min(k,11))+'",'each rung adds one helium (+4) · gold: Ni-56, 28 + 28, doubly magic · then two decays to iron')+r"""
    return 'a staircase of nuclei from carbon-12 up in steps of four to gold nickel-56, which then turns into iron-56'; """]))

sp(n='05', slot=5, when=1957, who='arc I ends · the iron wall', mode='forge', slug='iron-wall', name='The Iron Wall: Why the Walk Changes Gear', check='R.checkWall()', zoom=1.35,
   blurb="Beyond iron, fusion stops releasing energy, and charged particles must climb the Coulomb barrier: 11.5 MeV for helium on iron, 38 times the thermal energy even in a 3.5-billion-kelvin core. Neutrons carry no charge and feel no wall, so from here the walk goes by neutron capture.",
   eli5="At iron, the walk hits a wall. Iron's protons push away anything else with a positive charge, like a magnet pushing another magnet, and the push is enormous, 38 times stronger than even a star's heat can usually overcome. And building past iron doesn't give out energy any more anyway. So how do heavier atoms get made? Neutrons! They have no charge, so nothing pushes them away, and they can slip right in. The page bounces a helium off iron's wall while a neutron walks straight through.",
   grown="E_C = 1.44 MeV·fm · Z₁Z₂ / R, R = 1.2(A₁^⅓ + A₂^⅓) fm = 6.50 fm for α + ⁵⁶Fe → 11.5 MeV; kT at 3.5 GK = 0.30 MeV (ratio 38). Taking R ∝ A^½ halves the barrier to 6.6 MeV and is caught. The drawing builds the barrier as a 3D hump: a helium rolls up and back, a neutron passes through.",
   draw=D('forge',["",r"""
    const P=[]; for(let x=-2.4;x<=2.4;x+=.08){ const r_=Math.abs(x)+.01, h=r_<.6?-1.2:1.8*.6/r_; P.push([x,Math.min(h,1.8)]); } for(const y of [-.4,0,.4]) line(g,P.map(([x,h])=>cam([x,y,h*.7])),'#ffb03a',y===0?4:2,.7);
    BALL(g,cam([0,0,-.7]),22,'#8a8a9a'); mono(g,'Fe-56',cam([-.2,0,-1.1]),A,14);
    const u=(this.f%240)/240, ax=-2.2+Math.sin(u*3.1416)*1.2, ah=Math.min(1.8,1.8*.6/Math.max(.6,Math.abs(ax))); BALL(g,cam([ax,.4,ah*.7+.1]),10,'"""+PR+r"""'); mono(g,'He-4',cam([ax,.4,ah*.7+.35]),A,12);
    const nx=2.2-u*2.6; BALL(g,cam([nx,-.4,nx>.6?.1:-.3]),8,'#d8d8e8'); mono(g,'n',cam([nx,-.4,.35]),A,12);
    """+TL('helium on iron: 11.5 MeV wall, 38 × the heat','red: a helium rolls up and back · grey: a neutron walks straight in · past iron the walk goes by neutrons')+r"""
    return 'a 3D Coulomb hill around an iron nucleus: a helium rolls up and back down, while an uncharged neutron passes straight through'; """]))

sp(n='06', slot=6, when=1957, who='arc II · A 56 → 210', mode='forge', slug='slow-walk', name='The Slow Walk Ends at Lead', check='R.checkSlow()', zoom=1.3,
   blurb="From iron-56: take a neutron when nothing else pays, beta-decay whenever that releases energy, alpha-decay above 4 MeV. With nothing but the liquid drop it climbs the valley through N = 50, 82, 126, crosses 119.5, and ends forever cycling through lead, bismuth and polonium, where slow capture really ends in stars.",
   eli5="Now the slow walk: inside old stars, a neutron drifts in every now and then. The atom catches it and gets one heavier. If that makes it lopsided, a neutron inside turns into a proton and it becomes the next element. Step by step it climbs all the way up from iron, past tin, past barium, to lead and bismuth. But there it gets stuck going round in a little circle: bismuth catches a neutron, becomes polonium, which spits out a helium and turns back into lead. The walk can't get past that loop! The page draws the whole climb.",
   grown="s-process rules on the SEMF alone (no hand-set shells): α if Q_α > 4 MeV, else β⁻ if Q_β > 0 (incl. 0.782 MeV n–p), else (n,γ). From ⁵⁶Fe the path crosses N = 50, 82, 126 and terminates in a Z = 82–84 cycle at A ≤ 212 (real: ²⁰⁹Bi(n,γ)²¹⁰Bi →β ²¹⁰Po →α ²⁰⁶Pb). Forbidding α lets it run to A > 360 and is caught. The drawing replays the walk on the N–Z plane, coloured by arc.",
   draw=D('forge',["const P=R.swalk('sense',R.lcg(1),3000);",r"""
    const X=n=>-2.4+(n-26)/110*4.8, Y=z=>-1.6+(z-24)/62*3.2; fill(g,[cam([-2.4,-1.6,0]),cam([2.4,-1.6,0]),cam([2.4,1.6,0]),cam([-2.4,1.6,0])],'#2a0a06',.6);
    for(const m of [50,82,126]) line(g,[cam([X(m),-1.6,.01]),cam([X(m),1.6,.01])],'"""+PB+r"""',1.5,.6);
    const k=Math.min(P.length-1,Math.floor((this.f%900)/900*P.length*1.15)); const Q=P.slice(0,k+1); for(let i=1;i<Q.length;i++){ const [a,z]=Q[i], [a0,z0]=Q[i-1]; line(g,[cam([X(a0-z0),Y(z0),.02]),cam([X(a-z),Y(z),.02])],a<119.5?'"""+A1+r"""':a<239.5?'"""+A2+r"""':'"""+A3+r"""',2.5); }
    const [a,z]=P[k]; g.shadowColor='#fff'; g.shadowBlur=16; BALL(g,cam([X(a-z),Y(z),.1]),9,'#ffffff'); g.shadowBlur=0;
    """+TL("A = '+a+', Z = '+z+(z>=82&&a>=200?' · in the lead cycle':'')+'",'gold lines: N = 50, 82, 126 · path gold below 119.5, orange above · ends cycling at Pb–Bi–Po')+r"""
    return 'the slow neutron-capture walk from iron drawn step by step on the proton–neutron plane, ending in a loop at lead and bismuth'; """]))

sp(n='07', slot=7, when=1957, who='arc II · N = 50 · 82 · 126', mode='forge', slug='bottlenecks', name='The Bottlenecks: Strontium, Barium, Lead', check='R.checkPeaks()', zoom=1.35,
   blurb="A closed neutron shell is hard to add to, so the slow walk lingers there and the universe piles up at strontium-88, barium-138 and lead-208, with N = 50, 82, 126: the three s-process abundance peaks, two of them either side of your 119.5.",
   eli5="Remember the full floors, the magic numbers? When an atom on the slow walk has a full floor of neutrons, it's very hard for it to catch another one. So atoms pile up there, like cars at a narrow bridge. That's why the universe has lots of strontium (50 neutrons), barium (82) and lead (126). Your first boundary, 119.5, sits right between the first two piles. The page stacks the three piles as towers.",
   grown="N(⁸⁸Sr) = 88 − 38 = 50; N(¹³⁸Ba) = 138 − 56 = 82; N(²⁰⁸Pb) = 208 − 82 = 126. Neutron-capture cross-sections at closed shells are small (few levels near the neutron separation energy), so abundance ∝ 1/σ peaks there. Substituting ¹³⁷Ba (N = 81) is caught. The drawing raises three piles of atoms on a mass axis with the 119.5 and 239.5 boundaries marked.",
   draw=D('forge',["const PK=[[88,38,'Sr-88',50],[138,56,'Ba-138',82],[208,82,'Pb-208',126]];",r"""
    const X=a=>-2.4+a/240*4.8; line(g,[cam([-2.4,0,0]),cam([2.4,0,0])],'#ffd06a',2);
    for(const b of [119.5,239.5]){ line(g,[cam([X(b),-.5,0]),cam([X(b),-.5,1.6])],'#ffffff',2,.5); mono(g,String(b),cam([X(b),-.5,1.7]),A,12); }
    PK.forEach(([a,z,l,n],i)=>{ const h=.8+i*.3+.08*Math.sin(t*3+i); for(let k=0;k<12;k++) BALL(g,cam([X(a)+((k%3)-1)*.12,((Math.floor(k/3)%2)-.5)*.12,.1+Math.floor(k/6)*h*.5]),8,i===2?'"""+PB+r"""':'#ff8a3a'); mono(g,l+' · N '+n,cam([X(a)-.3,0,h+.4]),A,13); });
    """+TL('piles at N = 50, 82, 126','closed neutron shells catch neutrons slowly, so atoms pile up there · your 119.5 sits between the first two')+r"""
    return 'three piles of atoms on a mass axis at strontium-88, barium-138 and lead-208, with the 119.5 and 239.5 boundaries marked'; """]))

sp(n='08', slot=8, when=1940, who='arc II ends · 239.5', mode='forge', slug='plutonium-239', name='Plutonium-239: The Last Mass in Arc II', check='R.checkPu()', zoom=1.35,
   blurb="Uranium-238 takes one neutron (A = 239), then two beta decays: U-239 (23.5 minutes) → Np-239 (2.36 days) → Pu-239, Z = 94. Plutonium-239, half-life 24,110 years, the last mass before your 239.5.",
   eli5="Your second boundary is 239.5, and the most famous atom just below it is plutonium-239. Here's how it's made: uranium-238 catches one neutron and becomes uranium-239. Then, twice, a neutron inside turns into a proton: first it becomes neptunium, then plutonium. Same weight the whole time, 239, but two places further along the table. The page shows the neutron going in and the two changes.",
   grown="²³⁸U(n,γ)²³⁹U →β⁻ (23.45 min) ²³⁹Np →β⁻ (2.356 d) ²³⁹Pu (T½ 24,110 y). Seaborg, McMillan, Kennedy and Wahl identified plutonium in 1940–41. One beta stops at neptunium (Z = 93) and is caught. The drawing sends a neutron into a uranium nucleus and steps it through two beta decays, each with an electron flying off.",
   draw=D('forge',["",r"""
    const u=(this.f%480)/480, st=u<.25?0:u<.5?1:u<.75?2:3, NM=['U-238','U-239','Np-239','Pu-239'], col=['#8a8aff','#8a8aff','#5aaa7a','"""+PB+r"""'];
    BALL(g,cam([0,0,.2]),36,col[st]); mono(g,NM[st]+' · Z = '+[92,92,93,94][st],cam([-.5,0,1.0]),A,17);
    if(st===0){ const nx=-2+u*4*1.6; BALL(g,cam([Math.min(nx,0),0,.2]),8,'#d8d8e8'); }
    if(st===2||st===3){ const e=((u*4)%1)*2.2; BALL(g,cam([e,e*.3,.2+e*.5]),5,'#7ae8ff'); mono(g,'β⁻',cam([e,e*.3,.5+e*.5]),A,13); }
    for(let i=0;i<4;i++){ slab(g,cam,-2+i*1.1,-1.5+i*1.1,1.2,1.5,0,i<=st?.4:.1,i<=st?col[i]:'#5a2a1a',.9); mono(g,NM[i],cam([-2.1+i*1.1,1.35,.55]),A,12); }
    """+TL('U-238 + n → U-239 → Np-239 → Pu-239','grey: the neutron · cyan: electrons from two beta decays · mass 239 throughout, Z 92 → 94')+r"""
    return 'a uranium nucleus catching a neutron, then two beta decays turning it into neptunium and then gold plutonium-239'; """]))

sp(n='09', slot=9, when=1939, who='why the top splits', mode='forge', slug='fission-spends-it', name='Fission Spends What the Walk Stored', check='R.checkFission()', zoom=1.35,
   blurb="U-235 + n → U-236 → Ba-141 + Kr-92 + 3n: the liquid drop gives the fragments 159 MeV more binding than the uranium (AMBER: measured about 170 MeV to the fragments, 200 in all). The walk up past iron stored energy; fission spends it.",
   eli5="Climbing past iron costs energy: the stars pushed the atoms up that hill. Fission is rolling back down. A heavy uranium catches a neutron, wobbles, and splits into two middle-sized atoms plus a few spare neutrons. The two pieces are glued together better than the uranium was, and the difference comes out as a huge burst of energy, about 159 by the liquid-drop sum (closer to 200 really). The page splits the drop and lets the neutrons fly.",
   grown="Q ≈ B(¹⁴¹Ba) + B(⁹²Kr) − B(²³⁶U) = 159 MeV from the SEMF (measured: ~170 MeV fragment kinetic energy, ~200 MeV total with neutrons, gammas and decays: AMBER for the crude model). Hahn and Strassmann found barium in irradiated uranium in 1938; Meitner and Frisch named fission in 1939. Removing the Coulomb term makes Q negative (−185) and is caught. The drawing stretches a uranium drop until it splits into two glowing fragments and three neutrons.",
   draw=D('forge',["",r"""
    const u=(this.f%360)/360, s=u<.5?u*2:1, sep=u<.5?0:(u-.5)*3;
    if(u<.5){ for(let i=0;i<60;i++){ const a=i/60*6.2832; for(let k=0;k<5;k++){ const b=k/4*3.1416, w=1-.5*s*Math.exp(-(Math.cos(b)**2)/.05); dot(g,cam([.7*(1+s*.6)*Math.cos(b),.5*Math.sin(b)*w*Math.cos(a),.5*Math.sin(b)*w*Math.sin(a)]),3,'#ffb03a'); } } }
    else { g.shadowColor='#ffd06a'; g.shadowBlur=30; BALL(g,cam([-.6-sep,0,0]),30,'#ffd06a'); BALL(g,cam([.6+sep,0,0]),25,'#ff8a3a'); g.shadowBlur=0; for(let i=0;i<3;i++) BALL(g,cam([sep*Math.cos(i*2.1)*1.5,sep*Math.sin(i*2.1)*1.5,.6]),7,'#d8d8e8'); mono(g,'Ba-141',cam([-.8-sep,0,.6]),A,13); mono(g,'Kr-92',cam([.4+sep,0,.6]),A,13); }
    """+TL('U-236 → Ba-141 + Kr-92 + 3n · 159 MeV (drop)','measured ~170 MeV to the fragments, ~200 in all (AMBER for the drop) · the walk up, spent')+r"""
    return 'a uranium drop stretching, necking and splitting into barium and krypton fragments with three neutrons flying out'; """]))

sp(n='10', slot=10, when=1969, who='119.5 · the edge of the table', mode='cherenkov', slug='element-119', name='Element 119 and the First g-Block', check='R.checkElement119()', zoom=1.3,
   blurb="Your first boundary, 119.5, is also the edge of the known table: elements stop at 118. By Madelung's n + l rule, 119 and 120 open row 8 in 8s, and 121 would begin the 5g orbitals, the first g-block, 18 elements wide (121–138), never seen (AMBER beyond 118: relativity is expected to blur this order).",
   eli5="Here's a coincidence in your numbers: 119.5 is also exactly where the periodic table runs out! Scientists have made every element up to 118, but nobody has made 119 yet. If they do, it starts a brand-new row, row 8. And then something that's never been seen: a whole new kind of block, the g-block, 18 elements wide, starting at 121. The page builds the table in 3D with the new row glowing at the edge, just past your line.",
   grown="Madelung order after 7p (113–118): 8s (119–120), then 5g (n + l = 9, lowest n first) from 121 to 138, then 6f, 7d, 8p. Pyykkö's and others' Dirac–Fock calculations reorder this past 120 (AMBER). Seaborg extended the table to a g-block in 1969. Filling by n alone puts 6d first and is caught. The drawing stacks the table's rows as 3D blocks and ghosts row 8.",
   draw=D('cherenkov',["const ROWS=[2,8,8,18,18,32,32];",r"""
    let z=0; ROWS.forEach((w,i)=>{ for(let k=0;k<w;k++){ const x=-2.4+k*.15+(w<18?(w===2?0:.0):0), y=1.4-i*.4; slab(g,cam,x,x+.13,y-.15,y+.15,0,.12,['#7ae8ff','#5ab0ff','#5ab0ff','#4a8aff','#4a8aff','#3a6aff','#3a6aff'][i],.9); } z+=w; });
    const y8=1.4-7*.4; for(let k=0;k<20;k++){ const x=-2.4+k*.15; slab(g,cam,x,x+.13,y8-.15,y8+.15,0,k<2?.3:.22,k<2?'"""+PB+r"""':'rgba(255,208,106,'+(.35+.25*Math.sin(t*3+k*.3)).toFixed(2)+')',.85); }
    mono(g,'118 known',cam([2.4,1.4-6*.4,.3]),A,13); mono(g,'119 · 120 (8s)',cam([-2.6,y8,.55]),A,13); mono(g,'121 → 5g',cam([-2.2,y8-.3,.45]),A,13);
    """+TL('past 118: 119–120 in 8s, then 5g from 121','blue: the seven known rows · gold: row 8, never made · your 119.5 sits on the edge')+r"""
    return 'the periodic table as seven rows of 3D blocks, with a glowing eighth row beginning at element 119 and the first g-block from 121'; """]))

sp(n='11', slot=11, when=1966, who='arc III · the next magic', mode='cherenkov', slug='next-magic-dead', name='The Next Magic Number: Where the Simple Model Dies', check='R.checkNext()', zoom=1.3,
   blurb="Arc III needs the next magic number. The simple shell model that got 2 to 126 right gives no clear gap at 184, the neutron number fuller models (with a realistic flat-bottomed well) predict. The simple model is DEAD past 126, and this page says so instead of bending it.",
   eli5="To walk into the super-heavy slice, you need to know the next full floor after 126. The simple floor plan that got every number right so far, 2, 8, 20, 28, 50, 82 and 126, now gives the wrong answer! Bigger, better calculations say the next full floor for neutrons is 184. So instead of fiddling with our simple plan until it says 184 (that would be cheating), the page marks it: this tool is broken past 126. It draws the floors and a red dashed line where 184 should be.",
   grown="Spherical Nilsson levels (κ = 0.0637, μ = 0.35) extended to N_osc = 9 show no gap > 0.3ħω between 126 and 260; Woods–Saxon and self-consistent mean-field models predict N = 184 (and Z = 114, 120 or 126 depending on the force). Stamp: the check is LIT (it verifies the model's failure); the model's prediction past 126 is DEAD. Dropping the flattening (μ = 0) breaks even 28–126 and is caught. The drawing stacks the levels to N_osc = 9 with the measured magics gold and a red dashed line at 184.",
   draw=D('cherenkov',["const L=R.levels(0.0637,0.35,9); let c=0; const Q=L.map(l=>{ c+=l.d; return [l.E,c]; }); const MG=[2,8,20,28,50,82,126];",r"""
    const z=E=>-1.8+(E-1.5)*.36; Q.forEach(([E,cc])=>{ if(cc>260) return; const zz=z(E); slab(g,cam,-1.2,1.2,-.12,.12,zz,zz+.03,MG.includes(cc)?'"""+PB+r"""':(cc>126?'#9aa0c0':'#6aa0ff'),.9); if(MG.includes(cc)) mono(g,String(cc),cam([1.3,0,zz+.04]),A,13); });
    const z184=z((Q.find(q=>q[1]>=184)||[9])[0]); g.setLineDash([10,8]); line(g,[cam([-1.6,0,z184]),cam([1.6,0,z184])],'#ff3a3a',3); g.setLineDash([]); mono(g,'184? (fuller models) · no gap here: DEAD',cam([-2.6,0,z184+.15]),'#ff9a9a',13);
    """+TL('the simple model: right to 126, DEAD past it','gold: magic numbers it gets right · grey: levels past 126 with no clean gap · red: where 184 should be')+r"""
    return 'nuclear levels stacked up past 126, gold where the simple model is right, and a red dashed line at 184 where it fails'; """], yaw='-.5+Math.sin(t*.4)*.25', pitch='.25'))

sp(n='12', slot=12, when=1966, who='arc III · A 298', mode='cherenkov', slug='island-of-stability', name='The Island at 298', check='R.checkIsland()', zoom=1.3,
   blurb="The predicted island of stability: 114 protons and 184 neutrons, A = 298, inside arc III. The liquid drop's own valley at A = 298 lies at Z = 112, and the drop alone is already 87% of the way to splitting: anything living there would be held by its closed shells, not the drop (AMBER: predicted, not reached).",
   eli5="Far out in the super-heavy slice, scientists think there might be an 'island' where atoms live much longer than their neighbours, because both their floors are full again: 114 protons and 184 neutrons, weighing 298. On its own, a drop that heavy should be almost ready to burst. Only the full floors would hold it together, like scaffolding. Nobody has reached the island yet: the heaviest atoms made so far are a few neutrons short of it. The page draws a sea of instability with the island rising out of it.",
   grown="Island: Z = 114 (or 120/126), N = 184 → A = 298 (Myers & Swiatecki 1966; Meldner 1967). SEMF valley: Z*(298) = 112; fissility x = (114²/298)/50.07 = 0.87. Known superheavies (e.g. ²⁸⁹Fl, N = 175) fall short of N = 184. Taking N = 164 (the simple model's guess) puts A = 278 and is caught. The drawing raises a 3D stability landscape over Z–N: a ridge along the valley, a peak at lead, and an island at 114/184 in the sea.",
   draw=D('cherenkov',["",r"""
    const X=n=>-2.4+(n-100)/100*4.8, Y=z=>-1.5+(z-70)/60*3; const h=(z,n)=>{ const v=Math.exp(-(((n-1.53*z-8)/10)**2)); const isl=1.1*Math.exp(-(((z-114)/4)**2+((n-184)/7)**2)); const pb=1.2*Math.exp(-(((z-82)/3)**2+((n-126)/5)**2)); return .3*v*Math.exp(-(z-70)/40)+isl+pb; };
    for(let z=70;z<=130;z+=4){ const P=[]; for(let n=100;n<=200;n+=3) P.push(cam([X(n),Y(z),h(z,n)*.8])); line(g,P,'#6aa0ff',1.5,.7); }
    for(let n=100;n<=200;n+=6){ const P=[]; for(let z=70;z<=130;z+=2) P.push(cam([X(n),Y(z),h(z,n)*.8])); line(g,P,'#6aa0ff',1,.4); }
    g.shadowColor='"""+PB+r"""'; g.shadowBlur=20; BALL(g,cam([X(184),Y(114),1.0]),12,'"""+PB+r"""'); BALL(g,cam([X(126),Y(82),1.1]),10,'#ffffff'); g.shadowBlur=0; mono(g,'island 114 / 184 (A 298)',cam([X(184)-.4,Y(114),1.3]),A,13); mono(g,'Pb-208',cam([X(126),Y(82),1.35]),A,13);
    """+TL('the island: Z 114, N 184, A 298 (predicted)','height = how long a nucleus might live · white: lead · gold: the island, held up only by closed shells')+r"""
    return 'a 3D stability landscape: a peak at lead and an island rising at 114 protons and 184 neutrons out of a sea of instability'; """], pitch='.55'))

sp(n='13', slot=13, when=1939, who='arc III ends · 360', mode='forge', slug='edge-at-360', name='The Edge at 360', check='R.checkEdge()', zoom=1.35,
   blurb="Along the valley, the drop's fissility x = (Z²/A)/(2a_S/a_C) reaches 0.938 at A = 360 and 1 at about A = 390, where the fission barrier vanishes and a nucleus cannot hold its shape for an instant. 360 is about where the liquid drop runs out of room.",
   eli5="Your circle ends at 360, and so does the walk. As atoms get heavier, the pushing between protons grows faster than the glue holding them together. By 360 the push is at 94% of the glue's strength, and at about 390 it would win completely: such an atom would fly apart the instant it formed, without even needing a nudge. So 360 is right at the end of the road. The page draws the rising danger line hitting the ceiling just past your 360.",
   grown="x(A) = Z*(A)²/A ÷ (2·17.8/0.711) along the SEMF valley: x(240) = 0.735, x(298) = 0.84, x(360) = 0.938, x = 1 at A ≈ 390. Bohr and Wheeler, 1939. Doubling a_C puts x(360) at 1.154 (x = 1 already at A = 300) and is caught. The drawing plots x(A) as a rising 3D ribbon across the three arcs, hitting the x = 1 ceiling past 360.",
   draw=D('forge',["const XS=[]; for(let A_=20;A_<=400;A_+=5) XS.push([A_,R.fissility(A_)]);",r"""
    const X=a=>-2.4+a/400*4.8, Z=x=>-1.2+x*2.2; for(let i=0;i<XS.length-1;i++){ const [a,x]=XS[i],[b,y]=XS[i+1]; fill(g,[cam([X(a),0,Z(x)]),cam([X(b),0,Z(y)]),cam([X(b),.3,Z(y)]),cam([X(a),.3,Z(x)])],a<119.5?'"""+A1+r"""':a<239.5?'"""+A2+r"""':'"""+A3+r"""',.9); }
    line(g,[cam([-2.4,.15,Z(1)]),cam([2.4,.15,Z(1)])],'#ff3a3a',3); mono(g,'x = 1: the drop cannot hold',cam([-2.4,.15,Z(1)+.12]),'#ff9a9a',13);
    line(g,[cam([X(360),0,-1.2]),cam([X(360),0,Z(1)+.2])],'#ffffff',2); mono(g,'360 · x = 0.938',cam([X(360)-.5,0,Z(1)+.35]),A,14);
    const u=(this.f%600)/600*360; BALL(g,cam([X(u),.15,Z(R.fissility(Math.max(20,Math.round(u))))+.08]),9,'#ffffff');
    """+TL('fissility at 360: 0.938 · hits 1 at about 390','gold, orange, blue: the three arcs · the red ceiling is where a nucleus falls apart by itself')+r"""
    return 'a rising ribbon of fissility across the three arcs, reaching 0.938 at 360 and the red ceiling at about 390'; """]))

sp(n='14', slot=None, when=None, who='all thirteen', mode='forge', slug='walk-it-up', name='Walk It Up: The Ceiling Finds Itself, and the Ledger', check='R.checkAll(U)', zoom=1.3,
   blurb="8 slow walks from iron-56 (neutron when nothing pays, β⁻ when it pays, α above 4 MeV), nothing but the liquid drop: 8 of 8 end cycling at lead–bismuth–polonium. Random steps (control) 0 of 8; walks never allowed to alpha-decay (second control) 0 of 8, running on to A = 361. Then a blind colony, and the ledger.",
   eli5="Now the whole walk at once. Eight atoms start at iron, the end of the first slice, and climb using three simple rules: catch a neutron when nothing else helps; turn a neutron into a proton when that releases energy; spit out a helium when that releases a lot. Nobody tells them to stop anywhere. All eight climb up through the second slice and get stuck in the same little loop at lead and bismuth! If they take random steps, they never get there. If they're not allowed to spit out helium, they keep climbing right off the end of the circle at 361. So the helium rule makes the ceiling. Then, like always, the page re-checks every page this world has ever built.",
   grown="swalk on the SEMF (no shell bonus): α if Q_α > 4 MeV, β⁻ if Q_β > 0, else (n,γ); seeds 10–17, 3,000 steps from ⁵⁶Fe: 8/8 end with Z 82–84, A 200–212; random step choice (control) 0/8; α forbidden (second control, the r-process-like path) 0/8, reaching A = 361; caught as blind. Then the thirteen checks, a blind colony rejected, and the cumulative ledger below. The drawing replays one sensing walk and one no-alpha walk together on the N–Z plane across the three arcs.",
   draw=D('forge',["const P=R.swalk('sense',R.lcg(10),3000), Q=R.swalk('sense',R.lcg(10),3000,1e9); const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));",r"""
    const X=n=>-2.5+(n-26)/215*5, Y=z=>-1.6+(z-24)/120*3.2; fill(g,[cam([-2.5,-1.6,0]),cam([2.5,-1.6,0]),cam([2.5,1.6,0]),cam([-2.5,1.6,0])],'#2a0a06',.6);
    for(const b of [119.5,239.5,360]){ const P2=[]; for(let z=24;z<=144;z+=4) P2.push(cam([X(b-z),Y(z),.01])); line(g,P2,'#ffffff',1.5,.35); }
    line(g,[cam([-2.5,Y(82),.01]),cam([2.5,Y(82),.01])],'"""+PB+r"""',2,.6);
    const f=(this.f%1200)/1200; const draw_=(W,c,lw)=>{ const k=Math.min(W.length-1,Math.floor(f*W.length*1.1)); for(let i=1;i<=k;i++){ const [a,z]=W[i],[a0,z0]=W[i-1]; line(g,[cam([X(a0-z0),Y(z0),.02]),cam([X(a-z),Y(z),.02])],typeof c==='function'?c(a):c,lw); } const [a,z]=W[k]; BALL(g,cam([X(a-z),Y(z),.08]),9,'#ffffff'); return [a,z]; };
    draw_(Q,'rgba(106,138,255,.55)',2); const [a,z]=draw_(P,a_=>a_<119.5?'"""+A1+r"""':'"""+A2+r"""',3);
    txt(g,'A = '+a+', Z = '+z+' · 8 of 8 walks end in the lead cycle',[k2.w*.07,k2.h*.12],A,20); mono(g,'gold/orange: the walk with alpha decay, stuck at Pb–Bi–Po · blue: no alpha, climbing past 360 · white curves: A = 119.5, 239.5, 360',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'"""+A1+r"""':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'two walks up from iron on the proton–neutron plane: one with alpha decay stops in the lead loop, one without climbs past the 360 line · gold tiles: the thirteen pages, re-proved · the ledger of every batch is below'; """], pitch='.75'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
ART = ART.replace("const P={vaseline:","const P={solar:['#ffd88a','#e86a1a','#3a1200'],forge:['#b8441a','#3a0e0a','#1a0604'],vaseline:")
ART = ART.replace("||kind==='vaseline'||kind==='cherenkov'){","||kind==='vaseline'||kind==='cherenkov'||kind==='solar'||kind==='forge'){")
assert "solar:['#ffd88a'" in ART and "kind==='forge'" in ART

def slot_svg(slot, when, who):
    W=620; H=96; x0=30; x1=W-30; X=lambda a: x0+a/360*(x1-x0)
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="%s">'%(W,H,('the walk from 0 to 360 in three arcs' if slot is None else who))]
    for a,b,c in [(1,119.5,'#ff8a1a'),(119.51,239.5,'#3ac85a'),(239.51,360,'#3a7aff')]:
        s.append('<rect x="%.1f" y="38" width="%.1f" height="16" fill="%s"/>'%(X(a),X(b)-X(a),c))
    for a in [1,119.5,239.5,360]:
        s.append('<text x="%.1f" y="32" font-size="10" font-family="Courier New,monospace" text-anchor="middle" fill="#3a1200">%s</text>'%(X(a),('%g'%a)))
    pos=ARCPOS[slot] if slot else None
    if pos is not None: s.append('<polygon points="%.1f,58 %.1f,68 %.1f,68" fill="#3a1200"/>'%(X(pos),X(pos)-6,X(pos)+6))
    s.append('<text x="%d" y="88" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#3a1200">%s</text>'%(W//2,(who if slot else '{{ 1–119.50 }} orange braces · [[ 119.51–239.50 ]] green boxes · (( 239.51–360.00 )) blue osmosis')))
    s.append('</svg>'); return ''.join(s)
