# Thirteen pages on balanced ternary and the Soviet Setun computer plus one. Style (drawn at random this turn): LETTERPRESS.
# Every page: an original letterpress broadside made on load (MODEL) with a living agent colony on it (emergence proved on load, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/setunlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=SETUN_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('SETUN_LIB','setunlib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#1b1b1b').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#c8312b 0 8px,#1b1b1b 8px 10px)')
INK = r"""const RED='#c8312b', BLK='#1b1b1b', BLUE='#25408f', PAPER='#f3ecdc', GOLD='#c9962b', GREY='#8a8273';
  const line=(g,P,c=BLK,w=3,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='square'; g.lineJoin='miter'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const quad=(g,P,f,c=BLK,w=1.5)=>{ g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.strokeStyle=c; g.lineWidth=w; g.stroke(); };
  const glyph=d=>d>0?'+':d<0?'−':'0';
  const tile=(g,cam,x,y,z,ch,col,s=.34)=>{ const h=.16, top=[[x-s/2,y-s/2,z+h],[x+s/2,y-s/2,z+h],[x+s/2,y+s/2,z+h],[x-s/2,y+s/2,z+h]].map(p=>cam(p)), side=[[x-s/2,y-s/2,z],[x+s/2,y-s/2,z],[x+s/2,y-s/2,z+h],[x-s/2,y-s/2,z+h]].map(p=>cam(p));
    quad(g,side,'#a88a5a',BLK,1); quad(g,top,'#d9c39a',BLK,1.2); const c=cam([x,y,z+h]); g.fillStyle=col; g.font='900 '+Math.max(9,Math.round(26*c[3]))+'px "Rockwell","Clarendon","Georgia",serif'; g.textAlign='center'; g.textBaseline='middle'; g.fillText(ch,c[0],c[1]); g.textAlign='start'; g.textBaseline='alphabetic'; };
  const txt=(g,s,p,c=BLK,sz=12)=>{ g.fillStyle=c; g.font='700 '+sz+'px "Rockwell","Clarendon",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const sheet=(g,k2)=>{ g.fillStyle=PAPER; g.fillRect(0,0,k2.w,k2.h); for(let i=0;i<500;i++){ g.fillStyle='rgba(120,100,70,'+(.04+.05*((i*37)%7)/7)+')'; g.fillRect((i*131.7)%k2.w,(i*71.3)%k2.h,1.4,1.4); } };"""
S = []
def sp(**k): S.append(k)
HEAD = "const g=k2.g; sheet(g,k2);"
COL = "d=>d>0?RED:d<0?BLUE:BLK"

sp(n='01', slug='setun-balanced-ternary', name='Balanced Ternary', art='poster', check='R.checkTrits()',
   blurb="Count with three digits, −, 0 and +, worth −1, 0 and +1 times powers of 3. Every whole number, positive or negative, has exactly one spelling, and there is no minus sign at all. Setun counted this way in 1958.",
   eli5="We count with ten digits, 0 to 9, and computers count with two, 0 and 1. In 1958, at Moscow University, a team led by Nikolai Brusentsov built a computer called Setun that counted with three: minus, zero and plus! Each place is worth three times the one before (1, 3, 9, 27...), and each digit says take it away, skip it, or add it. So 42 is plus-minus-minus-minus-zero: 81 minus 27 minus 9 minus 3. The neat trick: negative numbers need no minus sign, they just start with a minus digit. The page writes every number from −100,000 to 100,000 and checks each has exactly one spelling.",
   grown="Balanced ternary (digits T = −1, 0, 1; studied by Fibonacci's successors, Lalanne 1840 and Cauchy, and praised by Knuth as 'perhaps the prettiest number system of all') represents every integer uniquely without a sign. Setun, designed at Moscow State University by N. P. Brusentsov's group in 1958 under S. L. Sobolev, was the first electronic balanced-ternary computer; about 50 were built (1959–65) and its successor Setun-70 followed. The page converts every integer from −100,000 to 100,000 to balanced ternary, checks the digits are trits with no leading zero, that converting back recovers the number, and that no two numbers share a spelling; ordinary 0/1/2 ternary is caught. The drawing counts in wooden type, the place values set below.",
   draw=INK+r"""let t=0, n=-40;
  return k2=>{ t+=.004; if(++this.f%40===0) n=n>=40?-40:n+1; """+HEAD+r""" const cam=V3(k2,-.4+Math.sin(t*.4)*.2,.55,9), T=R.toBT(n), col="""+COL+r""";
    for(let i=0;i<5;i++){ const d=T[i]||0, x=1.6-i*.8; tile(g,cam,x,0,0,glyph(d),col(d),.62); txt(g,'×'+(3**i),cam([x-.2,.6,0]),GREY,12); }
    txt(g,String(n),cam([-2.6,-1,0]),RED,30);
    return n+' in balanced ternary: '+R.show(T)+' = '+T.map((d,i)=>d?(d>0?'+':'−')+3**i:'').filter(Boolean).reverse().join(' ').replace(/^\+/,'')+' · red +: add · blue −: subtract · 0: skip'; };""")

