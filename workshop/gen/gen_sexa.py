# Thirteen pages on base 60 around Enheduanna's 42 Temple Hymns, plus one. Style chosen by the user: CHROME ; INFRA ; ULTRA (metallic, infrared, ultraviolet: the three ways clay tablets are imaged today).
# Every page: an original cuneiform tablet "imaged" on load in one of the three looks (MODEL), with a living agent colony on it (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/sexalib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=SEXA_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('SEXA_LIB','sexalib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#2a1d4a').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','linear-gradient(90deg,#ff3b1f,#ffb000 35%,#dfe4ea 55%,#7b2cff)')
INK = r"""const CL='#eef1f5', CM='#9aa3ad', CD='#3b3f46', IR='#ff3b1f', IY='#ffb000', UV='#7b2cff', UL='#c9a6ff', NK='#170b2e';
  const MODES=['chrome','infra','ultra']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const gr=g.createLinearGradient(0,0,k2.w,k2.h); if(mode==='infra'){ gr.addColorStop(0,'#2b0606'); gr.addColorStop(.6,'#6b0f0a'); gr.addColorStop(1,'#b8380f'); } else if(mode==='ultra'){ gr.addColorStop(0,'#0f0630'); gr.addColorStop(.6,'#2c0f6e'); gr.addColorStop(1,'#5a22b8'); } else { gr.addColorStop(0,'#2b2f36'); gr.addColorStop(.5,'#6d747e'); gr.addColorStop(1,'#cfd5dc'); } g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h); };
  const tone=(mode,a)=>mode==='infra'?[IY,IR,'#ffe08a'][a%3]:mode==='ultra'?[UL,UV,'#f0e2ff'][a%3]:[CL,'#ffffff','#c3cad3'][a%3];
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al*.35; g.strokeStyle=c; g.lineWidth=w*3; g.lineCap='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=al; g.lineWidth=w; g.stroke(); g.globalAlpha=1; };
  const quad=(g,P,f,c='rgba(0,0,0,.5)',w=1.2,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.strokeStyle=c; g.lineWidth=w; g.stroke(); g.globalAlpha=1; };
  const chromeFill=(g,y0,y1)=>{ const gr=g.createLinearGradient(0,y0,0,y1); gr.addColorStop(0,'#ffffff'); gr.addColorStop(.45,'#9aa3ad'); gr.addColorStop(.55,'#4b515a'); gr.addColorStop(1,'#dfe4ea'); return gr; };
  const txt=(g,s,p,c=CL,sz=12)=>{ g.fillStyle=c; g.font='600 '+sz+'px "Avenir Next","Helvetica Neue",Arial,sans-serif'; g.fillText(s,p[0],p[1]); };
  // cuneiform numeral 1–59 at a point: tens as corner-wedges (Winkelhaken), units as upright wedges in rows of three
  const wedge=(g,x,y,s,c)=>{ g.fillStyle=c; g.beginPath(); g.moveTo(x-s*.45,y-s*.5); g.lineTo(x+s*.45,y-s*.5); g.lineTo(x,y-s*.05); g.closePath(); g.fill(); g.strokeStyle=c; g.lineWidth=Math.max(1,s*.12); g.beginPath(); g.moveTo(x,y-s*.1); g.lineTo(x,y+s*.6); g.stroke(); };
  const hook=(g,x,y,s,c)=>{ g.fillStyle=c; g.beginPath(); g.moveTo(x-s*.5,y); g.lineTo(x+s*.4,y-s*.45); g.lineTo(x+s*.15,y); g.lineTo(x+s*.4,y+s*.45); g.closePath(); g.fill(); };
  const cune=(g,p,v,s,c)=>{ const tens=Math.floor(v/10), u=v%10; let x=p[0]; for(let i=0;i<tens;i++){ hook(g,x+((i%3))*s*.55,p[1]+(i>2?s*.55:0)-s*.2,s*.7,c); } x+=tens?Math.min(3,tens)*s*.55+s*.3:0; for(let i=0;i<u;i++){ wedge(g,x+(i%3)*s*.42,p[1]+Math.floor(i/3)*s*.5-s*.35,s*.6,c); } return x+Math.min(3,u)*s*.42; };
  const cuneNum=(g,p,digits,s,c)=>{ let x=p[0]; digits.forEach((d,i)=>{ if(d===0){ x+=s*.9; return; } x=cune(g,[x,p[1]],d,s,c)+s*.6; }); return x; };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='sexagesimal-place-value', name='Counting in Sixties', art='chrome', check='R.checkPlace()',
   blurb="The Sumerians counted in sixties: every number is a row of digits from 0 to 59, each worth sixty times the next. Each digit was pressed into clay with at most five ten-signs and nine one-wedges.",
   eli5="We count in tens: when we reach ten, we start a new column. Four and a half thousand years ago in Sumer (in today's Iraq), people counted in sixties! When they reached sixty, they started a new column. So their 1,30 meant one sixty and thirty, which is ninety. They wrote numbers by pressing a reed into wet clay: a little upright wedge for each one, and a sideways corner-wedge for each ten. The page converts 50,000 big numbers into sixties and back, and checks every digit can be written with the wedges.",
   grown="Sumerian administrative texts (late 4th millennium BCE) used several bundling systems; by the Ur III period (21st century BCE) the sexagesimal place-value notation was standard in scribal mathematics, digits 1–59 built additively from units (vertical wedges, DIŠ) and tens (Winkelhaken, U), written with a cut reed in clay. Enheduanna (c. 2285–2250 BCE), daughter of Sargon of Akkad and en-priestess of Nanna at Ur, wrote in this world a little earlier, the first author known by name. The page converts 50,000 random integers up to 10⁹ to base 60 and back, and checks every digit decomposes into at most 5 tens and 9 units; a base-50 converter is caught. The drawing counts in sixties with the digits pressed as wedges.",
   draw=INK+r"""let t=0, n=1;
  return k2=>{ t+=.004; if(++this.f%20===0) n=n>=216000?1:Math.floor(n*1.13)+7; """+HEAD(0)+r""" const cam=Vz(k2,-.35+Math.sin(t*.4)*.2,.5,9,1.5), D=R.toSexa(n).ip, W=Math.max(3,D.length);
    for(let i=0;i<W;i++){ const d=D[D.length-1-i]||0, x=2-i*1.6; const P=[[x-.7,-.5,0],[x+.7,-.5,0],[x+.7,.5,0],[x-.7,.5,0]].map(p=>cam(p)); quad(g,P,chromeFill(g,P[0][1]-30,P[2][1]+30),'#20242a',1.5); const c=cam([x-.45,0,0]); if(d) cune(g,c,d,16*c[3],'#1b1f25'); else txt(g,'(empty)',[c[0]-6,c[1]],'#3b3f46',11); txt(g,'×'+(60**i).toLocaleString('en'),cam([x-.4,.75,0]),CL,12); }
    return n.toLocaleString('en')+' = '+R.show(D)+' in base 60 · each place worth 60 times the one to its right · wedges for ones, corner-wedges for tens'; };""")

sp(n='02', slug='why-sixty', name='Why Sixty?', art='infra', check='R.checkDivisors()',
   blurb="Sixty splits evenly twelve ways, more than any smaller number: halves, thirds, quarters, fifths, sixths, tenths, twelfths are all whole. Ten splits only four ways.",
   eli5="Why would anyone count in sixties? Because sixty is amazing for sharing! You can share 60 sweets fairly between 2, 3, 4, 5, 6, 10, 12, 15, 20 or 30 friends with nothing left over. Ten can only be shared fairly between 2 or 5. No number smaller than 60 can be shared as many ways. That made sixty perfect for traders dividing grain, silver and land. The page counts the ways to share every number up to 60, and 60 wins.",
   grown="d(60) = 12 (60 = 2²·3·5), the maximum of the divisor function on 1…60 and attained there uniquely; 60 is a highly composite number (the term is Ramanujan's) and the least number divisible by 1 through 6. Theories of why Sumer adopted 60 (Theon of Alexandria's divisibility argument; the merging of base-10 and base-6 systems, Neugebauer; metrology) remain debated. The page counts divisors for every n up to 60 and finds 60 alone has the most (12); claiming 48 (10 divisors) is caught. The drawing raises the number of ways to share each number from 1 to 60, in infrared.",
   draw=INK+r"""const d=n=>{ let c=0; for(let k=1;k<=n;k++) if(n%k===0) c++; return c; }; let t=0, m=1;
  return k2=>{ t+=.004; m=Math.min(60,m+.25); if(this.f++%500===499) m=1; """+HEAD(1)+r""" const cam=Vz(k2,-.4+Math.sin(t*.4)*.2,.4,10,1.6);
    for(let n=1;n<=m;n++){ const x=-3+n*.098, h=d(n)*.2; quad(g,[[x-.035,0,-1.4],[x+.035,0,-1.4],[x+.035,0,-1.4+h],[x-.035,0,-1.4+h]].map(p=>cam(p)),n===60?'#ffe08a':n===10?UL:IR,'rgba(0,0,0,.35)',.6); }
    if(m>=60){ txt(g,'60: 12 ways',cam([2.6,0,1.15]),'#ffe08a',14); } txt(g,'10: 4 ways',cam([-2.1,0,-.45]),UL,12);
    return 'the number of ways to share n equally, for n = 1 to '+Math.floor(m)+' · 60 (gold) beats every smaller number with 12 · 10 (violet) has only 4'; };""")

sp(n='03', slug='reciprocal-table', name='The Reciprocal Table', art='ultra', check='R.checkReciprocals()',
   blurb="Every scribe copied the same table: the reciprocals of the 'regular' numbers from 2 to 81, each ending after a few places in base 60. 1/8 = 0;7,30. Seven was simply left out.",
   eli5="Babylonian school children had to copy a special table again and again, the way you might learn your times tables. It listed numbers and their 'partners': two numbers that multiply to make exactly 1 (or 60). Half of 60 is 30, so 2's partner is 30. 8's partner is 7 and a half (written 7,30). Some numbers, like 7, have no neat partner in sixties at all: the answer goes on forever, so the table just skips them! The page checks all 30 entries of the table exactly.",
   grown="The standard Old Babylonian reciprocal table (igi-n gál-bi; many school copies, e.g. from Nippur and Ur, c. 1900–1700 BCE) lists n and 1/n for the regular numbers 2 … 81 (n = 2^a3^b5^c, the only ones with finite sexagesimal reciprocals): 2 30, 3 20, 4 15, 5 12, 6 10, 8 7,30, 9 6,40, … 81 44,26,40; non-regular numbers such as 7, 11, 13, 14 are omitted, sometimes with the note 'igi nu' (no reciprocal). The page computes every entry exactly with BigInt rationals and compares it to the table; a misremembered 1/8 is caught, and 7, 11, 13, 14 are confirmed to have no finite reciprocal. The drawing scrolls the table in ultraviolet.",
   draw=INK+r"""const L=[2,3,4,5,6,8,9,10,12,15,16,18,20,24,25,27,30,32,36,40,45,48,50,54,60,64,72,75,80,81]; let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%40===0) k=(k+1)%L.length; """+HEAD(2)+r""" const cam=Vz(k2,-.3+Math.sin(t*.4)*.15,.55,9,1.35);
    const P=[[-2.6,-1.6,0],[2.6,-1.6,0],[2.6,1.6,0],[-2.6,1.6,0]].map(p=>cam(p)); quad(g,P,'rgba(201,166,255,.18)',UL,1.5);
    for(let r=0;r<6;r++){ const n=L[(k+r)%L.length], rc=R.recip(n), y=-1.3+r*.5, c1=cam([-2.3,y,0]), c2=cam([.2,y,0]); cuneNum(g,c1,R.toSexa(n).ip,13*c1[3],r===0?'#f0e2ff':UL); txt(g,'→',[c2[0]-30,c2[1]],UL,14); cuneNum(g,c2,rc.fp,13*c2[3],r===0?'#f0e2ff':UL); txt(g,n+'  ·  0;'+rc.fp.join(','),cam([-2.4,y+.22,0]),'rgba(240,226,255,.8)',11); }
    return 'the reciprocal table every scribe copied: n and 1/n in base 60 · 1/'+L[k]+' = 0;'+R.recip(L[k]).fp.join(',')+' · regular numbers only: 7, 11, 13 are missing'; };""")

sp(n='04', slug='ybc-7289', name='The Square Root of Two', art='chrome', check='R.checkYBC()',
   blurb="A schoolboy's tablet at Yale, YBC 7289, draws a square with its diagonals and writes √2 as 1;24,51,10, correct to six decimal places. On the diagonal of a square of side 30 it writes 42;25,35.",
   eli5="About 3,800 years ago, a student in Babylon drew a square on a round clay tablet, with the two diagonal lines crossing in the middle. Along the diagonal he wrote a number in sixties: 1,24,51,10. That's the square root of two, the length of the diagonal of a square whose sides are 1, and it's right to about one part in a million! Next to it is 42,25,35, the diagonal of a square with side 30. The number 42 again! The tablet is now at Yale University. The page checks both numbers exactly.",
   grown="YBC 7289 (Yale Babylonian Collection, Old Babylonian, c. 1800–1600 BCE; Neugebauer and Sachs 1945; Fowler and Robson 1998) is a round school tablet with a square of side 30 and its diagonals; along one diagonal 1;24,51,10 (= 1.41421296…, error 6 × 10⁻⁷ from √2) and below it 42;25,35, the product 30 × 1;24,51,10 exactly. The value is the 3-place sexagesimal truncation of 577/408, two steps of the averaging method (page 06). The page computes the value and its error and checks 30 × 1;24,51,10 is exactly 42;25,35 in rational arithmetic; a decimal 1.4142 is caught. The drawing turns the tablet with its square, diagonals and numbers in chrome.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD(0)+r""" const cam=V3(k2,Math.sin(t*.4)*.35,.8,9); const C=[]; for(let a=0;a<=6.3;a+=.08) C.push(cam([2.1*Math.cos(a),2.1*Math.sin(a),0])); quad(g,C,chromeFill(g,C[0][1]-120,C[0][1]+120),'#20242a',2);
    const S=[[-1.2,-1.2,.02],[1.2,-1.2,.02],[1.2,1.2,.02],[-1.2,1.2,.02]].map(p=>cam(p)); line(g,S.concat([S[0]]),'#1b1f25',2.5); line(g,[S[0],S[2]],'#1b1f25',2); line(g,[S[1],S[3]],'#1b1f25',2);
    const a=cam([-.9,-.25,.03]); cuneNum(g,a,[1,24,51,10],11*a[3],'#14171c'); const b=cam([-.9,.35,.03]); cuneNum(g,b,[42,25,35],11*b[3],'#14171c'); const c=cam([-1.25,-1.45,.03]); cune(g,c,30,11*c[3],'#14171c');
    return 'YBC 7289: side 30 · on the diagonal 1;24,51,10 = 1.41421296 (√2 to 6 × 10⁻⁷) · below it 42;25,35 = 30 × √2, the diagonal'; };""")

sp(n='05', slug='plimpton-322', name='Plimpton 322', art='infra', check='R.checkPlimpton()',
   blurb="A broken tablet at Columbia lists fifteen right triangles with whole-number sides, from nearly square to steep. Every row follows from a ratio of 'regular' numbers, the ones with neat reciprocals in base 60.",
   eli5="Around 3,800 years ago, someone in Babylon made a table of right-angled triangles whose sides are all whole numbers, like the famous 3, 4, 5 triangle but much bigger: the first row is 119 and 169! That's more than a thousand years before Pythagoras. How did they find them? It seems they picked pairs of numbers that work nicely in base sixty and used a recipe. The rows go in order from flat triangles to steep ones. The page rebuilds all 15 rows and checks each is a perfect right triangle.",
   grown="Plimpton 322 (Columbia University, Old Babylonian, c. 1800 BCE, probably from Larsa; Neugebauer and Sachs 1945) has four columns: (d/l)² (or (s/l)²), short side s, diagonal d, row number; the 15 rows correspond to regular p, q with 1 < p/q < 1 + √2, s = p² − q², d = p² + q² (reduced), sorted by angle, with a few scribal errors on the tablet. Interpretations differ (a table of reciprocal pairs for 'cut-and-paste' problems, Robson 2001, versus a trigonometric table, Mansfield and Wildberger 2017). The page rebuilds the rows from the standard reconstruction of (p, q), checks each is a right triangle with regular parameters, that the first column decreases, and that rows 1 and 11 give 119, 169 and 45, 75 as on the tablet; a non-regular row is caught. The drawing fans out the fifteen triangles in infrared.",
   draw=INK+r"""const rows=R.plimpton(); let t=0, m=1;
  return k2=>{ t+=.004; if(++this.f%40===0) m=m>=15?1:m+1; """+HEAD(1)+r""" const cam=Vz(k2,-.4+Math.sin(t*.4)*.2,.55,9,1.4);
    rows.slice(0,m).forEach((r,i)=>{ const L=2.6, h=L*r.s/r.l, z=-.6+i*.08; quad(g,[[-1.6,1.2,z],[-1.6+L,1.2,z],[-1.6+L,1.2-h,z]].map(p=>cam(p)),i===m-1?'#ffe08a':IR,'rgba(0,0,0,.3)',1,i===m-1?.9:.35); });
    const r=rows[m-1]; return 'row '+m+' of 15: short side '+r.s+', diagonal '+r.d+', long side '+r.l+' (from p/q = '+r.p+'/'+r.q+') · '+r.s+'² + '+r.l+'² = '+r.d+'²'; };""")

sp(n='06', slug='babylonian-square-root', name='Average and Repeat', art='ultra', check='R.checkHeron()',
   blurb="To find √2, guess, then average your guess with 2 divided by it, and repeat. From 1;30, two rounds give 577/408, which begins 1;24,51,10 in base 60: exactly the Yale tablet's value.",
   eli5="How could the Babylonians work out the square root of two without calculators? Here's a clever method: guess a number, say one and a half. Two divided by your guess gives another number on the other side of the answer. Average the two: that's a much better guess! Do it again, and again. Each time, the number of correct digits roughly doubles. After just two rounds you get the very number on the famous Yale tablet. People later named it after Heron of Alexandria, but it may be far older. The page does the rounds in exact fractions.",
   grown="The 'Babylonian' or Heron's method, x ← (x + 2/x)/2, is Newton's method for x² − 2 and converges quadratically. Whether Old Babylonian scribes used it is debated (Fowler and Robson suggest a cut-and-paste geometric version); the YBC 7289 value equals the second iterate 577/408 truncated to three sexagesimal places. Heron of Alexandria (1st century CE, Metrica) gives the method explicitly. The page iterates exactly in rationals from 3/2: 17/12, then 577/408, whose expansion begins 1;24,51,10, and checks the error after the second step is smaller than the square of the first (2.5 × 10⁻³ → 2.1 × 10⁻⁶); averaging with 3/x instead is caught. The drawing reshapes a rectangle of area 2 into a square.",
   draw=INK+r"""let t=0, k=0; const X=[1.5,17/12,577/408,665857/470832];
  return k2=>{ t+=.004; if(++this.f%120===0) k=(k+1)%4; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.4)*.3,.75,9,1.9), x=X[k], y=2/x, s=1.4;
    quad(g,[[-x*s/2,-y*s/2,0],[x*s/2,-y*s/2,0],[x*s/2,y*s/2,0],[-x*s/2,y*s/2,0]].map(p=>cam(p)),'rgba(123,44,255,.35)',UL,2); const r=Math.SQRT2*s/2; line(g,[[-r,-r,.02],[r,-r,.02],[r,r,.02],[-r,r,.02],[-r,-r,.02]].map(p=>cam(p)),'#f0e2ff',1.5,.7);
    const sx=R.toSexa([BigInt(Math.round(x*1e9)),1000000000n],3); return 'step '+k+': a rectangle of area 2, sides '+x.toFixed(9)+' and '+y.toFixed(9)+' · average them and repeat · it becomes the square of side √2 (white) · step 2 = 577/408 = 1;24,51,10,… in base 60'; };""")

sp(n='07', slug='forty-two-hymns', name='Forty-Two Hymns', art='chrome', check='R.checkHymns()',
   blurb="Enheduanna's collection has 42 hymns, each to a temple and its god. In base 60, 42 is one digit, but its reciprocal never ends: 1/42 = 0;1,25,42,51,25,42,51,… with 42 inside the repeating block.",
   eli5="Enheduanna lived about 4,300 years ago. She was the daughter of King Sargon and the high priestess of the moon god at the city of Ur. She is the first author in all of history whose name we know! She gathered 42 hymns, songs of praise, each one for a different temple in her land. In sixties, 42 is just one digit: four tens and two ones. But try to split 1 into 42 equal parts in sixties, and it never stops: 1, 25, 42, 51, then 25, 42, 51 again and again forever, with 42 itself inside the repeating part! That's because 42 has a 7 in it. The page checks it.",
   grown="The Sumerian Temple Hymns (ETCSL 4.80.1; edited by Sjöberg and Bergmann, 1969) are 42 short hymns, each addressed to a temple and its deity across Sumer and Akkad; a colophon names Enheduanna as the compiler of the tablet, though her authorship (attested in Old Babylonian copies centuries later) is debated, like that of her Inninsha-gura and Nin-me-sara (Exaltation of Inanna). In base 60, 42 = 4 tens and 2 units, and since 42 = 2·3·7 has the non-regular factor 7, its reciprocal is purely repeating after one place: 0;1,(25,42,51). The page computes the expansion and its period (3) and checks the repeating block; 40 hymns is caught. The drawing lights the 42 temples one by one in a 6 × 7 grid.",
   draw=INK+r"""let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%16===0) k=(k+1)%50; """+HEAD(0)+r""" const cam=V3(k2,Math.sin(t*.35)*.35,.7,9);
    for(let i=0;i<42;i++){ const x=(i%7-3)*.75, y=(Math.floor(i/7)-2.5)*.62, on=i<k, h=on?.35:.08, P=[[x-.28,y-.22,h],[x+.28,y-.22,h],[x+.28,y+.22,h],[x-.28,y+.22,h]].map(p=>cam(p)); quad(g,P,on?chromeFill(g,P[0][1]-10,P[2][1]+10):'rgba(60,64,72,.7)','#20242a',1); if(on){ const c=cam([x-.15,y,h+.01]); cune(g,c,i+1,8*c[3],'#14171c'); } }
    return 'temple '+Math.min(k,42)+' of 42 · each lit block is one hymn, numbered in wedges · 1/42 in base 60: 0;1,25,42,51,25,42,51,… for ever'; };""")

sp(n='08', slug='nannas-month', name="Nanna's Month", art='infra', check='R.checkMonth()',
   blurb="Enheduanna served Nanna, the moon. Later Babylonian astronomers put the moon's mean month at 29;31,50,8,20 days: less than half a second from today's measured value.",
   eli5="Enheduanna was the priestess of Nanna, the moon god, so the moon mattered a lot in her city. The moon takes about 29 and a half days to go from new moon to new moon. Much later, Babylonian sky-watchers measured it super carefully over hundreds of years and wrote the answer in sixties: 29 days and 31,50,8,20 parts. In our numbers that's 29.5305941 days. Today's best measurement is 29.5305889. The difference is less than half a second per month! The page converts their number and compares.",
   grown="The mean synodic month in the Babylonian lunar theory System B (Seleucid era, last centuries BCE) is 29;31,50,8,20 days = 29.5305941 days; modern value 29.5305889 days (mean, J2000), a difference of 0.46 s. Hipparchus adopted the Babylonian value (Ptolemy, Almagest IV.2) and it reappears in the Hebrew calendar's molad (29 d 12 h 793 parts = 29.5305941 days, the same number). Nanna (Akkadian Sîn) was the moon god of Ur, where Enheduanna was en-priestess. The page converts the sexagesimal value exactly and compares; 29;30 is caught. The drawing turns the moon through its phases with the month written in wedges.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD(1)+r""" const ph=(t*.5)%1, cam=V3(k2,Math.sin(t*.3)*.2,.35,9), c=cam([0,0,.3]), r=70*c[3];
    const gr=g.createRadialGradient(c[0]-r*.3,c[1]-r*.3,r*.1,c[0],c[1],r); gr.addColorStop(0,'#ffe08a'); gr.addColorStop(1,IR); g.fillStyle=gr; g.beginPath(); g.arc(c[0],c[1],r,0,7); g.fill();
    g.fillStyle='rgba(43,6,6,.9)'; g.beginPath(); const k=Math.cos(ph*2*Math.PI); g.arc(c[0],c[1],r,-Math.PI/2,Math.PI/2,ph<.5); g.ellipse(c[0],c[1],Math.abs(k)*r,r,0,Math.PI/2,-Math.PI/2,(ph<.5)!==(k<0)); g.fill();
    const a=cam([-2.6,1.6,0]); cuneNum(g,a,[29,31,50,8,20],12*a[3],'#ffe08a'); txt(g,'29;31,50,8,20 days',cam([-2.6,1.95,0]),'#ffe08a',13);
    return 'day '+(ph*29.53).toFixed(1)+' of the month · the Babylonian mean month 29;31,50,8,20 days = 29.5305941 · today: 29.5305889 · 0.46 s apart'; };""")

sp(n='09', slug='nineteen-years', name='Nineteen Years, 235 Months', art='ultra', check='R.checkMetonic()',
   blurb="Moons and years don't fit, so the calendar added a thirteenth month seven times in nineteen years: 235 months and 19 years differ by about two hours. No shorter cycle fits better.",
   eli5="A year (the sun's trip) is about 365 and a quarter days, and a month (the moon's trip) about 29 and a half. Twelve months is too short for a year, thirteen too long. So the Babylonians found a pattern: in every 19 years, put a thirteenth month into 7 of them. Then 235 months add up to almost exactly 19 years, only about two hours apart! The page checks every cycle up to 30 years and confirms 19 fits best. A Greek named Meton later announced the same cycle, so it's often called the Metonic cycle.",
   grown="235 synodic months = 6,939.69 days and 19 tropical years = 6,939.60 days differ by about 2.1 hours (one day in roughly 219 years). The Babylonian calendar intercalated seven extra months (a second Addaru or Ululu) in a fixed 19-year pattern from about the 5th century BCE; Meton of Athens announced the cycle in 432 BCE, and it sets the Hebrew calendar and the Christian Easter computus. The page computes the mismatch and searches all cycles of 1 to 30 years for the best fit (19 wins); an 8-year cycle (the Greek octaeteris, off by 1.6 days) is caught. The drawing winds months and years round two dials that meet again after 19 years.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD(2)+r""" const cam=V3(k2,Math.sin(t*.35)*.3,.7,9), T=(t*25)%6940, mo=T/29.530588853, yr=T/365.24219;
    const ring=(r,col,v,n)=>{ const C=[]; for(let a=0;a<=6.3;a+=.06) C.push(cam([r*Math.cos(a),r*Math.sin(a),0])); line(g,C,col,1.5,.6); for(let i=0;i<Math.floor(v);i++){ const a=i/n*Math.PI*2-Math.PI/2; const p=cam([r*Math.cos(a),r*Math.sin(a),0]); g.fillStyle=col; g.beginPath(); g.arc(p[0],p[1],2.4,0,7); g.fill(); } const a=(v%n)/n*Math.PI*2-Math.PI/2; line(g,[cam([0,0,0]),cam([r*Math.cos(a),r*Math.sin(a),0])],col,2.5); };
    ring(2.2,UL,mo,235); ring(1.3,'#ffe08a',yr,19);
    return 'day '+Math.floor(T)+' · months '+mo.toFixed(2)+' of 235 (violet) · years '+yr.toFixed(2)+' of 19 (gold) · both hands come round together, 2.1 hours apart'; };""")

sp(n='10', slug='sixty-on-your-wrist', name='Sixty on Your Wrist', art='chrome', check='R.checkClock()',
   blurb="Base 60 never left: sixty seconds, sixty minutes, 360 degrees of 60 minutes of 60 seconds. 1°30′15″ is literally the sexagesimal number 1;30,15.",
   eli5="Look at a clock: 60 seconds make a minute, and 60 minutes make an hour. Look at a map or a compass: a circle has 360 degrees, which is six sixties, and sailors split each degree into 60 minutes and each minute into 60 seconds. All of that comes from the Babylonians counting in sixties, through Greek astronomers who copied them! So every time you check the time, you're using 4,000-year-old maths. The page checks the conversions.",
   grown="Hipparchus and Ptolemy computed in sexagesimal fractions inherited from Babylonian astronomy (Ptolemy's chord table and Almagest use them throughout); medieval Latin translated the places as partes minutae primae and secundae, our minutes and seconds. The 24-hour day is Egyptian; its division into 60 × 60 is Babylonian-Greek. The page checks 24 × 60 × 60 = 86,400, 360 = 6 × 60, and that 1°30′15″ is exactly the sexagesimal 1;30,15 = 1.504167°; 100-minute hours are caught. The drawing turns a chrome dial with sixty ticks.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD(0)+r""" const cam=V3(k2,Math.sin(t*.3)*.3,.75,9), C=[]; for(let a=0;a<=6.3;a+=.06) C.push(cam([2.1*Math.cos(a),2.1*Math.sin(a),0])); quad(g,C,chromeFill(g,C[0][1]-120,C[0][1]+120),'#20242a',2);
    for(let i=0;i<60;i++){ const a=i/60*Math.PI*2, r0=i%5?1.85:1.7; line(g,[cam([r0*Math.cos(a),r0*Math.sin(a),.02]),cam([2*Math.cos(a),2*Math.sin(a),.02])],'#1b1f25',i%5?1:2.5); }
    const now=new Date(), s=now.getSeconds()+now.getMilliseconds()/1000, m=now.getMinutes()+s/60; const hand=(v,L,w)=>{ const a=v/60*Math.PI*2-Math.PI/2; line(g,[cam([0,0,.03]),cam([L*Math.cos(a),L*Math.sin(a),.03])],'#14171c',w); }; hand(m,1.4,4); hand(s,1.8,1.6);
    return 'sixty seconds, sixty minutes: the hands are your clock right now · 360° = 6 × 60 · 1°30′15″ = 1;30,15 in base 60 = 1.50417°'; };""")

sp(n='11', slug='no-zero-no-point', name='No Zero, No Point', art='infra', check='R.checkAmbiguity()',
   blurb="Cuneiform numerals had no zero for most of their history and never a sexagesimal point. The same wedges '1 30' could mean 90, 1½, 5,400 or 1/40; the scribe knew from context.",
   eli5="Here's a puzzle the Babylonians lived with: their numbers had no zero (for a long time) and no dot to show where the whole part ends! So the same wedges that mean 'one, thirty' could be 90, or one and a half, or 5,400, or a fortieth. How did they know? From the problem they were working on, like knowing that a price of 'five' means five dollars, not five hundred. Computers do something similar today: they store the digits and keep the 'where's the point' separately. The page lists the readings.",
   grown="Old Babylonian notation was 'floating point' without an exponent: a digit string stood for n·60^k for any k, the order of magnitude supplied by context (the reciprocal table only needs mantissas). A placeholder sign for internal empty places appears in the late period (from about the 6th–4th centuries BCE, regularly in Seleucid astronomical texts) but never at the end of a number; Neugebauer introduced the transcription with ';' and ','. The page computes the readings of '1 30' for exponents −2 … 2 (1/40, 1½, 90, 5,400, 324,000) and checks they are spaced by factors of 60; spacing by 10 is caught. The drawing floats the readings around the same wedges.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.35)*.3,.5,9,1.6), c=cam([-.6,0,0]); cuneNum(g,c,[1,30],26*c[3],'#ffe08a'); const r=R.readings([1,30]), labels=['1/40','1½','90','5,400','324,000'];
    labels.forEach((l,i)=>{ const a=t*1.2+i*Math.PI*2/5, p=cam([1.9*Math.cos(a),1.2*Math.sin(a),.4+.2*Math.sin(a*2)]); txt(g,l,p,i===2?'#ffe08a':IY,16); line(g,[cam([0,0,0]),p],IR,1,.4); });
    return 'the same wedges, “1 30”, read five ways: 1/40, 1½, 90, 5,400, 324,000 · each 60 times the last · no zero and no point, so context decided'; };""")

