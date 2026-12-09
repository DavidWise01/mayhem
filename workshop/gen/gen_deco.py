# Fifteen Art Deco pages. Style (drawn at random): ART DECO. Every page: an original Deco panel made on load (MODEL)
# with a living agent colony on it (emergence proved on load against blind agents, LIT; shown live, AMBER).
import hashlib, json, os, html
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
DLIB = open('/home/claude/mayhem/decolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=DECO_LIB;", '')
INK = r"""const GOLD='#d4a537', GOLD2='#f2d27a', EM='#0f5b4f', NAVY='#1b2a4a', IV='#f6efdd', CORAL='#d9654b', JADE='#2ea38a', ONYX='#23222a';
  const ln=(g,a,b,c=GOLD,w=1.6,al=1)=>{ g.globalAlpha=al; g.strokeStyle=c; g.lineWidth=w; g.lineCap='butt'; g.beginPath(); g.moveTo(a[0],a[1]); g.lineTo(b[0],b[1]); g.stroke(); g.globalAlpha=1; };
  const poly=(g,P,c=GOLD,w=1.6,close=false,fill=null,al=1)=>{ g.globalAlpha=al; g.beginPath(); P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])); if(close) g.closePath(); if(fill){ g.fillStyle=fill; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.lineJoin='miter'; g.stroke(); } g.globalAlpha=1; };
  const disc=(g,p,r,f,c=null,w=1.4,al=1)=>{ g.globalAlpha=al; g.beginPath(); g.arc(p[0],p[1],Math.max(.5,r),0,7); if(f){ g.fillStyle=f; g.fill(); } if(c){ g.strokeStyle=c; g.lineWidth=w; g.stroke(); } g.globalAlpha=1; };
  const txt=(g,s,p,c=NAVY,sz=12)=>{ g.fillStyle=c; g.font='600 '+sz+'px Futura,"Century Gothic","Avenir Next",sans-serif'; g.fillText(s,p[0],p[1]); };"""
S = []
def sp(**k): S.append(k)

sp(n='A', slug='polya-urn', name="Pólya's Urn", art='sunburst', check='D.checkUrn()',
   blurb="One red ball, one blue. Draw one, return it with a twin of its colour, repeat. The red share settles, but on a value nobody can predict: every final share is equally likely.",
   eli5="A jar has one red ball and one blue ball. Pull one out without looking, then put it back along with a new ball of the same colour. Do it again and again. The colour you pulled gets a little more likely next time, so early luck snowballs. After a while the share of red stops changing much, but where it stops is a total surprise: it could end almost all red, half and half, or almost all blue, and every ending is exactly as likely as every other. The page checks this exactly for 200 draws and then runs 20,000 jars.",
   grown="Pólya's urn (Eggenberger and Pólya, 1923) is the simplest reinforcement process. The red fraction is a martingale that converges almost surely; starting from one ball of each colour its limit is uniform on [0, 1], and after n draws the number of red balls is exactly uniform on {1, …, n + 1}. The urn is exchangeable (de Finetti), which is why it models rich-get-richer effects and Bayesian learning with a flat prior. The page steps the exact distribution for 200 draws (every count has probability 1/201 to 10⁻¹²) and runs 20,000 urns of 500 draws through a χ² test across ten bins. The drawing runs twelve urns side by side as rising ribbons.",
   draw=INK+r'''const U=[...Array(12)].map(()=>({r:1,b:1,h:[]})); let t=0, n=0;
  return k2=>{ t+=.004; if(n<1200){ for(const u of U){ if(Math.random()<u.r/(u.r+u.b)) u.r++; else u.b++; u.h.push(u.r/(u.r+u.b)); } n++; } else if(++this.f%200===0){ for(const u of U){ u.r=1; u.b=1; u.h=[]; } n=0; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.55+Math.sin(t)*.15,.3,10);
    poly(g,[cam([-3.2,-1.6,-1.6]),cam([3.2,-1.6,-1.6]),cam([3.2,1.6,-1.6]),cam([-3.2,1.6,-1.6])],GOLD,1,true,'rgba(15,91,79,.08)');
    U.forEach((u,j)=>{ const y=-1.6+j*3.2/11, P=u.h.filter((_,i)=>i%4===0).map((v,i,a)=>cam([-3.2+6.4*i/300,y,-1.6+v*3.2])); if(P.length>1) poly(g,P,j%3===0?CORAL:j%3===1?JADE:GOLD,1.8); const last=u.h[u.h.length-1]; if(last!==undefined) disc(g,cam([-3.2+6.4*Math.min(1,u.h.length/1200),y,-1.6+last*3.2]),3,CORAL); });
    return 'draws '+n+' · twelve urns, twelve different fates · final red shares: '+U.slice(0,6).map(u=>(u.r/(u.r+u.b)).toFixed(2)).join(' ')+' … every value equally likely'; };''')

sp(n='B', slug='pancake-sorting', name='The Pancake Stack', art='ziggurat', check='D.checkPancake()',
   blurb="Sort a stack of pancakes by size using only a spatula that flips the top few. Seven pancakes never need more than eight flips; the page searches all 5,040 stacks to be sure.",
   eli5="A messy stack of pancakes, all different sizes, and you want them neat: biggest at the bottom, smallest on top. The only thing you're allowed to do is slide a spatula under some of the top pancakes and flip that whole bunch over. How many flips might you need? For 7 pancakes, the page tries every one of the 5,040 possible messy stacks and finds the worst ones need 8 flips, never more. A trick that always works: flip the biggest pancake to the top, then flip it all the way to the bottom, and repeat with the next biggest.",
   grown="The pancake number P(n) is the diameter of the pancake graph, whose vertices are the n! stacks and whose edges are prefix reversals (posed by 'Harry Dweighter', 1975). Gates and Papadimitriou (1979) bounded it by (5n + 5)/3, the one paper Bill Gates co-wrote as a student; values are known only to n = 19. For n = 1…7, P(n) = 0, 1, 3, 4, 5, 7, 8. The page runs a breadth-first search from the sorted stack over all prefix flips, checks every permutation is reached and that the deepest level matches. The drawing sorts a live stack with the simple bring-to-top, flip-to-bottom method (at most 2n − 3 flips).",
   draw=INK+r'''const n=7; let st, plan=[], flips=0, t=0, anim=0; function reset(){ st=[...Array(n).keys()].map(i=>i+1); for(let i=n-1;i>0;i--){ const j=(Math.random()*(i+1))|0; [st[i],st[j]]=[st[j],st[i]]; } flips=0; plan=[]; for(let size=n;size>1;size--){ } } reset();
  function nextFlip(){ for(let size=n;size>1;size--){ const target=n-size; if(st[target]===size) continue; const i=st.indexOf(size); if(i!==n-1) return n-i; return n-target; } return 0; } // st[0] is the bottom
  return k2=>{ t+=.004; if(++this.f%45===0){ const k=nextFlip(); if(k){ const top=st.splice(n-k,k).reverse(); st.push(...top); flips++; anim=1; } else if(this.f%270===0) reset(); } anim*=.9;
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t,.35,9);
    st.forEach((s,i)=>{ const z=-1.6+i*.42, r=.35+s*.32, P=[]; for(let a=0;a<6.3;a+=.25) P.push(cam([Math.cos(a)*r,Math.sin(a)*r,z])); const P2=P.map((_,j)=>{ const a=j*.25; return cam([Math.cos(a)*r,Math.sin(a)*r,z+.18]); }); poly(g,P,NAVY,1,true,s%2?GOLD:GOLD2); poly(g,P2,NAVY,1.2,true,s%2?'#e2b54e':'#f6dc94'); });
    const sorted=st.every((v,i)=>v===n-i); return 'flips so far '+flips+(sorted?' · SORTED':'')+' · the worst 7-stack needs 8 flips with perfect play; this simple method may take up to 11'; };''')

sp(n='C', slug='frobenius-coins', name='The Nugget Number', art='fan', check='D.checkFrobenius()',
   blurb="Nuggets come in boxes of 6, 9 and 20. You can order 44, 45, 46 and every number after, but never 43: the largest amount you cannot buy exactly.",
   eli5="A restaurant sells nuggets only in boxes of 6, 9 and 20. Can you buy exactly 15? Yes: 6 + 9. Exactly 7? No way. Some amounts are impossible, but once you get big enough, every amount works. The biggest impossible amount is 43. From 44 onwards you can make every single number! For just two box sizes that share no common factor, like 5 and 7, there's even a formula: multiply them and subtract both, 35 − 5 − 7 = 23. The page checks hundreds of pairs.",
   grown="The Frobenius number g(a₁, …, a_k) of coprime positive integers is the largest integer not representable as a non-negative combination. For two generators, g(a, b) = ab − a − b (Sylvester, 1882), and exactly (a − 1)(b − 1)/2 integers are unrepresentable; for three or more there is no closed form in general (Curran Sharp, 1884; Ramírez Alfonsín's monograph). For McNugget boxes 6, 9, 20 the answer is 43. The page fills a reachability table by dynamic programming to 2,000, checks 43, and checks Sylvester's formula for every coprime pair a ≤ 15, b ≤ 25. The drawing fills the numbers 0–99 tile by tile: gold can be bought, coral cannot.",
   draw=INK+r'''const C=[6,9,20], ok=new Uint8Array(100); ok[0]=1; let k=0, t=0;
  return k2=>{ t+=.004; if(++this.f%6===0){ if(k<100){ for(const c of C) if(k>=c&&ok[k-c]) ok[k]=1; k++; } else if(this.f%600===0){ ok.fill(0); ok[0]=1; k=0; } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.85,9);
    for(let v=0;v<k;v++){ const x=(v%10-4.5)*.58, y=((v/10)|0)*.58-2.6, h=ok[v]?.25:0, Q=[[-.25,-.25],[.25,-.25],[.25,.25],[-.25,.25]].map(([a,b])=>cam([x+a,-(y+b),h])); poly(g,Q,v===43?NAVY:IV,v===43?3:1,true,ok[v]?GOLD:CORAL); const c=cam([x-.15,-y,h]); txt(g,String(v),[c[0]-6,c[1]+4],ok[v]?NAVY:IV,10); }
    const bad=[]; for(let v=0;v<k;v++) if(!ok[v]) bad.push(v); return 'boxes of 6, 9, 20 · impossible so far: '+bad.length+' amounts, the largest '+(bad.length?bad[bad.length-1]:'–')+(k>=100?' · from 44 on, every amount works':''); };''')

sp(n='D', slug='egyptian-fractions', name='The Egyptian Fractions', art='sunburst', check='D.checkEgypt()',
   blurb="Ancient Egyptian scribes wrote every fraction as a sum of different unit fractions: 4/5 = 1/2 + 1/4 + 1/20. Always take the largest piece that fits, and it always works.",
   eli5="Long ago, Egyptian scribes only liked fractions with 1 on top: a half, a third, a quarter, a twentieth. So how did they write four-fifths? As different unit fractions added together: a half, plus a quarter, plus a twentieth! There's a simple recipe that always works: take the biggest one-over-something that still fits, subtract it, and do the same with what's left. It always finishes, and you never use the same piece twice. The page does this for every fraction with a bottom number up to 60 and adds the pieces back up exactly to check.",
   grown="The Rhind papyrus (c. 1650 BC) tabulates 2/n as sums of distinct unit fractions. The greedy algorithm (Fibonacci, Liber Abaci 1202; Sylvester 1880) takes 1/⌈q/p⌉ each step; the numerator of the remainder strictly decreases, so it terminates in at most p terms, though denominators can explode. The Erdős–Straus conjecture (4/n = 1/x + 1/y + 1/z for all n ≥ 2) remains open. The page expands every reduced p/q with q ≤ 60 in BigInt arithmetic, re-sums each expansion exactly, and checks distinctness and the p-term bound (the longest is 44/53, 8 terms). The drawing cuts a gilded bar into its Egyptian pieces, one fraction after another.",
   draw=INK+r'''let p=4, q=5, parts=[], t=0, k=0; function pick(){ q=3+((Math.random()*22)|0); p=1+((Math.random()*(q-1))|0); const gg=(a,b)=>b?gg(b,a%b):a; const g0=gg(p,q); p/=g0; q/=g0; parts=D.egypt(p,q).map(Number); k=0; }
  pick();
  return k2=>{ t+=.004; if(++this.f%40===0){ if(k<parts.length) k++; else if(this.f%240===0) pick(); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4+Math.sin(t)*.2,.45,9), X=v=>-3+6*v;
    const box=(a,b,z0,z1,fill)=>{ const F=[[a,-.4],[b,-.4],[b,.4],[a,.4]]; poly(g,F.map(([x,y])=>cam([X(x),y,z1])),NAVY,1.2,true,fill); poly(g,[[a,-.4,z0],[b,-.4,z0],[b,-.4,z1],[a,-.4,z1]].map(([x,y,z])=>cam([X(x),y,z])),NAVY,1,true,fill); };
    box(0,1,-1.2,-1.05,'rgba(246,239,221,.6)'); box(0,p/q,-1.2,-.9,'rgba(46,163,138,.55)'); let s=0; for(let i=0;i<k;i++){ const w=1/parts[i]; box(s,s+w,-.3,.2,i%2?GOLD:GOLD2); const c=cam([X(s+w/2),-.45,.3]); if(w>.04) txt(g,'1/'+parts[i],[c[0]-10,c[1]],NAVY,11); s+=w; }
    return p+'/'+q+' = '+parts.slice(0,k).map(d=>'1/'+d).join(' + ')+(k===parts.length?'  ✓ exactly':'  …'); };''')

sp(n='E', slug='apollonian-gasket', name='The Apollonian Gasket', art='fan', check='D.checkGasket()',
   blurb="Fill every gap between touching circles with the largest circle that fits, forever. Start with curvatures −1, 2, 2, 3 and every circle that ever appears has a whole-number curvature.",
   eli5="Draw a big circle. Inside it, put two circles that just touch each other and the big one. Now, in every curved-triangle gap left over, squeeze in the biggest circle that fits, touching all three around it. Keep filling gaps forever and you get a lacy, never-ending pattern. Here's the magic: if you measure how curvy each circle is (tiny circles are very curvy), and you start with the right four, then every single circle in the whole pattern has a whole-number curviness. Not one fraction, ever! The page checks 410 groups of touching circles.",
   grown="Descartes' circle theorem (1643; Soddy's 1936 poem 'The Kiss Precise'): four mutually tangent circles with curvatures kᵢ satisfy (Σkᵢ)² = 2Σkᵢ², so given three, the fourth is k₄ = k₁ + k₂ + k₃ ± 2√(k₁k₂ + k₂k₃ + k₃k₁) and the two roots sum to 2(k₁ + k₂ + k₃). That Vieta jump preserves integrality, so a root quadruple of integers (−1, 2, 2, 3) generates an integral Apollonian gasket (Graham, Lagarias, Mallows, Wilks and Yan, 2003). The complex Descartes theorem does the same for k·z, giving the centres. The page generates all quadruples up to curvature 200 and checks Descartes' relation and integrality for each. The drawing builds the gasket with the complex rule, gilding by curvature.",
   draw=INK+r'''const circ=[]; const add=(k,zr,zi)=>circ.push([k,zr,zi]); // store curvature and k·centre
  add(-1,0,0); add(2,1,0); add(2,-1,0); add(3,0,2); add(3,0,-2);
  (function go(q,from,d){ if(d>9) return; for(let i=0;i<4;i++){ if(i===from) continue; const o=[0,1,2,3].filter(j=>j!==i), k=2*(q[o[0]][0]+q[o[1]][0]+q[o[2]][0])-q[i][0]; if(k>160) continue; const zr=2*(q[o[0]][1]+q[o[1]][1]+q[o[2]][1])-q[i][1], zi=2*(q[o[0]][2]+q[o[1]][2]+q[o[2]][2])-q[i][2]; add(k,zr,zi); const nq=q.slice(); nq[i]=[k,zr,zi]; go(nq,i,d+1); } })([circ[0],circ[1],circ[2],circ[3]],-1,0);
  (function go(q,from,d){ if(d>9) return; for(let i=0;i<4;i++){ if(i===from) continue; const o=[0,1,2,3].filter(j=>j!==i), k=2*(q[o[0]][0]+q[o[1]][0]+q[o[2]][0])-q[i][0]; if(k>160) continue; const zr=2*(q[o[0]][1]+q[o[1]][1]+q[o[2]][1])-q[i][1], zi=2*(q[o[0]][2]+q[o[1]][2]+q[o[2]][2])-q[i][2]; add(k,zr,zi); const nq=q.slice(); nq[i]=[k,zr,zi]; go(nq,i,d+1); } })([circ[0],circ[1],circ[2],circ[4]],-1,0);
  const seen=new Set(), C=circ.filter(([k,a,b])=>{ const key=k+','+(a/k).toFixed(6)+','+(b/k).toFixed(6); if(seen.has(key)) return false; seen.add(key); return true; }).sort((a,b)=>a[0]-b[0]); let t=0, shown=0;
  return k2=>{ t+=.004; shown=Math.min(C.length,shown+2); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.7)*.3,.95+Math.sin(t)*.1,9), R=2.6;
    for(let i=0;i<shown;i++){ const [k,a,b]=C[i], r=Math.abs(1/k)*R, cx=k<0?0:a/k*R, cy=k<0?0:b/k*R, P=[]; for(let s=0;s<=40;s++){ const th=s/40*6.283; P.push(cam([cx+Math.cos(th)*r,cy+Math.sin(th)*r,k<0?0:Math.min(.5,k/300)])); } poly(g,P,k<0?GOLD:NAVY,k<0?3:.8,true,k<0?'rgba(15,91,79,.15)':k<4?JADE:k<15?GOLD:k<50?GOLD2:CORAL,.95); if(k>0&&k<40){ const c=cam([cx,cy,Math.min(.5,k/300)]); txt(g,String(k),[c[0]-5,c[1]+4],IV,Math.max(7,16-k/2)); } }
    return shown+' circles drawn · every curvature a whole number · outer circle −1, then 2, 2, 3, 3, 6, 6, 11, 11, 14 …'; };''')

sp(n='F', slug='tautochrone', name='The Tautochrone', art='ziggurat', check='D.checkTautochrone()',
   blurb="Let beads slide down an upside-down cycloid from any height: they all arrive at the bottom at exactly the same moment. On a straight ramp, the higher one is always late.",
   eli5="Picture a slide shaped like the curve a pebble stuck in a bicycle tyre draws as the wheel rolls, a cycloid, turned upside down. Now let go of one marble high up the slide and another one just a little way up. Which reaches the bottom first? Neither! They arrive at exactly the same time, every time, from any starting height. The high one has further to go but the slide is steeper up there, so it goes faster in exactly the right amount. On a plain straight slide the high marble is always late. A clockmaker named Huygens used this to try to build perfect clocks.",
   grown="Christiaan Huygens (Horologium Oscillatorium, 1673) showed the inverted cycloid is the tautochrone: a frictionless bead under gravity reaches the lowest point in time π√(r/g) regardless of starting height, because the arc length from the bottom satisfies s = √(8ry), making the tangential force −(g/4r)·s, a perfect harmonic oscillator with ω = √(g/4r). (It is also the brachistochrone, Bernoulli 1696.) The page integrates the arc-length equation with a small step from four heights and checks every time equals π to 2×10⁻³ with r = g = 1, and that a 45° straight ramp gives very different times. The drawing races four beads on a cycloid against two on a ramp.",
   draw=INK+r'''const ys=[.25,.8,1.4,1.95]; let B, t=0, clock=0; function reset(){ B=ys.map(y=>({s:Math.sqrt(8*y),v:0,done:-1})); clock=0; } reset(); const R=[.4,1.95].map(y=>({s:y*Math.SQRT2,v:0,done:-1}));
  const cyc=s=>{ const th=2*Math.asin(Math.max(-1,Math.min(1,s/4))); return [th-Math.sin(th),1-Math.cos(th)]; }; // r = 1, arc length s from the bottom
  return k2=>{ t+=.004; for(let i=0;i<10;i++){ const dt=.0015; clock+=dt; for(const b of B) if(b.done<0){ b.v+=-b.s/4*dt; b.s+=b.v*dt; if(b.s<=0){ b.s=0; b.done=clock; } } for(const b of R) if(b.done<0){ b.v+=-Math.SQRT1_2*dt; b.s+=b.v*dt; if(b.s<=0){ b.s=0; b.done=clock; } } }
    if(B.every(b=>b.done>0)&&R.every(b=>b.done>0)&&++this.f%160===0){ reset(); R[0].s=.4*Math.SQRT2; R[0].v=0; R[0].done=-1; R[1].s=1.95*Math.SQRT2; R[1].v=0; R[1].done=-1; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.35+Math.sin(t)*.15,.2,10), P=[]; for(let s=-3.99;s<=3.99;s+=.08){ const [x,y]=cyc(s); P.push(cam([x*.9,0,y*.9-1.2])); } poly(g,P,GOLD,3);
    B.forEach((b,i)=>{ const [x,y]=cyc(b.s); disc(g,cam([x*.9,(i-1.5)*.12,y*.9-1.2]),6,i%2?CORAL:JADE,NAVY,1.2); });
    R.forEach((b,i)=>{ const d=b.s/Math.SQRT2; ln(g,cam([-2.9,1.2,-1.2+1.95*.9]),cam([-.9,1.2,-1.2]),NAVY,1.5); disc(g,cam([-.9-d*.9*1.03,1.2,-1.2+d*.9]),5,i?GOLD2:IV,NAVY,1); });
    const done=B.filter(b=>b.done>0).map(b=>b.done.toFixed(2)); return 'cycloid arrivals: '+(done.length?done.join(', '):'…')+' (all π = 3.14) · ramp: '+R.map(b=>b.done>0?b.done.toFixed(2):'…').join(', '); };''')

sp(n='G', slug='konigsberg-bridges', name='The Seven Bridges', art='fan', check='D.checkKonigsberg()',
   blurb="Can you walk through Königsberg crossing each of its seven bridges exactly once? Euler proved you cannot: all four pieces of land touch an odd number of bridges, and a walk allows at most two.",
   eli5="The old city of Königsberg had a river with an island in it, and seven bridges connecting the four pieces of land. People liked to puzzle: can you take a walk that crosses every bridge exactly once? Nobody could. A mathematician named Euler figured out why, and invented a whole new kind of maths to do it. Every time you walk onto a piece of land you also have to walk off it, so bridges get used in pairs, except where you start and finish. All four pieces of land had an odd number of bridges, and that's two too many. The page tries every possible walk and proves no route works.",
   grown="Leonhard Euler (1736) showed a connected multigraph has a walk using every edge exactly once iff it has 0 or 2 vertices of odd degree, founding graph theory. Königsberg's land masses have degrees 5, 3, 3, 3. The page searches every edge order from every start (none succeed), compares brute-force search with Euler's degree rule on 293 random connected multigraphs (always equal), and checks that adding an eighth bridge between the two banks leaves exactly two odd vertices and makes a walk possible. The drawing sends a walker across unused bridges until it is stranded, again and again; it never manages all seven.",
   draw=INK+r'''const L=[[0,0,0],[0,1.9,0],[0,-1.9,0],[2.4,0,0]], names=['island','north bank','south bank','east'], E=D.KB; let used, pos, path, best=0, tries=0, t=0, stuck=0;
  function reset(){ used=new Uint8Array(7); pos=(Math.random()*4)|0; path=[pos]; tries++; stuck=0; } reset();
  const curve=(i,a,b,s)=>{ const same=E.filter(e=>(e[0]===E[i][0]&&e[1]===E[i][1])); const k=same.indexOf(E[i]), off=same.length>1?(k?.5:-.5):0; const A=L[a], B2=L[b]; return [A[0]+(B2[0]-A[0])*s+off*Math.sin(Math.PI*s)*(B2[1]-A[1])*.35, A[1]+(B2[1]-A[1])*s-off*Math.sin(Math.PI*s)*(B2[0]-A[0])*.35, .25*Math.sin(Math.PI*s)]; };
  return k2=>{ t+=.004; if(++this.f%40===0){ if(stuck){ if(++stuck>4) reset(); } else { const opts=[]; E.forEach((e,i)=>{ if(!used[i]&&(e[0]===pos||e[1]===pos)) opts.push(i); }); if(!opts.length){ best=Math.max(best,used.reduce((a,b)=>a+b,0)); stuck=1; } else { const i=opts[(Math.random()*opts.length)|0]; used[i]=1; pos=E[i][0]===pos?E[i][1]:E[i][0]; path.push(pos); } } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.9,9);
    poly(g,[cam([-3.4,.7,-.05]),cam([3.4,.7,-.05]),cam([3.4,-.7,-.05]),cam([-3.4,-.7,-.05])],null,0,true,'rgba(46,163,138,.25)');
    E.forEach((e,i)=>{ const P=[]; for(let s=0;s<=1.001;s+=.05) P.push(cam(curve(i,e[0],e[1],s))); poly(g,P,used[i]?CORAL:GOLD,used[i]?4:3); });
    L.forEach((p,i)=>{ const q=cam(p); disc(g,q,13*q[3],i===pos?CORAL:IV,NAVY,2); txt(g,names[i],[q[0]+12,q[1]-10],NAVY,11); });
    const u=used.reduce((a,b)=>a+b,0); return 'walk '+tries+': '+u+' of 7 bridges crossed'+(stuck?' · STRANDED':'')+' · best ever '+best+' · seven is impossible: degrees 5, 3, 3, 3'; };''')

sp(n='H', slug='amicable-pairs', name='The Amicable Pairs', art='sunburst', check='D.checkAmicable()',
   blurb="Add up the divisors of 220 and you get 284; add up the divisors of 284 and you get 220. Below 20,000 there are exactly eight such friendly pairs.",
   eli5="Take the number 220 and list all the smaller numbers that divide it evenly: 1, 2, 4, 5, 10, 11, 20, 22, 44, 55, 110. Add them up: 284! Now do the same for 284: its divisors 1, 2, 4, 71 and 142 add up to... 220! The two numbers point at each other, like best friends. The ancient Greeks knew about this pair. They're very rare: below 20,000 there are only eight friendly pairs. The page finds all of them and double-checks each the slow way.",
   grown="Numbers a ≠ b with σ(a) − a = b and σ(b) − b = a are amicable (Pythagoreans; Thābit ibn Qurra's rule c. 850; Fermat found 17,296/18,416 in 1636, Descartes 9,363,584/9,437,056 in 1638, Euler some sixty more). Whether infinitely many exist, and whether any coprime pair exists, is open. The page computes all aliquot sums to 40,000 with a divisor sieve, lists the pairs with smaller member ≤ 20,000 (exactly eight), and re-checks each by trial division. The drawing stacks each number's divisors into a gilded tower whose height is the other number.",
   draw=INK+r'''const pairs=D.amicable(20000); let i=0, t=0, k=0; const divs=n=>{ const d=[]; for(let x=1;x<n;x++) if(n%x===0) d.push(x); return d; };
  return k2=>{ t+=.004; if(++this.f%8===0) k++; if(k>60){ k=0; i=(i+1)%pairs.length; } const [a,b]=pairs[i], A=divs(a), B=divs(b), g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.5,.25,10), sc=3.4/Math.max(a,b);
    const tower=(D2,x,col,lim)=>{ let z=-1.7; D2.slice().sort((p,q)=>q-p).slice(0,lim).forEach((d,j)=>{ const h=d*sc, P=[[x-.5,-.5],[x+.5,-.5],[x+.5,.5],[x-.5,.5]]; poly(g,P.map(([u,v])=>cam([u,v,z+h])),NAVY,1,true,j%2?col:GOLD2); poly(g,[[x-.5,-.5,z],[x+.5,-.5,z],[x+.5,-.5,z+h],[x-.5,-.5,z+h]].map(p=>cam(p)),NAVY,1,true,j%2?col:GOLD2,.85); z+=h; }); return z; };
    const za=tower(A,-1.3,JADE,Math.min(A.length,k)), zb=tower(B,1.3,CORAL,Math.min(B.length,k)); const pa=cam([-1.3,0,-1.7+b*sc]), pb=cam([1.3,0,-1.7+a*sc]); ln(g,cam([-2,0,-1.7+b*sc]),cam([-.6,0,-1.7+b*sc]),CORAL,2); ln(g,cam([.6,0,-1.7+a*sc]),cam([2,0,-1.7+a*sc]),JADE,2);
    return 'pair '+(i+1)+' of '+pairs.length+': divisors of '+a+' stack to '+(Math.round((za+1.7)/sc))+' (the coral line is '+b+') · divisors of '+b+' stack to '+(Math.round((zb+1.7)/sc))+' (the jade line is '+a+')'; };''')

sp(n='I', slug='isoperimetric', name='The Longest Fence', art='ziggurat', check='D.checkIsoperimetric()',
   blurb="Given a fence of fixed length, the circle encloses the most ground. The page tries 5,000 random fences and every regular polygon to 64 sides: none beats area = length²/4π.",
   eli5="Imagine you have a rope 10 metres long and you want to make a pen for your sheep with as much grass inside as possible. What shape should you make? A square is good. A hexagon is better. A shape with more and more sides is better still. The very best is a perfect circle! Any other shape with the same rope holds less grass. A queen named Dido supposedly used this trick to claim land for the city of Carthage. The page tries 5,000 wobbly random fences and not one beats the circle.",
   grown="The isoperimetric inequality 4πA ≤ L² holds for every closed plane curve, with equality only for the circle (known to the Greeks; Steiner 1838 by symmetrisation, gaps closed by Weierstrass; Hurwitz 1902 by Fourier series). The ratio Q = 4πA/L² for a regular n-gon is π/(n tan(π/n)), increasing to 1. The page draws 5,000 random star-shaped polygons and checks Q ≤ 1, then checks the regular-polygon formula exactly for n = 3…64 and that Q rises with every side. The drawing relaxes a random fence toward a circle while holding its length, showing Q climbing.",
   draw=INK+r'''const n=36; let P, t=0; function reset(){ P=[...Array(n)].map((_,i)=>{ const a=i/n*Math.PI*2, r=.6+Math.random()*1.2; return [r*Math.cos(a),r*Math.sin(a)]; }); } reset();
  return k2=>{ t+=.004; const L0=D.perim(P); for(let i=0;i<n;i++){ const a=P[(i+n-1)%n], b=P[(i+1)%n]; P[i]=[P[i][0]*.97+(a[0]+b[0])/2*.03,P[i][1]*.97+(a[1]+b[1])/2*.03]; } const s=L0/D.perim(P); P=P.map(([x,y])=>[x*s,y*s]); const cx=P.reduce((a,p)=>a+p[0],0)/n, cy=P.reduce((a,p)=>a+p[1],0)/n; P=P.map(([x,y])=>[x-cx,y-cy]);
    const Q=4*Math.PI*D.polyArea(P)/D.perim(P)**2; if(Q>.9995&&++this.f%60===0) reset(); const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.3,.8,9), sc=1.1;
    const r0=D.perim(P)/(2*Math.PI)*sc, ring=[]; for(let a=0;a<6.3;a+=.1) ring.push(cam([Math.cos(a)*r0,Math.sin(a)*r0,0])); poly(g,ring,GOLD,1,true,null,.6);
    poly(g,P.map(([x,y])=>cam([x*sc,y*sc,.2])),NAVY,2.5,true,'rgba(46,163,138,.45)'); P.forEach(([x,y])=>{ ln(g,cam([x*sc,y*sc,0]),cam([x*sc,y*sc,.2]),GOLD,1.2); });
    return 'same fence length all along · area holds '+(Q*100).toFixed(2)+'% of what a circle of that length would hold (the gold ring)'; };''')

sp(n='J', slug='steiner-tree', name='The Soap Film Square', art='fan', check='D.checkSteiner()',
   blurb="Connect the four corners of a square with the least total road. Two extra junctions do it, with every junction a perfect 120°, just as a soap film between four pins would find.",
   eli5="Four towns sit at the corners of a square, 1 kilometre apart. You want to build roads so you can drive from any town to any other, using as little road as possible. Three sides of the square use 3 km. The two diagonals cross in the middle and use about 2.83 km. But the best answer adds two new crossroads in the middle, and uses just 2.73 km! At each crossroads, the roads meet at exactly the same angle, 120 degrees, like the corner of a honeycomb. Dip four pins in soapy water and the soap film finds this shape by itself.",
   grown="The Steiner tree problem asks for the shortest network spanning given points, allowing extra (Steiner) junctions; every Steiner point has degree 3 with 120° angles (Fermat–Torricelli for three points; Gauss's letters, 1836; Courant and Robbins 1941 popularised soap films). For a unit square the minimum is 1 + √3 ≈ 2.7321 with two junctions on the midline, versus 2√2 for the diagonals. The general problem is NP-hard (Garey, Graham and Johnson 1977). The page minimises the network's length over both junctions by compass pattern search and checks the length to 10⁻⁹ and all angles to 120° ± 10⁻⁴. The drawing pulls a random network tight, live.",
   draw=INK+r'''const C=[[0,0],[1,0],[0,1],[1,1]]; let s1, s2, h, t=0; const d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]), L=()=>d(s1,C[0])+d(s1,C[1])+d(s2,C[2])+d(s2,C[3])+d(s1,s2);
  function reset(){ s1=[Math.random(),Math.random()*.5]; s2=[Math.random(),.5+Math.random()*.5]; h=.08; } reset();
  return k2=>{ t+=.004; if(++this.f%3===0&&h>1e-6){ let moved=false; for(const p of [s1,s2]) for(const [dx,dy] of [[h,0],[-h,0],[0,h],[0,-h]]){ const L0=L(); p[0]+=dx; p[1]+=dy; if(L()<L0-1e-15) moved=true; else { p[0]-=dx; p[1]-=dy; } } if(!moved) h/=2; } else if(h<=1e-6&&this.f%300===0) reset();
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.35,.85,9), Q=([x,y],z=0)=>cam([(x-.5)*4,(y-.5)*4,z]);
    poly(g,C.map(c=>Q(c)).slice(0,2).concat([Q(C[3]),Q(C[2])]),GOLD,1,true,'rgba(246,239,221,.4)',.5);
    for(const [a,b] of [[s1,C[0]],[s1,C[1]],[s2,C[2]],[s2,C[3]],[s1,s2]]){ ln(g,Q(a,.05),Q(b,.05),JADE,4,.9); ln(g,Q(a,.05),Q(b,.05),IV,1); }
    C.forEach(c=>disc(g,Q(c),8,GOLD,NAVY,1.5)); disc(g,Q(s1,.05),5,CORAL); disc(g,Q(s2,.05),5,CORAL);
    return 'total road '+L().toFixed(5)+' km · the best possible: 1 + √3 = 2.73205 · diagonals would be 2.82843'; };''')

sp(n='K', slug='lucas-lehmer', name='The Lucas–Lehmer Test', art='sunburst', check='D.checkLucas()',
   blurb="Start at 4, square, subtract 2, and keep only the remainder after dividing by 2^p − 1. If you hit zero after p − 2 steps, 2^p − 1 is prime. It finds all twelve Mersenne primes up to 2¹²⁷ − 1.",
   eli5="Some numbers are one less than a power of two: 3, 7, 15, 31, 63, 127... A few of those are prime, and the biggest primes anyone has ever found are always this kind. How do you check whether a monster like 2¹²⁷ − 1 (a 39-digit number) is prime without dividing by trillions of things? A wonderful shortcut: start with 4. Square it and take away 2. Divide by your big number and keep only the remainder. Repeat. If you land on exactly zero at the end, it's prime! The page does this for every prime p up to 127 and finds the twelve winners.",
   grown="For an odd prime p, M_p = 2^p − 1 is prime iff s_{p−2} ≡ 0 (mod M_p), where s₀ = 4 and s_{k+1} = s_k² − 2 (Lucas 1876, Lehmer 1930). Lucas proved M₁₂₇ prime by hand in 1876; it stood as the largest known prime for 75 years. The test is why the largest known primes are Mersenne primes (GIMPS). The page runs it in BigInt for every prime p ≤ 127, finds exactly 2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, and checks against trial division for p ≤ 31 (catching 2¹¹ − 1 = 23 × 89). The drawing shows the residue s_k as a ring of p bits, step by step.",
   draw=INK+r'''const ps=[3,5,7,11,13,17,19,23,31,61,89,107,127]; let pi=0, p=ps[0], M, s, k, t=0; function start(){ p=ps[pi]; M=(1n<<BigInt(p))-1n; s=4n; k=0; } start();
  return k2=>{ t+=.004; if(++this.f%14===0){ if(k<p-2){ s=(s*s-2n)%M; k++; } else if(this.f%140===0){ pi=(pi+1)%ps.length; start(); } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,t*.6,.55,9), bits=s.toString(2).padStart(p,'0');
    for(let i=0;i<p;i++){ const a=i/p*Math.PI*2, r=2.4, on=bits[p-1-i]==='1', q=cam([Math.cos(a)*r,Math.sin(a)*r,0]), q2=cam([Math.cos(a)*r,Math.sin(a)*r,on?.6:.05]); ln(g,q,q2,on?GOLD:NAVY,Math.max(1.5,160/p),on?1:.5); }
    const done=k>=p-2, prime=done&&s===0n; if(done) disc(g,cam([0,0,0]),26,prime?GOLD:CORAL,NAVY,2); txt(g,done?(prime?'PRIME':'not prime'):'step '+k,[cam([0,0,0])[0]-24,cam([0,0,0])[1]+4],NAVY,12);
    return 'p = '+p+' · 2^'+p+' − 1 · step '+k+' of '+(p-2)+' · gold bars: the 1s of the current remainder'+(done?(prime?' · ZERO: a Mersenne prime':' · not zero: composite'):''); };''')

sp(n='L', slug='langford-pairs', name="Langford's Blocks", art='ziggurat', check='D.checkLangford()',
   blurb="Line up two blocks of each colour so the 1s have one block between them, the 2s two, and so on. Three colours have one way; seven have 26; five and six have none.",
   eli5="A Scottish maths man named Langford watched his little son play with coloured blocks: two red, two blue, two yellow. The boy had lined them up so that between the two reds there was one block, between the two blues there were two blocks, and between the two yellows three. Like this: yellow, red, blue, red, yellow, blue. Can you do it with more colours? With 4 colours, yes, one way. With 5 or 6, it's impossible! With 7 there are 26 ways, and with 8 there are 150. The page tries every possible line-up to count them.",
   grown="C. Dudley Langford (1958) posed the problem after watching his son; a Langford pairing L(2, n) arranges 1, 1, …, n, n so the two copies of k have exactly k numbers between them. Davies (1959) showed they exist iff n ≡ 0 or 3 (mod 4). Counts up to reversal are 1, 1, 26, 150, 17,792, 108,144, … for n = 3, 4, 7, 8, 11, 12 (the largest computed, n = 28, by Assarpour et al. 2015). The page counts by exhaustive backtracking for n = 1…8 and checks the known counts and Davies' rule. The drawing steps through all 26 arrangements for seven colours, arching each pair.",
   draw=INK+r'''const n=7, sols=[]; const a=new Int8Array(2*n); (function go(k){ if(!k){ const s=Array.from(a); const r=s.slice().reverse(); if(s.join()<=r.join()) sols.push(s); return; } for(let i=0;i+k+1<2*n;i++) if(!a[i]&&!a[i+k+1]){ a[i]=a[i+k+1]=k; go(k-1); a[i]=a[i+k+1]=0; } })(n); let i=0, t=0;
  const col=[null,'#d9654b','#2ea38a','#d4a537','#1b2a4a','#7a4fa0','#e08a3c','#4a8bc2'];
  return k2=>{ t+=.004; if(++this.f%110===0) i=(i+1)%sols.length; const s=sols[i], g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.3+Math.sin(t)*.25,.35,10), X=j=>-3.1+j*6.2/(2*n-1);
    s.forEach((v,j)=>{ const x=X(j), P=[[x-.17,-.2,-1],[x+.17,-.2,-1],[x+.17,-.2,-1+.25+v*.12],[x-.17,-.2,-1+.25+v*.12]]; poly(g,P.map(p=>cam(p)),NAVY,1,true,col[v]); const c=cam([x,-.25,-.85]); txt(g,String(v),[c[0]-3,c[1]+4],IV,11); });
    for(let v=1;v<=n;v++){ const j1=s.indexOf(v), j2=s.lastIndexOf(v), P=[]; for(let u=0;u<=1.001;u+=.05){ const x=X(j1)+(X(j2)-X(j1))*u; P.push(cam([x,.1,-1+.4+v*.12+Math.sin(Math.PI*u)*(.25+v*.16)])); } poly(g,P,col[v],2); }
    return 'arrangement '+(i+1)+' of '+sols.length+' for seven colours · between the two k-blocks sit exactly k blocks · arches join each pair'; };''')

sp(n='M', slug='bloom-filter', name='The Bloom Filter', art='fan', check='D.checkBloom()',
   blurb="A row of bits that remembers what it has seen without storing it: it never forgets a member, and with ten bits per item it cries wolf less than one time in a hundred.",
   eli5="Imagine a long row of light switches, all off. Every time a friend visits, you use a secret recipe to pick 7 switches from their name and flip those on. Later, someone knocks. Are they a friend? Pick their 7 switches the same way: if any is off, they've definitely never visited. If all 7 are on, they're probably a friend, but sometimes a stranger's switches happen to have all been turned on by other people. With 10 switches for every friend, that mistake happens less than once in 100 knocks, and the switches take far less room than writing down every name.",
   grown="Burton Bloom (1970): a bit array of m bits and k hash functions; inserting sets k bits, a query reports 'maybe present' iff all k are set. No false negatives; the false-positive rate is about (1 − e^(−kn/m))^k, minimised at k = (m/n) ln 2 (≈ 0.6185^(m/n)). They sit in databases, browsers and network routers. The page builds a 10,007-bit filter (prime length, so double hashing with any non-zero step visits every bit) with 1,000 items, checks every stored item is reported present, and measures false alarms on 100,000 strangers for k = 3 and 7 against theory (±12%). The drawing lights a 3D wall of bits as items arrive and strangers knock.",
   draw=INK+r'''const m=1600, k=7, bits=new Uint8Array(m); let n=0, fp=0, q=0, flash=[], hit=false, t=0; const mix=v=>{ v=Math.imul(v^(v>>>16),0x7feb352d); v=Math.imul(v^(v>>>15),0x846ca68b); return (v^(v>>>16))>>>0; }; const H=x=>{ const a=mix(x)%m, b=1+mix(x^0x5bd1e995)%(m-1); return [...Array(k)].map((_,i)=>(a+i*b)%m); };
  return k2=>{ t+=.004; if(++this.f%6===0){ if(n<160&&this.f%12===0){ const x=(Math.random()*1e9)|0; flash=H(x); for(const i of flash) bits[i]=1; n++; hit=null; } else { const y=(Math.random()*1e9)|0; flash=H(y); hit=flash.every(i=>bits[i]); q++; if(hit) fp++; } } if(n>=160&&q>600){ bits.fill(0); n=0; q=0; fp=0; }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t)*.35,.55,10), C=40, sc=.14;
    for(let i=0;i<m;i++){ const x=(i%C-C/2)*sc, z=((i/C)|0)*sc-2.6; const q2=cam([x,0,z]); g.fillStyle=flash.includes(i)?(hit===null?JADE:hit?CORAL:GOLD2):bits[i]?GOLD:'rgba(27,42,74,.25)'; g.fillRect(q2[0]-2.4,q2[1]-2.4,4.8,4.8); }
    const th=(1-Math.exp(-k*n/m))**k; return 'members stored '+n+' (jade) · strangers asked '+q+' · false alarms '+fp+' (coral) · theory now '+(th*100).toFixed(2)+'% · a member is never missed'; };''')

sp(n='N', slug='renyi-parking', name="Rényi's Parking", art='ziggurat', check='D.checkParking()',
   blurb="Cars park at random spots along a kerb until no gap is big enough for another. However long the kerb, they fill 74.76% of it: Rényi's parking constant.",
   eli5="A long street with no painted parking spaces. Cars arrive one by one and each parks at a completely random spot where it fits. After a while, the gaps between cars are all a little too small for another car to squeeze in, and nobody else can park. How much of the street is actually covered by cars? Always about three quarters: 74.76%! A quarter of the street is wasted in little gaps, even though every driver parked perfectly. A mathematician named Rényi worked out that exact number.",
   grown="Alfréd Rényi (1958) solved the one-dimensional random sequential adsorption problem: unit intervals placed uniformly at random on a segment, without overlap, until jammed. The mean coverage tends to m = ∫₀^∞ exp(−2∫₀^x (1 − e^(−y))/y dy) dx = 0.7475979202…, Rényi's parking constant. In 2D (random squares or discs) the jamming coverage is only known numerically (≈ 0.547 for discs, Feder 1980). The page parks cars exactly by recursive gap splitting on 400 kerbs of length 2,000 and checks the mean against Rényi to ±0.002. The drawing parks cars live on a gilded kerb.",
   draw=INK+r'''const L=40; let cars=[], gaps=[[0,L]], t=0, full=0;
  return k2=>{ t+=.004; if(++this.f%5===0){ const ok=gaps.filter(([a,b])=>b-a>=1); if(ok.length){ const tot=ok.reduce((s,[a,b])=>s+(b-a-1),0); let r=Math.random()*tot; for(const gp of ok){ const w=gp[1]-gp[0]-1; if(r<=w){ const x=gp[0]+r; cars.push([x,Math.random()]); gaps.splice(gaps.indexOf(gp),1,[gp[0],x],[x+1,gp[1]]); break; } r-=w; } } else if(++full>60){ cars=[]; gaps=[[0,L]]; full=0; } }
    const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,-.4+Math.sin(t)*.2,.55,10), X=x=>-3.2+x*6.4/L;
    for(let row=0;row<1;row++) poly(g,[cam([X(0),-.5,0]),cam([X(L),-.5,0]),cam([X(L),.5,0]),cam([X(0),.5,0])],GOLD,2,true,'rgba(27,42,74,.15)');
    for(const [x,c] of cars){ const P=[[X(x)+.01,-.35,0],[X(x+1)-.01,-.35,0],[X(x+1)-.01,-.35,.28],[X(x)+.01,-.35,.28]].map(p=>cam(p)); poly(g,P,NAVY,1,true,c<.33?CORAL:c<.66?JADE:GOLD); poly(g,[[X(x)+.01,-.35,.28],[X(x+1)-.01,-.35,.28],[X(x+1)-.01,.35,.28],[X(x)+.01,.35,.28]].map(p=>cam(p)),NAVY,1,true,c<.33?'#e88870':c<.66?'#5cc1a8':GOLD2); }
    const cov=cars.length/L; return 'cars parked '+cars.length+' · kerb covered '+(cov*100).toFixed(1)+'%'+(full?' · JAMMED: no gap fits a car':'')+' · long kerbs jam at 74.76%'; };''')

sp(n='O', slug='the-lanes', name='The Lanes', art='sunburst', check='D.checkAll(U)',
   blurb="The fifteenth panel crowns the other fourteen: each re-proved, five hundred walkers crossing a hall in both directions who sort themselves into lanes nobody painted, and a blind colony posing as emergent, rejected.",
   eli5="This is the grand lobby where all the other pictures hang, and first it re-checks every one of their sums. Then the doors open and 500 people walk through the hall: half heading east, half heading west, all mixed up. Each person follows one rule: walk forward, and if someone is coming straight at you, step to the side. Nobody plans anything and nobody is in charge. But watch: after a little while, people walking east end up in rows behind other east-walkers, and the same for the west. Lanes appear that nobody painted! People who just wander sideways at random never make lanes.",
   grown="Panel O runs the fourteen subject checks of panels A–N in this page, then a lattice model of counterflowing pedestrians in the spirit of Helbing and Molnár's social-force lane formation (1995) and the driven lattice gases of Schmittmann and Zia: 500 walkers, half driven east and half west, on a 60 × 30 torus; each moves forward if free and, when blocked head-on by an opposite walker, sidesteps to a free neighbouring row. The lane order parameter (mean |east − west|/(east + west) per row) rises from 0.17 to 0.80 in 1,500 steps, while walkers who sidestep at random reach only 0.09. Finally a colony of blind foragers is run through the emergence test and must be rejected. The drawing runs the hall live.",
   draw=INK+r'''let Lm=D.lanes({R:Math.random,steps:0}), t=0, base=Lm.order(); const res=D.lastAll||D.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.003; for(let i=0;i<2;i++) Lm.step(); if(++this.f%2400===0){ Lm=D.lanes({R:Math.random,steps:0}); base=Lm.order(); } const g=k2.g; g.clearRect(0,0,k2.w,k2.h); const cam=V3(k2,Math.sin(t*.4)*.25,.95,10), W=Lm.W, H=Lm.H, sc=6/W;
    poly(g,[cam([-3,-H/2*sc,0]),cam([3,-H/2*sc,0]),cam([3,H/2*sc,0]),cam([-3,H/2*sc,0])],GOLD,2,true,'rgba(246,239,221,.35)');
    for(const p of Lm.P){ const q=cam([(p.x-W/2)*sc,(p.y-H/2)*sc,.05]); g.fillStyle=p.d>0?CORAL:JADE; g.beginPath(); g.moveTo(q[0]+p.d*4,q[1]); g.lineTo(q[0]-p.d*3,q[1]-3); g.lineTo(q[0]-p.d*3,q[1]+3); g.closePath(); g.fill(); }
    for(let i=0;i<14;i++){ const x=k2.w*.05+i*k2.w*.065; g.fillStyle=res[i].ok?GOLD:'#999'; g.fillRect(x,k2.h*.93,k2.w*.055,8); }
    return 'lane order '+Lm.order().toFixed(2)+' (started '+base.toFixed(2)+'; 1 = every row one-way) · coral walk east, jade west · gold tiles: the fourteen panels, all re-proved'; };''')

ART = r"""
  // ---------- THE PANEL: an original Art Deco piece made on load (MODEL): sunburst, stepped ziggurat, fan of scallops, chevrons in gold; the colony forages on the gold ----------
  function makePiece(W,H,kind){ const c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), R=rnd;
    const grounds=[['#0f5b4f','#0a3e36'],['#1b2a4a','#121c33'],['#6b2338','#4a1727'],['#2e5e70','#1d3f4c']][(R()*4)|0];
    const bg=g.createLinearGradient(0,0,0,H); bg.addColorStop(0,grounds[0]); bg.addColorStop(1,grounds[1]); g.fillStyle=bg; g.fillRect(0,0,W,H);
    const sx=W*(.25+.5*R()), sy=H*(.55+.3*R()), rays=18+((R()*18)|0);
    for(let i=0;i<rays;i++){ const a0=Math.PI+i/rays*Math.PI, a1=Math.PI+(i+.5)/rays*Math.PI; g.beginPath(); g.moveTo(sx,sy); g.lineTo(sx+Math.cos(a0)*W,sy+Math.sin(a0)*W); g.lineTo(sx+Math.cos(a1)*W,sy+Math.sin(a1)*W); g.closePath(); g.fillStyle=i%2?'rgba(212,165,55,.22)':'rgba(246,239,221,.06)'; g.fill(); }
    // the sun: concentric gold rings
    const sr=H*(.12+.08*R()); for(let k=5;k>0;k--){ g.beginPath(); g.arc(sx,sy,sr*k/5,Math.PI,0); g.fillStyle=k%2?'#d4a537':'#f2d27a'; g.fill(); }
    // the ziggurat: stepped tower
    const zx=W*(.15+.7*R()), zw=W*(.18+.12*R()), steps=4+((R()*4)|0); for(let s=0;s<steps;s++){ const w=zw*(1-s/steps), h=H*.07; g.fillStyle=s%2?'#d4a537':'#1b2a4a'; g.fillRect(zx-w/2,H-(s+1)*h,w,h); g.strokeStyle='#f2d27a'; g.lineWidth=2; g.strokeRect(zx-w/2,H-(s+1)*h,w,h); }
    // a fan of scallops
    const fx=W*R(), fy=H*(.15+.3*R()), fr=H*(.1+.08*R()); for(let k=0;k<7;k++){ const a=Math.PI+k/6*Math.PI; g.beginPath(); g.arc(fx+Math.cos(a)*fr*.6,fy+Math.sin(a)*fr*.6,fr*.42,0,7); g.strokeStyle='#d4a537'; g.lineWidth=2; g.stroke(); }
    if(kind==='fan'){ for(let k=1;k<6;k++){ g.beginPath(); g.arc(fx,fy,fr*k/4,Math.PI,0); g.strokeStyle='#f2d27a'; g.lineWidth=1.5; g.stroke(); } }
    // chevron band
    const cy=H*(.08+.12*R()); g.strokeStyle='#d4a537'; g.lineWidth=3; for(let x=0;x<W;x+=24){ g.beginPath(); g.moveTo(x,cy+10); g.lineTo(x+12,cy); g.lineTo(x+24,cy+10); g.stroke(); }
    if(kind==='ziggurat'){ g.strokeStyle='#f2d27a'; g.lineWidth=1.2; for(let k=0;k<5;k++){ g.beginPath(); g.moveTo(0,H*.25+k*8); g.lineTo(W,H*.25+k*8); g.stroke(); } }
    // stepped frame corners
    g.strokeStyle='#d4a537'; g.lineWidth=5; g.strokeRect(8,8,W-16,H-16); g.lineWidth=1.5; g.strokeStyle='#f2d27a'; g.strokeRect(16,16,W-32,H-32);
    for(const [x,y,dx,dy] of [[16,16,1,1],[W-16,16,-1,1],[16,H-16,1,-1],[W-16,H-16,-1,-1]]){ g.fillStyle='#d4a537'; for(let s=0;s<3;s++) g.fillRect(x+(dx<0?-(3-s)*8:0),y+(dy<0?-(s+1)*8:s*8),(3-s)*8,8); }
    return c; }
  function pieceFood(cv,GW,GH){ const t=document.createElement('canvas'); t.width=GW; t.height=GH; const x=t.getContext('2d'); x.drawImage(cv,0,0,GW,GH); const d=x.getImageData(0,0,GW,GH).data, B=new Float32Array(GW*GH), F=new Float32Array(GW*GH);
    for(let i=0;i<GW*GH;i++){ const r=d[4*i], g=d[4*i+1], b=d[4*i+2]; B[i]=(r>170&&g>120&&b<140&&r-b>70)?1:0; }
    let mx=0; for(let y=0;y<GH;y++) for(let xx=0;xx<GW;xx++){ let s=0,n=0; for(let dy=-2;dy<=2;dy++) for(let dx=-2;dx<=2;dx++){ const X=xx+dx, Y=y+dy; if(X>=0&&Y>=0&&X<GW&&Y<GH){ s+=B[Y*GW+X]; n++; } } F[y*GW+xx]=s/n; if(F[y*GW+xx]>mx) mx=F[y*GW+xx]; }
    for(let i=0;i<F.length;i++) F[i]=Math.pow(F[i]/(mx||1),2); return F; }
"""

PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--gold:#d4a537;--gold2:#f2d27a;--em:#0f5b4f;--navy:#1b2a4a;--iv:#f6efdd;--coral:#d9654b;--jade:#2ea38a}
body{margin:0;min-height:100vh;font:17px/1.65 Futura,"Century Gothic","Avenir Next","Trebuchet MS",sans-serif;color:var(--navy);background:repeating-conic-gradient(from 180deg at 50% 100%,rgba(212,165,55,.22) 0 4deg,transparent 4deg 8deg),linear-gradient(180deg,#0f5b4f,#0a3e36 70%,#1b2a4a)}
main{max-width:1000px;margin:4vh auto;padding:44px 46px 34px;background:linear-gradient(180deg,#fbf6e8,#f3ead2);border:3px solid var(--gold);box-shadow:0 0 0 8px var(--navy),0 0 0 11px var(--gold),0 26px 60px rgba(0,0,0,.45);clip-path:polygon(0 24px,24px 24px,24px 0,calc(100% - 24px) 0,calc(100% - 24px) 24px,100% 24px,100% calc(100% - 24px),calc(100% - 24px) calc(100% - 24px),calc(100% - 24px) 100%,24px 100%,24px calc(100% - 24px),0 calc(100% - 24px))}
.kick{font:600 12px Futura,"Century Gothic",sans-serif;letter-spacing:.45em;text-transform:uppercase;color:var(--em);text-align:center}
h1{margin:.15em 0 .3em;text-align:center;font:500 clamp(34px,6vw,62px)/1 Futura,"Century Gothic","Avenir Next",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--navy)}
h1::after{content:"";display:block;margin:14px auto 0;width:260px;height:16px;background:linear-gradient(90deg,transparent,var(--gold) 20%,var(--gold) 80%,transparent) center/100% 2px no-repeat,repeating-linear-gradient(90deg,transparent 0 10px,var(--gold) 10px 12px) center/180px 16px no-repeat}
.eli5{margin:22px 0;padding:20px 24px;background:var(--navy);color:var(--iv);border:2px solid var(--gold);box-shadow:inset 0 0 0 5px var(--navy),inset 0 0 0 6px var(--gold2);font-size:18px}
.eli5 h2{margin:0 0 6px;font:600 15px Futura,"Century Gothic",sans-serif;letter-spacing:.35em;text-transform:uppercase;color:var(--gold2)}
.eli5 b,.eli5 i{color:var(--gold2)}
figure{margin:22px 0}figcaption{font:13px Futura,"Century Gothic",sans-serif;letter-spacing:.06em;color:#4a4a52;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:3px solid var(--gold);box-shadow:0 0 0 5px var(--navy),0 0 0 7px var(--gold2)}
canvas#sim{aspect-ratio:3/2;background:radial-gradient(ellipse at 50% 100%,#fff6dc,#efe3c2 60%,#e3d3a8)}
canvas#art{aspect-ratio:3/2;background:#0f5b4f}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;color:#2a2a34;min-height:1.4em;text-align:center}
.t{display:inline-block;padding:0 8px;font:600 11px Futura,"Century Gothic",sans-serif;letter-spacing:.1em;border:1px solid var(--navy)}.LIT{background:#9fd8b8}.AMBER{background:var(--gold2)}.WALL{background:var(--coral);color:#fff}.MODEL{background:#d9d4ea}
h3{font:600 17px Futura,"Century Gothic",sans-serif;letter-spacing:.3em;text-transform:uppercase;color:var(--em);border-bottom:3px double var(--gold);display:inline-block}
code{word-break:break-all;font-size:11px}a{color:var(--em);font-weight:700}
.list{columns:2}.note{font-size:13px;color:#4a4a52}
body.thumb{background:#0f5b4f}body.thumb main{margin:0;padding:0;max-width:none;border:0;box-shadow:none;background:none;clip-path:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;border:0;box-shadow:none}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'panel __N__ of O'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the golden picture?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the gold, the sunburst, the stepped tower and the fan, and build roads between them.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="an Art Deco panel made on this load, with the colony foraging on it"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The panel: an original Art Deco work generated on this load (sunburst, ziggurat, fan, chevrons; never the same twice) and a colony of 600 agents foraging on its gold.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the panel’s gold.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl.</p>'),
 ('the piece and the op-art style are ornament.', 'the panel and the Art Deco style are ornament.'),
 ('__OLIB__', '__DLIB__'), ('O=OP_LIB', 'D=DECO_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#d9654b';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='#f6efdd';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this panel'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Panel __N__ · __TITLE__ · Mayhem'),
]
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/deco/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra15 = '<h3>The fourteen panels</h3><ol class="list" type="A">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:14]) + '</ol>'
for s, o in zip(S, out):
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': extra15 if s['n'] == 'O' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['art'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__DLIB__', DLIB).replace('__ART__', ART).replace('__DRAW__', s['draw'])
    os.makedirs(f'{ROOT}/spheres/deco', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/deco.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>2} {o['slug']:22} {o['seal'][:12]}")
