exec(open('/home/claude/mayhem/walkup_pages.py',encoding='utf-8').read())
INK = INK.replace("solar:['#e86a1a','#ffd88a'],forge:['#3a0e0a','#b8441a']};","solar:['#e86a1a','#ffd88a'],forge:['#3a0e0a','#b8441a'],kilonova:['#24063a','#b02ab8'],aurum:['#c8961a','#fff2b8']};")
INK = INK.replace("} else if(mode==='solar'){", "} else if(mode==='kilonova'){ g.globalAlpha=.3; for(let i=0;i<90;i++){ g.fillStyle=['#ff7af0','#7ad8ff','#ffffff'][i%3]; g.beginPath(); g.arc((i*151.3)%k2.w,(i*83.7)%k2.h,1+(i%3),0,7); g.fill(); } g.strokeStyle='#ff9af0'; g.lineWidth=2; for(let i=1;i<6;i++){ g.beginPath(); g.ellipse(k2.w*.5,k2.h*.5,i*90,i*30,.3,0,7); g.stroke(); } } else if(mode==='aurum'){ g.globalAlpha=.25; g.strokeStyle='#8a5a00'; g.lineWidth=1.5; for(let i=0;i<30;i++){ const x=(i*131)%k2.w, y=(i*71)%k2.h; g.strokeRect(x,y,26+(i%3)*8,16); } } else if(mode==='solar'){")
S = []
SLOTS = list(range(1,14))
ARCPOS = [None,1,176,300,236,236,130,90,235,235,238,306,236,197]
def T(m): return ('#3a2600','#8a2a00') if m=='aurum' else (('#3a1200','#8a1a00') if m=='solar' else ('#fff0ff','#ffd06a'))
NV='#ff5af0'; CY='#7ad8ff'; AU='#ffd06a'

def NZBOX(xmin,xmax,zmin,zmax):
    return "const X=n=>-2.5+(n-%d)/%d*5, Y=z=>-1.6+(z-%d)/%d*3.2; fill(g,[cam([-2.5,-1.6,0]),cam([2.5,-1.6,0]),cam([2.5,1.6,0]),cam([-2.5,1.6,0])],'#1a0428',.6);"%(xmin,xmax-xmin,zmin,zmax-zmin)

sp(n='01', slot=1, when=1932, who='the neutron cannot wait', mode='kilonova', slug='free-neutron', name='The Free Neutron Cannot Wait', check='R.checkNeutron()', zoom=1.35,
   blurb="A free neutron outweighs a proton plus an electron, so it decays (Q = 0.782 MeV) with a mean life of 879.4 s, half-life 10.2 minutes. A neutron flood must be used within minutes, so the fast walk happens in seconds, in an explosion.",
   eli5="A neutron on its own is like an ice lolly in the sun: it can't last. In about 10 minutes, half of any bunch of loose neutrons will have turned into protons and electrons. So if you want to build heavy atoms with a flood of neutrons, you have to do it fast, in seconds, before they melt away. That's why the fast walk only happens in huge explosions. The page shows loose neutrons popping into protons one by one.",
   grown="Q = (m_n − m_p − m_e)c² = 0.782 MeV; τ = 879.4 s (half-life 609.6 s). Chadwick found the neutron in 1932. Giving the neutron the proton's mass makes Q = −0.511 MeV and is caught. The drawing fills a 3D box with neutrons that pop into proton + electron at the measured rate.",
   draw=D('kilonova',["const r=R.lcg(1); let P=[...Array(80)].map(()=>({x:r()*3-1.5,y:r()*2-1,z:r()*1.6-.8,d:false,e:0}));",r"""
    let alive=0; for(const p of P){ if(!p.d&&r()<.003){ p.d=true; } if(p.d) p.e=Math.min(1,p.e+.02); else alive++; }
    if(alive===0) P.forEach(p=>{p.d=false;p.e=0;});
    for(const p of P){ BALL(g,cam([p.x,p.y,p.z]),p.d?8:7,p.d?'"""+PR+r"""':'#d8d8e8'); if(p.d&&p.e<1) BALL(g,cam([p.x+p.e*.6,p.y,p.z+p.e*.5]),4,'"""+CY+r"""'); }
    """+TL("loose neutrons left: '+alive+' of 80","n → p + e⁻ + ν̄ · Q = 0.782 MeV · half-life 10.2 minutes: the flood must be used fast")+r"""
    return 'a box of loose neutrons (grey) turning one by one into protons (red), each throwing off an electron (cyan)'; """]))

