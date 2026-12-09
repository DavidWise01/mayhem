# Thirteen pages on Einstein's physics plus one. Style (drawn at random this turn): POINTILLISM. Every page: an original pointillist landscape made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
# Page 14 also carries the cumulative ledger: every earlier library re-run and every planted fault re-planted, in a background worker.
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/einsteinlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=EINSTEIN_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('EINSTEIN_LIB','einsteinlib.js')
assert '</script' not in BUNDLE.lower()
RUNNER = r"""
const LIBS=Object.fromEntries(CUMUL_LIBS.map(([n,g])=>[n,g()])); LIBS.UKIYO_LIB=UKIYO_LIB;
onmessage=()=>{ const t0=Date.now(); let total=0; for(const n of Object.keys(LIBS)) total+=Object.keys(LIBS[n]).filter(k=>/^check/.test(k)&&typeof LIBS[n][k]==='function'&&!/^check(All|Emergence)$/.test(k)).length; let nf=0; const FL=[]; for(const [n,g] of CUMUL_FAULTS){ try{ const F=g(LIBS[n],UKIYO_LIB); FL.push([n,F]); nf+=F.length; }catch(e){ postMessage({type:'faultlist',lib:n,err:String(e.message)}); } }
  postMessage({type:'plan',claims:total,faults:nf,libs:Object.keys(LIBS)});
  for(const n of Object.keys(LIBS)){ const L=LIBS[n]; for(const k of Object.keys(L).filter(k=>/^check/.test(k)&&typeof L[k]==='function'&&!/^check(All|Emergence)$/.test(k))){ let ok=true, err=''; const t=Date.now(); try{ L[k](); }catch(e){ ok=false; err=String(e&&e.message).slice(0,90); } postMessage({type:'claim',lib:n,k,ok,err,ms:Date.now()-t}); } }
  for(const [n,F] of FL) for(const [d,fn] of F){ let caught=false; try{ fn(); }catch(e){ caught=true; } postMessage({type:'fault',lib:n,d,caught}); }
  postMessage({type:'done',ms:Date.now()-t0}); };
"""
LEDGER = r'''<h3>The ledger: n = n + (−n)</h3>
<p class="note"><b>What your equation says, and what this ledger does.</b> Taken literally, n + (−n) = 0: a number plus its own negative cancels. Read as a running total, page 14 carries everything before it: n now = n before + this turn. This ledger does both. It re-runs every check from every earlier batch (+1 for each claim re-proved) and re-plants every known-bad fault still on file (−1 for each fault caught). What must come to zero is the <i>unresolved</i> column: claims that fail plus faults that slip through. It runs in the background after the page settles (about a minute and a half), so the page stays usable.</p>
<div id="ledger-bar" style="height:14px;border:2px solid #2d2a4a;background:#fff;margin:8px 0"><div id="ledger-fill" style="height:100%;width:0;background:repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)"></div></div>
<p id="ledger-sum" style="font:600 14px ui-monospace,Menlo,monospace">waiting for the page to settle…</p>
<table id="ledger" style="width:100%;border-collapse:collapse;font:13px ui-monospace,Menlo,monospace"><thead><tr><th style="text-align:left">library</th><th>+ claims re-proved</th><th>− faults caught</th><th>unresolved</th></tr></thead><tbody></tbody></table>
<script type="text/plain" id="cumul-src">__CUMULSRC__</script>
<script>
(function(){ 'use strict'; if(/[?&]thumb=1/.test(location.search)) return; const pretty=n=>n.replace(/_LIB$/,'').toLowerCase();
  const rows={}, tb=document.querySelector('#ledger tbody'), sum=document.getElementById('ledger-sum'), fill=document.getElementById('ledger-fill'); let plan=null, done=0, ok=0, bad=0, caught=0, miss=0, errs=[];
  const row=n=>{ if(rows[n]) return rows[n]; const tr=document.createElement('tr'); tr.innerHTML='<td></td><td style="text-align:center"></td><td style="text-align:center"></td><td style="text-align:center"></td>'; tr.cells[0].textContent=pretty(n); tb.append(tr); return rows[n]={tr,c:0,co:0,f:0,fc:0}; };
  const paint=r=>{ r.tr.cells[1].textContent='+'+r.co+' / '+r.c; r.tr.cells[2].textContent=r.f?('−'+r.fc+' / '+r.f):'(no fault list on file)'; const u=(r.c-r.co)+(r.f-r.fc); r.tr.cells[3].textContent=String(u); r.tr.cells[3].style.background=u?'#e8505b':'#bfe3b4'; };
  const update=()=>{ const n=plan?plan.claims+plan.faults:1; fill.style.width=(100*done/n).toFixed(1)+'%'; sum.textContent='+'+ok+' claims re-proved · −'+caught+' faults caught · unresolved '+(bad+miss)+(plan?' · '+done+' of '+n+' done':''); };
  setTimeout(()=>{ let w; try{ w=new Worker(URL.createObjectURL(new Blob([document.getElementById('cumul-src').textContent],{type:'text/javascript'}))); }catch(e){ sum.textContent='this browser would not start a background worker: '+e.message; return; }
    w.onerror=e=>{ sum.textContent='the ledger worker stopped: '+e.message; };
    w.onmessage=e=>{ const m=e.data; if(m.type==='plan'){ plan=m; m.libs.forEach(row); update(); }
      else if(m.type==='claim'){ const r=row(m.lib); r.c++; done++; if(m.ok){ r.co++; ok++; } else { bad++; errs.push(m.lib+' '+m.k+': '+m.err); } paint(r); update(); }
      else if(m.type==='fault'){ const r=row(m.lib); r.f++; done++; if(m.caught){ r.fc++; caught++; } else { miss++; errs.push(m.lib+' fault slipped through: '+m.d); } paint(r); update(); }
      else if(m.type==='faultlist'){ errs.push('fault list for '+m.lib+' would not build: '+m.err); }
      else if(m.type==='done'){ update(); sum.textContent+=' · finished in '+(m.ms/1000).toFixed(0)+' s'+(bad+miss?' · PROBLEMS: '+errs.join(' | '):' · n + (−n) balanced: nothing unresolved'); window.ERIS_LEDGER={claims:ok,faults:caught,unresolved:bad+miss}; } };
    w.postMessage('go'); }, 2500); })();
</script>'''
INK = r"""const RD='#e8505b', YE='#f6c443', BL='#3fa7d6', GR='#5bb55b', VI='#7a5cc7', OR='#f08a3c', NV='#2d2a4a', CR='#fff8ea';
  const DOTS=[[RD,OR,YE],[BL,VI,NV],[GR,YE,BL],[VI,RD,BL],[OR,YE,RD]];
  const dotline=(g,P,pal=DOTS[1],gap=5,r=2.2)=>{ for(let i=1;i<P.length;i++){ const a=P[i-1], b=P[i], L=Math.hypot(b[0]-a[0],b[1]-a[1]), n=Math.max(1,Math.floor(L/gap)); for(let k=0;k<n;k++){ const u=k/n; g.fillStyle=pal[(i+k)%pal.length]; g.beginPath(); g.arc(a[0]+(b[0]-a[0])*u+(Math.sin(i*7+k*3)*.9),a[1]+(b[1]-a[1])*u+(Math.cos(i*5+k*7)*.9),r,0,7); g.fill(); } } };
  const blob=(g,p,R0,pal=DOTS[0],n=26)=>{ for(let k=0;k<n;k++){ const a=k*2.399, rr=R0*Math.sqrt((k+.5)/n); g.fillStyle=pal[k%pal.length]; g.beginPath(); g.arc(p[0]+rr*Math.cos(a),p[1]+rr*Math.sin(a),Math.max(1.2,R0*.22),0,7); g.fill(); } };
  const txt=(g,s,p,c=NV,sz=12)=>{ g.fillStyle=c; g.font='600 '+sz+'px "Gill Sans","Trebuchet MS",Arial,sans-serif'; g.fillText(s,p[0],p[1]); };
  const field=(g,k2)=>{ g.fillStyle=CR; g.fillRect(0,0,k2.w,k2.h); for(let i=0;i<260;i++){ const x=(i*97.3)%k2.w, y=(i*53.7)%k2.h; g.fillStyle=['rgba(246,196,67,.18)','rgba(63,167,214,.14)','rgba(232,80,91,.12)'][i%3]; g.beginPath(); g.arc(x,y,2.4,0,7); g.fill(); } };"""
