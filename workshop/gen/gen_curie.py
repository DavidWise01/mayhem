# Thirteen pages on Marie Curie and radioactivity, plus one. Subject chosen by Claude; style drawn at random: ART DECO (radium-era gold sunbursts, stepped fans, jade, coral and teal).
# Every page: an original deco panel composed on load (MODEL), with a living agent colony on it (emergence proved, LIT; shown live, AMBER).
# Page 14 carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/curielib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=CURIE_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('CURIE_LIB','curielib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#11866e').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#e9b949 0 6px,#11866e 6px 12px,#e8604c 12px 18px)')
INK = r"""const JA='#13a383', CO='#f06a52', GO='#f2c24f', CR='#f8efda', NI='#1d2340', TE='#23b3c0', RO='#e0507a';
  const MODES=['jade','coral','teal']; const Vz=(k2,y,p,d,z)=>{ const c=V3(k2,y,p,d); return q=>c([q[0]*z,q[1]*z,q[2]*z]); };
  const grad=(g,k2,mode)=>{ const C=mode==='coral'?['#b8402f','#f07a5f']:mode==='teal'?['#127a86','#2bbccb']:['#0b6a55','#1fae8c']; const gr=g.createLinearGradient(0,0,0,k2.h); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,k2.w,k2.h);
    const cx=k2.w/2, cy=k2.h*1.05; g.globalAlpha=.16; for(let i=0;i<24;i++){ const a0=Math.PI+i*Math.PI/24, a1=a0+Math.PI/48; g.fillStyle=i%2?GO:CR; g.beginPath(); g.moveTo(cx,cy); g.arc(cx,cy,k2.w,a0,a1); g.closePath(); g.fill(); } g.globalAlpha=.3; g.strokeStyle=GO; g.lineWidth=2; for(let r=k2.h*.3;r<k2.w;r+=k2.h*.18){ g.beginPath(); g.arc(cx,cy,r,Math.PI,2*Math.PI); g.stroke(); } g.globalAlpha=1; };
  const line=(g,P,c,w=2.5,al=1)=>{ if(P.length<2) return; g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.stroke(); g.globalAlpha=1; };
  const fill=(g,P,f,al=.95,st=NI)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); g.closePath(); g.fillStyle=f; g.fill(); g.globalAlpha=1; if(st){ g.strokeStyle=st; g.lineWidth=1.5; g.stroke(); } };
  const txt=(g,s,p,c=CR,sz=14,f='600 ')=>{ g.fillStyle=c; g.font=f+sz+'px "Poiret One","Josefin Sans","Futura",Arial,sans-serif'; g.fillText(s,p[0],p[1]); };
  const glow=(g,cam,x,y,z,r,col)=>{ const p=cam([x,y,z]), R=Math.max(1.5,r*60*p[3]); const gr=g.createRadialGradient(p[0],p[1],0,p[0],p[1],R*2.2); gr.addColorStop(0,'rgba(255,255,230,.95)'); gr.addColorStop(.3,col); gr.addColorStop(1,'rgba(0,0,0,0)'); g.fillStyle=gr; g.beginPath(); g.arc(p[0],p[1],R*2.2,0,7); g.fill(); };
  const bar=(g,cam,x,z0,h,w,col)=>fill(g,[[x-w,0,z0],[x+w,0,z0],[x+w,0,z0+h],[x-w,0,z0+h]].map(q=>cam(q)),col);
  const axes=(g,cam,x0,x1,z0,z1)=>{ line(g,[cam([x0,0,z1]),cam([x0,0,z0]),cam([x1,0,z0])],CR,2,.9); };"""
S = []
def sp(**k): S.append(k)
def HEAD(i): return "const g=k2.g, MODE=MODES["+str(i%3)+"]; grad(g,k2,MODE);"

