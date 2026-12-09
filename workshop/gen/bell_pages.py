exec(open('/home/claude/mayhem/hole_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("hole:['#050302','#3a2410']};","hole:['#050302','#3a2410'],bell:['#060a14','#2a3a7a']};")
INK = INK.replace("} else if(mode==='hole'){", "} else if(mode==='bell'){ g.globalAlpha=.22; for(let i=0;i<24;i++){ const x=(i*97.3)%k2.w, y=(i*53.9)%k2.h; g.strokeStyle=i%2?'#7affd8':'#ff7ad8'; g.beginPath(); g.moveTo(x,y); g.lineTo(k2.w-x,k2.h-y); g.stroke(); } } else if(mode==='hole'){",1)
assert INK!=_o and "mode==='bell'" in INK
ART = ART.replace("const P={hole:","const P={bell:['#1a2a5a','#060a14','#02040a'],hole:")
ART = ART.replace("||kind==='hole'){","||kind==='hole'||kind==='bell'){")
assert "bell:['#1a2a5a'" in ART and "kind==='bell'" in ART
QX=r"""const PAIR=(g,cam,p,q,t)=>{ BALL(g,cam(p),7,'#7affd8'); BALL(g,cam(q),7,'#ff7ad8'); const P=[]; for(let i=0;i<=30;i++){ const k=i/30; P.push(cam([p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k+.05*Math.sin(k*18+t*4),p[2]+(q[2]-p[2])*k])); } line(g,P,'rgba(200,180,255,.45)',1.5); };
const POL=(g,cam,p,ang,col)=>{ line(g,[cam([p[0]-.25*Math.cos(ang),0,p[2]-.25*Math.sin(ang)]),cam([p[0]+.25*Math.cos(ang),0,p[2]+.25*Math.sin(ang)])],col,4); };"""
def DQ(body, flat=False):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('bell',[b0, DK+RX+FX+SX+CX+HX+QX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1964, who='in 1 · the classical bound', mode='bell', slug='chsh-classical-bound', name='Every Hidden Plan Tops Out at Two', check='R.checkClassical()', zoom=1.35, blurb=B_,
   eli5="Imagine two twins who agree on a secret plan before they're separated: 'if they ask me question A, I'll say yes; if B, I'll say no.' Then each is quizzed in a different city. Scientists invented a score for how well their answers match across four combinations of questions. If the twins only use pre-agreed plans, the score can never go above 2, however clever the plan. We checked: there are only sixteen possible plans, and we tried every single one. The page flips through all sixteen plans and keeps the best score.",
   grown="Local hidden variables: each particle carries outcomes A(a), A(a′), B(b), B(b′) ∈ {±1}. S = A(a)B(b) − A(a)B(b′) + A(a′)B(b) + A(a′)B(b′) = A(a)[B(b) − B(b′)] + A(a′)[B(b) + B(b′)] = ±2 for every one of the 16 deterministic plans; mixtures average to |S| ≤ 2 (Bell 1964; CHSH 1969). Three settings each counted as two gives {F:checkClassical(3)#2} plans and is caught. The drawing cycles through the 16 plans, scoring each.",
   draw=DQ(["",r"""
    const m=Math.floor(this.f/30)%16, Aa=[m&1?1:-1,m&2?1:-1], B2=[m&4?1:-1,m&8?1:-1], s=Aa[0]*B2[0]-Aa[0]*B2[1]+Aa[1]*B2[0]+Aa[1]*B2[1];
    [Aa[0],Aa[1],B2[0],B2[1]].forEach((v,i)=>{ const x=-1.8+i*.9+(i>1?.4:0); slab(g,cam,x-.2,x+.2,-.2,.2,-.6,-.6+(v>0?.8:.3),v>0?'#7affd8':'#ff7ad8',.9); mono(g,['a','a′','b','b′'][i]+(v>0?' +1':' −1'),cam([x-.25,0,-.9]),A,13); });
    mono(g,'plan '+(m+1)+' of 16: S = '+s,cam([-2.3,0,1.35]),A,16); mono(g,'best of all 16: 2',cam([-2.3,0,1.05]),B,13);
    """+TL('|S| ≤ 2 for every one of 16 local plans','four pre-set answers (Alice’s two, Bob’s two) and the score they make · every plan scores ±2')+r"""
    return 'four bars, teal for +1 and pink for −1, changing as the plans cycle, with a score of plus or minus two'; """]))

sp(n='02', slot=2, when=1951, who='in 2 · the singlet', mode='bell', slug='singlet-correlation', name='Opposite, by the Cosine', check='R.checkSinglet()', zoom=1.35, blurb=B_,
   eli5="Now imagine two tiny particles made together so their spins always cancel out. Measure both the same way and they always disagree: one says up, the other down. Measure them at right angles and their answers have nothing to do with each other. And in between, how much they agree follows a smooth curve, the cosine wave you might have seen in maths class. That smooth curve is the key to everything on this shelf. The page plots how much the two agree as the angle between the measurements turns.",
   grown="Singlet |ψ⁻⟩ = (|↑↓⟩ − |↓↑⟩)/√2: E(a,b) = ⟨σ_a ⊗ σ_b⟩ = −cos(a − b): −1 at 0°, 0 at 90°, +1 at 180° (Bohm's spin version of the EPR pair, 1951). Reading 60° as 90° gives a correlation of {F:checkSinglet(60)#2} and is caught. The drawing plots the cosine against the angle between the two measurements, beside the straight-line zigzag the best hidden-variable model can manage.",
   draw=DQ(["",r"""
    const X=a=>-2.2+a/180*4.4, Y=v=>v*.9; const P=[], Q=[]; for(let a=0;a<=180;a+=2){ P.push(cam([X(a),0,Y(-Math.cos(a*Math.PI/180))])); Q.push(cam([X(a),0,Y(-1+2*a/180)])); } line(g,Q,'rgba(255,122,216,.6)',2); line(g,P,'#7affd8',3.5);
    const a=((t*20)%180); BALL(g,cam([X(a),0,Y(-Math.cos(a*Math.PI/180))]),6,'#ffffff'); line(g,[cam([-2.2,0,0]),cam([2.2,0,0])],'rgba(255,255,255,.2)',1);
    mono(g,'E = −cos(a − b): −1, 0, +1 at 0°, 90°, 180°',cam([-2.3,0,1.35]),A,15); mono(g,'teal: quantum · pink: best straight-line hidden plan',cam([-2.3,0,-1.25]),B,12);
    """+TL('E(a,b) = −cos(a − b)','correlation against the angle between the two measurements · the cosine bulges beyond any straight-line local model')+r"""
    return 'a smooth teal S-curve from bottom left to top right beside a straight pink diagonal, a white dot riding the curve'; """],flat=True))

sp(n='03', slot=3, when=1969, who='in 3 · four angles', mode='bell', slug='chsh-four-angles', name='Four Settings That Break the Rule', check='R.checkAngles()', zoom=1.35, blurb=B_,
   eli5="Here's the trick that beats the twins. Alice measures at 0 or 90 degrees, Bob at 45 or 135 degrees, so every pair of measurements is 45 or 135 degrees apart. At those angles, the cosine curve sits furthest from the straight line any hidden plan can manage. Add up the four scores, and you get about 2.83, more than the 2 that any pre-agreed plan can ever reach! The page sets up the four polarisers and adds up the score.",
   grown="a = 0°, a′ = 90°, b = 45°, b′ = 135°: each |E| = cos 45° = 1/√2 and the signs align, so |S| = 4/√2 = 2√2 = 2.8284. Bob's second angle at 90° gives {F:checkAngles(90)}, over 2 but short of 2√2, and is caught. The drawing sets Alice's two polarisers and Bob's two at their angles, with the source between.",
   draw=DQ(["",r"""
    PAIR(g,cam,[-.6,0,0],[.6,0,0],t); [[0,'#7affd8'],[90,'#7affd8']].forEach(([a,c],i)=>{ POL(g,cam,[-1.6,0,.5-i],a*Math.PI/180,c); mono(g,'Alice '+a+'°',cam([-2.3,0,.75-i]),A,12); }); [[45,'#ff7ad8'],[135,'#ff7ad8']].forEach(([a,c],i)=>{ POL(g,cam,[1.6,0,.5-i],a*Math.PI/180,c); mono(g,'Bob '+a+'°',cam([1.4,0,.75-i]),A,12); });
    mono(g,'|S| = 4/√2 = 2.8284 > 2',cam([-2.3,0,1.35]),A,16);
    """+TL('a = 0°, a′ = 90°, b = 45°, b′ = 135° → |S| = 2.8284','an entangled pair between Alice’s two polariser settings (teal) and Bob’s two (pink)')+r"""
    return 'a teal and a pink ball joined by a wavy line, with two teal bars on the left and two pink bars on the right at different angles'; """]))

sp(n='04', slot=4, when=1980, who='in 4 · the ceiling', mode='bell', slug='tsirelson-ceiling', name='Nature’s Own Speed Limit: 2√2', check='R.checkTsirelson()', zoom=1.35, blurb=B_,
   eli5="If quantum particles can beat 2, how high can they go? Could some clever choice of angles reach 3, or even 4? We searched every angle combination, one degree at a time, millions of them, and the highest score that ever comes out is exactly 2.8284, which is 2 times the square root of 2. A scientist named Boris Tsirelson proved in 1980 that quantum physics can never go higher. So there's a floor at 2 for hidden plans, and a ceiling at 2.83 for quantum. The page scans the angles and shows the score topping out.",
   grown="Maximum of |S| over a′, b, b′ (a = 0) on a 1° grid (b′ every 3°): 2.8284 = 2√2; analytically ‖CHSH operator‖ ≤ 2√2 (Tsirelson, 1980). A 10° grid misses the peak, reaching {F:checkTsirelson(10)}, and is caught (the test that coarse searching underestimates). The drawing sweeps Bob's angle, plotting the best S found so far.",
   draw=DQ(["",r"""
    const X=b=>-2.2+b/180*4.4, Y=s=>-1+(s+3)/6*2.2, d=Math.PI/180; const P=[]; for(let b=0;b<=180;b+=2){ let m=0; for(let a2=0;a2<180;a2+=10) for(let b2=0;b2<180;b2+=10) m=Math.max(m,Math.abs(-Math.cos(-b*d)+Math.cos(-b2*d)-Math.cos((a2-b)*d)-Math.cos((a2-b2)*d))); P.push(cam([X(b),0,Y(m)])); } line(g,P,'#7affd8',3);
    [[2,'rgba(255,122,216,.8)','classical 2'],[2*Math.SQRT2,'#ffffff','2√2 = 2.8284'],[4,'rgba(255,208,106,.7)','4 (never)']].forEach(([v,c,l])=>{ line(g,[cam([-2.2,0,Y(v)]),cam([2.2,0,Y(v)])],c,1.5); mono(g,l,cam([1.4,0,Y(v)+.08]),c,12); });
    mono(g,'best |S| for each angle of Bob’s',cam([-2.3,0,1.35]),A,15); mono(g,'Bob’s first angle →',cam([.8,0,-1.3]),B,12);
    """+TL('max |S| = 2√2 = 2.8284 (Tsirelson)','the best score found for each of Bob’s angles · it touches 2√2 and never 4')+r"""
    return 'a teal curve rising to touch a white line at 2.83, between a pink line at 2 and a gold line at 4'; """],flat=True))

sp(n='05', slot=5, when=1972, who='in 5 · photons', mode='bell', slug='photon-polariser-pairs', name='Through the Polarisers', check='R.checkMalus()', zoom=1.35, blurb=B_,
   eli5="Most real experiments use pairs of light particles instead of spinning particles. Each one meets a filter called a polariser, like the lenses in some sunglasses, which either lets it through or blocks it. For an entangled pair, the chance that both do the same thing depends on the angle between their two filters. At 22 and a half degrees, they agree about 85 times in a hundred. Put those odds into the score, and you get the same 2.83. The page sends photon pairs through tilted filters.",
   grown="Polarisation-entangled photons: P(same) = cos²(θ_A − θ_B), correlation E = 2cos²θ − 1 = cos 2θ; at 22.5°: P = 0.85355, E = 0.70711, and four settings 22.5° apart give S = 2.8284 (Freedman and Clauser, 1972, first test with photons). 45° read as 22.5° gives {F:checkMalus(45)} and is caught. The drawing sends pairs to two tilted polarisers, flashing when they pass.",
   draw=DQ(["const r=R.lcg(5);",r"""
    POL(g,cam,[-1.6,0,0],0,'#7affd8'); POL(g,cam,[1.6,0,0],22.5*Math.PI/180,'#ff7ad8'); const u=(t*.8)%1; if(u<.9){ BALL(g,cam([-u*1.6,0,0]),5,'#7affd8'); BALL(g,cam([u*1.6,0,0]),5,'#ff7ad8'); } else { const pass=r()<.85355; mono(g,pass?'same':'different',cam([-.3,0,.4]),pass?'#7affd8':'#ff9a9a',14); }
    mono(g,'P(same) = cos² 22.5° = 0.85355',cam([-2.3,0,1.35]),A,15); mono(g,'S = 4 × 0.70711 = 2.8284',cam([-2.3,0,-1.35]),B,13);
    """+TL('P = cos² 22.5° = 0.85355','photon pairs flying to two polarisers 22.5° apart, agreeing 85% of the time')+r"""
    return 'two small balls flying apart toward a teal bar and a tilted pink bar, a word flashing same or different'; """]))

sp(n='06', slot=6, when=1980, who='in 6 · no signalling', mode='bell', slug='no-signalling-marginals', name='Spooky, But It Can’t Send a Message', check='R.checkNoSignal()', zoom=1.35, blurb=B_,
   eli5="Entanglement sounds like it could send secret messages instantly: Alice turns her filter, and Bob's particle knows! But look only at Bob's results: no matter what Alice does, Bob sees a perfectly random fifty-fifty, heads or tails. The connection only shows up later, when Alice and Bob compare their lists using ordinary phone calls, which can't go faster than light. So entanglement is real, and strange, but it can't be used to send a message. The page shows Bob's coin staying fair whatever Alice does.",
   grown="Marginal P_B(+1 | a, b) = Σ_x P(x, +1 | a, b) = 1/2 for every a: Alice's choice is invisible in Bob's data alone (no-signalling; Ghirardi, Rimini and Weber, 1980). A model leaking Alice's setting into Bob's statistics shifts his side by {F:checkNoSignal(0.2)} and is caught. The drawing turns Alice's dial while Bob's tally stays at half.",
   draw=DQ(["",r"""
    const a=(t*.5)%6.283; POL(g,cam,[-1.5,0,0],a,'#7affd8'); mono(g,'Alice turns',cam([-2.2,0,-.5]),A,12); slab(g,cam,1.0,1.4,-.2,.2,-.6,-.6+.8,'#ff7ad8',.9); slab(g,cam,1.6,2.0,-.2,.2,-.6,-.6+.8,'#ff7ad8',.6); mono(g,'Bob +1: 0.5   −1: 0.5',cam([.9,0,.4]),A,13);
    mono(g,'P(Bob = +1) = 0.5 for every setting of Alice’s',cam([-2.3,0,1.35]),A,15); mono(g,'the pattern appears only when the lists meet',cam([-2.3,0,-1.35]),B,13);
    """+TL('Σ_x P(x, +1 | a, b) = 1/2 for every a','Alice’s polariser turning while Bob’s two outcome bars stay equal')+r"""
    return 'a teal bar turning on the left and two equal pink bars on the right that never change'; """]))

sp(n='07', slot=7, when=1964, who='CENTRE · the violation', mode='bell', slug='bell-violation', name='The Centre: Two Against 2√2', check='R.checkViolation()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Any world where particles carry hidden plans, and nothing travels faster than light, must score 2 or less. Quantum physics predicts 2.83. That's not a small difference in some tiny decimal place; it's a clear line in the sand. Even messy, noisy experiments can cross it, as long as they're at least about seven-tenths clean. So it's a test that nature itself can take, and the next pages show nature taking it. The page puts the two answers side by side with the line between them.",
   grown="Local realism: |S| ≤ 2. Quantum: 2√2 = 2.8284, 41.4% over. With visibility V (Werner-state noise) S = 2√2V, violating while V > 1/√2 = 0.7071. Visibility 0.6 gives {F:checkViolation(0.6)}, below the bound, and 0.9 gives {F:checkViolation(0.9)}: both are caught as not the ideal value. The drawing raises S against visibility, crossing the classical line at 0.7071.",
   draw=DQ(["",r"""
    const X=v=>-2.2+v*4.4, Y=s=>-1+s/3*2.2; line(g,[cam([-2.2,0,Y(2)]),cam([2.2,0,Y(2)])],'#ff7ad8',2.5); mono(g,'local hidden plans: at most 2',cam([-2.2,0,Y(2)+.1]),'#ff7ad8',13);
    const P=[]; for(let v=0;v<=1;v+=.01) P.push(cam([X(v),0,Y(2*Math.SQRT2*v)])); g.shadowColor='#7affd8'; g.shadowBlur=12; line(g,P,'#7affd8',4); g.shadowBlur=0; BALL(g,cam([X(1),0,Y(2.8284)]),9,'#ffffff'); BALL(g,cam([X(.7071),0,Y(2)]),7,'#ffd06a');
    mono(g,'2√2 = 2.8284',cam([X(1)-.7,0,Y(2.8284)+.15]),A,14); mono(g,'crosses at V = 0.7071',cam([X(.7071)-.5,0,Y(2)-.3]),'#ffd06a',13); mono(g,'visibility →',cam([1.2,0,-1.25]),B,12);
    """+TL('|S| = 2√2 V > 2 when V > 0.7071','the quantum score rising with how clean the pairs are, crossing the classical line (pink)')+r"""
    return 'a glowing teal line rising from the lower left, crossing a pink horizontal line at a gold point and ending at a white point'; """],flat=True))

sp(n='08', slot=8, when=1982, who='out 1 · Aspect', mode='bell', slug='aspect-1982', name='Orsay, 1982: Forty-Six Sigma', check='R.checkAspect()', zoom=1.35, blurb=B_,
   eli5="In 1982, a scientist named Alain Aspect and his team in France did the experiment for real, with pairs of light particles from glowing calcium atoms. Their score came out at 2.697, very close to what quantum physics predicted, and way past the twins' limit of 2. They were so sure that the chance of a fluke was basically zero: forty-six times their measurement wobble! Forty years later, it won the Nobel Prize. The page plots their result against the line.",
   grown="Aspect, Grangier and Roger (1982): S = 2.697 ± 0.015 against the quantum prediction for their efficiencies, 2.70 ± 0.05: 46.47 σ over 2. Settings switched during flight later that year (Aspect, Dalibard, Roger). Nobel 2022 with Clauser and Zeilinger. S = 2.07 gives {F:checkAspect(2.07)} σ and is caught. The drawing plots the measured S with its error bar against 2 and 2√2.",
   draw=DQ(["",r"""
    const X=s=>-2.2+(s-1.8)/1.2*4.4; [[2,'#ff7ad8','2'],[2.8284,'#ffffff','2√2']].forEach(([v,c,l])=>{ line(g,[cam([X(v),0,-.9]),cam([X(v),0,.9])],c,1.5); mono(g,l,cam([X(v)-.05,0,1.0]),c,13); });
    line(g,[cam([X(2.682),0,0]),cam([X(2.712),0,0])],'#7affd8',5); BALL(g,cam([X(2.697),0,0]),8,'#7affd8'); mono(g,'Aspect: 2.697 ± 0.015',cam([X(2.697)-.6,0,-.3]),'#7affd8',14);
    mono(g,'46.47 standard deviations over 2',cam([-2.3,0,1.35]),A,15);
    """+TL('(2.697 − 2)/0.015 = 46.47σ','Aspect’s measured S, its tiny error bar, far past the classical 2')+r"""
    return 'a number line with a pink mark at 2, a white mark at 2.83, and a teal point with a small bar just below the white mark'; """]))

sp(n='09', slot=9, when=2015, who='out 2 · Delft', mode='bell', slug='delft-loophole-free', name='Delft, 2015: No Loopholes', check='R.checkDelft()', zoom=1.35, blurb=B_,
   eli5="Some people said the old experiments had sneaky gaps: maybe the detectors missed too many particles, or maybe the two sides could secretly signal each other. In 2015, scientists in the Netherlands closed both gaps at once, using tiny electrons trapped in diamonds over a kilometre apart, and choosing what to measure randomly at the last moment. It was slow work, only 245 good tries, but the score still came out above 2. Groups in Vienna and the USA got the same answer that year. The page shows the two diamond labs and their link.",
   grown="Hensen et al. (Delft, 2015): NV-centre electron spins 1.28 km apart, entanglement heralded by photons, fast random settings, high-efficiency spin readout: 245 trials, S = 2.42 ± 0.20 (2.10 σ, p = 0.039). Photonic loophole-free tests in Vienna and at NIST followed weeks later. S = 2.04 gives {F:checkDelft(2.04)} σ and is caught. The drawing shows the two stations, the photon link, and S with its wide error bar.",
   draw=DQ(["",r"""
    slab(g,cam,-2.0,-1.4,-.2,.2,-.3,.3,'#2a3a7a',.9); slab(g,cam,1.4,2.0,-.2,.2,-.3,.3,'#2a3a7a',.9); BALL(g,cam([-1.7,0,0]),6,'#7affd8'); BALL(g,cam([1.7,0,0]),6,'#ff7ad8');
    const u=(t*.6)%1; dot(g,cam([-1.4+u*1.4,0,.05]),4,'#ffffff'); dot(g,cam([1.4-u*1.4,0,.05]),4,'#ffffff'); BALL(g,cam([0,0,0]),5,'#ffd06a');
    mono(g,'1.28 km apart · 245 trials',cam([-2.3,0,1.35]),A,15); mono(g,'S = 2.42 ± 0.20 · 2.10 σ',cam([-2.3,0,-1.35]),B,14);
    """+TL('(2.42 − 2)/0.20 = 2.10σ, p = 0.039','two diamond labs whose photons meet in the middle to herald entanglement')+r"""
    return 'two dark boxes far apart with teal and pink dots inside, white photons travelling to a gold meeting point between them'; """]))

sp(n='10', slot=10, when=2015, who='out 3 · the race', mode='bell', slug='station-light-time', name='Faster Than Light Could Tell', check='R.checkLight()', zoom=1.35, blurb=B_,
   eli5="To be sure the two labs couldn't secretly signal each other, each one had to pick its question and get its answer in less time than light takes to travel between them. Light covers 1.28 kilometres in about four millionths of a second, and the labs finished their measurements in about three point seven millionths. Just in time! That way, no signal, even one going at light speed, could have warned the other side. The page races a beam of light against the measurement clock.",
   grown="Separation 1.28 km: light time 4.270 μs. Each station's random-number choice plus spin readout took about 3.7 μs, finishing inside the window, so the two measurements were space-like separated. 12.8 km gives {F:checkLight(12.8)} μs and is caught. The drawing races a light pulse across the gap against each station's measurement bar.",
   draw=DQ(["",r"""
    const u=(t*.3)%1; line(g,[cam([-2,0,0]),cam([2,0,0])],'rgba(255,255,255,.2)',1); BALL(g,cam([-2+4*u,0,0]),6,'#ffd06a'); const m=Math.min(1,u/(3.7/4.27)); slab(g,cam,-2.1,-2.1+.8*m,-.1,.1,-.7,-.6,'#7affd8',.9); slab(g,cam,1.3,1.3+.8*m,-.1,.1,-.7,-.6,'#ff7ad8',.9);
    mono(g,'light across 1.28 km: 4.270 μs',cam([-2.3,0,1.35]),A,15); mono(g,'each measurement done in about 3.7 μs (bars)',cam([-2.3,0,-1.35]),B,13);
    """+TL('1.28 km / c = 4.270 μs','a light pulse (gold) racing between the stations while each finishes its measurement (bars) first')+r"""
    return 'a gold dot crossing a line between two stations while a teal bar and a pink bar fill before it arrives'; """]))

sp(n='11', slot=11, when=1997, who='out 4 · teleportation', mode='bell', slug='quantum-teleportation', name='Moving a State With Two Bits', check='R.checkTeleport()', zoom=1.35, blurb=B_,
   eli5="Teleportation sounds like science fiction, but it's real for tiny particles: using a shared entangled pair plus two ordinary bits of information, like two coin flips sent by phone, you can make a faraway particle take on the exact condition of one in your lab, while yours loses it. Nothing travels faster than light, because the two bits have to arrive first. Without entanglement, the best you could do is get it right about two-thirds of the time. The page sends the state across.",
   grown="Bennett et al. (1993): a Bell measurement on the input and one half of a pair, 2 classical bits, and a Pauli correction recreate the state exactly at the other half (first done by Bouwmeester et al. and Boschi et al., 1997). Without entanglement, measure-and-prepare averages fidelity (1 + ⟨n_z²⟩)/2 = 2/3 = 0.6667; beating it certifies the link. Qutrits read as qubits give {F:checkTeleport(3)} and are caught. The drawing moves a spinning arrow across via the pair and two bits.",
   draw=DQ(["",r"""
    PAIR(g,cam,[-.3,0,-.6],[1.6,0,-.6],t); const u=(t*.25)%1, a=t*2; if(u<.5){ ARROW(g,cam,[-1.6,0,.3],[-1.6+.4*Math.cos(a),0,.3+.4*Math.sin(a)],'#ffffff',3); } else { ARROW(g,cam,[1.6,0,.3],[1.6+.4*Math.cos(a),0,.3+.4*Math.sin(a)],'#ffffff',3); }
    const b=Math.min(1,Math.max(0,(u-.3)*4)); dot(g,cam([-1.4+b*2.8,0,.8]),5,'#ffd06a'); dot(g,cam([-1.5+b*2.8,0,.8]),5,'#ffd06a'); mono(g,'2 bits',cam([-1.4+b*2.8,0,1.0]),'#ffd06a',12);
    mono(g,'without entanglement: fidelity 0.6667 at best',cam([-2.3,0,1.35]),A,14); mono(g,'with it: exact, never faster than the 2 bits',cam([-2.3,0,-1.35]),B,13);
    """+TL('classical limit F = 2/3 · teleportation F = 1 with 2 bits','a state (white arrow) disappearing on the left and reappearing on the right, carried by a pair and two gold bits')+r"""
    return 'a white spinning arrow on the left that reappears on the right after two gold dots travel across above an entangled pair'; """]))

sp(n='12', slot=12, when=1984, who='out 5 · secret keys', mode='bell', slug='qkd-error-threshold', name='A Secret That Shows Eavesdroppers', check='R.checkQKD()', zoom=1.35, blurb=B_,
   eli5="Because measuring a quantum particle disturbs it, a spy trying to listen in on a quantum message leaves fingerprints: errors. Alice and Bob can check a sample of their results; if too many are wrong, someone was listening. As long as fewer than about 11 out of every 100 are wrong, they can still squeeze out a perfectly secret key. One version even uses the Bell test itself as the alarm. The page plots how much secret key survives as errors rise.",
   grown="BB84 (Bennett and Brassard, 1984) with one-way error correction and privacy amplification: secret fraction r = 1 − 2h(Q), positive while Q < 11.00% (Shor and Preskill, 2000). Ekert's 1991 protocol certifies security with a CHSH violation. A one-way rate of 0.5 moves the threshold to {F:checkQKD(0.5)} and is caught. The drawing plots the key rate against the error rate.",
   draw=DQ(["",r"""
    const X=q=>-2.2+q/.2*4.4, Y=r=>-1+r*2, h=x=>-x*Math.log2(x)-(1-x)*Math.log2(1-x); const P=[]; for(let q=.001;q<=.2;q+=.002) P.push(cam([X(q),0,Y(Math.max(0,1-2*h(q)))])); line(g,P,'#7affd8',3.5);
    line(g,[cam([X(.11),0,-1]),cam([X(.11),0,.9])],'#ff7ad8',1.5); mono(g,'11.00%',cam([X(.11)+.05,0,.9]),'#ff7ad8',13); const q=((t*.03)%.2); BALL(g,cam([X(q),0,Y(Math.max(0,1-2*h(Math.max(q,.001))))]),6,'#ffffff');
    mono(g,'secret key per bit: 1 − 2h(Q)',cam([-2.3,0,1.35]),A,15); mono(g,'error rate →',cam([1.2,0,-1.25]),B,12);
    """+TL('1 − 2h(Q) = 0 at Q = 11.00%','secret key that survives against the error an eavesdropper causes · gone past 11%')+r"""
    return 'a teal curve falling from the top left to zero at a pink line, a white dot sliding along it'; """],flat=True))

sp(n='13', slot=13, when=1994, who='out 6 · beyond quantum', mode='bell', slug='popescu-rohrlich-box', name='Why Not Four?', check='R.checkPR()', zoom=1.35, blurb=B_,
   eli5="Here's a deep puzzle. Imagine a magic box, just on paper, that gives answers matching even better than quantum particles: a perfect score of 4! And amazingly, it still couldn't send messages faster than light. So 'no faster-than-light messages' isn't what stops nature at 2.83. Something else does, and scientists are still searching for the reason. That's why this page is marked AMBER. The page compares the three scores: hidden plans, quantum, and the magic box.",
   grown="Popescu–Rohrlich box (1994): outputs satisfy x ⊕ y = a·b, uniformly random marginals: S = 4, no-signalling. Quantum stops at 2√2 = 2.8284; candidate principles (non-trivial communication complexity, van Dam 2005; information causality, Pawłowski et al. 2009) exclude PR boxes, but none is established as the reason (AMBER). Claiming the PR bound is 3 gives {F:checkPR(3)} and is caught. The drawing raises three bars: 2, 2√2, 4.",
   draw=DQ(["",r"""
    const h=Math.min(1,(t*.3)%1.4); [[2,'#ff7ad8','local plans 2'],[2.8284,'#7affd8','quantum 2.8284'],[4,'#ffb03a','PR box 4']].forEach(([v,c,l],i)=>{ const x=-1.6+i*1.6; slab(g,cam,x-.3,x+.3,-.3,.3,-1,-1+v/4*2.1*h,c,.9); mono(g,l,cam([x-.6,0,-1.25]),c,13); });
    mono(g,'no faster-than-light signal in any of the three',cam([-2.3,0,1.35]),A,14); mono(g,'AMBER: why nature stops at 2√2 is open',cam([-2.3,0,1.08]),'#ffb03a',13);
    """+TL('S: 2 (local) · 2√2 (quantum) · 4 (PR box)','three ceilings on the same score · all three forbid signalling · AMBER')+r"""
    return 'three bars rising, pink to 2, teal to 2.83, amber to 4'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='bell', slug='critic-of-entanglement', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because nobody knows why nature stops at 2.83. It throws out three ideas. 'Quantum particles can score a perfect 4': no, the search never goes past 2.83. 'Teleportation sends things faster than light': no, it needs two ordinary bits that travel at light speed or slower. And 'measuring one particle changes what the other one shows': no, the other side always looks like a fair coin. Then it re-checks every page ever built here, and now says which checks were slowest.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages' functions: accepted 'entanglement cannot send a message' (page 6 re-run) and 'nature breaks the classical bound' (Aspect's S − 3σ > 2); rejected 'quantum correlations reach 4' (search tops at 2√2), 'teleportation is faster than light' (2 bits), 'measuring one changes the other's statistics' (Bob stays 50:50). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below, which now names its three slowest items. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('bell',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'2√2, never 4',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the violation · weakest: why 2√2',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/bell_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv20=slot_svg
def slot_svg(slot, when, who): return _sv20(slot,when,who).replace('black holes','entanglement')