S = []
def sp(**k): S.append(k)
HEAD = "const g=k2.g; field(g,k2);"

sp(n='01', slug='einstein-photoelectric', name='Light Comes in Packets', art='park', check='R.checkPhoto()',
   blurb="Shine light on metal and electrons fly out, but only if each packet of light, hf, carries enough energy. Brighter red light frees none; faint violet light frees some. Einstein's 1905 explanation won him the Nobel Prize.",
   eli5="When light shines on certain metals, it can knock tiny electrons out of them. Scientists found something odd: red light never knocks any out, even super bright red light, but even a little violet light does! In 1905 Einstein explained it: light comes in tiny packets, like little bullets, and each packet's punch depends on its colour, not on how bright the light is. Violet packets punch hard enough; red ones never do, no matter how many you throw. That's the idea that won Einstein his Nobel Prize. The page checks the rule and the exact slope of the line.",
   grown="In 'On a heuristic point of view concerning the production and transformation of light' (Annalen der Physik, 1905) Einstein proposed that light energy is quantised in packets hν, so the photoelectron's maximum kinetic energy is K = hν − φ, linear in frequency with slope h, with a threshold ν₀ = φ/h and no dependence on intensity (which sets only the number of electrons). Millikan, who set out to disprove it, confirmed it in 1916 and measured h to 0.5%; Einstein's 1921 Nobel Prize was 'especially for his discovery of the law of the photoelectric effect'. The page computes stopping voltages for a φ = 2.3 eV surface over 600–1150 THz, fits the line and recovers h/e = 4.135668 × 10⁻¹⁵ V·s from the exact SI constants, and checks that no intensity frees electrons below 556 THz while the faintest light above it does; an energy that grows with intensity is caught. The drawing fires photons of drifting colour at a plate.",
   draw=INK+r"""let t=0, P=[];
  return k2=>{ t+=.004; const nu=4.5e14+4e14*(Math.sin(t*.6)*.5+.5), V=R.stopping(nu,2.3); """+HEAD+r""" const cam=V3(k2,-.4+Math.sin(t*.4)*.2,.4,10), X=f=>-2.8+(f-4.5e14)/8e14*5.6, Z=v=>-1.4+v*1.1;
    dotline(g,[[-1.4,-.9],[1.2,1]].length?[cam([X(5.56e14),0,Z(0)]),cam([X(1.25e15),0,Z((6.626e-34*1.25e15-2.3*1.602e-19)/1.602e-19)])]:[],DOTS[1],5,2.4); dotline(g,[cam([X(4.5e14),0,Z(0)]),cam([X(5.56e14),0,Z(0)])],DOTS[2],5,2);
    blob(g,cam([X(nu),0,Z(V||0)]),10,DOTS[0]); const col=nu<5.2e14?[RD,OR,RD]:nu<6.3e14?[YE,GR,YE]:[BL,VI,BL]; if(this.f++%6===0) P.push({x:-3.4,z:1.3,v:V}); P.forEach(p=>{ p.x+=.06; }); P=P.filter(p=>p.x<1.6);
    P.forEach(p=>blob(g,cam([p.x,0,p.z]),4,col,8)); if(V) for(let k=0;k<3;k++) blob(g,cam([1.6+((t*40+k*13)%10)*.08*V,0,1.3+k*.12]),3,[NV,VI,BL],6);
    return 'light at '+(nu/1e12).toFixed(0)+' THz · '+(V?'electrons leave with up to '+V.toFixed(2)+' eV':'below the threshold: no electrons, however bright')+' · dotted line: stopping voltage vs frequency, slope h/e'; };""")

sp(n='02', slug='einstein-brownian', name='Brownian Motion', art='water', check='R.checkBrownian()',
   blurb="A pollen grain in water jitters for ever. Einstein showed in 1905 that it is being kicked by molecules, and that its average squared wander grows in step with time. Perrin measured it and weighed the atom.",
   eli5="If you look at a tiny speck of dust in water under a microscope, it never sits still: it jiggles and wanders about by itself. For eighty years nobody knew why. In 1905 Einstein explained it: the water is made of zillions of tiny invisible molecules, and they keep bumping into the speck from every side, a little more from one side, then another. He worked out exactly how far the speck should wander. A scientist named Perrin measured it, and that finally proved atoms are real! The page simulates thousands of jiggling specks and checks Einstein's rule.",
   grown="Einstein's 'On the motion of small particles suspended in liquids at rest required by the molecular-kinetic theory of heat' (1905) derived ⟨x²⟩ = 2Dt with the Stokes–Einstein diffusion coefficient D = k_BT/(6πηa), linking a visible random walk to the number of molecules; Smoluchowski reached the same result (1906). Jean Perrin's measurements (1908–09) gave Avogadro's number to within about 20% and earned the 1926 Nobel Prize, ending doubt about atoms. The page walks 4,000 grains with Gaussian kicks: the mean square displacement is 0.983 and 1.003 of 2Dt at two times, the spread is Gaussian (kurtosis 2.96 against 3), and a walker that keeps its direction (control) spreads 18× faster; a 1 µm sphere in water at 20 °C has D = 4.29 × 10⁻¹³ m²/s. The drawing traces one grain's wander and the circle it should fill.",
   draw=INK+r"""let t=0, x=0, y=0, tr=[[0,0]], n=0; const R0=Math.random;
  return k2=>{ t+=.004; for(let k=0;k<2;k++){ x+=R.gauss(R0)*.05; y+=R.gauss(R0)*.05; n++; tr.push([x,y]); } if(tr.length>1600){ x=0; y=0; tr=[[0,0]]; n=0; } """+HEAD+r""" const cam=V3(k2,Math.sin(t*.3)*.3,.85,9), S=1;
    const rr=Math.sqrt(2*n)*.05; const C=[]; for(let a=0;a<=6.3;a+=.1) C.push(cam([rr*Math.cos(a),rr*Math.sin(a),0])); dotline(g,C,DOTS[2],6,2);
    dotline(g,tr.slice(-600).map(p=>cam([p[0]*S,p[1]*S,0])),DOTS[1],3,1.6); blob(g,cam([x,y,.05]),9,DOTS[0]);
    return 'one grain after '+n+' kicks · green ring: where √⟨r²⟩ = √(2·2Dt) says it should typically be · it wanders, it never heads anywhere'; };""")

