exec(open('/home/claude/mayhem/cv_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("cv:['#120a0a','#6a3a2a']};","cv:['#120a0a','#6a3a2a'],g2:['#08081a','#3a3a8a']};")
INK = INK.replace("} else if(mode==='cv'){", "} else if(mode==='g2'){ g.globalAlpha=.15; g.strokeStyle='#9ab8ff'; for(let i=0;i<10;i++){ const x=(i*131.7)%k2.w, y=(i*77.3)%k2.h; g.beginPath(); g.ellipse(x,y,16,6,i,0,6.283); g.stroke(); g.beginPath(); g.moveTo(x,y-14); g.lineTo(x,y+14); g.stroke(); } } else if(mode==='cv'){",1)
assert INK!=_o and "mode==='g2'" in INK
ART = ART.replace("const P={cv:","const P={g2:['#1a1a4a','#08081a','#030308'],cv:")
ART = ART.replace("||kind==='cv'){","||kind==='cv'||kind==='g2'){")
assert "g2:['#1a1a4a'" in ART and "kind==='g2'" in ART
GX=r"""const GAUSS=(x,w)=>Math.exp(-((x/w)**2));"""
def DG(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('g2',[b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+GX+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1928, who='in 1 · g = 2', mode='g2', slug='dirac-g-equals-two', name='A Spinning Magnet', check='R.checkBohr()', zoom=1.35, blurb=B_,
   eli5="Every electron is a tiny magnet, as if it were a spinning ball of charge. In 1928 Paul Dirac wrote an equation combining quantum physics with Einstein's relativity, and it predicted exactly how strong that little magnet should be: a number called g should be exactly 2. The strength of the magnet comes in a unit called the Bohr magneton. It was a triumph. But was it exactly right? The page spins an electron with its magnetic arrow.",
   grown="Dirac (1928): g = 2, so the electron’s magnetic moment is one Bohr magneton, μ_B = eħ/2mₑ = 9.27401008×10⁻²⁴ J/T. Using the proton’s mass gives the nuclear magneton, {F:checkBohr(1.67262192369e-27):moment} J/T, nearly two thousand times too small, and is caught. The drawing spins a charged ball with its moment along the axis.",
   draw=DG(["",r"""
    const c0=cam([0,0,0]); const gr=g.createRadialGradient(c0[0]-20,c0[1]-20,5,c0[0],c0[1],70); gr.addColorStop(0,'#c8d8ff'); gr.addColorStop(1,'#3a3a8a'); g.fillStyle=gr; g.beginPath(); g.arc(c0[0],c0[1],65,0,6.283); g.fill();
    for(let k=0;k<6;k++){ const a=t*2+k*1.047; const P=[]; for(let j=0;j<=30;j++){ const b=j/30*6.283; P.push(cam([.5*Math.cos(b),.5*Math.sin(b)*.3,-.4+k*.16])); } if(k===2) line(g,P,'rgba(255,208,106,.6)',1.5); }
    ARROW(g,cam,[0,0,.3],[0,0,.9],'#ffd06a',3.5); mono(g,'μ = g · eħ/4mₑ, g = 2',cam([.25,0,1.1]),A,14);
    TOPL(g,'Bohr magneton: eħ/2mₑ = 9.27401008×10⁻²⁴ J/T',cam([-2.3,0,1.35]),A,14);
    """+TL('Dirac 1928: g = 2, μ = one Bohr magneton','a spinning charged electron (blue) with its magnetic moment (gold arrow) along the spin axis')+r"""
    return 'a glowing blue sphere with a gold arrow pointing up from its top and a faint gold ring around it'; """]))

sp(n='02', slot=2, when=1947, who='in 2 · a little extra', mode='g2', slug='kusch-foley-anomaly', name='A Little Too Strong', check='R.checkKusch()', zoom=1.35, blurb=B_,
   eli5="In 1947, Polykarp Kusch and Henry Foley measured the electron's magnet very carefully and found Dirac was almost right, but not quite: the electron was about one tenth of a percent stronger than g = 2 said. A tiny difference, but real, and it meant something was missing from the theory. Finding out what was missing started the most precise science in history. The page compares Dirac's 2 with the measured value.",
   grown="Kusch and Foley (1947), from atomic hyperfine and Zeeman spectra: g/2 = 1.00119 ± 0.00005, an anomaly a = (g − 2)/2 ≈ 0.00119. Schwinger’s α/2π sits 0.6 standard deviations away. A theory with g exactly 2 sits 23.8 standard deviations away and is caught. The drawing sets Dirac’s line against the measured bar with its error.",
   draw=DG(["",r"""
    const Y=v=>-1+(v-0.9995)/0.0025*2.2; line(g,[cam([-2,0,Y(1)]),cam([2,0,Y(1)])],'#ffffff',2); mono(g,'Dirac: g/2 = 1',cam([1.1,0,Y(1)+.06]),A,12);
    const gy=Y(1.00119); slab(g,cam,-.3,.3,-.2,.2,Y(1),gy,'#9ab8ff',.9); line(g,[cam([0,0,Y(1.00114)]),cam([0,0,Y(1.00124)])],'#ffd06a',3); mono(g,'1947: 1.00119 ± 0.00005',cam([.35,0,gy]),A,13);
    line(g,[cam([-1,0,Y(1.0011614)]),cam([1,0,Y(1.0011614)])],'rgba(255,208,106,.7)',1.5); mono(g,'Schwinger 1.0011614',cam([-1.9,0,Y(1.0011614)-.05]),'#ffd06a',12);
    TOPL(g,'g/2 = 1.00119 ± 0.00005 (Kusch and Foley, 1947)',cam([-2.3,0,1.35]),A,14);
    """+TL('the anomaly: g/2 − 1 ≈ 0.00119','Dirac’s g/2 = 1 (white) against the 1947 measurement (blue bar, gold error) and Schwinger’s value (gold line)')+r"""
    return 'a white horizontal line with a blue bar rising above it, a gold error bar on top, and a faint gold line just below the bar top'; """]))

sp(n='03', slot=3, when=1948, who='in 3 · Schwinger', mode='g2', slug='schwinger-alpha-over-2pi', name='One Diagram, α/2π', check='R.checkSchwinger()', zoom=1.35, blurb=B_,
   eli5="Julian Schwinger found the missing piece in 1948. The electron is never really alone: it keeps throwing out a tiny particle of light and catching it again, like juggling a ball. That juggling makes it a slightly stronger magnet, by an amount equal to alpha divided by two pi, about 0.00116. That one idea explains almost the whole difference Kusch and Foley measured! The formula is even carved on Schwinger's gravestone. The page shows the electron throwing and catching its photon.",
   grown="Schwinger (1948): the one-loop vertex correction gives a = α/2π = 0.001161410, 100.15% of today’s measured anomaly 0.00115965218059 (the next order takes back the excess). Using α/π, twice too much, is caught. The drawing has an electron emit and reabsorb a virtual photon.",
   draw=DG(["",r"""
    line(g,[cam([-2,0,-.3]),cam([2,0,-.3])],'#9ab8ff',3); const u=(t*.4)%1, x1=-.8, x2=.8, P=[]; for(let k=0;k<=40;k++){ const s=k/40, x=x1+s*(x2-x1), z=-.3+.7*Math.sin(Math.PI*s)+.06*Math.sin(s*40); P.push(cam([x,0,z])); } line(g,P,'#ffd06a',2);
    BALL(g,cam([-2+u*4,0,-.3]),6,'#c8d8ff'); const s=Math.min(1,Math.max(0,(u*4-1.2)/1.6)); if(s>0&&s<1) BALL(g,cam([x1+s*(x2-x1),0,-.3+.7*Math.sin(Math.PI*s)]),5,'#ffd06a');
    mono(g,'emit · fly · reabsorb',cam([-.6,0,.55]),'#ffd06a',13); TOPL(g,'a = α/2π = 0.001161410',cam([-2.3,0,1.35]),A,15);
    """+TL('Schwinger 1948: a = α/2π','an electron line (blue) emitting and reabsorbing a virtual photon (gold wavy arc)')+r"""
    return 'a horizontal blue line with a gold wavy arch over its middle and two dots, one moving along the line and one along the arch'; """]))

sp(n='04', slot=4, when=2017, who='in 4 · the series', mode='g2', slug='qed-series-orders', name='Adding Up the Juggling', check='R.checkSeries()', zoom=1.35, blurb=B_,
   eli5="The electron doesn't just juggle one photon. Sometimes it juggles two at once, or a photon that splits into a pair of particles and back. Each extra layer of juggling adds a smaller and smaller correction, like adding 0.1, then 0.01, then 0.001. Physicists have calculated these layers by hand and with huge computers, thousands of diagrams, and when they add up the first four layers, they match the measured electron magnet to about one part in two hundred million. The page stacks the layers, each one far smaller than the last.",
   grown="a = Σ Cₙ(α/π)ⁿ: C₁ = ½ (Schwinger), C₂ = −0.328478965579… (1957), C₃ = 1.181241456587 (1996), C₄ = −1.912245764926 (2017); the terms are 1.1614×10⁻³, −1.7723×10⁻⁶, 1.4804×10⁻⁸, −5.5668×10⁻¹¹; their sum 0.00115965217533 falls 5.262×10⁻¹² short of the measured anomaly, the gap filled by muon, tau and hadron loops and the fifth order. The second-order sign flipped is caught. The drawing stacks the orders on a logarithmic scale.",
   draw=DG(["",r"""
    const T=[1.1614e-3,1.7723e-6,1.4804e-8,5.5668e-11,5.262e-12], S=['+','−','+','−','rest'], X=v=>-1.9+(Math.log10(v)+12)/9.5*3.9;
    T.forEach((v,i)=>{ const z=.6-i*.38, w=Math.min(1,(t*.3)%1.5)*(X(v)+1.9); slab(g,cam,-1.9,-1.9+w,-.1,.1,z-.1,z+.1,i===4?'#ffd06a':'#9ab8ff',.9); mono(g,(i<4?'order '+(i+1)+' ':'loops of heavier particles ')+S[i]+' '+v.toExponential(2),cam([-1.9+w+.08,0,z-.03]),A,12); });
    mono(g,'log scale: each step ≈ 1/400 of the last',cam([-1.9,0,-1.3]),B,12); TOPL(g,'four orders sum to 0.00115965217533 · measured 0.00115965218059',cam([-2.3,0,1.35]),A,13);
    """+TL('a = Σ Cₙ (α/π)ⁿ, four orders','the size of each order of the QED series on a logarithmic scale (blue), and the small remainder (gold)')+r"""
    return 'five horizontal bars of shrinking length stacked downward, four blue and the last gold, each labelled with its size'; """]))

sp(n='05', slot=5, when=2008, who='in 5 · one electron', mode='g2', slug='one-electron-penning-trap', name='One Electron in a Bottle', check='R.checkTrap()', zoom=1.35, blurb=B_,
   eli5="How do you measure the magnet of something as small as one electron? You catch one! Physicists hold a single electron for months inside a tiny trap made of electric and magnetic fields, chilled to a tenth of a degree above absolute zero. The electron runs in circles, and its spinning magnet turns a tiny bit faster than its circling. Measure those two speeds and divide one by the other, and out comes g, with no need to know exactly how strong the magnet is. The page shows an electron circling in its trap.",
   grown="A Penning trap holds one electron at about 0.1 K; in a 5.36 T field (illustrative) the cyclotron frequency is eB/2πmₑ = 150.04 GHz and the spin outruns it by the anomaly frequency a·ν_c = 173.99 MHz; g/2 = 1 + ν_a/ν_c is a ratio of frequencies. The proton’s mass in the cyclotron formula is caught. The drawing circles an electron between the trap’s electrodes.",
   draw=DG(["",r"""
    for(const s of [-1,1]){ const P=[]; for(let x=-1.2;x<=1.2;x+=.05) P.push(cam([x,0,s*(.55+.35*x*x)])); line(g,P,'#c8c8d8',4); }
    const P2=[]; for(let k=0;k<=60;k++){ const a=k/60*6.283; P2.push(cam([.9*Math.cos(a),.9*Math.sin(a)*.4,0])); } line(g,P2,'rgba(200,200,216,.6)',3);
    const a=t*3; BALL(g,cam([.3*Math.cos(a),.3*Math.sin(a)*.4,.03*Math.sin(t*.7)]),6,'#9ab8ff'); ARROW(g,cam,[.3*Math.cos(a),.3*Math.sin(a)*.4,.03*Math.sin(t*.7)],[.15*Math.cos(a*1.00116+1),0,.2],'#ffd06a',2);
    mono(g,'ν_c = 150.04 GHz · ν_a = 173.99 MHz',cam([-2.1,0,-1.25]),A,13); TOPL(g,'g/2 = 1 + ν_a/ν_c: a ratio, no field calibration',cam([-2.3,0,1.35]),A,14);
    """+TL('one electron in a Penning trap at 0.1 K','the trap’s end caps and ring electrode (grey) with one electron (blue) circling and its spin (gold) turning slightly faster')+r"""
    return 'two grey curved caps above and below a grey ring, with a small blue dot circling inside and a gold arrow on it'; """]))

sp(n='06', slot=6, when=2023, who='in 6 · 0.13 ppt', mode='g2', slug='electron-moment-013-ppt', name='Thirteen Digits', check='R.checkPrecision()', zoom=1.35, blurb=B_,
   eli5="In 2023, a team at Northwestern University measured the electron's magnet to 13 digits: 1.00115965218059. That's like measuring the distance from New York to Los Angeles to the width of a single hair! It's the most precisely measured property of any elementary particle. And since the extra bit is almost exactly alpha over two pi, this tells us alpha itself to about one part in ten billion. The page zooms in on the number, digit by digit.",
   grown="Fan, Myers, Sukra and Gabrielse (2023): g/2 = 1.00115965218059 ± 0.00000000000013, 0.13 parts per trillion, 2.2 times better than 2008. Since a ≈ α/2π, δα/α ≈ δa/a = 1.121×10⁻¹⁰, the 0.11 ppb the authors state for α. Reading 0.13 ppt as 1.3 ppt is caught. The drawing reveals the digits one by one.",
   draw=DG(["",r"""
    const D='1.00115965218059'; const n=Math.min(D.length,Math.floor((t*2)%(D.length+6))); g.font='700 44px "JetBrains Mono","Courier New",monospace'; const c0=cam([-1.9,0,.1]);
    for(let i=0;i<D.length;i++){ g.fillStyle=i<n?(i>=12?'#ffd06a':'#c8d8ff'):'rgba(200,216,255,.12)'; g.fillText(D[i],c0[0]+i*30,c0[1]); }
    mono(g,'± 0.00000000000013 (0.13 ppt)',cam([-1.9,0,-.35]),'#ffd06a',15); mono(g,'→ α to 0.11 parts per billion',cam([-1.9,0,-.7]),A,14);
    TOPL(g,'Fan, Myers, Sukra and Gabrielse, 2023',cam([-2.3,0,1.35]),B,13);
    """+TL('g/2 = 1.00115965218059(13)','the measured value revealed digit by digit; the last digits (gold) are where the uncertainty lives')+r"""
    return 'a large monospaced number appearing one digit at a time, the final digits in gold, with an uncertainty line beneath'; """]))

sp(n='07', slot=7, when=2020, who='CENTRE · α three ways', mode='g2', slug='alpha-three-ways', name='The Centre: One α, Three Ways', check='R.checkThree()', zoom=1.3, blurb=B_,
   eli5="This is the middle. There are three completely different ways to measure alpha. One: the electron's magnet, plus all that juggling arithmetic. Two: kick caesium atoms with light and see how hard they bounce back. Three: do the same with rubidium atoms. Three methods, three labs, three countries, and they all land on alpha to about one part in a billion. That's an incredible check that our physics holds together. But look closer: the two atom methods disagree a little more than their error bars allow. Nobody knows why yet. The page plots the three results side by side.",
   grown="Inverting four QED orders gives 1/α = 137.035998583; with the muon, tau, hadronic and fifth-order pieces, g − 2 gives 137.035999166(15). Caesium recoil (Berkeley, 2018): 137.035999046(27). Rubidium recoil (Paris, 2020): 137.035999206(11). They agree to 1.168×10⁻⁹ relative; caesium and rubidium differ by 5.49σ, g − 2 is 2.15σ from rubidium and 3.89σ from caesium. Inverting Schwinger’s term alone gives 1/α = {F:checkThree(1):from the anomaly}, and a flipped second-order sign is caught too. The drawing plots the three values with their error bars.",
   draw=DG(["",r"""
    const X=v=>-1.9+(v-137.0359990)/0.00000025*3.8; const R=[['caesium recoil 2018',137.035999046,27e-9,'#ff9a7a',.5],['electron g − 2 2023',137.035999166,15e-9,'#ffd06a',0],['rubidium recoil 2020',137.035999206,11e-9,'#7ae0ff',-.5]];
    R.forEach(([l,v,s,col,z])=>{ line(g,[cam([X(v-s),0,z]),cam([X(v+s),0,z])],col,3); BALL(g,cam([X(v),0,z]),7,col); mono(g,l,cam([X(v)-.6,0,z+.18]),col,12); });
    for(const v of [137.0359990,137.0359991,137.0359992]) { line(g,[cam([X(v),0,-.9]),cam([X(v),0,-.8])],'#ffffff',1); mono(g,v.toFixed(7),cam([X(v)-.45,0,-1.05]),B,11); }
    mono(g,'Cs vs Rb: 5.49σ · g−2 vs Rb 2.15σ · g−2 vs Cs 3.89σ',cam([-2.1,0,-1.3]),A,13);
    TOPL(g,'agree to 1.168×10⁻⁹ · disagree beyond their errors',cam([-2.3,0,1.35]),A,14);
    """+TL('1/α from three methods','caesium recoil (orange), the electron’s g − 2 (gold) and rubidium recoil (cyan), each with its 1σ error bar, on a scale of 2.5 parts in 10⁹')+r"""
    return 'three coloured dots with horizontal error bars at different heights, the orange one left, the cyan one right, the gold one between'; """]))

sp(n='08', slot=8, when=1947, who='out 1 · the Lamb shift', mode='g2', slug='lamb-shift-hydrogen', name='A Shift Nobody Expected', check='R.checkLamb()', zoom=1.35, blurb=B_,
   eli5="In the same year as the electron's magnet surprise, Willis Lamb found that two energy levels in hydrogen that Dirac said should be exactly equal are actually slightly apart. The cause is the same juggling: the cloud of photons around the electron nudges it. The very first rough calculation of this effect landed within two percent of the measurement, and better calculations close the gap. The page splits the two levels apart.",
   grown="Lamb and Retherford (1947): 2S₁/₂ lies about 1000 MHz above 2P₁/₂, today 1057.845 MHz. The leading order, 4α⁵mₑc²/(3π·8) × (ln α⁻² − ln k₀(2S) + 19/30) with the Bethe logarithm ln k₀ = 2.811769893, gives 1039.3 MHz, within 1.8%. Dropping the logarithm is caught. The drawing separates the two levels Dirac made equal.",
   draw=DG(["",r"""
    const s=.5+.5*Math.sin(t*.6), Y=f=>-.2+f*.0006; line(g,[cam([-1.6,0,Y(0)]),cam([-.4,0,Y(0)])],'#ffffff',3); mono(g,'Dirac: 2S = 2P',cam([-1.6,0,Y(0)+.12]),A,12);
    line(g,[cam([.2,0,Y(0)]),cam([1.4,0,Y(0)])],'#9ab8ff',3); line(g,[cam([.2,0,Y(1057.845*s)]),cam([1.4,0,Y(1057.845*s)])],'#ffd06a',3); mono(g,'2P₁/₂',cam([1.45,0,Y(0)-.03]),A,12); mono(g,'2S₁/₂',cam([1.45,0,Y(1057.845*s)-.03]),A,12);
    mono(g,'leading order 1039.3 MHz · measured 1057.845',cam([-1.9,0,-1.2]),A,13); TOPL(g,'Lamb shift: 1057.845 MHz (1.8% above leading order)',cam([-2.3,0,1.35]),A,14);
    """+TL('Lamb shift ≈ 4α⁵mₑc²/(3π·8) × (ln α⁻² − ln k₀ + 19/30)','two hydrogen levels Dirac made equal (white), pulled apart (blue, gold) by the photon cloud')+r"""
    return 'a single white line on the left and, on the right, a blue line with a gold line rising above it and falling back'; """]))

sp(n='09', slot=9, when=2025, who='out 2 · the muon', mode='g2', slug='muon-g-minus-2-final', name='The Heavy Cousin', check='R.checkMuon()', zoom=1.35, blurb=B_,
   eli5="The muon is the electron's heavy cousin, about 207 times heavier. Because it's heavier, any undiscovered heavy particles would tug on its magnet tens of thousands of times more strongly. For twenty years, the muon's magnet seemed a little off from theory, which got everyone excited about new physics. In 2025 the experiment at Fermilab gave its final, super-precise answer, and at the same time theorists improved their calculation. Now the two agree. The page shows muons circling a giant magnet ring.",
   grown="m_μ/mₑ = 206.77, so heavy new particles would shift a_μ (m_μ/mₑ)² = 42753 times more than aₑ. Fermilab’s final result (June 2025): a_μ = 0.001165920705 ± 0.000000000114 (stat) ± 0.000000000091 (syst), 125 ppb combined, in agreement with the 2025 lattice-QCD consensus prediction. The mass ratio left unsquared is caught. The drawing runs muons around the 15 m storage ring.",
   draw=DG(["",r"""
    const P=[]; for(let k=0;k<=80;k++){ const a=k/80*6.283; P.push(cam([1.5*Math.cos(a),1.5*Math.sin(a)*.4,0])); } line(g,P,'#c8c8d8',6);
    for(let i=0;i<14;i++){ const a=t*1.5+i*.449; const p=[1.5*Math.cos(a),1.5*Math.sin(a)*.4,0]; BALL(g,cam(p),4,'#ffd06a'); const sa=a*1.00116592+t*.5; ARROW(g,cam,p,[.12*Math.cos(sa),.12*Math.sin(sa)*.4,.08],'#9ab8ff',1.5); }
    mono(g,'a_μ = 0.001165920705 ± 125 ppb · agrees with theory (2025)',cam([-2.1,0,-1.25]),A,13); TOPL(g,'heavy-physics reach: (m_μ/mₑ)² = 42753 × the electron',cam([-2.3,0,1.35]),A,14);
    """+TL('muon g − 2, final: 125 ppb (2025)','muons (gold) circling the storage ring, their spins (blue) precessing slightly faster than their orbits')+r"""
    return 'a large grey oval ring with gold dots travelling around it, each with a small blue arrow turning'; """]))

sp(n='10', slot=10, when=2010, who='out 3 · the proton', mode='g2', slug='proton-radius-muonic', name='How Big Is a Proton?', check='R.checkRadius()', zoom=1.35, blurb=B_,
   eli5="Swap the electron in a hydrogen atom for a heavy muon and something wonderful happens: the muon orbits about 200 times closer, so close it practically brushes the proton. That makes it millions of times more sensitive to how big the proton is. In 2010 this method said the proton is about 4% smaller than everyone thought! It was a big puzzle for years, and later measurements with ordinary hydrogen moved toward the smaller size. The page shrinks a muon's orbit down onto the proton.",
   grown="A muon’s reduced mass makes its orbit about 186 times smaller (reduced masses), and its Lamb shift 6.429×10⁶ times more sensitive to the proton’s charge radius. Muonic hydrogen (Pohl, Antognini et al., 2010–2013): 0.84087 fm, against the older 0.8775 fm, 4.2% smaller; later electronic-hydrogen measurements moved toward the smaller value. An electron in the muon’s place is caught. The drawing shrinks the orbit onto the proton.",
   draw=DG(["",r"""
    const c0=cam([0,0,-.05]); g.fillStyle='#ff9a7a'; g.beginPath(); g.arc(c0[0],c0[1],14,0,6.283); g.fill();
    const s=.5+.5*Math.sin(t*.5), r=40+s*150; g.strokeStyle='rgba(154,184,255,.7)'; g.lineWidth=1.5; g.beginPath(); g.ellipse(c0[0],c0[1],r,r*.45,0,0,6.283); g.stroke(); const a=t*3; BALL(g,[c0[0]+r*Math.cos(a),c0[1]+r*.45*Math.sin(a)],5,s>.5?'#9ab8ff':'#ffd06a');
    mono(g,s>.5?'electron: far out':'muon: ~186× closer',cam([.8,0,.6]),A,13); mono(g,'0.84087 fm vs 0.8775 fm: 4.2%',cam([-2.1,0,-1.25]),A,13);
    TOPL(g,'muonic Lamb shift: 6.429×10⁶ × more sensitive to the proton’s size',cam([-2.3,0,1.35]),A,14);
    """+TL('the proton radius from muonic hydrogen: 0.84087 fm','an orbit (blue) shrinking from an electron’s size to a muon’s, close around the proton (orange) · not to scale')+r"""
    return 'an orange dot with a blue oval orbit around it that shrinks and grows, a small dot travelling on the orbit'; """]))

sp(n='11', slot=11, when=2018, who='out 4 · atom recoil', mode='g2', slug='atom-recoil-interferometry', name='Kicking Atoms With Light', check='R.checkRecoil()', zoom=1.35, blurb=B_,
   eli5="Here's the other way to measure alpha. Shine a laser at an atom and the atom gets a tiny kick, like a ball hit by a pea. How fast it recoils depends on how heavy the atom is. Scientists split each atom into two 'ghost' copies with light, kick one, and later bring the two back together: the way they overlap tells them the kick exactly. Do the arithmetic and out comes alpha. Caesium and rubidium are the favourite atoms. The page splits an atom's path into two and rejoins them.",
   grown="A photon kick gives an atom a recoil frequency h/(2mλ²): 2.066 kHz for caesium-133 at 852 nm, 3.771 kHz for rubidium-87 at 780 nm. Ramsey–Bordé and Bragg interferometers split each atom’s wavefunction, kick one arm with many photons, and recombine them, measuring h/m_atom to parts in 10¹⁰ (Berkeley, caesium, 2018; Paris, rubidium, 2020). One atomic mass unit for caesium’s mass is caught. The drawing splits and recombines an atom’s path.",
   draw=DG(["",r"""
    const u=(t*.3)%1, x=-2+u*4; const split=x>-1.2&&x<1.2; const d=split?.5*Math.sin(Math.PI*(x+1.2)/2.4):0;
    line(g,[cam([-2,0,0]),cam([-1.2,0,0])],'rgba(154,184,255,.4)',2); const P=[],Q=[]; for(let xx=-1.2;xx<=1.2;xx+=.04){ const dd=.5*Math.sin(Math.PI*(xx+1.2)/2.4); P.push(cam([xx,0,dd])); Q.push(cam([xx,0,-dd*.6])); } line(g,P,'rgba(255,208,106,.5)',2); line(g,Q,'rgba(154,184,255,.5)',2); line(g,[cam([1.2,0,0]),cam([2,0,0])],'rgba(154,184,255,.4)',2);
    BALL(g,cam([x,0,d]),6,'#ffd06a'); if(split) BALL(g,cam([x,0,-d*.6]),6,'#9ab8ff'); for(const lx of [-1.2,0,1.2]) line(g,[cam([lx,0,-.8]),cam([lx,0,.8])],'rgba(255,100,100,.5)',1.5);
    mono(g,'Cs 2.066 kHz · Rb 3.771 kHz',cam([-2,0,-1.2]),A,13); TOPL(g,'recoil h/(2mλ²) → h/m_atom → α',cam([-2.3,0,1.35]),A,14);
    """+TL('atom interferometry: one atom, two paths','an atom’s wave split by laser pulses (red lines) into a kicked path (gold) and an unkicked path (blue), then rejoined')+r"""
    return 'a horizontal path splitting into a gold upper arc and a blue lower arc between red vertical lines, then joining again, with dots travelling along'; """]))

sp(n='12', slot=12, when=2018, who='out 5 · the Rydberg', mode='g2', slug='alpha-from-rydberg', name='Why Weigh Atoms?', check='R.checkRydberg()', zoom=1.35, blurb=B_,
   eli5="Why kick atoms at all to find alpha? Because of a neat chain. Hydrogen's colours tell us one number, the Rydberg constant, extremely precisely. Alpha squared equals that number times Planck's constant divided by the electron's mass and the speed of light, roughly. The hard part is the electron's mass, it's too light to weigh directly. So scientists weigh a whole atom using the recoil kick, and use a super-precise ratio of atom mass to electron mass from traps. Chain them together, and alpha pops out. The page links the chain.",
   grown="α² = 2R∞h/(mₑc), with R∞ = 10973731.568160 m⁻¹ known to about a part in 10¹²: 1/α = 137.035999 with CODATA mₑ. Because mₑ is too light to weigh, experiments measure h/m_atom by recoil and multiply by m_atom/mₑ from Penning-trap mass ratios. Dropping the factor 2 gives 1/α = {F:checkRydberg(1):α =} and is caught. The drawing links the chain from hydrogen’s spectrum to α.",
   draw=DG(["",r"""
    const L=[['R∞ (hydrogen)',-1.8],['h/m_atom (recoil)',-.6],['m_atom/mₑ (trap)',.6],['α',1.8]];
    L.forEach(([l,x],i)=>{ const on=((t*.5)%5)>i; slab(g,cam,x-.4,x+.4,-.2,.2,-.25,.25,on?(i===3?'#ffd06a':'#9ab8ff'):'rgba(154,184,255,.2)',.95); mono(g,l,cam([x-.38,0,-.45]),A,12); if(i<3) line(g,[cam([x+.4,0,0]),cam([x+.8,0,0])],on?'#ffffff':'rgba(255,255,255,.2)',2); });
    mono(g,'α² = 2R∞h/(mₑc) · 1/α = 137.035999',cam([-1.9,0,.7]),A,15);
    TOPL(g,'R∞ = 10973731.568160 m⁻¹ to ~10⁻¹²',cam([-2.3,0,1.35]),B,13);
    """+TL('α² = 2R∞h/(mₑc)','the chain from hydrogen’s Rydberg constant through atom recoil and trap mass ratios to α (gold), lighting link by link')+r"""
    return 'four boxes in a row joined by white lines, lighting up blue one after another, the last one gold'; """]))

sp(n='13', slot=13, when=2025, who='out 6 · the gap', mode='g2', slug='caesium-rubidium-alpha-gap', name='Two Atoms Disagree', check='R.checkTension()', zoom=1.35, blurb=B_,
   eli5="Here's the mystery. The caesium measurement in California and the rubidium measurement in Paris are both superb, but they disagree by more than five times their combined error bars. That shouldn't happen by chance. Maybe one experiment has a hidden mistake, or maybe something new is going on. The electron's magnet sits in between, not quite agreeing with either. At a big meeting in 2025, scientists still listed the results as conflicting, and new experiments are being built to settle it. That's why this page is AMBER. It shows the two results pulling apart.",
   grown="α⁻¹(Cs, 2018) = 137.035999046(27) and α⁻¹(Rb, 2020) = 137.035999206(11) differ by 5.49σ; g − 2’s 137.035999166(15) sits between. The 2025 MITP workshop summary still lists the atom-recoil and QED values as conflicting; new measurements are under way. AMBER: unresolved. Declaring the gap resolved is caught. The drawing pulls the two results apart against their combined error.",
   draw=DG(["",r"""
    const X=v=>-1.9+(v-137.0359990)/0.00000025*3.8; const w=Math.hypot(11,27)*1e-9; const s=.6+.4*Math.sin(t*.7);
    slab(g,cam,X(137.035999126-w*s),X(137.035999126+w*s),-.05,.05,-.6,-.5,'rgba(255,208,106,.4)',1); mono(g,'one combined σ',cam([X(137.035999126)-.3,0,-.78]),'#ffd06a',11);
    BALL(g,cam([X(137.035999046),0,0]),9,'#ff9a7a'); mono(g,'Cs',cam([X(137.035999046)-.08,0,.2]),'#ff9a7a',14); BALL(g,cam([X(137.035999206),0,0]),9,'#7ae0ff'); mono(g,'Rb',cam([X(137.035999206)-.08,0,.2]),'#7ae0ff',14); BALL(g,cam([X(137.035999166),0,.45]),6,'#ffd06a'); mono(g,'g − 2',cam([X(137.035999166)-.1,0,.6]),'#ffd06a',12);
    line(g,[cam([X(137.035999046),0,0]),cam([X(137.035999206),0,0])],'rgba(255,255,255,.4)',1.5); mono(g,'5.49σ apart',cam([X(137.035999126)-.25,0,-.25]),A,13);
    mono(g,'AMBER: unresolved (2025)',cam([-2.1,0,-1.25]),'#ffb03a',14); TOPL(g,'Cs 137.035999046(27) · Rb 137.035999206(11)',cam([-2.3,0,1.35]),A,14);
    """+TL('caesium vs rubidium: 5.49σ apart, unresolved','the caesium (orange) and rubidium (cyan) values of α, the g − 2 value (gold) between, and one combined standard deviation (gold bar) · AMBER')+r"""
    return 'an orange ball and a cyan ball far apart on a line, a smaller gold ball above between them, and a short gold bar below showing one sigma'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='g2', slug='critic-of-g-minus-2', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because caesium and rubidium still disagree. It throws out three ideas. 'g is exactly 2': no, it was measured a bit bigger in 1947. 'The muon still shows new physics': not anymore, the 2025 result and the new theory agree. 'The caesium and rubidium disagreement is solved': not yet. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted 'g is slightly more than 2, and α/2π explains almost all of it' and 'three methods agree on α to about a part in a billion'; rejected 'g is exactly 2', 'the muon still shows a 4σ sign of new physics', 'the caesium–rubidium gap is resolved'. A critic with tests off passes all five and is caught. Every planted fault carries a probe against measured data; drawings are syntax-checked, arrows checked and Gaussians routed through one helper before anything is written. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('g2',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'thirteen digits, one α',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: one α three ways · weakest: the caesium–rubidium gap',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/g2_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv26=slot_svg
def slot_svg(slot, when, who): return _sv26(slot,when,who).replace('the constancy of the constants','the electron’s magnetism')
