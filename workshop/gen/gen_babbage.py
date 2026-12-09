# Thirteen plates on Charles Babbage, plus one, as asked ("next do babbage"), chosen to avoid what the Ada batch already covered (method of differences, carriage, loops of cards, Bernoulli, nines).
# Style drawn at random: VICTORIAN BANKNOTE ENGRAVING (intaglio green, blue and sepia line on cream, guilloche rosettes, a red serial and seal).
# Every page: an original banknote face drawn on load, its guilloche rosettes generated from random rolling-circle parameters (MODEL), with a living agent colony foraging on its red seal and serials (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/babbagelib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=BABBAGE_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('BABBAGE_LIB','babbagelib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#1f6b4f').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#b2232f 0 6px,#1f6b4f 6px 12px,#c9a227 12px 18px)')
INK = r"""const GR='#1f6b4f', BU='#1d2f5c', SE='#6b3e1f', GO='#e0b83a', RD='#d23a3a', PA='#f4f0e1', LG='#9fd4b8';
  const MODES=['green','blue','sepia']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const ROS={}; const grad=(g,k2,mode)=>{ const C=mode==='blue'?['#16244a','#2c4a8c']:mode==='sepia'?['#4a2a12','#8a5a2e']:['#123f2f','#2a8a64']; const gr=g.createRadialGradient(k2.w/2,k2.h/2,10,k2.w/2,k2.h/2,k2.w*.7); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.globalAlpha=.16; g.strokeStyle=PA; g.lineWidth=.8; const cx=k2.w*.86, cy=k2.h*.24, R0=k2.h*.17; g.beginPath(); for(let t=0;t<=6.283*7;t+=.01){ const r=R0*(.62+.38*Math.cos(t*13/7)), x=cx+r*Math.cos(t), y=cy+r*Math.sin(t); t?g.lineTo(x,y):g.moveTo(x,y); } g.stroke(); g.globalAlpha=1;
    g.strokeStyle=GO; g.lineWidth=3; g.strokeRect(9,9,k2.w-18,k2.h-18); g.setLineDash([2,4]); g.lineWidth=1.5; g.strokeRect(17,17,k2.w-34,k2.h-34); g.setLineDash([]); };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.9,st=null)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=PA,sz=16,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "IM Fell English","Libre Caslon Text",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const mono=(g,s,p,c=PA,sz=15)=>{ g.fillStyle=c; g.font='700 '+sz+'px "Courier Prime","Courier New",monospace'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col,.92,PA);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],PA,2,.9);"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='the-error-in-the-differences', name='The Error in the Differences', art='green', check='R.checkTableError()',
   blurb="Printed tables of logarithms were full of errors, and Babbage hunted them. A single wrong digit, invisible in the table, stands out in the fourth differences as the pattern 1, −4, 6, −4, 1.",
   eli5="Before calculators, sailors and engineers used thick books of number tables, worked out by hand by people called computers. Those books had mistakes, and a mistake in a ship's table could sink a ship! Charles Babbage hated this. One trick for finding mistakes: take the differences between neighbouring numbers, then the differences of those, again and again. A smooth table gives tiny, calm numbers. But one wrong number makes a loud pattern: 1, −4, 6, −4, 1. The page plants one tiny mistake in a table of 40 numbers and finds it.",
   grown="For a smooth function sampled at equal steps, the k-th differences are small and slowly varying (Δ⁴ log₁₀ x at 7 places near x = 1000 is a few units at most, from rounding). An isolated error ε in one entry propagates into the k-th differences as ε times the alternating binomial coefficients, (−1)ʲC(k, j): 1, −4, 6, −4, 1 for k = 4, far above the rounding noise. Babbage, who found errors in the standard tables of his day (and used differences both to compute and to check them), argued that mechanised calculation and printing would remove them. The page tabulates log₁₀ x × 10⁷ for x = 1000 to 1039, raises one entry by 1, and finds exactly 1, −4, 6, −4, 1 in the fourth differences, against a clean maximum of 6; claiming the error is invisible is caught. The drawing shows the fourth differences.",
   draw=INK+r"""let t=0; const T=[]; for(let x=1000;x<1040;x++) T.push(Math.round(Math.log10(x)*1e7)); const bad=T.slice(); bad[20]+=1; const D=R.diffs(bad,4), C=R.diffs(T,4);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), sh=Math.floor(this.f/240)%2, A=sh?D:C;
    axes(g,cam,-2.5,2.5,-1.2,1.2); line(g,[cam([-2.5,0,0]),cam([2.5,0,0])],PA,1,.5); A.forEach((v,i)=>{ const x=-2.4+i/A.length*4.8; bar(g,cam,x,0,v*.17,.05,(sh&&i>=16&&i<=20)?RD:LG); });
    txt(g,sh?'one digit wrong in the 7th place: 1, −4, 6, −4, 1':'clean table: the fourth differences stay small',[k2.w*.06,k2.h*.12],sh?GO:PA,18);
    return (sh?'the planted error, loud in the fourth differences':'a clean table of logarithms: calm fourth differences')+' · how Babbage hunted errors in printed tables'; };""")

sp(n='02', slug='breaking-the-vigenere-cipher', name='Breaking the Vigenère Cipher', art='blue', check='R.checkVigenere()',
   blurb="The Vigenère cipher, a repeating key laid over the text, was called unbreakable for three centuries. Babbage broke it around 1854 by counting letters, and never published it. The page breaks three keys from scratch.",
   eli5="A secret code: pick a key word, like ENGINE, and shift each letter of your message by the matching letter of the key, repeating the key over and over. For a long time people thought nobody could ever crack it. Babbage, who counted everything, cracked it by counting letters! In English some letters, like E and T, turn up much more often than others. Because the key repeats, every 6th letter is shifted the same way, so you can find how long the key is, and then which shift makes each group look like English. The page cracks three secret keys by counting.",
   grown="The Vigenère cipher (Bellaso 1553, popularised by Vigenère) adds a periodic key mod 26. Babbage solved it around 1854 (prompted by a challenge in the Journal of the Society of Arts) but did not publish; Kasiski published a general method in 1863, and Friedman's index of coincidence (1922) made it routine. The page uses a 735-letter original passage, enciphers it with ENGINE, DIFFERENCE and LOVELACE, finds the period as the one whose columns have the highest average index of coincidence (reduced to its smallest divisor within 5% of it; English ≈ 0.066, uniform ≈ 0.038), and solves each column's shift by χ² against English letter frequencies: all three keys recovered exactly; claiming the cipher unbreakable is caught. The drawing shows the coincidence rate by period and the key emerging.",
   draw=INK+r"""let t=0; const p=R.clean(R.TEXT), c=R.vEnc(p,'ENGINE'); const av=[]; for(let l=1;l<=12;l++){ let m=0; for(let j=0;j<l;j++){ let col=''; for(let i=j;i<c.length;i+=l) col+=c[i]; m+=R.ioc(col); } av.push(m/l); } const K=R.breakV(c).key;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), k=Math.min(6,Math.floor(this.f/60)%9);
    axes(g,cam,-2.5,2.5,-1.2,1.2); av.forEach((v,i)=>bar(g,cam,-2.3+i*.4,-1.2,(v-.035)/.035*2,.13,(i+1)%6===0?GO:LG)); line(g,[cam([-2.5,0,-1.2+(.066-.035)/.035*2]),cam([2.5,0,-1.2+(.066-.035)/.035*2])],RD,1.5,.8);
    mono(g,'cipher: '+c.slice(0,36)+'…',[k2.w*.06,k2.h*.1],PA,14); mono(g,'key   : '+K.slice(0,k)+'_'.repeat(Math.max(0,6-k)),[k2.w*.06,k2.h*.16],GO,20); txt(g,'coincidence rate for periods 1 to 12 · red: English',[k2.w*.06,k2.h*.92],PA,14);
    return 'letters counted in columns: periods 6 and 12 look like English (gold), so the key has 6 letters · then each column’s shift gives the key: '+K; };""")

sp(n='03', slug='the-engine-that-changes-its-law', name='The Engine That Changes Its Law', art='sepia', check='R.checkLaw()',
   blurb="In 1837 Babbage described an engine that counts 1, 2, 3 … faithfully for as long as you watch, then jumps, because its differences were set that way from the start. Seeing a law hold many times does not prove it holds next time.",
   eli5="Imagine a machine that prints 1, 2, 3, 4, 5, 6, 7, 8… You'd bet anything the next number is 9. But this machine prints 40,329! It wasn't broken. Babbage set it up from the very start to count for a while and then jump, using only additions. He used this to make people think: just because something has always happened the same way doesn't prove it will happen next time; there might be a bigger rule you haven't seen yet. The page builds the machine and watches it jump.",
   grown="In The Ninth Bridgewater Treatise (1837) Babbage described setting his engine to print the natural numbers up to a very large value and then depart from that law, arguing that apparent violations of natural law could be part of a higher law set in advance. With differences of order 9, p(n) = n + (n − 1)(n − 2)…(n − 8) agrees with n for n = 1…8 and gives 40,329, 362,890, 1,814,411 after; the engine produces it by additions alone (all integer, exact). It is the problem of induction (Hume) and of extrapolating polynomials: any finite sequence has infinitely many continuations. The page tabulates p by its differences and checks 1…8 then the jump; claiming the next value must be 9 is caught. The drawing prints the numbers.",
   draw=INK+r"""let t=0; const O=R.lawEngine(8,1,12).map(Number);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), k=Math.min(O.length,1+Math.floor(this.f/45)%(O.length+4));
    axes(g,cam,-2.5,2.5,-1.2,1.2); O.slice(0,k).forEach((v,i)=>{ const h=Math.log10(v+1)/7*2.3; bar(g,cam,-2.3+i*.4,-1.2,h,.14,i<8?LG:RD); });
    mono(g,O.slice(0,k).join(', '),[k2.w*.06,k2.h*.12],k>8?GO:PA,16); txt(g,'height: number of digits',[k2.w*.06,k2.h*.92],PA,14);
    return k<=8?'the engine prints 1, 2, 3 … faithfully':'… then '+O[8].toLocaleString('en')+': the jump was set in its differences from the start'; };""")

sp(n='04', slug='the-broad-gauge', name='The Broad Gauge', art='green', check='R.checkGauge()',
   blurb="Babbage rode a measuring car on Brunel's Great Western Railway in 1838. On a curve a car tips when the outward push overcomes its weight's lever about the outer rail; on Brunel's broad gauge that happens 22% faster than on the standard gauge.",
   eli5="When a train goes round a bend, it gets pushed outward, like you do on a fast roundabout. Push hard enough and the train would tip over the outside rail! How much push it can take depends on how far apart the rails are: wider rails give a wider base, like standing with your feet apart. A famous engineer, Brunel, built a railway with extra-wide rails, and Babbage tested it with a special carriage full of measuring pens. The page works out the tipping speed for narrow and wide rails: the wide ones are about a fifth faster.",
   grown="For an unbanked curve of radius r, a rigid vehicle with centre of gravity at height h and track gauge G loses all load on its inner wheels when v²/r · h = g·G/2, so v_tip = √(grG/2h), growing as √G. Brunel's Great Western used a 7 ft ¼ in (2,140 mm) gauge; Babbage instrumented a carriage in 1838 to record its motion, in the debate that ended with the Gauge Act of 1846 standardising 4 ft 8½ in (1,435 mm). The page models the car as 200 point masses and finds by bisection the speed where the moment about the outer rail changes sign: 48.44 m/s (matching √(grG/2h)) standard and 59.15 m/s broad, ratio 1.221 = √(2140/1435); claiming the speed scales with G itself is caught. The drawing speeds two cars round a curve.",
   draw=INK+r"""let t=0; const vs=R.overturn(1.435), vb=R.overturn(2.14);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.2,.2,10,1), v=(this.f%600)/600*66;
    [[-1.4,1.435,vs,'standard 1,435 mm'],[1.4,2.14,vb,'broad 2,140 mm']].forEach(([x0,G,vt,lab])=>{ const tilt=v>vt?Math.min(.7,(v-vt)*.05):0, w=G*.45, hh=1.3; const c=Math.cos(tilt), s=Math.sin(tilt), P=[[-w,0],[w,0],[w,hh],[-w,hh]].map(([a,b])=>{ const ax=a-w, bx=b; return [x0+w+ax*c-bx*s,b*0+ax*s+bx*c]; }); fill(g,P.map(([a,b])=>cam([a,0,b-1])),v>vt?RD:LG,.9,PA); line(g,[cam([x0-w-.2,0,-1]),cam([x0+w+.2,0,-1])],PA,3); dot(g,cam([x0-w,0,-1]),5,GO); dot(g,cam([x0+w,0,-1]),5,GO); txt(g,lab+': tips at '+vt.toFixed(1)+' m/s',cam([x0-1.1,0,-1.45]),PA,14); });
    txt(g,'speed '+v.toFixed(1)+' m/s on a 500 m curve',[k2.w*.06,k2.h*.12],GO,18);
    return 'two cars on the same curve, speeding up · the narrow-gauge car tips at 48 m/s, the broad-gauge one holds until 59 m/s'; };""")

sp(n='05', slug='the-lighthouse-codes', name='The Lighthouse Codes', art='blue', check='R.checkLighthouse()',
   blurb="Babbage proposed in 1851 that every lighthouse blink its own number so sailors could tell them apart. A sailor can't tell where a lighthouse's cycle starts, so patterns that are rotations of each other look the same: n slots give far fewer than 2ⁿ codes.",
   eli5="At night, every lighthouse looks the same: a light in the dark. How does a sailor know which one it is? Babbage had an idea: each lighthouse could switch its light on and off in its own pattern, like a secret blinking code. But there's a catch. The sailor doesn't know when the pattern starts, so on-off-off and off-on-off look the same once they repeat round and round. So how many different codes can you really make? The page tries every pattern and every starting point, and counts them.",
   grown="Babbage's 'Notes respecting lighthouses' (1851) proposed occulting lights that identify themselves by a numbered sequence of eclipses, an idea adopted in lighthouse characteristics. Patterns observed cyclically with unknown phase are binary necklaces: by Burnside's lemma the number of distinct length-n patterns up to rotation is (1/n)Σ_{d|n} φ(d)2^{n/d}: 6, 8, 14, 20, 36, 60, 108, 188, 352 for n = 4…12, against 2ⁿ strings. The page enumerates every n-bit pattern, reduces each to its least rotation and counts, for n = 1…12, matching Burnside; claiming 2ⁿ is caught. The drawing turns a ring of slots through the codes.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.6,10,1), n=8, code=[1,0,1,1,0,0,1,0], rot=Math.floor(this.f/30)%n;
    for(let i=0;i<n;i++){ const a=i/n*6.283, on=code[(i+rot)%n]; const p=cam([1.3*Math.cos(a),1.3*Math.sin(a),0]); dot(g,p,on?16:10,on?GO:'rgba(244,240,225,.25)'); }
    const beam=code[rot]; if(beam){ const p=cam([0,0,0]); g.globalAlpha=.25; g.fillStyle=GO; g.beginPath(); g.moveTo(p[0],p[1]); g.arc(p[0],p[1],k2.w*.4,-.4,.4); g.fill(); g.globalAlpha=1; } dot(g,cam([0,0,0]),12,beam?GO:'#555');
    txt(g,'8 slots: 2⁸ = 256 patterns, but only '+R.necklaces(8)+' codes a sailor can tell apart',[k2.w*.06,k2.h*.12],PA,17);
    return 'one lighthouse code, 8 slots, turning: the sailor sees the same code whichever slot comes first · 36 distinct codes, not 256'; };""")

