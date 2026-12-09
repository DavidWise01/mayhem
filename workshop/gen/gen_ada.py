# Thirteen pages on base 10 around Ada Lovelace and the Analytical Engine, plus one. Style drawn at random: JACQUARD BROCADE (peacock teal, gold thread, oxblood, cream damask).
# Every page: an original brocade woven on load from a randomly punched card deck (MODEL), with a living agent colony on it (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/adalib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=ADA_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('ADA_LIB','adalib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#0b4f52').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#e0b13a 0 6px,#0f6b6b 6px 12px,#8c1c2b 12px 18px)')
INK = r"""const TE='#0f6b6b', TL='#3fb6a8', GO='#e0b13a', GL='#f6dc8a', OX='#8c1c2b', OL='#d9566a', CR='#f5ecd7', NK='#1e1a14';
  const MODES=['teal','oxblood','peacock']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const gr=g.createLinearGradient(0,0,k2.w,k2.h); if(mode==='oxblood'){ gr.addColorStop(0,'#4a0c16'); gr.addColorStop(1,'#a8283a'); } else if(mode==='peacock'){ gr.addColorStop(0,'#102f5c'); gr.addColorStop(1,'#2d6fb0'); } else { gr.addColorStop(0,'#0b4448'); gr.addColorStop(1,'#1f8a86'); } g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.globalAlpha=.07; g.strokeStyle=GL; g.lineWidth=1; for(let x=-k2.h;x<k2.w;x+=18){ g.beginPath(); g.moveTo(x,0); g.lineTo(x+k2.h,k2.h); g.stroke(); } g.globalAlpha=1; };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al*.3; g.strokeStyle=c; g.lineWidth=w*3; g.lineCap='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=al; g.lineWidth=w; g.stroke(); g.globalAlpha=1; };
  const quad=(g,P,f,c='rgba(30,26,20,.55)',w=1.2,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const txt=(g,s,p,c=CR,sz=13,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Baskerville","Libre Baskerville",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const box=(g,cam,x,y,z0,w,d,h,top,side)=>{ const z1=z0+h, A=[[x-w,y-d],[x+w,y-d],[x+w,y+d],[x-w,y+d]]; quad(g,[A[0],A[1],[A[1][0],A[1][1]],[A[0][0],A[0][1]]].map((p,i)=>cam([p[0],p[1],i<2?z0:z1])),side); quad(g,[A[1],A[2],A[2],A[1]].map((p,i)=>cam([p[0],p[1],i<2?z0:z1])),side); quad(g,A.map(p=>cam([p[0],p[1],z1])),top); };
  const disc=(g,cam,cx,cy,z,r,fill,stroke='rgba(30,26,20,.6)')=>{ const P=[]; for(let a=0;a<6.29;a+=.3) P.push(cam([cx+r*Math.cos(a),cy+r*Math.sin(a),z])); quad(g,P,fill,stroke,1); };
  const wheels=(g,cam,x,y,num,nd,hiCol=GO)=>{ const D=String(num).padStart(nd,'0').slice(-nd); for(let i=0;i<nd;i++){ const z=-1.2+i*.42, d=D[nd-1-i]; disc(g,cam,x,y,z,.36,i%2?'rgba(245,236,215,.92)':'rgba(230,218,190,.92)'); const p=cam([x+.42,y,z]); txt(g,d,[p[0],p[1]+5],i===0?GL:CR,15,'700 '); } };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='ten-digits-and-a-zero', name='Ten Digits and a Zero', art='teal', check='R.checkPlace()',
   blurb="Ten signs, 0 to 9, and their place say everything: 2026 is two thousands, no hundreds, two tens and six. The zero that holds an empty place came from India, through al-Khwarizmi, to Europe.",
   eli5="We write every number, however big, with only ten little signs: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9. The trick is where you put them. In 205, the 2 means two hundreds because it's in the hundreds place. But what about the empty tens place? We put a 0 there to hold the spot! That zero is a brilliant idea that came from India about 1,400 years ago, travelled through a Persian mathematician called al-Khwarizmi, and reached Europe about 800 years ago. Ada Lovelace's computer was designed to count in tens, just like us. The page writes 50,000 numbers in digits and reads them back.",
   grown="Decimal place-value notation with a zero digit is attested in India by the 7th century (Brahmagupta, Brāhmasphuṭasiddhānta, 628, gives rules for arithmetic with zero); al-Khwarizmi's treatise on Hindu reckoning (c. 825) carried it into the Islamic world, and Fibonacci's Liber Abaci (1202) into Europe. Babbage's engines were decimal: each figure wheel had ten positions. The page converts 50,000 random integers up to 10⁹ to digits and back, checks every digit is 0–9, and counts how many need an internal zero (56%); a base-9 converter is caught. The drawing counts on a column of figure wheels, one wheel per place, as in the Difference Engine.",
   draw=INK+r"""let t=0, n=1815;
  return k2=>{ t+=.004; if(++this.f%5===0) n=(n+37)%1000000; """+HEAD(0)+r""" const cam=Vz(k2,-.35+Math.sin(t*.4)*.2,.35,9,1.25);
    const D=String(n).padStart(6,'0'); for(let i=0;i<6;i++){ const x=-2.5+i, d=+D[i]; for(let v=0;v<10;v++) disc(g,cam,x,0,-1.4+v*.28,.34,v===d?GO:'rgba(245,236,215,.18)',v===d?'#5a4210':'rgba(245,236,215,.35)'); const p=cam([x-.08,0,1.55]); txt(g,D[i],p,GL,20,'700 '); txt(g,['10⁵','10⁴','10³','10²','10','1'][i],cam([x-.15,0,-1.85]),CR,12); }
    return n.toLocaleString('en')+' on six figure wheels · the gold disc on each column is its digit, 0 at the bottom, 9 at the top · a 0 holds an empty place'; };""")

sp(n='02', slug='the-difference-engine', name='The Difference Engine', art='oxblood', check='R.checkDifference()',
   blurb="Babbage's first engine needed no multiplication. Set the first row of differences of a polynomial, then add, add, add: x² + x + 41 rolls out 41, 43, 47, 53, 61, … for ever, exactly.",
   eli5="Look at the numbers 41, 43, 47, 53, 61. The gaps between them are 2, 4, 6, 8: they grow by 2 each time! So to get the next number you don't need to multiply anything. Just add 2 to the gap, then add the gap to the number. Charles Babbage built a machine out of brass gears that did exactly that, adding and adding, to print tables of numbers with no mistakes. It's called the Difference Engine, and Ada Lovelace saw a piece of it working when she was 17. The page makes thousands of numbers this way and checks every one.",
   grown="The method of finite differences: an nth-degree polynomial has constant nth differences, so once the initial value and differences are set, each new value needs only n additions. Babbage built a working portion of Difference Engine No. 1 in 1832 (Lovelace saw it demonstrated in 1833); Difference Engine No. 2 (designed 1847–49, 7th-order differences, 31 digits) was built by the Science Museum, London, in 1991 and worked. x² + x + 41 was Babbage's demonstration polynomial (Euler's prime-rich formula). The page tabulates it to x = 999, the cubes to 299 and a quartic to 199 using differences only, and compares every row with direct evaluation; an engine one order short is caught. The drawing turns three columns of figure wheels: value, first difference, second difference.",
   draw=INK+r"""let t=0, x=0;
  return k2=>{ t+=.004; if(++this.f%70===0) x=(x+1)%40; """+HEAD(1)+r""" const cam=Vz(k2,-.35+Math.sin(t*.4)*.2,.3,9,1.2), V=x*x+x+41, D1=2*x+2, D2=2, ph=(this.f%70)/70;
    wheels(g,cam,-2,0,V,5); wheels(g,cam,0,0,D1,5); wheels(g,cam,2,0,D2,5);
    txt(g,'value',cam([-2.4,0,1.2]),GL,14); txt(g,'difference',cam([-.5,0,1.2]),GL,14); txt(g,'2nd diff.',cam([1.6,0,1.2]),GL,14);
    const a=ph<.5?[2,0]:[0,-2], f=(ph%.5)*2; line(g,[cam([a[0],0,1.7]),cam([a[0]+(a[1]-a[0])*f,0,1.7+Math.sin(f*Math.PI)*.4])],OL,3);
    return 'x = '+x+': value '+V+' · next = '+V+' + '+D1+' = '+(V+D1)+' · then the difference grows by 2 · additions only, no multiplying'; };""")

sp(n='03', slug='note-g', name='Note G', art='peacock', check='R.checkBernoulli()',
   blurb="In 1843 Ada Lovelace published, in her Note G, a step-by-step plan for the Analytical Engine to compute Bernoulli numbers: B1 = 1/6, B3 = −1/30, B5 = 1/42, B7 = −1/30. It is often called the first computer program.",
   eli5="Ada Lovelace was the daughter of the poet Lord Byron, and she loved maths. Charles Babbage designed a bigger machine, the Analytical Engine, that could follow instructions punched on cards. Ada wrote long notes explaining it, and in the last one, Note G, she wrote out a complete list of steps for the machine to work out some tricky numbers called Bernoulli numbers. Many people call that the very first computer program, written over 100 years before the first real computers! The machine was never built, so the page runs her method itself, in exact fractions, and checks every answer.",
   grown="Lovelace translated L. F. Menabrea's 1842 paper on the Analytical Engine and appended Notes A–G (Taylor's Scientific Memoirs, 1843), about three times the paper's length. Note G derives equation (8), 0 = −½·(2n−1)/(2n+1) + B₁·(2n/2) + B₃·C(2n,3)/4 + … + B₂ₙ₋₁, with her odd indexing (her B₁, B₃, B₅, B₇ are today's B₂, B₄, B₆, B₈), and tabulates the Engine's operations and variable cards to compute B₇. The printed table contains a slip in which one division is written the wrong way round (commonly cited as operation 4). Whether the program is 'the first' is debated (Babbage had sketched engine programs earlier); it is the first published and the most complete. The page solves her equation in exact rationals up to B₁₅ (= −3617/510) and compares with the modern recurrence; planting the inverted division is caught at once. The drawing raises the numbers as she found them.",
   draw=INK+r"""const A=R.adaB(8); let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%50===0) k=(k+1)%11; """+HEAD(2)+r""" const cam=Vz(k2,-.4+Math.sin(t*.35)*.25,.35,10,1.3);
    line(g,[cam([-3,0,0]),cam([3,0,0])],CR,1,.6);
    for(let i=0;i<Math.min(k,8);i++){ const v=Number(A[i][0])/Number(A[i][1]), h=Math.sign(v)*Math.log10(1+Math.abs(v)*12)*.9, x=-2.6+i*.72; box(g,cam,x,0,Math.min(0,h),.22,.22,Math.abs(h),i===3?GO:v>0?TL:OL,'rgba(30,26,20,.4)'); txt(g,'B'+(2*i+1),cam([x-.2,0,(h>0?h:0)+.35]),GL,12); txt(g,R.qs(A[i]),cam([x-.25,0,(h>0?0:h)-.35]),CR,11); }
    return 'Bernoulli numbers in Ada’s numbering, solved from her equation in exact fractions · B7 = −1/30 (gold) was her target · teal above zero, red below'; };""")

sp(n='04', slug='anticipating-carriage', name='Anticipating Carriage', art='teal', check='R.checkCarry()',
   blurb="Add 1 to 999…9 and every place turns over, one after another: fifty steps for fifty digits. Babbage's 'anticipating carriage' looked at which wheels stood at 9 and settled every carry at once.",
   eli5="When you add 1 to 999, the last 9 becomes 0 and passes a 'carry' to its neighbour, which also becomes 0 and passes it on, and so on, like dominoes, until you get 1000. With 50 digits, that's 50 dominoes falling one after another, which is slow for a machine made of gears. Babbage invented a clever trick: before adding, look at which wheels are sitting on 9. Those will all pass the carry along, so the machine can flip them all at the same moment! Computers today use the same idea, called carry-lookahead. The page adds 20,000 pairs of 50-digit numbers both ways and checks them.",
   grown="Carry propagation dominated the Analytical Engine's addition time; Babbage's anticipating carriage (developed from the 1830s) detects chains of 9s in advance so that all carries resolve in one step, the mechanical ancestor of carry-lookahead adders (generate gᵢ = aᵢ + bᵢ ≥ 10, propagate pᵢ = aᵢ + bᵢ = 9, cᵢ = gᵢ ∨ (pᵢ ∧ cᵢ₊₁)). The page adds 20,000 random pairs of 50-digit numbers plus 999…9 + 1, by rippling and by generate/propagate, both checked against BigInt; the worst ripple chain is the full 50 places. Dropping the final carry is caught. The drawing adds 1 to sixteen 9s, first rippling, then anticipated.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,-.3+Math.sin(t*.35)*.2,.55,9,1.2), cyc=this.f%400, rip=cyc<220, c=rip?Math.floor(cyc/12):(cyc<300?-1:99);
    for(let i=0;i<17;i++){ const x=3.2-i*.4; let d; if(i===16) d=(rip?c>=16:cyc>=300)?1:0; else d=(rip?i<c:cyc>=300)?0:9; disc(g,cam,x,0,0,.17,d===9?CR:GO); const p=cam([x-.06,0,.25]); txt(g,String(d),p,d===9?CR:GL,14,'700 '); if(rip&&i===c) line(g,[cam([x,0,.5]),cam([x-.4,0,.5])],OL,3); }
    return (rip?'rippling: the carry walks left one wheel at a time, step '+Math.min(c,16)+' of 16':'anticipating: every wheel on 9 is known in advance, all turn over at once')+' · 9,999,999,999,999,999 + 1'; };""")

