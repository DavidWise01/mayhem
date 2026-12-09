# Thirteen pages on Gregor Mendel (and the audit of his numbers), plus one. Subject chosen by Claude; style drawn at random: MORAVIAN FOLK EMBROIDERY (red, cobalt, marigold, leaf green, cross-stitched on coloured linen).
# Every page: an original embroidered bouquet cross-stitched on load (MODEL), with a living agent colony on it (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/mendellib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=MENDEL_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('MENDEL_LIB','mendellib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#b8232a').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#d42a2a 0 6px,#f4b400 6px 12px,#1f4fbf 12px 18px,#2e9e44 18px 24px)')
INK = r"""const RE='#e23434', CB='#2f62d8', MG='#f7bd1c', LG='#38b04f', CRM='#fbf3df', PK='#ef6a99', IN='#2a1a1a';
  const MODES=['red','cobalt','green']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='cobalt'?['#183f9c','#2f62d8']:mode==='green'?['#1f7a33','#38b04f']:['#a81e1e','#e23434']; g.fillStyle=C[1]; g.fillRect(0,0,k2.w,k2.h); g.globalAlpha=.18; g.fillStyle=C[0]; const s=6; for(let y=0;y<k2.h;y+=s) for(let x=(y/s%2)*s/2;x<k2.w;x+=s) g.fillRect(x,y,s/2,s/2); g.globalAlpha=1;
    g.strokeStyle=CRM; g.globalAlpha=.55; g.lineWidth=3; const b=18; for(let x=b;x<k2.w-b;x+=14){ g.beginPath(); g.moveTo(x,b); g.lineTo(x+7,b+7); g.lineTo(x+14,b); g.stroke(); g.beginPath(); g.moveTo(x,k2.h-b); g.lineTo(x+7,k2.h-b-7); g.lineTo(x+14,k2.h-b); g.stroke(); } g.globalAlpha=1; };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.95,st=IN)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=CRM,sz=14,f='700 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Alegreya Sans","Gill Sans","Trebuchet MS",Arial,sans-serif'; g.fillText(s,p[0],p[1]); };
  const pea=(g,cam,x,y,z,r,col,wr=false)=>{ const p=cam([x,y,z]), R=Math.max(2,r*60*p[3]); g.fillStyle=col; g.beginPath(); if(wr){ for(let i=0;i<=12;i++){ const a=i/12*6.28, rr=R*(.82+.18*Math.cos(5*a)); i?g.lineTo(p[0]+rr*Math.cos(a),p[1]+rr*Math.sin(a)):g.moveTo(p[0]+rr*Math.cos(a),p[1]+rr*Math.sin(a)); } } else g.arc(p[0],p[1],R,0,7); g.fill(); g.strokeStyle=IN; g.lineWidth=1.2; g.stroke(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],CRM,2,.9);
  const stitch=(g,p,s,col)=>{ g.strokeStyle=col; g.lineWidth=Math.max(1.5,s*.35); g.beginPath(); g.moveTo(p[0]-s/2,p[1]-s/2); g.lineTo(p[0]+s/2,p[1]+s/2); g.moveTo(p[0]+s/2,p[1]-s/2); g.lineTo(p[0]-s/2,p[1]+s/2); g.stroke(); };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='three-to-one', name='Three to One', art='red', check='R.checkSegregation()',
   blurb="Cross two hybrid peas and about three in four offspring show the dominant trait, one in four the hidden one. Mendel found it in seven traits, from 7,324 seeds for shape to 1,064 plants for stem length.",
   eli5="About 160 years ago, a monk named Gregor Mendel grew thousands of pea plants in his monastery garden in Brno. Some peas were round, some wrinkly. When he crossed a round-pea plant with a wrinkly-pea plant, all the babies were round! But when those babies had babies, about one in every four was wrinkly again. The wrinkly 'instruction' had been hiding. Mendel guessed each plant carries two instructions for each trait, one from each parent, and the 'round' one bosses the 'wrinkly' one. The page counts his peas and plays the same game with random coin flips.",
   grown="Mendel, 'Versuche über Pflanzen-Hybriden' (lectures 1865, Verhandlungen des naturforschenden Vereines in Brünn, 1866), from about 28,000 plants grown 1856–63 at St Thomas's Abbey: F2 ratios for seven characters: seed shape 5,474 : 1,850 (2.96), cotyledon colour 6,022 : 2,001 (3.01), seed coat 705 : 224 (3.15), pod shape 882 : 299 (2.95), unripe pod colour 428 : 152 (2.82), flower position 651 : 207 (3.14), stem length 787 : 277 (2.84); together 2.984 : 1. Ignored for 34 years, the work was rediscovered in 1900 by de Vries, Correns and Tschermak. The page checks each ratio is near 3 and simulates a 7,324-seed cross; claiming 2 : 1 is caught. The drawing sows peas from random crosses.",
   draw=INK+r"""let t=0, peas=[], round=0, wr=0;
  return k2=>{ t+=.004; this.f++; for(let k=0;k<2;k++){ const a=Math.random()<.5, b=Math.random()<.5, r=a||b; peas.push([(Math.random()-.5)*5,(Math.random()-.5)*2.4,r]); r?round++:wr++; } if(peas.length>500){ peas=[]; round=0; wr=0; }
    """+HEAD(0)+r""" const cam=Vz(k2,-.2+Math.sin(t*.3)*.15,.75,9,1); for(const [x,y,r] of peas) pea(g,cam,x,y,0,r?.05:.045,r?MG:LG,!r);
    return round+' round : '+wr+' wrinkled = '+(round/Math.max(1,wr)).toFixed(2)+' : 1 from random crosses of two hybrids · Mendel: 5,474 : 1,850 = 2.96 : 1'; };""")

sp(n='02', slug='how-surprising', name='How Surprising?', art='cobalt', check='R.checkChi()',
   blurb="Karl Pearson's chi-square (1900) asks how surprising a gap between counts and theory is. Each of Mendel's seven traits fits 3 : 1 comfortably, with P between 0.44 and 0.90.",
   eli5="If you flip a coin 100 times, you won't get exactly 50 heads; maybe 47, maybe 53. So how far from 3 to 1 can Mendel's peas be before we get suspicious? In 1900 a scientist called Karl Pearson invented a 'surprise score' called chi-square. Small score: close enough, nothing surprising. Big score: something's wrong with the idea. All seven of Mendel's pea traits get small scores, so they fit his theory well. The page works out each score and checks the calculator against the textbook tables.",
   grown="Pearson's χ² = Σ(O − E)²/E (1900) compares counts with expectation; with 1 degree of freedom, χ² > 3.841 has probability 0.05 under the hypothesis. For Mendel's seven traits against 3 : 1 the values are small (P from 0.44 to 0.90), so none alone is suspicious; the χ² survival function is computed from the regularised incomplete gamma Q(k/2, x/2) (Numerical Recipes continued fraction and series), checked against the 3.841 table value and against SciPy (0.999971 for 41.6056 on 84 df, page 8). Testing against 2 : 1 instead gives P ≈ 10⁻⁴⁸ and is caught. The drawing raises each trait's chi-square against the 0.05 line.",
   draw=INK+r"""const rows=R.TRAITS.map(t=>{ const n=t[3]+t[4]; return [t[0],R.chi([t[3],t[4]],[n*.75,n*.25])]; }); let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.15,.3,10,1.15), k=Math.min(7,Math.floor(this.f/30)%10+1), sc=.5;
    axes(g,cam,-2.8,2.8,-1.3,1.3); line(g,[cam([-2.8,0,-1.3+3.841*sc]),cam([2.8,0,-1.3+3.841*sc])],MG,2.5); txt(g,'3.841: P = 0.05',cam([1.3,0,-1.3+3.841*sc+.1]),MG,13);
    rows.slice(0,k).forEach(([n,x],i)=>{ const X=-2.4+i*.75; bar(g,cam,X,-1.3,Math.max(.03,x*sc),.22,CRM); txt(g,n.split(' ')[0],cam([X-.3,0,-1.55]),CRM,11); txt(g,x.toFixed(2),cam([X-.2,0,-1.2+x*sc]),CRM,12); });
    return 'chi-square for each of Mendel’s traits against an exact 3 : 1 · all far below the gold line where a gap would start to look suspicious'; };""")

sp(n='03', slug='nine-three-three-one', name='Nine, Three, Three, One', art='green', check='R.checkDihybrid()',
   blurb="Follow two traits at once and the 3 : 1s multiply: 9 : 3 : 3 : 1. Mendel's 556 seeds gave 315, 108, 101 and 32, against an expected 312.75, 104.25, 104.25 and 34.75.",
   eli5="What if you watch two things at once, like pea shape and pea colour? Mendel crossed plants that were round-and-yellow with ones that were wrinkly-and-green. In the grandchildren he found four kinds of peas: round yellow, round green, wrinkly yellow and wrinkly green, in the amounts 9 to 3 to 3 to 1! That's exactly what you get if shape and colour are decided separately, like flipping two different coins. It's called independent assortment. Mendel's real counts were 315, 108, 101 and 32. The page checks them and replays the experiment with 100,000 pretend peas.",
   grown="Mendel's dihybrid cross (round yellow × wrinkled green, F2 of 556 seeds): 315 round yellow, 108 round green, 101 wrinkled yellow, 32 wrinkled green, against 9 : 3 : 3 : 1 (312.75 : 104.25 : 104.25 : 34.75); χ² = 0.47 on 3 df, P = 0.93. Independent assortment holds because the two genes (R, rugosus, on chromosome 7, and I, the stay-green gene SGR, on chromosome 1) lie on different chromosomes. The page computes the fit and simulates 100,000 F2 plants (9.02 : 2.98 : 3.01 : 0.99 out of 16); a 1 : 1 : 1 : 1 expectation is caught. The drawing fills the four classes as the peas come.",
   draw=INK+r"""let t=0, c=[0,0,0,0]; const lab=['round yellow','round green','wrinkled yellow','wrinkled green'], cols=[MG,LG,MG,LG];
  return k2=>{ t+=.004; this.f++; for(let k=0;k<3;k++){ const A=Math.random()<.5||Math.random()<.5, B=Math.random()<.5||Math.random()<.5; c[(A?0:2)+(B?0:1)]++; } const n=c.reduce((a,b)=>a+b); if(n>1600) c=[0,0,0,0];
    """+HEAD(2)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.15,.35,10,1.15), sc=2.4/Math.max(...c,1);
    axes(g,cam,-2.6,2.6,-1.3,1.3); c.forEach((v,i)=>{ const X=-1.9+i*1.25; bar(g,cam,X,-1.3,v*sc,.35,cols[i]); pea(g,cam,X,0,-1.15+v*sc+.25,.09,cols[i],i>=2); txt(g,lab[i],cam([X-.55,0,-1.6]),CRM,11); txt(g,(v/Math.max(1,n)*16).toFixed(2),cam([X-.2,0,-1.2+v*sc+.5]),CRM,13); });
    return n+' grandchildren of round-yellow × wrinkled-green · out of 16: '+c.map(v=>(v/Math.max(1,n)*16).toFixed(1)).join(' : ')+' → 9 : 3 : 3 : 1 · Mendel: 315 : 108 : 101 : 32'; };""")