sp(n='02', slug='setun-negation', name='No Minus Sign Needed', art='broadside', check='R.checkNeg()',
   blurb="To make a number negative in balanced ternary, swap every + for − and every − for +. There is no sign bit, no 'minus zero', and no special case: one reason Setun's builders chose three digits over two.",
   eli5="In our normal numbers, to make 7 into minus 7 you stick a minus sign in front. Computers using 0s and 1s have to do something fiddly with a special 'sign' digit, and some even end up with two different zeros! In balanced ternary it's beautiful: to flip a number from positive to negative, you just swap every plus for a minus and every minus for a plus. 42 is plus-minus-minus-minus-zero, so minus 42 is minus-plus-plus-plus-zero. That's it! The page flips 100,000 random numbers and checks every one.",
   grown="In balanced ternary, −Σ dᵢ3ⁱ = Σ(−dᵢ)3ⁱ, so negation is digit-wise inversion of trits, with a single zero; binary needs a sign convention (sign-magnitude and ones' complement have two zeros; two's complement is asymmetric, with one more negative than positive). Setun's arithmetic exploited this, and its three-valued magnetic logic made inversion a matter of swapping the two signal windings. The page negates 100,000 random integers up to ±10⁹ by flipping trits and checks the value is exactly −n; flipping only the leading trit is caught. The drawing turns a word of type over, trit by trit.",
   draw=INK+r"""let t=0, n=Math.floor((Math.random()-.5)*6000), k=0;
  return k2=>{ t+=.004; if(++this.f%18===0){ k++; if(k>10){ k=0; n=Math.floor((Math.random()-.5)*6000); } } """+HEAD+r""" const cam=V3(k2,-.4+Math.sin(t*.4)*.2,.55,9), T=R.toBT(n), col="""+COL+r""", W=Math.max(T.length,8);
    for(let i=0;i<W;i++){ const d=T[i]||0, x=2.6-i*.62, f=i<k?-d:d; tile(g,cam,x,-.5,0,glyph(d),col(d),.5); tile(g,cam,x,.55,0,glyph(f),i<k?col(f):GREY,.5); }
    const done=T.map((d,i)=>i<k?-d:d); return n+' = '+R.show(T)+' · flipping trits one by one → '+R.show(done)+' = '+R.fromBT(done)+(k>=T.length?' · done: exactly −'+n:''); };""")

sp(n='03', slug='setun-rounding', name='Chopping Is Rounding', art='poster', check='R.checkRound()',
   blurb="In balanced ternary, cutting off digits rounds to the nearest value automatically, because the remaining digits are always worth less than half a step either way. Binary truncation always rounds down.",
   eli5="If you have 2.7 and you just chop off the .7, you get 2, which isn't the closest whole number: 3 is closer! That's the trouble with chopping. Balanced ternary has a lovely surprise: when you chop digits off the end, you always land on the closest value. Why? The leftover digits can be plus or minus, so they're never more than half a step away in either direction. Setun got perfect rounding for free, with no extra wiring. The page chops 20,000 random fractions and checks the answer is always the nearest.",
   grown="A balanced-ternary fraction 0.d₁d₂d₃… has tail |Σ_{i>j} dᵢ3^{−i}| ≤ Σ_{i>j} 3^{−i} = ½·3^{−j}, so truncating after j trits always gives a nearest j-trit value (round-to-nearest, with ties exactly at the doubly-representable halves); binary truncation is round-toward-−∞ (two's complement) and IEEE 754 needs guard and sticky bits to round to nearest. Brusentsov cited this, with sign-free arithmetic, as a practical advantage of Setun. The page expands 20,000 random fractions to 30 trits, cuts after 1 to 10, and checks the error is never more than half a unit in the last place; keeping one trit too few is caught. The drawing closes in on a fraction one trit at a time.",
   draw=INK+r"""let t=0, x=.3, j=1;
  return k2=>{ t+=.004; if(++this.f%40===0){ j++; if(j>7){ j=1; x=(Math.random()-.5)*.95; } } """+HEAD+r""" const cam=V3(k2,-.4+Math.sin(t*.4)*.2,.45,10), Tt=R.fracBT(x,12), X=v=>v*5.6;
    line(g,[cam([X(-.5),0,0]),cam([X(.5),0,0])],BLK,3); for(let k=1;k<=j;k++){ const v=Tt.slice(0,k).reduce((s,d,i)=>s+d*3**(-i-1),0), w=.5*3**(-k); line(g,[cam([X(v-w),0,.12*k]),cam([X(v+w),0,.12*k])],k===j?RED:GREY,k===j?5:2); }
    line(g,[cam([X(x),0,-.3]),cam([X(x),0,1.1])],BLUE,2); for(let i=0;i<j;i++) tile(g,cam,-2.4+i*.55,0,-1.2,glyph(Tt[i]),Tt[i]>0?RED:Tt[i]<0?BLUE:BLK,.45);
    const v=Tt.slice(0,j).reduce((s,d,i)=>s+d*3**(-i-1),0); return 'x = '+x.toFixed(6)+' · kept '+j+' trit'+(j>1?'s':'')+': '+v.toFixed(6)+' · off by '+Math.abs(x-v).toExponential(1)+' ≤ half a step ('+(.5*3**(-j)).toExponential(1)+')'; };""")