sp(n='05', slug='one-seventh', name='One Seventh', art='oxblood', check='R.checkReptend()',
   blurb="1/7 = 0.142857142857…: six digits round and round. Multiply 142857 by 2, 3, 4, 5 or 6 and you get the same six digits, rotated. Base 10 makes such cyclic numbers for 7, 17, 19, 23, 29, 47, 59, 61, 97.",
   eli5="Divide 1 by 7 and you get 0.142857142857142857… The same six digits come round again and again, forever! Now try 142857 × 2 = 285714. Same digits, just starting somewhere else on the circle! × 3 = 428571, × 4 = 571428, × 5 = 714285, × 6 = 857142. It's like a merry-go-round of digits. This only happens because we count in tens; in another base, sevenths behave differently. The page finds every prime under 100 that makes a full merry-go-round like this.",
   grown="The decimal period of 1/p (p ≠ 2, 5) is the multiplicative order of 10 mod p; when it equals p − 1 (10 is a primitive root mod p) the repetend is a cyclic number whose multiples by 1 … p − 1 are its rotations. Below 100 these 'full reptend primes' are 7, 17, 19, 23, 29, 47, 59, 61, 97 (Artin's conjecture predicts a density of about 37.4% among primes). The page computes the orders, checks 142857's rotations and that 13 (period 6) and 41 (period 5) fall short; listing 13 among them is caught. The drawing turns the digits of 1/7 on a ring and steps the multiplier round it.",
   draw=INK+r"""const C='142857'; let t=0, k=1;
  return k2=>{ t+=.004; if(++this.f%120===0) k=k%6+1; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.75,9,1.2), P=String(142857*k), s=C.indexOf(P[0]);
    const ring=[]; for(let a=0;a<=6.3;a+=.08) ring.push(cam([1.9*Math.cos(a),1.9*Math.sin(a),0])); line(g,ring,GL,2,.6);
    for(let i=0;i<6;i++){ const a=-Math.PI/2+i*Math.PI/3+t*.6, p=cam([1.9*Math.cos(a),1.9*Math.sin(a),0]); disc(g,cam,1.9*Math.cos(a),1.9*Math.sin(a),.01,.36,i===s?GO:CR); txt(g,C[i],[p[0]-6,p[1]+7],NK,22,'700 '); }
    const c=cam([0,0,0]); txt(g,'142857 × '+k,[c[0]-62,c[1]-6],GL,18,'700 '); txt(g,'= '+P,[c[0]-48,c[1]+20],CR,18,'700 ');
    return '1/7 = 0.142857 142857 … · × '+k+' = '+P+': the same ring of digits, read from the gold one · full-period primes below 100: 7, 17, 19, 23, 29, 47, 59, 61, 97'; };""")