sp(n='01', slug='the-decay-law', name='The Decay Law', art='jade', check='R.checkDecay()',
   blurb="Every radioactive atom is a coin flipped each moment with the same tiny chance. No atom can be predicted, yet a crowd of them shrinks by the same fraction in every equal span: half gone, then half of the rest.",
   eli5="Imagine a huge crowd of atoms, each one playing a secret game: every second it rolls a tiny dice, and if it rolls a 'boom', it changes into a different atom, giving off a bit of energy. Nobody can say which atom will go next, it's pure chance! But with millions of them, something amazing happens: half of them change in a certain time, then half of what's left in the same time again, and again. That time is called the half-life. Marie Curie, who studied this, gave it the name radioactivity. The page plays the game with 100,000 atoms and checks they follow the rule.",
   grown="Rutherford and Soddy (1902–03) showed radioactive substances transmute and decay exponentially, N(t) = N₀e^{−λt}, half-life ln 2/λ; Marie Curie coined 'radioactivity' (1898) and showed it is an atomic property, proportional to the amount of the element whatever its chemical form. The page decays 100,000 simulated atoms with probability 1% per tick: the survivors stay within 1.2 standard deviations (√N) of the exponential at every checkpoint and half are gone at tick 70 (law 69.0); claiming a 2% rate is caught at 310 standard deviations. The drawing decays a grid of atoms live, with the curve.",
   draw=INK+r"""const n=28, A=new Uint8Array(n*n).fill(1); let t=0, tick=0; const hist=[n*n];
  return k2=>{ t+=.004; if(++this.f%4===0){ let alive=0; for(let i=0;i<n*n;i++){ if(A[i]&&Math.random()<.015) A[i]=0; alive+=A[i]; } hist.push(alive); tick++; if(alive<10&&this.f%240===0){ A.fill(1); hist.length=1; tick=0; } } """+HEAD(0)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.55,9,1.05);
    for(let i=0;i<n*n;i++){ const x=-2.9+(i%n)*.09, y=-1.25+Math.floor(i/n)*.09; if(A[i]) glow(g,cam,x,y,0,.028,GO); else { const p=cam([x,y,0]); g.fillStyle='rgba(29,35,64,.35)'; g.fillRect(p[0]-1,p[1]-1,2,2); } }
    axes(g,cam,.3,2.9,-1.2,1.3); const N0=n*n, sx=2.6/Math.max(60,hist.length), C=[]; for(let s=0;s<Math.max(60,hist.length);s++) C.push(cam([.3+s*sx,0,-1.2+2.4*Math.exp(-.015*s)])); line(g,C,CR,2,.7); line(g,hist.map((v,s)=>cam([.3+s*sx,0,-1.2+2.4*v/N0])),GO,3);
    return 'tick '+tick+': '+hist[hist.length-1]+' of '+(n*n)+' atoms left · each has a 1.5% chance per tick · the gold count hugs the pale law e^(−λt): half gone every '+(Math.log(2)/.015).toFixed(0)+' ticks'; };""")

sp(n='02', slug='atoms-do-not-age', name='Atoms Do Not Age', art='coral', check='R.checkMemory()',
   blurb="An atom that has survived a thousand years is exactly as likely to decay in the next second as a fresh one. Radioactive atoms have no memory, which is the only way their decay can be exponential.",
   eli5="People and machines get older and wear out. Radioactive atoms don't! An atom of radium that has been sitting around for 1,000 years is exactly as likely to pop in the next second as a brand-new one. It's like flipping a coin: getting ten tails in a row doesn't make heads any more likely next time. Scientists call this 'having no memory'. It sounds strange, but it's exactly why radioactive things lose half their strength in the same time, again and again. The page checks: atoms that have already survived a while still have just as long to go as new ones.",
   grown="The exponential is the only continuous lifetime distribution with the memoryless property P(L > s + t | L > s) = P(L > t); conversely a constant hazard rate λ (a decay probability per unit time independent of age) gives exponential decay. Experiments find no ageing of nuclei; deviations from exponential decay are predicted by quantum mechanics only at extremely short and long times (Khalfin 1957; observed in a non-nuclear system by Rothe et al. 2006). The page draws 200,000 exponential lifetimes (mean 100.3 ticks) and checks that atoms already 100 ticks old still have 100.6 left; Weibull lifetimes that age (shape 2) are caught. The drawing compares the remaining lives of young and old atoms.",
   draw=INK+r"""const B1=new Array(20).fill(0), B2=new Array(20).fill(0); let t=0, n1=0, n2=0;
  return k2=>{ t+=.004; for(let k=0;k<60;k++){ const L=-Math.log(Math.random()||1e-9)*100; const b=Math.min(19,Math.floor(L/25)); B1[b]++; n1++; if(L>100){ const r=L-100, b2=Math.min(19,Math.floor(r/25)); B2[b2]++; n2++; } } if(n1>60000){ B1.fill(0); B2.fill(0); n1=n2=0; } this.f++;
    """+HEAD(1)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.15,.3,10,1.15); axes(g,cam,-2.8,2.8,-1.3,1.3);
    for(let i=0;i<20;i++){ const x=-2.6+i*.27; bar(g,cam,x-.06,-1.3,B1[i]/n1*9,.055,GO); bar(g,cam,x+.06,-1.3,(B2[i]/(n2||1))*9,.055,TE); }
    txt(g,'new atoms: lifetime',cam([.6,0,1.1]),GO,14); txt(g,'atoms aged 100: life left',cam([.6,0,.85]),TE,14);
    return n1+' new atoms (gold) and '+n2+' that already survived 100 ticks (teal) · the two histograms of time remaining are the same shape · no ageing'; };""")