sp(n='02', slot=2, when=1955, who='the drip line', mode='kilonova', slug='drip-line', name='How Many Neutrons Will Stick', check='R.checkDrip()', zoom=1.3,
   blurb="Keep adding neutrons and one finally won't stick. In the liquid drop, iron holds up to N = 48, tin to 102, lead to 176, about twice their stable neutron counts (AMBER: the drop is crude at the drip line).",
   eli5="Imagine pouring water into a cup: eventually it spills. Atoms are the same with neutrons. Keep adding them and at some point the next one just slides off, because it isn't glued on any more. That edge is called the drip line. Iron can hold about 48 neutrons before they drip, tin about 102, lead about 176, roughly twice as many as normal. The fast walk runs right along near this edge. The page draws the stable valley and the drip line running beside it.",
   grown="Neutron drip: S_n(A, Z) = B(A, Z) − B(A−1, Z) ≤ 0. SEMF: N_drip(26) = 48, (50) = 102, (82) = 176 (AMBER: mass models disagree by tens of neutrons that far out; the measured drip line ends near oxygen/fluorine). Dropping the asymmetry term removes the line entirely and is caught. The drawing traces the valley floor and the drip line on the N–Z plane.",
   draw=D('kilonova',["const V=[], DR=[]; for(let z=8;z<=92;z+=2){ V.push([R.bestZ ? 0 : 0, z]); DR.push([R.drip(z), z]); } const VA=[]; for(let A=16;A<=260;A+=4){ VA.push([A-R.bestZ(A), R.bestZ(A)]); }",r"""
    """+NZBOX(0,240,0,96)+r"""
    line(g,VA.map(([n,z])=>cam([X(n),Y(z),.02])),'"""+AU+r"""',5); line(g,DR.map(([n,z])=>cam([X(n),Y(z),.02])),'"""+NV+r"""',5);
    for(let i=0;i<DR.length;i+=3){ const [n,z]=DR[i]; const v=VA.find(q=>Math.abs(q[1]-z)<=2); if(v) line(g,[cam([X(v[0]),Y(z),.02]),cam([X(n),Y(z),.02])],'#ffffff',1,.3); }
    const u=(this.f%300)/300, i=Math.floor(u*DR.length); const [n,z]=DR[Math.min(i,DR.length-1)]; BALL(g,cam([X(n),Y(z),.12]),9,'#ffffff');
    """+TL("Z = '+z+': neutrons drip after N = '+n+'","gold: the stable valley · magenta: the drip line (liquid drop, AMBER) · the fast walk runs between them")+r"""
    return 'the stable valley (gold) and the neutron drip line (magenta) on a proton–neutron chart, a ball tracing the drip line'; """]))

sp(n='03', slot=3, when=1957, who='the race', mode='kilonova', slug='capture-race', name='The Race: Capture Against Decay', check='R.checkRace()', zoom=1.35,
   blurb="With σv ≈ 3×10⁻¹⁷ cm³/s, a flood of 10²⁰ neutrons per cm³ gives 300 captures in the 0.1 s a neutron-rich nucleus takes to beta-decay (fast walk); the slow walk's 10⁸ per cm³ gives one capture every 11 years, so everything unstable decays first.",
   eli5="It's a race between two things: catching a neutron and changing a neutron into a proton. In a quiet old star, neutrons are rare, so an atom waits about 11 years between catches; anything wobbly has long since changed first. That's the slow walk. In a cosmic explosion, neutrons are so thick that an atom catches 300 of them in the blink of an eye before it can change even once. That's the fast walk! The page races two counters.",
   grown="Capture rate λ_n = n_n⟨σv⟩, ⟨σv⟩ ≈ 3×10⁻¹⁷ cm³ s⁻¹ (σ ≈ 0.1 b at ~3×10⁸ cm/s). r-process n_n ≈ 10²⁰–10²⁴ cm⁻³ → λ_n τ_β ≈ 300 at 10²⁰; s-process n_n ≈ 10⁸ cm⁻³ → 1/λ_n ≈ 11 y. A cross-section 1,000× smaller gives 0.3 captures per beta and is caught. The drawing runs two lanes of nuclei: in the flood lane neutrons hail in; in the slow lane one arrives rarely.",
   draw=D('kilonova',["const r=R.lcg(3); let hits=[[],[]], cnt=[0,0];",r"""
    for(const [lane,rate] of [[0,.9],[1,.01]]){ if(r()<rate){ hits[lane].push({x:-2.4,y:lane?-.7:.7}); } hits[lane]=hits[lane].filter(h=>{ h.x+=.08; if(h.x>=0){ cnt[lane]++; return false; } return true; }); for(const h of hits[lane]) BALL(g,cam([h.x,h.y,.2]),5,'#d8d8e8'); BALL(g,cam([.3,lane?-.7:.7,.2]),20+Math.min(cnt[lane],300)*.05,lane?'"""+AU+r"""':'"""+NV+r"""'); mono(g,(lane?'slow: ':'flood: ')+cnt[lane]+' caught',cam([.8,lane?-.7:.7,.5]),A,14); }
    if(this.f%600===0) cnt=[0,0];
    """+TL('flood: 300 captures per beta · slow: one every 11 years','top lane: neutrons hail into a nucleus in an explosion · bottom lane: a rare neutron in an old star')+r"""
    return 'two lanes: in the top one neutrons hail into a nucleus that swells fast; in the bottom one a neutron arrives only rarely'; """]))