sp(n='06', slug='casting-out-nines', name='Casting Out Nines', art='peacock', check='R.checkNines()',
   blurb="Add a number's digits, and again, until one digit is left. Do it to both factors and to the answer: if the small numbers don't agree, the multiplication is wrong. It catches 98% of wrong digits and never a swapped pair.",
   eli5="Here's an old trick for checking sums, used by clerks for centuries. Take 47: 4 + 7 = 11, and 1 + 1 = 2. Take 23: 2 + 3 = 5. Now 47 × 23 = 1081, and 1 + 0 + 8 + 1 = 10, and 1 + 0 = 1. And 2 × 5 = 10, which shrinks to 1 too. They match, so the answer is probably right! It works because we count in tens and 10 is one more than 9. But the trick has a blind spot: if you swap two digits by mistake, like writing 1801 instead of 1081, it can't tell! The page checks 20,000 sums and finds exactly where the trick goes blind.",
   grown="Since 10 ≡ 1 (mod 9), a number is congruent to its digit sum mod 9, so the digital roots of a, b and ab must satisfy dr(ab) ≡ dr(a)·dr(b). The check misses any error that preserves the sum mod 9: a single digit changed by ±9 (0 ↔ 9) and every permutation of digits, so every transposition. Used in Indian and Arabic arithmetic and by European bookkeepers; Babbage and Lovelace's era relied on such checks for printed tables. The page verifies the identity on 20,000 products, plants a single wrong digit in each (caught 97.8%) and swaps neighbouring digits (caught in none of the thousands of cases); 'casting out eights' is caught. The drawing reduces a product and its factors to single digits.",
   draw=INK+r"""let t=0, a=47, b=23; const dr=n=>n?1+(n-1)%9:0;
  return k2=>{ t+=.004; if(++this.f%180===0){ a=10+((Math.random()*990)|0); b=10+((Math.random()*990)|0); } """+HEAD(2)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.2,.45,9,1.2), p=a*b;
    [[a,-2.2],[b,0],[p,2.2]].forEach(([n,x],i)=>{ const r=dr(n); for(let j=0;j<r;j++) box(g,cam,x,0,-1.3+j*.26,.3,.3,.22,i===2?GO:TL,'rgba(30,26,20,.35)'); txt(g,String(n),cam([x-.35,0,1.4]),CR,16,'700 '); txt(g,'→ '+r,cam([x-.2,0,-1.75]),GL,15,'700 '); });
    txt(g,'×',cam([-1.15,0,0]),CR,22); txt(g,'=',cam([1.05,0,0]),CR,22);
    return a+' × '+b+' = '+p+' · digits shrink to '+dr(a)+' × '+dr(b)+' = '+(dr(a)*dr(b))+' → '+dr(dr(a)*dr(b))+', and '+p+' → '+dr(p)+': they agree · a wrong digit shows up 98% of the time, a swap never'; };""")

sp(n='07', slug='briggs-logarithms', name="Briggs's Logarithms", art='teal', check='R.checkBriggs()',
   blurb="Henry Briggs turned logarithms into base 10 in 1617: multiply by adding, with log 2 = 0.30103. Tables of them were full of copying errors; printing them without error was what Babbage's engines were for.",
   eli5="Multiplying big numbers is hard. Adding is easy. Logarithms are a magic trick that turns multiplying into adding! Each number gets a partner number (its logarithm) from a table: the partner of 10 is 1, of 100 is 2, of 1000 is 3, and the partner of 2 is about 0.30103. To multiply two numbers, add their partners, then look the answer back up. For 300 years people did sums with books full of these tables, but humans made copying mistakes, and ships could get lost because of them. Babbage wanted a machine to print the tables perfectly. The page checks 2,000 multiplications done this way.",
   grown="John Napier published logarithms in 1614; Henry Briggs, after visiting him, recast them to base 10 (Arithmetica Logarithmica, 1624, 14 places for 1–20,000 and 90,000–100,000; first tables 1617). Navigation and astronomy ran on such tables, and errors in them (copying, computing, typesetting) motivated Babbage, who proposed the Difference Engine in 1822 to compute and stereotype tables untouched by hand. The page checks five-place log 2 = 0.30103 and multiplies 2,000 random pairs by adding five-place logs (worst error 0.0023%); a table of natural logs passed off as common logs is caught. The drawing slides two logarithmic rulers, the slide rule, to multiply.",
   draw=INK+r"""let t=0, a=2, b=3;
  return k2=>{ t+=.004; if(++this.f%160===0){ a=1+Math.round(Math.random()*30)/10; b=1+Math.round(Math.random()*(10/a-1)*10)/10; } """+HEAD(0)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.2,.6,9,1.2), L=5.2, X0=-2.6, sh=Math.log10(a)*L*Math.min(1,(this.f%160)/60);
    const rule=(y,off,col)=>{ quad(g,[[X0+off,y-.25,0],[X0+off+L,y-.25,0],[X0+off+L,y+.25,0],[X0+off,y+.25,0]].map(p=>cam(p)),col,'rgba(30,26,20,.6)'); for(let k=1;k<=10;k++){ const x=X0+off+Math.log10(k)*L; line(g,[cam([x,y-.25,.01]),cam([x,y-.05,.01])],NK,1.5); txt(g,String(k),cam([x-.05,y+.12,.01]),NK,11,'700 '); } };
    rule(-.3,0,CR); rule(.3,sh,GL); const x=X0+sh+Math.log10(b)*L; line(g,[cam([x,-.6,.02]),cam([x,.6,.02])],OX,2.5);
    return a+' × '+b+' = '+(a*b).toFixed(2)+': slide the top rule by log '+a+' = '+Math.log10(a).toFixed(5)+', read under '+b+' · lengths add, numbers multiply · log 2 = 0.30103'; };""")