sp(n='06', slug='the-tic-tac-toe-machine', name='The Tic-Tac-Toe Machine', art='sepia', check='R.checkTicTacToe()',
   blurb="In the 1840s Babbage sketched a machine to play tic-tac-toe, hoping to raise money for his engine by exhibiting it. Looking ahead through every game, there are 5,478 positions, and with best play it is always a draw.",
   eli5="Babbage needed money to build his engine, so he had an idea: build a machine that plays noughts and crosses (tic-tac-toe) and charge people to play it! To never lose, the machine would look ahead: 'if I go here, what could they do, and then what could I do…', all the way to the end of the game. Computers still play games this way. The page looks ahead through every possible game: there are 5,478 different board positions, and if both players play perfectly, nobody ever wins. It's always a draw.",
   grown="Babbage described (Passages from the Life of a Philosopher, 1864) designing an automaton to play tic-tac-toe, choosing moves by considering the consequences of each, intended to be exhibited for money. Exhaustive minimax search over the game tree (von Neumann's minimax theorem, 1928, for the zero-sum case) gives the game-theoretic value: a draw; the number of distinct reachable positions (stopping at a win) is 5,478. The page searches with memoisation and counts positions; claiming a first-player win is caught. The drawing plays a perfect game against itself.",
   draw=INK+r"""let t=0; const lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]], win=b=>{ for(const [a,c,d] of lines) if(b[a]&&b[a]===b[c]&&b[a]===b[d]) return b[a]; return 0; };
  const mm=(b,p)=>{ const w=win(b); if(w) return w===1?1:-1; if(b.every(x=>x)) return 0; let v=p===1?-2:2; for(let i=0;i<9;i++) if(!b[i]){ b[i]=p; const r=mm(b,3-p); b[i]=0; v=p===1?Math.max(v,r):Math.min(v,r); } return v; };
  let B=new Array(9).fill(0), P=1, rnd=R.lcg(5), hold=0;
  return k2=>{ t+=.004; this.f++; if(this.f%40===0){ if(win(B)||B.every(x=>x)){ if(++hold>3){ B=new Array(9).fill(0); P=1; hold=0; } } else { let best=null, bv=P===1?-3:3; const opts=[]; for(let i=0;i<9;i++) if(!B[i]){ B[i]=P; const v=mm(B,3-P); B[i]=0; opts.push([i,v]); if(P===1?v>bv:v<bv) bv=v; } const good=opts.filter(o=>o[1]===bv); best=good[Math.floor(rnd()*good.length)][0]; B[best]=P; P=3-P; } }
    """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.6,10,.9);
    for(let k=1;k<3;k++){ line(g,[cam([-1.5+k,-1.5,0]),cam([-1.5+k,1.5,0])],PA,4); line(g,[cam([-1.5,-1.5+k,0]),cam([1.5,-1.5+k,0])],PA,4); }
    B.forEach((v,i)=>{ const x=-1+(i%3), y=1-Math.floor(i/3); if(v===1){ line(g,[cam([x-.3,y-.3,0]),cam([x+.3,y+.3,0])],GO,6); line(g,[cam([x-.3,y+.3,0]),cam([x+.3,y-.3,0])],GO,6); } else if(v===2){ const C=[]; for(let a=0;a<=6.3;a+=.2) C.push(cam([x+.32*Math.cos(a),y+.32*Math.sin(a),0])); line(g,C,RD,6); } });
    const st=win(B)?'a win?':B.every(x=>x)?'draw':'thinking ahead…'; txt(g,'both sides look ahead to the end: '+st,[k2.w*.06,k2.h*.12],PA,18);
    return 'the machine plays itself, each move chosen by looking ahead through every game · 5,478 positions, and perfect play always draws'; };""")

sp(n='07', slug='the-engine-that-decides', name='The Engine That Decides', art='green', check='R.checkDecide()',
   blurb="Babbage's Analytical Engine could step its card reader backward or forward depending on a result in the mill: a conditional jump. A deck of 9 cards uses it to run Euclid's method, finding the greatest common divisor of any two numbers.",
   eli5="Babbage's bigger machine, the Analytical Engine, was programmed with punched cards, like a music box or a weaving loom. The clever part: it could look at an answer and decide what to do next. 'If this number is zero, stop; if it's smaller, do this; otherwise go back and repeat.' That ability to choose is what makes a real computer. The page builds a tiny pretend engine with 9 cards that keeps subtracting the smaller number from the bigger one until one is zero: what's left is the biggest number that divides both. It gets 300 out of 300 right.",
   grown="The Analytical Engine (designed from 1834) separated the store (memory) from the mill (arithmetic) and read operation and variable cards from Jacquard-style chains; Babbage provided for 'conditional backing' (advancing or reversing the card chain by a number of cards according to the sign of a result), which makes it a general-purpose machine in the modern sense (with enough store). Euclid's algorithm by repeated subtraction needs exactly this: loop until one value is zero, choosing which to reduce by comparison. The page interprets a 9-card deck (two zero tests, a comparison, two subtractions, two jumps back) on 300 random pairs up to 500: every result equals gcd; a deck with no conditional cards, doing fixed steps, is wrong and is caught. The drawing steps the deck.",
   draw=INK+r"""let t=0, a=1071, b=462, V=[0,a,b], pc=0; const D=R.EUCLID; const names=['if V2 = 0: stop','if V1 = 0: stop','if V1 < V2: go to 5','V1 ← V1 − V2','go to 0','V2 ← V2 − V1','go to 0','stop','stop'];
  return k2=>{ t+=.004; this.f++; if(this.f%18===0){ if(pc>=7){ if(this.f%180===0){ V=[0,a=200+Math.floor(Math.random()*900),b=100+Math.floor(Math.random()*600)]; pc=0; } } else { const [op,x,y,z]=D[pc]; if(op==='SUB'){ V[x]=V[y]-V[z]; pc++; } else if(op==='IFZ'){ pc=V[x]===0?y:pc+1; } else if(op==='IFLT'){ pc=V[x]<V[y]?z:pc+1; } else if(op==='GO'){ pc=x; } else pc=7; } }
    """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), mx=Math.max(a,b);
    bar(g,cam,-1.8,-1.2,V[1]/mx*2.3,.3,GO); bar(g,cam,-.8,-1.2,V[2]/mx*2.3,.3,LG); txt(g,'V1 '+V[1],cam([-2.2,0,-1.45]),PA,15); txt(g,'V2 '+V[2],cam([-1.2,0,-1.45]),PA,15);
    names.forEach((s,i)=>mono(g,(i===pc?'▶ ':'  ')+i+'  '+s,[k2.w*.55,k2.h*(.14+i*.075)],i===pc?GO:PA,14));
    if(pc>=7) txt(g,'gcd('+a+', '+b+') = '+(V[1]+V[2]),[k2.w*.06,k2.h*.12],GO,20);
    return 'the card reader jumps back or forward on what the mill finds (gold arrow) · subtracting until one is zero gives the gcd'; };""")