sp(n='04', slot=4, when=1957, who='180 neutrons', mode='kilonova', slug='flood-to-uranium', name='One Iron, 180 Neutrons, One Uranium', check='R.checkFlood()', zoom=1.3,
   blurb="Flood one iron-56 with 180 neutrons, capturing while the next is bound by more than 2 MeV and beta-decaying when not. When the flood stops, the nucleus decays at fixed mass back to the valley and lands on A = 236, Z = 92: uranium. 150 neutrons stop at lead; 250 overshoot into the superheavy.",
   eli5="Take one iron atom and throw 180 neutrons at it, very fast. It gobbles them up, swelling and swelling, and every time it can't hold another one, a neutron inside turns into a proton so it can keep going. When the neutrons run out, it settles down by turning a few more neutrons into protons. And what is it now? Uranium! Throw only 150 and you get lead; throw 250 and you get something super-heavy. The page runs the flood step by step.",
   grown="rwalk(180): capture if S_n(A+1, Z) > 2 MeV else β⁻; after the flood, β⁻ at fixed A while Q_β > 0: ⁵⁶Fe → ²³⁶U (Z = 92). 150 → ²⁰⁶Pb, 250 → A = 306, Z = 114. Burbidge, Burbidge, Fowler and Hoyle named the r-process in 1957 (Cameron independently). 150 neutrons is the planted fault. The drawing replays the path on the N–Z plane, freeze-out in gold.",
   draw=D('kilonova',["const W=R.rwalk(180);",r"""
    """+NZBOX(26,170,24,96)+r"""
    const VA=[]; for(let A=56;A<=240;A+=4) VA.push([A-R.bestZ(A),R.bestZ(A)]); line(g,VA.map(([n,z])=>cam([X(n),Y(z),.01])),'#9a7a3a',3,.6);
    const k=Math.min(W.path.length-1,Math.floor((this.f%720)/720*W.path.length*1.1)); for(let i=1;i<=k;i++){ const [a,z,s]=W.path[i],[a0,z0]=W.path[i-1]; line(g,[cam([X(a0-z0),Y(z0),.02]),cam([X(a-z),Y(z),.02])],s==='f'?'"""+AU+r"""':(s==='β'?'"""+CY+r"""':'"""+NV+r"""'),2.5); }
    const [a,z]=W.path[k]; g.shadowColor='#fff'; g.shadowBlur=16; BALL(g,cam([X(a-z),Y(z),.1]),9,'#ffffff'); g.shadowBlur=0;
    """+TL("A = '+a+', Z = '+z+(k>=W.path.length-1?' · uranium':'')+'","magenta: captures · cyan: betas in the flood · gold: decay back to the valley · dim: the stable valley")+r"""
    return 'one iron nucleus swallowing 180 neutrons along the neutron-rich edge, then decaying back to the valley onto uranium'; """]))

sp(n='05', slot=5, when=1957, who='far from home', mode='kilonova', slug='neutron-excess', name='Seventy-Two Neutrons Too Many', check='R.checkExcess()', zoom=1.35,
   blurb="At its most neutron-rich the fast walk carries 72 more neutrons than protons (N − Z), against 52 for a stable nucleus of the same mass (236): nuclei no lab has made, living milliseconds.",
   eli5="Normal heavy atoms already have more neutrons than protons, like padding between pushy protons. Uranium has 52 extra. But during the fast walk, atoms get stuffed with way more: 72 extra! Those over-stuffed atoms are so unstable they only last a few thousandths of a second, and no laboratory on Earth has ever made them. The page builds a normal uranium and an over-stuffed one side by side.",
   grown="max over the flood path of N − Z = 72 (at S_n threshold 2 MeV) vs N − Z = 52 for ²³⁶U on the valley. A 5 MeV threshold keeps the walk closer (53) and is caught. The drawing builds two nucleon balls: the valley nucleus and the flood nucleus with its 20 extra neutrons glowing.",
   draw=D('kilonova',["const r=R.lcg(5); const mk=(cx,np,nn)=>{ const P=[]; for(let i=0;i<np+nn;i++){ const a=r()*6.28, b=Math.acos(2*r()-1), rr=.75*Math.cbrt(r()); P.push([cx+rr*Math.sin(b)*Math.cos(a),rr*Math.sin(b)*Math.sin(a),rr*Math.cos(b),i<np?0:(i<np+nn-20?1:2)]); } return P; }; const P1=mk(-1.1,92,144), P2=mk(1.1,92,164);",r"""
    const Q=[...P1,...P2].map(p=>[cam(p),p[3]]).sort((a,b)=>b[0][2]-a[0][2]); for(const [p,k] of Q) BALL(g,p,5,k===0?'"""+PR+r"""':(k===1?'"""+NU+r"""':'"""+NV+r"""'));
    mono(g,'valley: N − Z = 52',cam([-1.6,0,1.0]),A,14); mono(g,'flood: N − Z = 72',cam([.6,0,1.0]),A,14);
    """+TL('the flood carries 72 extra neutrons (stable: 52)','red: protons · blue: neutrons · magenta: the 20 extra neutrons of the flood · lives: milliseconds')+r"""
    return 'two nucleon balls of mass 236: a stable uranium and an over-stuffed flood nucleus with 20 extra neutrons glowing magenta'; """]))