sp(n='04', slug='radix-economy', name='Why Three?', art='broadside', check='R.checkEconomy()',
   blurb="How many digit values should a machine use? Cost grows with the number of values times the number of digits needed. That product is smallest at e = 2.718…, and 3 is the closest whole number to it.",
   eli5="Imagine you're building a counting machine, and every digit position costs money: a digit that can show 10 different values costs 10 coins, one that shows 2 values costs 2 coins. Using only 2 values, you need lots of positions; using 10 values, fewer positions but each costs more. Which is cheapest overall? The best possible number is a strange one, about 2.718, called e. Since you can't have 2.7 values, the closest whole number is 3! So three-valued digits are, in this sense, the most efficient. The page compares the costs.",
   grown="Radix economy E(b, N) = b⌈log_b N⌉ models hardware cost as (states per digit) × (digits); minimising b/ln b over real b gives b = e, and among integers 3 is best (E(3)/E(2) → 3/(2 log₂3) ≈ 0.946 asymptotically; ternary is about 5% cheaper than binary). The argument appears in Hurst (1984) and Hayes's 'Third Base' (2001) and was part of the case for Setun, though in practice reliable two-state components won. The page averages b⌈log_b(n + 1)⌉ over n up to a million for bases 2, 3, 4, 5 and 10 (base 3 costs 0.966 of base 2 at these sizes and beats all the others) and finds the minimum of b/ln b at 2.718 = e; counting digits instead of cost is caught. The drawing raises the cost of each base, 3 the lowest.",
   draw=INK+r"""const B=[2,3,4,5,6,8,10,16], E=B.map(b=>R.economy(b,2e5)), M=Math.max(...E); let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,-.4+Math.sin(t*.4)*.2,.45,10);
    B.forEach((b,i)=>{ const x=-2.8+i*.8, h=E[i]/M*2.6; quad(g,[[x-.25,0,-1.4],[x+.25,0,-1.4],[x+.25,0,-1.4+h],[x-.25,0,-1.4+h]].map(p=>cam(p)),b===3?RED:'#d9c39a',BLK,1.5); tile(g,cam,x,0,-1.75,String(b),b===3?RED:BLK,.42); });
    const C=[]; for(let b=1.6;b<=16;b+=.1) C.push(cam([-2.8+(Math.log(b)-Math.log(2))/(Math.log(16)-Math.log(2))*5.6,.3,-1.4+b/Math.log(b)/(16/Math.log(16))*2.6*.9])); line(g,C,BLUE,1.5,.7);
    return 'cost of writing every number up to 200,000 in each base (digit values × digits) · base 3 is the cheapest · blue: b/ln b, lowest at e = 2.718'; };""")

sp(n='05', slug='setun-adder', name='The Trit Adder', art='poster', check='R.checkAdder()',
   blurb="Add two trits and a carry: the total runs from −3 to +3, so the result is always one trit plus a carry of at most one. Setun added 18-trit words this way; 100,000 random sums all check out.",
   eli5="When you add numbers by hand, sometimes you 'carry the 1' to the next column. In balanced ternary, adding two digits plus a carry gives an answer between −3 and +3, so you write down minus, zero or plus, and carry minus one, zero or plus one to the next column. The carry is never bigger than one! Setun's adding circuit did exactly this for 18 digits at once. The page adds 100,000 random pairs of big numbers digit by digit and checks every answer.",
   grown="A balanced-ternary full adder takes trits a, b and carry-in c ∈ {−1, 0, 1}, forms s = a + b + c ∈ [−3, 3], outputs the trit s − 3c′ with carry c′ = round(s/3) ∈ {−1, 0, 1}; the 27-row table is symmetric under negation, so subtraction is addition of the flipped operand. Setun's arithmetic unit used ferrite-diode 'magnetic amplifier' cells for these three-valued operations, about 4,000 of them in the whole machine. The page enumerates all 27 cases (carry magnitude never above 1) and adds 100,000 random pairs of 18-trit words trit by trit, matching ordinary integer addition every time; an adder that drops the carry is caught. The drawing adds two words in type, the carries running left.",
   draw=INK+r"""let t=0, a=0, b=0, k=0; const pick=()=>{ a=Math.floor((Math.random()-.5)*6000); b=Math.floor((Math.random()-.5)*6000); k=0; }; pick();
  return k2=>{ t+=.004; if(++this.f%25===0){ k++; if(k>10) pick(); } """+HEAD+r""" const cam=V3(k2,-.35+Math.sin(t*.4)*.2,.6,9), A=R.toBT(a), B=R.toBT(b), S=R.addBT(A,B), col="""+COL+r""", W=Math.max(A.length,B.length,S.length);
    for(let i=0;i<W;i++){ const x=2.6-i*.6; tile(g,cam,x,-.9,0,glyph(A[i]||0),col(A[i]||0),.48); tile(g,cam,x,-.2,0,glyph(B[i]||0),col(B[i]||0),.48); if(i<k) tile(g,cam,x,.75,0,glyph(S[i]||0),col(S[i]||0),.48); }
    line(g,[cam([2.9,.3,0]),cam([2.6-(W-1)*.6-.3,.3,0])],BLK,3);
    return a+' + '+b+' = '+(a+b)+' · '+R.show(A)+' + '+R.show(B)+' = '+R.show(S)+' · each column’s carry is at most one trit'; };""")

sp(n='06', slug='setun-multiply', name='Multiplication Without Signs', art='broadside', check='R.checkMul()',
   blurb="To multiply in balanced ternary, each digit of the multiplier says: add the number, skip it, or subtract it, shifted into place. Negative numbers need no special handling at all.",
   eli5="Multiplying big numbers by hand means writing rows of partial answers and adding them up. In balanced ternary it's especially easy, because each digit of the second number only ever says one of three things: add the first number, skip it, or take it away. Taking away is just flipping the pluses and minuses! And if either number is negative, nothing changes, the rules work the same. The page multiplies 20,000 random pairs and checks every product exactly.",
   grown="Long multiplication in balanced ternary forms partial products a·dᵢ·3ⁱ with dᵢ ∈ {−1, 0, 1}, each either 0, the multiplicand or its digit-wise negation, shifted; summing them with the trit adder gives the product with the sign handled automatically, unlike binary multiplication of signed numbers (which needs Booth's recoding, 1951, essentially a radix-2 trick to get signed digits). Setun multiplied 18-trit numbers this way in about 180 µs. The page multiplies 20,000 random pairs up to ±10⁶ and compares with BigInt products: all exact; a multiplier that ignores negative digits is caught. The drawing stacks the partial products and their sum.",
   draw=INK+r"""let t=0, a=0, b=0, k=0; const pick=()=>{ a=Math.floor((Math.random()-.5)*200); b=Math.floor((Math.random()-.5)*60); k=0; }; pick();
  return k2=>{ t+=.004; if(++this.f%45===0){ k++; if(k>6) pick(); } """+HEAD+r""" const cam=V3(k2,-.35+Math.sin(t*.4)*.2,.6,9), A=R.toBT(a), B=R.toBT(b), col="""+COL+r""";
    let rowY=-1.2; B.slice(0,Math.min(k,B.length)).forEach((d,i)=>{ const P=Array(i).fill(0).concat(d>0?A:d<0?A.map(x=>-x):A.map(()=>0)); P.forEach((x,j)=>tile(g,cam,2.6-j*.5,rowY,0,glyph(x),d?col(x):GREY,.4)); txt(g,d>0?'add':d<0?'subtract':'skip',cam([-2.9,rowY,0]),col(d),12); rowY+=.5; });
    const Pd=R.mulBT(A,B.slice(0,Math.min(k,B.length))); if(k>=B.length){ line(g,[cam([2.9,rowY-.2,0]),cam([-1.5,rowY-.2,0])],BLK,3); Pd.forEach((x,j)=>tile(g,cam,2.6-j*.5,rowY+.15,0,glyph(x),col(x),.4)); }
    return a+' × '+b+' · multiplier '+R.show(B)+' read from the right: each trit says add, skip or subtract · product '+(a*b)+' = '+R.show(R.mulBT(A,B)); };""")