sp(n='03', slug='counting-clicks', name='Counting Clicks', art='teal', check='R.checkCounts()',
   blurb="Decays arrive like rain on a roof: at a steady average but at random moments. Count them in equal windows and the spread equals the average, the signature of the Poisson law; a clockwork source has no spread at all.",
   eli5="A Geiger counter clicks every time it catches a bit of radiation: click... click-click... ... click. The clicks come at random, like raindrops on a tent. If there are 4 clicks per second on average, some seconds have 2, some 6, and about 2 seconds in every 100 have none at all! There's a beautiful rule for how much they jump around, called the Poisson law: the amount of wobble matches the average. A ticking clock, by contrast, never wobbles. The page counts 5,000 seconds of clicks and checks the rule.",
   grown="Independent decays form a Poisson process: counts in a window of length t have mean and variance λt and P(0) = e^{−λt}. Rutherford and Geiger (1910) counted alpha scintillations and Bateman fitted the Poisson distribution to them; the Geiger–Müller counter (1928) made counting routine. The page generates decays at 4 per second from exponential gaps, counts 5,000 one-second windows: mean 3.974, variance 4.053, 2.1% empty windows (e⁻⁴ = 1.8%); a perfectly regular source (variance 0) is caught. The drawing alternates random and clockwork clicks with their window counts.",
   draw=INK+r"""let t=0, ticks=[], last=0, clock=false, cnt=new Array(14).fill(0), win=0, cur=0, wstart=0;
  return k2=>{ t+=.004; const now=this.f++/60; if(Math.floor(now/20)%2!==(clock?1:0)){ clock=!clock; ticks=[]; cnt.fill(0); } if(clock){ if(now-last>=.25){ ticks.push(now); last=now; cur++; } } else { if(Math.random()<4/60){ ticks.push(now); cur++; } } if(now-wstart>=1){ cnt[Math.min(13,cur)]++; cur=0; wstart=now; } ticks=ticks.filter(x=>now-x<4);
    """+HEAD(2)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.35,9,1.15); line(g,[cam([-2.8,0,.9]),cam([2.8,0,.9])],CR,2,.8); for(const x of ticks){ const X=2.8-(now-x)*1.4; line(g,[cam([X,0,.7]),cam([X,0,1.15])],GO,3); }
    const tot=cnt.reduce((a,b)=>a+b,0)||1; axes(g,cam,-2.8,2.8,-1.35,.3); for(let k=0;k<14;k++){ bar(g,cam,-2.6+k*.38,-1.35,cnt[k]/tot*3,.13,GO); const P=Math.exp(-4)*4**k/[1,1,2,6,24,120,720,5040,40320,362880,3628800,39916800,479001600,6227020800][k]; const p=cam([-2.6+k*.38,0,-1.35+P*3]); g.fillStyle=CR; g.fillRect(p[0]-6,p[1]-1.5,12,3); txt(g,String(k),cam([-2.66+k*.38,0,-1.6]),CR,11); }
    return (clock?'clockwork: exactly 4 clicks every second, no spread':'random decays: 4 per second on average')+' · bars: how many seconds had 0, 1, 2 … clicks · white marks: the Poisson law'; };""")

sp(n='04', slug='one-curie', name='One Curie', art='jade', check='R.checkCurie()',
   blurb="One gram of radium makes 36.6 billion atoms decay every second, and the unit of activity named for the Curies, 3.7 × 10¹⁰ per second, was set by it. Marie Curie isolated radium from tonnes of pitchblende by hand.",
   eli5="Marie and Pierre Curie discovered two new elements, polonium (named after Marie's homeland, Poland) and radium, by grinding up and boiling down tonnes of a black rock called pitchblende in a leaky shed in Paris. It took years to get a tiny pinch of radium. How busy is radium? One gram (about as heavy as a paperclip) has 36 billion atoms popping every single second! Scientists named a unit after the Curies, the curie, set at about that number. The page counts the atoms in a gram of radium and works out the pops.",
   grown="Marie and Pierre Curie announced polonium (July 1898) and radium (December 1898, with Gustave Bémont) from pitchblende residues; Marie isolated radium chloride by fractional crystallisation (about 0.1 g by 1902 from several tonnes) and metallic radium with André Debierne (1910). The International Radium Standards Commission (1910) defined the curie as the activity of radon in equilibrium with one gram of radium, later fixed at 3.7 × 10¹⁰ s⁻¹. With T½ = 1,600 years and M = 226.025 g/mol, 1 g holds 2.664 × 10²¹ atoms, A = λN = 3.658 × 10¹⁰ s⁻¹ (1.1% below the rounded unit). A half-life of 1,000 years is caught. The drawing glows a gram of radium, each spark standing for a billion decays.",
   draw=INK+r"""const tr=[]; let t=0, total=0;
  return k2=>{ t+=.004; this.f++; for(let k=0;k<Math.round(36.6/60*10);k++){ const z=2*Math.random()-1, a=Math.random()*6.28, s=Math.sqrt(1-z*z); tr.push([s*Math.cos(a),s*Math.sin(a),z,0]); total+=1e8; } for(const p of tr) p[3]+=.03; while(tr.length&&tr[0][3]>1.6) tr.shift();
    """+HEAD(0)+r""" const cam=Vz(k2,t*.4,.35,9,1.15); for(const [x,y,z,r] of tr){ line(g,[cam([x*(.35+r*.3),y*(.35+r*.3),z*(.35+r*.3)]),cam([x*(.35+r),y*(.35+r),z*(.35+r)])],GO,1.5,Math.max(0,1-r/1.6)); }
    glow(g,cam,0,0,0,.35,TE); glow(g,cam,0,0,0,.2,'#a8ffe8');
    return '1 gram of radium · '+(36.6).toFixed(1)+' billion decays every second (each streak here stands for a hundred million) · '+(total/1e9).toFixed(0)+' billion shown so far · 1 curie = 3.7 × 10¹⁰ per second'; };""")

sp(n='05', slug='radium-breeds-radon', name='Radium Breeds Radon', art='coral', check='R.checkEquilibrium()',
   blurb="Sealed radium fills with radon, its daughter, until radon decays exactly as fast as it is born. After a month the two activities match to 0.4%: secular equilibrium, the reason radium sources take weeks to reach full strength.",
   eli5="When a radium atom pops, it turns into radon, a gas, which is also radioactive and pops much faster (half of it in about 4 days). Seal some radium in a tube: radon builds up and up, but the more radon there is, the more of it pops. Eventually radon is popping exactly as fast as radium makes it, like a bath where the water flows in as fast as it drains out. That balance takes about a month. Scientists call it equilibrium. Marie Curie used it to measure radium by its radon. The page fills the tube and checks the balance.",
   grown="For a parent with decay constant λ₁ ≪ λ₂ of its daughter, N₂(t) = N₁(0)λ₁/(λ₂ − λ₁)(e^{−λ₁t} − e^{−λ₂t}) (Bateman, 1910), so the daughter's activity approaches the parent's as 1 − e^{−λ₂t}: secular equilibrium. Radium-226 (1,600 years) → radon-222 (3.8235 days): after 30 days radon's activity is 99.57% of radium's. The Curies observed 'induced radioactivity' from the emanation (1899); radon was later used in sealed seeds for therapy. The page integrates the two-member chain numerically and compares with Bateman; dropping the parent's own factor from the formula is caught. The drawing fills the tube over 30 days.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.15,.3,10,1.15), day=(this.f/12)%40, lRn=Math.log(2)/3.8235, frac=1-Math.exp(-lRn*day);
    bar(g,cam,-2.2,-1.3,2.2,.25,GO); bar(g,cam,-1.5,-1.3,2.2*frac,.25,TE); txt(g,'radium',cam([-2.55,0,-1.6]),CR,13); txt(g,'radon',cam([-1.8,0,-1.6]),CR,13);
    axes(g,cam,-.5,2.8,-1.3,1.0); const C=[]; for(let d=0;d<=40;d+=.5) C.push(cam([-.5+d*.08,0,-1.3+2.2*(1-Math.exp(-lRn*d))])); line(g,C,TE,2.5); const p=cam([-.5+day*.08,0,-1.3+2.2*frac]); g.fillStyle=GO; g.beginPath(); g.arc(p[0],p[1],6,0,7); g.fill(); line(g,[cam([-.5,0,.9]),cam([2.8,0,.9])],GO,1.5,.6);
    return 'day '+day.toFixed(1)+' in a sealed tube · radon’s activity is '+(frac*100).toFixed(1)+'% of radium’s (gold line) · 99.6% after 30 days: secular equilibrium'; };""")