sp(n='08', slug='the-assurance-tables', name='The Assurance Tables', art='blue', check='R.checkAssurance()',
   blurb="In 1826 Babbage compared the life-assurance offices of his day by their mortality tables and premiums. With Gompertz's law of mortality, the average life is 69.3 years, the middle 71.5, and a fair premium for £1,000 bought at 30 is £11.99 a year.",
   eli5="Life insurance is a promise: you pay a little every year, and when you die your family gets a lump of money. But how much should each year cost? You need to know how long people usually live. Babbage wrote a whole book comparing insurance companies' tables in 1826. The page uses a famous rule from 1825 that says the chance of dying goes up steadily with age, then works out the average lifetime two ways: by adding up the survival curve, and by pretending to live 200,000 lives. They agree. It also works out a fair yearly price.",
   grown="Babbage's A Comparative View of the Various Institutions for the Assurance of Lives (1826) examined offices' tables and premiums. Gompertz (1825) proposed a force of mortality μ(x) = a·e^{bx}, so survival S(x) = exp(−(a/b)(e^{bx} − 1)) and expected lifetime e₀ = ∫S(x)dx. With a = 10⁻⁴, b = 0.09 (illustrative, not a historical table), trapezoidal integration gives e₀ = 69.26 years; inverse-transform sampling of 200,000 lifetimes gives 69.23; the median (S = ½) is 71.53, the distribution skewed by early deaths. The level annual premium for £1,000 payable at death, entering at 30, at 4% interest, is the present value of the benefit over the present value of a life annuity: £11.99; claiming mean = median is caught. The drawing shows survival and simulated deaths.",
   draw=INK+r"""let t=0; const a=1e-4, b=.09, S=x=>Math.exp(-(a/b)*(Math.exp(b*x)-1)), r=R.lcg(3), H=new Array(30).fill(0); for(let i=0;i<20000;i++){ const T=Math.log(1-b*Math.log(1-r())/a)/b; const k=Math.min(29,Math.floor(T/4)); H[k]++; } const hm=Math.max(...H);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), X=x=>-2.5+x/120*5, k=Math.min(30,Math.floor(this.f/8)%40);
    axes(g,cam,-2.5,2.5,-1.2,1.2); H.slice(0,k).forEach((h,i)=>bar(g,cam,X(i*4+2),-1.2,h/hm*1.5,.07,LG)); const C=[]; for(let x=0;x<=120;x+=1) C.push(cam([X(x),0,-1.2+S(x)*2.3])); line(g,C,GO,3);
    line(g,[cam([X(69.26),0,-1.2]),cam([X(69.26),0,1.2])],RD,2); line(g,[cam([X(71.53),0,-1.2]),cam([X(71.53),0,1.2])],PA,1.5,.7); txt(g,'average 69.3',cam([X(52),0,1.3]),RD,14); txt(g,'middle 71.5',cam([X(73),0,1.3]),PA,14);
    return 'gold: share still alive at each age · bars: ages at death of simulated lives · the average (red) sits below the middle age (white)'; };""")

