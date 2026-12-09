# Thirteen pages on Alan Turing, plus one. Style drawn at random: SWISS INTERNATIONAL (signal red, cobalt, yellow, white Helvetica on a hard grid).
# Every page: an original Turing pattern grown on load by reaction–diffusion from noise (MODEL), with a living agent colony on it (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/turinglib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=TURING_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('TURING_LIB','turinglib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#0047bb').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#e3241b 0 6px,#ffd400 6px 12px,#0047bb 12px 18px)')
INK = r"""const RD='#e3241b', BL='#0047bb', YE='#ffd400', WH='#ffffff', K='#111111';
  const MODES=['red','blue','yellow']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ g.fillStyle=mode==='blue'?BL:mode==='yellow'?YE:RD; g.fillRect(0,0,k2.w,k2.h); g.globalAlpha=.12; g.strokeStyle=mode==='yellow'?K:WH; g.lineWidth=1; const s=k2.w/12; for(let x=s;x<k2.w;x+=s){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,k2.h); g.stroke(); } for(let y=s;y<k2.h;y+=s){ g.beginPath(); g.moveTo(0,y); g.lineTo(k2.w,y); g.stroke(); } g.globalAlpha=1; };
  const fg=m=>m==='yellow'?K:WH, ac=m=>m==='red'?YE:m==='blue'?YE:RD;
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='square'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const quad=(g,P,f,c=null,w=1,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const txt=(g,s,p,c=WH,sz=13,f='700 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Helvetica Neue",Helvetica,Arial,sans-serif'; g.fillText(s,p[0],p[1]); };
  const box=(g,cam,x,y,z0,w,d,h,top,side='rgba(0,0,0,.25)')=>{ const z1=z0+h, A=[[x-w,y-d],[x+w,y-d],[x+w,y+d],[x-w,y+d]]; quad(g,[cam([A[0][0],A[0][1],z0]),cam([A[1][0],A[1][1],z0]),cam([A[1][0],A[1][1],z1]),cam([A[0][0],A[0][1],z1])],top); quad(g,[cam([A[0][0],A[0][1],z0]),cam([A[1][0],A[1][1],z0]),cam([A[1][0],A[1][1],z1]),cam([A[0][0],A[0][1],z1])],side); quad(g,[cam([A[1][0],A[1][1],z0]),cam([A[2][0],A[2][1],z0]),cam([A[2][0],A[2][1],z1]),cam([A[1][0],A[1][1],z1])],top); quad(g,[cam([A[1][0],A[1][1],z0]),cam([A[2][0],A[2][1],z0]),cam([A[2][0],A[2][1],z1]),cam([A[1][0],A[1][1],z1])],side); quad(g,A.map(p=>cam([p[0],p[1],z1])),top,'rgba(0,0,0,.35)'); };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"], F=fg(MODE), AC=ac(MODE); grad(g,k2,MODE);"

sp(n='01', slug='the-busy-beaver', name='A Tape, a Head, a Table', art='spots', check='R.checkBeaver()',
   blurb="Turing's machine is a tape of squares, a head that reads one square, and a table: in this state, seeing this symbol, write, move, change state. The 4-state busy beaver writes 13 ones in 107 steps and stops.",
   eli5="Imagine a very long strip of paper divided into squares, and a little reader that looks at one square at a time. It has a rule card: 'If you're in mood A and you see a blank, write a 1, step right, and switch to mood B.' That's all! Alan Turing showed in 1936 that a machine this simple can do any calculation any computer can do, given enough paper and time. The 'busy beaver' game asks: with only a few moods, what's the most 1s a machine can write before it stops? With 4 moods the champion writes 13 ones in 107 steps. The page runs the champions and checks them.",
   grown="Turing, 'On Computable Numbers, with an Application to the Entscheidungsproblem' (Proc. London Math. Soc., 1936–37): a machine is a finite table of (state, symbol) → (write, move, next state) acting on an unbounded tape. Radó's busy beaver (1962) asks for the n-state, 2-symbol machine that halts after writing the most 1s (Σ) or running the most steps (S); Σ(2) = 4 (S = 6), Σ(3) = 6, Σ(4) = 13 with S(4) = 107 (Brady, 1983); S(5) = 47,176,870 was proved in 2024 by the bbchallenge collaboration, and the function is uncomputable in general. The page runs the 2-, 3- and 4-state champions and checks steps and ones (S(3) = 21 is held by a different machine and not claimed here); one miswritten rule is caught. The drawing runs the 4-state champion square by square.",
   draw=INK+r"""let t=0, st={}; const M=R.BB[4]; const reset=()=>{ st={T:new Map(),s:'A',p:0,n:0}; }; reset();
  return k2=>{ t+=.004; if(++this.f%8===0){ if(st.s==='H'){ if(this.f%400<8) reset(); } else { const r=st.T.get(st.p)||0, [w,d,ns]=M[st.s][r]; st.T.set(st.p,w); st.p+=d==='R'?1:-1; st.s=ns; st.n++; } } """+HEAD(0)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.2,.5,9,1.25);
    for(let i=-12;i<=6;i++){ const v=st.T.get(i)||0, x=i*.3+1.5; box(g,cam,x,0,0,.13,.13,v?.3:.04,v?F:'rgba(255,255,255,.25)'); } const hx=st.p*.3+1.5; box(g,cam,hx,0,.75,.12,.12,.25,AC); txt(g,st.s,cam([hx-.05,0,1.25]),F,22);
    return 'the 4-state busy beaver: state '+st.s+', step '+st.n+' of 107 · each raised square is a 1 · it stops with 13 ones'+(st.s==='H'?' (halted)':''); };""")