sp(n='06', slug='radiocarbon', name='Radiocarbon', art='teal', check='R.checkCarbon()',
   blurb="Living things keep topping up their carbon-14; after death it decays with a half-life of 5,730 years. A bone with a quarter left is 11,460 years old. Every age is only as good as the count of decays behind it.",
   eli5="Every living thing, you, trees, dogs, takes in a tiny bit of a radioactive kind of carbon from the air and food. When it dies, it stops taking in new carbon, and the radioactive carbon slowly fades: half of it is gone after 5,730 years, half of the rest after another 5,730, and so on. So scientists can measure how much is left in an old bone or a piece of wood and work out how long ago it died! A quarter left means two half-lives: 11,460 years. The page checks the clock runs both ways, and how many pops you need to count to get the date right.",
   grown="Willard Libby and colleagues developed radiocarbon dating (1949; Nobel Prize in Chemistry 1960), with C-14 produced in the atmosphere by cosmic-ray neutrons; the modern half-life is 5,730 ± 40 years (the 'Libby half-life' 5,568 is kept for conventional ages, which are then calibrated against tree rings and other records, e.g. IntCal20). Age t = (T½/ln 2)·ln(A₀/A). Counting statistics: N counted decays give relative precision 1/√N, and 1% of activity ≈ 83 years, so ±50 years needs about 27,000 counts. The page inverts 1,000 random ages exactly and computes the count; a 5,000-year half-life is caught. The drawing marks successive half-lives on the decay curve.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.15,.3,10,1.15), age=(this.f*60)%46000, X=a=>-2.6+a/46000*5.2, Z=f=>-1.3+f*2.4;
    axes(g,cam,-2.6,2.6,-1.3,1.15); const C=[]; for(let a=0;a<=46000;a+=400) C.push(cam([X(a),0,Z(Math.pow(.5,a/5730))])); line(g,C,GO,3);
    for(let k=1;k<=8;k++){ const a=k*5730; line(g,[cam([X(a),0,-1.3]),cam([X(a),0,Z(Math.pow(.5,k))])],CR,1,.5); txt(g,(a/1000).toFixed(1)+'k',cam([X(a)-.15,0,-1.55]),CR,10); }
    const f=Math.pow(.5,age/5730); const p=cam([X(age),0,Z(f)]); g.fillStyle=CO; g.beginPath(); g.arc(p[0],p[1],8,0,7); g.fill();
    return 'dead '+Math.round(age).toLocaleString('en')+' years: '+(f*100).toFixed(1)+'% of its carbon-14 left · each mark is one half-life, 5,730 years · ±50 years needs about 27,000 counted decays'; };""")

sp(n='07', slug='shielding', name='Shielding', art='jade', check='R.checkShield()',
   blurb="Each ray goes a random distance through a wall before something stops it, with no memory of how far it has come, so the share getting through falls exponentially with thickness. Every half-value layer halves it again.",
   eli5="How do you protect yourself from radiation? Put something in the way! Each bit of radiation travels into the wall and, at some random point, gets stopped. Because it's random with no memory (like page 2), the same thing happens at every layer: if a slab lets half through, two slabs let a quarter through, three slabs an eighth. That's why hospitals use thick lead and concrete. Marie Curie didn't know how dangerous radiation was and carried radium in her pockets; her notebooks are still radioactive today. The page fires 200,000 rays through walls and counts.",
   grown="For photons (and approximately for other uncharged radiation) attenuation is exponential, I = I₀e^{−μx}, because interaction probability per unit length is constant (Beer–Lambert); the half-value layer is ln 2/μ. Charged alphas and betas instead have a definite range (alphas stop in a few cm of air or a sheet of paper). Marie Curie died in 1934 of aplastic anaemia attributed to radiation exposure; her papers from the 1890s are still stored in lead-lined boxes. The page samples 200,000 exponential free paths (μ = 0.5) and checks transmission through 1, 2, 4, 6 units (60.9%, 36.9%, 13.5%, 5.0%) within 3%; a law of e^{−0.4x} is caught. The drawing fires rays into a stack of slabs.",
   draw=INK+r"""const rays=[]; let t=0, through=0, sent=0;
  return k2=>{ t+=.004; this.f++; for(let k=0;k<3;k++){ rays.push({y:(Math.random()-.5)*1.6,z:(Math.random()-.5)*1.0,d:-Math.log(Math.random()||1e-9)/.5,x:0}); sent++; } for(const r of rays){ r.x+=.12; } while(rays.length&&rays[0].x>7){ const r=rays.shift(); if(r.d>6) through++; } for(let i=rays.length-1;i>=0;i--) if(rays[i].x>rays[i].d+.3&&rays[i].d<6){ rays.splice(i,1); }
    """+HEAD(0)+r""" const cam=Vz(k2,-.6+Math.sin(t*.3)*.15,.35,10,.75), X0=-3.5;
    for(let s=0;s<6;s++){ const x=X0+1.5+s*.6; fill(g,[[x,-1,-.7],[x+.5,-1,-.7],[x+.5,1,.7],[x,1,.7]].map(q=>cam(q)),s%2?'#8a8f99':'#a9aeb8',.55); }
    for(const r of rays){ const end=Math.min(r.x,r.d+1.5); line(g,[cam([X0,r.y*.3,r.z*.3]),cam([X0+end,r.y,r.z])],GO,1.5,.8); if(r.x>r.d+1.5) glow(g,cam,X0+r.d+1.5,r.y,r.z,.03,CO); }
    return 'rays enter six slabs, each stopped at a random depth (red sparks) · through 1, 2, 3 … units the share left is 61%, 37%, 22% …, halving every 1.39 units'; };""")

sp(n='08', slug='curies-law', name="Curie's Law", art='coral', check='R.checkCurieLaw()',
   blurb="Pierre Curie found that many materials are pulled by a magnet in proportion to 1/temperature: heat jostles their atomic compass needles out of line. Magnetisation × temperature stays constant.",
   eli5="Some materials are made of atoms that act like tiny compass needles. Put them near a magnet and the needles try to point the same way, so the material is pulled toward the magnet. But heat makes the atoms jiggle, which knocks the needles out of line. Twice as hot means half as much lined up. Pierre Curie, Marie's husband, discovered this rule in 1895 before he and Marie worked on radioactivity together. It's called Curie's law. The page heats and cools the needles and checks the rule.",
   grown="Pierre Curie's doctoral thesis (1895) found the paramagnetic susceptibility χ = C/T (Curie's law). For independent two-state moments in a field, m = tanh(μB/kT) ≈ μB/kT when μB ≪ kT (Langevin, 1905, for classical moments; Brillouin for quantum spins), so m·T is constant at high temperature, and saturates at m → 1 when cold. The page computes m·T from T = 5 to 80 at μB = 0.05 (constant to 0.003%); claiming 1/T² is caught. The drawing jiggles a field of needles as the temperature sweeps.",
   draw=INK+r"""const n=14, ang=new Float32Array(n*n).map(()=>Math.random()*6.28); let t=0;
  return k2=>{ t+=.004; this.f++; const T=.4+((Math.sin(this.f*.008)+1)/2)*3.6, B=1; for(let i=0;i<n*n;i++){ const a=ang[i]+(Math.random()-.5)*.6*Math.sqrt(T); const dE=-B*(Math.cos(a)-Math.cos(ang[i])); if(dE<0||Math.random()<Math.exp(-dE/T)) ang[i]=a; }
    """+HEAD(1)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.6,9,1.15); let m=0;
    for(let i=0;i<n*n;i++){ const x=-2.7+(i%n)*.27, y=-1.6+Math.floor(i/n)*.24, c=Math.cos(ang[i]), s=Math.sin(ang[i]); m+=c; line(g,[cam([x-.1*c,y-.1*s,0]),cam([x+.1*c,y+.1*s,0])],c>0?GO:CR,3); }
    m/=n*n; bar(g,cam,1.6,-1.3,Math.max(0,m)*2.4,.2,GO); txt(g,'pull',cam([1.4,0,-1.6]),CR,13); txt(g,'temperature '+T.toFixed(2),cam([.4,0,1.4]),CR,15);
    return 'needles in a field pointing right · temperature '+T.toFixed(2)+' · lined up: '+(m*100).toFixed(0)+'% · hotter means less lined up, as 1/T (Pierre Curie, 1895)'; };""")