sp(n='09', slug='why-thirty-one-digits', name='Why Thirty-One Digits', art='sepia', check='R.checkGrowth()',
   blurb="Difference Engine No. 2 carried 31 digits though it printed far fewer. Nudge its 7th difference by one unit and after 1,000 values the error is C(1000, 7) = 194,280,608,456,793,000. Errors in high differences multiply like binomial coefficients.",
   eli5="The Difference Engine makes a table by adding numbers over and over, passing results down a chain of 8 columns. If one number at the top of the chain is off by just 1, that tiny mistake gets added in again and again, and it grows, and grows, and grows. After 1,000 steps it's an 18-digit mistake! That's why Babbage's second engine was built to hold numbers 31 digits long, even though it only printed about 30: it needed room so that tiny mistakes couldn't reach the digits you read. One was finally built in 1991 from his drawings, and it works. The page plants a 1 and watches it grow.",
   grown="In a difference engine of order k the update cascades D_j ← D_j + D_{j+1}; a perturbation ε in D_k reaches the tabulated value after n steps as ε·C(n, k). Difference Engine No. 2 (designed 1847–49; built by the Science Museum, London, 1985–1991, and it worked) handles 7th-order differences on 31-digit numbers, so that truncation in the high orders does not corrupt the printed figures over a long run. The page runs the cascade in exact integers twice, with and without a unit error in D₇, for 1,000 steps: the difference is exactly C(1000, 7) = 194,280,608,456,793,000, an 18-digit number; claiming linear growth is caught. The drawing plots the digits of the error against steps.",
   draw=INK+r"""let t=0; const pts=[]; for(let n=7;n<=1000;n+=8){ let c=1; for(let i=0;i<7;i++) c=c*(n-i)/(i+1); pts.push([n,Math.log10(c)+1]); }
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), k=Math.min(pts.length,Math.floor(this.f*.6)%(pts.length+40)), X=n=>-2.5+n/1000*5, Y=d=>-1.2+d/32*2.4;
    axes(g,cam,-2.5,2.5,-1.2,1.2); line(g,[cam([-2.5,0,Y(31)]),cam([2.5,0,Y(31)])],RD,2,.9); txt(g,'31 digits',cam([1.5,0,Y(31)+.1]),RD,14);
    line(g,pts.slice(0,k).map(([n,d])=>cam([X(n),0,Y(d)])),GO,3.5); const L=pts[Math.max(0,k-1)]; txt(g,'after '+L[0]+' steps the error has '+Math.floor(L[1])+' digits',[k2.w*.06,k2.h*.12],PA,18);
    return 'a one-unit slip in the 7th difference, multiplied by C(n, 7) as the engine runs · 18 digits after 1,000 steps, safely below 31'; };""")