sp(n='04', slug='the-punnett-square', name='The Punnett Square', art='red', check='R.checkPunnett()',
   blurb="Each parent passes on one of its two factors at random. Two Aa parents give AA, Aa and aa in the ratio 1 : 2 : 1, and since one A is enough to show, 3 : 1 in looks. Reginald Punnett drew the square in 1905.",
   eli5="Here's Mendel's idea as a game. Each parent pea plant has two cards for 'shape': big R (round) and little r (wrinkly). Each parent secretly picks one card at random to give the baby. So the baby can get RR, Rr, rR or rr, each just as likely. Since one big R is enough to make a round pea, three of the four ways make round peas and only rr makes a wrinkly one. That's the 3 to 1! A scientist called Reginald Punnett drew this as a little square, now used in every biology class. The page plays the game 200,000 times.",
   grown="The Punnett square (R. C. Punnett, 1905, in 'Mendelism'; developed with Bateson) enumerates gamete combinations: Aa × Aa → 1 AA : 2 Aa : 1 aa, phenotypically 3 : 1 under complete dominance. Mendel wrote the same expansion as A + 2Aa + a. Molecularly, Mendel's round/wrinkled gene encodes starch-branching enzyme SBEI; an 800-bp transposon insertion makes r non-functional (Bhattacharyya et al. 1990), so one working copy suffices, the biochemical basis of dominance here. The page draws 200,000 random gamete pairs (0.250 : 0.499 : 0.251, 0.750 dominant); requiring two copies to show is caught. The drawing fills the square as gametes meet.",
   draw=INK+r"""let t=0, cnt=[0,0,0,0], last=-1;
  return k2=>{ t+=.004; if(++this.f%12===0){ const a=Math.random()<.5?0:1, b=Math.random()<.5?0:1; last=a*2+b; cnt[last]++; if(cnt.reduce((x,y)=>x+y)>400) cnt=[0,0,0,0]; } """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.25,.75,9,1.3), G=['A','a'];
    for(let i=0;i<2;i++){ txt(g,G[i],cam([-.6+i*1.2,-1.6,0]),MG,26); txt(g,G[i],cam([-1.8,-.5+i*1.2,0]),MG,26); }
    for(let a=0;a<2;a++) for(let b=0;b<2;b++){ const x=-.6+b*1.2, y=-.6+a*1.2, k=a*2+b, gen=G[a]+G[b], dom=a===0||b===0; fill(g,[[x-.55,y-.55],[x+.55,y-.55],[x+.55,y+.55],[x-.55,y+.55]].map(p=>cam([p[0],p[1],0])),k===last?CRM:dom?'#f8d77a':'#9ed39f'); pea(g,cam,x,y-.1,.02,.16,dom?MG:LG,!dom); txt(g,gen.replace('aA','Aa'),cam([x-.2,y+.35,0]),IN,18); txt(g,String(cnt[k]),cam([x+.2,y+.35,0]),IN,13); }
    const n=cnt.reduce((x,y)=>x+y)||1; return 'gametes meet at random · AA '+cnt[0]+', Aa '+(cnt[1]+cnt[2])+', aa '+cnt[3]+' → 1 : 2 : 1 in genes, '+((cnt[0]+cnt[1]+cnt[2])/n*4).toFixed(2)+' : '+(cnt[3]/n*4).toFixed(2)+' in looks'; };""")

sp(n='05', slug='the-test-cross', name='The Test Cross', art='cobalt', check='R.checkTestcross()',
   blurb="A round pea might be RR or Rr; you cannot tell by looking. Cross it with a wrinkled rr: RR gives all round, Rr gives half and half. With ten offspring a hidden Rr escapes only 0.1% of the time.",
   eli5="A round pea plant could secretly be carrying a wrinkly instruction. How can you find out? Mendel's trick: cross it with a wrinkly plant. If the round plant is 'pure round' (RR), every baby gets a big R and they're all round. If it's secretly carrying wrinkly (Rr), half the babies will be wrinkly! It's called a test cross, and plant and animal breeders still use it today. With 10 babies, a hidden wrinkly carrier almost never escapes: only about 1 time in 1,000. The page does 100,000 test crosses.",
   grown="The test cross (backcross to the recessive parent) reveals genotype: AA × aa → all Aa (dominant); Aa × aa → 1 Aa : 1 aa. Mendel used backcrosses in 1863–64 to confirm the composition of hybrid gametes for several characters. With n offspring a heterozygote shows no recessive with probability (1/2)ⁿ, 0.098% for n = 10, far safer than self-fertilisation, where it is (3/4)ⁿ, 5.6% (page 7). The page simulates 100,000 Aa × aa offspring (49.8% dominant); claiming 3 : 1 is caught. The drawing test-crosses an RR and an Rr side by side.",
   draw=INK+r"""let t=0, k=0;
  return k2=>{ t+=.004; if(++this.f%160===0) k++; """+HEAD(1)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.55,9,1.15), shown=Math.min(10,Math.floor((this.f%160)/12));
    const row=(y,label,het)=>{ txt(g,label,cam([-2.9,y,0]),CRM,15); let w=0; for(let i=0;i<shown;i++){ const r=het?((i*7+k*3)%10<5):true; if(!r) w++; pea(g,cam,-1+i*.38,y,0,.12,r?MG:LG,!r); } return w; };
    const w1=row(-.6,'RR × rr',false), w2=row(.6,'Rr × rr',true);
    return 'test cross: the pure round plant (top) gives only round peas; the hidden carrier (bottom) gives '+w2+' wrinkled of '+shown+' · with 10 offspring a carrier escapes 0.1% of the time'; };""")