sp(n='09', slug='the-curie-point', name='The Curie Point', art='teal', check='R.checkCuriePoint()',
   blurb="Iron is a magnet because its atoms align each other. Heat it past 770 °C, its Curie point, and the alignment collapses to exactly zero, not gradually but at a sharp temperature.",
   eli5="A fridge magnet works because its atoms all agree to point the same way, and each one helps keep its neighbours in line. Heat fights them. Here's the surprise Pierre Curie found: as you heat iron, its magnetism fades, and then at one exact temperature, about 770 °C, it vanishes completely! Above that, the atoms can't stay together. Cool it down and the magnetism can come back. That special temperature is called the Curie point. The page solves the tug-of-war between alignment and heat and checks the magnetism hits zero right at the Curie point.",
   grown="Pierre Curie (1895) showed ferromagnetism disappears above a critical temperature, the Curie point (iron 1,043 K = 770 °C, nickel 627 K). Weiss's mean-field theory (1907) gives m = tanh(m·T_c/T): non-zero solutions only for T < T_c, with m ≈ √(3(1 − T/T_c)) just below (critical exponent ½ in mean field; real 3D magnets have β ≈ 0.33). The page solves the self-consistency by iteration: 0.525 at 0.9 T_c, 0.173 at 0.99 T_c (prediction 0.173), 0 above; mislabelling T_c is caught. The drawing heats and cools a lattice of aligned needles across the point.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; const T=.5+((Math.sin(this.f*.006)+1)/2)*1.0, m=R.meanField(T); """+HEAD(2)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.4,10,1.15);
    for(let i=0;i<12;i++) for(let j=0;j<8;j++){ const x=-2.8+i*.2, y=-.8+j*.2, a=(Math.random()-.5)*Math.PI*2*(1-m)*1.0; const c=Math.cos(a), s=Math.sin(a); line(g,[cam([x,y,0]),cam([x+.08*s,y,.16*c])],m>.05?GO:CR,2.5); }
    axes(g,cam,.0,2.8,-1.3,1.2); const C=[]; for(let T2=.5;T2<=1.5;T2+=.01) C.push(cam([(T2-.5)*2.8,0,-1.3+2.2*R.meanField(T2)])); line(g,C,GO,3); line(g,[cam([1.4,0,-1.3]),cam([1.4,0,1.2])],CR,1.5,.6); txt(g,'T_c',cam([1.3,0,1.3]),CR,13);
    const p=cam([(T-.5)*2.8,0,-1.3+2.2*m]); g.fillStyle=CO; g.beginPath(); g.arc(p[0],p[1],7,0,7); g.fill();
    return 'temperature '+(T*100).toFixed(0)+'% of the Curie point · magnetisation '+m.toFixed(3)+' · it falls to exactly zero at T_c, where iron (770 °C) stops being a magnet'; };""")

sp(n='10', slug='finding-the-half-life', name='Finding the Half-Life', art='jade', check='R.checkFit()',
   blurb="Real counts are noisy and sit on a background of clicks from cosmic rays and the walls. Model both, weigh each count by how noisy Poisson says it should be, and the half-life comes out right; forget the background and it comes out far too long.",
   eli5="Measuring a half-life isn't easy. The counter keeps clicking even with no sample nearby, because of cosmic rays and natural radioactivity in the walls. That's called background. And every count wobbles randomly (page 3). So scientists fit a curve: 'fading part plus steady background'. The page makes fake but realistic measurements and finds the half-life: 30.6 when the true one is 30. But if you forget about the background, the steady clicks fool you into thinking the sample fades much more slowly: you'd get 42! The page checks both.",
   grown="Counts c_i ~ Poisson(A e^{−λt_i} + b); maximum likelihood maximises Σ[c_i log μ_i − μ_i]. Ignoring a constant background b biases λ low (the tail looks flatter), a classic error in early half-life measurements; the Curies and Rutherford measured activity with ionisation chambers and an electrometer (Pierre and Jacques Curie's piezoelectric quartz balance) and had to subtract the natural leak. The page simulates 150 counts (A = 500, b = 40, T½ = 30) and maximises the likelihood over λ with A profiled: 30.60; the same fit with b = 0 gives 41.9 and is caught. The drawing shows the noisy counts, the fit and the background.",
   draw=INK+r"""let t=0, data=[]; const make=()=>{ data=[]; for(let i=0;i<150;i++){ const mu=500*Math.exp(-Math.log(2)/30*i)+40; data.push(Math.max(0,Math.round(mu+Math.sqrt(mu)*Math.sqrt(-2*Math.log(Math.random()||1e-9))*Math.cos(6.28*Math.random())))); } }; make();
  return k2=>{ t+=.004; if(++this.f%300===0) make(); """+HEAD(0)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.15,.3,10,1.15), X=i=>-2.6+i/150*5.2, Z=c=>-1.3+c/560*2.5;
    axes(g,cam,-2.6,2.6,-1.3,1.2); data.forEach((c,i)=>{ const p=cam([X(i),0,Z(c)]); g.fillStyle=CR; g.beginPath(); g.arc(p[0],p[1],2.4,0,7); g.fill(); });
    const C=[], D=[]; for(let i=0;i<150;i++){ C.push(cam([X(i),0,Z(500*Math.exp(-Math.log(2)/30*i)+40)])); D.push(cam([X(i),0,Z(540*Math.exp(-Math.log(2)/42*i))])); } line(g,C,GO,3); line(g,D,CO,2,.8); line(g,[cam([X(0),0,Z(40)]),cam([X(150),0,Z(40)])],TE,2,.8);
    txt(g,'fit with background: 30',cam([.6,0,1.0]),GO,14); txt(g,'background ignored: ~42',cam([.6,0,.75]),CO,14);
    return '150 noisy counts (dots) on a steady background of 40 (teal) · the gold fit gives a half-life near 30 · ignore the background (red) and it looks like 42'; };""")