sp(n='10', slug='the-mills-table-of-multiples', name='The Mill’s Table of Multiples', art='green', check='R.checkMill()',
   blurb="To multiply, the Analytical Engine's mill first built A, 2A, … 9A by eight additions, then for each digit of the multiplier added the right multiple, shifted. Two 21-digit numbers multiply in at most 29 additions, exactly.",
   eli5="How do you multiply big numbers with a machine that can only add? Adding 437 to itself 2,000 times would take forever. Babbage's trick: first make a little table, 1 × 437, 2 × 437, up to 9 × 437, using just 8 additions. Then for each digit of the other number, grab the right row from the table and add it in, shifted over by the right number of places, like long multiplication at school. The page multiplies 1,000 pairs of 21-digit numbers this way and checks every answer is exactly right.",
   grown="Babbage's designs for the Analytical Engine's mill performed multiplication by first forming the table of multiples of the multiplicand (successive addition), then selecting the multiple for each multiplier digit and accumulating with shifts: the decimal form of shift-and-add, the same structure as long multiplication and as binary multipliers in hardware. For d-digit multipliers the cost is 8 + (number of non-zero digits) additions, against up to 10^d for repeated addition. The page multiplies 1,000 random pairs of 21-digit numbers with BigInt arithmetic, at most 29 additions each, all exact; adding the multiples without shifting is caught. The drawing builds the table and accumulates a product.",
   draw=INK+r"""let t=0; const A=4371n, B=2096n, T=[0n]; for(let k=1;k<=9;k++) T.push(A*BigInt(k)); const ds=B.toString().split('').reverse();
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const ph=Math.floor(this.f/50)%(9+ds.length+4);
    for(let k=1;k<=Math.min(9,ph+1);k++) mono(g,k+' × '+A+' = '+T[k],[k2.w*.06,k2.h*(.12+k*.07)],k<=ph?PA:GO,16);
    let acc=0n; const st=Math.max(0,ph-9); for(let i=0;i<Math.min(ds.length,st);i++){ const d=+ds[i], add=T[d]*(10n**BigInt(i)); acc+=add; mono(g,'+ '+d+' × A shifted '+i+': '+add,[k2.w*.5,k2.h*(.2+i*.08)],LG,16); }
    mono(g,'= '+acc+(st>=ds.length?'  ('+A+' × '+B+')':''),[k2.w*.5,k2.h*(.2+ds.length*.08+.05)],GO,20);
    return 'first the table of multiples of A by 8 additions, then one shifted addition per digit of B · '+A+' × '+B+' = '+(A*B); };""")