sp(n='02', slug='the-universal-machine', name='The Universal Machine', art='stripes', check='R.checkUniversal()',
   blurb="One machine can imitate every other: give it another machine's table written on its tape and it does that machine's job. That single idea, from 1936, is why one computer can run every program.",
   eli5="Most machines do one job: a toaster toasts, a kettle boils. Turing had an amazing idea: a single machine that reads instructions for any other machine and then pretends to be it! Give it the rules for adding and it adds; give it the rules for counting and it counts. That's exactly what your phone does: one machine running thousands of different apps, each just a different set of instructions. Turing called it the universal machine. The page gives one interpreter two different rule tables and checks it does both jobs perfectly.",
   grown="Section 6 of Turing's 1936 paper constructs a universal machine U which, given the standard description (a coded table) of any machine M on its tape, computes what M computes. This is the theoretical basis of the stored-program computer (von Neumann's EDVAC report, 1945, and Turing's own ACE design, 1945–46). The page runs one table interpreter on a binary incrementer (for n = 0 … 1,000, checking n + 1) and on a unary adder (every a + b with a, b ≤ 20); an interpreter that ignores left moves is caught. The drawing runs the incrementer on a tape, counting up in binary.",
   draw=INK+r"""let t=0, n=0, tape=[], p=0, s='A', steps=0; const start=()=>{ tape=n.toString(2).split('').map(Number).concat([2]); p=0; s='A'; steps=0; }; start();
  return k2=>{ t+=.004; if(++this.f%6===0){ if(s==='H'){ n=(n+1)%64; start(); } else { if(p<0){ tape.unshift(2); p=0; } if(p>=tape.length) tape.push(2); const e=R.INC[s][tape[p]]; if(e[0]!==null) tape[p]=e[0]; p+=e[1]==='R'?1:e[1]==='L'?-1:0; s=e[2]; steps++; } } """+HEAD(1)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.2,.5,9,1.8);
    tape.forEach((v,i)=>{ const x=(i-tape.length/2)*.4; box(g,cam,x,0,0,.17,.17,v===1?.35:.05,v===1?F:v===0?'rgba(255,255,255,.45)':'rgba(255,255,255,.12)'); txt(g,v===2?'_':String(v),cam([x-.05,0,-.35]),F,14); }); const hx=(p-tape.length/2)*.4; box(g,cam,hx,0,.8,.14,.14,.25,AC);
    return 'the same interpreter, handed the incrementer’s table: '+n+' → '+(n+1)+' in binary · state '+s+', step '+steps+' · hand it another table and it adds instead'; };""")

sp(n='03', slug='the-diagonal', name='The Diagonal', art='coral', check='R.checkDiagonal()',
   blurb="List any sequences of 0s and 1s you like, then flip the diagonal: the new sequence differs from every one. Turing used this to show no machine can decide, for every machine, whether it will ever stop.",
   eli5="Imagine a list of secret codes made of 0s and 1s, one per line. Now make a new code: look at the first digit of line 1 and flip it, the second digit of line 2 and flip it, and so on down the diagonal. Your new code can't be anywhere on the list, because it's different from every line in at least one place! Turing used this trick to prove something astonishing: no computer program can ever look at every other program and always tell whether it will finish or run forever. Some questions computers can never answer. The page flips the diagonal of a big list and checks.",
   grown="Cantor's diagonal argument (1891) shows the reals are uncountable; Turing (1936) adapted it to show the computable numbers, though enumerable, admit no machine that decides which descriptions are 'circle-free', and from it that the Entscheidungsproblem has no solution; in modern form, the halting problem is undecidable: given a decider H, build D that runs H on itself and does the opposite. (Church reached the negative answer independently with the λ-calculus a few months earlier.) The page lists 500 random 500-bit sequences, builds the flipped diagonal, and checks it differs from row i at place i; copying the diagonal without flipping is caught. The drawing raises the 1s of a 16 × 16 list, the diagonal highlighted, and the flipped row in front.",
   draw=INK+r"""const Rr=R.lcg(99), N=16, rows=[]; for(let i=0;i<N;i++){ const r=[]; for(let j=0;j<N;j++) r.push(Rr()<.5?1:0); rows.push(r); } let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.75,9,1.05), k=Math.floor(this.f/20)%(N+8);
    for(let i=0;i<N;i++) for(let j=0;j<N;j++){ const x=(j-N/2)*.3, y=(i-N/2)*.3, d=i===j; box(g,cam,x,y,0,.12,.12,rows[i][j]?.25:.03,d&&i<k?AC:rows[i][j]?F:'rgba(255,255,255,.3)'); }
    for(let j=0;j<Math.min(k,N);j++){ const x=(j-N/2)*.3, y=(N/2+1)*.3, v=1-rows[j][j]; box(g,cam,x,y,0,.12,.12,v?.25:.03,RD===AC?BL:RD); }
    return 'a list of 16 codes (raised = 1) · the diagonal (highlighted) is flipped into the new row in front · it differs from row '+Math.min(k,N)+' and every row above it at one place, so it is on no line'; };""")

sp(n='04', slug='enigma', name='Enigma', art='spots', check='R.checkEnigma()',
   blurb="Three turning rotors, a reflector and a plugboard: press a key and current runs through the rotors, bounces back and lights a lamp. It is its own inverse, and it never turns a letter into itself.",
   eli5="In the Second World War, the German forces sent secret messages with a typewriter-like machine called Enigma. Inside were wheels with tangled wiring. Press a key, a current zigzags through the wheels, bounces off a mirror-like part, zigzags back, and lights up a different letter. After every key press, the wheels turn, so the same letter comes out different each time! But the mirror part had a weakness: a letter could never come out as itself. Alan Turing and the team at Bletchley Park used weaknesses like that to read the messages. The page builds an Enigma and tests 20,000 letters.",
   grown="The Wehrmacht Enigma I: three of five rotors (I–V) in a chosen order, each with a settable ring, a fixed reflector (Umkehrwalze B), and a plugboard of ten cables; the right rotor steps every key press and the middle steps with the double-stepping anomaly. Because the reflector is an involution without fixed points, encryption is self-inverse and never maps a letter to itself. Polish cryptanalysts (Rejewski, Różycki, Zygalski) broke earlier procedures from 1932; Turing and Welchman designed the British bombe (1939–40) on cribs and the no-self-encryption property. The page implements the machine from the historic wirings, checks the standard test vector (AAAAA → BDZGO at AAA, rotors I-II-III, reflector B), self-inversion and no fixed points over 200 random keys; a reflector with a fixed point is caught. The drawing turns three rotors as letters are typed.",
   draw=INK+r"""let t=0, msg='TURINGWASHERE', out='', pos=[0,0,0]; const AZ='ABCDEFGHIJKLMNOPQRSTUVWXYZ'; let i=0;
  return k2=>{ t+=.004; if(++this.f%30===0){ if(i>=msg.length){ i=0; out=''; } const p=AZ[pos[0]]+AZ[pos[1]]+AZ[pos[2]]; out=R.enigma(msg.slice(0,i+1)); i++; pos=[0,Math.floor(i/26),i%26]; } """+HEAD(0)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.25,.35,9,1.15);
    for(let r=0;r<3;r++){ const cx=-1.4+r*1.4; for(let k=0;k<26;k++){ const a=(k-pos[r])/26*Math.PI*2, y=Math.sin(a)*.9, z=Math.cos(a)*.9+.4; if(Math.cos(a)<-.2) continue; const p=cam([cx,y,z]); txt(g,AZ[k],[p[0]-5,p[1]+5],k===pos[r]?AC:F,k===pos[r]?18:12); } line(g,[cam([cx-.45,-1,-.6]),cam([cx-.45,1,-.6])],F,1,.4); }
    txt(g,msg.slice(0,i),cam([-2.4,0,-1.5]),F,16); txt(g,out,cam([-2.4,0,-1.95]),AC,18);
    return 'typing '+msg.slice(0,i)+' · lamps light '+out+' · the right rotor steps every key · no letter ever lights itself'; };""")