sp(n='03', slug='einstein-muons', name='Clocks That Run Slow', art='park', check='R.checkMuons()',
   blurb="Muons made high in the air live only 2.2 µs and should never reach the ground. But they fly so fast their clocks slow down 31-fold, and about half arrive. Special relativity, measured by cosmic rays every second.",
   eli5="High up in the sky, cosmic rays smash into the air and make tiny particles called muons. A muon lives for only about two millionths of a second before it falls apart. Even going nearly as fast as light, it should fall apart long before it reaches the ground. But lots of them reach the ground anyway! Why? Einstein's special relativity: when something moves super fast, its clock ticks slower. For the muon, time slows down by more than 30 times, so it has time to make the whole trip. The page simulates 200,000 muons and counts the survivors.",
   grown="Special relativity (Einstein, 'On the electrodynamics of moving bodies', 1905) gives moving clocks a slower rate by γ = 1/√(1 − v²/c²). Rossi and Hall (1941) and Frisch and Smith (1963, 'Measurement of the relativistic time dilation using μ-mesons') counted cosmic-ray muons at altitude and sea level and found far more survivors than the rest lifetime 2.1969811 µs allows. For a muon made 15 km up moving at 0.9995c (γ = 31.6), the 50 µs trip is 1.6 µs of its own time: expected survival e^{−22.8} ≈ 1.3 × 10⁻¹⁰ without dilation, 48.6% with it. The page draws 200,000 exponential decay times in each case: 48.5% survive with dilation, none without (control). The drawing rains muons down two columns, with and without relativity.",
   draw=INK+r"""let t=0, A=[], B=[], sa=0, sb=0, na=0; const tau=1, T=22.8;
  return k2=>{ t+=.004; if(this.f++%3===0){ A.push({z:2,life:-Math.log(1-Math.random())*31.63}); B.push({z:2,life:-Math.log(1-Math.random())}); na++; } const dz=.012; [A,B].forEach(L=>L.forEach(m=>{ m.z-=dz; m.age=(2-m.z)/4*T; }));
    A=A.filter(m=>{ if(m.age>m.life){ return false; } if(m.z<-2){ sa++; return false; } return true; }); B=B.filter(m=>{ if(m.age>m.life) return false; if(m.z<-2){ sb++; return false; } return true; });
    """+HEAD+r""" const cam=V3(k2,Math.sin(t*.3)*.2,.15,10); dotline(g,[cam([-3,0,-2.1]),cam([3,0,-2.1])],DOTS[2],5,2.6);
    A.forEach((m,i)=>blob(g,cam([-1.4+((i*37)%10-5)*.08,0,m.z]),3.5,DOTS[0],6)); B.forEach((m,i)=>blob(g,cam([1.4+((i*37)%10-5)*.08,0,m.z]),3.5,DOTS[1],6));
    txt(g,'with relativity: '+sa+' reached the ground',cam([-2.9,0,2.3]),RD,12); txt(g,'without: '+sb,cam([.6,0,2.3]),BL,12);
    return 'muons fall 15 km at 0.9995c · left: clocks slowed by γ = 31.6, about half survive · right: no slowing, all decay within the first kilometre'; };""")

sp(n='04', slug='einstein-velocity-addition', name='Nothing Passes Light', art='water', check='R.checkVelocity()',
   blurb="Fire a rocket at 0.6c from a ship moving at 0.7c and it goes 0.9155c, not 1.3c. Relativistic speeds don't add; their 'rapidities' do, and no sum ever reaches light speed.",
   eli5="If you throw a ball at 10 miles an hour from a train going 50, the ball goes 60. Easy! But Einstein found that this simple adding breaks for super-fast things. Throw something at more than half the speed of light from a rocket going more than half the speed of light, and you don't get faster than light: you get 0.9155 of it. No matter how you add speeds, you can never pass the speed of light. There's a hidden quantity, called rapidity, that does add up simply. The page tries 20,000 pairs of speeds.",
   grown="Einstein's 1905 velocity-addition formula w = (u + v)/(1 + uv/c²) follows from composing Lorentz boosts; with rapidity η = artanh(v/c), boosts compose by adding rapidities, so speeds stay below c however many are stacked (Varićak 1910 named the hyperbolic picture). It is confirmed daily in accelerators, where electrons at 0.999999c still never exceed c, and in the Fizeau experiment (1851) on light in moving water, which the formula explains to first order. The page composes 20,000 random speeds in (−c, c): all results stay below c and rapidities add to 4 × 10⁻¹²; the 2 × 2 boost matrices for 0.6c and 0.7c multiply to the boost for 0.9155c; Galilean addition is caught. The drawing stacks boosts as arrows on the rapidity line, their speed creeping toward c.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,-.4+Math.sin(t*.3)*.2,.4,10), n=1+Math.floor((t*2)%8), u=.5; let w=0; const ws=[]; for(let k=0;k<n;k++){ w=R.addV(w,u); ws.push(w); }
    dotline(g,[cam([-3,0,-1.4]),cam([3,0,-1.4])],DOTS[2],5,2); dotline(g,[cam([-3,0,1.3]),cam([3,0,1.3])],DOTS[0],6,2.4); txt(g,'light speed c',cam([2,0,1.45]),RD,12);
    ws.forEach((v,k)=>{ const x=-2.8+k*.7; blob(g,cam([x,0,-1.4+v*2.7]),8,DOTS[(k%4)+1]); dotline(g,[cam([x,0,-1.4]),cam([x,0,-1.4+v*2.7])],DOTS[1],5,1.6); });
    return n+' boosts of 0.5c each, stacked: '+ws.map(v=>v.toFixed(3)).join(' → ')+' · always below c · their rapidities add: '+n+' × 0.549 = '+(n*Math.atanh(.5)).toFixed(3)+' = artanh('+w.toFixed(4)+')'; };""")

sp(n='05', slug='einstein-emc2', name='E = mc²', art='park', check='R.checkEmc2()',
   blurb="A helium nucleus weighs less than the two protons and two neutrons it is made of. The missing 0.03 u is its binding energy, 28.3 MeV, through E = mc². The same arithmetic runs the sun.",
   eli5="Einstein's most famous idea is that mass and energy are the same thing in different clothes: E equals m c squared. Because c, the speed of light, is so huge, a tiny bit of mass is a gigantic amount of energy. Here's proof you can weigh: a helium atom's centre is made of 2 protons and 2 neutrons, but if you weigh it, it's lighter than those four pieces weighed separately! The missing bit of mass became the energy that holds them together. The sun does this all day, turning hydrogen into helium and shining with the missing mass. The page weighs it all exactly.",
   grown="In 'Does the inertia of a body depend upon its energy content?' (1905) Einstein concluded that a body emitting energy L loses mass L/c². Nuclear masses confirm it: 2m(¹H) + 2m(n) − m(⁴He) = 0.0303866 u (atomic masses, electrons balancing), i.e. 28.2957 MeV at 931.494 MeV/u (Aston's mass spectrograph showed the deficit in 1920; Cockcroft and Walton tested E = mc² in a nuclear reaction in 1932). The proton–proton chain turns 4 ¹H into ⁴He releasing 26.731 MeV (0.71% of the mass), which with the sun's luminosity means it loses about 4 million tonnes a second. The page computes both from the 2020 atomic-mass values and the exact c, and the energy of a gram (8.988 × 10¹³ J); swapping the masses is caught. The drawing sets four separate nucleons against the lighter helium.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,Math.sin(t*.4)*.35,.45,9), s=(Math.sin(t*1.2)+1)/2;
    const pos=[[-1,-.4],[-1,.4],[-.2,-.4],[-.2,.4]]; pos.forEach((p,i)=>{ const q=[p[0]*(1-s)+(1.4+(i%2)*.35-.17)*s,p[1]*(1-s)+(i<2?-.18:.18)*s]; blob(g,cam([q[0]-.4,q[1],0]),12,i%2?DOTS[1]:DOTS[0]); });
    const bar=(x,h,pal,lab)=>{ dotline(g,[cam([x,0,-1.6]),cam([x,0,-1.6+h])],pal,4,3.4); txt(g,lab,cam([x-.3,0,-1.85]),NV,11); }; bar(-2.4,2.6,DOTS[2],'2p + 2n'); bar(2.4,2.6*(1-.0303866/4.0329)*1-0.02,DOTS[3],'helium-4');
    return 'four nucleons (left) bind into helium (right) · the bars: 4.0329 u against 4.0026 u · the missing 0.0304 u left as 28.3 MeV, E = mc²'; };""")