sp(n='06', slot=6, when=1957, who='freeze-out', mode='aurum', slug='freeze-out', name='Freeze-Out: Every Mass Falls to the Valley', check='R.checkFreeze()', zoom=1.35,
   blurb="When the flood stops, each nucleus beta-decays at constant mass to the valley floor: mass 130 lands on Z = 54 (xenon), 195 on 78 (platinum-195), 197 on 79 (gold-197, the only stable gold). The r-process peaks at 130 and 195 become xenon, tellurium, platinum and gold.",
   eli5="When the explosion fades and the neutrons are gone, all the over-stuffed atoms calm down. They keep their weight, but neutron after neutron turns into a proton, like sliding down a slide sideways, until they reach the comfy bottom of the valley. Weight 130 slides down to xenon; weight 195 to platinum; weight 197 to gold! The page shows atoms sliding down at fixed weight.",
   grown="Isobaric β⁻ chains at fixed A until Q_β < 0: valley floor Z*(130) = 54 (Xe; real stable isobars ¹³⁰Te and ¹³⁰Xe), Z*(195) = 78 (¹⁹⁵Pt), Z*(197) = 79 (¹⁹⁷Au). Asking for mass 131 puts Z = 55 (Cs), which is not the peak, and is caught. The drawing slides three columns of nuclei down their isobars to the valley.",
   draw=D('aurum',["const M=[[130,40,'Xe-130'],[195,66,'Pt-195'],[197,67,'Au-197']];",r"""
    const u=(this.f%360)/360; M.forEach(([a,z0,l],i)=>{ const z1=R.bestZ(a), x=-1.8+i*1.8; for(let z=z0;z<=z1;z++){ const on=z<=z0+(z1-z0)*u; slab(g,cam,x-.12,x+.12,-.12,.12,(z-z0)*.06,(z-z0)*.06+.05,z===z1?'"""+AU+r"""':'#c8a050',on?.95:.25); } const zc=Math.round(z0+(z1-z0)*u); BALL(g,cam([x,0,(zc-z0)*.06+.18]),10,'#ffffff'); mono(g,'A = '+a+' → '+l,cam([x-.5,0,(z1-z0)*.06+.45]),A,14); });
    """+TL('at fixed mass, slide to the valley','each column: one mass number, Z climbing by beta decay · gold: where it stops (xenon, platinum, gold)')+r"""
    return 'three columns of nuclei at masses 130, 195 and 197 sliding up in proton number by beta decay until they stop at xenon, platinum and gold'; """]))

sp(n='07', slot=7, when=1957, who='only fast', mode='kilonova', slug='only-fast-makes-uranium', name='Thorium and Uranium Are Made Fast', check='R.checkOnlyFast()', zoom=1.3,
   blurb="Give the slow walk the same 180 neutrons: it never passes Z = 84 (polonium) and keeps circling at lead. The fast walk ends at Z = 92. Every atom of thorium and uranium on Earth was made fast.",
   eli5="Here's a fair contest: give the slow walk and the fast walk the same 180 neutrons each. The slow walk climbs to lead and then goes round and round in its little loop, never getting past polonium. The fast walk rockets past and lands on uranium. So all the uranium and thorium in the ground, which is what keeps the inside of the Earth warm, was made by the fast walk, in an explosion, long before the Earth existed. The page runs both side by side.",
   grown="Same flood (180) on ⁵⁶Fe: slow walk (α if Q_α > 4 MeV, β⁻ if Q_β > 0, else capture) max Z = 84; fast walk ends Z = 92. A flood of 120 leaves even the fast walk at Z = 72 and is caught. The drawing runs both paths on the N–Z plane, slow in gold looping at lead, fast in magenta.",
   draw=D('kilonova',["const F=R.rwalk(180), Sl=R.swalk(180);",r"""
    """+NZBOX(26,170,24,96)+r"""
    line(g,[cam([-2.5,Y(84),.01]),cam([2.5,Y(84),.01])],'"""+AU+r"""',1.5,.5); mono(g,'Z = 84',cam([2.5,Y(84),.05]),A,12); line(g,[cam([-2.5,Y(92),.01]),cam([2.5,Y(92),.01])],'"""+NV+r"""',1.5,.5); mono(g,'Z = 92',cam([2.5,Y(92),.05]),A,12);
    const u=(this.f%720)/720; const drw=(W,c)=>{ const k=Math.min(W.length-1,Math.floor(u*W.length*1.1)); for(let i=1;i<=k;i++){ const [a,z]=W[i],[a0,z0]=W[i-1]; line(g,[cam([X(a0-z0),Y(z0),.02]),cam([X(a-z),Y(z),.02])],c,2.5); } const [a,z]=W[k]; BALL(g,cam([X(a-z),Y(z),.1]),8,c); return z; };
    const zs=drw(Sl.path,'"""+AU+r"""'), zf=drw(F.path,'"""+NV+r"""');
    """+TL("same 180 neutrons · slow: Z '+zs+' · fast: Z '+zf+'","gold: the slow walk, stuck circling at lead · magenta: the fast walk, on to uranium")+r"""
    return 'two walks from iron with the same 180 neutrons: the slow one (gold) loops at lead, the fast one (magenta) reaches uranium'; """]))