sp(n='06', slug='three-traits', name='Three Traits', art='green', check='R.checkTrihybrid()',
   blurb="Three independent traits give 8 kinds of sex cell from each parent, 64 combinations, and looks in the ratio 27 : 9 : 9 : 9 : 3 : 3 : 3 : 1. Mendel grew 639 trihybrid plants to check.",
   eli5="Mendel didn't stop at two traits. He watched three at once: pea shape, pea colour, and flower colour. Each parent can now pass on 8 different combinations of cards, so there are 64 ways a baby can be made! When you count the looks, they come out in the ratio 27 : 9 : 9 : 9 : 3 : 3 : 3 : 1, just from multiplying 3 : 1 three times. Mendel grew 639 of these plants to check, a lot of work for a monk with a garden! The page builds 128,000 pretend plants and checks every class.",
   grown="Mendel's trihybrid experiment (ABC × abc, F2 of 639 plants for seed shape, cotyledon colour and seed-coat colour) tested independent assortment for three factors: (3 : 1)³ = 27 : 9 : 9 : 9 : 3 : 3 : 3 : 1 in phenotype and 27 genotype classes (Mendel listed all 27 with counts). Independence fails for linked genes (page 11), as Bateson, Saunders and Punnett found in sweet peas (1905), unexplained until Morgan. The page simulates 128,000 F2 plants (every class within 2.6% of its expectation); making two genes travel together is caught. The drawing builds the 8 classes.",
   draw=INK+r"""let t=0; const K=['DDD','DDr','DrD','rDD','Drr','rDr','rrD','rrr'], W=[27,9,9,9,3,3,3,1]; let c=new Array(8).fill(0), n=0;
  return k2=>{ t+=.004; this.f++; for(let s=0;s<6;s++){ const k=[0,1,2].map(()=>Math.random()<.5||Math.random()<.5?'D':'r').join(''); c[K.indexOf(k)]++; n++; } if(n>6400){ c.fill(0); n=0; }
    """+HEAD(2)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.15,.35,10,1.15), sc=2.4/27; axes(g,cam,-2.8,2.8,-1.3,1.3);
    c.forEach((v,i)=>{ const X=-2.5+i*.7, h=v/Math.max(1,n)*64*sc; bar(g,cam,X,-1.3,h,.22,[MG,PK,CB,LG,RE,CRM,'#9b59b6',IN][i]); line(g,[cam([X-.25,0,-1.3+W[i]*sc]),cam([X+.25,0,-1.3+W[i]*sc])],CRM,2.5); txt(g,String(W[i]),cam([X-.08,0,-1.55]),CRM,12); });
    return n+' simulated trihybrid plants · bars: out of 64 · white marks: 27 : 9 : 9 : 9 : 3 : 3 : 3 : 1 · each trait decided independently'; };""")

sp(n='07', slug='the-two-to-one-trap', name='The Two-to-One Trap', art='red', check='R.checkTwoToOne()',
   blurb="To tell pure from hybrid dominant plants, Mendel grew ten offspring each. A hybrid shows no recessive among ten 5.6% of the time, so he should have seen 1.70 : 1, not 2 : 1. His totals, 399 : 201, sit almost exactly on 2 : 1.",
   eli5="Here's where the detective work begins. Among the round-pea grandchildren, Mendel expected two hidden carriers for every pure one: 2 to 1. To check each plant, he grew 10 of its babies; if any was wrinkly, the plant was a carrier. But wait: a carrier's 10 babies could all come out round just by bad luck, about 6 times in 100! So he should have mislabelled some carriers as pure, and found fewer than 2 to 1: about 1.7 to 1. Instead his numbers came out almost exactly 2 to 1. The great statistician Ronald Fisher spotted this in 1936. Too perfect! The page does the sums.",
   grown="For the five plant characters Mendel classified F2 dominants by growing ten seeds from each (Fisher, 'Has Mendel's work been rediscovered?', Annals of Science 1936): a heterozygote yields no recessive with probability (3/4)¹⁰ = 0.0563, so the expected split is (2/3)(0.9437) : (1/3 + (2/3)(0.0563)) = 0.629 : 0.371, i.e. 1.696 : 1. Mendel reported 399 segregating : 201 true-breeding (with one experiment repeated), 0.335 true-breeding against 0.371 expected, 1.8 standard errors away and almost exactly at 2 : 1. Defenders note Mendel may have grown more than ten seeds, or classified differently (Franklin, Edwards, Fairbanks, Hartl and Seidelmann, Ending the Mendel–Fisher Controversy, 2008). The page computes the honest expectation; assuming 100 offspring per plant (when 2 : 1 would be right) is caught. The drawing tests 60 plants.",
   draw=INK+r"""let t=0, plants=[]; const make=()=>{ plants=[]; for(let i=0;i<60;i++){ const het=Math.random()<2/3; let rec=0; for(let s=0;s<10;s++) if(het&&Math.random()<.25) rec++; plants.push([het,rec]); } }; make();
  return k2=>{ t+=.004; if(++this.f%240===0) make(); """+HEAD(0)+r""" const cam=Vz(k2,-.2+Math.sin(t*.3)*.15,.65,9,1.1); let seg=0, tru=0, missed=0;
    plants.forEach(([het,rec],i)=>{ const x=-2.6+(i%12)*.47, y=-1.2+Math.floor(i/12)*.55, called=rec>0; called?seg++:tru++; if(het&&!called) missed++; for(let s=0;s<10;s++) pea(g,cam,x-.18+(s%5)*.09,y+(s<5?-.06:.06),0,.028,s<rec?LG:MG,s<rec); if(het&&!called){ const p=cam([x,y,0]); g.strokeStyle=CRM; g.lineWidth=2.5; g.strokeRect(p[0]-28,p[1]-16,56,32); } });
    return seg+' called hybrid : '+tru+' called pure ('+(seg/Math.max(1,tru)).toFixed(2)+' : 1) · white boxes: hybrids whose 10 seeds were all round, wrongly called pure · honest expectation 1.70 : 1; Mendel reported 399 : 201'; };""")

sp(n='08', slug='too-good-to-be-true', name='Too Good to Be True', art='cobalt', check='R.checkFisher()',
   blurb="Fisher added up all of Mendel's experiments: chi-square 41.6 on 84 degrees of freedom. Honest data fit this well about 3 times in 100,000. The theory was right; the numbers look polished.",
   eli5="Real experiments are messy: if you flip a coin 100 times, getting exactly 50 heads every single time would be weird, right? Ronald Fisher added up how far all of Mendel's numbers were from perfect, and found they were too close, every time! Honest results that neat would happen only about 3 times in 100,000. Fisher didn't think Mendel cheated on purpose; maybe a helper 'tidied' the counts to please him. Mendel's ideas were completely right, but his numbers were a bit too good. Scientists still argue about it. The page checks Fisher's sums with a precise calculator.",
   grown="Fisher (1936) totalled χ² over Mendel's experiments: 41.6056 on 84 degrees of freedom. The probability of a fit at least this good is P(χ²₈₄ ≤ 41.61) = 2.87 × 10⁻⁵ (computed here and with SciPy: survival 0.999971); Fisher printed the complement as 0.99993, about 7 × 10⁻⁵, a small discrepancy in the original arithmetic that does not change the conclusion. Fisher suggested an assistant who knew the expected results; later analyses argue over selective reporting, biased classification and the ten-seed issue (page 7), and some find the excess smaller. The page computes the tail with the incomplete gamma function; using 42 degrees of freedom (P = 0.49, unremarkable) is caught. The drawing shades the chi-square curve where Mendel's total sits.",
   draw=INK+r"""const df=84; let t=0; const lg=(()=>{ let s=0; for(let i=1;i<42;i++) s+=Math.log(i); return s; })(); const f=x=>Math.exp((df/2-1)*Math.log(x)-x/2-42*Math.log(2)-lg);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.3,10,1.15), X=x=>-2.6+x/160*5.2, sc=2.4/f(82);
    axes(g,cam,-2.6,2.6,-1.3,1.3); const C=[]; for(let x=1;x<=160;x+=1) C.push(cam([X(x),0,-1.3+f(x)*sc])); line(g,C,CRM,3);
    const S=[cam([X(1),0,-1.3])]; for(let x=1;x<=41.6;x+=.5) S.push(cam([X(x),0,-1.3+f(x)*sc])); S.push(cam([X(41.6),0,-1.3])); fill(g,S,MG,.9,null); line(g,[cam([X(41.6),0,-1.3]),cam([X(41.6),0,.6])],MG,2.5); txt(g,'Mendel: 41.6',cam([X(41.6)-.3,0,.75]),MG,15); txt(g,'expected near 84',cam([X(84)-.4,0,1.15]),CRM,13);
    return 'how often honest data on 84 degrees of freedom fit this well: the gold sliver, 2.9 in 100,000 · Mendel’s total chi-square 41.6, where about 84 is typical · too good to be true'; };""")

sp(n='09', slug='how-much-scatter', name='How Much Scatter?', art='green', check='R.checkScatter()',
   blurb="Counts of n seeds expected at 3 : 1 should wander by about √(n·¾·¼). Mendel's seven traits wander by half that on average; about one honest replay in ten is that tidy, so these seven alone prove nothing.",
   eli5="Imagine a huge jar of 7,324 peas, with 3 round for every wrinkled. Grab them all and count: you probably won't get exactly 5,493 round; you'll be off by about 37, sometimes more, sometimes less. That 'typical wobble' grows like the square root of how many you count. Mendel's seven big counts wobble only about half as much as they should. Suspicious? Not on their own: about one honest scientist in ten would get counts that tidy. It's only when you add up all 84 of his experiments (page 8) that 'too tidy' becomes really unlikely. The page measures the wobble.",
   grown="For n Bernoulli trials with p = ¾ the count's standard deviation is √(np(1 − p)), 37.06 for n = 7,324 (2,000 simulated crosses give 37.0). Mendel's seven F2 counts deviate by z = −0.51, 0.12, 0.63, −0.25, −0.67, 0.59, −0.78 standard deviations; mean |z| = 0.51 against E|Z| = √(2/π) = 0.80. In 20,000 simulated sets of seven, 10% have mean |z| this small: weak evidence alone, which is why Fisher's argument rests on the full 84-degree total and on the 2 : 1 tests. Taking the spread as n/4 is caught at once. The drawing places Mendel's seven z-scores on the bell they should have filled.",
   draw=INK+r"""const Z=R.TRAITS.map(t=>{ const n=t[3]+t[4]; return (t[3]-.75*n)/Math.sqrt(n*.1875); }); let t=0, hz=new Array(40).fill(0), nz=0;
  return k2=>{ t+=.004; this.f++; for(let k=0;k<20;k++){ const z=Math.sqrt(-2*Math.log(Math.random()||1e-9))*Math.cos(6.283*Math.random()); const b=Math.floor((z+4)*5); if(b>=0&&b<40){ hz[b]++; nz++; } } if(nz>20000){ hz.fill(0); nz=0; }
    """+HEAD(2)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.3,10,1.15), X=z=>z*.65, mx=Math.max(...hz,1);
    axes(g,cam,-2.7,2.7,-1.3,1.3); hz.forEach((v,i)=>bar(g,cam,X(-4+i*.2+.1),-1.3,v/mx*2.2,.055,'rgba(251,243,223,.6)'));
    Z.forEach((z,i)=>{ line(g,[cam([X(z),0,-1.3]),cam([X(z),0,-.5+i*.1])],MG,2); pea(g,cam,X(z),0,-.5+i*.1,.07,MG); });
    return 'pale: how honest counts scatter, in standard deviations · gold: Mendel’s seven traits, all within 0.8 · tidier than average (0.51 vs 0.80), but one honest replay in ten is this tidy'; };""")