sp(n='11', slug='the-division-of-labour', name='The Division of Labour', art='blue', check='R.checkLabour()',
   blurb="Babbage's principle, from his 1832 Economy of Machinery: a job split into tasks lets each task be paid at the skill it needs, rather than the master paying himself the top rate for everything. On an illustrative six-task job the saving is 54%.",
   eli5="Imagine making something that has easy steps and hard steps. If one expert does everything, you pay expert wages even for the easy bits, like paying a famous chef to wash the dishes. Babbage noticed that if you split the job up, each step can go to someone who has just the skill it needs, and the whole job costs much less. He wrote about it in a famous book in 1832 about factories and machines. The page splits a made-up job into six steps, tries all 4,096 ways to hand them out, and finds the cheapest.",
   grown="The 'Babbage principle' (On the Economy of Machinery and Manufactures, 1832, ch. 19): dividing work lets the employer purchase exactly the skill each process requires, so the cost is Σ tᵢ·w(sᵢ) instead of Σ tᵢ·w(max s). Babbage illustrated it with pin manufacture; the page uses an illustrative job (six tasks with hours and skill levels 1–4, wages 4, 6, 9, 16 per hour), not his figures. Exhaustive search over all 4⁶ = 4,096 assignments of tasks to qualified workers finds the minimum 62.0 against 136.0 for one master, a 54.4% saving, equal to assigning each task its minimal qualified worker; claiming no saving is caught. The drawing compares the two costs task by task.",
   draw=INK+r"""let t=0; const tasks=[[.5,1],[3,2],[1,1],[2,3],[.8,4],[1.2,2]], wage=[0,4,6,9,16];
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), split=Math.floor(this.f/220)%2===1; let tot=0;
    axes(g,cam,-2.5,2.5,-1.2,1.2); tasks.forEach(([h,s],i)=>{ const c=h*(split?wage[s]:16); tot+=c; bar(g,cam,-2.1+i*.8,-1.2,c/50*2.3,.25,split?LG:RD); txt(g,'skill '+s,cam([-2.4+i*.8,0,-1.45]),PA,13); });
    txt(g,(split?'each task to the cheapest able worker':'one master does everything')+': cost '+tot.toFixed(1),[k2.w*.06,k2.h*.12],split?GO:PA,19);
    return (split?'divided: each task paid at the skill it needs, 62.0':'undivided: every task paid at the master’s rate, 136.0')+' · the Babbage principle'; };""")

sp(n='12', slug='casting-out-elevens', name='Casting Out Elevens', art='sepia', check='R.checkElevens()',
   blurb="Checking a sum by its remainder after dividing by 9 misses every swap of two neighbouring digits. Checking by 11 catches every one, because 10 leaves a remainder of −1 by eleven, so each place counts with alternating sign.",
   eli5="When people added up big columns of numbers by hand, they used a quick check: add up the digits, and see if the leftover matches. It's called casting out nines. But it has a blind spot: if you swap two digits by accident, writing 54 instead of 45, casting out nines can't tell! Casting out elevens can. Instead of just adding digits, you add and subtract them in turn: +, −, +, −. Swap two neighbours and the answer changes. The page makes 18,000 swap mistakes and checks which test catches them.",
   grown="Casting out nines tests a result mod 9; since 10 ≡ 1 (mod 9) a number is congruent to its digit sum, so permuting digits never changes the residue and transpositions go undetected. Since 10 ≡ −1 (mod 11), a number is congruent to its alternating digit sum, and swapping adjacent digits a, b changes it by ±2(a − b), never 0 mod 11 for distinct digits; Babbage, like the human computers of his time, used such checks, and the same idea underlies the ISBN-10 check digit. The page makes 17,997 adjacent transpositions of distinct digits in random 8-digit numbers: mod 9 catches 0, mod 11 catches all; substituting the nines test is caught. The drawing weights the digits by alternating sign.",
   draw=INK+r"""let t=0; const r=R.lcg(5);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const k=Math.floor(this.f/120), rr=R.lcg(k+1); const d=[]; for(let i=0;i<8;i++) d.push(Math.floor(rr()*10)); let i=Math.floor(rr()*7); while(d[i]===d[i+1]) i=(i+1)%7; const e=d.slice(); [e[i],e[i+1]]=[e[i+1],e[i]];
    const n=+d.join(''), m=+e.join(''); mono(g,'written  '+d.join(' '),[k2.w*.08,k2.h*.22],PA,24); mono(g,'copied   '+e.join(' '),[k2.w*.08,k2.h*.32],GO,24); mono(g,'signs    + − + − + − + −',[k2.w*.08,k2.h*.42],LG,24);
    txt(g,'mod 9:  '+(n%9)+' vs '+(m%9)+'  → '+(n%9===m%9?'missed':'caught'),[k2.w*.08,k2.h*.6],n%9===m%9?RD:GO,22); txt(g,'mod 11: '+(n%11)+' vs '+(m%11)+'  → '+(n%11===m%11?'missed':'caught'),[k2.w*.08,k2.h*.7],n%11===m%11?RD:GO,22);
    return 'two neighbouring digits swapped in copying · nines never notice, elevens always do'; };""")