sp(n='08', slot=8, when=1935, who='U-235 at birth', mode='aurum', slug='uranium-clock', name='The Uranium Clock: 24% at Earth’s Birth', check='R.checkU235()', zoom=1.35,
   blurb="Uranium-235 (half-life 704 million years) dies faster than uranium-238 (4.47 billion), so today's 0.72% was larger in the past: 4.567 billion years ago, when the Earth formed, it was 24.3% of all uranium.",
   eli5="The fast walk made two kinds of uranium: 235 and 238. The 235 kind wears out much faster. Today only about 7 in every 1,000 uranium atoms are the 235 kind. But run the clock backwards: when the Earth was born, almost one in four were! Because we know exactly how fast each wears out, uranium is a clock that tells us how old things are. The page runs the clock backwards from today to the Earth's birth.",
   grown="R(t) = R₀ e^{(λ₂₃₅ − λ₂₃₈)t}, R₀ = 0.007252 (²³⁵U/²³⁸U today), λ = ln2/T½ (704 Myr, 4.468 Gyr): R(4.567 Gyr) = 0.321 → ²³⁵U share 24.3%. Dempster found U-235 in 1935. Swapping the decay constants keeps it at 0.7% and is caught. The drawing runs two shrinking/growing stacks backward in time with the share counter.",
   draw=D('aurum',["",r"""
    const tb=((this.f%600)/600)*4.567e9, l5=Math.LN2/7.04e8, l8=Math.LN2/4.468e9, n8=Math.exp(l8*tb), n5=0.007252*Math.exp(l5*tb), f=n5/(n5+n8);
    slab(g,cam,-1.2,-.6,-.3,.3,0,n8*.8,'#5a7a3a',.95); slab(g,cam,.6,1.2,-.3,.3,0,n5*.8*20,'"""+NV+r"""',.95); mono(g,'U-238',cam([-1.2,0,n8*.8+.2]),A,14); mono(g,'U-235 (×20)',cam([.5,0,n5*16+.2]),A,14);
    """+TL("'+(tb/1e9).toFixed(2)+' billion years ago: U-235 = '+(f*100).toFixed(1)+'%","two uranium stacks, run backwards from today (0.72%) to the Earth’s birth (24.3%)")+r"""
    return 'two uranium stacks run backwards in time; the uranium-235 share climbs from 0.72% today to 24.3% when the Earth formed'; """]))

sp(n='09', slot=9, when=1972, who='Oklo', mode='aurum', slug='oklo-reactor', name='Oklo: A Reactor Two Billion Years Ago', check='R.checkOklo()', zoom=1.35,
   blurb="Two billion years ago uranium was 3.67% uranium-235, the enrichment of a modern power reactor. In Gabon, groundwater slowed neutrons in a uranium seam and it ran as a natural fission reactor (Oklo, found 1972 by its missing U-235).",
   eli5="Two billion years ago, uranium in the ground had about as much of the 235 kind as the fuel in a power station today. In one place in Africa, called Oklo, rainwater seeped into a rich seam of uranium, slowed the neutrons down, and the rock started running like a real nuclear reactor, all by itself, on and off, for hundreds of thousands of years! People found out in 1972, when some uranium from there was missing a bit of its 235. The page runs the rock reactor with water pulsing through.",
   grown="²³⁵U share at t = 2.0 Gyr: 0.007252·e^{(λ₂₃₅−λ₂₃₈)·2×10⁹} = 0.0381 → 3.67%. Oklo (Gabon): ~2 Gyr ago, about 16 reactor zones, cycling with groundwater over ~10⁵ years; detected by a ²³⁵U deficit (0.717% vs 0.720%) at the French enrichment plant. At 1 Gyr ago it would be only 1.64% (too low with ordinary water) and is caught. The drawing pulses a rock seam: water seeps in, the chain reaction glows, water boils off, repeat.",
   draw=D('aurum',["const r=R.lcg(9); const U_=[...Array(50)].map(()=>[r()*3-1.5,r()*1.6-.8,r()*.5-.25]);",r"""
    const ph=(this.f%400)/400, wet=ph<.5?ph*2:Math.max(0,1-(ph-.5)*4), glow=wet>.6?(wet-.6)*2.5:0;
    slab(g,cam,-1.7,1.7,-1,1,-.4,.4,'#7a5a2a',.5); slab(g,cam,-1.7,1.7,-1,1,-.4,-.4+.8*wet,'rgba(90,170,255,.45)',.6);
    for(const p of U_) BALL(g,cam(p),7,glow>0?'rgba(255,'+(220-glow*120).toFixed(0)+',80,1)':'#5a7a3a');
    if(glow>0){ g.shadowColor='#ffd06a'; g.shadowBlur=40*glow; dot(g,cam([0,0,0]),40*glow,'rgba(255,220,120,.4)'); g.shadowBlur=0; }
    """+TL("2 billion years ago: U-235 = 3.67% · water '+(wet*100).toFixed(0)+'%'+(glow>0?' · reacting':'')+'","blue: groundwater slows the neutrons · the seam runs, boils dry, stops, refills: Oklo, Gabon")+r"""
    return 'a uranium seam in rock: groundwater seeps in, the uranium glows as the chain reaction runs, the water boils away, and it repeats'; """]))