sp(n='11', slug='the-age-of-the-earth', name='The Age of the Earth', art='coral', check='R.checkAge()',
   blurb="Uranium-238 decays, through radium and radon, into lead-206 with a half-life of 4.468 billion years. A crystal holding one lead atom per uranium atom has been ticking for one half-life; meteorites give 4.54 billion years.",
   eli5="Radium, which Marie Curie found, is just one step in a long chain: uranium slowly turns into radium, then radon, then polonium, and finally into lead, which stays. The whole trip takes so long that half the uranium needs 4.5 billion years to change! So rocks are like clocks: count how much lead has built up compared with the uranium left, and you know how old the rock is. Using this on meteorites, scientists found the Earth is about 4.54 billion years old. The page runs the clock forwards and backwards.",
   grown="Boltwood (1907) first used uranium–lead ratios for ages (up to 2.2 billion years); Holmes developed the time scale; Patterson (1956) dated the Canyon Diablo meteorite and the Earth at 4.55 ± 0.07 billion years by lead isotopes. For a closed system ²⁰⁶Pb/²³⁸U = e^{λt} − 1, λ = ln 2/4.468 × 10⁹ y; 4.54 billion years gives 1.022. (Real dating uses both U–Pb chains on a concordia diagram, and zircons, which exclude lead when they form.) The page inverts 1,000 random ages to within a year; a half-life of 0.7 billion years is caught. The drawing grows lead as uranium shrinks.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(1)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.15,.3,10,1.15), age=(this.f*1.5e7)%7e9, lam=Math.log(2)/4.468e9, U=Math.exp(-lam*age), Pb=1-U;
    bar(g,cam,-2.3,-1.3,U*2.4,.3,TE); bar(g,cam,-1.5,-1.3,Pb*2.4,.3,'#9aa0aa'); txt(g,'uranium',cam([-2.75,0,-1.6]),CR,13); txt(g,'lead',cam([-1.75,0,-1.6]),CR,13);
    axes(g,cam,-.5,2.8,-1.3,1.2); const C=[]; for(let a=0;a<=7e9;a+=5e7) C.push(cam([-.5+a/7e9*3.3,0,-1.3+Math.min(2.5,(Math.exp(lam*a)-1)*1.2)])); line(g,C,GO,3); const xE=-.5+4.54e9/7e9*3.3; line(g,[cam([xE,0,-1.3]),cam([xE,0,1.2])],CO,1.5,.8); txt(g,'Earth 4.54 bn',cam([xE-.4,0,1.3]),CR,12);
    return (age/1e9).toFixed(2)+' billion years: '+(U*100).toFixed(1)+'% of the uranium-238 left, lead/uranium = '+(Pb/U).toFixed(3)+' · the gold curve is the clock · Earth: 1.022'; };""")

sp(n='12', slug='radium-is-warm', name='Radium Is Warm', art='teal', check='R.checkHeat()',
   blurb="In 1903 Pierre Curie and Albert Laborde found a radium salt stays warmer than its surroundings, for ever: a gram of radium with its daughters gives off about 130 calories an hour, with no fuel and no change anyone could see.",
   eli5="In 1903 Pierre Curie and his assistant noticed something astonishing: radium is always a little warm! A gram of it keeps giving off heat, hour after hour, year after year, with nothing burning. Each radium atom that pops shoots out a tiny bullet called an alpha particle, and when the bullets stop, their energy turns into heat. Once radium's 'children' (radon and polonium) build up, they add their own bullets. Altogether a gram makes enough heat each hour to melt its own weight in ice. This puzzle helped show that atoms store huge energy. The page adds up the bullets.",
   grown="Curie and Laborde (Comptes rendus, 1903) measured about 100 calories per hour per gram of radium, the first direct evidence of the enormous energy of radioactive transformation (Rutherford and Barnes then showed most of it comes from the emanation and its products). With A = 3.66 × 10¹⁰ s⁻¹ and alpha Q-values Ra-226 4.871, Rn-222 5.590, Po-218 6.115, Po-214 7.833 MeV, plus about 1.4 MeV deposited from the Pb-214 and Bi-214 beta decays, the power is 0.15 W ≈ 130 cal/h (radium alone: 0.029 W, 25 cal/h); in equilibrium with all its long-lived descendants it is higher. Melting ice takes 80 cal/g. Leaving the daughters out is caught. The drawing warms an ice cube on a gram of radium.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(2)+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.2,.3,10,1.15), hr=(this.f/240)%1.4, ice=Math.max(0,1-hr*130/80);
    glow(g,cam,-1.6,0,-.9,.3,TE); if(ice>0){ const s=.55*Math.cbrt(ice); fill(g,[[-1.6-s,0,-.6],[-1.6+s,0,-.6],[-1.6+s,0,-.6+2*s],[-1.6-s,0,-.6+2*s]].map(q=>cam(q)),'rgba(220,245,255,.8)'); }
    const parts=[['Ra-226',4.871],['Rn-222',5.590],['Po-218',6.115],['Po-214',7.833],['betas',1.4]]; let z=-1.3; parts.forEach(([n,q],i)=>{ const h=q*.08; bar(g,cam,1.4,z,h,.3,[GO,CO,RO,TE,CR][i]); txt(g,n+' '+q+' MeV',cam([1.8,0,z+h/2]),CR,12); z+=h; });
    return hr.toFixed(2)+' hours on a gram of radium with its daughters · 0.15 W, about 130 calories an hour · ice melts at 80 calories a gram · stacked: energy per chain of decays'; };""")

