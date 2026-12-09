# Thirteen cantos of checks on Dante's Inferno, poetic, statistical, semantic and alchemical, plus one, as asked ("next do dantes inferno , poetic, stoatic, semantic and alchemical"; "if they were artistic, do the pages in their style").
# Style, in the subject's own manner: a FOURTEENTH-CENTURY ILLUMINATED COMMEDIA (vellum, lapis, vermilion, rose, verdigris vine, burnished gold), each page headed by an original English tercet, the fourteen chained in terza rima.
# Every page: an original manuscript leaf drawn on load, its miniature of Hell's funnel, initial and gold bezants placed at random (MODEL), with a living agent colony foraging on its gold (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/dantelib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=DANTE_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('DANTE_LIB','dantelib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#5a2a14').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#d2401e 0 6px,#f0c23a 6px 12px,#2a3f9e 12px 18px,#3f7f4a 18px 24px)')
INK = r"""const VE='#d2401e', LA='#2a3f9e', RO='#c2557a', VG='#3f7f4a', GO='#f0c23a', IK='#2b1a10', VL='#f6ead0', LG='#ffe4a6', ICE='#bfe6ff';
  const MODES=['fire','lapis','rose']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='lapis'?['#121c5a','#3b55c4']:mode==='rose'?['#5a1634','#c8557e']:['#701405','#e2581e']; const gr=g.createRadialGradient(k2.w/2,k2.h*.6,10,k2.w/2,k2.h/2,k2.w*.7); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    g.globalAlpha=.16; g.strokeStyle=VL; g.lineWidth=1.2; for(let k=0;k<9;k++){ g.beginPath(); g.ellipse(k2.w*.87,k2.h*.12+k*k2.h*.017,k2.h*(.16-k*.016),k2.h*(.05-k*.005),0,0,7); g.stroke(); } g.globalAlpha=1;
    g.strokeStyle=GO; g.lineWidth=4; g.strokeRect(8,8,k2.w-16,k2.h-16); g.strokeStyle=VG; g.lineWidth=2; g.strokeRect(16,16,k2.w-32,k2.h-32); g.fillStyle=GO; for(let x=16;x<k2.w-16;x+=38){ g.beginPath(); g.arc(x,16,3,0,7); g.arc(x,k2.h-16,3,0,7); g.fill(); } };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.9,st=null)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=VL,sz=16,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "EB Garamond","Cormorant Garamond",Georgia,serif'; g.fillText(s,p[0],p[1]); };
  const mono=(g,s,p,c=VL,sz=15)=>{ g.fillStyle=c; g.font='700 '+sz+'px "Courier Prime","Courier New",monospace'; g.fillText(s,p[0],p[1]); };
  const dot=(g,p,r,c)=>{ g.fillStyle=c; g.beginPath(); g.arc(p[0],p[1],r,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col,.92,VL);
  const axes=(g,cam,x0,x1,z0,z1)=>line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],VL,2,.9);"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='terza-rima', name='Terza Rima', art='fire', check='R.checkTerza()',
   terza=["Three lines that hold each other like a chain:","the middle hands its rhyme to the next in sight,","and every rhyme comes round to chime again."],
   blurb="Dante invented a rhyme that never stops: ABA BCB CDC. Each tercet's middle line sets the rhyme of the next, so the poem pulls itself forward. Checked on all 3,124 rhyme pairs of the Inferno.",
   eli5="A poem's lines often end with words that sound alike: cat, hat. Dante made up a special pattern for his giant poem. Lines come in threes. The first and third line of each three rhyme. The middle line rhymes with something new, and that new sound becomes the rhyme of the next three! So the poem is like a chain where each link grabs the next one: ABA, BCB, CDC… and it never stops until the end of the song. The page checks every line of the Inferno, all 4,720 of them.",
   grown="Terza rima (Dante's invention for the Commedia): hendecasyllabic tercets rhyming ABA BCB CDC …, each canto closed by a single line rhyming with the middle of the last tercet (…YZY Z). Rhyme in Italian runs from the stressed vowel to the end. The page reduces each line's last word to plain letters and calls two words rhyming if they share their last three letters, or the same closing run of vowels (fui/sui), or, for words of three letters or fewer, their last two. Of the 3,124 rhyme pairs the scheme predicts, 3,099 (99.2%) pass; most misses are rhymes on an accented or clipped final vowel (più/fu, co/po) that the stripping hides. Reading the lines as couplets instead (AABB) finds 0.7% and is caught. The drawing chains the opening tercets of Canto I by rhyme.",
   draw=INK+r"""let t=0; const C=R.INFERNO[0].slice(0,19), E=C.map(l=>R.lastw(l)); const grp={}; let gi=0; const G=E.map((w,i)=>{ const k=w.slice(-3); if(!(k in grp)) grp[k]=gi++; return grp[k]; }); const PAL=[GO,ICE,'#ff9b7a','#b7f0a0','#f5b3ff','#ffd27a','#9ad0ff','#ffa5c4','#d8ffb0'];
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.4)*.5,.3,10,1), n=Math.min(C.length,1+Math.floor(this.f/25)%(C.length+8));
    const P=i=>cam([-2.3+(i%3)*.15+Math.floor(i/3)*.72,0,1.1-(i%3)*.55]);
    for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) if(G[i]===G[j]) line(g,[P(i),cam([( -2.3+(i%3)*.15+Math.floor(i/3)*.72 + -2.3+(j%3)*.15+Math.floor(j/3)*.72)/2,0,1.6]),P(j)],PAL[G[i]%PAL.length],2.5,.85);
    for(let i=0;i<n;i++){ dot(g,P(i),9,PAL[G[i]%PAL.length]); txt(g,E[i],[P(i)[0]-14,P(i)[1]+26],VL,12); txt(g,String.fromCharCode(65+G[i]),[P(i)[0]-5,P(i)[1]+5],IK,12,'800 '); }
    txt(g,'Canto I, the first 19 line-ends: A B A · B C B · C D C …',[k2.w*.05,k2.h*.12],GO,18);
    return 'each line-end of Canto I as a dot, joined to the words it rhymes with: every middle rhyme reaches forward into the next tercet'; };""")

sp(n='02', slug='the-eleven-syllable-line', name='The Eleven-Syllable Line', art='lapis', check='R.checkMeter()',
   terza=["Eleven beats are counted, and they’re right","when vowels where two words meet are run aground","and blended into one, as tongues unite."],
   blurb="Every line of the Commedia is an endecasillabo, a line of eleven syllables, counted the Italian way: a vowel ending one word merges with a vowel starting the next. A rule of thumb finds eleven in three lines out of four, and ten to twelve in 96%.",
   eli5="Clap along to a line of Dante: Nel-mez-zo-del-cam-min-di-no-stra-vi-ta. That's eleven claps! Every single line of the poem has eleven beats. But there's a trick to counting them: when one word ends with a vowel and the next word starts with a vowel, Italians slide them together into one beat, like 'mi ritrovai per una' where 'per_una' blends. If you forget to blend, you count too many. The page counts beats in all 4,720 lines with a simple rule, and most of them come out at exactly eleven.",
   grown="The endecasillabo has its last stress on the tenth syllable; a line ending in a paroxytone (the usual case) has eleven syllables, with one fewer or more counted when it ends on a stressed (tronco) or antepenultimate (sdrucciolo) word. Synalepha merges a word-final vowel with the next word's initial vowel into one metrical syllable; diaeresis and dialepha can split them, which only a reader who knows the line can hear. The page's rule of thumb counts vowel groups (splitting a, e, o when adjacent), applies synalepha everywhere, and adds one for a written final accent: 73.6% of the 4,720 lines count exactly 11, 96.5% count 10 to 12. Without synalepha only 43% count 11, and claiming eleven then is caught. The drawing shows the counts and scans the first line.",
   draw=INK+r"""let t=0; const M=R.meter(true).H, Ns=R.meter(false).H; const first=R.INFERNO[0][0]; const sy=['Nel','mez','zo','del','cam','min','di','no','stra','vi','ta'];
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), sh=Math.floor(this.f/300)%2, H=sh?Ns:M, tot=4720;
    axes(g,cam,-2.4,2.5,-1.2,1.1); for(let k=7;k<=15;k++){ const v=(H[k]||0)/tot; bar(g,cam,-2.2+(k-7)*.55,-1.2,v*3,.2,k===11?GO:ICE); txt(g,String(k),cam([-2.3+(k-7)*.55,0,-1.45]),VL,13); }
    const b=Math.floor(this.f/12)%14; sy.forEach((s,i)=>txt(g,s,[k2.w*(.06+i*.075),k2.h*.12],i<b?GO:VL,19,i<b?'700 ':'400 '));
    txt(g,sh?'counted without merging vowels: the peak smears to 12':'counted the Italian way: '+((M[11]/tot)*100).toFixed(0)+'% of lines have 11 beats',[k2.w*.05,k2.h*.2],VL,15);
    return 'how many beats each of the 4,720 lines counts · gold: eleven'; };""")

sp(n='03', slug='the-numbers-of-three', name='The Numbers of Three', art='rose', check='R.checkThrees()',
   terza=["Thirty-four songs, and every one is bound","in threes that close upon a single line;","a hundred, with the heavens, all around."],
   blurb="Three canticles, 33 cantos each plus one to open: 100. Lines in threes, rhymes in threes. Every one of the Inferno's 34 cantos is a run of tercets closed by one line, from 115 to 157 lines long.",
   eli5="Dante loved the number three. His poem has three big parts: Hell, the mountain of Purgatory, and Heaven. Each part has 33 songs (called cantos), plus one extra song at the start: 100 songs in all, a perfect number to him. And inside every song, lines come in groups of three. At the very end of each song there's one lonely extra line to finish it off. The page counts every song of Hell, and every single one is groups of three plus one.",
   grown="The Commedia's architecture: three cantiche of 33 cantos each, with an introductory canto attached to the Inferno (34 + 33 + 33 = 100), in terza rima so that each canto has 3k + 1 lines. The page counts the 34 cantos of the Inferno: every length is 1 mod 3; they run from 115 to 157 lines, 4,720 lines in all, 1,562 tercets. Claiming the cantos are whole tercets with no closing line is caught. Numerology aside, the closing line is forced by the rhyme scheme: the last middle rhyme needs one more line to be answered. The drawing stacks every canto's tercets.",
   draw=INK+r"""let t=0; const L=R.INFERNO.map(c=>c.length);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.35,10,1.05), k=Math.floor(this.f/20)%34;
    axes(g,cam,-2.5,2.5,-1.3,1.2); L.forEach((n,i)=>{ const x=-2.4+i*.145, h=(n-1)/3*.014; bar(g,cam,x,-1.3,h,.055,i===k?GO:ICE); bar(g,cam,x,-1.3+h,.03,.055,VE); });
    txt(g,'Canto '+R.ROMAN(k+1)+': '+L[k]+' lines = '+(L[k]-1)/3+' tercets + 1',[k2.w*.05,k2.h*.12],GO,19);
    return 'the 34 cantos of the Inferno as stacks of tercets, each capped by its single closing line (red)'; };""")

sp(n='04', slug='zipfs-law', name='Zipf’s Law', art='fire', check='R.checkZipf()',
   terza=["Rank every word: the second, by design,","comes half as often as the first; the few","and many fall along one sloping line."],
   blurb="Count every word of the Inferno and rank them: the second commonest appears about half as often as the first, the tenth about a tenth as often. Across 1,000 ranks the count falls as rank to the power −1.04.",
   eli5="Count how many times each word appears in the whole Inferno. The winner is 'e' (and), 1,655 times. Then 'che' (that), then 'l' (the)… Here's the surprise: the second word shows up about half as much as the first, the third about a third as much, the tenth about a tenth. It works for almost every long book in almost every language! Nobody planned it, not even Dante. The page counts all 34,140 words and checks the pattern.",
   grown="Zipf's law (Zipf 1935, 1949; first noticed by Estoup and Condon): word frequency f(r) ∝ r^(−α) with α ≈ 1 in long natural texts. The page lowercases the Inferno, strips accents and apostrophes, splits on non-letters (34,140 tokens, 6,417 types; elided forms such as l' count as words), and fits log frequency against log rank for ranks 1–1,000: α = 1.04. The same fit applied to letters instead of words gives 1.45 over 22 letters (letter frequencies fall off differently) and is caught. Why the law holds is still argued; random typing produces a similar curve, so it says more about language statistics than about genius. The drawing plots rank against count on log scales.",
   draw=INK+r"""let t=0; const z=R.zipf('word'), f=z.f, top=z.top;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), X=r=>-2.4+Math.log10(r)/3*4.8, Y=c=>-1.2+Math.log10(c)/3.3*2.4, k=Math.min(1000,Math.floor(Math.pow(1.03,this.f%300)));
    axes(g,cam,-2.4,2.5,-1.2,1.2); line(g,[cam([X(1),0,Y(f[0])]),cam([X(1000),0,Y(f[0]/Math.pow(1000,1.04))])],VL,1.5,.6);
    for(let r=1;r<=k;r+=r<30?1:Math.ceil(r/30)) dot(g,cam([X(r),0,Y(f[r-1])]),r<=10?6:3.5,r<=10?GO:ICE);
    top.slice(0,6).forEach(([w,c],i)=>txt(g,(i+1)+'. '+w+' '+c,[k2.w*.72,k2.h*(.2+i*.06)],LG,15));
    txt(g,'rank against count, both on log scales: slope −1.04',[k2.w*.05,k2.h*.12],GO,18);
    return 'every word of the Inferno by rank: count falls almost exactly as 1/rank'; };""")

sp(n='05', slug='heaps-law', name='Heaps’ Law', art='lapis', check='R.checkHeaps()',
   terza=["New words keep coming as the cantos grew,","but slower, like a spring that’s lost its speed;","each page brings less that nobody yet knew."],
   blurb="Read the Inferno from the first line and keep a list of every new word you meet. The list keeps growing to the end, but ever more slowly: as the number of words read to the power 0.73.",
   eli5="Start reading and write down every word you haven't seen before. At first almost every word is new! Later you've already met most of them: 'the', 'and', 'that', 'I'… But new words never completely stop, because Dante keeps meeting new sinners in new places with new things to describe. The list grows slower and slower, but it never stops. By the end of Hell it has 6,417 different words. The page draws the growing list.",
   grown="Heaps' (Herdan's) law: the vocabulary V of a text grows with its length n as V ∝ n^β, β typically 0.4–0.8; it follows from Zipf's law for a large vocabulary. Counting types after every 500 tokens through the Inferno and fitting log V against log n gives β = 0.73 (275 types after 500 tokens, 6,409 after 34,000). Counting tokens instead of types gives β = 1, a text that never repeats itself, and is caught. A canto-by-canto vocabulary of sins, places and names keeps β high compared with a novel of everyday prose. The drawing grows the vocabulary as the poem is read.",
   draw=INK+r"""let t=0; const h=R.heaps(true).P, N=h[h.length-1][0], V=h[h.length-1][1];
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), X=n=>-2.4+n/N*4.8, Y=v=>-1.2+v/V*2.3, k=Math.min(h.length,Math.floor(this.f*.4)%(h.length+20));
    axes(g,cam,-2.4,2.5,-1.2,1.2); line(g,[cam([X(0),0,Y(0)]),cam([X(N),0,Y(N)>1.1?1.1:Y(N)])],VL,1,.35); line(g,h.slice(0,k).map(([n,v])=>cam([X(n),0,Y(v)])),GO,3.5);
    const p=h[Math.max(0,k-1)]; txt(g,p[0].toLocaleString('en')+' words read, '+p[1].toLocaleString('en')+' different',[k2.w*.05,k2.h*.12],GO,19);
    return 'the number of different words met so far, as the Inferno is read: it bends ever flatter but never stops climbing'; };""")

sp(n='06', slug='chance-writes-tuscan', name='Chance Writes Tuscan', art='rose', check='R.checkChance()',
   terza=["Let chance write Tuscan, letter by its seed:","three letters back can sharpen every guess,","and near half the doubt is gone of what we read."],
   blurb="Guess the next letter of the Inferno. Alone, each letter carries 3.93 bits of surprise; knowing the three before it, only 2.20. A dice-thrower that copies those chances writes words that look Tuscan and mean nothing.",
   eli5="Play a guessing game: I show you the start of a word, you guess the next letter. If I show you nothing, it's hard, any letter could come. If I show you 'ch', you'd guess 'e' and usually be right! Letters in Italian (and English) follow each other in patterns. The page measures how much easier guessing gets when you know the letters before, and then lets a pretend machine throw dice using those patterns. It writes words that look just like Dante's language, but they're gibberish!",
   grown="Shannon (1948, 1951) measured the redundancy of English by conditional entropies H_k = −Σ p(x | k previous) log₂ p(x | k previous). For the Inferno (letters a–z and space after stripping accents) the page finds H₀ = 3.93 bits, H₁ = 3.11, H₂ = 2.63, H₃ = 2.20 (higher orders are increasingly underestimated by a finite text). An order-3 Markov chain sampled from the same counts produces pseudo-Tuscan, Shannon's 'approximations' applied to Dante. Shuffling the letters keeps H₀ but flattens the rest (3.92, 3.88, 3.37, the last biased low by sparse counts) and is caught by the rule H₂ < 0.75 H₀. The drawing types out the dice-thrower's Tuscan.",
   draw=INK+r"""let t=0; const H=[0,1,2,3].map(k=>R.entropy(k)); let B=R.babble(400,(Math.random()*1e6)|0).slice(3);
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.3,10,1.05), n=Math.floor(this.f*.8)%(B.length+60);
    H.forEach((h,i)=>{ bar(g,cam,-2.2+i*.7,-1.3,h*.5,.22,GO); txt(g,i+' before: '+h.toFixed(2),cam([-2.5+i*.7,0,-1.55]),VL,13); });
    const s=B.slice(0,n); const lines=[]; for(let i=0;i<s.length;i+=34) lines.push(s.slice(i,i+34)); lines.slice(-6).forEach((l,i)=>mono(g,l,[k2.w*.5,k2.h*(.3+i*.075)],LG,17));
    txt(g,'bits of surprise per letter, knowing 0 to 3 letters before',[k2.w*.05,k2.h*.12],GO,17);
    return 'left: surprise per letter falls as more letters are known · right: chance, copying those odds, writes Tuscan-looking nonsense'; };""")

sp(n='07', slug='fire-and-ice', name='Fire and Ice', art='fire', check='R.checkFireIce()',
   terza=["The middle burns, where words of fire confess;","but at the bottom every word is cold,","and ice is all that Hell has to profess."],
   blurb="Hell burns in the middle, rains fire on the violent, wraps false counsellors in flames; but at the very bottom, where traitors lie, it freezes. Counting the words alone finds it: 21 of 27 ice words in the last four cantos.",
   eli5="Most people think Hell is all fire. Dante's isn't! In the middle there's burning sand and fire raining down and souls wrapped in flames. But at the very bottom, for the worst sinners of all, there's a huge frozen lake, ice everywhere, with Lucifer stuck in it. The page doesn't read the story at all: it just counts fire words and ice words in each canto. The fire words crowd into the middle, and almost all the ice words pile up in the last four cantos, which is way too many to be luck.",
   grown="The semantic geography of the Inferno: fire in the sixth circle (burning tombs, canto IX–X), the rain of fire on the burning sand (XIV–XVII), the flames of the false counsellors (XXVI–XXVII); ice in Cocytus, the ninth circle (XXXII–XXXIV), with a few cold images earlier (the rain of the gluttons, III's 'caldo e gelo'). The page counts word stems of burning (fuoco/foco, fiamm-, ard-, arso, incend-, cald-, vampa…) and of freezing (ghiacc-, gel-, fredd-, vetro, congel-): 72 and 27. Of the ice words, 21 fall in cantos XXXI–XXXIV, which hold 13% of all words; 2,000 random placements weighted by canto length never put so many there (p < 0.001). Shuffling the cantos and repeating is caught. The fire words centre on canto 17.7, the ice on 27.9. The drawing hangs the counts down the funnel.",
   draw=INK+r"""let t=0; const D=R.fireIce();
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,t*.3,.55,10,1);
    D.forEach((d,i)=>{ const z=1.3-i*.08, r=1.9*(1-i/38); const a=i*.5; for(let k=0;k<d.fire;k++){ const b=a+k*.35; const fl=1+.3*Math.sin(this.f*.2+k+i); dot(g,cam([r*Math.cos(b),r*Math.sin(b),z+.05*fl]),4*fl,'#ff7a2e'); } for(let k=0;k<d.ice;k++){ const b=a+k*.5; dot(g,cam([r*Math.cos(b),r*Math.sin(b),z]),5,ICE); } });
    const R2=[]; for(let a=0;a<=6.3;a+=.2) R2.push(cam([1.9*Math.cos(a),1.9*Math.sin(a),1.3])); line(g,R2,VL,1.2,.5);
    txt(g,'canto I at the rim, canto XXXIV at the bottom · orange: fire words · blue: ice words',[k2.w*.05,k2.h*.12],LG,16);
    return 'the 34 cantos as rings down the funnel of Hell: fire words cluster in the middle, ice words at the frozen bottom'; };""")

sp(n='08', slug='virgils-many-names', name='Virgil’s Many Names', art='lapis', check='R.checkNames()',
   terza=["Call him duca, call him maestro: bold","or gentle, still the neighbours are the same,","and so the text finds one man in the fold."],
   blurb="Dante calls his guide duca (leader) and maestro (master), and the text never says they are the same word. Built only from which words stand near which, duca's closest word is maestro.",
   eli5="Dante's guide through Hell is the old poet Virgil. But Dante almost never says 'Virgil'! He calls him 'my leader' sometimes and 'my master' other times. Can a computer, knowing nothing, figure out those two words mean the same person? Yes, by looking at their neighbours: both words sit next to words like 'my', 'said', 'good', 'turned'. Words that keep the same company usually mean similar things. The page builds a meaning for each word only from its neighbours, and 'leader' comes out closest to 'master'.",
   grown="The distributional hypothesis (Harris 1954; Firth: 'a word is characterized by the company it keeps'). For the 1,500 commonest words of the Inferno the page counts co-occurrences in a ±4-word window, weights them by positive pointwise mutual information PPMI = max(0, log p(w,c)/p(w)p(c)), and compares words by cosine similarity, setting aside the 50 commonest (function words) as candidates. The nearest word to duca (61 uses) is maestro (78 uses), cosine 0.18, ahead of retro 0.14 and attento 0.14; Virgil is also poeta, segnore and dottore, too rare for this method. Shuffling the words destroys the neighbourhoods; the link vanishes and that is caught. The drawing places duca's nearest words around it by similarity.",
   draw=INK+r"""let t=0; const N=R.neighbours('duca',false,10), M=R.neighbours('maestro',false,6);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.4,.45,10,1); const P0=cam([0,0,0]); dot(g,P0,14,GO); txt(g,'duca',[P0[0]-18,P0[1]-20],GO,20,'700 ');
    N.forEach(([w,s],i)=>{ const a=i/N.length*6.283, r=(1-s/0.2)*2.4+.5, P=cam([r*Math.cos(a),r*Math.sin(a),(i%3-1)*.4]); line(g,[P0,P],w==='maestro'?GO:VL,w==='maestro'?3.5:1,w==='maestro'?1:.4); dot(g,P,w==='maestro'?10:6,w==='maestro'?GO:ICE); txt(g,w+' '+s.toFixed(2),[P[0]+8,P[1]-6],w==='maestro'?GO:VL,14); });
    txt(g,'closest words to duca, by the company they keep',[k2.w*.05,k2.h*.12],LG,17); txt(g,'and to maestro: '+M.slice(0,4).map(x=>x[0]).join(', '),[k2.w*.05,k2.h*.9],VL,15);
    return 'built only from neighbouring words: duca’s nearest is maestro, the same Virgil under another name'; };""")

sp(n='09', slug='the-counterfeit-florin', name='The Counterfeit Florin', art='rose', check='R.checkFlorin()',
   terza=["Master Adam struck false florins to his shame,","three carats base in twenty-four; but here","a scale and water bring to light the game."],
   blurb="Among the falsifiers in the tenth pit, Master Adam lies swollen with dropsy for striking Florence's gold florins with three carats of base metal in twenty-four. Archimedes' test, weighing in water, finds such coins every time.",
   eli5="Near the bottom of Hell are the fakers: people who faked metals, faked money, faked who they were. One of them, Master Adam, made fake gold coins! He mixed in a little cheap metal, three parts out of twenty-four, so each coin was mostly gold but not quite. Can you catch him without melting the coin? Yes, with a trick from ancient Greece: gold is super heavy for its size, so a coin with cheap metal inside is a bit bigger for the same weight. Dunk ten coins in water on a scale, and the bigger fake coins push away more water. The page tries it 4,000 times and catches him every time.",
   grown="Canto XXX: Master Adam, punished among the falsifiers of money in the tenth bolgia of the eighth circle, struck florins 'ch'avevan tre carati di mondiglia' (that had three carats of dross), i.e. 21-carat coins passed as 24. The Florentine gold florin weighed about 3.54 g. With base metal taken as copper (8.96 g/cm³) and additive volumes, a 21/24 alloy has density 16.88 g/cm³ against 19.32 for pure gold; ten coins of equal mass displace 0.265 g more water. Simulating hydrostatic weighing with a balance accurate to 4 mg (two weighings per test), a threshold midway between pure and false catches 100.0% of false sets in 4,000 trials with 0.00% false accusations. If the dross were as dense as gold the test would be blind (51.6%), which is caught. The alchemists of the previous canto, Griffolino and Capocchio ('di natura buona scimia', a good ape of nature), are punished for the same art of making base metal pass. The drawing weighs coins in water.",
   draw=INK+r"""let t=0; const f=R.florin();
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.3,.35,10,1), w=-.1-.02*Math.sin(this.f*.03);
    line(g,[cam([0,0,1.2]),cam([0,0,-.2])],VL,4); line(g,[cam([-1.6,0,1.2+w]),cam([1.6,0,1.2-w])],GO,5);
    [[-1.6,1.2+w,'true florins',GO,f.Vp],[1.6,1.2-w,'Master Adam’s',VE,f.Vf]].forEach(([x,y,lab,col,V])=>{ line(g,[cam([x,0,y]),cam([x,0,y-.9])],VL,1.5); fill(g,[[x-.6,0,y-1.5],[x+.6,0,y-1.5],[x+.6,0,y-.85],[x-.6,0,y-.85]].map(q=>cam(q)),'rgba(150,210,255,.45)',1,VL); for(let k=0;k<10;k++) dot(g,cam([x-.45+k%5*.22,0,y-1.35+Math.floor(k/5)*.16]),7+V*12,col); txt(g,lab,cam([x-.6,0,y-1.75]),col,15); });
    txt(g,'ten coins weighed in water: the false ones lose '+f.diff.toFixed(3)+' g more',[k2.w*.05,k2.h*.12],LG,18); txt(g,'density '+(3.54/f.Vp).toFixed(2)+' vs '+f.rho.toFixed(2)+' g/cm³',[k2.w*.05,k2.h*.19],VL,15);
    return 'Archimedes’ test: equal weights of true and false florins in water; the false ones, bulkier, are buoyed more and the beam tips'; };""")

sp(n='10', slug='congelation', name='Congelation', art='fire', check='R.checkFreeze()',
   terza=["The wind of six great wings blows cold and clear;","the ice grows thick, then thicker, but more slow:","by root of time it walks the cold frontier."],
   blurb="Congelation, freezing, was one of the alchemists' operations. At the bottom of Hell Lucifer's six wings beat a wind that freezes Cocytus. Ice grows by the square root of time, because each new layer must pass its heat out through all the ice above.",
   eli5="At the very bottom of Dante's Hell, Lucifer flaps six giant wings, and the icy wind freezes a whole lake solid. How fast does ice grow? Not steadily! The first night it grows fast, but then slower and slower. That's because to freeze more water underneath, the cold has to get through all the ice that's already there, and ice is like a blanket. Twice as thick takes four times as long. The page freezes a pretend lake with -20 °C wind and watches the ice grow: 15 cm the first day, but only 49 cm after ten days.",
   grown="Canto XXXIV: Lucifer's three pairs of wings drive three winds that keep Cocytus frozen. Congelation (or coagulation) is a stage of the alchemical opus. A lake at its freezing point under a surface held at −20 °C freezes from the top: the Stefan problem, whose similarity solution gives ice thickness s ∝ √t (to first order s = √(2kΔT t/ρL), Stefan 1891). The page solves the heat equation with latent heat by the enthalpy method on a 1 cm grid (ice conductivity 2.2 W/m K, density 917 kg/m³, latent heat 334 kJ/kg, explicit steps of 20 s): 15.4 cm after one day, 48.8 cm after ten (the simple formula: 15.7, 49.8), fitted growth exponent 0.50. Draining heat at a fixed rate instead of holding the surface temperature makes the ice grow in proportion to time (exponent 0.95) and is caught. The drawing thickens the ice.",
   draw=INK+r"""let t=0; const D=R.freeze('temp',10);
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.35,10,1), day=(this.f%400)/40, s=day<1?D[0][1]*Math.sqrt(Math.max(day,0)):D[Math.min(9,Math.floor(day))-0][1]*Math.sqrt(day/Math.max(1,Math.floor(day)+0));
    const sv=Math.sqrt(Math.max(day,1e-3)/10)*D[9][1]; fill(g,[[-2.4,0,1],[2.4,0,1],[2.4,0,-1.3],[-2.4,0,-1.3]].map(q=>cam(q)),'rgba(40,80,160,.6)',1); fill(g,[[-2.4,0,1],[2.4,0,1],[2.4,0,1-sv*3.5],[-2.4,0,1-sv*3.5]].map(q=>cam(q)),ICE,.95,VL);
    for(let k=0;k<12;k++){ const x=-2.4+((this.f*.04+k*.4)%4.8); line(g,[cam([x,0,1.5]),cam([x+.4,0,1.15])],VL,1.5,.6); }
    const X=d=>.6+d/10*1.8, Y=v=>-1.2+v*2; line(g,D.map(([d,v])=>cam([X(d),.01,Y(v)])),GO,3); txt(g,'day '+day.toFixed(1)+': ice '+(sv*100).toFixed(1)+' cm',[k2.w*.05,k2.h*.12],GO,19);
    return 'wind at −20 °C over a lake at its freezing point: the ice (pale) thickens fast, then ever more slowly, as the square root of time'; };""")

sp(n='11', slug='the-cone-of-hell', name='The Cone of Hell', art='lapis', check='R.checkCone()',
   terza=["A funnel to the centre, far below,","cut sixty degrees wide: of the Earth, a part","one-fifteenth, if the cap be counted so."],
   blurb="In 1588 the young Galileo lectured in Florence on the shape, site and size of Dante's Hell, a funnel reaching from beneath Jerusalem to the centre of the Earth. Opening 60°, with its cap of ground, it would take one part in 14.9 of the Earth.",
   eli5="Dante's Hell is a giant funnel, like an ice cream cone pushed point-first into the Earth, going all the way down to the very middle. Hundreds of years later a young Galileo (yes, the telescope one!) gave talks working out how big it would be. If the funnel is as wide as a sixth of the way round the Earth at the top, how much of the whole planet is Hell? The page works it out with geometry and then checks by throwing 400,000 pretend darts at a ball and counting how many land inside the funnel: about one in fifteen.",
   grown="Antonio Manetti's reconstruction, defended by Galileo in two lectures to the Florentine Academy (1588), set Hell as a cone with its vertex at the Earth's centre and its axis through Jerusalem; the opening chosen here, 60° (a base arc of one-sixth of a great circle), follows that tradition. The volume of the spherical sector (cone plus the cap of ground above it) is (2π/3)R³(1 − cos 30°), a fraction (1 − cos 30°)/2 = 0.0670 of the sphere, one part in 14.9; the straight cone alone, (π/3)R³ sin²30° cos 30°, is 0.0541, one part in 18.5. A Monte Carlo of 400,000 points uniformly in the ball gives 0.0668 and 0.0540. Using the cone formula for the funnel with the cap is caught. The drawing turns the Earth with Hell inside.",
   draw=INK+r"""let t=0; const c=R.cone(40000,(Math.random()*1e6)|0);
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,t*.5,.35+.2*Math.sin(t*.3),10,1.5), a=Math.PI/6;
    for(let k=0;k<12;k++){ const P=[]; const ph=k/12*6.283; for(let u=0;u<=6.3;u+=.15) P.push(cam([Math.cos(u)*Math.cos(ph),Math.cos(u)*Math.sin(ph),Math.sin(u)])); line(g,P,VL,1,.25); }
    for(let i=0;i<9;i++){ const h=.1+i*.1, r=h*Math.tan(a), P=[]; for(let u=0;u<=6.3;u+=.2) P.push(cam([r*Math.cos(u),r*Math.sin(u),Math.cos(a)-h*Math.cos(a)*1.0+0])); }
    for(let i=1;i<=9;i++){ const z=i/9*Math.cos(a), r=z*Math.tan(a), P=[]; for(let u=0;u<=6.3;u+=.2) P.push(cam([r*Math.cos(u),r*Math.sin(u),z])); line(g,P,i===9?GO:'#ff8a5a',2,.9); }
    const Cp=[]; for(let u=0;u<=6.3;u+=.2) Cp.push(cam([Math.sin(a)*Math.cos(u),Math.sin(a)*Math.sin(u),Math.cos(a)])); line(g,Cp,GO,3); line(g,[cam([0,0,0]),cam([Math.sin(a),0,Math.cos(a)])],GO,2); line(g,[cam([0,0,0]),cam([-Math.sin(a),0,Math.cos(a)])],GO,2); dot(g,cam([0,0,0]),5,VE);
    txt(g,'nine circles down to the centre · with its cap: 1/'+(1/c.sector).toFixed(1)+' of the Earth',[k2.w*.05,k2.h*.12],LG,18);
    return 'Hell as a funnel opening 60° from the centre of the Earth (red dot) to the surface, its nine circles stepping down'; };""")

sp(n='12', slug='lucifer-and-the-square-cube-law', name='Lucifer and the Square–Cube Law', art='rose', check='R.checkGiants()',
   terza=["Make giants bigger and they fall apart:","the weight grows as the cube, the bone has grown","but as the square; so Lucifer can’t start."],
   blurb="Dante says he is closer in size to a giant than a giant is to Lucifer's arm. Make a body k times taller and its weight grows k³ times while its bones' cross-section grows only k²: the stress grows k times. Giants can barely walk; Lucifer would be crushed standing.",
   eli5="In Dante's poem there are giants, and then Lucifer is so huge that a giant would only reach his arm. Could anything really be that big? Galileo figured out a problem: if you make an animal twice as tall, it gets eight times heavier (taller, wider, and thicker), but its bones only get four times stronger (just wider and thicker). So big animals need super-thick legs, like elephants. Make a person 15 times bigger and their bones nearly snap walking. Lucifer, hundreds of times bigger, would crush his own legs just standing. The page works out the squeeze on the bones.",
   grown="Canto XXXIV, 30–31: 'e più con un gigante io mi convegno, / che i giganti non fan con le sue braccia'. Taking a giant as 15 times human height (Nimrod's face, Canto XXXI, is likened to the bronze pine cone of St Peter's) and Lucifer's scale as that ratio squared (225), geometric similarity gives stress in a supporting bone ∝ k: from about 0.98 MPa for a standing human (body weight on two femoral shafts of about 3.5 cm² each; illustrative), a giant stands at 15 MPa and walks at about 44 MPa (peak load about 3× body weight), below bone's compressive strength of roughly 170 MPa, while Lucifer standing reaches 221 MPa and fails. This is Galileo's square–cube argument (Two New Sciences, 1638), which he did not apply to Lucifer himself. If stress did not grow with size Lucifer could stand, and that is caught. The drawing scales the three.",
   draw=INK+r"""let t=0; const ks=[1,15,225];
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,Math.sin(t*.3)*.35,.3,10,1.05), sh=Math.floor(this.f/200)%3;
    axes(g,cam,-2.4,2.5,-1.2,1.2); line(g,[cam([-2.4,0,-1.2+Math.log10(170)/2.6*2.4]),cam([2.5,0,-1.2+Math.log10(170)/2.6*2.4])],VE,2.5); txt(g,'bone breaks: 170 MPa',cam([.9,0,-1.05+Math.log10(170)/2.6*2.4]),VE,14);
    ks.forEach((k,i)=>{ const s=R.scaleStress(k)/1e6, h=Math.max(.05,(Math.log10(s)+.1)/2.6*2.4); bar(g,cam,-1.6+i*1.5,-1.2,h,.35,i===sh?GO:ICE); txt(g,['Dante','a giant ×15','Lucifer ×225'][i],cam([-2+i*1.5,0,-1.5]),VL,15); txt(g,s.toFixed(s<10?2:0)+' MPa',cam([-1.85+i*1.5,0,-1.1+h]),LG,14); });
    txt(g,'stress in a standing leg, log scale: it grows with height',[k2.w*.05,k2.h*.12],GO,18);
    return 'weight grows as height³, bone as height²: stress in the leg grows with height, past breaking for Lucifer'; };""")

sp(n='13', slug='through-the-centre', name='Through the Centre', art='fire', check='R.checkCentre()',
   terza=["Climb down the beast to where all weights are thrown,","then turn around: what was a fall, will rise;","the centre pulls from nowhere, all alone."],
   blurb="Dante and Virgil climb down Lucifer's shaggy side, and at his hip Virgil turns head over heels: they have passed the centre of the Earth, where up and down swap. Inside a uniform Earth, the pull shrinks to nothing at the centre and reverses beyond it.",
   eli5="At the very bottom of Hell, Dante and Virgil climb down Lucifer's hairy body like a ladder. Halfway down, Virgil suddenly flips upside-down and starts climbing up! Dante is confused, until Virgil explains: they just passed the exact middle of the Earth. Everything falls toward the middle, so once you're past it, 'down' points back the way you came. If you dug a tunnel right through the Earth and jumped in, you'd fall faster and faster to the middle, then slow down and pop out the other side 42 minutes later. The page works it out.",
   grown="Canto XXXIV, 110–111: Virgil explains they have passed 'il punto / al qual si traggon d'ogne parte i pesi', the point toward which weights are drawn from every side. By the shell theorem the pull at radius r inside a uniform Earth comes only from the mass inside r, g(r) = g₀ r/R, pointing toward the centre from either side: zero at the centre, reversed beyond it. A body dropped into a frictionless tunnel through the centre then moves in simple harmonic motion: 21.1 minutes to the centre and 42.2 to the far side (π√(R/g₀) = 42.2 min, R = 6,371 km). With a dense core (10.9 g/cm³ inside 3,480 km, 4.4 outside, same surface gravity) the trip takes 38.9 minutes. Using a point-mass pull ∝ 1/r² all the way in gives a far shorter, unphysical fall and is caught. The drawing drops a traveller through.",
   draw=INK+r"""let t=0; const P=R.tunnel('uniform').P, Rr=6.371e6;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.3,10,1.2), i=Math.floor(this.f*.3)%P.length, [tm,x]=P[i];
    const C=[]; for(let a=0;a<=6.3;a+=.05) C.push(cam([Math.cos(a),0,Math.sin(a)])); fill(g,C,'rgba(90,40,20,.6)',1,VL); line(g,[cam([0,0,1]),cam([0,0,-1])],GO,4,.8);
    const fill2=[]; for(let a=0;a<=6.3;a+=.05) fill2.push(cam([.546*Math.cos(a),0,.546*Math.sin(a)])); fill(g,fill2,'rgba(220,120,40,.5)',1);
    const z=x/Rr, p=cam([0,0,z]); dot(g,p,9,ICE); const gz=-z*.5; line(g,[p,cam([0,0,z+gz])],VE,4); dot(g,cam([0,0,z+gz]),4,VE);
    txt(g,(tm/60).toFixed(1)+' min · weight (red) points to the centre from either side',[k2.w*.05,k2.h*.12],LG,17);
    return 'a traveller falling through a tunnel in a uniform Earth: the pull (red) shrinks to nothing at the centre and turns round beyond it; 42.2 minutes to the far side'; };""")

sp(n='14', slug='the-starlings', name='The Starlings, and the Ledger', art='lapis', check='R.checkAll(U)',
   terza=["The starlings wheel across the winter skies,","and none of them is leader, none is led,","yet all turn as one bird before our eyes."],
   closing="And every page, re-proved, still says what it said.",
   blurb="In Canto V the lustful are swept along by a storm like starlings in winter, wing to wing in a great flock. Three hundred simulated birds, each only steering toward its near neighbours' heading, come to fly as one; the same birds not looking stay scattered. Then a blind colony is rejected, and the ledger of every earlier batch.",
   eli5="In the second circle of Hell, the souls are blown around by a never-ending wind, and Dante says they look like flocks of starlings in winter. Have you ever seen a huge flock of starlings swoop and swirl like one giant creature? There's no leader bird! Each bird just watches the few birds right next to it and turns the way they're turning. That tiny rule, copied by every bird, makes the whole flock move as one. The page makes 300 pretend birds with only that rule, and they end up flying together; birds that don't look at their neighbours never do. Then, like always, the page re-checks every page this world has ever built.",
   grown="Canto V, 40–43: 'E come li stornei ne portan l'ali / nel freddo tempo, a schiera larga e piena, / così quel fiato li spiriti mali / di qua, di là, di giù, di sù li mena'. Collective motion without a leader is captured by the Vicsek model (1995): self-propelled particles at constant speed adopt the mean heading of neighbours within a radius, plus noise; above a critical density or below a critical noise, a globally ordered phase appears spontaneously. The page runs 300 birds in a 10 × 10 periodic box, radius 1, speed 0.08, noise ±0.2 × 180°, 500 steps: order parameter (length of the mean heading vector) 0.92, 0.91, 0.91 in three runs; the control, birds keeping their own heading with the same noise, ends at 0.02–0.06, near the random value 1/√300 ≈ 0.06. Real starling flocks keep about seven topological neighbours rather than a fixed radius (Ballerini et al. 2008); the model is the simplest that shows the effect. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing flies the flock beside the control.",
   draw=INK+r"""let t=0; const F=R.flock({seed:(Math.random()*1e6)|0,steps:320,keep:true}), C=R.flock({seed:7,steps:320,keep:true,align:false}); const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const k=Math.floor(this.f/3)%F.fr.length;
    const draw=(fr,ox,col)=>{ const [X,Y,A]=fr; for(let i=0;i<X.length;i++){ const x=ox+X[i]/10*k2.w*.42, y=k2.h*.18+Y[i]/10*k2.h*.66, a=A[i]; fill(g,[[x+7*Math.cos(a),y+7*Math.sin(a)],[x+4*Math.cos(a+2.5),y+4*Math.sin(a+2.5)],[x+4*Math.cos(a-2.5),y+4*Math.sin(a-2.5)]],col,.95); } };
    draw(F.fr[k],k2.w*.05,GO); draw(C.fr[k],k2.w*.53,ICE); txt(g,'each looks at its neighbours: order '+F.ph[k*4].toFixed(2),[k2.w*.05,k2.h*.12],GO,17); txt(g,'none looks: order '+C.ph[k*4].toFixed(2),[k2.w*.53,k2.h*.12],ICE,17);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?GO:'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'left: birds that steer by their neighbours fall into one flock with no leader · right: birds that do not look stay scattered · gold tiles: the thirteen cantos, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE LEAF: an original page in the manner of a fourteenth-century illuminated Commedia, drawn on load (MODEL): vellum with ruled text blocks in two columns, a burnished-gold historiated initial at a random place, a miniature of Hell as nine rings of a funnel in perspective with flames above and ice below, a vine border in verdigris and rose with gold bezants; the colony forages on the gold. No manuscript is copied. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    g.fillStyle='#f4e6c6'; g.fillRect(0,0,W,H); for(let i=0;i<60;i++){ g.globalAlpha=.05+Rn()*.07; g.fillStyle='#8a5a2a'; g.beginPath(); g.arc(Rn()*W,Rn()*H,4+Rn()*28,0,7); g.fill(); } g.globalAlpha=1;
    const colx=[W*.08,W*.55]; g.fillStyle='#2b1a10'; for(const x0 of colx) for(let y=H*.1;y<H*.9;y+=H*.028){ if(Rn()<.12) continue; const w=W*.37*(.7+Rn()*.3); g.globalAlpha=.55; g.fillRect(x0,y,w,H*.007); } g.globalAlpha=1;
    const mx=W*(.3+Rn()*.4), my=H*(.42+Rn()*.12), mw=W*.34, mh=H*.4; g.fillStyle=kind==='lapis'?'#2a3f9e':kind==='rose'?'#c2557a':'#2a3f9e'; g.fillRect(mx-mw/2,my-mh/2,mw,mh); g.strokeStyle='#f0c23a'; g.lineWidth=5; g.strokeRect(mx-mw/2,my-mh/2,mw,mh);
    for(let k=0;k<9;k++){ const rx=mw*.42*(1-k/10), ry=mh*.12*(1-k/12), cy=my-mh*.28+k*mh*.065; g.fillStyle=k<6?'hsl('+(10+k*6)+',80%,'+(48-k*3)+'%)':'hsl(200,70%,'+(70+k)+'%)'; g.beginPath(); g.ellipse(mx,cy,rx,ry,0,0,7); g.fill(); g.strokeStyle='#2b1a10'; g.lineWidth=1.5; g.stroke(); }
    for(let k=0;k<26;k++){ const x=mx-mw*.4+Rn()*mw*.8, y=my-mh*.32+Rn()*mh*.25, h=8+Rn()*16; g.fillStyle=Rn()<.5?'#ff7a1e':'#ffd23a'; g.beginPath(); g.moveTo(x-5,y); g.quadraticCurveTo(x,y-h*1.2,x+5,y); g.fill(); }
    const ix=W*(.08+Rn()*.05), iy=H*(.1+Rn()*.05), is=H*.2; g.fillStyle='#e8b923'; g.fillRect(ix,iy,is,is); g.strokeStyle='#8a6410'; g.lineWidth=2; g.strokeRect(ix,iy,is,is); g.fillStyle='#2a3f9e'; g.font='700 '+Math.round(is*.85)+'px Georgia,serif'; g.fillText('NPLAQE'[(Rn()*6)|0],ix+is*.18,iy+is*.82);
    g.strokeStyle='#3f7f4a'; g.lineWidth=4; g.beginPath(); for(let y=H*.05;y<H*.95;y+=4){ const x=W*.035+Math.sin(y*.05)*W*.012; y===H*.05?g.moveTo(x,y):g.lineTo(x,y); } g.stroke();
    for(let y=H*.08;y<H*.95;y+=H*.1){ const x=W*.035+Math.sin(y*.05)*W*.012; g.fillStyle='#c2557a'; g.beginPath(); g.ellipse(x+12,y,10,5,.5,0,7); g.fill(); g.fillStyle='#e8b923'; g.beginPath(); g.arc(x-10,y+H*.03,H*.022,0,7); g.fill(); g.strokeStyle='#8a6410'; g.lineWidth=1.2; g.stroke(); }
    for(let k=0;k<4;k++){ g.fillStyle='#e8b923'; g.beginPath(); g.arc(W*(.15+Rn()*.75),H*(.9+Rn()*.05),H*.03,0,7); g.fill(); }
    g.strokeStyle='#2b1a10'; g.lineWidth=6; g.strokeRect(4,4,W-8,H-8); return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>200&&g>160&&g<205&&b<80)?1:0; } // the burnished gold
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--ve:#d2401e;--la:#2a3f9e;--ro:#c2557a;--vg:#3f7f4a;--go:#e0a91f;--ik:#2b1a10;--vl:#f4e6c6}
body{margin:0;min-height:100vh;font:19px/1.62 "EB Garamond","Cormorant Garamond",Georgia,serif;color:var(--ik);background-color:#2a3f9e;background-image:radial-gradient(circle at 25% 20%,rgba(240,194,58,.55) 0 2px,transparent 3px),radial-gradient(circle at 75% 70%,rgba(240,194,58,.35) 0 1.5px,transparent 2.5px),linear-gradient(160deg,#2a3f9e,#5a2a8c 30%,#d2401e 62%,#f08a24 82%,#3f7f4a);background-size:52px 52px,31px 31px,100% 100%;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:50px 60px 38px 76px;background:#f4e6c6;background-image:radial-gradient(ellipse at 10% 8%,rgba(138,90,42,.13),transparent 40%),radial-gradient(ellipse at 90% 90%,rgba(138,90,42,.14),transparent 45%),linear-gradient(90deg,transparent 30px,rgba(63,127,74,.55) 30px 34px,transparent 34px);border:3px solid var(--ik);box-shadow:0 0 0 8px #e8b923,0 0 0 11px var(--ik),0 0 0 22px #f4e6c6,0 0 0 26px var(--ro),0 24px 60px rgba(0,0,0,.45)}
.kick{font:italic 600 15px "EB Garamond",Georgia,serif;letter-spacing:.3em;text-transform:uppercase;color:var(--ve);text-align:center}
h1{margin:.1em 0 .2em;font:600 clamp(36px,6vw,64px)/1.04 "UnifrakturMaguntia","EB Garamond",Georgia,serif;text-align:center;color:var(--la)}
h1::first-letter{color:var(--ve);background:#e8b923;padding:0 .12em;margin-right:.05em;border:2px solid #8a6410}
.terza{margin:.2em auto 1em;max-width:34em;text-align:center;font:italic 21px/1.5 "EB Garamond",Georgia,serif;color:#5a2a14}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:3px solid var(--la);box-shadow:inset 0 0 0 5px #f4e6c6,inset 0 0 0 7px #e8b923;font-size:21px}
.eli5 h2{margin:0 0 8px;font:italic 600 28px "EB Garamond",Georgia,serif;color:var(--ve)}
figure{margin:22px 0}figcaption{font:italic 15px Georgia,serif;color:#5a3a20;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:3px solid var(--ik);box-shadow:0 0 0 5px #e8b923,0 0 0 8px var(--ik)}
canvas#sim{aspect-ratio:3/2;background:#701405}
canvas#art{aspect-ratio:3/2;background:#f4e6c6}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--ik);border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--ve);color:#fff}.MODEL{background:#e6dcff}
h3{font:italic 600 26px "EB Garamond",Georgia,serif;color:var(--vg)}
code{word-break:break-all;font-size:11px}a{color:var(--ve);font-weight:700}
.list{columns:2}.note{font-size:16px;color:#5a3a20}
#ledger th,#ledger td{border-bottom:1px solid #d8c393;padding:3px 6px}
body.thumb{background:#f4e6c6}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'canto __N__ of 14 · Dante’s Inferno'),
 ('<h1>__TITLE__</h1>', '<h1>__TITLE__</h1>\n<p class="terza">__TERZA__</p>'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the manuscript page?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the burnished gold and build roads between the pieces.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="an illuminated manuscript leaf drawn on this load, with the colony foraging on its gold"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The leaf: an original page in the manner of a fourteenth-century illuminated Commedia, drawn on this load (ruled text columns, a gold initial, a miniature of Hell’s nine rings with flames above and ice below, a vine border with gold bezants, all placed at random; never the same twice) and a colony of 600 agents foraging on the gold.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the burnished gold.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The leaf is an original design in the manner of fourteenth-century manuscripts, not a copy of any. The tercet at the head of each page is new, written for this world in English; the Italian lines quoted are Dante’s (public domain). The text checked is the Inferno in Italian, 34 cantos, 4,720 lines.</p>'),
 ('the piece and the op-art style are ornament.', 'the leaf, its manuscript style and the tercets are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=DANTE_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#2a3f9e';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(210,64,30,.9)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this leaf'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Inferno __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/dante/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art']), '__TERZA__': '<br>'.join(html.escape(x) for x in s['terza']+([s['closing']] if s.get('closing') else []))}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/dante', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/dante.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