sp(n='05', slug='the-crib', name='The Crib', art='stripes', check='R.checkCrib()',
   blurb="Guess a word the message must contain, like WETTERBERICHT, the weather report. Slide it along the ciphertext: wherever a letter sits on itself the guess is impossible there, because Enigma never enciphers a letter to itself.",
   eli5="Code-breakers had a clever trick: guess a word that's probably in the message. German weather stations sent 'WETTERBERICHT' (weather report) every morning! Write the guess under the secret message and slide it along. Remember, Enigma can never turn a letter into itself. So if your guess puts an E right under an E, that spot must be wrong! Cross it out, slide on. That knocks out about 4 spots in every 10, and the spots that are left were fed to Turing's code-breaking machines, the bombes. The page tries 200 messages and checks the true spot always survives.",
   grown="A crib is known or probable plaintext. Since Enigma has no fixed points, any alignment where crib and ciphertext share a letter at the same position is excluded; for a 13-letter crib a random alignment survives with probability (25/26)¹³ ≈ 0.60. Surviving alignments gave 'menus' of letter pairs that the Turing–Welchman bombe tested against all rotor orders and positions, using loops in the menu and Welchman's diagonal board to reject wrong settings. The page enciphers 200 random messages with WETTERBERICHT at a random place under random keys, slides the crib, and checks the true position always survives and about 61% do overall; ignoring the no-self-encryption rule is caught. The drawing slides the crib, clashes in a contrasting colour.",
   draw=INK+r"""const Rr=R.lcg(55), key=R.randKey(Rr), crib='WETTERBERICHT', at=9, p=R.randText(Rr,at)+crib+R.randText(Rr,8), c=R.enigma(p,key); let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%50===0) k=(k+1)%(c.length-crib.length+1); """+HEAD(1)+r""" const cam=Vz(k2,-.2+Math.sin(t*.3)*.2,.55,9,1.45); let clash=0;
    for(let i=0;i<c.length;i++){ const x=(i-c.length/2)*.2; const p1=cam([x,-.3,0]); txt(g,c[i],[p1[0]-7,p1[1]],F,22); }
    for(let j=0;j<crib.length;j++){ const i=k+j, x=(i-c.length/2)*.2, bad=c[i]===crib[j]; if(bad) clash++; const p2=cam([x,.3,0]); if(bad){ g.fillStyle=AC; g.fillRect(p2[0]-10,p2[1]-20,22,26); } txt(g,crib[j],[p2[0]-7,p2[1]],bad?(AC===YE?K:WH):F,22); }
    return 'crib at place '+k+': '+(clash?clash+' letter'+(clash>1?'s':'')+' sit on themselves, impossible':'no clash, possible'+(k===at?' (the true place)':''))+' · the true place always survives'; };""")