sp(n='10', slot=10, when=1956, who='what is left', mode='aurum', slug='what-is-left', name='What the Fast Walk Left Us', check='R.checkLeft()', zoom=1.35,
   blurb="Of the fast walk's gift to the young Earth, 80% of the thorium-232 remains (half-life 14.05 billion years, longer than the universe has existed), 49% of the uranium-238 (its half-life is almost exactly the Earth's age), and 1.1% of the uranium-235.",
   eli5="When the Earth formed, it got a gift of thorium and uranium from ancient explosions. Since then, they've been slowly wearing out. Thorium is so slow that 80% is still here. Uranium-238 has lost about half: its half-life is almost exactly the age of the Earth, a funny coincidence! Uranium-235 is nearly all gone, only about 1 in 100 left. The heat from what's left keeps the inside of the Earth warm. The page shows three jars emptying from Earth's birth to now.",
   grown="Fraction remaining after 4.567 Gyr: 2^(−4.567/14.05) = 0.798 (²³²Th), 2^(−4.567/4.468) = 0.492 (²³⁸U), 2^(−4.567/0.704) = 0.011 (²³⁵U). Patterson dated the Earth to 4.55 Gyr with lead isotopes in 1956. A 1-Gyr U-238 half-life leaves 4% and is caught. The drawing drains three 3D jars over the Earth's history.",
   draw=D('aurum',["const J=[['Th-232',14.05,'#5a7a3a'],['U-238',4.468,'#7a5a2a'],['U-235',.704,'"+NV+"']];",r"""
    const tb=((this.f%600)/600)*4.567; J.forEach(([l,h,c],i)=>{ const x=-1.8+i*1.8, f=Math.pow(2,-tb/h); for(const [a,b] of [[[x-.4,-.4,0],[x-.4,-.4,1.6]],[[x+.4,-.4,0],[x+.4,-.4,1.6]],[[x-.4,.4,0],[x-.4,.4,1.6]],[[x+.4,.4,0],[x+.4,.4,1.6]]]) line(g,[cam(a),cam(b)],'#8a5a00',1.5,.6); slab(g,cam,x-.38,x+.38,-.38,.38,0,1.5*f,c,.85); mono(g,l+' '+(f*100).toFixed(0)+'%',cam([x-.4,0,1.8]),A,14); });
    """+TL("'+tb.toFixed(2)+' billion years since the Earth formed","three jars drain from the Earth’s birth to today: thorium 80%, uranium-238 49%, uranium-235 1%")+r"""
    return 'three 3D jars of thorium-232, uranium-238 and uranium-235 draining over the Earth’s 4.6-billion-year history'; """]))

sp(n='11', slot=11, when=1957, who='overshoot', mode='kilonova', slug='overshoot-recycling', name='Overshoot: The Flood That Reaches the Island', check='R.checkOvershoot()', zoom=1.3,
   blurb="With 250 neutrons the fast walk overshoots to A = 306, Z = 114, beside the island of 114, where the drop is 85% of the way to splitting. Such nuclei fission back to mass ≈ 130 and feed the walk again (fission recycling), so the fast walk has a ceiling too.",
   eli5="What if the flood is even bigger, 250 neutrons? Then the walk goes past uranium, all the way to element 114, right next to that island we drew last time. But there the atom is so heavy it's almost ready to burst, so it splits in two, each half about weight 130. And those halves catch neutrons and climb again! It's a loop: up, split, up, split. So even the fast walk has a ceiling. The page runs the walk up to the island and splits it.",
   grown="rwalk(250): ⁵⁶Fe → A = 306, Z = 114 (fissility 0.85 by the drop). Fission recycling returns fragments near A ≈ 130–150 when x approaches 1 (Seeger, Fowler and Clayton, 1965, onward). 180 neutrons stop at uranium and fail the overshoot check (caught). The drawing climbs the path to Z = 114, splits it into two fragments that drop back to the middle of the chart, and climbs again.",
   draw=D('kilonova',["const W=R.rwalk(250);",r"""
    """+NZBOX(26,200,24,120)+r"""
    const u=(this.f%800)/800; if(u<.7){ const k=Math.min(W.path.length-1,Math.floor(u/.7*W.path.length)); for(let i=1;i<=k;i++){ const [a,z]=W.path[i],[a0,z0]=W.path[i-1]; line(g,[cam([X(a0-z0),Y(z0),.02]),cam([X(a-z),Y(z),.02])],'"""+NV+r"""',2.5); } const [a,z]=W.path[k]; BALL(g,cam([X(a-z),Y(z),.1]),9,'#ffffff'); }
    else { const s=(u-.7)/.3, [a,z]=W.path[W.path.length-1]; for(const [fa,fz] of [[150,56],[156,58]]){ const x=X(a-z)+(X(fa-fz)-X(a-z))*s, y=Y(z)+(Y(fz)-Y(z))*s; BALL(g,cam([x,y,.1+Math.sin(s*3.14)*.8]),10,'"""+AU+r"""'); } }
    BALL(g,cam([X(184),Y(114),.05]),12,'rgba(255,208,106,.5)'); mono(g,'island 114 / 184',cam([X(184),Y(114),.3]),A,13);
    """+TL('250 neutrons: up to Z 114, then fission back to ~130–150','magenta: the overshoot · gold: the two fragments falling back to climb again (fission recycling)')+r"""
    return 'a 250-neutron flood climbing to element 114 beside the island, then splitting into two fragments that fall back to the middle to climb again'; """]))