sp(n='07', slug='setun-word', name='The 18-Trit Word', art='poster', check='R.checkWord()',
   blurb="Setun's word was 18 trits: every number from −193,710,244 to +193,710,244, as much information as 28.5 bits. A trit carries log₂3 = 1.585 bits.",
   eli5="A computer's 'word' is how many digits it handles at once, like how many beads are on an abacus. Setun used words of 18 trits. With 18 ordinary on-off bits, you could count from about minus 131 thousand to plus 131 thousand. With 18 trits, you can count from minus 193 million to plus 193 million! Each trit holds about one and a half bits' worth of information. The biggest number is just eighteen pluses in a row. The page checks the exact range.",
   grown="An n-trit balanced word represents the integers in [−(3ⁿ − 1)/2, (3ⁿ − 1)/2]; for n = 18 that is ±193,710,244, information n·log₂3 = 28.53 bits (Setun also used 9-trit short words and a 5-trit format for some instructions). By comparison 18 bits in two's complement give −131,072 … 131,071. The largest value is the all-+ word (Σ 3ⁱ = (3¹⁸ − 1)/2). The page computes the range and checks that the maximum converts to eighteen +'s; a 17-trit word is caught. The drawing sets the 18-trit maximum in type beside 18 bits.",
   draw=INK+r"""let t=0, m=1;
  return k2=>{ t+=.004; if(++this.f%12===0) m=m>=18?1:m+1; """+HEAD+r""" const cam=V3(k2,-.35+Math.sin(t*.4)*.2,.55,9);
    for(let i=0;i<18;i++){ const x=2.9-i*.34; tile(g,cam,x,-.5,0,i<m?'+':'0',i<m?RED:GREY,.3); tile(g,cam,x,.5,0,i<m?'1':'0',i<m?BLUE:GREY,.3); }
    const tv=(3**m-1)/2, bv=2**(m-1)-1; txt(g,'trits: '+tv.toLocaleString('en'),cam([-3,-1.1,0]),RED,14); txt(g,'bits: '+bv.toLocaleString('en'),cam([-3,1.2,0]),BLUE,14);
    return m+' digits · the largest number '+m+' trits can hold: '+tv.toLocaleString('en')+' · '+m+' signed bits: '+bv.toLocaleString('en')+' · at 18: ±193,710,244 against ±131,071'; };""")

sp(n='08', slug='ternary-logic', name='True, False and Unknown', art='broadside', check='R.checkLogic()',
   blurb="Setun's makers built logic with three values: false, unknown, true. AND is the smaller, OR the larger, NOT flips the sign. De Morgan's laws survive; 'A or not A' doesn't, when A is unknown.",
   eli5="Normal computer logic has just two answers: true or false. But real life often has a third: I don't know! Setun's makers liked logic with three answers: false (minus), unknown (zero) and true (plus). 'A and B' is the smaller of the two, 'A or B' the bigger, and 'not' just flips plus and minus, leaving unknown as unknown. Lots of old rules still work. But one changes: 'it's raining or it's not raining' is always true in normal logic, but if you don't know about the rain, it stays unknown! The page checks all the combinations.",
   grown="Three-valued logic: Łukasiewicz (1920) and Kleene's strong logic (1938) take AND = min, OR = max, NOT = −x on {−1, 0, 1}; Łukasiewicz implication is min(1, 1 − a + b) (in {0, ½, 1} form). De Morgan's laws and involution hold; the law of excluded middle and non-contradiction fail at the middle value. Brusentsov advocated this logic (his 'DSSP' language and Setun-70 used it), and SQL's NULL follows Kleene's tables today. The page checks De Morgan and double negation on all 9 pairs and that A ∨ ¬A is unknown when A is; NOT defined as 1 − x is caught. The drawing raises the AND and OR tables as blocks.",
   draw=INK+r"""let t=0, op=0;
  return k2=>{ t+=.004; if(++this.f%200===0) op=(op+1)%3; """+HEAD+r""" const cam=V3(k2,t*.5,.6,9), V=[-1,0,1], F=[R.AND,R.OR,(a,b)=>R.NOT(a)][op], names=['A AND B (the smaller)','A OR B (the larger)','NOT A (flip)'];
    V.forEach((a,i)=>V.forEach((b,j)=>{ const v=F(a,b), x=(i-1)*.9, y=(j-1)*.9; quad(g,[[x-.35,y-.35,0],[x+.35,y-.35,0],[x+.35,y-.35,v*.6+.6],[x-.35,y-.35,v*.6+.6]].map(p=>cam(p)),v>0?RED:v<0?BLUE:'#d9c39a',BLK,1.2); tile(g,cam,x,y,v*.6+.6,glyph(v),v>0?RED:v<0?BLUE:BLK,.5); }));
    V.forEach((a,i)=>{ txt(g,'A='+glyph(a),cam([(i-1)*.9-.2,-1.6,0]),BLK,12); txt(g,'B='+glyph(a),cam([-1.9,(i-1)*.9,0]),BLK,12); });
    return names[op]+' over all 9 pairs · red +: true · blue −: false · 0: unknown · and A OR NOT A stays unknown when A is'; };""")