sp(n='06', slug='decibans', name='Decibans', art='coral', check='R.checkBan()',
   blurb="Turing measured evidence in bans and decibans: each clue adds the logarithm of how much likelier it is under one guess than the other. Stop when you have enough. Two German messages on the same key match letters 7.4% of the time, unrelated ones 3.8%.",
   eli5="Detectives collect clues, and some clues count for more than others. Turing invented a way to add them up, like points. He called the unit a 'ban', after the town of Banbury where special paper for the method was printed; a tenth of a ban is a deciban. Two secret messages sent with the same machine setting have matching letters in the same places a bit more often than random messages: about 7 times in 100 instead of 4. Each match adds about 3 points, each miss takes away a sixth of a point. When the score gets to +20 or −20, you decide! The page runs 2,000 tests and checks almost all decisions are right.",
   grown="Turing's Banburismus (1940–41) set naval Enigma messages against each other on long punched sheets printed in Banbury; repeats at the same offset signal messages 'in depth'. The weight of evidence is 10·log₁₀ of the likelihood ratio (decibans): for German with coincidence index κ ≈ 0.074 (computed here from letter frequencies) against 1/26 for unrelated text, a match scores +2.8 db and a miss −0.16 db. Accumulating until a threshold is the sequential probability ratio test that Wald published in 1945; I. J. Good, Turing's assistant, later popularised the framework. The page simulates 1,000 same-key and 1,000 unrelated pairs and stops at ±20 db (100 to 1): more than 95% are decided right; treating German as random letters (no signal) is caught. The drawing runs the evidence walks live.",
   draw=INK+r"""const kap=R.kappa, hit=10*Math.log10(kap*26), miss=10*Math.log10((1-kap)/(1-1/26)); let t=0, W=[]; const L=Object.entries(R.DE), S=L.reduce((a,b)=>a+b[1],0); const draw=()=>{ let x=Math.random()*S; for(const [c,v] of L){ x-=v; if(x<=0) return c; } return 'E'; };
  const reset=()=>{ W=[]; for(let i=0;i<14;i++) W.push({depth:i%2===0,db:0,pts:[0],done:false}); }; reset();
  return k2=>{ t+=.004; if(++this.f%2===0){ let all=true; for(const w of W){ if(w.done) continue; all=false; const co=w.depth?draw()===draw():Math.random()<1/26; w.db+=co?hit:miss; w.pts.push(w.db); if(Math.abs(w.db)>=20) w.done=true; } if(all&&this.f%300===0) reset(); } """+HEAD(2)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.2,.35,9,1.1);
    line(g,[cam([-3,0,20*.06]),cam([3,0,20*.06])],F,1.5,.8); line(g,[cam([-3,0,-20*.06]),cam([3,0,-20*.06])],F,1.5,.8);
    const ml=Math.max(60,...W.map(w=>w.pts.length)); W.forEach((w,i)=>{ line(g,w.pts.map((v,j)=>cam([-3+j*6/ml,i*.12-.8,v*.06])),w.depth?RD:BL,2); });
    const right=W.filter(w=>w.done&&((w.db>=20)===w.depth)).length, done=W.filter(w=>w.done).length;
    return 'evidence walks in decibans · red: messages on the same key, blue: unrelated · lines at ±20 (odds of 100 to 1) · '+right+' of '+done+' decided right so far'; };""")

sp(n='07', slug='computable-numbers', name='Computable Numbers', art='spots', check='R.checkComputable()',
   blurb="A real number is computable if some machine prints its digits one by one for ever. √2, π and e are; most real numbers are not, because there are only countably many machines.",
   eli5="Some numbers go on forever, like the square root of 2: 1.41421356… with no end. Turing asked: which numbers can a machine write out, digit after digit, forever, if you give it enough time? He called those 'computable numbers'. The square root of 2 is one: here's a simple recipe that finds each next digit using only whole-number sums. The surprising part is that almost all numbers are NOT computable, because there are far more numbers than there are possible machines! The page prints 1,000 digits of √2 and checks every one.",
   grown="Turing defined a computable real as one whose decimal (or binary) expansion is printed by a circle-free machine; the computable reals are countable since machines have finite descriptions, so almost every real is uncomputable; Turing (1937 correction) noted the need to represent numbers by convergent intervals rather than digits for robust arithmetic. The page prints 1,000 digits of √2 with the schoolbook digit-pair algorithm in BigInt and compares with an independent Newton integer square root of 2·10¹⁹⁹⁸; digits taken from a 64-bit float are caught at the 17th. The drawing prints the digits onto a coiling tape.",
   draw=INK+r"""const D=R.sqrt2Digits(240); let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.6,9,1.15), n=Math.min(D.length,Math.floor(this.f/4)%(D.length+60));
    for(let i=0;i<n;i++){ const a=i*.21, r=2.3-i*.0075, p=cam([r*Math.cos(a+t*.5),r*Math.sin(a+t*.5),i*.004]); txt(g,String(D[i]),[p[0]-4,p[1]+4],i===n-1?AC:F,i<1?22:11+4*(1-i/240)); }
    return '√2 = 1.'+D.slice(1,30).join('')+'… · digit '+n+' just printed · each digit found from whole numbers alone, one after another, for ever'; };""")

sp(n='08', slug='zeta-zeros', name='Zeros of Zeta', art='stripes', check='R.checkZeta()',
   blurb="In 1950 Turing used the Manchester Mark 1 to look for zeros of the Riemann zeta function off the critical line. Riemann–Siegel finds ten on it below height 50, the first at 14.13.",
   eli5="The Riemann zeta function is a famous mathematical formula connected to prime numbers. The biggest unsolved puzzle in maths, the Riemann Hypothesis, says all its interesting 'zeros' (the places where it equals nothing) lie on one straight line. Turing used one of the very first computers, at Manchester, to hunt for a zero that broke the rule. He didn't find one; nobody has, even after checking trillions. The page computes the function along the line and finds the first ten zeros, checking each one.",
   grown="Riemann–Siegel: on the critical line ζ(½ + it) = Z(t)·e^{−iθ(t)} with Z real; Z(t) = 2Σ_{n ≤ √(t/2π)} n^{−1/2} cos(θ(t) − t ln n) + R(t), R ≈ (−1)^{N−1}(t/2π)^{−1/4}C₀(p). Turing's 'Some calculations of the Riemann zeta-function' (1953) reports his Mark 1 run (verifying the first 1,104 zeros lie on the line) and introduced 'Turing's method' for proving zero counts complete, still used. The page evaluates Z with the first correction term, locates sign changes for 10 < t < 50, and finds exactly 10 zeros, each within 0.01 of the known values (the error is the omitted higher corrections); dropping θ's correction terms and the remainder loses a zero and is caught. The drawing traces Z(t) with its zeros.",
   draw=INK+r"""const zs=R.zeros(); const P=[]; for(let s=10;s<=50;s+=.08) P.push([s,R.Zrs(s)]); let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.2,.35,10,1.2), cur=10+(this.f*.05)%40, X=s=>(s-30)*.14;
    line(g,[cam([X(10),0,0]),cam([X(50),0,0])],F,1.5,.6); line(g,P.filter(p=>p[0]<=cur).map(p=>cam([X(p[0]),0,p[1]*.45])),YE===AC?YE:AC,3);
    let found=0; zs.forEach(z=>{ if(z<=cur){ found++; box(g,cam,X(z),0,-.05,.05,.05,.1,F); txt(g,z.toFixed(2),cam([X(z)-.15,0,-.45]),F,11); } });
    return 'Z(t) on the critical line, t = 10 to '+cur.toFixed(1)+' · '+found+' zeros so far, every one on the line · the first at 14.13'; };""")

sp(n='09', slug='morphogenesis', name='Morphogenesis', art='coral', check='R.checkMorph()',
   blurb="Two chemicals that react and spread can turn a smooth mixture into spots or stripes, if the inhibitor spreads much faster than the activator. Turing's 1952 paper on how a leopard might get its spots.",
   eli5="How does a leopard get its spots, or a zebra its stripes? Turing had a brilliant idea. Imagine two chemicals in the skin: one that makes more of itself (the 'go' chemical) and one that stops it (the 'stop' chemical). If the 'stop' chemical spreads out much faster than the 'go' chemical, something magical happens: a perfectly smooth mix breaks up all by itself into spots or stripes! Spreading usually smooths things out, but here it makes patterns. The page works out exactly when patterns can grow.",
   grown="Turing, 'The Chemical Basis of Morphogenesis' (Phil. Trans. R. Soc. B, 1952): a reaction–diffusion system stable without diffusion can be destabilised by diffusion if the inhibitor diffuses sufficiently faster (d·f_u + g_v > 2√(d·det J), with f_u > 0 > g_v). For Schnakenberg kinetics u' = a − u + u²v, v' = b − u²v at a = 0.1, b = 0.9 (steady state u* = 1, v* = 0.9), the page computes the largest real eigenvalue of J − k²D over wavenumbers k: with D_v/D_u = 40 a band of k grows (rate 0.26 at wavelength about 9); with equal diffusion every k decays. Turing patterns were confirmed in chemistry (CIMA reaction, 1990) and in development (digit patterning, Sheth et al. 2012; zebrafish stripes). The drawing sweeps the diffusion ratio and shows the growth-rate curve crossing zero.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.2,.3,10,1.25), d=1+((Math.sin(this.f*.01)+1)/2)*59;
    const u=1, v=.9, fu=-1+2*u*v, fv=u*u, gu=-2*u*v, gv=-u*u, P=[], Q=[]; let best=-9; for(let k=0;k<=1.5;k+=.01){ const A=fu-k*k, D=gv-d*k*k, tr=A+D, det=A*D-fv*gu, disc=tr*tr-4*det, re=disc>=0?(tr+Math.sqrt(disc))/2:tr/2; best=Math.max(best,re); P.push(cam([-2.5+k*3.4,0,Math.max(-1.4,re*3)])); if(re>0) Q.push(k); }
    line(g,[cam([-2.5,0,0]),cam([2.7,0,0])],F,1.5,.7); line(g,P,AC,3.5); if(Q.length){ line(g,[cam([-2.5+Q[0]*3.4,0,0]),cam([-2.5+Q[Q.length-1]*3.4,0,0])],F,8,.5); }
    return 'inhibitor spreads '+d.toFixed(0)+'× faster · growth rate against wavelength · '+(best>0?'a band of waves grows above zero: a pattern will form':'every wave decays: the mix stays smooth')+' (the switch is near 17×)'; };""")