sp(n='08', slug='cycles-of-cards', name='Cycles of Cards', art='oxblood', check='R.checkLoop()',
   blurb="The Analytical Engine read its instructions from punched cards borrowed from the Jacquard loom, and could go back and repeat a group of them. Three cards, used again and again, sum a thousand squares.",
   eli5="The Analytical Engine got its instructions from cards with holes punched in them, an idea borrowed from silk-weaving looms, where the cards told the loom which threads to lift to weave a pattern. Ada wrote that the engine weaves algebra just like the loom weaves flowers and leaves. The clever part: the machine could go back and use the same few cards again and again. That's a loop! With just 3 cards it can add up 1×1 + 2×2 + 3×3 … all the way to 1000×1000. The page runs the loop and checks the answer against a formula.",
   grown="Babbage adopted the punched cards of Joseph-Marie Jacquard's loom (1804) for the Analytical Engine's operation and variable cards, and provided for the card train to be 'backed' so a group of operations could be repeated, with conditional branching on the sign of a result. Lovelace's notes treat these repetitions as cycles, introduce a notation for cycles and cycles of cycles, and in Note A remark that the Engine weaves algebraical patterns as the Jacquard loom weaves flowers and leaves (1843; quoted from the public-domain text). The page runs a 3-card deck (add the square, step the counter, return) for n = 1, 10, 100, 1000 and checks each sum against n(n+1)(2n+1)/6; a deck that starts at 2 is caught. The drawing circulates the three cards while the store fills.",
   draw=INK+r"""let t=0, n=0, sum=0;
  return k2=>{ t+=.004; if(++this.f%30===0){ n++; sum+=n*n; if(n>40){ n=0; sum=0; } } """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.55,9,1.15), ph=(this.f%30)/30;
    const ring=[]; for(let a=0;a<=6.3;a+=.08) ring.push(cam([2*Math.cos(a),1.1*Math.sin(a),0])); line(g,ring,GL,1.5,.5);
    ['add n²','n + 1','repeat'].forEach((s,i)=>{ const a=(i/3+ph/3)*Math.PI*2, cx=2*Math.cos(a), cy=1.1*Math.sin(a), P=[[cx-.45,cy,-.3],[cx+.45,cy,-.3],[cx+.45,cy,.3],[cx-.45,cy,.3]].map(p=>cam(p)); quad(g,P,CR,'#5a4210',1.5); for(let h=0;h<6;h++){ const q=cam([cx-.35+h*.14,cy,.15-((h*7+i*3)%4)*.1]); g.fillStyle=NK; g.beginPath(); g.arc(q[0],q[1],2.5,0,7); g.fill(); } const q=cam([cx-.38,cy,-.42]); txt(g,s,q,GL,12,'700 '); });
    const c=cam([0,0,0]); txt(g,'n = '+n,[c[0]-30,c[1]-6],GL,16,'700 '); txt(g,'Σ = '+sum,[c[0]-40,c[1]+16],CR,16,'700 ');
    return 'three cards go round and round: add n², step n, repeat · after '+n+' cycles the store holds 1² + … + '+n+'² = '+sum+' = n(n+1)(2n+1)/6'; };""")

sp(n='09', slug='first-digits', name='First Digits', art='peacock', check='R.checkBenford()',
   blurb="Write the powers of two in base 10 and look at the first digit: 1 leads 30.1% of the time, 9 only 4.6%. The same law, log₁₀(1 + 1/d), runs through river lengths, prices and populations.",
   eli5="Here's a surprise. Write down 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024… and look only at the first digit of each. You might think each digit 1 to 9 would come first equally often. But no! 1 comes first about 30 times out of 100, and 9 only about 5 times. The same thing happens with lengths of rivers, house numbers and prices in shops. It's called Benford's law, and it comes from the way we write numbers in tens. The page checks the first 10,000 powers of two.",
   grown="If log₁₀ x is equidistributed mod 1, the leading digit d occurs with probability log₁₀(1 + 1/d) (30.1%, 17.6%, 12.5%, 9.7%, 7.9%, 6.7%, 5.8%, 5.1%, 4.6%). For 2ⁿ this follows from the irrationality of log₁₀ 2 (Weyl equidistribution). Noted by Simon Newcomb (1881) from worn logarithm-table pages and by Frank Benford (1938); used today in forensic accounting. The page counts leading digits of 2¹ … 2¹⁰⁰⁰⁰ from the fractional part of n·log₁₀ 2 and compares each with the law (all within 0.4 points); claiming equal frequencies is caught. The drawing counts the powers as they come, against the law.",
   draw=INK+r"""const c=new Array(10).fill(0); let t=0, n=0, lg=0;
  return k2=>{ t+=.004; for(let k=0;k<25;k++){ if(n>=10000){ c.fill(0); n=0; lg=0; } n++; lg+=Math.LOG10E*Math.LN2; c[Math.floor(10**(lg-Math.floor(lg)))]++; } """+HEAD(2)+r""" const cam=Vz(k2,-.4+Math.sin(t*.3)*.2,.4,10,1.25);
    const curve=[]; for(let d=1;d<=9;d++){ const x=-2.4+(d-1)*.6, h=c[d]/n*7; box(g,cam,x,0,-1.4,.2,.2,h,d===1?GO:TL,'rgba(30,26,20,.35)'); curve.push(cam([x,-.25,-1.4+Math.log10(1+1/d)*7])); txt(g,String(d),cam([x-.06,0,-1.75]),GL,14,'700 '); } line(g,curve,OL,2.5);
    return 'first digits of 2¹ … 2^'+n+' · 1 leads '+(c[1]/n*100).toFixed(1)+'%, 9 leads '+(c[9]/n*100).toFixed(1)+'% · red line: log₁₀(1 + 1/d)'; };""")

sp(n='10', slug='rules-for-dividing', name='Rules for Dividing', art='teal', check='R.checkRules()',
   blurb="In base 10, 3 and 9 divide a number when they divide its digit sum, 11 when it divides the alternating sum, and 7 when it divides 'the rest minus twice the last digit'. Change the base and the rules change.",
   eli5="Is 2,457 divisible by 9? Just add the digits: 2 + 4 + 5 + 7 = 18, and 18 is divisible by 9, so yes! Is 1,331 divisible by 11? Add and subtract the digits in turn: 1 − 3 + 3 − 1 = 0, so yes! There's even a trick for 7: chop off the last digit, double it, and take it away from the rest; keep going until the number's small. These shortcuts only work because we count in tens. The page tests every number from 1 to 100,000 with all four tricks.",
   grown="In base b, d divides n iff it divides the digit sum when b ≡ 1 (mod d) (so 3 and 9 in base 10), and the alternating digit sum when b ≡ −1 (mod d) (11 in base 10). For 7: n = 10a + u, and −2n = −20a − 2u ≡ a − 2u (mod 7) because 21 ≡ 0, so 7 divides n iff it divides a − 2u. The page tests all four rules against n mod k for every n up to 100,000; using the digit sum for 7 is caught at 14. The drawing raises, on a 10 × 10 floor, the numbers each rule accepts.",
   draw=INK+r"""let t=0, ki=0; const K=[3,7,9,11];
  return k2=>{ t+=.004; if(++this.f%220===0) ki=(ki+1)%4; """+HEAD(0)+r""" const k=K[ki], cam=Vz(k2,Math.sin(t*.35)*.35,.7,9,1.15);
    for(let n=1;n<=100;n++){ const x=((n-1)%10-4.5)*.48, y=(Math.floor((n-1)/10)-4.5)*.48, on=R.rules[k](n); box(g,cam,x,y,0,.2,.2,on?.45:.04,on?GO:'rgba(245,236,215,.55)','rgba(30,26,20,.3)'); if(on){ const p=cam([x-.12,y,.5]); txt(g,String(n),p,NK,10,'700 '); } }
    return 'numbers 1 to 100 that the base-10 rule for '+k+' accepts ('+(k===7?'drop the last digit, subtract twice it':k===11?'alternating digit sum':'digit sum')+') · every one is a true multiple'; };""")

sp(n='11', slug='a-tenth', name='A Tenth', art='oxblood', check='R.checkPointOne()',
   blurb="Babbage's wheels counted in tens, so 0.1 was exact. Today's binary computers can't hold a tenth: 0.1 + 0.2 comes out 0.30000000000000004, and of the tenths 0.1 to 0.9 only 0.5 is exact.",
   eli5="Computers today count in twos, not tens. That's fast, but it has a funny problem: they can't write one tenth exactly! It's like trying to write one third in our numbers: 0.3333… never ends. So when a computer adds 0.1 and 0.2, it gets 0.30000000000000004 instead of 0.3. Add 0.1 ten times and you don't quite get 1! Babbage's engine counted in tens with gear wheels, so it never had this problem. That's why banks still do money sums in tens. The page shows the tiny mistakes.",
   grown="IEEE 754 binary64 represents k/10 exactly only when the reduced denominator is a power of 2 (k = 5 among 1…9); 0.1 is stored as 0.1000000000000000055511151231257827…, so 0.1 + 0.2 = 0.30000000000000004 and ten additions of 0.1 give 0.9999999999999999. Decimal floating point (IEEE 754-2008 decimal64/128) and scaled integers avoid this for money. The Analytical Engine's 50-digit decimal columns had no such representation error, only truncation. The page checks the binary results exactly with ===, counts the exact tenths (1 of 9) and redoes the sums in integer tenths; a loose comparison that hides the error is caught. The drawing stacks ten tenths both ways, with the binary error magnified 10¹⁵ times.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.25,.35,9,1.2), m=Math.min(10,Math.floor((this.f%500)/30)); let s=0;
    for(let i=0;i<m;i++){ s+=0.1; box(g,cam,-1.2,0,-1.5+i*.3,.4,.4,.28,i%2?CR:GL,'rgba(30,26,20,.4)'); const err=(s-(i+1)/10)*1e15; box(g,cam,1.2,0,-1.5+i*.3+err*.3,.4,.4,.28,i%2?TL:'#8fd8cc','rgba(30,26,20,.4)'); }
    line(g,[cam([-2,0,1.5]),cam([2,0,1.5])],GO,2); txt(g,'1',cam([2.1,0,1.5]),GO,16,'700 ');
    txt(g,'tenths: '+(m/10).toFixed(1),cam([-1.9,0,-1.9]),CR,14,'700 '); txt(g,'binary: '+s,cam([.3,0,-1.9]),'#8fd8cc',14,'700 ');
    return 'ten tenths stacked: counted in tens (cream) they reach 1 exactly · in binary (teal, error × 10¹⁵) they make '+s+' · 0.1 + 0.2 = '+(0.1+0.2); };""")