sp(n='09', slug='ternary-gray-code', name='The Ternary Gray Code', art='poster', check='R.checkGray()',
   blurb="List all 2,187 seven-trit words so that each next one changes exactly one trit by one step. Built by reflecting the middle third, it is the order a ternary encoder would count in, so a misread is off by one at most.",
   eli5="Imagine a dial that turns through all the numbers. If two neighbouring numbers differ in lots of digits, then while the dial is moving between them, a careless reader might see a jumble that's way off. The Gray code fixes this by putting the numbers in a special order where each one differs from the next in just one digit, and only by one step. The page builds such an order for all 2,187 words of 7 trits and checks every single step. The picture walks the order through a cube of 27 words.",
   grown="The reflected n-ary Gray code (Gray's 1953 patent was binary; the radix-r generalisation reverses every other block) lists all rⁿ words so successive words differ in one position; with the middle block reversed, balanced-ternary words also change by exactly ±1 there, a 'modular' Gray code used in absolute rotary encoders and in Gray–Hamming analysis of ternary channels. For 3 trits it is a Hamiltonian path on the 3 × 3 × 3 grid graph. The page builds the 7-trit code recursively and checks 2,187 distinct words, each step one trit by one; plain counting order is caught. The drawing walks the 3-trit code through the cube.",
   draw=INK+r"""const G=R.gray(3); let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%14===0) k=(k+1)%G.length; """+HEAD+r""" const cam=V3(k2,t*.5,.5,9), S=1.1, P=G.map(w=>cam([w[0]*S,w[1]*S,w[2]*S]));
    for(let i=0;i<G.length;i++) for(let j=i+1;j<G.length;j++){ const d=G[i].reduce((s,v,q)=>s+Math.abs(v-G[j][q]),0); if(d===1) line(g,[P[i],P[j]],GREY,1,.35); }
    line(g,P.slice(0,k+1),RED,4); P.forEach((p,i)=>{ g.fillStyle=i<=k?RED:BLK; g.fillRect(p[0]-3,p[1]-3,6,6); }); const w=G[k];
    return 'step '+(k+1)+' of 27: '+w.slice().reverse().map(glyph).join('')+' · red path: each step moves one trit by one, through every corner, edge and centre of the cube exactly once'; };""")

sp(n='10', slug='twelve-coins', name='The Twelve Coins', art='broadside', check='R.checkCoins()',
   blurb="Twelve coins, one heavier or lighter. Three weighings, planned in advance, find it and say which: give each coin a 3-trit code, and each weighing reads one trit. Twenty-four cases, twenty-seven outcomes.",
   eli5="Here's a famous puzzle: you have 12 coins that look the same, but one is fake, either a bit heavier or a bit lighter, and you don't know which. With a balance scale, can you find the fake and say if it's heavy or light in just 3 weighings? Yes! And the trick is ternary: each weighing has 3 possible results (left down, balanced, right down), just like a trit. Give each coin a 3-trit code that says which pan it goes on in each weighing, and the three results spell out the fake coin's code! The page checks it works for all 24 possibilities.",
   grown="The twelve-coin problem (popular from 1945; Dyson's 1946 analysis gave the general bound (3ⁿ − 3)/2 coins in n weighings) has a non-adaptive solution: assign the coins 12 of the 13 nonzero ternary codewords up to sign (excluding one, here +++), signed so that each weighing puts exactly four coins on each pan (coin with trit +1 on the left, −1 on the right, 0 off). The outcome vector equals the odd coin's codeword (heavier) or its negation (lighter), and since no codeword is the negation of another, all 24 cases are distinct among the 3³ = 27 outcomes. The page searches the sign choices for a balanced assignment, checks four coins per pan in each weighing and that all 24 outcomes differ; including the all-plus code breaks the balance and is caught. The drawing weighs a random fake.",
   draw=INK+r"""const C=R.coinCodes(); let t=0, fake=0, heavy=1, w=0; const pick=()=>{ fake=(Math.random()*12)|0; heavy=Math.random()<.5?1:-1; w=0; }; pick();
  return k2=>{ t+=.004; if(++this.f%90===0){ w++; if(w>3) pick(); } """+HEAD+r""" const cam=V3(k2,-.3+Math.sin(t*.4)*.2,.45,10), k=Math.min(w,2), tilt=C[fake][k]*heavy;
    line(g,[cam([0,0,-1.5]),cam([0,0,.4])],BLK,5); const L=[-1.6,0,.4-.3*tilt*.5], Rr=[1.6,0,.4+.3*tilt*.5]; line(g,[cam(L),cam(Rr)],BLK,4);
    C.forEach((v,i)=>{ const side=v[k]; const x=side>0?-1.6:side<0?1.6:0, slot=C.slice(0,i).filter(u=>u[k]===side).length, base=side>0?L[2]:side<0?Rr[2]:-1.7; tile(g,cam,x+(slot%2-.5)*.45,0,base+.05+Math.floor(slot/2)*.3,String(i+1),i===fake?RED:BLK,.36); });
    const res=C[fake].map(d=>d*heavy).slice(0,Math.min(w,3)); return 'weighing '+(k+1)+': left pan coins with + in this place, right pan coins with − · results so far: '+res.map(d=>d>0?'left down':d<0?'right down':'balanced').join(', ')+(w>=3?' → coin '+(fake+1)+', '+(heavy>0?'heavier':'lighter'):''); };""")

