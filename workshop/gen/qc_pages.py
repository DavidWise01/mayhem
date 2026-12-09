exec(open('/home/claude/mayhem/bell_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("bell:['#060a14','#2a3a7a']};","bell:['#060a14','#2a3a7a'],qc:['#0a0c10','#3a4a5a']};")
INK = INK.replace("} else if(mode==='bell'){", "} else if(mode==='qc'){ g.globalAlpha=.18; for(let i=0;i<16;i++){ const y=(i+.5)/16*k2.h; g.strokeStyle=i%4?'#9ab8d8':'#6affff'; g.beginPath(); g.moveTo(0,y); g.lineTo(k2.w,y); g.stroke(); } } else if(mode==='bell'){",1)
assert INK!=_o and "mode==='qc'" in INK
ART = ART.replace("const P={bell:","const P={qc:['#2a3440','#0a0c10','#040506'],bell:")
ART = ART.replace("||kind==='bell'){","||kind==='bell'||kind==='qc'){")
assert "qc:['#2a3440'" in ART and "kind==='qc'" in ART
CQ=r"""const WIRE=(g,cam,z,x0,x1,col)=>line(g,[cam([x0,0,z]),cam([x1,0,z])],col||'rgba(180,210,240,.6)',1.5); const GATE=(g,cam,x,z,lab,col)=>{ slab(g,cam,x-.12,x+.12,-.12,.12,z-.12,z+.12,col||'#3a8aff',.95); mono(g,lab,cam([x-.06,0,z-.04]),'#ffffff',12); };
const SPHERE=(g,cam,c,r,t)=>{ for(let k=0;k<3;k++){ const P=[]; for(let i=0;i<=60;i++){ const a=i/60*6.283; const p=k===0?[r*Math.cos(a),r*Math.sin(a),0]:(k===1?[r*Math.cos(a),0,r*Math.sin(a)]:[0,r*Math.cos(a),r*Math.sin(a)]); P.push(cam([c[0]+p[0],c[1]+p[1],c[2]+p[2]])); } line(g,P,'rgba(154,184,216,.45)',1.2); } };"""
def DC2(body, flat=False):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('qc',[b0, DK+RX+FX+SX+CX+HX+QX+CQ+b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1995, who='in 1 · the qubit', mode='qc', slug='qubit-bloch-sphere', name='A Bit That Points Anywhere', check='R.checkQubit()', zoom=1.35, blurb=B_,
   eli5="An ordinary computer bit is a switch: off or on, 0 or 1. A quantum bit, a qubit, is more like an arrow that can point anywhere on a ball: straight up means 0, straight down means 1, and anywhere in between is a mix. When you look at it, it has to choose 0 or 1, and how far it was tilted sets the odds. Tilted a little from the top, it'll usually say 0. The page spins an arrow on its ball and shows the odds it reads as.",
   grown="|ψ⟩ = cos(θ/2)|0⟩ + e^{iφ}sin(θ/2)|1⟩, a point on the Bloch sphere; P(0) = cos²(θ/2): 0.75 at θ = 60°, and the measured state collapses to the outcome (the word qubit: Schumacher, 1995). A tilt read as 90° gives {F:checkQubit(90)#2} and is caught. The drawing turns a state arrow on the Bloch sphere with its P(0) bar.",
   draw=DC2(["",r"""
    SPHERE(g,cam,[-.6,0,0],1,t); const th=60*Math.PI/180+.4*Math.sin(t*.7), ph=t*.6; const v=[Math.sin(th)*Math.cos(ph),Math.sin(th)*Math.sin(ph),Math.cos(th)]; ARROW(g,cam,[-.6,0,0],[-.6+v[0],v[1],v[2]],'#6affff',3.5); mono(g,'|0⟩',cam([-.7,0,1.15]),A,13); mono(g,'|1⟩',cam([-.7,0,-1.25]),A,13);
    const p0=Math.cos(th/2)**2; slab(g,cam,1.2,1.5,-.15,.15,-1,-1+2*p0,'#6affff',.9); slab(g,cam,1.7,2.0,-.15,.15,-1,-1+2*(1-p0),'#9ab8d8',.9); mono(g,'P(0) '+p0.toFixed(2),cam([1.1,0,1.1]),A,12);
    mono(g,'tilted 60°: P(0) = cos² 30° = 0.75',cam([-2.3,0,1.35]),A,15);
    """+TL('P(0) = cos²(θ/2) = 0.75 at θ = 60°','a qubit as an arrow on a sphere · the bars show the odds of reading 0 or 1')+r"""
    return 'a wireframe sphere with a cyan arrow swinging inside it and two bars of changing height beside it'; """]))

sp(n='02', slot=2, when=1801, who='in 2 · interference', mode='qc', slug='hadamard-interference', name='Two Paths That Cancel', check='R.checkInterference()', zoom=1.35, blurb=B_,
   eli5="Here's the real magic. A special step called a Hadamard turns a definite 0 into a perfect fifty-fifty mix, like flipping a coin. You'd think doing it again would just keep it mixed. But it doesn't: a second step turns it right back into 0, every single time! That's because in the quantum world, the two ways of getting to 1 come with opposite signs and cancel out, like two waves meeting crest-to-trough. Every quantum computer trick is built on this cancelling. The page sends a qubit through two steps and shows the paths cancel.",
   grown="H|0⟩ = (|0⟩ + |1⟩)/√2; H(H|0⟩): the two amplitudes into |1⟩ are +½ and −½ and cancel, into |0⟩ +½ + ½ = 1 (computed by simulation; Young's two-slit interference, 1801, is the same arithmetic with light). One Hadamard counted as two leaves the amplitude at {F:checkInterference(1)#2} and is caught. The drawing splits one path into two and recombines them: one output lights, the other stays dark.",
   draw=DC2(["",r"""
    WIRE(g,cam,0,-2.2,-1.4); GATE(g,cam,-1.2,0,'H'); line(g,[cam([-1.0,0,0]),cam([-.2,0,.6]),cam([.8,0,.6]),cam([1.2,0,0])],'#6affff',2); line(g,[cam([-1.0,0,0]),cam([-.2,0,-.6]),cam([.8,0,-.6]),cam([1.2,0,0])],'#ff7ad8',2); GATE(g,cam,1.4,0,'H');
    mono(g,'+½',cam([.1,0,.75]),'#6affff',13); mono(g,'−½ to |1⟩, +½ to |0⟩',cam([-.4,0,-.85]),'#ff7ad8',13); const u=(t*.5)%1; dot(g,cam([1.6+u*.6,0,.2]),7,'#ffffff'); mono(g,'|0⟩ every time',cam([1.4,0,.5]),A,13); dot(g,cam([1.6+u*.6,0,-.2]),3,'rgba(255,255,255,.15)'); mono(g,'|1⟩ never',cam([1.4,0,-.45]),B,12);
    mono(g,'H · H = 1: the paths to |1⟩ cancel',cam([-2.3,0,1.35]),A,15);
    """+TL('H H |0⟩ = |0⟩: amplitudes +½ − ½ = 0 into |1⟩','one qubit split into two paths that meet again: the |0⟩ output lights up, |1⟩ stays dark')+r"""
    return 'a line splitting into a cyan upper path and a pink lower path between two gate boxes, with a bright dot leaving one output and a faint one at the other'; """]))

sp(n='03', slot=3, when=1982, who='in 3 · exponential', mode='qc', slug='exponential-state-space', name='Fifty Qubits, Eighteen Petabytes', check='R.checkExponential()', zoom=1.35, blurb=B_,
   eli5="Why is it so hard for ordinary computers to pretend to be quantum ones? Because describing qubits takes an astonishing amount of numbers. One qubit needs 2 numbers, two qubits need 4, three need 8: it doubles every time. Fifty qubits need about a million billion numbers, which would fill an enormous data centre! But here's the catch: when you finally look, you only get fifty plain bits back. The trick is arranging for the wrong answers to cancel out first. The page doubles the numbers as qubits are added.",
   grown="n qubits: 2ⁿ complex amplitudes, 16 bytes each in double precision; 50 qubits: 18.01 PB (Feynman, 1982, proposed quantum computers because of this cost). Measurement returns n bits. 40 qubits gives {F:checkExponential(40)} PB and is caught. The drawing stacks a tower that doubles in height with each qubit, on a log scale.",
   draw=DC2(["",r"""
    const n=Math.min(50,Math.floor((t*6)%60)); for(let i=0;i<=n;i+=2){ const x=-2.1+i/50*4.2; slab(g,cam,x-.035,x+.035,-.05,.05,-1,-1+i/50*2.1,i<n?'#6affff':'#ffffff',.85); }
    mono(g,n+' qubits: 2^'+n+' amplitudes',cam([-2.3,0,1.35]),A,15); mono(g,'50 qubits at 16 bytes each: 18.01 petabytes',cam([-2.3,0,1.08]),B,13); mono(g,'(heights on a log scale)',cam([1.0,0,-1.25]),B,12);
    """+TL('2⁵⁰ × 16 bytes = 18.01 PB','memory needed to write down n qubits, doubling with each one (log scale)')+r"""
    return 'a row of thin cyan bars rising in a straight diagonal as qubits are added'; """]))

sp(n='04', slot=4, when=1992, who='in 4 · one query', mode='qc', slug='deutsch-jozsa-one-query', name='One Question Instead of Five', check='R.checkDJ()', zoom=1.35, blurb=B_,
   eli5="Imagine a box that takes a number and answers yes or no. You're promised it either always gives the same answer, or gives yes exactly half the time. Which kind is it? With eight possible numbers, an ordinary computer might have to ask five times to be sure. A quantum computer asks once, using a mix of all eight numbers at the same time, and the cancelling trick tells it the answer for certain. The page runs the one-question test on both kinds of box.",
   grown="Deutsch–Jozsa (1992) on n = 3: H^⊗3, phase oracle (−1)^{f(x)}, H^⊗3; P(000) = 1 for constant f, 0 for balanced, from a simulated 8-amplitude state; classically 2ⁿ⁻¹ + 1 = 5 queries in the worst case. 4 bits gives {F:checkDJ(4):classical} classical queries and is caught. The drawing shows the circuit and the two outcome bars for each kind of box.",
   draw=DC2(["",r"""
    for(let q=0;q<3;q++){ WIRE(g,cam,.6-q*.4,-2.2,1.2); GATE(g,cam,-1.6,.6-q*.4,'H'); GATE(g,cam,.6,.6-q*.4,'H'); } slab(g,cam,-.8,-.2,-.15,.15,-.35,.75,'#ff7ad8',.9); mono(g,'f',cam([-.55,0,.1]),'#ffffff',14);
    const bal=((t*.25)%2)>1; slab(g,cam,1.6,1.9,-.15,.15,-1,-1+(bal?0.02:1.6),'#6affff',.9); mono(g,bal?'balanced: 000 never':'constant: 000 always',cam([1.2,0,.9]),A,13);
    mono(g,'one query · classical worst case: 5 of 8',cam([-2.3,0,1.35]),A,15);
    """+TL('P(000) = 1 (constant) or 0 (balanced), one query','three qubits through Hadamards, the oracle, and Hadamards again · the all-zero outcome decides')+r"""
    return 'three horizontal wires through blue gate boxes and a pink oracle block, with a bar that is full or empty'; """]))

sp(n='05', slot=5, when=1996, who='in 5 · Grover', mode='qc', slug='grover-square-root', name='Twenty-Five Steps for a Thousand Doors', check='R.checkGrover()', zoom=1.35, blurb=B_,
   eli5="Suppose a prize is hidden behind one of 1024 doors and you can only check doors one at a time. On average, you'd open about 512 before finding it. A quantum search, called Grover's algorithm, grows the chance of the right door a little bigger with each step, like pushing a swing at just the right moment. After only 25 pushes, it's almost certain! It's not magic: it's the square root of the number of doors. The page grows the right door's chance step by step.",
   grown="Grover (1996): each iteration rotates the state by 2θ, θ = arcsin(1/√N); after k steps P = sin²((2k+1)θ). For N = 1024, k = ⌊(π/4)√N⌋ = 25 gives P = 0.9995, against 512 expected classical checks; √N is optimal for unstructured search (Bennett, Bernstein, Brassard, Vazirani, 1997). 4096 items gives {F:checkGrover(4096)} iterations and is caught. The drawing raises the marked item's probability over the 25 steps.",
   draw=DC2(["",r"""
    const N=1024, th=Math.asin(1/Math.sqrt(N)), k=Math.min(25,Math.floor((t*4)%30)); const P=[]; for(let j=0;j<=k;j++) P.push(cam([-2.2+j/25*4.4,0,-1+Math.sin((2*j+1)*th)**2*2])); if(P.length>1) line(g,P,'#6affff',3.5); BALL(g,cam([-2.2+k/25*4.4,0,-1+Math.sin((2*k+1)*th)**2*2]),7,'#ffffff');
    mono(g,'step '+k+': P = '+(Math.sin((2*k+1)*th)**2).toFixed(4),cam([-2.3,0,1.35]),A,15); mono(g,'25 steps: 0.9995 · classical: 512 checks',cam([-2.3,0,1.08]),B,13); mono(g,'Grover iterations →',cam([.8,0,-1.25]),B,12);
    """+TL('P = sin²((2k+1)θ) = 0.9995 at k = 25','the marked item’s probability climbing like a sine as Grover steps repeat')+r"""
    return 'a cyan curve rising slowly then steeply to near the top over twenty-five steps, a white dot at its tip'; """],flat=True))

sp(n='06', slot=6, when=1982, who='in 6 · no cloning', mode='qc', slug='no-cloning-theorem', name='The Copier That Cannot Exist', check='R.checkNoClone()', zoom=1.35, blurb=B_,
   eli5="With ordinary computers, copying is easy: copy and paste. But you can't copy an unknown qubit, ever! Any copying machine would have to change how 'similar' two different qubits are, and the rules of quantum physics forbid that. That's actually useful: it's why spies can't secretly copy quantum keys. But it also means quantum computers can't protect their data by keeping backup copies; they need cleverer tricks, which the next shelf pages are about. The page tries to copy and shows why it fails.",
   grown="A unitary preserves inner products; cloning maps ⟨ψ|φ⟩ to ⟨ψ|φ⟩², equal only for 0 or 1. |0⟩ and |+⟩: 0.7071 before, 0.5 after (Wootters and Zurek; Dieks, 1982). A pair claimed at overlap 0.5 would need {F:checkNoClone(0.5)#2} after copying, and is caught. The drawing feeds two states into a copier and shows the overlaps that cannot match.",
   draw=DC2(["",r"""
    slab(g,cam,-.4,.4,-.3,.3,-.5,.5,'#3a4a5a',.9); mono(g,'copier?',cam([-.3,0,.6]),A,13); ARROW(g,cam,[-2.0,0,.3],[-.5,0,.3],'#6affff',2.5); ARROW(g,cam,[-2.0,0,-.3],[-.5,0,-.3],'#ff7ad8',2.5);
    ARROW(g,cam,[.5,0,.3],[2.0,0,.3],'rgba(106,255,255,.5)',2); ARROW(g,cam,[.5,0,-.3],[2.0,0,-.3],'rgba(255,122,216,.5)',2); mono(g,'overlap in: 0.7071',cam([-2.2,0,-.75]),A,13); mono(g,'needed out: 0.5 ✗',cam([.6,0,-.75]),'#ff9a9a',13);
    mono(g,'unitaries keep overlaps; copying squares them',cam([-2.3,0,1.35]),A,15);
    """+TL('⟨ψ|φ⟩ = 0.7071 ≠ ⟨ψ|φ⟩² = 0.5','two different states entering a would-be copier: the overlaps it would need cannot match')+r"""
    return 'a dark box with a cyan and a pink arrow going in and fainter arrows coming out, overlap numbers that disagree'; """]))

sp(n='07', slot=7, when=1994, who='CENTRE · Shor', mode='qc', slug='shor-factors-fifteen', name='The Centre: Fifteen Becomes Three Times Five', check='R.checkShor()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Much of today's internet security relies on one fact: multiplying two big numbers is easy, but splitting the answer back into them is incredibly hard. In 1994, Peter Shor found a quantum recipe that makes splitting easy. We ran his recipe, simulated, on the number 15. It finds a hidden rhythm, how often the powers of 7 repeat when you count in fifteens: every 4 steps. And from that rhythm, simple arithmetic pops out 3 and 5! On a big enough quantum computer, the same trick could break the codes protecting much of the internet. The page shows the four sharp peaks and the factors falling out.",
   grown="Period finding for a = 7, N = 15: register of q = 8 qubits in superposition, f(x) = 7ˣ mod 15 into a second register, QFT on the first; simulated exactly over all 256 values: probability 0.25 at each of 0, 64, 128, 192, multiples of 256/4, so r = 4; gcd(7² − 1, 15) = 3, gcd(7² + 1, 15) = 5 (Shor, 1994; 15 factored on an NMR machine by Vandersypen et al., 2001). a = 14 ≡ −1 finds period {F:checkShor(14):period} but only the trivial factor 15 and is caught; a = 1 has period {F:checkShor(1)#2} and is caught. The drawing raises the 256 outcome probabilities, four peaks standing.",
   draw=DC2(["const PR=R.shor(7,15,8);",r"""
    const u=Math.min(1,(t*.3)%1.4); for(let y=0;y<256;y+=1){ const p=PR[y]; if(p>1e-6){ const x=-2.1+y/256*4.2; slab(g,cam,x-.05,x+.05,-.05,.05,-1,-1+p*6*u,'#6affff',.95); mono(g,String(y),cam([x-.08,0,-1.2]),A,12); } }
    line(g,[cam([-2.1,0,-1]),cam([2.1,0,-1])],'rgba(180,210,240,.5)',1.5); mono(g,'peaks every 64 → period 256/64 = 4',cam([-2.3,0,1.35]),A,15);
    if(u>.9){ mono(g,'gcd(7² − 1, 15) = 3 · gcd(7² + 1, 15) = 5',cam([-2.3,0,1.05]),'#ffd06a',15); }
    """+TL('QFT peaks at 0, 64, 128, 192 → r = 4 → 15 = 3 × 5','the measured register after the quantum Fourier transform: four equal peaks, and the factors they give')+r"""
    return 'four tall cyan spikes evenly spaced along an axis labelled 0, 64, 128 and 192, with gold factors appearing'; """],flat=True))

sp(n='08', slot=8, when=1996, who='out 1 · the threshold', mode='qc', slug='threshold-theorem', name='Errors Shrink If You’re Good Enough', check='R.checkThreshold()', zoom=1.35, blurb=B_,
   eli5="Qubits make mistakes, a lot of them. The big discovery that made quantum computing seem possible is the 'threshold theorem': if each step makes a mistake less often than some limit, about one in a hundred, you can spread one perfect 'logical' qubit across many imperfect ones, and the more you use, the fewer mistakes get through, shrinking incredibly fast. At one mistake in a thousand, with about 1250 helper qubits, the mistakes drop to one in a hundred trillion! The page plots mistakes shrinking as the code grows.",
   grown="Fault-tolerance threshold (Aharonov and Ben-Or; Knill, Laflamme and Zurek; Kitaev, 1996–97): with surface-code scaling p_L ≈ 0.1(p/p_th)^{(d+1)/2}, p_th ≈ 10⁻²; p = 10⁻³, d = 25: p_L = 10⁻¹⁴ with about 2d² = 1250 physical qubits per logical qubit (Google showed below-threshold scaling in 2024). p = 3×10⁻³ gives 10^{F:checkThreshold(3e-3)#2}, far above 10⁻¹⁴, and is caught. The drawing plots logical error against code distance for three physical error rates.",
   draw=DC2(["",r"""
    const X=dd=>-2.2+dd/25*4.4, Y=l=>-1+(l+16)/16*2.2; [[1e-3,'#6affff'],[3e-3,'#9ab8d8'],[2e-2,'#ff7ad8']].forEach(([p,c])=>{ const P=[]; for(let dd=3;dd<=25;dd+=2) P.push(cam([X(dd),0,Y(Math.max(-16,Math.min(0,Math.log10(0.1*Math.pow(p/1e-2,(dd+1)/2)))))])); line(g,P,c,3); });
    mono(g,'p = 10⁻³: 10⁻¹⁴ at d = 25 (cyan)',cam([-2.3,0,1.35]),A,14); mono(g,'above threshold (pink): bigger codes get worse',cam([-2.3,0,1.08]),'#ff7ad8',13); mono(g,'code distance d →',cam([.8,0,-1.25]),B,12);
    """+TL('p_L ≈ 0.1(p/p_th)^{(d+1)/2} = 10⁻¹⁴','logical error rate against code size: falling fast below threshold, rising above it')+r"""
    return 'three lines from the left: a cyan one plunging, a grey one falling gently, a pink one rising'; """],flat=True))

sp(n='09', slot=9, when=2019, who='out 2 · the clock', mode='qc', slug='coherence-gate-budget', name='Four Thousand Steps Before the Blur', check='R.checkCoherence()', zoom=1.35, blurb=B_,
   eli5="A qubit can only hold its delicate state for a short while before the world around it blurs it, like a sandcastle washed by waves. For the kind of qubits in many quantum computers today, that's about a ten-thousandth of a second, and each step of a calculation takes about a forty-millionth of a second. So you only get about four thousand steps before it's ruined. Useful calculations need millions. That's why error correction matters so much. The page runs steps while the state fades.",
   grown="Superconducting transmons: coherence T₂ ≈ 100 μs, two-qubit gates ≈ 25 ns: 4000 gate times per coherence time; Shor-scale circuits need 10⁶–10⁹ operations. 10 μs gives {F:checkCoherence(10)} and is caught. The drawing ticks gates along a timeline while the state's coherence decays.",
   draw=DC2(["",r"""
    const u=(t*.2)%1; const P=[]; for(let x=0;x<=1;x+=.01) P.push(cam([-2.2+x*4.4,0,-1+Math.exp(-x*3)*1.8])); line(g,P,'#6affff',3); for(let i=0;i<40;i++){ const x=i/40; if(x<=u) line(g,[cam([-2.2+x*4.4,0,-1]),cam([-2.2+x*4.4,0,-.9])],'#ffd06a',2); }
    mono(g,'coherence 100 μs ÷ gate 25 ns = 4000 gates',cam([-2.3,0,1.35]),A,15); mono(g,'gold ticks: gates (1 drawn per 100)',cam([-2.3,0,1.08]),B,13);
    """+TL('T₂ / t_gate = 100 μs / 25 ns = 4000','the qubit’s coherence fading (cyan) while gates tick past (gold)')+r"""
    return 'a cyan curve decaying from top left to bottom right with gold tick marks filling along the bottom'; """]))

sp(n='10', slot=10, when=2014, who='out 3 · errors pile up', mode='qc', slug='error-pileup', name='Ninety-Nine Point Nine Isn’t Enough', check='R.checkPileup()', zoom=1.35, blurb=B_,
   eli5="If each step of a calculation is right 999 times out of 1000, that sounds amazing. But a calculation with a thousand steps has to get every single one right, and the chance of that is only about one in three! At 99 out of 100 per step, it's almost hopeless. Mistakes pile up like a game of telephone. That's the reason quantum computers need error correction before they can run long calculations. The page multiplies the chances step after step.",
   grown="Success of an uncorrected circuit ≈ F^G: 0.999¹⁰⁰⁰ = 0.3677; 0.99¹⁰⁰⁰ = 4.3×10⁻⁵ (two-qubit fidelities passed 0.99 around 2014). Fidelity 0.99 gives {F:checkPileup(0.99)} and is caught. The drawing multiplies the success probability along a growing circuit for both fidelities.",
   draw=DC2(["",r"""
    const X=gn=>-2.2+gn/1000*4.4; const P=[], Q=[]; for(let gn=0;gn<=1000;gn+=10){ P.push(cam([X(gn),0,-1+Math.pow(.999,gn)*2])); Q.push(cam([X(gn),0,-1+Math.pow(.99,gn)*2])); } line(g,P,'#6affff',3.5); line(g,Q,'#ff7ad8',3);
    mono(g,'0.999 per gate: 0.3677 after 1000',cam([-2.3,0,1.35]),'#6affff',14); mono(g,'0.99 per gate: almost nothing (pink)',cam([-2.3,0,1.08]),'#ff7ad8',13); mono(g,'gates →',cam([1.4,0,-1.25]),B,12);
    """+TL('0.999¹⁰⁰⁰ = 0.3677','chance an uncorrected circuit runs clean, falling with every gate')+r"""
    return 'a cyan curve falling to about a third and a pink curve plunging to zero, both from the top left'; """],flat=True))

sp(n='11', slot=11, when=2016, who='out 4 · AES', mode='qc', slug='grover-against-aes', name='Some Locks Stay Locked', check='R.checkAES()', zoom=1.35, blurb=B_,
   eli5="Will quantum computers break all the codes? Not all of them. Shor's trick breaks the kind used to set up secure connections, which is why the world is switching to new codes. But for the everyday kind of lock that scrambles your data, the best quantum trick, Grover's, only takes the square root of the work, and the square root of an unimaginably huge number is still enormous: hundreds of thousands of years, even for a fast quantum computer. Just use a longer key, and it's safe again. The page counts the years.",
   grown="Grover on a 128-bit key: about 2⁶⁴ = 1.84×10¹⁹ sequential iterations; at 10⁶ logical iterations per second, 5.84×10⁵ years, and Grover parallelises poorly (splitting over M machines saves only √M); AES-256 restores a 128-bit margin. Standards bodies began post-quantum public-key work in 2016. A 256-bit key gives 10^{F:checkAES(256)#2} years and is caught. The drawing compares the years needed with the age of the universe.",
   draw=DC2(["",r"""
    const h=Math.min(1,(t*.3)%1.4); [[5.766,'#6affff','AES-128 vs Grover: 10^5.8 yr'],[10.14,'#9ab8d8','age of the universe: 10^10.1 yr'],[24.97,'#ffd06a','AES-256 vs Grover: 10^25 yr']].forEach(([v,c,l],i)=>{ const x=-1.6+i*1.6; slab(g,cam,x-.3,x+.3,-.3,.3,-1,-1+v/25*2.1*h,c,.9); mono(g,l,cam([x-.8,0,-1.25]),c,11); });
    mono(g,'2⁶⁴ steps at a million a second: 5.84×10⁵ years',cam([-2.3,0,1.35]),A,15); mono(g,'(heights in powers of ten)',cam([-2.3,0,1.08]),B,12);
    """+TL('2⁶⁴ / 10⁶ s⁻¹ = 5.84×10⁵ years','years to brute-force a key with Grover, as powers of ten, against the age of the universe')+r"""
    return 'three bars: a short cyan one, a taller grey one, and a very tall gold one'; """]))

sp(n='12', slot=12, when=1982, who='out 5 · bigger than the universe', mode='qc', slug='hilbert-space-atoms', name='More Numbers Than Atoms', check='R.checkAtoms()', zoom=1.35, blurb=B_,
   eli5="Remember how the numbers needed double with each qubit? Keep going to 300 qubits, and you'd need more numbers than there are atoms in the entire observable universe, by a gigantic margin: about ten billion times more! No ordinary computer that could ever be built could even write down the state of 300 perfect qubits. That's both why quantum computers could be powerful, and why it's so hard to check that they're working right. The page grows a counter past the atoms of the universe.",
   grown="2³⁰⁰ = 10^90.31 amplitudes, against about 10⁸⁰ atoms in the observable universe: 10¹⁰ times more (Feynman's 1982 argument for quantum simulation). 30 qubits gives 10^{F:checkAtoms(30)#2}, a laptop's worth, and is caught. The drawing raises the amplitude count past the line of the universe's atoms.",
   draw=DC2(["",r"""
    const n=Math.min(300,Math.floor((t*30)%340)), lg=n*Math.log10(2); slab(g,cam,-.4,.4,-.3,.3,-1,-1+lg/95*2.2,lg>80?'#ffd06a':'#6affff',.9); line(g,[cam([-1.5,0,-1+80/95*2.2]),cam([1.5,0,-1+80/95*2.2])],'#ff7ad8',2); mono(g,'atoms in the universe: 10⁸⁰',cam([.6,0,-1+80/95*2.2+.1]),'#ff7ad8',13);
    mono(g,n+' qubits: 10^'+lg.toFixed(1)+' amplitudes',cam([-2.3,0,1.35]),A,15); mono(g,'300 qubits: 10^90.31',cam([-2.3,0,1.08]),B,13);
    """+TL('2³⁰⁰ = 10^90.31 > 10⁸⁰ atoms','the number of amplitudes rising with qubits, past the number of atoms in the universe (log scale)')+r"""
    return 'a bar growing upward, turning gold as it passes a pink line marked atoms in the universe'; """]))

sp(n='13', slot=13, when=2019, who='out 6 · supremacy', mode='qc', slug='supremacy-2019', name='Ten Thousand Years, or Fifteen Hours?', check='R.checkSupremacy()', zoom=1.35, blurb=B_,
   eli5="In 2019, Google announced its 53-qubit chip did a special task in 200 seconds that, they said, the world's best supercomputer would need ten thousand years for. A huge claim! But other scientists found cleverer ordinary methods, and by 2022 they did the same task in about fifteen hours on graphics chips. So the chip was still faster, but by much less than claimed, and the task itself isn't useful for anything except the test. It's a race where the finish line keeps moving. That's why this page is marked AMBER. The page compares the claim with the catch-up.",
   grown="Arute et al. (2019): Sycamore, 53 qubits, random-circuit sampling in 200 s; claimed 10⁴ years classically, a ratio of 1.58×10⁹. Tensor-network contraction (Pan, Chen and Zhang, 2022) did it in about 15 hours on 512 GPUs, 270 times the chip's time. AMBER: classical algorithms keep improving; later experiments raised the bar again; the task has no use beyond the test. 2000 s gives a claimed ratio of 10^{F:checkSupremacy(2000)#2} and is caught. The drawing sets the three times as bars on a log scale.",
   draw=DC2(["",r"""
    const h=Math.min(1,(t*.3)%1.4); [[Math.log10(200),'#6affff','chip: 200 s'],[Math.log10(15*3600),'#9ab8d8','GPUs (2022): 15 h'],[Math.log10(10000*3.15576e7),'#ffb03a','claimed: 10000 yr']].forEach(([v,c,l],i)=>{ const x=-1.6+i*1.6; slab(g,cam,x-.3,x+.3,-.3,.3,-1,-1+v/12*2.1*h,c,.9); mono(g,l,cam([x-.6,0,-1.25]),c,12); });
    mono(g,'claimed ratio 1.58×10⁹ · after catch-up 270',cam([-2.3,0,1.35]),A,15); mono(g,'AMBER: a moving classical target',cam([-2.3,0,1.08]),'#ffb03a',13);
    """+TL('10⁴ yr / 200 s = 1.58×10⁹ claimed · 15 h / 200 s = 270','the chip’s time, the classical catch-up, and the original claim, on a log scale · AMBER')+r"""
    return 'three bars on a log scale: a short cyan one, a middle grey one, a tall amber one'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='qc', slug='critic-of-quantum-computing', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because the supremacy race keeps changing. It throws out three ideas. 'A quantum computer tries every answer at once and reads the right one': no, if you just look, you get a random answer; the cancelling trick is the real work. 'Quantum computers will break all codes': no, ordinary scrambling locks survive with longer keys. And 'you can copy a qubit': no, never. Then it re-checks every page ever built here, and names the slowest.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages' functions: accepted 'Grover gives a square-root speed-up' (page 5 re-run) and 'Shor factors 15 into 3 and 5' (centre re-run); rejected 'it tries every answer and reads the right one' (1/1024 by just looking), 'it breaks all encryption' (5.84×10⁵ years for AES-128), 'you can copy a qubit' (0.7071 against 0.5). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below, naming its slowest items. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('qc',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'the cancelling is the work',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: Shor on 15 · weakest: the supremacy race',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/qc_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv21=slot_svg
def slot_svg(slot, when, who): return _sv21(slot,when,who).replace('entanglement','quantum computing')