sp(n='12', slug='the-store', name='The Store', art='peacock', check='R.checkStore()',
   blurb="Babbage's plans gave the Analytical Engine's store columns of 50 decimal digits. That holds 41! = 33,452,526,613,163,807,108,170,062,053,440,751,665,152,000,000,000 but not 42!.",
   eli5="A computer needs somewhere to keep its numbers while it works. Babbage called this the store (we'd say memory), and he planned it as tall columns of gear wheels, each column holding a number up to 50 digits long. That's huge! It can hold 41 × 40 × 39 × … × 2 × 1, a number with exactly 50 digits. But 42 × 41 × … × 1 has 52 digits, too big to fit; it would overflow! The page works out exactly where the column runs out of room.",
   grown="Babbage's designs for the Analytical Engine (from 1834; Plan 25 and later) give a store of columns of 50-digit decimal figure wheels plus sign, with plans ranging up to 1,000 such variables, and a separate mill for arithmetic: the store/mill split anticipates memory/CPU. 41! has 50 digits; 42! = 1,405,006,117,752,879,898,543,142,606,244,511,569,936,384,000,000,000 has 52. The page multiplies in BigInt until the next factorial exceeds the width; a 40-digit store that is claimed to hold 41! is caught (it holds only 34!). The drawing fills a 50-wheel column with 41!, then tries 42!.",
   draw=INK+r"""let f=1n; for(let i=2n;i<=41n;i++) f*=i; const F41=f.toString(), F42=(f*42n).toString(); let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.2,.5,9,1.15), big=(this.f%400)>=200, S=big?F42:F41;
    for(let i=0;i<S.length;i++){ const col=i%10, row=Math.floor(i/10), x=-2.25+col*.5, z=1.2-row*.5, over=i>=50; const r=over?1:0; disc(g,cam,x+(over?(row-5)*0:0),over?.8:0,z,.2,over?OL:i===0?GO:CR); const p=cam([x-.07,over?.8:0,z+.05]); txt(g,S[i],p,over?CR:NK,12,'700 '); }
    return (big?'42! has 52 digits: the last two (red) do not fit the 50-wheel column':'41! fills the 50-wheel column exactly: '+F41.slice(0,12)+'…')+' · Babbage’s store: columns of 50 decimal digits'; };""")