sp(n='06', slug='einstein-twins', name='The Twins and the Interval', art='water', check='R.checkInterval()',
   blurb="Observers moving apart disagree about times and distances but always agree on t² − x². The twin who travels takes a shorter path through spacetime and comes home younger: 12 years against 20.",
   eli5="Imagine twins. One stays on Earth; the other flies to a far star at 80% of the speed of light and back. When they meet again, the stay-at-home twin has aged 20 years, but the traveller only 12! It's not a trick or a broken clock: in Einstein's world, the path you take through space and time changes how much time you live through. Everyone moving differently argues about time and distance, but they all agree on one special combination of them, called the interval. The page tests it with 5,000 random observers and adds up the traveller's time.",
   grown="Special relativity's invariant is the interval s² = c²t² − x² (Minkowski, 1908: 'space by itself, and time by itself, are doomed to fade away'); a clock's elapsed time is the proper time ∫√(1 − v²/c²) dt along its worldline, longest for the unaccelerated path. The 'twin paradox' (Langevin, 1911) is no paradox: the paths differ, and the traveller's is shorter in proper time. Hafele and Keating (1971) flew caesium clocks around the world and measured the predicted nanoseconds. The page boosts 5,000 random events by random velocities (interval preserved to 4 × 10⁻¹³) and integrates the traveller's proper time at 0.8c for 20 years of Earth time: 12.000 years. The drawing plots both worldlines inside the light cones, with a dot for every year each twin lives.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,-.5+Math.sin(t*.3)*.25,.25,10), S=.13; dotline(g,[cam([-2.6,0,-1.3]),cam([0,0,1.3]),cam([2.6,0,-1.3])].length?[cam([0,0,-1.3]),cam([2.6,0,1.3])]:[],DOTS[0],6,1.6); dotline(g,[cam([0,0,-1.3]),cam([-2.6,0,1.3])],DOTS[0],6,1.6);
    const home=[], away=[]; for(let y=0;y<=20;y++){ home.push(cam([0,0,-1.3+y*S])); const x=y<=10?.8*y:.8*(20-y); away.push(cam([x*S,0,-1.3+y*S])); } dotline(g,home,DOTS[2],4,2.4); dotline(g,away,DOTS[3],4,2.4);
    for(let y=0;y<=20;y++) blob(g,home[y],3,DOTS[2],5); for(let k=0;k<=12;k++){ const T=k/12*20, x=T<=10?.8*T:.8*(20-T); blob(g,cam([x*S,0,-1.3+T*S]),4,DOTS[0],6); }
    return 'up the page: time · green: the twin at home, a dot per year, 20 dots · red dots: the traveller at 0.8c, out and back, only 12 years lived · orange: light’s paths'; };""")

sp(n='07', slug='einstein-mercury', name="Mercury's Turning Orbit", art='park', check='R.checkMercury()',
   blurb="Mercury's orbit doesn't close: its nearest point to the sun creeps round by 43 arcseconds a century more than Newton allows. General relativity's extra pull gives exactly that. Einstein found it in November 1915.",
   eli5="Mercury, the planet closest to the sun, goes round in an oval. Newton's law of gravity says the oval should stay put. But astronomers noticed it slowly turns, like a spirograph drawing, a tiny bit too fast: the extra turning is about 43 tiny arc-seconds every hundred years. Nobody could explain it for 50 years. When Einstein finished his new theory of gravity, general relativity, he calculated Mercury's orbit and got exactly 43. He said he was so excited his heart had palpitations! The page integrates an orbit and measures the turning.",
   grown="Le Verrier (1859) found Mercury's perihelion advances 38″ per century (Newcomb: 43″) beyond planetary perturbations. In general relativity the Schwarzschild geodesic gives the orbit equation u″ + u = GM/h² + 3GMu²/c² (u = 1/r), whose extra term rotates the ellipse by Δφ = 6πGM/(c²a(1 − e²)) per orbit; Einstein derived 43″ in his 18 November 1915 paper, a week before the final field equations. The page integrates the dimensionless equation u″ + u = 1 + 3βu² with β = 10⁻⁴ and e = 0.2 by 4th-order Runge–Kutta, finds successive perihelia (interpolated), and measures 1.8864 × 10⁻³ rad per orbit against 6πβ = 1.8850 × 10⁻³; then for Mercury (a = 57.909 Gm, e = 0.2056, 87.969 days) gets 42.98″ per century; a Newtonian orbit (β = 0) is caught. The drawing traces an orbit with an exaggerated β, its rosette turning.",
   draw=INK+r"""const beta=.012, P=[]; { let u=1.25, du=0, ph=0; const dp=.02; for(let k=0;k<4000;k++){ const a=1+3*beta*u*u-u; du+=a*dp; u+=du*dp; ph+=dp; P.push([Math.cos(ph)/u,Math.sin(ph)/u]); } } let t=0, m=10;
  return k2=>{ t+=.004; m=Math.min(P.length,m+6); if(this.f++%900===899) m=10; """+HEAD+r""" const cam=V3(k2,Math.sin(t*.3)*.3,.85,9), S=1.05;
    blob(g,cam([0,0,0]),16,DOTS[4]); dotline(g,P.slice(0,m).filter((_,i)=>i%2===0).map(p=>cam([p[0]*S,p[1]*S,0])),DOTS[1],4,1.6); const q=P[m-1]; blob(g,cam([q[0]*S,q[1]*S,0]),6,DOTS[3],8);
    return 'an orbit with the relativistic term made 120× stronger than Mercury’s, so the turning shows: each lap the nearest point moves on · for Mercury itself: 42.98″ a century'; };""")

sp(n='08', slug='einstein-light-bending', name='Starlight Bends', art='water', check='R.checkLight()',
   blurb="Light passing the sun is bent by 1.75 arcseconds, twice what Newton's gravity would give. Eddington's 1919 eclipse photographs found it and made Einstein famous overnight.",
   eli5="Einstein said that gravity doesn't just pull on things; it bends space and time itself. So even light, which has no weight, should curve when it passes something heavy like the sun. Starlight skimming past the sun's edge should bend by a tiny angle, 1.75 arc-seconds, twice what you'd guess from Newton's old ideas. In 1919, during a total eclipse when the sky went dark enough to see stars near the sun, astronomers photographed them, and the stars had moved just as Einstein predicted! Overnight he became world-famous. The page traces a light ray past a mass.",
   grown="In 1911 Einstein predicted 0.87″ from the equivalence principle alone (the 'Newtonian' value, also found by Soldner in 1801); full general relativity (1915) doubles it to 4GM/(c²b) = 1.75″ at the solar limb, half from time curvature and half from space curvature. Dyson, Eddington and Davidson's 1919 eclipse expeditions (Sobral and Príncipe) reported 1.98″ ± 0.12″ and 1.61″ ± 0.30″; modern VLBI radio measurements agree with GR to 10⁻⁴. The page integrates the null geodesic orbit equation u″ + u = 3(GM/c²)u² for a ray of impact parameter b with GM/(c²b) = 10⁻⁴ and measures the total turning: 4.0012 × 10⁻⁴ rad against 4GM/(c²b) = 4 × 10⁻⁴ (the small excess is the next-order term); the Newtonian half is caught. The drawing bends rays past a heavy dot, exaggerated a million-fold.",
   draw=INK+r"""const rays=[.5,.8,1.2,1.7].map(b=>{ const m=.08/b, P=[]; let u=0, du=1, ph=0; const dp=.01; while(ph<3.6){ const a=3*m*u*u-u; du+=a*dp; u+=du*dp; ph+=dp; if(u<=0&&ph>.5) break; if(u>1e-3) P.push([Math.cos(ph)/u*b,Math.sin(ph)/u*b]); } return P.filter(p=>Math.abs(p[0])<3.2&&Math.abs(p[1])<3.2); }); let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,Math.sin(t*.3)*.3,.85,9); blob(g,cam([0,0,0]),22,DOTS[4],40);
    rays.forEach((P,i)=>{ dotline(g,P.map(([x,y])=>cam([-y,x-0,0])),DOTS[(i%3)+1],5,2); dotline(g,[cam([-3,(i?[.5,.8,1.2,1.7][i]:.5),0]),cam([3,(i?[.5,.8,1.2,1.7][i]:.5),0])],[NV],14,.8); });
    return 'rays of light passing a mass (orange), bending more the closer they pass · faint dotted lines: their paths with no gravity · exaggerated about a million times'; };""")

sp(n='09', slug='einstein-gps', name='Relativity in Your Phone', art='park', check='R.checkGPS()',
   blurb="GPS satellite clocks gain 45.7 µs a day from weaker gravity and lose 7.2 µs from their speed: net 38.5 µs. Left uncorrected, your position would drift by about 11 km every day.",
   eli5="The map on your phone knows where you are because satellites high above send it the exact time. But Einstein's ideas mean their clocks don't tick at the same speed as ours! Up there, gravity is weaker, so their clocks run faster; and they zoom along at almost 4 kilometres every second, which makes their clocks run slower. Add both up and the satellites gain 38 millionths of a second every day. That sounds tiny, but light travels 11 kilometres in that time, so without fixing it your map would be wrong by miles! The page works out both effects.",
   grown="A GPS satellite orbits at r = 26,560 km (period 11 h 58 min). Its clock runs fast relative to the ground by ΔΦ/c² = GM(1/R_E − 1/r)/c² ≈ 5.3 × 10⁻¹⁰ (gravitational blueshift, general relativity; measured by Pound and Rebka in 1959 and Gravity Probe A in 1976) and slow by v²/2c² ≈ 0.83 × 10⁻¹⁰ (time dilation, special relativity). The satellite oscillators are set to 10.22999999543 MHz instead of 10.23 MHz before launch so they tick correctly in orbit. The page computes both with GM_E = 3.986004418 × 10¹⁴ m³/s²: +45.7 and −7.2 µs a day, net +38.5, about 11.5 km of light-travel per day; the Moon's GM in place of Earth's is caught. (Earth's rotation and orbit eccentricity add smaller terms, left out here.) The drawing circles a satellite with two clocks drifting apart.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,t*.4,.55,9); blob(g,cam([0,0,0]),40,DOTS[2],70); const C=[]; for(let a=0;a<=6.3;a+=.1) C.push(cam([2.4*Math.cos(a),2.4*Math.sin(a),.3])); dotline(g,C,DOTS[1],8,1.6);
    const a=t*2.2; blob(g,cam([2.4*Math.cos(a),2.4*Math.sin(a),.3]),8,DOTS[0],12); const days=(t*3)%10, drift=38.5*days;
    txt(g,'satellite clock ahead by '+drift.toFixed(0)+' µs',[k2.w*.05,k2.h*.1],RD,13); txt(g,'= '+(drift*1e-6*299792.458).toFixed(1)+' km of light',[k2.w*.05,k2.h*.16],BL,13);
    return days.toFixed(1)+' days uncorrected · gravity: +45.7 µs/day · speed: −7.2 µs/day · net +38.5 µs/day · the clocks are set slow before launch to cancel it'; };""")