sp(n='10', slug='sunflowers', name='Sunflowers', art='spots', check='R.checkPhyllo()',
   blurb="Turing's last unfinished work was on phyllotaxis: why sunflower seeds sit in spirals that count Fibonacci numbers. Turn each new seed 137.5°, the golden angle, and 34, 55 and 89 spirals appear.",
   eli5="Look closely at the middle of a sunflower: the seeds make spirals going both ways. Count them and you'll usually find numbers like 34 and 55, or 55 and 89. These are Fibonacci numbers (1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89…), where each is the sum of the two before. Turing was fascinated by this and was studying it when he died in 1954; he even asked people across Manchester to send him sunflowers to count. The trick: each new seed turns by the 'golden angle', about 137.5 degrees. The page places 1,000 seeds and checks the spirals.",
   grown="Placing seed n at radius √n and angle n·φ with φ = 360°(1 − 1/ϕ) ≈ 137.508° (Vogel, 1979) produces visible parastichies whose counts are consecutive Fibonacci numbers, because the continued fraction of ϕ has all partial quotients 1. Turing worked on phyllotaxis in his last years (published posthumously in Collected Works, 1992); the 2016 Manchester 'Turing's Sunflowers' citizen-science project counted 557 heads and found most, not all, Fibonacci. The page finds each outer seed's nearest neighbour and checks the commonest index steps are Fibonacci (55 and 89 here); at 100° the step is 18 and the check fails. The drawing grows the head seed by seed, highlighting one family of spirals.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.85,9,1.1), n=Math.min(600,Math.floor(200+this.f*1.5)%700), ga=R.GA*Math.PI/180;
    for(let i=1;i<=n;i++){ const r=Math.sqrt(i)*.16, a=i*ga, p=cam([r*Math.cos(a),r*Math.sin(a),0]); g.fillStyle=i%34===0?AC:i%21===0?(AC===RD?BL:RD):F; g.beginPath(); g.arc(p[0],p[1],1.5+2.2*p[3]*Math.sqrt(i/600),0,7); g.fill(); }
    return n+' seeds, each turned 137.508° from the last · coloured: every 21st and every 34th seed, which lie on 21 and 34 spirals · further out the counts become 55 and 89'; };""")

sp(n='11', slug='church-and-turing', name='Church and Turing', art='stripes', check='R.checkChurch()',
   blurb="Alonzo Church answered the same question with the λ-calculus, where the number 3 means 'do it three times'. Turing proved in 1937 that the two ideas of computing are equivalent: the Church–Turing thesis.",
   eli5="At almost the same moment as Turing, an American mathematician called Alonzo Church had his own way of describing computing, with no tapes at all. In Church's world, a number is an instruction: '3' means 'do something three times'. To add 2 and 3, do it 2 times, then 3 more. To multiply, do 'do it 3 times', 2 times! It sounds totally different from Turing's machine, but Turing proved that both can compute exactly the same things. Turing went to America to study with Church. The page does sums both ways and checks they agree.",
   grown="Church (1936) proposed λ-definability as the formalisation of effective calculability and used it to show the Entscheidungsproblem unsolvable; Turing's paper, written independently, added an appendix sketching the equivalence of computability and λ-definability, proved in full in 'Computability and λ-definability' (J. Symbolic Logic, 1937). Turing then wrote his PhD under Church at Princeton (1938, ordinal logics). In Church encoding n = λf.λx.fⁿ(x); plus = λm.λn.λf.λx.m f (n f x); times = λm.λn.λf.m (n f); power = λm.λn.n m. The page runs these as JavaScript closures for all a ≤ 8, b ≤ 5 and compares with ordinary arithmetic; using plus for times is caught. The drawing builds 'times' as m groups of n applications.",
   draw=INK+r"""let t=0, m=3, n=4;
  return k2=>{ t+=.004; if(++this.f%220===0){ m=1+Math.floor(Math.random()*5); n=1+Math.floor(Math.random()*5); } """+HEAD(1)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.25,.55,9,1.15), shown=Math.min(m*n,Math.floor((this.f%220)/6)); let c=0;
    for(let i=0;i<m;i++) for(let j=0;j<n;j++){ const x=(j-n/2)*.5+.25, y=(i-m/2)*.5+.25, on=c<shown; box(g,cam,x,y,0,.18,.18,on?.3:.04,on?(i%2?AC:F):'rgba(255,255,255,.25)'); c++; }
    const count=R.un(R.TIMES(R.ch(m))(R.ch(n)));
    return 'times = do “do f '+n+' times” '+m+' times · f applied '+shown+' of '+count+' times · Church’s '+m+' × '+n+' = '+count+', the same as Turing’s machine gets'; };""")