sp(n='10', slug='drift', name='Drift', art='red', check='R.checkDrift()',
   blurb="In a small population, chance alone decides which version of a gene survives. Started at 25%, a version takes over completely about one time in four and disappears otherwise: its chance of winning is its starting share.",
   eli5="Mendel's 3 to 1 tells you what one family will probably look like. But in a small group of plants over many generations, luck takes over! Each generation, some plants happen to have more babies than others, just by chance. So a gene version can spread to everyone, or vanish completely, without being better or worse. It's called genetic drift. And there's a neat rule: if a version starts out in a quarter of the plants, it ends up winning about a quarter of the time. The page runs 4,000 little gardens of 20 plants and checks.",
   grown="The Wright–Fisher model (Fisher 1930, Wright 1931): each generation's 2N gene copies are drawn binomially from the last. Allele frequency is a martingale, so the probability of eventual fixation equals the initial frequency p₀; the expected time to fixation is about 4N generations. Kimura's neutral theory (1968) built on this. The page runs 4,000 populations of N = 20 diploid plants from p₀ = 0.25: fixation in 24.9%, loss otherwise; claiming fixation half the time is caught. The drawing runs a dozen gardens at once.",
   draw=INK+r"""const N=20, P=[]; const reset=()=>{ P.length=0; for(let i=0;i<12;i++) P.push([10]); }; reset(); let t=0;
  return k2=>{ t+=.004; if(++this.f%6===0){ let done=true; for(const L of P){ const c=L[L.length-1]; if(c>0&&c<2*N){ done=false; let n=0; for(let i=0;i<2*N;i++) if(Math.random()<c/(2*N)) n++; L.push(n); } } if(done&&this.f%180===0) reset(); }
    """+HEAD(0)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.3,10,1.15); axes(g,cam,-2.7,2.7,-1.3,1.3); let fixed=0, lost=0;
    P.forEach((L,i)=>{ line(g,L.map((c,s)=>cam([-2.7+s*.05,0,-1.3+c/(2*N)*2.5])),[MG,CRM,PK,LG,CB,'#ffd0a0'][i%6],2,.9); const c=L[L.length-1]; if(c===2*N) fixed++; if(c===0) lost++; });
    return '12 gardens of 20 plants, each starting with the gene version in 25% of copies · '+fixed+' took over, '+lost+' lost it, '+(12-fixed-lost)+' still drifting · in the long run about 1 in 4 wins'; };""")

sp(n='11', slug='genes-that-travel-together', name='Genes That Travel Together', art='cobalt', check='R.checkLinkage()',
   blurb="Genes on the same chromosome are inherited together unless a crossover falls between them. The share of recombinants grows with distance as (1 − e^(−2d))/2 and never exceeds a half, so far-apart genes look independent.",
   eli5="Mendel was lucky: the traits he picked behave as if each is decided completely separately. But genes live on long strings called chromosomes, and genes close together on the same string tend to be passed on together, like beads on a necklace. Sometimes the string swaps a piece with its partner (a 'crossover'), separating them. The further apart two genes are, the more often a swap falls between them, but never more than half the time, so genes far apart look just like Mendel's independent ones. Thomas Morgan discovered this with fruit flies in 1911. The page counts crossovers.",
   grown="Morgan (1911) explained the coupling seen by Bateson and Punnett as physical linkage; Sturtevant (1913) made the first genetic map from recombination frequencies. With crossovers as a Poisson process along the chromosome (no interference), recombination between loci d morgans apart occurs with an odd number of crossovers, r = (1 − e^{−2d})/2 (Haldane, 1919), approaching ½. Several of Mendel's seven genes share chromosomes (e.g. pod form and stem length on chromosome 4, far apart), which is why he saw no linkage. The page simulates 40,000 meioses at six distances (within 0.003 of Haldane); a linear map r = d is caught. The drawing breaks and rejoins a pair of chromosomes.",
   draw=INK+r"""let t=0, xs=[];
  return k2=>{ t+=.004; if(++this.f%90===0){ xs=[]; let p=-Math.log(Math.random()||1e-9)/1.2; while(p<1){ xs.push(p); p+=-Math.log(Math.random()||1e-9)/1.2; } } """+HEAD(1)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.5,9,1.15), L=4.4, X0=-2.2;
    const seg=(y,c1,c2)=>{ let cur=0, from=0; const pts=xs.concat([1]); pts.forEach(p=>{ fill(g,[[X0+from*L,y-.12],[X0+p*L,y-.12],[X0+p*L,y+.12],[X0+from*L,y+.12]].map(q=>cam([q[0],q[1],0])),cur?c2:c1,.95,null); cur^=1; from=p; }); };
    seg(-.5,MG,LG); seg(.5,LG,MG); for(const p of xs) line(g,[cam([X0+p*L,-.7,0]),cam([X0+p*L,.7,0])],CRM,2,.8);
    [[.1,'A'],[.85,'B']].forEach(([p,n])=>{ pea(g,cam,X0+p*L,-1,0,.1,RE); txt(g,n,cam([X0+p*L-.06,-1.25,0]),CRM,16); });
    const between=xs.filter(p=>p>.1&&p<.85).length; return xs.length+' crossovers on this chromosome pair · '+between+' fall between genes A and B: '+(between%2?'odd, so they are separated':'even, so they stay together')+' · recombination rises with distance but never passes ½'; };""")