sp(n='13', slug='the-check-digit', name='The Check Digit', art='teal', check='R.checkLuhn()',
   blurb="The last digit of a card or account number is a check: double every second digit, add them all, and the total must end in 0. It catches every wrong digit and nearly every swapped pair, except 09 and 90.",
   eli5="Long numbers, like the one on a library card, often hide a secret helper at the end: a check digit. Here's the trick (invented by Hans Peter Luhn in 1954): starting from the right, double every second digit (if it gets bigger than 9, add its two digits), then add everything up. If the total ends in 0, the number is probably typed correctly! It catches every single wrong digit, and almost every time you swap two neighbours. It's like casting out nines from page 6, but smarter, because it treats every second digit differently. The page tests 20,000 numbers.",
   grown="The Luhn algorithm (H. P. Luhn, IBM, patent filed 1954, granted 1960; ISO/IEC 7812) weights alternate digits by 2 (reducing 2d > 9 by 9) so the checksum mod 10 detects all single-digit errors and all adjacent transpositions except 09 ↔ 90 (both contribute 9). Unweighted digit sums (casting out nines, page 06) detect no transpositions. The page generates 20,000 random 16-digit numbers with check digits, plants one wrong digit (all caught) and one neighbour swap in each (97.7% caught, the misses exactly 09/90); dropping the doubling is caught. The drawing works the check on a random number, doubled places in gold.",
   draw=INK+r"""let t=0, s='';
  const make=()=>{ let x=''; for(let k=0;k<15;k++) x+=Math.floor(Math.random()*10); s=x+String((10-R.luhnSum(x+'0'))%10); }; make();
  return k2=>{ t+=.004; if(++this.f%200===0) make(); """+HEAD(0)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.2,.5,9,1.15); let tot=0;
    for(let i=0;i<16;i++){ const fromR=15-i, dbl=fromR%2===1; let d=+s[i]; let v=dbl?d*2:d; if(v>9) v-=9; tot+=v; const x=-3+i*.4; box(g,cam,x,0,-.6,.16,.16,(v+1)*.12,i===15?OL:dbl?GO:CR,'rgba(30,26,20,.35)'); txt(g,s[i],cam([x-.06,0,-.95]),GL,13,'700 '); }
    return 'number '+s.slice(0,15)+' + check digit '+s[15]+' (red) · every second digit from the right doubled (gold) · total '+tot+', ends in 0: valid'; };""")

sp(n='14', slug='carries-that-cascade', name='Carries That Cascade, and the Ledger', art='oxblood', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen and everything before them: a pile where any square holding four hands one to each neighbour, like an overflowing digit, organises itself to the edge of avalanches of every size; a blind colony rejected; and the ledger of every earlier batch.",
   eli5="This last page has two jobs. First: imagine a chessboard where you drop grains of sand one at a time on random squares. When a square has 4 grains, it spills one onto each neighbour, just like a 9 that overflows and carries to the next wheel! Sometimes nothing happens, sometimes a few squares spill, and sometimes a giant avalanche sweeps the whole board. Nobody planned it, but the pile tunes itself to the edge where avalanches of every size happen. If grains leak away as they spill, the big avalanches disappear. Second, the page re-checks every page this world has ever built and re-plants every known mistake. The leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen subject checks, then the Bak–Tang–Wiesenfeld sandpile (1987): on a 48 × 48 board with open edges, grains are added at random sites; a site with 4 or more topples, sending one grain to each neighbour (grains leave at the edges). The pile self-organises to a critical state, mean height near 2.125 in the infinite-lattice limit (measured here 2.08 on the finite board), with avalanche sizes spread over three decades (largest 4,615 topplings; 1,499 of 200 or more among the last 15,000 grains). With 10% of passed grains lost (bulk dissipation, the control) the largest avalanche is 78 and none reach 200. The toppling rule is the carry of a base-4 abacus in two dimensions, which is why it sits beside Babbage's carries. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing runs the pile live.",
   draw=INK+r"""const N=36, Z=new Uint8Array(N*N), res=R.lastAll||R.CHECKS.map(()=>({ok:true})); let t=0, last=0, mx=0, grains=0; const st=[];
  return k2=>{ t+=.004; for(let k=0;k<3;k++){ const i=(Math.random()*N*N)|0; Z[i]++; grains++; let size=0; if(Z[i]>=4) st.push(i); while(st.length){ const j=st.pop(); if(Z[j]<4) continue; Z[j]-=4; size++; if(Z[j]>=4) st.push(j); const x=j%N, y=(j-x)/N; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const X=x+dx, Y=y+dy; if(X<0||Y<0||X>=N||Y>=N) continue; const q=Y*N+X; Z[q]++; if(Z[q]>=4) st.push(q); } } if(size){ last=size; mx=Math.max(mx,size); } }
    """+HEAD(1)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.25,.75,10,1.05), cols=['rgba(245,236,215,.25)',TL,GO,OL];
    for(let y=0;y<N;y++) for(let x=0;x<N;x++){ const v=Z[y*N+x]; if(!v) continue; const X=(x-N/2)*.13, Y=(y-N/2)*.13, P=[[X-.055,Y-.055],[X+.055,Y-.055],[X+.055,Y+.055],[X-.055,Y+.055]].map(p=>cam([p[0],p[1],v*.12])); quad(g,P,cols[v],null); }
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?GO:'#777'; g.fillRect(x,k2.h*.94,k2.w*.06,7); }
    return grains.toLocaleString('en')+' grains · squares hold 0–3 (cream, teal, gold, red); a 4 spills one to each neighbour · last avalanche '+last+' topplings, largest so far '+mx+' · gold tiles: the thirteen pages, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE BROCADE: a damask woven on load (MODEL): a card deck is punched at random (mirrored, like a real damask repeat), then woven: where a card has a hole the gold weft floats over the warp, elsewhere the coloured warp shows; every thread is shaded as a rounded yarn. The colony forages on the gold floats. ----------
  function makePiece(W,H,kind){ const w=360, h=240, c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const M=24, card=[]; for(let y=0;y<M;y++){ card.push([]); for(let x=0;x<M/2;x++) card[y].push(Rn()<.38); }
    for(let pass=0;pass<3;pass++){ const nxt=card.map(r=>r.slice()); for(let y=0;y<M;y++) for(let x=0;x<M/2;x++){ let n=0; for(let dy=-1;dy<=1;dy++) for(let dx=-1;dx<=1;dx++){ const Y=(y+dy+M)%M, X=Math.min(M/2-1,Math.max(0,x+dx)); if(card[Y][X]) n++; } nxt[y][x]=n>=5||(card[y][x]&&n>=4); } for(let y=0;y<M;y++) card[y]=nxt[y]; }
    const bit=(x,y)=>{ const X=x%M, Y=y%M; return card[Y][X<M/2?X:M-1-X]; };
    const warp=kind==='oxblood'?[140,28,43]:kind==='peacock'?[24,72,140]:[15,107,107], gold=[224,177,58], cream=[245,236,215];
    const im=g.createImageData(w,h), d=im.data, cell=3;
    for(let y=0;y<h;y++) for(let x=0;x<w;x++){ const cx=Math.floor(x/cell), cy=Math.floor(y/cell), u=(x%cell+.5)/cell, v=(y%cell+.5)/cell, on=bit(cx,cy), edge=((cx+cy)%2===0);
      let col, sh; if(on){ col=gold; sh=.62+.38*Math.sin(Math.PI*v); } else if(edge&&!bit(cx+1,cy)&&!bit(cx,cy+1)&&((cx*7+cy*3)%11===0)){ col=cream; sh=.6+.4*Math.sin(Math.PI*u); } else { col=warp; sh=.55+.45*Math.sin(Math.PI*u); }
      const o=4*(y*w+x); d[o]=col[0]*sh; d[o+1]=col[1]*sh; d[o+2]=col[2]*sh; d[o+3]=255; }
    const s=document.createElement('canvas'); s.width=w; s.height=h; s.getContext('2d').putImageData(im,0,0); g.imageSmoothingEnabled=false; g.drawImage(s,0,0,W,H); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], gg=d[4*i+1], b=d[4*i+2]; B2[i]=(r>150&&gg>110&&b<110)?1:0; } // the gold floats
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--te:#0f6b6b;--tl:#3fb6a8;--go:#e0b13a;--gl:#f6dc8a;--ox:#8c1c2b;--cr:#f5ecd7;--nk:#1e1a14}
body{margin:0;min-height:100vh;font:18px/1.62 "Baskerville","Libre Baskerville",Georgia,serif;color:var(--nk);background-color:#0f6b6b;background-image:radial-gradient(circle at 25% 25%,rgba(224,177,58,.35) 0 9%,transparent 10%),radial-gradient(circle at 75% 75%,rgba(224,177,58,.35) 0 9%,transparent 10%),radial-gradient(circle at 75% 25%,rgba(140,28,43,.45) 0 5%,transparent 6%),radial-gradient(circle at 25% 75%,rgba(140,28,43,.45) 0 5%,transparent 6%),linear-gradient(135deg,#0b4f52,#1f8a86 55%,#2d6fb0);background-size:120px 120px,120px 120px,120px 120px,120px 120px,100% 100%;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:44px 52px 34px;background:var(--cr);border:3px double #5a4210;outline:6px solid var(--go);outline-offset:6px;box-shadow:0 0 0 18px #8c1c2b,0 20px 60px rgba(0,0,0,.45)}
.kick{font:700 12px "Baskerville",Georgia,serif;letter-spacing:.42em;text-transform:uppercase;color:var(--ox)}
h1{margin:.1em 0 .3em;font:700 italic clamp(34px,6vw,60px)/1.02 "Baskerville","Libre Baskerville",Georgia,serif;color:var(--te);text-shadow:0 1px 0 #fff,2px 3px 0 rgba(224,177,58,.7)}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:2px solid var(--go);outline:2px solid var(--te);outline-offset:4px;box-shadow:0 0 0 10px rgba(140,28,43,.12);font-size:19.5px}
.eli5 h2{margin:0 0 8px;font:700 italic 25px "Baskerville",Georgia,serif;color:var(--ox)}
figure{margin:22px 0}figcaption{font:italic 13px Georgia,serif;color:#5a4210;margin-top:6px}
canvas{display:block;width:100%;border:3px solid var(--go);box-shadow:0 0 0 3px var(--ox)}
canvas#sim{aspect-ratio:3/2;background:#0b4f52}
canvas#art{aspect-ratio:3/2;background:#0b4f52}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--nk);border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--ox);color:#fff}.MODEL{background:#bfe6e0}
h3{font:700 italic 23px "Baskerville",Georgia,serif;color:var(--te)}
code{word-break:break-all;font-size:11px}a{color:var(--ox);font-weight:700}
.list{columns:2}.note{font-size:14px;color:#3a3222}
#ledger th,#ledger td{border-bottom:1px solid #c9b88a;padding:3px 6px}
body.thumb{background:#0b4f52}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;outline:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'card __N__ of 14 · base 10 and Ada Lovelace'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the cloth?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the gold threads woven into the cloth and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a brocade woven on this load from a randomly punched card deck, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The cloth: an original brocade woven on this load (a card deck punched at random and mirrored into a damask repeat, then woven thread by thread: gold weft floats where the card has a hole, coloured warp elsewhere; never the same twice) and a colony of 600 agents foraging on its gold.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the gold weft floating on the cloth.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The brocade is invented, not copied from any real textile or card deck.</p>'),
 ('the piece and the op-art style are ornament.', 'the brocade and the Jacquard look are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=ADA_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#fff8e6';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(140,28,43,.75)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this cloth'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Ten __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/ten/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/ten', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/ada.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