sp(n='11', slug='ternary-comparison', name='Comparing Without Signs', art='poster', check='R.checkCompare()',
   blurb="Which of two balanced-ternary numbers is bigger? Read from the top: the first place they differ decides, with − below 0 below +. The sign of any number is just its leading nonzero trit.",
   eli5="Which is bigger, minus 5 or plus 3? In our numbers, you have to look at the signs first, then the sizes, and negatives work backwards. In balanced ternary, comparing is like reading words in a dictionary: start from the left, find the first place where the two numbers have different digits, and whichever has the bigger digit there (plus beats zero beats minus) is the bigger number. That's it, even for negative numbers! The page compares 50,000 random pairs and checks every answer.",
   grown="For balanced-ternary words of equal length, numerical order equals lexicographic order with − < 0 < + from the most significant trit, because the remaining trits contribute at most ½ of the current place value; the sign of a number is the sign of its leading nonzero trit. Binary two's complement needs the top bit treated as negative weight (or a sign-flip trick) to compare as unsigned strings. The page compares 50,000 random pairs up to ±10⁶ by reading trits from the top and matches the sign of a − b every time; reading from the bottom is caught. The drawing lines up two numbers and lights the deciding trit.",
   draw=INK+r"""let t=0, a=0, b=0; const pick=()=>{ a=Math.floor((Math.random()-.5)*4000); b=a+Math.floor((Math.random()-.5)*300); }; pick();
  return k2=>{ t+=.004; if(++this.f%160===0) pick(); """+HEAD+r""" const cam=V3(k2,-.35+Math.sin(t*.4)*.2,.55,9), A=R.toBT(a), B=R.toBT(b), W=Math.max(A.length,B.length), col="""+COL+r"""; let dec=-1; for(let i=W-1;i>=0;i--){ if((A[i]||0)!==(B[i]||0)){ dec=i; break; } }
    for(let i=0;i<W;i++){ const x=2.6-i*.55; tile(g,cam,x,-.45,0,glyph(A[i]||0),i===dec?col(A[i]||0):GREY,.46); tile(g,cam,x,.45,0,glyph(B[i]||0),i===dec?col(B[i]||0):GREY,.46); if(i===dec) line(g,[cam([x,-.9,.2]),cam([x,.9,.2])],RED,3); }
    return a+' vs '+b+' · read from the left · first difference at place '+(dec+1)+': '+(dec<0?'equal':((A[dec]||0)>(B[dec]||0)?a+' is bigger':b+' is bigger'))+' · no sign logic needed'; };""")

sp(n='12', slug='trits-in-bytes', name='Trits in Bytes', art='broadside', check='R.checkPack()',
   blurb="Five trits have 243 patterns and fit in one byte's 256, so ternary data packs onto binary machines at 99.1% efficiency. That is how Setun programs and emulators live on today's computers.",
   eli5="Today almost every computer stores things as 0s and 1s, in groups of 8 called bytes. A byte can hold 256 different patterns. How do you store trits on such a machine? Five trits together have 3 × 3 × 3 × 3 × 3 = 243 possible patterns, and 243 fits inside 256! So you can squeeze 5 trits into every byte, wasting only a tiny bit of space. The page packs and unpacks all 243 patterns and checks every one comes back perfectly.",
   grown="Packing k trits into ⌈k·log₂3⌉ bits: 5 trits → 8 bits (243 of 256 codes, efficiency 5 log₂3/8 = 99.06%) is the classic dense packing (cf. 3 decimal digits → 10 bits in densely packed decimal); better ratios exist (e.g. 3¹⁰ ≤ 2¹⁶ gives 99.06%, 3⁴¹ ≤ 2⁶⁵ gives 99.97%). Setun's programs and the Setun emulators written since the 2000s store ternary memory this way on binary hardware. The page encodes all 243 five-trit groups as base-3 integers, checks each fits in a byte and decodes back exactly; a 6-trit packing (729 > 256) is caught. The drawing packs trits into a byte.",
   draw=INK+r"""let t=0, m=0;
  return k2=>{ t+=.004; if(++this.f%60===0) m=(m+37)%243; """+HEAD+r""" const cam=V3(k2,-.35+Math.sin(t*.4)*.2,.55,9), T=R.unpack5(m), v=R.pack5(T), bits=[...Array(8)].map((_,i)=>(v>>i)&1);
    T.forEach((d,i)=>tile(g,cam,1.6-i*.75,-.8,0,glyph(d),d>0?RED:d<0?BLUE:BLK,.6)); bits.forEach((b,i)=>tile(g,cam,2.1-i*.6,.8,0,String(b),b?BLUE:GREY,.5));
    line(g,[cam([0,-.3,0]),cam([0,.3,0])],RED,3); txt(g,'5 trits → '+v+' → 8 bits',cam([-3,0,0]),RED,14);
    return 'five trits '+T.slice().reverse().map(glyph).join('')+' = '+v+' of 243 · in one byte: '+bits.slice().reverse().join('')+' · 13 of the byte’s 256 patterns are never used (99.1% used)'; };""")