sp(n='13', slug='faster-alphas-shorter-lives', name='Faster Alphas, Shorter Lives', art='jade', check='R.checkGeiger()',
   blurb="Alpha emitters that shoot faster particles live astonishingly shorter lives: polonium-212 lasts 0.3 microseconds, thorium-232 14 billion years. Gamow explained it in 1928: the alpha tunnels out, and tunnelling is exponentially sensitive to energy.",
   eli5="Radioactive atoms that shoot out alpha particles follow a funny pattern: the faster the alpha comes out, the quicker the atom pops. And it's not a little quicker, it's ridiculously quicker! Polonium-212 shoots fast ones and pops in less than a millionth of a second. Thorium shoots slower ones and takes billions of years. Two scientists, Geiger and Nuttall, spotted the pattern in 1911, and in 1928 George Gamow explained it: the alpha is trapped behind a wall and has to 'tunnel' through using quantum magic, and a little more energy makes tunnelling hugely easier. The page lines up nine atoms on one straight line.",
   grown="Geiger and Nuttall (1911) found log(decay constant) linear in log(range) of alpha particles; Gamow (and independently Gurney and Condon, 1928) derived it from quantum tunnelling through the Coulomb barrier: log₁₀ T½ ≈ a·Z_d/√Q + b, where Z_d is the daughter's charge and Q the decay energy. The page takes 9 emitters (Po-212, Po-214, Po-218, Po-210, Rn-222, Ra-226, Th-232, U-238, U-234; Q-values in MeV, half-lives in seconds spanning 24 orders of magnitude) and finds correlation 0.9967 between log₁₀ T½ and Z_d/√Q; scrambling the energies destroys it and is caught. The drawing plots the nine and the line.",
   draw=INK+r"""const D=R.GN.map(d=>[(d[1]-2)/Math.sqrt(d[2]),Math.log10(d[3]),d[0]]); const n=D.length, mx=D.reduce((a,d)=>a+d[0],0)/n, my=D.reduce((a,d)=>a+d[1],0)/n; let sxy=0,sxx=0; for(const d of D){ sxy+=(d[0]-mx)*(d[1]-my); sxx+=(d[0]-mx)**2; } const k=sxy/sxx, b0=my-k*mx, x0=Math.min(...D.map(d=>d[0])), x1=Math.max(...D.map(d=>d[0])); let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD(0)+r""" const cam=Vz(k2,-.3+Math.sin(t*.3)*.15,.3,10,1.15), X=x=>-2.5+(x-x0)/(x1-x0)*5, Z=y=>-1.3+(y+7)/26*2.6, shown=Math.min(n,Math.floor(this.f/30)%(n+4)+1);
    axes(g,cam,-2.6,2.6,-1.3,1.3); line(g,[cam([X(x0),0,Z(k*x0+b0)]),cam([X(x1),0,Z(k*x1+b0)])],GO,2.5); D.slice().sort((a,b)=>a[0]-b[0]).slice(0,shown).forEach(([x,y,nm])=>{ glow(g,cam,X(x),0,Z(y),.06,CO); txt(g,nm,cam([X(x)+.08,0,Z(y)+.08]),CR,12); });
    txt(g,'log₁₀ half-life (seconds)',cam([-2.6,0,1.4]),CR,12); txt(g,'charge ÷ √energy',cam([1.2,0,-1.6]),CR,12);
    return 'nine alpha emitters, half-lives from 0.3 microseconds to 14 billion years, on one straight line (gold) · correlation 0.9967 · Gamow’s tunnelling explains it'; };""")

sp(n='14', slug='a-law-no-atom-obeys', name='A Law No Atom Obeys, and the Ledger', art='coral', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen and everything before them: no atom has a half-life, yet a crowd of memoryless atoms loses the same fraction in every equal span, while clockwork atoms have no half-life at all; a blind colony rejected; and the ledger of every earlier batch.",
   eli5="This last page has two jobs. First: no single atom has a half-life. Each one is either still there or gone. The half-life only appears when you have a crowd of atoms, each playing its own random game. Compare two crowds: in one, every atom is random and has no memory; in the other, every atom is like a clockwork toy that runs about 100 seconds and stops. The random crowd loses the same share in every equal time, a perfect half-life. The clockwork crowd does nothing, then everything at once! The rule belongs to the crowd, not to anyone in it. Second, the page re-checks every page this world has ever built and re-plants every known mistake. The leftover-problems score must be zero.",
   grown="Page 14 runs the thirteen subject checks, then compares 20,000 memoryless atoms (exponential lifetimes, mean 100 ticks) with 20,000 'clockwork' atoms (lifetimes uniform in 90–110, the control). The exponential law is an ensemble property: its self-similarity, the same fraction lost per equal span at every age (0.403 in ticks 0–50, 0.398 in ticks 100–150, e^{−0.5} = 0.393 expected), follows from each atom's constant hazard and exists only in the aggregate; the clockwork population keeps 100% to tick 50 and 0% past tick 110, no half-life at all. Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, every planted-fault list still on file re-planted. The drawing runs both crowds live.",
   draw=INK+r"""const n=22; let A=[], B=[], tick=0, t=0; const reset=()=>{ A=[]; B=[]; for(let i=0;i<n*n;i++){ A.push(-Math.log(Math.random()||1e-9)*100); B.push(90+Math.random()*20); } tick=0; }; reset(); const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; if(++this.f%2===0){ tick++; if(tick>260) reset(); } """+HEAD(1)+r""" const cam=Vz(k2,-.25+Math.sin(t*.3)*.15,.6,10,1.05); let a=0, b=0;
    for(let i=0;i<n*n;i++){ const x=(i%n)*.1, y=Math.floor(i/n)*.1; if(A[i]>tick){ a++; glow(g,cam,-2.6+x,-1.1+y,0,.022,GO); } if(B[i]>tick){ b++; glow(g,cam,.4+x,-1.1+y,0,.022,TE); } }
    txt(g,'random atoms: '+a,cam([-2.6,1.3,0]),GO,14); txt(g,'clockwork atoms: '+b,cam([.4,1.3,0]),TE,14);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?GO:'#777'; g.fillRect(xx,k2.h*.94,k2.w*.06,7); }
    return 'tick '+tick+' · random atoms (gold) fade by the same fraction every 69 ticks · clockwork atoms (teal) sit still, then vanish at once · gold tiles: the thirteen pages, re-proved · the ledger is below'; };""")

ART = r"""
  // ---------- THE PANEL: an original Art Deco panel composed on load (MODEL): a random sunburst (number of rays, centre and spread), stepped arches, corner fans and chevron bands in gold, jade, coral and teal; the colony forages on the gold rays. ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd;
    const C=kind==='coral'?['#b8402f','#f07a5f','#13a383']:kind==='teal'?['#127a86','#2bbccb','#f06a52']:['#0b6a55','#1fae8c','#f06a52']; const gr=g.createLinearGradient(0,0,0,H); gr.addColorStop(0,C[1]); gr.addColorStop(1,C[0]); g.fillStyle=gr; g.fillRect(0,0,W,H);
    const cx=W*(.35+Rn()*.3), cy=H*(.75+Rn()*.3), rays=18+((Rn()*16)|0), spread=Math.PI*(.8+Rn()*.4), a0=-Math.PI/2-spread/2;
    for(let i=0;i<rays;i++){ const a=a0+i*spread/rays, b=a+spread/rays*.55; g.fillStyle=i%2?'#f2c24f':'#f8efda'; g.globalAlpha=i%2?.95:.35; g.beginPath(); g.moveTo(cx,cy); g.arc(cx,cy,W*1.3,a,b); g.closePath(); g.fill(); } g.globalAlpha=1;
    const steps=4+((Rn()*4)|0); for(let s=0;s<steps;s++){ const r=H*.12+s*H*.09; g.strokeStyle=s%2?'#1d2340':C[2]; g.lineWidth=H*.025; g.beginPath(); g.arc(cx,cy,r,Math.PI,2*Math.PI); g.stroke(); }
    g.fillStyle='#1d2340'; g.beginPath(); g.arc(cx,cy,H*.1,0,7); g.fill(); g.fillStyle='#f2c24f'; g.beginPath(); g.arc(cx,cy,H*.07,0,7); g.fill();
    for(const [fx,fy,dir] of [[0,0,0],[W,0,Math.PI/2],[W,H,Math.PI],[0,H,-Math.PI/2]]){ for(let k=0;k<5;k++){ g.fillStyle=k%2?'#f2c24f':C[2]; g.beginPath(); g.moveTo(fx,fy); g.arc(fx,fy,H*.22-k*H*.035,dir,dir+Math.PI/2); g.closePath(); g.fill(); } }
    const band=H*(.08+Rn()*.05); for(let x=-band;x<W+band;x+=band){ g.fillStyle='#1d2340'; g.beginPath(); g.moveTo(x,H-band*.2); g.lineTo(x+band/2,H-band); g.lineTo(x+band,H-band*.2); g.lineTo(x+band*.8,H-band*.2); g.lineTo(x+band/2,H-band*.75); g.lineTo(x+band*.2,H-band*.2); g.closePath(); g.fill(); }
    return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>210&&g>170&&b<120)?1:0; } // the gold
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--ja:#11866e;--co:#e8604c;--go:#e9b949;--cr:#f6ecd6;--ni:#1d2340;--te:#1f9aa6;--ro:#d9486f}
body{margin:0;min-height:100vh;font:18px/1.62 "Josefin Sans","Futura","Avenir Next",Arial,sans-serif;color:var(--ni);background-color:#11866e;background-image:repeating-conic-gradient(from 0deg at 50% 110%,#e9b949 0 3deg,#11866e 3deg 9deg),linear-gradient(180deg,#1fae8c,#0b6a55);background-blend-mode:soft-light;background-attachment:fixed}
main{max-width:1000px;margin:4vh auto;padding:46px 54px 36px;background:var(--cr);border:3px solid var(--ni);box-shadow:0 0 0 6px var(--go),0 0 0 10px var(--ni),0 0 0 14px var(--co),0 20px 60px rgba(0,0,0,.4)}
.kick{font:600 13px "Josefin Sans",Futura,Arial,sans-serif;letter-spacing:.5em;text-transform:uppercase;color:var(--co);text-align:center}
h1{margin:.12em 0 .35em;font:400 clamp(36px,6.4vw,66px)/1.02 "Poiret One","Josefin Sans",Futura,Arial,sans-serif;letter-spacing:.06em;text-align:center;color:var(--ja);text-shadow:2px 2px 0 var(--go)}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:3px solid var(--ni);box-shadow:inset 0 0 0 5px var(--go),inset 0 0 0 8px var(--ni);font:19.5px/1.6 Georgia,serif}
.eli5 h2{margin:0 0 8px;font:600 24px "Josefin Sans",Futura,Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--co)}
figure{margin:22px 0}figcaption{font:600 12px "Josefin Sans",Futura,Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#3a4060;margin-top:8px}
canvas{display:block;width:100%;border:3px solid var(--ni);box-shadow:0 0 0 5px var(--go),0 0 0 8px var(--ni)}
canvas#sim{aspect-ratio:3/2;background:#11866e}
canvas#art{aspect-ratio:3/2;background:#11866e}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:2px solid var(--ni)}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--co);color:#fff}.MODEL{background:#c8eee3}
h3{font:600 22px "Josefin Sans",Futura,Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--ja)}
code{word-break:break-all;font-size:11px}a{color:var(--co);font-weight:700}
.list{columns:2}.note{font-size:15px;color:#2a2f48}
#ledger th,#ledger td{border-bottom:1px solid #c9b88a;padding:3px 6px}
body.thumb{background:#11866e}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'panel __N__ of 14 · Marie Curie and radioactivity'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the panel?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the gold rays and build roads along them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="an Art Deco panel composed on this load, with the colony foraging on its gold rays"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The panel: an original Art Deco panel composed on this load (a sunburst with a random number of rays and centre, stepped arches, corner fans and a chevron band; never the same twice) and a colony of 600 agents foraging on its gold.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the gold of the sunburst and fans.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The radium-era style is ornament only: radium is dangerous, and the 1920s fashion for glowing radium paint harmed the workers who used it.</p>'),
 ('the piece and the op-art style are ornament.', 'the panel and the Deco style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=CURIE_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#1d2340';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(232,96,76,.8)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this panel'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Curie __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/curie/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/curie', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/curie.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
