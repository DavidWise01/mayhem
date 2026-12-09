exec(open('/home/claude/mayhem/decay_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("decay:['#0e1404','#3e6a12']};","decay:['#0e1404','#3e6a12'],reactor:['#02081a','#1a4a9a']};")
INK = INK.replace("} else if(mode==='decay'){", "} else if(mode==='reactor'){ g.globalAlpha=.16; for(let i=0;i<40;i++){ const x=(i*71.3)%k2.w; g.strokeStyle=i%4?'#5aa8ff':'#c8e8ff'; g.beginPath(); g.moveTo(x,k2.h); g.lineTo(x+8*Math.sin(i),k2.h*(.2+.6*((i*.37)%1))); g.stroke(); } } else if(mode==='decay'){",1)
assert INK!=_o and "mode==='reactor'" in INK
ART = ART.replace("const P={decay:","const P={reactor:['#14306a','#02081a','#010410'],decay:")
ART = ART.replace("||kind==='decay'){","||kind==='decay'||kind==='reactor'){")
assert "reactor:['#14306a'" in ART and 1 and "kind==='reactor'" in ART
RX=r"""const ROD=(g,cam,x,y,z0,z1,col)=>slab(g,cam,x-.06,x+.06,y-.06,y+.06,z0,z1,col,.95);
const CHAIN=(g,cam,c,gen,k,t,seed)=>{ let pts=[c]; for(let n=0;n<gen;n++){ const nx=[]; pts.forEach((p,i)=>{ const m=Math.round(k+((i*7+n*3+seed)%3-1)*.4); for(let j=0;j<Math.max(0,m)&&nx.length<60;j++){ const a=(i*2.4+j*1.7+n), q=[p[0]+.35*Math.cos(a),p[1]+.2*Math.sin(a*1.3),p[2]+.35*Math.sin(a)]; line(g,[cam(p),cam(q)],'rgba(120,190,255,.55)',1.5); nx.push(q); } }); nx.forEach(q=>dot(g,cam(q),3.5,'#c8e8ff')); pts=nx; } return pts.length; };"""
def DR(body):
    b0,b1=body
    return DN('reactor',[b0, DK+RX+b1])
B_='(blurb from the check)'

sp(n='01', slot=1, when=1939, who='in 1 · spare neutrons', mode='reactor', slug='eta-natural-uranium', name='Barely More Than One', check='R.checkEta()', zoom=1.35, blurb=B_,
   eli5="When a uranium atom splits, it shoots out two or three tiny neutrons, and each of those can split another atom, which shoots out more. That's a chain reaction. But in natural uranium, most of the atoms are a kind that just swallows neutrons without splitting. So for every neutron the fuel gobbles up, you only get about 1.35 new ones back: barely more than one! A reactor has to be built so carefully that almost none get wasted. The page shows neutrons flying out and most being eaten.",
   grown="η = νσ_f⁵/(σ_a⁵ + σ_a⁸N₈/N₅) with ν = 2.43, σ_f⁵ = 585 b, σ_a⁵ = 681 b, σ_a⁸ = 2.68 b, N₈/N₅ = 99.28/0.72 = 137.9: η = 1.353 per thermal neutron absorbed in natural uranium (Szilárd and Fermi measured ν > 1 in 1939). A uranium-238 absorbing ten times more gives 0.325, below 1, and is caught. The drawing splits one nucleus, sends out neutrons, and marks which are swallowed by uranium-238.",
   draw=DR(["",r"""
    NUCL(g,cam,[-1.6,0,0],90,.6,t,1); const u=(t*.5)%1; for(let i=0;i<5;i++){ const a=i*1.26+.3, d=.3+u*2.2, p=[-1.6+d*Math.cos(a)*.8,0,d*Math.sin(a)*.5]; const eaten=i>1; BALL(g,cam(p),6,eaten&&u>.6?'#555':'#c8e8ff'); TRACK(g,cam,[-1.6,0,0],[Math.cos(a)*.8,0,Math.sin(a)*.5],d,'rgba(200,232,255,.35)',1.5); }
    mono(g,'η = 1.353 new neutrons per neutron absorbed',cam([-2.3,0,1.35]),A,15); mono(g,'natural uranium: 99.28% U-238 eats most of them',cam([-2.3,0,-1.35]),B,13);
    """+TL('η = 2.43 × 585 / (681 + 2.68 × 137.9) = 1.353','one fission sends out neutrons (blue) · most are swallowed by uranium-238 (grey)')+r"""
    return 'a ball of nucleons on the left sending out pale blue neutrons, most of which turn grey as they fly'; """]))

sp(n='02', slot=2, when=1934, who='in 2 · slowing down', mode='reactor', slug='moderator-collisions', name='A Hundred Bounces Off Carbon', check='R.checkModerator()', zoom=1.35, blurb=B_,
   eli5="The neutrons from a split atom fly out super fast, but uranium only catches them well when they're slow, like it's much easier to catch a ball someone tosses gently. So you slow them down by making them bump into other atoms, called a moderator. Bumping into something heavy is like a ping-pong ball hitting a bowling ball: it barely slows down. Bumping into something its own size, like hydrogen, works best. In carbon, a neutron needs about 115 bumps to slow down; in hydrogen, only about 18. The page bounces a neutron around until it's slow.",
   grown="Elastic scattering: mean log energy loss ξ = 1 + (A−1)²/(2A) ln((A−1)/(A+1)); ξ(C) = 0.1578, ξ(H) = 1. From 2 MeV to 0.025 eV is ln = 18.20, so 115.3 collisions in carbon, 18.2 in hydrogen (Fermi found slow neutrons work better in 1934, through a paraffin block). Mass 24 for carbon doubles the count and is caught. The drawing bounces a neutron through a graphite lattice, its colour cooling and its step shortening.",
   draw=DR(["const r=R.lcg(2); const W=[[0,0,0]]; for(let i=1;i<115;i++){ const p=W[i-1], s=.6*Math.exp(-i/40); W.push([Math.max(-2,Math.min(2,p[0]+s*(r()*2-1))),0,Math.max(-1,Math.min(1,p[2]+s*(r()*2-1)))]); }",r"""
    for(let x=-2;x<=2;x+=.4) for(let z=-1;z<=1;z+=.4) dot(g,cam([x,0,z]),3,'rgba(150,150,150,.5)');
    const k=Math.min(114,Math.floor((t*12)%140)); for(let i=1;i<=k;i++){ const h=i/115; line(g,[cam(W[i-1]),cam(W[i])],'rgba('+(255-200*h|0)+','+(180+50*h|0)+',255,.8)',2); }
    BALL(g,cam(W[k]),7,'#ffffff'); mono(g,'collision '+(k+1)+' of 115.3 in carbon',cam([-2.3,0,1.35]),A,15); mono(g,'hydrogen: 18.2 · ξ(C) = 0.1578',cam([-2.3,0,-1.35]),B,13);
    """+TL('n = ln(2 MeV / 0.025 eV) / ξ = 18.20 / 0.1578 = 115.3','a neutron zigzagging through a carbon lattice, each step shorter and cooler')+r"""
    return 'a zigzag path through a grid of grey dots, its segments shortening and shifting from warm to cool blue'; """]))

sp(n='03', slot=3, when=1942, who='in 3 · which moderator', mode='reactor', slug='moderating-ratio', name='Water, Graphite or Heavy Water', check='R.checkRatio()', zoom=1.35, blurb=B_,
   eli5="If hydrogen slows neutrons best, why not just use water? Because hydrogen has a bad habit: sometimes it grabs the neutron and keeps it. With only a few spare neutrons, you can't afford that! So scientists compare how well each material slows neutrons against how often it steals them. Heavy water, made with a heavier kind of hydrogen, almost never steals: it scores about 4,000. Graphite scores about 200. Plain water only about 70. That's why the first reactors used graphite or heavy water. The page compares the three as towers.",
   grown="Moderating ratio ξσ_s/σ_a: H₂O 0.927 × 49.2 / 0.664 = 68.7; D₂O 0.510 × 10.6 / 0.0013 = 4158; graphite 0.1578 × 4.7 / 0.0035 = 212. With η = 1.353 natural uranium can go critical in graphite (Chicago Pile-1, 1942) or heavy water (CANDU), not in light water. Water absorbing ten times less would score 687 and is caught. The drawing raises the three ratios as towers on a log scale.",
   draw=DR(["",r"""
    const V=[['light water',68.7,'#5aa8ff'],['graphite',212,'#888888'],['heavy water',4158,'#c8e8ff']]; V.forEach(([l,v,c],i)=>{ const x=-1.5+i*1.5, h=Math.log10(v)/4*2.2*Math.min(1,(t*.3)%1.5); slab(g,cam,x-.3,x+.3,-.3,.3,-1,-1+h,c,.9); mono(g,l,cam([x-.45,0,-1.25]),A,13); mono(g,String(v),cam([x-.2,0,-1+h+.15]),B,13); });
    mono(g,'slowing power ÷ stealing: ξσs/σa (log scale)',cam([-2.3,0,1.35]),A,15);
    """+TL('ξσs/σa: water 68.7 · graphite 212 · heavy water 4158','three towers on a log scale: light water, graphite, heavy water')+r"""
    return 'three towers of rising height, pale blue, grey and white, labelled light water, graphite and heavy water'; """]))

sp(n='04', slot=4, when=1945, who='in 4 · enrichment', mode='reactor', slug='enrichment-eta', name='Why Fuel Is Enriched', check='R.checkEnrich()', zoom=1.35, blurb=B_,
   eli5="There's another way to make water work: change the fuel. Natural uranium has less than one splittable atom in a hundred. If you raise that to about 3 or 4 in a hundred, called enriching, you get far more spare neutrons, enough to afford water's stealing. Most power reactors in the world do exactly that: slightly enriched uranium cooled and slowed by plain water. The page turns a dial on the fuel and watches the spare neutrons climb.",
   grown="η(e) = 2.43 × 585e/(681e + 2.68(1 − e)): 1.353 at 0.72%, 1.883 at 3.5%; light-water reactors use about 3–5%. Reading 0.35% gives 0.984, no chain at all, and is caught. The drawing sweeps enrichment along an axis with the η curve and marks natural uranium and power-reactor fuel.",
   draw=DR(["",r"""
    const P=[]; for(let e=.001;e<=.06;e+=.0005) P.push(cam([-2.2+e/.06*4.2,0,-1+R.eta(e,2.68)/2.43*2])); line(g,P,'#5aa8ff',3);
    line(g,[cam([-2.2,0,-1+1/2.43*2]),cam([2,0,-1+1/2.43*2])],'rgba(255,120,120,.7)',1.5); mono(g,'η = 1',cam([1.6,0,-1+1/2.43*2+.08]),'#ff8a8a',12);
    [[.0072,'natural 0.72%'],[.035,'3.5%: 1.883']].forEach(([e,l])=>{ const p=[-2.2+e/.06*4.2,0,-1+R.eta(e,2.68)/2.43*2]; BALL(g,cam(p),8,'#ffd06a'); mono(g,l,cam([p[0]+.1,0,p[2]+.15]),A,13); });
    const e=.002+((t*.1)%1)*.058; BALL(g,cam([-2.2+e/.06*4.2,0,-1+R.eta(e,2.68)/2.43*2]),5,'#ffffff');
    mono(g,'enrichment →',cam([1.2,0,-1.3]),B,12); mono(g,'spare neutrons climb with U-235',cam([-2.3,0,1.35]),A,15);
    """+TL('η(3.5%) = 1.883 vs η(0.72%) = 1.353','neutrons per absorption against enrichment · gold: natural uranium and power-reactor fuel')+r"""
    return 'a blue curve rising steeply then flattening, with a red line at one and two gold points marking natural and enriched fuel'; """]))

sp(n='05', slot=5, when=1942, who='in 5 · too fast', mode='reactor', slug='prompt-period', name='A Reaction Too Fast to Touch', check='R.checkPrompt()', zoom=1.35, blurb=B_,
   eli5="A neutron in a reactor lives for only a ten-thousandth of a second before it splits something or gets swallowed. If every new neutron came out instantly, even a tiny extra push, one more neutron per thousand, would make the power jump twenty thousand times in a single second! No person and no machine could react that fast. So how can anyone control a reactor? The next page has the answer. This page shows the runaway that would happen without it.",
   grown="Prompt kinetics: n(t) = n₀e^(t/T), T = L/ρ with L = 10⁻⁴ s and ρ = 0.001: T = 0.100 s, ×22026 in 1 s. A lifetime of 10⁻² s gives 10 s and is caught. The drawing branches a neutron family tree that explodes in a few generations, beside the exponential.",
   draw=DR(["",r"""
    const gen=1+Math.floor((t*.8)%5); const n=CHAIN(g,cam,[-1.8,0,0],gen,2.1,t,5);
    const P=[]; for(let s=0;s<=1;s+=.01) P.push(cam([.4+s*1.8,0,-1+Math.min(2.2,Math.exp(s*10)/22026*2.2)])); line(g,P,'#ff7a5a',3); mono(g,'×22026 in 1 second',cam([.5,0,1.0]),'#ff9a7a',14);
    mono(g,'prompt only: period 0.100 s',cam([-2.3,0,1.35]),A,15); mono(g,'one neutron lives 10⁻⁴ s',cam([-2.3,0,-1.35]),B,13);
    """+TL('T = L/ρ = 10⁻⁴ s / 0.001 = 0.100 s','a neutron family tree branching out of control · the exponential that no rod could catch')+r"""
    return 'a pale blue branching tree spreading from the left beside a red curve shooting straight up'; """]))

sp(n='06', slot=6, when=1939, who='in 6 · late neutrons', mode='reactor', slug='delayed-neutron-groups', name='The Neutrons That Come Late', check='R.checkDelay()', zoom=1.35, blurb=B_,
   eli5="Here's the secret. Not every neutron comes out right away! About one in every 154 comes out late, sometimes many seconds later, because it waits inside a broken piece of atom that has to fall apart first. Scientists sorted the latecomers into six groups, from a few tenths of a second to almost a minute. On average they're about 13 seconds late. That tiny handful of slowpokes changes everything. The page lines up the six groups like runners leaving at different times.",
   grown="Fraction β = 0.0065 for U-235 (0.65%); six precursor groups (Keepin) with λᵢ = 0.0124 … 3.01 s⁻¹ and relative yields 0.033, 0.219, 0.196, 0.395, 0.115, 0.042; mean delay Σaᵢ/λᵢ = 13.03 s (delayed neutrons found by Roberts, Meyer and Wang in 1939). Making the slowest group ten times faster gives 10.64 s and is caught. The drawing launches the six groups at their own pace from one fission.",
   draw=DR(["const LI=[0.0124,0.0305,0.111,0.301,1.14,3.01], AI=[0.033,0.219,0.196,0.395,0.115,0.042];",r"""
    const s=(this.f/60)%30; LI.forEach((l,i)=>{ const z=-.9+i*.36, done=1-Math.exp(-l*s); line(g,[cam([-1.9,0,z]),cam([2.1,0,z])],'rgba(255,255,255,.12)',1); slab(g,cam,-1.9,-1.9+4*done,-.05,.05,z-.06,z+.06,'#5aa8ff',.9); mono(g,(Math.LN2/l).toFixed(1)+' s · '+(AI[i]*100).toFixed(1)+'%',cam([-2.35,0,z+.05]),B,11); });
    mono(g,s.toFixed(1)+' s after fission',cam([.8,0,1.35]),A,14); mono(g,'0.65% arrive late · mean 13.03 s',cam([-2.3,0,1.35]),A,15);
    """+TL('mean delay Σ aᵢ/λᵢ = 13.03 s','six groups of late neutrons, each bar filling at its own half-life')+r"""
    return 'six horizontal bars filling from left to right at very different speeds, the top ones slowest'; """]))

sp(n='07', slot=7, when=1942, who='CENTRE · steering', mode='reactor', slug='inhour-equation', name='The Centre: How a Reactor Is Steered', check='R.checkInhour()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Remember the runaway that would go twenty thousand times bigger in a second? Add in the late neutrons, and the same push makes the power grow slowly, doubling only about every 38 seconds! It's like a fast car where the slowest passenger has to climb in before you can drive off: the whole car waits for them. Those few late neutrons hold the whole reaction to their slow pace, which gives people and control rods plenty of time to steer. That's how every reactor in the world is controlled. The page races the two side by side.",
   grown="Inhour equation ρ = ωL + Σᵢ βᵢω/(ω + λᵢ), solved numerically for ρ = 0.001, L = 10⁻⁴ s, 6 groups: ω⁻¹ = 55.0 s against 0.100 s prompt-only, 550 times slower (doubling time 38 s). Chicago Pile-1 (Fermi, 2 December 1942) was run this way by hand. A reactivity of 0.01 is past β and is caught as prompt critical; 0.0001 gives 813 s and is caught. The drawing races a prompt-only power curve against the real one.",
   draw=DR(["",r"""
    const s=((t*.35)%1)*60; line(g,[cam([-2.2,0,-1]),cam([2.2,0,-1])],'rgba(255,255,255,.3)',1);
    const P=[], Q=[]; let gone=false; for(let x=0;x<=s;x+=.25){ const X_=-2.2+x/60*4.4; if(!gone){ const v=(Math.exp(x/0.1)-1)/1e3; P.push(cam([X_,0,-1+Math.min(2.3,v)])); if(v>=2.3) gone=true; } Q.push(cam([X_,0,-1+Math.min(2.3,(Math.exp(x/55)-1)*.8)])); }
    if(P.length>1) line(g,P,'#ff5a5a',3); if(Q.length>1) line(g,Q,'#5aa8ff',4); ROD(g,cam,1.6,0,-1+.4*Math.sin(t),-.2+.4*Math.sin(t),'#cccccc');
    mono(g,'prompt only: 0.100 s period (red, off the chart)',cam([-2.3,0,1.35]),'#ff8a8a',14); mono(g,'with delayed neutrons: 55.0 s (blue) · 550× slower',cam([-2.3,0,1.08]),A,15); mono(g,s.toFixed(0)+' s',cam([1.8,0,-1.25]),B,12);
    """+TL('ρ = ωL + Σ βᵢω/(ω + λᵢ) → period 55.0 s at ρ = 0.001','power against time · red: prompt only, gone at once · blue: real, steered by a rod')+r"""
    return 'a red curve shooting straight up at the start and a blue curve rising gently across the whole width, with a grey control rod moving'; """]))

sp(n='08', slot=8, when=1957, who='out 1 · a year of fuel', mode='reactor', slug='fuel-for-a-year', name='A Tonne Against Four Million', check='R.checkFuel()', zoom=1.35, blurb=B_,
   eli5="A big power station that lights up a city of a million homes splits about one tonne of uranium in a whole year. A coal station making the same power burns about four million tonnes of coal, enough to fill a train hundreds of kilometres long! And here's something surprising: when used fuel comes out of a reactor, only about one atom in twenty has actually been split. The rest is still there. The page puts a small heap of uranium beside a mountain of coal.",
   grown="3 GW thermal (≈1 GWe at 33%) × 1 yr / (200 MeV per fission) × 235 g/mol: 1153 kg split a year; coal at 24 MJ/kg: 3.94 Mt. Discharge burnup 45 GWd/t means 4.74% of heavy atoms split (Shippingport, 1957, the first US commercial plant). A 300 MW core gives 115 kg and is caught. The drawing sets the year's split uranium beside the year's coal.",
   draw=DR(["",r"""
    g.shadowColor='#5aa8ff'; g.shadowBlur=20; slab(g,cam,-1.9,-1.6,-.15,.15,-1,-.7,'#5aa8ff',.95); g.shadowBlur=0; mono(g,'1153 kg',cam([-2.1,0,-.5]),A,13);
    for(let i=0;i<260;i++){ const a=i*2.399, r=Math.sqrt(i)*.07, h=Math.max(0,1.4-r*1.2); dot(g,cam([.9+r*Math.cos(a)*.9,r*Math.sin(a)*.4,-1+h*((i*.37)%1)]),3,'#333'); }
    mono(g,'3.94 million tonnes of coal',cam([.3,0,.7]),A,13); mono(g,'spent fuel: only 4.74% of its atoms split',cam([-2.3,0,1.35]),A,15);
    """+TL('1153 kg split a year · 3.94 Mt of coal','one year of a 1 GW plant: a small glowing block of uranium beside a mountain of coal')+r"""
    return 'a small glowing blue block beside a huge heap of dark coal'; """]))

sp(n='09', slot=9, when=2011, who='out 2 · decay heat', mode='reactor', slug='decay-heat-after-shutdown', name='The Heat That Won’t Switch Off', check='R.checkDecay()', zoom=1.35, blurb=B_,
   eli5="When you shut a reactor down, the splitting stops, but the broken bits of atom keep falling apart and making heat, like a stove's coils staying hot after you turn it off, only much more! One second after shutdown it's still making about 6% of its full power; an hour later, about 1%, still enough to boil away its cooling water if the pumps stop. That's exactly what went wrong at Fukushima in 2011 when a tsunami knocked out the power for the pumps. The page plots the heat fading after the switch-off.",
   grown="Way–Wigner (1948): P/P₀ ≈ 0.0622[t^−0.2 − (t+T)^−0.2] after operating time T = 1 yr: 6.02% at 1 s, 1.01% at 1 h, 30.4 MW from a 3000 MW core. Fukushima Daiichi units 1–3 lost cooling on 11 March 2011 and melted. A coefficient ten times low gives 0.10% and is caught. The drawing plots the fading curve on a log time axis with the core's glow dimming.",
   draw=DR(["",r"""
    const P=[]; for(let lg=0;lg<=6;lg+=.05){ const tt=Math.pow(10,lg), p=0.0622*(Math.pow(tt,-.2)-Math.pow(tt+3.15576e7,-.2)); P.push(cam([-2.2+lg/6*4.2,0,-1+p/0.07*2])); } line(g,P,'#ff9a5a',3);
    const lg=((t*.15)%1)*6, tt=Math.pow(10,lg), p=0.0622*(Math.pow(tt,-.2)-Math.pow(tt+3.15576e7,-.2)); BALL(g,cam([-2.2+lg/6*4.2,0,-1+p/0.07*2]),7,'#ffffff');
    g.shadowColor='#ff7a3a'; g.shadowBlur=10+400*p; BALL(g,cam([1.6,0,.6]),20,'#ff7a3a'); g.shadowBlur=0;
    mono(g,(p*100).toFixed(2)+'% of full power after '+(tt<3600?tt.toFixed(0)+' s':(tt/3600).toFixed(1)+' h'),cam([-2.3,0,1.35]),A,15); mono(g,'1 s: 6.02% · 1 h: 1.01% (30.4 MW)',cam([-2.3,0,-1.35]),B,13);
    """+TL('P/P₀ = 0.0622[t^−0.2 − (t+T)^−0.2]','decay heat after shutdown on a log time axis · the core keeps glowing')+r"""
    return 'an orange curve sloping down across a log time axis, a white marker riding it, and an orange core dimming slowly'; """]))

sp(n='10', slot=10, when=1944, who='out 3 · the xenon pit', mode='reactor', slug='xenon-pit', name='The Poison That Grows After Shutdown', check='R.checkXenon()', zoom=1.35, blurb=B_,
   eli5="One of the broken bits from splitting uranium turns, after a few hours, into xenon, a gas that's the greediest neutron-eater ever found. While the reactor runs, neutrons burn the xenon away as fast as it forms. But switch the reactor off, and the xenon keeps piling up, for about 11 hours, so much that the reactor may not be able to start again until it fades. Operators call it the xenon pit. In 1944 it mysteriously stalled the first big reactor at Hanford! The page plots the xenon rising and falling after shutdown.",
   grown="I-135 (6.57 h) → Xe-135 (9.14 h; the strongest neutron absorber known). After shutdown from zero xenon the buildup peaks at t = ln(λ_I/λ_X)/(λ_I − λ_X) = 11.13 h (from equilibrium the peak falls near 11 h too). Hanford's B Reactor stalled within hours of start-up in September 1944; John Wheeler identified xenon. An iodine half-life of 65.7 h pushes the peak to 30.21 h and is caught. The drawing plots iodine falling and xenon rising then falling.",
   draw=DR(["const lI=Math.LN2/6.57, lX=Math.LN2/9.14;",r"""
    const I=[], X_=[]; for(let h=0;h<=48;h+=.5){ const x=-2.2+h/48*4.4; I.push(cam([x,0,-1+Math.exp(-lI*h)*1.8])); X_.push(cam([x,0,-1+lI/(lX-lI)*(Math.exp(-lI*h)-Math.exp(-lX*h))*1.8/0.44])); } line(g,I,'#c8e8ff',2.5); line(g,X_,'#c89aff',3.5);
    const tp=Math.log(lI/lX)/(lI-lX); line(g,[cam([-2.2+tp/48*4.4,0,-1]),cam([-2.2+tp/48*4.4,0,1.0])],'#ffd06a',1.5); mono(g,'peak 11.13 h',cam([-2.2+tp/48*4.4+.05,0,1.05]),'#ffd06a',13);
    const h=((t*.2)%1)*48; mono(g,h.toFixed(0)+' h after shutdown',cam([1.0,0,-1.25]),B,12); mono(g,'iodine-135 (pale) → xenon-135 (violet)',cam([-2.3,0,1.35]),A,15);
    """+TL('t = ln(λ_I/λ_X)/(λ_I − λ_X) = 11.13 h','after shutdown: iodine (pale) decays into xenon (violet), which piles up, peaks, then fades')+r"""
    return 'a pale curve falling from the top-left and a violet hump rising to a peak near the left-centre, a gold line marking the peak'; """]))

sp(n='11', slot=11, when=1986, who='out 4 · past one dollar', mode='reactor', slug='past-one-dollar', name='When the Brake Comes Off', check='R.checkPromptCrit()', zoom=1.35, blurb=B_,
   eli5="The late neutrons only keep things slow if the extra push stays small. Engineers measure the push in 'dollars': one dollar is exactly enough that the fast neutrons alone can keep the chain growing. Past that, the late neutrons don't matter anymore, and the brake comes off. At Chernobyl in 1986, a badly designed reactor during a test got pushed past that line: the power jumped thousands of times in a few seconds, and steam blew the reactor apart. This page is marked AMBER because the size of that push is worked out afterwards, not measured. The page shows the power curve before and after one dollar.",
   grown="Reactivity in dollars, ρ/β. Past $1 the reactor is prompt critical: T ≈ L/(ρ − β). At $1.5 with L = 10⁻³ s (graphite): T = 0.308 s, ×17154 in 3 s. Chernobyl unit 4, April 1986: a positive void coefficient and graphite-tipped rods drove a prompt-critical excursion and a steam explosion (AMBER: the reactivity inserted is reconstructed). Half a dollar is not prompt critical and is caught. The drawing compares a power curve at $0.5 with one at $1.5.",
   draw=DR(["",r"""
    const s=((t*.3)%1)*3; const P=[], Q=[]; for(let x=0;x<=s;x+=.02){ const X_=-2.2+x/3*4.4; P.push(cam([X_,0,-1+Math.min(2.3,(Math.exp(x/0.308)-1)/17154*2.3)])); Q.push(cam([X_,0,-1+x*.03])); }
    if(P.length>1) line(g,P,'#ff5a5a',4); if(Q.length>1) line(g,Q,'#5aa8ff',3);
    mono(g,'$1.5: period 0.308 s · ×17154 in 3 s',cam([-2.3,0,1.35]),'#ff8a8a',15); mono(g,'$0.5: still steered by the late neutrons (blue)',cam([-2.3,0,1.08]),A,13); mono(g,'AMBER: Chernobyl’s push is reconstructed',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('T = L/(ρ − β) = 0.308 s at 1.5 dollars','past one dollar (red) against below it (blue) · AMBER')+r"""
    return 'a red curve rocketing upward at the end beside a nearly flat blue line'; """]))

sp(n='12', slot=12, when=1934, who='out 5 · the blue glow', mode='reactor', slug='cherenkov-glow', name='Faster Than Light, in Water', check='R.checkCherenkov()', zoom=1.35, blurb=B_,
   eli5="Look into the pool around a research reactor and the water glows an eerie blue. Why? Light goes slower in water than in empty space, and some electrons thrown out by the reactor go faster than light does in water! When that happens, they make a cone of light, the way a jet going faster than sound makes a sonic boom. Nothing breaks the real speed of light: they're just beating light's slowed-down speed in water. The page shoots electrons through water, each trailing a cone of blue.",
   grown="Cherenkov condition v > c/n: with n = 1.33, β > 0.752, so electrons need kinetic energy above 0.511 MeV × (γ − 1) = 264 keV; the cone angle is cos θ = 1/(nβ) (Cherenkov, 1934; theory by Frank and Tamm). A vacuum index of 1.0 needs infinite energy and is caught. The drawing sends electrons through water trailing blue cones, with the threshold marked.",
   draw=DR(["",r"""
    for(let i=0;i<5;i++){ const u=((t*.4+i*.2)%1), x=-2.2+u*4.4, z=-.8+i*.4; dot(g,cam([x,0,z]),5,'#ffffff'); for(let s=0;s<8;s++){ const b=x-s*.25, w=s*.12; line(g,[cam([b,0,z+w]),cam([b-.05,0,z+w+.03])],'rgba(90,168,255,'+(.8-s*.09).toFixed(2)+')',3); line(g,[cam([b,0,z-w]),cam([b-.05,0,z-w-.03])],'rgba(90,168,255,'+(.8-s*.09).toFixed(2)+')',3); } }
    mono(g,'v > c/1.33 = 0.752c → above 264 keV',cam([-2.3,0,1.35]),A,15); mono(g,'each electron trails a cone of blue light',cam([-2.3,0,-1.35]),B,13);
    """+TL('T > 0.511 MeV (1/√(1 − 1/n²) − 1) = 264 keV','electrons racing through water faster than light does there, each trailing a blue cone')+r"""
    return 'white dots streaking left to right, each dragging a V-shaped wake of blue light'; """]))

sp(n='13', slot=13, when=1956, who='out 6 · neutrinos', mode='reactor', slug='reactor-antineutrinos', name='The Ghost Source', check='R.checkAntinu()', zoom=1.35, blurb=B_,
   eli5="The broken bits of atom inside a reactor keep falling apart, and every time, they throw out a ghostly particle, an antineutrino, that goes straight through walls, the ground, even the whole Earth, almost never touching anything. A big reactor sends out about half a trillion trillion of them every second! In 1956, two scientists put a giant tank of liquid next to a reactor and caught a few of them: the first time anyone had ever detected a neutrino. The page shows them streaming out through everything.",
   grown="3 GW / 200 MeV = 9.36×10¹⁹ fissions/s; about 6 β decays (antineutrinos) per fission: 5.62×10²⁰ s⁻¹. Cowan and Reines, Savannah River, 1956: inverse beta decay ν̄ + p → n + e⁺ in water with cadmium (Reines's Nobel, 1995). Today such detectors can watch a reactor from outside. 0.6 per fission is caught. The drawing streams antineutrinos out of the core through its walls and through the Earth.",
   draw=DR(["const r=R.lcg(13); const N=[]; for(let i=0;i<120;i++) N.push([r()*6.283,r(),r()]);",r"""
    slab(g,cam,-.35,.35,-.35,.35,-.4,.4,'#14306a',.6); g.shadowColor='#5aa8ff'; g.shadowBlur=30; BALL(g,cam([0,0,0]),16,'#5aa8ff'); g.shadowBlur=0;
    for(const q of N){ const d=((t*.5+q[1])%1)*2.6; dot(g,cam([d*Math.cos(q[0]),0,d*Math.sin(q[0])*.6]),2.5,'rgba(220,240,255,.85)'); }
    mono(g,'5.62×10²⁰ antineutrinos a second',cam([-2.3,0,1.35]),A,15); mono(g,'through the walls, the ground, the planet · caught in 1956',cam([-2.3,0,-1.35]),B,13);
    """+TL('9.36×10¹⁹ fissions/s × 6 = 5.62×10²⁰ per second','a reactor core streaming antineutrinos out through its shielding in every direction')+r"""
    return 'a glowing blue core inside a dark box with tiny white dots streaming out in all directions'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='reactor', slug='critic-of-the-reactor', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because part of it is worked out after the fact. It throws out three ideas. 'Switching a reactor off makes it cold': no, it's still making 6% of its power a second later. 'Neutrons are born slow': no, they're born about a hundred million times too fast and have to be slowed down. And 'any extra push makes a reactor run away in a blink': no, below one dollar the late neutrons keep it slow. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 11; LIT the rest); claims tested by the pages' functions: accepted 'delayed neutrons make a reactor steerable' (inhour vs prompt, computed) and 'most uranium in spent fuel was never split' (page 8 re-run); rejected 'shutting down makes it cold' (6.0% at 1 s), 'fission neutrons are born slow' (8×10⁷ times thermal), 'below one dollar it runs away in a blink' (at ρ = 0.005 the period is 6.1 s, computed). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('reactor',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'off is not cold',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the inhour equation · weakest: the excursion past one dollar',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/reactor_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv14=slot_svg
def slot_svg(slot, when, who): return _sv14(slot,when,who).replace('radioactivity','the reactor')