sp(n='12', slot=12, when=2017, who='where it happens', mode='kilonova', slug='neutron-star-matter', name='Only Neutron-Star Matter Is Rich Enough', check='R.checkYe()', zoom=1.35,
   blurb="One iron seed and 180 free neutrons make matter with only 0.110 protons per nucleon (electron fraction Yₑ), against 0.5 in ordinary stars. Only the inside of a neutron star is that neutron-rich, so the fast walk happens when neutron stars are torn open, in a collision.",
   eli5="To feed the fast walk you need 180 neutrons for every iron atom. That's stuff that's almost all neutrons and hardly any protons: only 11 protons in every 100 particles. Ordinary stars are half protons. The only place in the universe that's made of nearly pure neutrons is a neutron star, a dead star squashed to the size of a city. When two of them crash together, their insides spray out, and the fast walk runs in seconds, making gold and uranium. The page crashes two neutron stars.",
   grown="Yₑ = Z/A of the mix = 26/(56 + 180) = 0.110; solar-type matter ≈ 0.5; neutron-star crust/core material 0.05–0.2. A neutron-star merger was seen in gravitational waves and light on 17 August 2017, with a kilonova glow matching freshly made heavy elements. A flood of 100 gives Yₑ = 0.167 and is caught. The drawing spirals two neutron stars into a merger and throws out a glowing shell.",
   draw=D('kilonova',["",r"""
    const ph=(this.f%600)/600; if(ph<.7){ const s=ph/.7, d=1.4*(1-s*s), a=s*s*40; for(const k of [0,1]){ const p=[d*Math.cos(a+k*3.1416),d*Math.sin(a+k*3.1416),0]; g.shadowColor='"""+CY+r"""'; g.shadowBlur=24; BALL(g,cam(p),14,'#dff4ff'); g.shadowBlur=0; } }
    else { const s=(ph-.7)/.3; g.shadowColor='"""+NV+r"""'; g.shadowBlur=40; BALL(g,cam([0,0,0]),18,'#ffffff'); g.shadowBlur=0; for(let i=0;i<40;i++){ const a=i*.157, e=Math.sin(i*1.3)*.4; BALL(g,cam([s*2*Math.cos(a),s*2*Math.sin(a)*.6,e*s]),5,i%3?'"""+NV+r"""':'"""+AU+r"""'); } }
    """+TL('Yₑ = 26 / 236 = 0.110 (ordinary stars 0.5)','two neutron stars spiral in and collide; the thrown-out matter runs the fast walk and glows (a kilonova)')+r"""
    return 'two neutron stars spiralling together and colliding, flinging out a glowing shell of magenta and gold matter'; """]))