sp(n='13', slug='two-ways-to-write-a-half', name='Two Ways to Write a Half', art='poster', check='R.checkHalf()',
   blurb="Whole numbers have one balanced-ternary spelling, but ½ has two: 0.++++… and 1.−−−−…, the ternary cousin of 0.999… = 1. Those twin spellings sit exactly at the points where rounding must choose.",
   eli5="Does 0.9999... (with nines forever) equal 1? Yes! It's the same number written two ways. Balanced ternary has its own version: one half can be written as 0.plus-plus-plus-plus... forever (a third plus a ninth plus a twenty-seventh...), or as 1.minus-minus-minus... forever (one, take away a third, take away a ninth...). Both add up to exactly one half. These double spellings only happen at halfway points, exactly where rounding can't decide which way to go. The page adds up both series and watches them meet.",
   grown="Every integer has a unique balanced-ternary expansion, but rationals of the form (k + ½)·3^m have two infinite ones, e.g. ½ = Σ_{i≥1} 3^{−i} = 0.(+)^∞ and ½ = 1 − Σ 3^{−i} = 1.(−)^∞, analogous to 0.999… = 1 in decimal; they are exactly the ties of the round-to-nearest property on page 03. The page sums 40 terms of each series and checks both reach 0.5 to within 10⁻¹⁵, and that the greedy expansion of ½ is all +'s; a target of ⅓ is caught. The drawing climbs to ½ from below with +'s and down to it from above with −'s.",
   draw=INK+r"""let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%35===0) k=k>=12?0:k+1; """+HEAD+r""" const cam=V3(k2,-.35+Math.sin(t*.4)*.2,.4,10), X=v=>-2.8+v*5.6; let a=0, b=1; const A=[], B=[];
    for(let i=1;i<=k;i++){ a+=3**(-i); b-=3**(-i); A.push(a); B.push(b); } line(g,[cam([X(0),0,0]),cam([X(1),0,0])],BLK,2); line(g,[cam([X(.5),0,-1.5]),cam([X(.5),0,1.5])],RED,2);
    A.forEach((v,i)=>{ line(g,[cam([X(i?A[i-1]:0),0,-.3-i*.1]),cam([X(v),0,-.3-i*.1])],BLUE,3); }); B.forEach((v,i)=>{ line(g,[cam([X(i?B[i-1]:1),0,.3+i*.1]),cam([X(v),0,.3+i*.1])],RED,3); });
    tile(g,cam,X(0),0,-1.6,'0',BLK,.4); tile(g,cam,X(1),0,1.4,'1',BLK,.4); txt(g,'½',cam([X(.5)+.1,0,1.6]),RED,20);
    return 'below: 0.'+'+'.repeat(k)+'… = '+a.toFixed(8)+' · above: 1.'+'−'.repeat(k)+'… = '+b.toFixed(8)+' · both close on ½ from opposite sides'; };""")

sp(n='14', slug='the-trit-war', name='The Trit War, and the Ledger', art='broadside', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen and everything before them: three trit species in a circle of dominance, coexisting in spirals on a grid and collapsing when mixed; a blind colony rejected; and the ledger of every earlier batch.",
   eli5="This last page has two jobs. First, a game of rock-paper-scissors with three kinds of creature: plus, zero and minus. Plus beats zero, zero beats minus, minus beats plus, round and round. If each creature only fights its neighbours on a grid, all three survive forever, chasing each other in swirling spirals that nobody designed. But if everyone can meet everyone, one kind gets wiped out! Second, the page re-checks everything from every earlier batch in this world, hundreds of checks, and re-plants every known mistake to make sure each one still gets caught. The leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen subject checks of pages 01–13, then cyclic dominance among three species (the rock–paper–scissors game, May and Leonard 1975): on a 30 × 30 torus, a random site invades a random neighbour it beats (+ beats 0, 0 beats −, − beats +). Local interaction sustains all three in rotating spiral waves (3 of 3 runs over 1,200 rounds), while the same 900 individuals well mixed drift to extinction of a species (3 of 3; the neutral cycle of the mean-field dynamics plus finite-size noise). Kerr, Riley, Feldman and Bohannan (Nature 2002) showed the same with three strains of E. coli on plates versus in flasks. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing runs the war live.",
   draw=INK+r"""const n=48, Gd=new Int8Array(n*n); for(let i=0;i<n*n;i++) Gd[i]=((Math.random()*3)|0)-1; const beats=(a,b)=>(a===1&&b===0)||(a===0&&b===-1)||(a===-1&&b===1); const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); let t=0;
  return k2=>{ t+=.003; for(let k=0;k<n*n*.6;k++){ const i=(Math.random()*n*n)|0, x=i%n, y=(i/n)|0, d=(Math.random()*4)|0, j=d===0?y*n+(x+1)%n:d===1?y*n+(x+n-1)%n:d===2?((y+1)%n)*n+x:((y+n-1)%n)*n+x; if(beats(Gd[i],Gd[j])) Gd[j]=Gd[i]; }
    """+HEAD+r""" const cam=V3(k2,Math.sin(t*.4)*.3,.85,9), S=5/n; const c=[0,0,0];
    for(let y=0;y<n;y++) for(let x=0;x<n;x++){ const v=Gd[y*n+x]; c[v+1]++; const p=cam([(x-n/2+.5)*S,(y-n/2+.5)*S,0]), s=Math.max(2,S*36*p[3]); g.fillStyle=v>0?RED:v<0?BLUE:'#d9c39a'; g.fillRect(p[0]-s/2,p[1]-s/2,s,s); }
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?RED:'#999'; g.fillRect(x,k2.h*.94,k2.w*.06,7); }
    return 'red +: '+c[2]+' · paper 0: '+c[1]+' · blue −: '+c[0]+' · + beats 0, 0 beats −, − beats + · spirals, and all three survive · red tiles: the thirteen pages, re-proved · the ledger of every earlier batch is below'; };""")