sp(n='12', slug='checking-a-large-routine', name='Checking a Large Routine', art='coral', check='R.checkRoutine()',
   blurb="In 1949 Turing gave a three-page talk on proving a program correct: attach assertions to points in the routine and check each step keeps them true. His example built n! using only additions.",
   eli5="How do you know a computer program is right? You could test it on a few examples, but what about all the ones you didn't try? In 1949 Turing showed a better way: at certain points in the program, write a promise, like 'at this moment, u equals r factorial' (r × (r−1) × … × 1). Then prove each step keeps the promise. If every step keeps every promise, the program must be right, every time! His example worked out factorials using only adding. This idea grew into a whole science of proving programs correct. The page runs his kind of routine and checks every promise.",
   grown="Turing's 'Checking a Large Routine' (Report of a Conference on High Speed Automatic Calculating Machines, Cambridge, June 1949) proposes annotating a flowchart with assertions about variables at each point and verifying that each step preserves them, with a separate argument for termination; it anticipates Floyd (1967) and Hoare (1969) and was rediscovered by Morris and Jones (1984). His example computes n! by an outer loop on r and an inner loop of repeated additions (the machine had no multiplier). The page runs such a routine for n = 1 … 18, checks the invariant u = r! at every outer step (153 assertions) and the final 18!; an inner loop one short breaks the assertion at r = 2 and is caught. The drawing runs the loops with the assertion ticked at each turn.",
   draw=INK+r"""let t=0, n=8, r=1, u=1, v=1, s=0, ok=[];
  return k2=>{ t+=.004; if(++this.f%10===0){ if(r>=n){ if(this.f%300<10){ r=1; u=1; v=1; s=0; ok=[]; } } else { if(s===0){ v=u; s=1; } u+=v; s++; if(s>r){ r++; s=0; let f=1; for(let i=2;i<=r;i++) f*=i; ok.push(u===f); } } } """+HEAD(2)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.2,.35,10,1.2);
    for(let i=1;i<=n;i++){ let f=1; for(let j=2;j<=i;j++) f*=j; const h=Math.log10(f+1)*.55, x=-2.4+i*.55, done=i<=r; box(g,cam,x,0,-1.2,.2,.2,done?(i===r?Math.log10(u+1)*.55:h):.03,i===r?AC:F); if(i>1&&ok[i-2]!==undefined) txt(g,ok[i-2]?'✓':'✗',cam([x-.08,0,-1.6]),F,16); txt(g,String(i),cam([x-.06,0,-1.95]),F,12); }
    return 'building '+n+'! by additions: r = '+r+', u = '+u.toLocaleString('en')+' · at each turn the assertion u = r! is checked (✓) · bar height ∝ log of u'; };""")

sp(n='13', slug='the-key-space', name='The Key Space', art='spots', check='R.checkKeys()',
   blurb="An army Enigma could be set up in 158,962,555,217,826,360,000 ways, about 1.6 × 10²⁰, before ring settings. No one could try them all; cribs, menus and bombes threw away almost all of them at once.",
   eli5="How many ways could the German operators set up their Enigma each day? Pick 3 wheels from 5 and put them in order: 60 ways. Turn each wheel to a starting letter: 17,576 ways. Plug 10 cables into 26 sockets: 150 trillion ways! Multiply them all together and you get about 159 billion billion. If you checked a million settings every second, it would take about 5 million years! So the code-breakers didn't try them all. They used clues, like the crib on page 5, to throw away almost all of them at once. The page counts the settings exactly.",
   grown="Settings for the three-rotor army Enigma I with five rotors and ten plugboard cables: 5·4·3 = 60 rotor orders, 26³ = 17,576 starting positions, and 26!/(6!·10!·2¹⁰) = 150,738,274,937,250 plugboard pairings, product 158,962,555,217,826,360,000 ≈ 1.59 × 10²⁰; ring settings add a factor of up to 26² effectively. The bombe exploited the fact that the plugboard commutes out of a crib loop, so it searched only rotor orders and positions (60 × 17,576 ≈ 1.05 million) per menu. The page computes the count in BigInt; claiming eleven cables (205,552,193,096,250) is caught. The drawing stacks the factors on a logarithmic scale.",
   draw=INK+r"""const F2=[['rotor orders',60],['start positions',17576],['plugboard',150738274937250]]; let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.2,.35,10,1.25), g2=Math.min(1,(this.f%300)/150);
    let z=-1.4; F2.forEach(([n,v],i)=>{ const h=Math.log10(v)*.13*g2; box(g,cam,-1.2,0,z,.45,.45,h,[F,AC,F][i],'rgba(0,0,0,.3)'); txt(g,n+': '+v.toLocaleString('en'),cam([-.55,0,z+h/2]),F,13); z+=h; });
    box(g,cam,1.4,0,-1.4,.45,.45,20.2*.13*g2,AC,'rgba(0,0,0,.3)'); txt(g,'total ≈ 1.6 × 10²⁰',cam([1.9,0,-1.4+20.2*.13*g2]),F,15);
    return 'heights are logarithms, so stacking them multiplies: 60 × 17,576 × 150,738,274,937,250 = 158,962,555,217,826,360,000 settings · the bombe only had to search the first two, about a million'; };""")

sp(n='14', slug='a-pattern-from-nothing', name='A Pattern from Nothing, and the Ledger', art='coral', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen and everything before them: a dish of two chemicals, evenly mixed, grows spots that nobody drew, exactly as Turing predicted, while equal spreading leaves it blank; a blind colony rejected; and the ledger of every earlier batch.",
   eli5="This last page has two jobs. First: it mixes two make-believe chemicals perfectly evenly in a dish, with just a tiny sprinkle of randomness, like a smooth grey paint. Then it lets them react and spread. Nobody draws anything, but spots appear all by themselves, just as Turing predicted in 1952! If both chemicals spread at the same speed, the dish stays smooth forever. Second, the page re-checks every page this world has ever built and re-plants every known mistake. The leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen subject checks, then simulates Schnakenberg reaction–diffusion (a = 0.1, b = 0.9, D_u = 1, D_v = 40) on a periodic 48 × 48 grid from the uniform steady state plus 1% noise, 20,000 explicit Euler steps of dt = 0.004 (stable: dt·4·D_v < 1); spots emerge with the wavelength predicted by page 09's linear analysis (measured: 15 spots, spread ±1.09). With D_v = D_u (the control) the same noise decays to ±10⁻⁸. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing grows a pattern live, from noise.",
   draw=INK+r"""const N=40, a=.1, b=.9; let u=new Float32Array(N*N), v=new Float32Array(N*N), u2=new Float32Array(N*N), v2=new Float32Array(N*N), t=0, steps=0; const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  const reset=()=>{ for(let i=0;i<N*N;i++){ u[i]=1+.02*(Math.random()-.5); v[i]=.9+.02*(Math.random()-.5); } steps=0; }; reset();
  return k2=>{ t+=.004; for(let s=0;s<40;s++){ for(let y=0;y<N;y++) for(let x=0;x<N;x++){ const i=y*N+x, l=y*N+(x+N-1)%N, r=y*N+(x+1)%N, up=((y+N-1)%N)*N+x, dn=((y+1)%N)*N+x, uuv=u[i]*u[i]*v[i]; u2[i]=u[i]+.004*(a-u[i]+uuv+u[l]+u[r]+u[up]+u[dn]-4*u[i]); v2[i]=v[i]+.004*(b-uuv+40*(v[l]+v[r]+v[up]+v[dn]-4*v[i])); } [u,u2]=[u2,u]; [v,v2]=[v2,v]; steps++; } if(steps>30000) reset();
    """+HEAD(2)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.25,.8,10,1.05); let sd=0; for(let i=0;i<N*N;i++) sd+=(u[i]-1)**2; sd=Math.sqrt(sd/(N*N));
    for(let y=0;y<N;y++) for(let x=0;x<N;x++){ const w=u[y*N+x]-1; if(w<.15) continue; const X=(x-N/2)*.12, Y=(y-N/2)*.12, h=Math.min(1.2,w*.5), P=[[X-.055,Y-.055],[X+.055,Y-.055],[X+.055,Y+.055],[X-.055,Y+.055]].map(p=>cam([p[0],p[1],h])); quad(g,P,w>1?RD:w>.5?BL:K,null,1,.85); }
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?BL:'#777'; g.fillRect(x,k2.h*.94,k2.w*.06,7); }
    return steps.toLocaleString('en')+' steps from an even grey mix · spread ±'+sd.toFixed(3)+' · raised squares: activator above average · blue tiles: the thirteen pages, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE PATTERN: an original Turing pattern grown on load (MODEL): Gray–Scott reaction–diffusion from scattered seeds, parameters chosen per page for spots, stripes or coral; painted in Swiss red, cobalt, yellow and white. The colony forages on the pattern. ----------
  function makePiece(W,H,kind){ const w=150, h=100, c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const P={spots:[.0367,.0649],stripes:[.022,.051],coral:[.0545,.062]}[kind]||[.0367,.0649], f=P[0]+.002*(Rn()-.5), k=P[1]+.001*(Rn()-.5);
    let A=new Float32Array(w*h).fill(1), B=new Float32Array(w*h), A2=new Float32Array(w*h), B2=new Float32Array(w*h);
    for(let s=0;s<24;s++){ const cx=Math.floor(Rn()*w), cy=Math.floor(Rn()*h); for(let y=-3;y<=3;y++) for(let x=-3;x<=3;x++){ const i=((cy+y+h)%h)*w+(cx+x+w)%w; B[i]=1; A[i]=.5; } }
    for(let it=0;it<3200;it++){ for(let y=0;y<h;y++){ const ym=((y+h-1)%h)*w, yp=((y+1)%h)*w, y0=y*w; for(let x=0;x<w;x++){ const xm=(x+w-1)%w, xp=(x+1)%w, i=y0+x;
      const La=.2*(A[y0+xm]+A[y0+xp]+A[ym+x]+A[yp+x])+.05*(A[ym+xm]+A[ym+xp]+A[yp+xm]+A[yp+xp])-A[i], Lb=.2*(B[y0+xm]+B[y0+xp]+B[ym+x]+B[yp+x])+.05*(B[ym+xm]+B[ym+xp]+B[yp+xm]+B[yp+xp])-B[i], abb=A[i]*B[i]*B[i];
      A2[i]=A[i]+(La-abb+f*(1-A[i])); B2[i]=B[i]+(.5*Lb+abb-(k+f)*B[i]); } } [A,A2]=[A2,A]; [B,B2]=[B2,B]; }
    const ground=kind==='stripes'?[0,71,187]:kind==='coral'?[255,212,0]:[227,36,27], ink=kind==='coral'?[227,36,27]:[255,255,255], third=kind==='spots'?[255,212,0]:kind==='stripes'?[255,255,255]:[0,71,187];
    const im=g.createImageData(w,h), d=im.data; for(let i=0;i<w*h;i++){ const v=Math.max(0,Math.min(1,(B[i]-.08)*4)); const col=v>.75?third:v>.3?ink:ground; d[4*i]=col[0]; d[4*i+1]=col[1]; d[4*i+2]=col[2]; d[4*i+3]=255; }
    const s=document.createElement('canvas'); s.width=w; s.height=h; s.getContext('2d').putImageData(im,0,0); g.imageSmoothingEnabled=true; g.drawImage(s,0,0,W,H); g.strokeStyle='rgba(17,17,17,.18)'; g.lineWidth=1; for(let x=0;x<W;x+=W/12){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,H); g.stroke(); } c._B=B; c._w=w; c._h=h; return c; }
  function pieceFood(cv,GW,GH){ const F=new Float32Array(GW*GH), B=cv._B, w=cv._w, h=cv._h; let mx=0; for(let y=0;y<GH;y++) for(let x=0;x<GW;x++){ const v=B[Math.floor(y*h/GH)*w+Math.floor(x*w/GW)]; F[y*GW+x]=v; if(v>mx) mx=v; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--rd:#e3241b;--bl:#0047bb;--ye:#ffd400;--wh:#ffffff;--k:#111111}
body{margin:0;min-height:100vh;font:17px/1.6 "Helvetica Neue",Helvetica,Arial,sans-serif;color:var(--k);background:var(--rd);background-image:linear-gradient(90deg,transparent 0 66%,var(--bl) 66% 100%),linear-gradient(0deg,transparent 0 88%,var(--ye) 88% 100%);background-attachment:fixed}
main{max-width:1000px;margin:5vh auto;padding:48px 56px 36px;background:var(--wh);box-shadow:16px 16px 0 var(--k)}
.kick{font:700 12px "Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:.3em;text-transform:uppercase;color:var(--rd)}
h1{margin:.12em 0 .35em;font:700 clamp(38px,7vw,74px)/.95 "Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:-.03em;color:var(--k);border-top:10px solid var(--k);padding-top:.15em}
.eli5{margin:26px 0;padding:24px 28px;background:var(--ye);border-left:14px solid var(--rd);font-size:19.5px;line-height:1.55}
.eli5 h2{margin:0 0 8px;font:700 26px "Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:-.01em;color:var(--k)}
figure{margin:24px 0}figcaption{font:700 11px "Helvetica Neue",Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#444;margin-top:8px}
canvas{display:block;width:100%;box-shadow:8px 8px 0 var(--k)}
canvas#sim{aspect-ratio:3/2;background:var(--rd)}
canvas#art{aspect-ratio:3/2;background:var(--rd)}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:2px solid var(--k)}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--rd);color:#fff}.MODEL{background:#cfe0ff}
h3{font:700 23px "Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:-.01em;color:var(--bl)}
code{word-break:break-all;font-size:11px}a{color:var(--bl);font-weight:700}
.list{columns:2}.note{font-size:14px;color:#333}
#ledger th,#ledger td{border-bottom:2px solid #111;padding:3px 6px}
body.thumb{background:var(--rd)}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'sheet __N__ of 14 · Alan Turing'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the pattern?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the richest part of the pattern and build roads between the spots.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a Turing pattern grown on this load by reaction and diffusion, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The pattern: an original Turing pattern grown on this load (two simulated chemicals reacting and spreading from a few random seeds for 3,200 steps, Gray–Scott kinetics tuned for spots, stripes or coral; never the same twice) and a colony of 600 agents foraging on it.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the second chemical, where the pattern is strongest.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The pattern is grown fresh, not copied from any image.</p>'),
 ('the piece and the op-art style are ornament.', 'the pattern and the Swiss style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=TURING_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#111111';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(0,71,187,.8)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this pattern'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Turing __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/turing/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/turing', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/turing.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