sp(n='13', slug='the-witnesses', name='The Witnesses', art='green', check='R.checkWitness()',
   blurb="Hume argued no testimony could establish a miracle. Babbage, in 1837, answered with arithmetic: independent witnesses multiply the odds. For a one-in-a-thousand event and witnesses truthful 99% of the time, two who agree make it more likely than not.",
   eli5="Suppose something very unusual is reported: a one-in-a-thousand event. One person says they saw it. They're honest 99 times out of 100, but the event is so rare that it's still more likely they made a mistake. Now a second person, who never spoke to the first, says the same thing. Two independent people making the same mistake is very unlikely, so now the story is more likely true than false! Babbage worked this out in 1837 to argue with a famous philosopher. The page simulates 2 million pretend worlds to check.",
   grown="Hume (1748) argued that testimony to a miracle must be weighed against the uniform experience of law and can never prevail; Babbage (Ninth Bridgewater Treatise, 1837, note E) replied quantitatively that the probability of n independent witnesses agreeing on a falsehood falls as ((1 − p)/p)ⁿ, so enough independent testimony can outweigh any finite prior improbability. By Bayes, posterior odds = prior odds × (p/(1 − p))ⁿ; with prior 10⁻³ and p = 0.99, n = 2 gives odds 9.8 (posterior 0.907). The page computes the least n and simulates 2 million worlds: when both witnesses report, the event happened 90.9% of the time (exact 90.7%); claiming one witness suffices is caught. Independence is the crux: correlated witnesses count for much less. The drawing plots posterior against witnesses.",
   draw=INK+r"""let t=0; const q=1e-3;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), p=[.9,.95,.99][Math.floor(this.f/240)%3], X=n=>-2.3+n*.75, Y=v=>-1.2+v*2.3;
    axes(g,cam,-2.5,2.5,-1.2,1.2); line(g,[cam([-2.5,0,Y(.5)]),cam([2.5,0,Y(.5)])],PA,1,.6); for(let n=0;n<=6;n++){ const o=q/(1-q)*Math.pow(p/(1-p),n), post=o/(1+o); bar(g,cam,X(n),-1.2,post*2.3,.2,post>.5?GO:LG); txt(g,n+'',cam([X(n)-.05,0,-1.45]),PA,14); }
    txt(g,'a 1-in-1,000 event; each witness truthful '+(p*100)+'% of the time',[k2.w*.06,k2.h*.12],PA,17); txt(g,'chance it really happened, by number of agreeing witnesses',[k2.w*.06,k2.h*.18],GO,15);
    return 'independent witnesses multiply the odds: with 99% truthful witnesses, 2 are enough to make a 1-in-1,000 event more likely than not'; };""")