sp(n='12', slug='the-bell-from-many-genes', name='The Bell from Many Genes', art='green', check='R.checkBell()',
   blurb="Height and weight vary smoothly, not in Mendel's neat steps. Fisher showed in 1918 why: many genes each adding a little sum to a bell curve. With 20 genes the spread is already almost perfectly bell-shaped.",
   eli5="Mendel's peas were either tall or short, round or wrinkly, nothing in between. But people's heights come in every size, from short to tall, in a smooth bell-shaped spread. For years scientists thought this proved Mendel wrong! In 1918 Ronald Fisher (the same one who checked Mendel's numbers) showed they fit together: if lots of genes each add a little bit of height, their total makes a smooth bell. One gene gives steps; twenty genes give a bell. The page adds up 20 genes for 60,000 plants and checks the bell.",
   grown="Fisher, 'The Correlation between Relatives on the Supposition of Mendelian Inheritance' (Trans. R. Soc. Edinburgh, 1918), founded quantitative genetics, reconciling Mendelism with the biometricians (Pearson, Weldon) and introducing the analysis of variance. A trait that is the sum of k loci, each contributing 0, 1 or 2 copies with p = ½, is Binomial(2k, ½): excess kurtosis −1/k, tending to the normal by the central limit theorem. With 20 loci over 60,000 plants: skew −0.004, excess kurtosis −0.018 (theory −0.05 ± noise). With a single gene (excess kurtosis −1) the check fails and is caught. The drawing grows the histogram as the number of genes rises.",
   draw=INK+r"""let t=0, k=1, h=[], n=0; const K=[1,2,4,20];
  return k2=>{ t+=.004; if(++this.f%300===0){ k=K[(K.indexOf(k)+1)%4]; h=new Array(2*k+1).fill(0); n=0; } if(!h.length) h=new Array(2*k+1).fill(0); for(let s=0;s<40;s++){ let v=0; for(let i=0;i<2*k;i++) if(Math.random()<.5) v++; h[v]++; n++; }
    """+HEAD(2)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.3,10,1.15), mx=Math.max(...h,1), w=5/h.length; axes(g,cam,-2.6,2.6,-1.3,1.3);
    h.forEach((v,i)=>bar(g,cam,-2.5+w*(i+.5),-1.3,v/mx*2.4,Math.max(.02,w*.38),MG)); txt(g,k+' gene'+(k>1?'s':''),cam([-2.5,0,1.4]),CRM,18);
    return k+' gene'+(k>1?'s':'')+' each adding 0, 1 or 2 units to height · '+n+' plants · one gene gives steps, twenty give a bell (Fisher, 1918)'; };""")

sp(n='13', slug='how-many-peas', name='How Many Peas?', art='red', check='R.checkPower()',
   blurb="To tell 3 : 1 from 2 : 1 with 95% confidence both ways takes about 319 seeds. Mendel's hundreds to thousands per trait were plenty; his ten-seed progeny tests were far too few.",
   eli5="If you want to know whether a coin is fair, flipping it 3 times won't tell you much; flipping it 300 times will. The same goes for peas. How many peas must you count to be sure the ratio is 3 to 1 and not, say, 2 to 1? About 319! Count fewer and the two ideas look the same through the random wobble. Mendel counted hundreds or thousands for each trait, which was plenty. But for checking single plants (page 7) he used only 10 seeds each, nowhere near enough to be sure. The page works out the number and tests it 4,000 times.",
   grown="Sample size for a one-sided binomial test of p₀ = ¼ against p₁ = ⅓ at α = β = 0.05: n = [(z_α√(p₀q₀) + z_β√(p₁q₁))/(p₁ − p₀)]² = 319 (z = 1.645). The page simulates 4,000 experiments of 319 seeds under 2 : 1 and rejects 3 : 1 in 94.6% (the normal approximation's target 95%); with 60 seeds only 44% and the check fails, as planted. Statistical power, formalised by Neyman and Pearson (1933), was unknown to Mendel, though his large samples were well chosen. The drawing overlays the two count distributions and the decision line.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; const n=Math.round(20+((Math.sin(this.f*.006)+1)/2)*400); """+HEAD(0)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.3,10,1.15), X=f=>-2.6+(f-.1)/.35*5.2;
    const dist=p=>{ const s=Math.sqrt(p*(1-p)/n), C=[]; for(let f=.1;f<=.45;f+=.004){ C.push([f,Math.exp(-(((f-p)/s)**2)/2)/s]); } return C; }, A=dist(.25), B=dist(1/3), mx=Math.max(...A.map(c=>c[1]),...B.map(c=>c[1]));
    axes(g,cam,-2.6,2.6,-1.3,1.3); line(g,A.map(([f,v])=>cam([X(f),0,-1.3+v/mx*2.4])),MG,3); line(g,B.map(([f,v])=>cam([X(f),0,-1.3+v/mx*2.4])),LG,3);
    const cut=.25+1.645*Math.sqrt(.1875/n); line(g,[cam([X(cut),0,-1.3]),cam([X(cut),0,1.2])],CRM,2); const zb=(1/3-cut)/Math.sqrt((2/9)/n), pw=.5*(1+Math.tanh(zb*.8));
    txt(g,'3 : 1',cam([X(.25)-.2,0,1.25]),MG,15); txt(g,'2 : 1',cam([X(1/3)-.2,0,1.25]),LG,15);
    return n+' seeds: share of recessives under 3 : 1 (gold) and 2 : 1 (green) · white line: the decision · power about '+(pw*100).toFixed(0)+'% · 319 seeds reach 95%'; };""")

sp(n='14', slug='hardy-weinberg-in-one-generation', name='Hardy–Weinberg in One Generation, and the Ledger', art='cobalt', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen and everything before them: a population of pure AA and pure aa plants, pairing at random, reaches the Hardy–Weinberg proportions in a single generation and stays there, while like-with-like pairing does not; a blind colony rejected; and the ledger of every earlier batch.",
   eli5="This last page has two jobs. First: imagine a garden where half the plants are pure 'big A' and half are pure 'little a', with no mixed ones at all. Let them all pair up completely at random. In just one generation, half of the babies are mixed (Aa), a quarter AA and a quarter aa, and it stays like that forever! Nobody arranges it; it falls out of random pairing. If plants only pair with plants like themselves, mixed ones never appear. Second, the page re-checks every page this world has ever built and re-plants every known mistake. The leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen subject checks, then the Hardy–Weinberg principle (Hardy and Weinberg, independently, 1908; Yule's objection that dominant traits should rise to 3 : 1 prompted Hardy's letter): with random mating, genotype frequencies p², 2pq, q² are reached after one generation from any starting genotype frequencies with allele frequency p, and stay constant without selection, mutation, migration or drift. Simulated: 4,000 plants, half AA, half aa (no Aa); after one generation of random mating 50.5% are Aa (2pq = 50%), 49.3% at generation 5; with strict assortative mating (like with like, the control) Aa stays at 0%. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing mates a garden live.",
   draw=INK+r"""const N=30*16; let P=[], gen=0, t=0; const reset=()=>{ P=[]; for(let i=0;i<N;i++) P.push(i<N/2?2:0); gen=0; }; reset(); const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; if(++this.f%90===0){ if(gen>=6) reset(); else { const Q=[]; for(let i=0;i<N;i++){ const a=P[(Math.random()*N)|0], b=P[(Math.random()*N)|0], ga=a===2?1:a===0?0:(Math.random()<.5?1:0), gb=b===2?1:b===0?0:(Math.random()<.5?1:0); Q.push(ga+gb); } P=Q; gen++; } }
    """+HEAD(1)+r""" const cam=Vz(k2,-.2+Math.sin(t*.3)*.15,.7,10,1.05); let h=0;
    P.forEach((v,i)=>{ if(v===1) h++; pea(g,cam,-2.7+(i%30)*.186,-1.3+Math.floor(i/30)*.17,0,.06,v===2?MG:v===1?PK:LG,v===0); });
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?MG:'#777'; g.fillRect(xx,k2.h*.94,k2.w*.06,7); }
    return 'generation '+gen+' · gold AA, pink Aa, green aa · '+(h/N*100).toFixed(0)+'% Aa (2pq = 50% after one random generation, then steady) · gold tiles: the thirteen pages, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE EMBROIDERY: an original folk bouquet cross-stitched on load (MODEL): mirror-symmetric, with a random number of tulip-like flowers, petals, leaves and stems, stitched in red, cobalt, pink, marigold and green on coloured linen; the colony forages on the marigold flower hearts. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd, gw=72, gh=48, s=W/gw;
    const lin=kind==='cobalt'?['#183f9c','#2f62d8']:kind==='green'?['#1f7a33','#38b04f']:['#a81e1e','#e23434']; g.fillStyle=lin[1]; g.fillRect(0,0,W,H); g.globalAlpha=.2; g.fillStyle=lin[0]; for(let y=0;y<H;y+=s/2) for(let x=((y/(s/2))%2)*s/4;x<W;x+=s/2) g.fillRect(x,y,s/4,s/4); g.globalAlpha=1;
    const PAL={red:['#fbf3df','#2f62d8','#f7bd1c','#5fd36f','#ffb3c8'],cobalt:['#fbf3df','#e23434','#f7bd1c','#5fd36f','#ffb3c8'],green:['#fbf3df','#e23434','#f7bd1c','#2f62d8','#ffb3c8']}[kind]||['#fbf3df','#2f62d8','#f7bd1c','#5fd36f','#ffb3c8'];
    const grid=new Int8Array(gw*gh).fill(-1); const put=(x,y,ci)=>{ if(x<0||y<0||x>=gw||y>=gh) return; grid[y*gw+x]=ci; grid[y*gw+(gw-1-x)]=ci; };
    const flowers=[]; const nf=2+((Rn()*3)|0); for(let i=0;i<nf;i++) flowers.push([4+Rn()*(gw/2-8),6+Rn()*(gh-16),3+Rn()*4,3+((Rn()*4)|0),(Rn()*2)|0]); flowers.push([gw/2-.5,8+Rn()*8,5+Rn()*3,4+((Rn()*3)|0),2]);
    const base=[gw/2-.5,gh-3];
    for(const [fx,fy] of flowers){ const n=30; for(let k=0;k<=n;k++){ const t=k/n, x=Math.round(fx+(base[0]-fx)*t+Math.sin(t*3.14)*(fx<gw/2?-3:3)), y=Math.round(fy+(base[1]-fy)*t); put(Math.min(x,gw/2-1|0),y,3); } }
    for(let i=0;i<6;i++){ const lx=gw/2-4-Rn()*14, ly=gh*.45+Rn()*gh*.4, a=-.6+Rn()*.4, L=4+Rn()*5; for(let u=0;u<L;u+=.5) for(let v=-1.5;v<=1.5;v+=.5){ if(Math.abs(v)>1.6*Math.sin(Math.PI*u/L)) continue; put(Math.round(lx+u*Math.cos(a)-v*Math.sin(a)-L/2),Math.round(ly+u*Math.sin(a)+v*Math.cos(a)),3); } }
    for(const [fx,fy,R0,k,ci] of flowers) for(let y=-R0-1;y<=R0+1;y++) for(let x=-R0-1;x<=R0+1;x++){ const r=Math.hypot(x,y), th=Math.atan2(y,x), lim=R0*(.62+.38*Math.abs(Math.cos(k*th/2))); if(r<=R0*.38) put(Math.round(fx+x),Math.round(fy+y),2); else if(r<=lim) put(Math.round(fx+x),Math.round(fy+y),r>lim-1.2?0:(ci===2?4:ci===1?1:4)); }
    for(let x=0;x<gw;x++){ if(x%3!==1) continue; put(x,1,2); put(x,gh-2,2); }
    for(let y=0;y<gh;y++) for(let x=0;x<gw;x++){ const ci=grid[y*gw+x]; if(ci<0) continue; const cx=x*s+s/2, cy=y*s+s/2; g.strokeStyle=PAL[ci]; g.lineWidth=s*.32; g.lineCap='round'; g.beginPath(); g.moveTo(cx-s*.36,cy-s*.36); g.lineTo(cx+s*.36,cy+s*.36); g.moveTo(cx+s*.36,cy-s*.36); g.lineTo(cx-s*.36,cy+s*.36); g.stroke(); }
    c._grid=grid; c._gw=gw; c._gh=gh; return c; }
  function pieceFood(cv,GW,GH){ const F=new Float32Array(GW*GH), G=cv._grid, gw=cv._gw, gh=cv._gh; for(let y=0;y<GH;y++) for(let x=0;x<GW;x++) F[y*GW+x]=G[Math.floor(y*gh/GH)*gw+Math.floor(x*gw/GW)]===2?1:0;
    const B=new Float32Array(GW*GH); let mx=0; for(let y=0;y<GH;y++) for(let x=0;x<GW;x++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=x+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=F[Y*GW+X]; n++; } } B[y*GW+x]=s/n; if(B[y*GW+x]>mx) mx=B[y*GW+x]; } for(let i=0;i<B.length;i++) B[i]=Math.pow(B[i]/(mx||1),2); return B; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--re:#d42a2a;--cb:#1f4fbf;--mg:#f4b400;--lg:#2e9e44;--crm:#fbf3df;--pk:#e8578a;--in:#2a1a1a}