sp(n='13', slot=13, when=2017, who='gold-197', mode='aurum', slug='gold-made-fast', name='Gold Is Made Fast', check='R.checkGold()', zoom=1.35,
   blurb="Gold-197 sits on the valley floor at A = 197. The fast walk passes straight over mass 197 on its way (with 150 neutrons it lands on lead, A = 206), and the slow walk mostly steps around it: most of the gold on Earth was made fast, in the same collisions as the uranium.",
   eli5="Gold! It's weight 197, with 79 protons, and there's only one stable kind. The slow walk mostly tiptoes around gold without landing on it. But the fast walk goes right over it, and when the explosion fades, lots of atoms of weight 197 slide down into gold. So the gold in a ring was almost all made when two dead stars crashed together, billions of years before the Earth. The page shows the flood passing mass 197 and atoms sliding down into gold.",
   grown="Z*(197) = 79 (¹⁹⁷Au, the only stable isotope); r-process share of solar gold ≈ 94% (s-process ≈ 6%). The fast walk crosses A = 197 on its way to lead (150 neutrons → ²⁰⁶Pb). A flood of 180 overshoots to uranium and fails the 'lands on lead' check (caught). The drawing raises a gold column at A = 197 that fills as the flood passes over it.",
   draw=D('aurum',["const W=R.rwalk(150);",r"""
    const u=(this.f%600)/600, k=Math.min(W.path.length-1,Math.floor(u*W.path.length)), [a,z]=W.path[k];
    const X=A_=>-2.4+(A_-56)/160*4.8; line(g,[cam([-2.4,0,0]),cam([2.4,0,0])],'#8a5a00',3); for(const m of [130,197,206]){ mono(g,String(m),cam([X(m)-.1,.3,0]),A,13); }
    BALL(g,cam([X(a),0,.2]),10,'"""+NV+r"""'); const fill_=Math.max(0,Math.min(1,(a-150)/50)); slab(g,cam,X(197)-.18,X(197)+.18,-.18,.18,0,.05+fill_*1.4,'"""+AU+r"""',.95);
    if(a>=197){ g.shadowColor='"""+AU+r"""'; g.shadowBlur=30; dot(g,cam([X(197),0,1.6]),10,'#fff2b8'); g.shadowBlur=0; }
    """+TL("flood at A = '+a+' · gold-197 '+(a>=197?'made':'waiting')+'","magenta: the fast walk climbing the mass line · gold column: mass 197 slides down to gold (79 protons)")+r"""
    return 'the fast walk climbing a mass line past 197, where a gold column fills up as atoms of that weight slide down into gold'; """]))

sp(n='14', slot=None, when=None, who='all thirteen', mode='kilonova', slug='the-flood', name='The Flood: Iron to Uranium, and the Ledger', check='R.checkAll(U)', zoom=1.3,
   blurb="Floods of 170 to 190 neutrons on iron-56 (capture while bound by more than 2 MeV, beta otherwise, then freeze-out): 5 of 5 end at Z ≥ 88 (radium to plutonium). The slow walk with the same neutrons (control) 0 of 5; capture, beta or alpha chosen at random (second control) 0 of 5. Then a blind colony, and the ledger.",
   eli5="Five iron atoms, five floods of neutrons, a few more or less each time. Every flood follows one simple rule: catch a neutron while it sticks well, otherwise turn a neutron into a proton. When the floods stop, every one of the five lands among the heaviest natural elements: radium, actinium, uranium, plutonium. The slow walk, given the very same neutrons, never gets past polonium. Random choices never get there either. The flood's rule, using only how well neutrons stick, does it alone. Then, like always, the page re-checks every page this world has ever built.",
   grown="rwalk(n) for n = 170, 175, 180, 185, 190 on ⁵⁶Fe: ends 226/88, 231/91, 236/92, 241/94, 246/94 (all Z ≥ 88); swalk with the same neutrons: 0/5; random choice among capture/β⁻/α (seed 3): 0/5; caught as blind. Then the thirteen checks, a blind colony rejected, and the cumulative ledger below. The drawing replays all five floods together on the N–Z plane.",
   draw=D('kilonova',["const FL=[170,175,180,185,190].map(n=>R.rwalk(n)); const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CL5=['#ff5af0','#ff8af8','#c87aff','#7ad8ff','#ffd06a'];",r"""
    """+NZBOX(26,170,24,100)+r"""
    line(g,[cam([-2.5,Y(88),.01]),cam([2.5,Y(88),.01])],'#ffffff',1.5,.5); mono(g,'Z = 88',cam([2.5,Y(88),.05]),A,12);
    const u=(this.f%900)/900; let done=0; FL.forEach((W,i)=>{ const k=Math.min(W.path.length-1,Math.floor(u*W.path.length*1.15)); for(let j=1;j<=k;j++){ const [a,z]=W.path[j],[a0,z0]=W.path[j-1]; line(g,[cam([X(a0-z0),Y(z0),.02+i*.01]),cam([X(a-z),Y(z),.02+i*.01])],CL5[i],2); } const [a,z]=W.path[k]; if(k>=W.path.length-1) done++; BALL(g,cam([X(a-z),Y(z),.1]),8,CL5[i]); });
    txt(g,'five floods, 170–190 neutrons · landed: '+done+' of 5',[k2.w*.07,k2.h*.12],A,20); mono(g,'each ends between radium and plutonium · slow walk with the same neutrons: 0 of 5 · random choices: 0 of 5',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'"""+NV+r"""':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'five neutron floods on iron drawn together on the proton–neutron plane, all landing between radium and plutonium · magenta tiles: the thirteen pages, re-proved · the ledger of every batch is below'; """], pitch='.75'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
ART = ART.replace("const P={solar:","const P={kilonova:['#b02ab8','#24063a','#10021a'],aurum:['#fff2b8','#c8961a','#3a2600'],solar:")
ART = ART.replace("||kind==='solar'||kind==='forge'){","||kind==='solar'||kind==='forge'||kind==='kilonova'||kind==='aurum'){")
assert "kilonova:['#b02ab8'" in ART and "kind==='aurum'" in ART