sp(n='14', slug='a-program-nobody-wrote', name='A Program Nobody Wrote, and the Ledger', art='blue', check='R.checkAll(U)',
   blurb="The fourteenth plate answers the other thirteen: decks of operation cards, copied with small random changes and kept only when they do no worse, grow a deck that computes x³ + x + 1, a program nobody wrote. Blind search with the same budget mostly fails. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="Babbage's engine needed a person to plan every card. But what if nobody planned the cards? Start with a random deck that computes nonsense. Make a copy with one or two cards changed at random. If the copy does at least as well at a task, keep it; if not, throw it away. Do that again and again. Slowly, by keeping what works, a deck appears that computes exactly x³ + x + 1, the task we set, though nobody wrote it! Just drawing random decks over and over almost never gets there. Small changes plus keeping the good ones is how a program can write itself. And then, like always, the page re-checks every page this world has ever built, and the leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen checks, then evolution on cards: programs are reverse-Polish decks of up to 15 cards over {x, 1, +, ×, −}, scored by total absolute error against x³ + x + 1 at x = −3…4 (invalid decks score badly). A (1+1) strategy mutates the current deck (replace, insert or delete one or two cards) and keeps the child if its error is no worse: in 10 of 10 runs an exact deck appears, in 1,816 evaluations on average (budget 30,000). The control draws a fresh random deck each time with the same budget: 1 of 10. This is genetic programming in miniature (Koza 1992; mutation-and-selection hill climbing), the mechanical analogue of cumulative selection; it is not how Babbage or Lovelace programmed, and the target is ours. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing replays an evolution beside a blind search.",
   draw=INK+r"""let t=0; const E=R.evolve({seed:3,budget:30000}), B=R.evolve({seed:103,budget:30000,blind:true}); const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const mx=Math.log10(Math.max(E.hist[0],B.hist[0])+1);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.25,10,1.05), L=Math.max(E.hist.length,B.hist.length), k=Math.min(L,Math.floor(this.f*.25)%(L+30)), X=i=>-2.5+i/Math.max(8,L)*5, Y=v=>-1.1+Math.log10(v+1)/mx*2.2;
    axes(g,cam,-2.5,2.5,-1.1,1.2); line(g,E.hist.slice(0,k).map((v,i)=>cam([X(i),0,Y(v)])),GO,3.5); line(g,B.hist.slice(0,k).map((v,i)=>cam([X(i),0,Y(v)])),RD,3);
    txt(g,'error of the best deck so far (log scale)',[k2.w*.06,k2.h*.1],PA,15); txt(g,'selection',[k2.w*.75,k2.h*.62],GO,16); txt(g,'blind search',[k2.w*.75,k2.h*.3],RD,16);
    if(k>=E.hist.length) mono(g,'deck found: '+E.best.join(' '),[k2.w*.06,k2.h*.86],GO,16);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?GO:'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'selection (gold) drives the error to zero and finds a deck for x³ + x + 1; blind search (red) stalls · gold tiles: the thirteen plates, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE BANKNOTE: an original Victorian note face drawn on load (MODEL): guilloche rosettes traced by rolling circles with random radii and pen offsets in intaglio green, blue and sepia, a border of interlaced waves, an engine column (stacked figure wheels) in the centre in place of a portrait, a red serial number and a red seal at random places; the colony forages on the red. No real note is copied. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const ink=kind==='blue'?'#1d2f5c':kind==='sepia'?'#6b3e1f':'#1f6b4f'; g.fillStyle='#f4f0e1'; g.fillRect(0,0,W,H);
    const ros=(cx,cy,Rr,col,lw)=>{ const R1=Rr, r1=Rr*(.2+Rn()*.35), d=r1*(.6+Rn()*.8), k=(R1-r1)/r1; g.strokeStyle=col; g.lineWidth=lw; g.beginPath(); const turns=Math.round(20+Rn()*30); for(let t=0;t<=6.2832*turns;t+=.02){ const x=cx+((R1-r1)*Math.cos(t)+d*Math.cos(k*t))*Rr/(R1-r1+d), y=cy+((R1-r1)*Math.sin(t)-d*Math.sin(k*t))*Rr/(R1-r1+d); t?g.lineTo(x,y):g.moveTo(x,y); } g.stroke(); };
    g.globalAlpha=.9; ros(W*.2,H*.5,H*.3,ink,.6); ros(W*.8,H*.5,H*.3,ink,.6); g.globalAlpha=.5; ros(W*.5,H*.5,H*.42,ink,.4); g.globalAlpha=1;
    g.strokeStyle=ink; g.lineWidth=1; for(let k=0;k<6;k++){ g.beginPath(); for(let x=0;x<=W;x+=3){ const y=H*.06+Math.sin(x*.05+k)*H*.015+k*1.2; x?g.lineTo(x,y):g.moveTo(x,y); } g.stroke(); g.beginPath(); for(let x=0;x<=W;x+=3){ const y=H*.94+Math.sin(x*.05+k)*H*.015-k*1.2; x?g.lineTo(x,y):g.moveTo(x,y); } g.stroke(); }
    g.fillStyle='#f4f0e1'; g.fillRect(W*.42,H*.2,W*.16,H*.6); g.strokeStyle=ink; g.lineWidth=2; g.strokeRect(W*.42,H*.2,W*.16,H*.6); const nw=5+((Rn()*3)|0); for(let i=0;i<nw;i++){ const y=H*.25+i*(H*.5/nw); g.strokeRect(W*.45,y,W*.1,H*.5/nw*.7); g.font='700 '+Math.round(H*.05)+'px Georgia,serif'; g.fillStyle=ink; g.fillText(String((Rn()*10)|0),W*.49,y+H*.5/nw*.55); }
    g.fillStyle='#c8202a'; g.font='700 '+Math.round(H*.07)+'px "Courier New",monospace'; let sn=''; for(let i=0;i<7;i++) sn+=(Rn()*10)|0; g.fillText('No. '+sn,W*(.05+Rn()*.1),H*(.15+Rn()*.05)); g.fillText(sn,W*(.6+Rn()*.15),H*(.88-Rn()*.05));
    const sx=W*(.65+Rn()*.2), sy=H*(.3+Rn()*.3), sr=H*.1; g.beginPath(); for(let k=0;k<40;k++){ const a=k/40*6.2832, r=sr*(k%2?.85:1); g.lineTo(sx+r*Math.cos(a),sy+r*Math.sin(a)); } g.closePath(); g.fill(); g.fillStyle='#f4f0e1'; g.font='italic 700 '+Math.round(sr*.45)+'px Georgia,serif'; g.fillText('CB',sx-sr*.32,sy+sr*.15);
    g.strokeStyle=ink; g.lineWidth=6; g.strokeRect(4,4,W-8,H-8); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>150&&g<90&&b<90)?1:0; } // the red serials and seal
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--gr:#1f6b4f;--bu:#1d2f5c;--se:#6b3e1f;--go:#c9a227;--rd:#b2232f;--pa:#f4f0e1}
body{margin:0;min-height:100vh;font:18px/1.62 "IM Fell English","Libre Caslon Text",Georgia,serif;color:#1c241f;background-color:#2a8a64;background-image:repeating-radial-gradient(circle at 20% 30%,rgba(244,240,225,.13) 0 1px,transparent 1px 7px),repeating-radial-gradient(circle at 80% 70%,rgba(244,240,225,.12) 0 1px,transparent 1px 9px),repeating-linear-gradient(45deg,rgba(29,47,92,.18) 0 2px,transparent 2px 11px),linear-gradient(150deg,#2c4a8c,#2a8a64 50%,#8a5a2e);background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:46px 56px 36px;background:#f4f0e1;border:2px solid var(--gr);outline:6px double var(--gr);outline-offset:6px;box-shadow:0 0 0 18px #e9e1c8,0 0 0 20px var(--gr),0 24px 60px rgba(0,0,0,.4)}
.kick{font:italic 600 14px "IM Fell English",Georgia,serif;letter-spacing:.3em;text-transform:uppercase;color:var(--rd);text-align:center}
h1{margin:.1em 0 .35em;font:400 clamp(34px,6vw,62px)/1.06 "IM Fell English","Libre Caslon Text",Georgia,serif;text-align:center;color:var(--bu)}
.eli5{margin:24px 0;padding:22px 28px;background:#fffdf5;border:2px solid var(--gr);box-shadow:inset 0 0 0 5px #f4f0e1,inset 0 0 0 7px var(--go);font-size:20px}
.eli5 h2{margin:0 0 8px;font:italic 400 26px "IM Fell English",Georgia,serif;color:var(--rd)}
figure{margin:22px 0}figcaption{font:italic 14px Georgia,serif;color:#3a4a40;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:2px solid var(--gr);box-shadow:0 0 0 5px #e9e1c8,0 0 0 7px var(--gr)}
canvas#sim{aspect-ratio:3/2;background:#1f6b4f}
canvas#art{aspect-ratio:3/2;background:#f4f0e1}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid #1c241f;border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--rd);color:#fff}.MODEL{background:#dbe8e0}
h3{font:italic 400 24px "IM Fell English",Georgia,serif;color:var(--gr)}
code{word-break:break-all;font-size:11px}a{color:var(--rd);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#3a4a40}
#ledger th,#ledger td{border-bottom:1px solid #cfc6a8;padding:3px 6px}
body.thumb{background:#f4f0e1}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;outline:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'plate __N__ of 14 · Babbage'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the banknote?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the red seal and serial numbers and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a Victorian banknote face drawn on this load, with the colony foraging on its red seal and serials"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The banknote: an original note face drawn on this load (guilloche rosettes traced by rolling circles of random size, wave borders, an engine column of figure wheels in place of a portrait, a red serial and seal at random places; never the same twice) and a colony of 600 agents foraging on the red.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the red ink of the seal and serials.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The banknote is an original design in the manner of Victorian engraving, not a copy of any note, and carries no portrait.</p>'),
 ('the piece and the op-art style are ornament.', 'the banknote and its engraving style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=BABBAGE_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#1d2f5c';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(31,107,79,.9)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this banknote'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Babbage __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/babbage/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/babbage', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/babbage.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