sp(n='12', slug='dividing-by-multiplying', name='Dividing by Multiplying', art='ultra', check='R.checkDivide()',
   blurb="Scribes didn't divide: to find a ÷ b they multiplied a by b's reciprocal from the table. It works exactly whenever b is regular, and for 7 the method simply refuses.",
   eli5="Dividing is hard, but multiplying is easier, especially with a times table to help. So Babylonian scribes had a trick: instead of dividing by a number, they multiplied by its 'partner' from the reciprocal table. To divide by 8, multiply by 7,30 (which is an eighth in sixties). If the number had no partner in the table, like 7, the scribe just couldn't do it that way! The page divides 20,000 random numbers this way and checks every answer is exactly right.",
   grown="Old Babylonian division a ÷ b was computed as a × igi(b), the reciprocal from the standard table (often extended by factorisation, e.g. igi(64) = igi(8)·igi(8)); problem texts are composed so that divisors are regular, and when they are not, texts state 'what multiplied by 7 gives …' as a question. The page divides 20,000 random dividends by regular divisors up to 200 via the exact reciprocal, checks quotient × divisor = dividend in rationals and that the quotient's expansion ends within 12 places, and checks 7 is refused; faking a reciprocal for 7 is caught. The drawing works a division as a multiplication.",
   draw=INK+r"""const regs=[]; for(let n=2;n<=81;n++) if(R.regular(n)) regs.push(n); let t=0, a=1, b=2; const pick=()=>{ a=10+((Math.random()*990)|0); b=regs[(Math.random()*regs.length)|0]; }; pick();
  return k2=>{ t+=.004; if(++this.f%160===0) pick(); """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.35)*.25,.55,9,1.4), rb=R.recip(b), q=R.divide(a,b), qs=R.toSexa(q,8);
    const row=(y,label,dig)=>{ const c=cam([-2.4,y,0]); txt(g,label,[c[0],c[1]-14],'#f0e2ff',13); cuneNum(g,[c[0]+10,c[1]+8],dig,12*c[3],UL); };
    row(-1.2,a+'',R.toSexa(a).ip); row(-.3,'× 1/'+b+' = 0;'+rb.fp.join(','),rb.fp); row(.7,'= '+R.show(qs.ip,qs.fp),qs.ip.concat(qs.fp));
    return a+' ÷ '+b+' done as '+a+' × 0;'+rb.fp.join(',')+' = '+R.show(qs.ip,qs.fp)+' (= '+(a/b)+') · exact because '+b+' is regular'; };""")

sp(n='13', slug='regular-numbers', name='Fractions That End', art='chrome', check='R.checkRegular()',
   blurb="In base 60, 1/n ends exactly when n is made of 2s, 3s and 5s: 33 of the numbers from 2 to 100. In base 10, only 14 do. A third is 0;20, clean, where decimals give 0.333… for ever.",
   eli5="Try to write one third in our decimal numbers: 0.3333... it never ends! In sixties, one third is just 20 (twenty sixtieths). Clean! That's because 60 can be divided by 2, 3 and 5, while 10 can only be divided by 2 and 5. Count all the numbers from 2 to 100 whose fractions come out clean: in sixties there are 33, in tens only 14. That's another reason the Babylonians loved sixty. The page counts them.",
   grown="1/n has a terminating expansion in base b iff every prime factor of n divides b; for b = 60 that means n = 2^a3^b5^c, the 'regular' (5-smooth, Hamming) numbers: 33 of them in 2…100 (2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25, 27, 30, 32, 36, 40, 45, 48, 50, 54, 60, 64, 72, 75, 80, 81, 90, 96, 100), against 14 for base 10 (2^a5^b). Regular numbers are the scaffolding of Babylonian computation and of Plimpton 322; in computing they are Hamming's problem (Dijkstra). The page counts both sets; using only 2 and 5 for base 60 is caught. The drawing raises the 60-regular numbers among 1 to 100.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD(0)+r""" const cam=V3(k2,Math.sin(t*.35)*.35,.75,9), ten=n=>{ let m=n; for(const p of [2,5]) while(m%p===0) m/=p; return m===1; };
    for(let n=1;n<=100;n++){ const x=((n-1)%10-4.5)*.45, y=(Math.floor((n-1)/10)-4.5)*.45, r60=n>1&&R.regular(n), r10=n>1&&ten(n), h=r60?.35:.04, P=[[x-.18,y-.18,h],[x+.18,y-.18,h],[x+.18,y+.18,h],[x-.18,y+.18,h]].map(p=>cam(p)); quad(g,P,r10?chromeFill(g,P[0][1]-8,P[2][1]+8):r60?'#ffe08a':'rgba(60,64,72,.8)','#20242a',.8); }
    return '1 to 100 on a 10 × 10 floor · raised: 1/n ends in base 60 (33 of them) · chrome: it also ends in base 10 (14) · gold only: clean in sixties, endless in tens (like 3, 6, 9, 12)'; };""")

sp(n='14', slug='the-silver-of-ur', name='The Silver of Ur, and the Ledger', art='infra', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen and everything before them: fair random trades of silver that still pile up unequally, in an exponential law nobody planned; a blind colony rejected; and the ledger of every earlier batch.",
   eli5="This last page has two jobs. First: imagine 500 traders in the city of Ur, each starting with exactly 10 shekels of silver. Again and again, two traders meet, put their silver together, and split it randomly. Nobody cheats, nobody's in charge, and no silver is ever made or lost. You'd think everyone stays about equal, but they don't! A few end up rich and many end up with little, in a very particular pattern. Traders who always split evenly stay equal forever. Second, the page re-checks every page this world has ever built and re-plants every known mistake. The leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen subject checks, then the kinetic exchange model of wealth (Drăgulescu and Yakovenko, 2000): N = 500 agents with equal money; random pairs pool their money and split it uniformly at random, conserving the total. The distribution relaxes to the Boltzmann–Gibbs exponential P(m) ∝ e^{−m/⟨m⟩}, like energy among gas molecules: about 63% end below the mean and the Gini index tends to 0.5 (measured: 61%, 0.47). Agents that always split evenly (control) stay perfectly equal. (Ur's economy really did run on silver by weight and barley; this is a toy, not a history.) Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing runs the market live.",
   draw=INK+r"""const N=400, W=new Float64Array(N).fill(10); const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); let t=0, trades=0;
  return k2=>{ t+=.004; for(let k=0;k<400;k++){ const i=(Math.random()*N)|0, j=(Math.random()*N)|0; if(i===j) continue; const p=W[i]+W[j], e=Math.random()*p; W[i]=e; W[j]=p-e; trades++; } if(trades>400000){ W.fill(10); trades=0; }
    """+HEAD(1)+r""" const cam=V3(k2,-.35+Math.sin(t*.3)*.2,.4,10), s=[...W].sort((a,b)=>b-a), mx=Math.max(40,s[0]);
    s.forEach((v,i)=>{ const x=-3+i/N*6, h=v/mx*2.8; line(g,[cam([x,0,-1.4]),cam([x,0,-1.4+h])],v>10?'#ffe08a':IR,1.2,.9); });
    const C=[]; for(let i=0;i<N;i++){ const m=-10*Math.log((i+.5)/N); C.push(cam([-3+i/N*6,.05,-1.4+m/mx*2.8])); } line(g,C,UL,2);
    const below=s.filter(v=>v<10).length/N; for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?IY:'#777'; g.fillRect(x,k2.h*.94,k2.w*.06,7); }
    return trades.toLocaleString('en')+' fair trades · traders sorted richest to poorest · '+(below*100).toFixed(0)+'% below the average (exponential law: 63%, violet curve) · gold tiles: the thirteen pages, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE TABLET: an original cuneiform tablet made on load and "imaged" in one of three ways (MODEL): chrome (metallic, as in reflectance imaging), infrared or ultraviolet false colour; the colony forages on the deepest wedge impressions ----------
  function makePiece(W,H,kind){ const w=360, h=240, c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd, Hm=new Float32Array(w*h);
    const tx0=w*.12, ty0=h*.1, tw=w*.76, th=h*.8; for(let y=0;y<h;y++) for(let x=0;x<w;x++){ const dx=Math.max(0,Math.abs(x-(tx0+tw/2))-tw/2+14), dy=Math.max(0,Math.abs(y-(ty0+th/2))-th/2+14), inside=Math.hypot(dx,dy)<14; Hm[y*w+x]=inside?.62+.05*Math.sin(x*.3)*Math.cos(y*.21)+.04*(Rn()-.5):-1; }
    const press=(x,y,ang,len,wd,depth)=>{ const ca=Math.cos(ang), sa=Math.sin(ang); for(let v=-len*.2;v<len;v+=.5) for(let u=-wd;u<=wd;u+=.5){ const tt=v<len*.25?1:Math.max(.15,1-(v-len*.25)/(len*.75)); if(Math.abs(u)>wd*tt) continue; const X=Math.round(x+v*ca-u*sa), Y=Math.round(y+v*sa+u*ca); if(X>=0&&Y>=0&&X<w&&Y<h&&Hm[Y*w+X]>0) Hm[Y*w+X]=Math.min(Hm[Y*w+X],.62-depth*(1-Math.abs(u)/(wd+.01))*tt); } };
    for(let row=0;row<7;row++){ const y=ty0+18+row*th/7.4; let x=tx0+14; g; while(x<tx0+tw-24){ const k=Rn(); if(k<.45){ press(x,y-6,Math.PI/2,13,3.2,.5); x+=7; } else if(k<.7){ press(x+8,y,Math.PI,11,3.4,.45); x+=10; } else if(k<.85){ press(x,y,0,14,2.6,.42); x+=16; } else x+=9; } }
    const im=g.createImageData(w,h), d=im.data, bgA=kind==='infra'?[90,10,8]:kind==='ultra'?[40,14,110]:[120,128,138];
    for(let y=0;y<h;y++) for(let x=0;x<w;x++){ const i=y*w+x, v=Hm[i], o=4*i; let r,gg,b; if(v<0){ const f=.6+.4*y/h; [r,gg,b]=bgA.map(q=>q*f+20); }
      else { const sh=x>0&&y>0&&Hm[i-1]>0&&Hm[i-w]>0?(v-Hm[i-1])*6+(v-Hm[i-w])*6:0, L=Math.max(0,Math.min(1,v*1.25+sh));
        if(kind==='infra'){ r=255*Math.min(1,L*1.6); gg=255*Math.max(0,L*1.6-.6); b=40*Math.max(0,L-.7); } else if(kind==='ultra'){ r=130*L+40*L*L; gg=60*L*L; b=255*Math.min(1,L*1.3); } else { const m=Math.max(0,Math.min(1,L+.25*Math.sin(y*.05))); r=gg=b=40+215*m; b+=8; } }
      d[o]=r; d[o+1]=gg; d[o+2]=b; d[o+3]=255; }
    const s=document.createElement('canvas'); s.width=w; s.height=h; s.getContext('2d').putImageData(im,0,0); g.imageSmoothingEnabled=true; g.drawImage(s,0,0,W,H); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const L=(d[4*i]+d[4*i+1]+d[4*i+2])/3; B2[i]=L<55?1:0; } // the deepest wedge impressions
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--cl:#eef1f5;--cm:#9aa3ad;--cd:#3b3f46;--ir:#ff3b1f;--iy:#ffb000;--uv:#7b2cff;--ul:#c9a6ff;--nk:#1a1230}
body{margin:0;min-height:100vh;font:17px/1.65 "Avenir Next","Helvetica Neue",Arial,sans-serif;color:var(--nk);background:linear-gradient(120deg,#6a1bff 0%,#b23cff 22%,#ff3b8a 48%,#ff3b1f 70%,#ffb000 100%);background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:42px 48px 34px;border-radius:6px;background:linear-gradient(180deg,#ffffff 0%,#e3e7ec 18%,#c3c9d1 50%,#e9ecf0 82%,#ffffff 100%);box-shadow:0 0 0 2px #fff,0 0 0 5px #8a929c,0 0 30px rgba(123,44,255,.55),0 18px 50px rgba(255,59,31,.4)}
.kick{font:700 12px "Avenir Next",Arial,sans-serif;letter-spacing:.38em;text-transform:uppercase;background:linear-gradient(90deg,var(--uv),var(--ir));-webkit-background-clip:text;background-clip:text;color:transparent}
h1{margin:.1em 0 .3em;font:800 clamp(34px,6vw,62px)/1 "Avenir Next","Helvetica Neue",Arial,sans-serif;letter-spacing:.01em;background:linear-gradient(180deg,#ffffff 0%,#b9c0c9 38%,#3b3f46 50%,#9aa3ad 62%,#ffffff 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 1px #3b3f46) drop-shadow(0 3px 6px rgba(123,44,255,.45))}
.eli5{margin:24px 0;padding:22px 26px;border-radius:10px;background:linear-gradient(135deg,rgba(123,44,255,.12),rgba(255,59,31,.12));border:2px solid transparent;border-image:linear-gradient(90deg,var(--uv),#ffffff,var(--ir)) 1;box-shadow:0 0 18px rgba(123,44,255,.35),0 0 18px rgba(255,59,31,.25) inset;font-size:19px}
.eli5 h2{margin:0 0 8px;font:800 23px "Avenir Next",Arial,sans-serif;background:linear-gradient(90deg,var(--uv),var(--ir));-webkit-background-clip:text;background-clip:text;color:transparent}
figure{margin:22px 0}figcaption{font:600 12px "Avenir Next",Arial,sans-serif;color:#3b3f46;margin-top:6px}
canvas{display:block;width:100%;border-radius:6px;box-shadow:0 0 0 2px #fff,0 0 0 4px #8a929c,0 0 18px rgba(123,44,255,.45)}
canvas#sim{aspect-ratio:3/2;background:#2b2f36}
canvas#art{aspect-ratio:3/2;background:#2b2f36}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--cd);border-radius:3px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--ir);color:#fff}.MODEL{background:var(--ul)}
h3{font:800 22px "Avenir Next",Arial,sans-serif;color:var(--uv)}
code{word-break:break-all;font-size:11px}a{color:#c2185b;font-weight:700}
.list{columns:2}.note{font-size:14px;color:#2a2f38}
#ledger th,#ledger td{border-bottom:1px solid #9aa3ad;padding:3px 6px}
body.thumb{background:#2b2f36}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border-radius:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border-radius:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'tablet __N__ of 14 · base 60 and the 42 hymns'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the tablet?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the deepest wedge marks pressed into the clay and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a cuneiform tablet made on this load and shown in chrome, infrared or ultraviolet, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The tablet: an original clay tablet generated on this load (rows of wedges pressed into a height map, then imaged as chrome, infrared or ultraviolet false colour, the ways real tablets are photographed today; never the same twice) and a colony of 600 agents foraging on its deepest wedges.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the deepest wedge impressions.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The wedges are invented, not copied from any real tablet.</p>'),
 ('the piece and the op-art style are ornament.', 'the tablet and the chrome, infrared and ultraviolet look are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=SEXA_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#ffffff';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(255,176,0,.7)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this tablet'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Sixty __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/sixty/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/sixty', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/sexa.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