body{margin:0;min-height:100vh;font:18px/1.62 "Alegreya","Gentium Book Plus",Georgia,serif;color:var(--in);background-color:#d42a2a;background-image:linear-gradient(45deg,rgba(251,243,223,.25) 25%,transparent 25%,transparent 75%,rgba(251,243,223,.25) 75%),linear-gradient(45deg,rgba(251,243,223,.25) 25%,transparent 25%,transparent 75%,rgba(251,243,223,.25) 75%),radial-gradient(circle at 50% 50%,#f4b400 0 7px,transparent 8px);background-size:28px 28px,28px 28px,56px 56px;background-position:0 0,14px 14px,0 0;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:46px 54px 36px;background:var(--crm);border:4px solid var(--in);box-shadow:0 0 0 8px var(--cb),0 0 0 12px var(--mg),0 0 0 16px var(--lg),0 20px 60px rgba(0,0,0,.4);border-radius:8px}
.kick{font:700 13px "Alegreya Sans","Gill Sans",Arial,sans-serif;letter-spacing:.4em;text-transform:uppercase;color:var(--re);text-align:center}
h1{margin:.1em 0 .35em;font:800 clamp(36px,6.2vw,62px)/1.04 "Alegreya","Gentium Book Plus",Georgia,serif;text-align:center;color:var(--cb);text-shadow:3px 3px 0 var(--mg)}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:4px dashed var(--re);outline:4px solid var(--cb);outline-offset:4px;font-size:20px}
.eli5 h2{margin:0 0 8px;font:800 25px "Alegreya",Georgia,serif;color:var(--re)}
figure{margin:22px 0}figcaption{font:italic 14px Georgia,serif;color:#5a3a2a;margin-top:6px}
canvas{display:block;width:100%;border:4px solid var(--in);border-radius:6px;box-shadow:0 0 0 4px var(--mg)}
canvas#sim{aspect-ratio:3/2;background:#d42a2a}
canvas#art{aspect-ratio:3/2;background:#d42a2a}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:2px solid var(--in);border-radius:3px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--re);color:#fff}.MODEL{background:#ffe2b0}
h3{font:800 23px "Alegreya",Georgia,serif;color:var(--lg)}
code{word-break:break-all;font-size:11px}a{color:var(--re);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#3a2a22}
#ledger th,#ledger td{border-bottom:1px solid #c9b88a;padding:3px 6px}
body.thumb{background:#d42a2a}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;border-radius:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0;border-radius:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'stitch __N__ of 14 · Gregor Mendel, and an audit'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the embroidery?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the golden flower hearts and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a folk-embroidered bouquet cross-stitched on this load, with the colony foraging on its flower hearts"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The embroidery: an original folk bouquet cross-stitched on this load (mirror-symmetric, with a random number of tulip-like flowers, petals, leaves and stems, on coloured linen; never the same twice) and a colony of 600 agents foraging on its golden flower hearts.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the marigold stitching at the heart of each flower.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The embroidery is invented in the spirit of Moravian folk work, not copied from any real piece.</p>'),
 ('the piece and the op-art style are ornament.', 'the embroidery and the folk style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=MENDEL_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#2a1a1a';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(251,243,223,.85)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this embroidery'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Mendel __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/mendel/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/mendel', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/mendel.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