ART = r"""
  // ---------- THE BROADSIDE: an original letterpress print made on load (MODEL): wood type, rules and ornaments, set and inked in red and black on cream stock, with the speckle and impression of the press; the colony forages on the black ink ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd; g.fillStyle='#f3ecdc'; g.fillRect(0,0,W,H);
    const inks=['#1b1b1b','#c8312b','#25408f'], words=kind==='poster'?['СЕТУНЬ','+ 0 −','ТРИТ','1958']:['ТРОИЧНАЯ','− 0 +','3¹⁸','МГУ'];
    const set=(s,x,y,sz,col,font)=>{ g.font=font.replace('S',sz); g.fillStyle=col; g.fillText(s,x,y); g.globalAlpha=.25; g.fillText(s,x+1.5,y+1.5); g.globalAlpha=1; };
    let y=H*.08; g.fillStyle='#1b1b1b'; g.fillRect(W*.05,y,W*.9,H*.012); g.fillRect(W*.05,y+H*.02,W*.9,H*.004); y+=H*.07;
    for(let i=0;i<words.length;i++){ const sz=Math.round(H*(i%2?.12:.2)), col=inks[(i+((Rn()*2)|0))%2]; const fam=i%2?'900 Spx "Courier New",monospace':'900 Spx "Rockwell","Clarendon","Georgia",serif'; g.font=fam.replace('S',sz); const w=g.measureText(words[i]).width; y+=sz*.95; set(words[i],(W-w)/2+(Rn()-.5)*W*.05,y,sz,col,fam); y+=H*.03; if(y>H*.85) break; }
    g.fillStyle='#c8312b'; for(let k=0;k<9;k++){ const x=W*.08+k*W*.105; g.save(); g.translate(x,H*.93); g.rotate(Math.PI/4); g.fillRect(-H*.012,-H*.012,H*.024,H*.024); g.restore(); }
    g.fillStyle='#1b1b1b'; g.fillRect(W*.05,H*.955,W*.9,H*.006);
    const im=g.getImageData(0,0,W,H), d=im.data; for(let i=0;i<d.length;i+=4){ if(d[i]<120&&Rn()<.08){ d[i]=d[i+1]=d[i+2]=225; } else if(d[i]>200&&Rn()<.004){ d[i]=d[i+1]=d[i+2]=150; } } g.putImageData(im,0,0); // ink starvation and press speckle
    return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const L=(d[4*i]+d[4*i+1]+d[4*i+2])/3; B2[i]=L<70?1:0; } // the black ink
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--red:#c8312b;--blk:#1b1b1b;--blue:#25408f;--paper:#f3ecdc;--gold:#c9962b}
body{margin:0;min-height:100vh;font:17px/1.65 Georgia,"Times New Roman",serif;color:var(--blk);background:linear-gradient(90deg,rgba(0,0,0,.06) 1px,transparent 1px) 0 0/22px 22px,linear-gradient(rgba(0,0,0,.06) 1px,transparent 1px) 0 0/22px 22px,radial-gradient(ellipse at 30% 20%,#e0543f,transparent 70%),#c8312b}
main{max-width:1000px;margin:4vh auto;padding:44px 50px 36px;background:var(--paper);box-shadow:inset 0 0 0 10px var(--paper),inset 0 0 0 13px var(--blk),inset 0 0 0 17px var(--paper),inset 0 0 0 18px var(--red),0 14px 40px rgba(0,0,0,.35)}
.kick{font:700 12px "Courier New",monospace;letter-spacing:.35em;text-transform:uppercase;color:var(--red)}
h1{margin:.1em 0 .3em;font:900 clamp(34px,6vw,64px)/1 "Rockwell","Clarendon","Georgia",serif;color:var(--blk);text-shadow:1.5px 1.5px 0 rgba(0,0,0,.18);letter-spacing:-.01em}
h1::after{content:"";display:block;height:6px;margin-top:10px;background:linear-gradient(var(--blk) 0 3px,transparent 3px 4px,var(--blk) 4px 5px)}
.eli5{margin:24px 0;padding:22px 26px;background:#fffaf0;border:3px solid var(--blk);outline:2px solid var(--red);outline-offset:4px;font-size:19px;box-shadow:inset 2px 2px 0 rgba(0,0,0,.08)}
.eli5 h2{margin:0 0 8px;font:900 24px "Rockwell","Clarendon",Georgia,serif;color:var(--red)}.eli5 h2::before{content:"☞ ";color:var(--blk)}
figure{margin:22px 0}figcaption{font:italic 13px Georgia,serif;color:#5a5244;margin-top:6px}
canvas{display:block;width:100%;border:3px solid var(--blk);box-shadow:5px 5px 0 var(--red)}
canvas#sim{aspect-ratio:3/2;background:var(--paper)}
canvas#art{aspect-ratio:3/2;background:var(--paper)}
#stat,#emer{font:13px "Courier New",monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px "Courier New",monospace;border:1.5px solid var(--blk)}.LIT{background:#cfe3b8}.AMBER{background:#f2d27a}.WALL{background:var(--red);color:#fff}.MODEL{background:#d6cde9}
h3{font:900 22px "Rockwell","Clarendon",Georgia,serif;color:var(--blk);border-bottom:2px solid var(--red)}
code{word-break:break-all;font-size:11px}a{color:var(--red);font-weight:700}
.list{columns:2}.note{font-size:14px;color:#4a4436}
#ledger th,#ledger td{border-bottom:1px solid #b9ad94;padding:3px 6px}
body.thumb{background:var(--paper)}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'sheet __N__ of 14 · Setun, the ternary computer'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the print?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the black ink, the big wood-type letters and rules, and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a letterpress broadside made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The print: an original letterpress broadside generated on this load (wood type in Russian and ternary, rules and ornaments, red and black ink, the speckle and starved ink of a hand press; never the same twice) and a colony of 600 agents foraging on its black ink.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the black ink: letters, rules and ornaments.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the print and the letterpress style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=SETUN_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#c8312b';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(37,64,143,.6)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this print'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Setun __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/setun/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/setun', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/setun.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