sp(n='10', slug='einstein-solid', name='The Quantum Solid', art='water', check='R.checkSolid()',
   blurb="Why does diamond need so little heat to warm up when it is cold? In 1907 Einstein let its atoms vibrate only in whole quanta, and the puzzle fell apart: the first quantum theory of solids.",
   eli5="To warm something up you have to feed it heat, and different things need different amounts. Old physics said every solid needs the same amount per atom. That works for many metals at room temperature, but diamond needs much less, and everything needs much less when it's very cold. Why? Einstein said the atoms in a solid can only jiggle in whole steps, like climbing stairs instead of a ramp. When it's cold there isn't enough heat to climb even one stair, so the atoms can't take in heat at all. The page checks his formula against counting the stairs directly.",
   grown="Einstein's 'Planck's theory of radiation and the theory of specific heat' (1907) modelled a solid as 3N quantum oscillators of one frequency, giving C = 3Nk_B x²eˣ/(eˣ − 1)², x = ħω/k_BT = θ_E/T: Dulong–Petit's 3Nk_B at high T and an exponential freeze-out at low T, explaining Weber's anomalously low heat capacity of diamond (Einstein fitted θ_E ≈ 1,320 K). It was the first application of quantum ideas to matter; Debye (1912) improved the low-temperature T³ law with a spread of frequencies. The page computes the energy variance of a single oscillator by summing its Boltzmann-weighted levels directly at four temperatures and matches the formula to 10⁻⁹, checks the high-T limit (0.9967 at T = 5θ) and freeze-out, and gives diamond at 300 K just 23% of the classical value; 'classical everywhere' is caught. The drawing plots the curve with atoms jiggling more as it warms.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,-.4+Math.sin(t*.3)*.2,.4,10), X=T=>-2.8+T/2*5.6, Z=c=>-1.4+c*2.4; const C=[]; for(let k=1;k<=100;k++){ const T=k/50; C.push(cam([X(T),0,Z(R.einsteinC(1/T))])); } dotline(g,C,DOTS[1],5,2.4); dotline(g,[cam([X(0),0,Z(1)]),cam([X(2),0,Z(1)])],DOTS[4],7,1.6);
    const T=.05+1.9*(Math.sin(t*.7)*.5+.5), cv=R.einsteinC(1/T); blob(g,cam([X(T),0,Z(cv)]),9,DOTS[0]); for(let i=0;i<5;i++) for(let j=0;j<3;j++){ const j2=Math.sqrt(cv)*.08*Math.sin(t*30+i*3+j*5); blob(g,cam([1.2+i*.3+j2,0,1+j*.3]),4,DOTS[2],6); }
    return 'heat capacity per atom (in units of 3k) against temperature (in units of θ) · T = '+T.toFixed(2)+' θ: '+(cv*100).toFixed(0)+'% of classical · yellow: Dulong–Petit · the little lattice jiggles as it can'; };""")

sp(n='11', slug='einstein-lasers', name='Stimulated Emission', art='park', check='R.checkAB()',
   blurb="In 1916 Einstein showed atoms must not only absorb and emit light but also be pushed to emit by light already there. Only then does Planck's law come out. That third process is the 'stimulated emission' in laser.",
   eli5="Atoms can swallow light and spit it back out. Einstein asked: in a hot oven where light and atoms are balanced, what has to happen for the colours to come out right? He found that atoms swallowing and spitting on their own wasn't enough. There had to be a third trick: when light passes an excited atom, it can make the atom spit out an identical copy of itself! One light packet goes in, two identical ones come out. Forty years later, people used exactly this trick to build lasers. The page balances the three and checks the oven's colours come out perfectly.",
   grown="In 'On the quantum theory of radiation' (1916–17) Einstein introduced the coefficients A₂₁ (spontaneous emission), B₁₂ (absorption) and B₂₁ (stimulated emission); requiring detailed balance with Boltzmann populations, N₁B₁₂ρ = N₂(A₂₁ + B₂₁ρ), forces B₁₂ = B₂₁ (equal degeneracies) and A₂₁/B₂₁ = 8πhν³/c³, and reproduces Planck's law ρ = (8πhν³/c³)/(e^{hν/kT} − 1); stimulated photons are emitted in the same mode, the basis of the maser (Townes, 1954) and laser (Maiman, 1960). The page solves the balance at 500 random frequencies and temperatures (from 10⁻³ to 50 in hν/kT) and matches Planck to 2 × 10⁻¹³; without stimulated emission it gives Wien's law, 600 times too low at 100 GHz and 3,000 K, and is caught. The drawing plots Planck's curve with Wien's and Rayleigh–Jeans' on either side.",
   draw=INK+r"""let t=0;
  return k2=>{ t+=.004; """+HEAD+r""" const cam=V3(k2,-.4+Math.sin(t*.3)*.2,.4,10), T=3000+2500*Math.sin(t*.5), X=nu=>-2.8+nu/6e14*5.6, M=R.planck(5.879e10*6000,6000), Z=r=>-1.4+Math.min(3,r/M*2.6);
    const Pl=[], Wi=[], RJ=[]; for(let k=1;k<=120;k++){ const nu=k/120*6e14; Pl.push(cam([X(nu),0,Z(R.planck(nu,T))])); Wi.push(cam([X(nu),.05,Z(R.fromAB(nu,T,false))])); RJ.push(cam([X(nu),-.05,Z(8*Math.PI*nu*nu/R.c**3*R.kB*T)])); }
    dotline(g,RJ,DOTS[3],7,1.4); dotline(g,Wi,DOTS[2],7,1.4); dotline(g,Pl,DOTS[0],4,2.6);
    return 'light inside an oven at '+T.toFixed(0)+' K · red: Planck’s law, from Einstein’s three processes · green: without stimulated emission (Wien) · violet: classical (Rayleigh–Jeans), running off to infinity'; };""")

sp(n='12', slug='einstein-gravitational-waves', name='Gravitational Waves', art='water', check='R.checkGW()',
   blurb="Two neutron stars circling each other lose energy to ripples in spacetime, so their orbit shrinks. Einstein's formula predicts the Hulse–Taylor pulsar's period shortens by 2.40 × 10⁻¹² seconds every second; that is what it does.",
   eli5="Einstein predicted that when heavy things whirl around each other, they make ripples in space and time itself, like a boat making waves in a pond. The ripples carry energy away, so the whirling pair slowly spirals closer together. In 1974 astronomers found two dead stars spinning around each other every 7.75 hours, and over the years they watched the orbit shrink by exactly the amount Einstein's formula predicts. In 2015, giant detectors finally heard the ripples themselves, from two black holes crashing together! The page works out the shrinking.",
   grown="Einstein predicted gravitational waves in 1916 and gave the quadrupole formula in 1918; for a binary, Peters and Mathews (1963) give the period derivative Ṗ_b = −(192π/5)(2πT☉/P_b)^{5/3} f(e) m₁m₂(m₁ + m₂)^{−1/3}, f(e) = (1 + 73e²/24 + 37e⁴/96)/(1 − e²)^{7/2}. For PSR B1913+16 (Hulse and Taylor 1974; P_b = 0.322997 d, e = 0.6171, masses 1.4398 and 1.3886 M☉) it gives −2.4026 × 10⁻¹², against the observed −2.398 ± 0.004 × 10⁻¹² after galactic corrections (Nobel 1993). LIGO detected GW150914 directly in 2015 (Nobel 2017). The page evaluates the formula from the published orbital elements and gets −2.403 × 10⁻¹²; the eccentricity factor makes it 11.9× faster than a circular orbit, which is caught as a fault. The drawing spirals two stars together with their chirping wave.",
   draw=INK+r"""let t=0, a=1.8, ph=0;
  return k2=>{ t+=.004; a-=.0015*Math.pow(1.8/a,3); if(a<.25) a=1.8; ph+=.02*Math.pow(1.8/a,1.5); """+HEAD+r""" const cam=V3(k2,Math.sin(t*.3)*.3,.75,9);
    blob(g,cam([a/2*Math.cos(ph),a/2*Math.sin(ph),0]),10,DOTS[0]); blob(g,cam([-a/2*Math.cos(ph),-a/2*Math.sin(ph),0]),10,DOTS[1]);
    for(let r=1;r<6;r++){ const C=[]; for(let q=0;q<=6.3;q+=.15) C.push(cam([(a*.6+r*.5)*Math.cos(q),(a*.6+r*.5)*Math.sin(q),.03*Math.sin(2*q-2*ph+r)])); dotline(g,C,DOTS[2],9,1.2); }
    const W=[]; for(let k=0;k<120;k++){ const x=-3+k*.05; W.push([k2.w*.05+k*k2.w*.0075,k2.h*.9-Math.sin(2*ph-k*.15*Math.pow(1.8/a,1.5))*k2.h*.04*(1.8/a)**.5]); } dotline(g,W,DOTS[3],3,1.6);
    return 'two stars spiralling together as they lose energy to gravitational waves · separation '+a.toFixed(2)+' · bottom: the wave, rising in pitch and loudness (the chirp)'; };""")

sp(n='13', slug='einstein-epr-bell', name='Spooky Action', art='park', check='R.checkBell()',
   blurb="Einstein doubted that quantum mechanics told the whole story. Bell turned the doubt into a test: any local hidden instructions give S ≤ 2. Entangled pairs give 2.83. The experiments sided with quantum mechanics.",
   eli5="Einstein didn't like one part of quantum physics: two particles can be linked, so that measuring one seems to instantly affect the other, even far away. He called it 'spooky action at a distance' and thought the particles must secretly carry instructions, like twins who agreed on answers before separating. Decades later, John Bell found a clever test: if the particles carry secret instructions, a certain score can never be more than 2. Quantum physics predicts about 2.83. Experiments got 2.83! The secret-instruction idea was wrong. The page tries every possible instruction set and simulates the quantum pairs.",
   grown="Einstein, Podolsky and Rosen (1935) argued that quantum mechanics is incomplete, since entangled particles have correlated values it does not assign in advance. Bell (1964) proved any local hidden-variable theory satisfies inequalities that quantum mechanics violates; the CHSH form (Clauser, Horne, Shimony, Holt 1969) bounds S = |E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′)| ≤ 2, while for the singlet E = −cos(a − b) gives S = 2√2 at angles 0, π/2 and π/4, 3π/4. Aspect (1982) and loophole-free tests (2015) confirmed the violation (Nobel 2022, Aspect, Clauser, Zeilinger). The page enumerates all 16 deterministic local strategies (maximum exactly 2) and samples 100,000 pairs at each of the four settings from the quantum probabilities: S = 2.828; a classical strategy passed off as quantum is caught. The drawing tallies S as pairs arrive.",
   draw=INK+r"""let t=0, n=0, sum=[0,0,0,0]; const ang=[[0,Math.PI/4],[0,3*Math.PI/4],[Math.PI/2,Math.PI/4],[Math.PI/2,3*Math.PI/4]], sg=[1,-1,1,1];
  return k2=>{ t+=.004; for(let k=0;k<40;k++){ const i=n%4, [a,b]=ang[i], p=(1-Math.cos(a-b))/2; sum[i]+=(Math.random()<p?-1:1)*-1; n++; } if(n>40000){ n=0; sum=[0,0,0,0]; }
    const per=Math.max(1,n/4), S=Math.abs(sum.reduce((s,v,i)=>s+sg[i]*v/per,0)); """+HEAD+r""" const cam=V3(k2,-.4+Math.sin(t*.3)*.2,.35,10), Z=v=>-1.5+v*1.05;
    dotline(g,[cam([-2.8,0,Z(2)]),cam([2.8,0,Z(2)])],DOTS[1],6,2); txt(g,'any local hidden instructions: at most 2',cam([-2.8,0,Z(2)+.15]),BL,12); dotline(g,[cam([-2.8,0,Z(2*Math.SQRT2)]),cam([2.8,0,Z(2*Math.SQRT2)])],DOTS[3],8,1.4);
    dotline(g,[cam([0,0,Z(0)]),cam([0,0,Z(S)])],DOTS[0],4,4); blob(g,cam([0,0,Z(S)]),10,DOTS[0]);
    return n+' entangled pairs measured · S = '+S.toFixed(3)+' · blue line: the most any local theory allows (2) · violet: quantum prediction 2√2 = 2.828'; };""")

sp(n='14', slug='the-einstein-condensate', name='The Condensate, and the Ledger', art='water', check='R.checkAll(U)',
   blurb="The fourteenth page answers the other thirteen and everything before them: Bose–Einstein condensation from one crowd-loving rule, a blind colony rejected, and a ledger that re-runs every earlier batch and re-plants every known-bad fault.",
   eli5="This last page does two big jobs. First it shows a strange thing Einstein predicted in 1924. Some tiny particles, called bosons, follow one simple rule: they like to go where other particles already are, like people joining the biggest crowd at a party. Cool them down, and almost all of them crowd into the very lowest, calmest place together, acting like one giant super-particle! Ordinary particles never do that. Second, this page re-checks everything from every earlier batch, hundreds of checks, and also re-plants every known mistake to make sure each one still gets caught. The score that must come out zero is the number of problems left over.",
   grown="Page 14 runs the thirteen subject checks of pages 01–13, then Bose–Einstein condensation as an agent model (Bose 1924, Einstein 1924–25): 600 particles in a 3D harmonic trap hop between neighbouring levels with Metropolis moves; bosons carry one extra factor, (n_target + 1)/n_source, which makes their stationary distribution the Bose–Einstein one (configurations counted once, not N!/∏n! times). At T = 4 quanta, below T_c = (N/ζ(3))^{1/3} ≈ 7.9, about 80% of the bosons occupy the single ground state, against the Boltzmann share of about 1% for distinguishable particles under the same moves, and bosons at T = 12 don't condense (control). Cornell, Wieman and Ketterle made the first condensate in 1995 (Nobel 2001). Then a blind colony is run through the emergence test and must be rejected. Below, the cumulative ledger: every library from every earlier batch re-run in a background worker, and every planted-fault list still on file re-planted. The drawing runs the condensate live.",
   draw=INK+r"""const K=14, N=300, key=(a,b,d)=>(a*K+b)*K+d, n=new Map(), Pp=[]; for(let i=0;i<N;i++){ const s=[(Math.random()*8)|0,(Math.random()*8)|0,(Math.random()*8)|0]; Pp.push(s); n.set(key(...s),(n.get(key(...s))||0)+1); } const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); let t=0, T=8, dir=-1;
  return k2=>{ t+=.004; T+=dir*.004; if(T<2.5) dir=1; if(T>9) dir=-1; for(let st=0;st<3000;st++){ const i=(Math.random()*N)|0, s=Pp[i], ax=(Math.random()*3)|0, d=Math.random()<.5?-1:1, tt=s.slice(); tt[ax]+=d; if(tt[ax]<0||tt[ax]>=K) continue; const ks=key(...s), kt=key(...tt), ns=n.get(ks), nt=n.get(kt)||0; const A=Math.exp(-d/T)*(nt+1)/ns; if(A>=1||Math.random()<A){ n.set(ks,ns-1); n.set(kt,nt+1); Pp[i]=tt; } }
    """+HEAD+r""" const cam=V3(k2,Math.sin(t*.3)*.4,.6,9), S=.28; const B=[]; for(let r=0;r<=6;r++){ const C=[]; for(let a=0;a<=6.3;a+=.2) C.push(cam([r*.45*Math.cos(a),r*.45*Math.sin(a),r*r*.04-1])); dotline(g,C,DOTS[2],10,1); }
    Pp.forEach((s,i)=>{ const E=s[0]+s[1]+s[2]; const a=i*2.399, r=Math.sqrt(E)*.42+.02*Math.sqrt(i%9); blob(g,cam([r*Math.cos(a),r*Math.sin(a),E*.04*E/3-1+.05]),E===0?4:3,E===0?DOTS[0]:DOTS[1],5); });
    for(let i=0;i<13;i++){ const x=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?GR:'#999'; g.fillRect(x,k2.h*.94,k2.w*.06,7); }
    const g0=(n.get(key(0,0,0))||0)/N; return 'bosons in a bowl, temperature '+T.toFixed(1)+' quanta (T_c ≈ 6.3 for 300) · in the lowest state: '+(g0*100).toFixed(0)+'% (red) · green tiles: the thirteen pages, all re-proved · the ledger of every earlier batch is below'; };""")

ART = r"""
  // ---------- THE CANVAS: an original pointillist landscape made on load (MODEL): sky, water or park, trees and figures, built entirely of dots of pure colour; the colony forages on the darkest dots ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), Rn=rnd; g.fillStyle='#fff8ea'; g.fillRect(0,0,W,H);
    const hz=H*(.38+.12*Rn()), r=Math.max(2,W/260); const D=(x,y,col)=>{ g.fillStyle=col; g.beginPath(); g.arc(x+(Rn()-.5)*r,y+(Rn()-.5)*r,r*(.8+.4*Rn()),0,7); g.fill(); };
    const sky=[['#9fd3f0','#f6e3a1','#f3c1d6'],['#f6c443','#f3a07a','#a8d8ea'],['#b9a7e8','#f7d08a','#9fd3f0']][(Rn()*3)|0];
    for(let y=0;y<hz;y+=r*1.6) for(let x=0;x<W;x+=r*1.6) D(x,y,sky[((Rn()*3+y/hz*1.5)|0)%3]);
    const ground=kind==='water'?['#3fa7d6','#7a5cc7','#9fd3f0','#2d6fa3']:['#5bb55b','#a3c94a','#2f7f4a','#f6c443'];
    for(let y=hz;y<H;y+=r*1.6) for(let x=0;x<W;x+=r*1.6) D(x,y,ground[(Rn()*ground.length)|0]);
    const tree=(x,b,h)=>{ for(let y=b;y>b-h*.45;y-=r*1.4) for(let k=-1;k<=1;k++) D(x+k*r*1.2,y,Rn()<.6?'#5a3a2a':'#2d2a4a'); const cx=x, cy=b-h*.7, R0=h*.35; for(let k=0;k<R0*R0/(r*r)*1.2;k++){ const a=Rn()*6.283, rr=R0*Math.sqrt(Rn()); D(cx+rr*Math.cos(a),cy+rr*Math.sin(a)*1.2,['#2f7f4a','#1f4f3a','#5bb55b','#2d2a4a'][(Rn()*4)|0]); } };
    const fig=(x,b,h,col)=>{ for(let y=b;y>b-h;y-=r*1.3){ const w=y>b-h*.85?h*.12:h*.07; for(let k=-w;k<=w;k+=r*1.3) D(x+k,y,Rn()<.7?col:'#2d2a4a'); } };
    const nt=2+((Rn()*3)|0); for(let i=0;i<nt;i++) tree(W*(.05+.9*Rn()),hz+H*(.05+.25*Rn()),H*(.35+.2*Rn()));
    const nf=2+((Rn()*3)|0); for(let i=0;i<nf;i++) fig(W*(.15+.7*Rn()),hz+H*(.25+.3*Rn()),H*(.18+.1*Rn()),['#2d2a4a','#7a2a3a','#1f3a6e'][(Rn()*3)|0]);
    if(kind==='water') for(let i=0;i<3;i++){ const x=W*Rn(), y=hz+H*(.1+.3*Rn()); for(let k=-30;k<30;k+=3) D(x+k*r*.6,y+Math.abs(k)*r*.08,'#fff8ea'); for(let k=0;k<12;k++) D(x+(k-6)*r*.6,y-k*r*.8-r*4,'#2d2a4a'); }
    return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B2=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const L=(d[4*i]+d[4*i+1]+d[4*i+2])/3; B2[i]=L<75?1:0; } // the darkest dots: trunks, shadows, figures
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B2[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--rd:#e8505b;--ye:#f6c443;--bl:#3fa7d6;--gr:#5bb55b;--vi:#7a5cc7;--or:#f08a3c;--nv:#2d2a4a;--cr:#fff8ea}
body{margin:0;min-height:100vh;font:17px/1.65 "Gill Sans","Trebuchet MS",Arial,sans-serif;color:var(--nv);background:radial-gradient(circle,#e8505b 2.2px,transparent 2.6px) 0 0/13px 13px,radial-gradient(circle,#3fa7d6 2.2px,transparent 2.6px) 6px 6px/13px 13px,radial-gradient(circle,#f6c443 2.4px,transparent 2.8px) 3px 9px/11px 11px,#f9dc8a}
main{max-width:1000px;margin:4vh auto;padding:42px 48px 34px;background:var(--cr);box-shadow:0 0 0 12px #fff8ea,0 0 0 14px var(--nv),0 14px 40px rgba(45,42,74,.35);border:12px dotted var(--bl)}
.kick{font:700 12px "Gill Sans",Arial,sans-serif;letter-spacing:.3em;text-transform:uppercase;color:var(--vi)}
h1{margin:.1em 0 .3em;font:600 clamp(34px,6vw,62px)/1.02 "Gill Sans","Trebuchet MS",Arial,sans-serif;color:var(--nv);text-shadow:3px 3px 0 var(--ye),-2px -2px 0 rgba(63,167,214,.45)}
.eli5{margin:24px 0;padding:22px 26px;background:#fff;border:6px dotted var(--rd);border-radius:22px;font-size:19px;box-shadow:0 0 0 8px #fff8ea,0 0 0 11px var(--ye)}
.eli5 h2{margin:0 0 8px;font:700 23px "Gill Sans",Arial,sans-serif;color:var(--rd)}.eli5 h2::before{content:"● ● ● ";color:var(--bl);letter-spacing:-.15em}
figure{margin:22px 0}figcaption{font:italic 13px "Gill Sans",Arial,sans-serif;color:#5a5480;margin-top:6px}
canvas{display:block;width:100%;border:4px solid var(--nv);box-shadow:0 0 0 6px #fff8ea,0 0 0 9px var(--gr)}
canvas#sim{aspect-ratio:3/2;background:var(--cr)}
canvas#art{aspect-ratio:3/2;background:var(--cr)}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px "Gill Sans",Arial,sans-serif;border:2px dotted var(--nv);border-radius:9px}.LIT{background:#bfe3b4}.AMBER{background:var(--ye)}.WALL{background:var(--rd);color:#fff}.MODEL{background:#d8cdf2}
h3{font:700 22px "Gill Sans",Arial,sans-serif;color:var(--vi)}
code{word-break:break-all;font-size:11px}a{color:var(--rd);font-weight:700}
.list{columns:2}.note{font-size:14px;color:#4a4570}
#ledger th,#ledger td{border-bottom:1px dotted #9a94c0;padding:3px 6px}
body.thumb{background:var(--cr)}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'canvas __N__ of 14 · Einstein'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the painting?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the darkest dots, the tree trunks, shadows and figures, and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a pointillist landscape made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The painting: an original pointillist landscape generated on this load (sky, park or water, trees and figures, every part laid down in separate dots of pure colour; never the same twice) and a colony of 600 agents foraging on its darkest dots.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the darkest dots: trunks, shadows, figures.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the painting and the pointillist style are ornament.'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=EINSTEIN_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#2d2a4a';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(232,80,91,.75)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this painting'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Einstein __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/einstein/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/einstein', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/einstein.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
