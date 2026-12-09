exec(open('/home/claude/mayhem/g2_pages.py',encoding='utf-8').read())
S = []
_o=INK
INK = INK.replace("g2:['#08081a','#3a3a8a']};","g2:['#08081a','#3a3a8a'],hy:['#100606','#7a2a2a']};")
INK = INK.replace("} else if(mode==='g2'){", "} else if(mode==='hy'){ g.globalAlpha=.16; for(let i=0;i<5;i++){ const x=k2.w*(.1+i*.2); g.fillStyle=['#ff4a4a','#4ad0ff','#6a6aff','#9a5aff','#ff4a4a'][i]; g.fillRect(x,0,2,k2.h); } } else if(mode==='g2'){",1)
assert INK!=_o and "mode==='hy'" in INK
ART = ART.replace("const P={g2:","const P={hy:['#3a1414','#100606','#060202'],g2:")
ART = ART.replace("||kind==='g2'){","||kind==='g2'||kind==='hy'){")
assert "hy:['#3a1414'" in ART and "kind==='hy'" in ART
def DH(body, flat=True):
    b0,b1=body
    kw={'yaw':'0','pitch':'.15'} if flat else {}
    return DN('hy',[b0, DK+RX+FX+SX+CX+HX+QX+CQ+SCX+QHX+SIX+GX+b1], **kw)
B_='(blurb from the check)'
LEV=r"""const LEVELS=(g,cam,ys,cols,labs,x0,x1)=>{ ys.forEach((y,i)=>{ line(g,[cam([x0,0,y]),cam([x1,0,y])],cols[i],2.5); if(labs[i]) mono(g,labs[i],cam([x1+.05,0,y-.03]),cols[i],12); }); };"""

sp(n='01', slot=1, when=1885, who='in 1 · Balmer', mode='hy', slug='balmer-h-alpha', name='Four Coloured Lines', check='R.checkBalmer()', zoom=1.35, blurb=B_,
   eli5="Heat hydrogen gas until it glows, and shine its light through a prism. Instead of a rainbow, you see just a few sharp coloured lines: red, blue-green, blue and violet. In 1885 a Swiss schoolteacher named Johann Balmer found a simple rule that gives exactly where each line sits, using whole numbers 3, 4, 5 and 6. Nobody knew why the rule worked, but it was a clue that atoms have a hidden ladder inside. The page shows the four lines, with the red one glowing.",
   grown="Balmer (1885): 1/λ = R(1/2² − 1/n²). With the reduced-mass Rydberg constant, n = 3 gives 656.470 nm in vacuum (656.28 nm in air), the red H-alpha line; n = 4 gives 486.274 nm. Taking n = 4 for H-alpha is caught. The drawing lays the four visible Balmer lines on a spectrum.",
   draw=DH(["",r"""
    for(let i=0;i<120;i++){ const nm=380+i*3, x=-2.1+i*.035; slab(g,cam,x,x+.035,-.05,.05,-.9,-.75,'hsla('+(270-(nm-380)/320*270)+',60%,18%,1)',1); }
    [[656.47,'#ff4a4a','Hα'],[486.27,'#4ad0ff','Hβ'],[434.17,'#6a6aff','Hγ'],[410.29,'#9a5aff','Hδ']].forEach(([nm,col,l],i)=>{ const x=-2.1+(nm-380)/3*.035, gl=nm>600?(.6+.4*Math.sin(t*2)):1; g.shadowColor=col; g.shadowBlur=nm>600?25*gl:8; line(g,[cam([x,0,-.9]),cam([x,0,.5])],col,3); g.shadowBlur=0; mono(g,l+' '+nm.toFixed(2),cam([x-.2,0,.6+(i%2)*.18]),col,12); });
    TOPL(g,'1/λ = R(1/4 − 1/n²) · n = 3: 656.470 nm',cam([-2.3,0,1.35]),A,14);
    """+TL('Balmer 1885: 1/λ = R(1/2² − 1/n²)','hydrogen’s four visible lines on a dark spectrum; H-alpha (red) glows')+r"""
    return 'a dark spectrum strip with four bright vertical lines, red at right glowing, then cyan, blue and violet'; """]))

sp(n='02', slot=2, when=1913, who='in 2 · Bohr', mode='hy', slug='bohr-hydrogen-ladder', name='The Ladder Inside the Atom', check='R.checkBohr()', zoom=1.35, blurb=B_,
   eli5="In 1913 Niels Bohr explained Balmer's rule. The electron in hydrogen can only sit on certain rungs of an energy ladder, never in between. When it jumps down from a higher rung to a lower one, it throws out a flash of light whose colour matches the size of the jump. The bottom rung is the deepest, and pulling the electron off the ladder completely takes 13.6 electron-volts of energy. The page shows the electron jumping down the ladder and flashing.",
   grown="Bohr (1913): Eₙ = −hcR/n²; with the reduced mass, the ionisation energy is 13.59829 eV against 13.5984 eV measured. Z = 2 gives 54.393 eV, a helium ion, and is caught. The drawing drops an electron down the ladder, flashing Balmer light.",
   draw=DH(["",LEV+r"""
    const ys=[1,2,3,4,5].map(n=>-1+(1-1/(n*n))*1.9); LEVELS(g,cam,ys,['#ffffff','#ffd0d0','#ffd0d0','#ffd0d0','#ffd0d0'],['n = 1 (−13.598 eV)','n = 2','n = 3','n = 4','n = 5'],-1.4,.8);
    const ph=(t*.4)%1, from=ys[2], to=ys[1]; const y=from+(to-from)*Math.min(1,ph*2); BALL(g,cam([-.3,0,y]),6,'#ffffff'); if(ph>.5){ g.shadowColor='#ff4a4a'; g.shadowBlur=20; const P=[]; for(let x=-.2;x<=1.8*(ph-.5)*2-.2;x+=.02) P.push(cam([x,0,to+.08*Math.sin(x*25)])); line(g,P,'#ff4a4a',2.5); g.shadowBlur=0; }
    TOPL(g,'Eₙ = −hcR/n² · ionisation 13.59829 eV',cam([-2.3,0,1.35]),A,14);
    """+TL('Bohr 1913: Eₙ = −hcR/n²','hydrogen’s energy ladder; an electron drops from n = 3 to n = 2 and emits red H-alpha light')+r"""
    return 'five horizontal rungs crowding together toward the top, a white dot dropping between two of them and a red wavy line shooting out'; """]))

sp(n='03', slot=3, when=2010, who='in 3 · deuterium', mode='hy', slug='hydrogen-deuterium-shift', name='The Heavier Twin', check='R.checkIsotope()', zoom=1.35, blurb=B_,
   eli5="The proton in hydrogen isn't infinitely heavy, so the electron and the proton actually swing around each other, like a dancer swinging a partner. Deuterium, hydrogen's twin with an extra neutron, has a heavier centre that swings less. That makes its light shift a tiny bit, by about 671 billion wiggles per second out of 2.5 thousand trillion. Simple arithmetic about the swinging gets that shift almost exactly right; the leftover tells us about the deuteron's size. The page swings the two atoms side by side.",
   grown="The reduced mass μ = mₑ/(1 + mₑ/M) puts deuterium’s 1S–2S line 0.75cR∞(μ_D − μ_H) = 671.0070 GHz above hydrogen’s, against 670.994334606 GHz measured (Parthey et al., 2010); the 12.7 MHz left over is the deuteron’s size and structure. Giving the deuteron the proton’s mass makes the shift vanish and is caught. The drawing swings a light and a heavy nucleus with their electrons.",
   draw=DH(["",r"""
    for(const [cx,M,lab] of [[-1.1,1,'H'],[1.1,2,'D']]){ const a=t*1.5, w=.5/(1+M*4); BALL(g,cam([cx-w*Math.cos(a),0,-w*Math.sin(a)]),6+M*3,'#ff8a6a'); const P=[]; for(let k=0;k<=40;k++){ const b=k/40*6.283; P.push(cam([cx+.6*Math.cos(b),0,.6*Math.sin(b)])); } line(g,P,'rgba(255,208,208,.3)',1); BALL(g,cam([cx+.6*Math.cos(a),0,.6*Math.sin(a)]),4,'#ffffff'); mono(g,lab+(M>1?' (p + n)':' (p)'),cam([cx-.25,0,-.85]),A,13); }
    mono(g,'reduced mass: 671.0070 GHz · measured 670.994334606',cam([-2.1,0,-1.25]),A,13); TOPL(g,'μ = mₑ/(1 + mₑ/M)',cam([-2.3,0,1.35]),A,14);
    """+TL('H–D 1S–2S shift: 671.0070 GHz from the reduced mass','hydrogen (left) and deuterium (right): the heavier nucleus wobbles less as the electron (white) circles')+r"""
    return 'two small orbits side by side, each with a white electron and an orange nucleus wobbling slightly, the right nucleus larger and steadier'; """]))

sp(n='04', slot=4, when=1928, who='in 4 · Dirac', mode='hy', slug='dirac-hydrogen-levels', name='Adding Einstein', check='R.checkDirac()', zoom=1.35, blurb=B_,
   eli5="Bohr's ladder is good, but not perfect: for the jump from the bottom rung to the second, it's off by about 23 billion wiggles per second. The electron moves fast, about one hundred and thirty-seventh the speed of light, so Einstein's relativity matters. Dirac's equation includes it, and cuts the error down to about 7 billion. Closer, but still not exact. Something else is pushing the levels. The page closes the gap step by step.",
   grown="Against the measured 2466061413187035 Hz, Bohr with the reduced mass is 22.99 GHz low; Dirac’s relativistic levels (reduced-mass scaling) overshoot by 7.102 GHz. Switching relativity off returns Bohr’s 23 GHz gap and is caught. The drawing shrinks the gap from Bohr to Dirac.",
   draw=DH(["",r"""
    const X=v=>-2+v/25*4; const steps=[['Bohr + reduced mass',22.99,'#ff8a6a'],['Dirac',7.102,'#ffd0d0']]; const s=Math.min(2,Math.floor((t*.4)%3));
    steps.forEach(([l,v,col],i)=>{ const z=.4-i*.6; if(i<=s){ slab(g,cam,-2,X(v),-.1,.1,z-.12,z+.12,col,.9); mono(g,l+': '+v+' GHz off',cam([X(v)+.08,0,z-.03]),col,13); } });
    line(g,[cam([-2,0,-1]),cam([-2,0,.8])],'#ffffff',2); mono(g,'measured line',cam([-2.1,0,.95]),A,12); mono(g,'gap (GHz) →',cam([1.2,0,-1.15]),B,12);
    TOPL(g,'Bohr 22.99 GHz → Dirac 7.102 GHz from 2466061413187035 Hz',cam([-2.3,0,1.35]),A,14);
    """+TL('relativity closes the gap: 22.99 → 7.102 GHz','how far each theory sits from the measured 1S–2S line: Bohr (orange), Dirac (pale)')+r"""
    return 'two horizontal bars extending from a white vertical line, the upper orange and long, the lower pale and shorter'; """]))

sp(n='05', slot=5, when=1947, who='in 5 · the Lamb shift', mode='hy', slug='lamb-shift-1s', name='The Last Big Nudge', check='R.checkLamb()', zoom=1.35, blurb=B_,
   eli5="The rest of the gap comes from the same fizzing cloud of light particles we met on the last shelf: it nudges the bottom rung up by about 8 billion wiggles per second. Take that off Dirac's answer and the theory lands within about 50 million wiggles of the measurement, out of 2.5 thousand trillion. And a tiny part of that nudge, about one million wiggles, depends on how big the proton is. That tiny part is about to matter a lot. The page closes the final gap.",
   grown="QED shifts 1S by about 8172.742 MHz (L₁S ≈ 8171.636 + 1.5645 r_p² MHz, r_p in fm; the proton’s size gives 1.1062 MHz); removing 7/8 of it from Dirac’s line leaves 48.7 MHz, 2×10⁻⁸, for recoil and higher orders. Leaving the Lamb shift out keeps 7.1 GHz unexplained and is caught. The drawing closes the last gap on a log scale.",
   draw=DH(["",r"""
    const X=v=>-2+(Math.log10(v)+1)/6*4; const steps=[['Bohr',22990,'#ff8a6a'],['Dirac',7102,'#ffd0d0'],['Dirac − Lamb',48.7,'#ffffff'],['proton size in L₁S',1.106,'#ffd06a']];
    steps.forEach(([l,v,col],i)=>{ const z=.55-i*.42, w=Math.min(1,(t*.3)%1.4)*(X(v)+2); slab(g,cam,-2,-2+w,-.1,.1,z-.1,z+.1,col,.9); mono(g,l+': '+v+' MHz',cam([-2+w+.08,0,z-.03]),col,12); });
    mono(g,'log scale (MHz)',cam([1.2,0,-1.2]),B,12); TOPL(g,'L₁S ≈ 8171.636 + 1.5645 r_p² MHz · residual 48.7 MHz',cam([-2.3,0,1.35]),A,14);
    """+TL('the 1S Lamb shift: 8172.742 MHz','the gap to the measured line, theory by theory, on a log scale; gold: the proton-size part of the Lamb shift')+r"""
    return 'four horizontal bars stacked downward and shrinking, orange, pale, white and gold, each labelled in megahertz'; """]))

sp(n='06', slot=6, when=2011, who='in 6 · two photons', mode='hy', slug='two-photon-1s-2s', name='Fifteen Digits', check='R.checkTwoPhoton()', zoom=1.35, blurb=B_,
   eli5="How do you measure hydrogen so precisely? There's a problem: hydrogen atoms zoom around even when very cold, and moving atoms see light slightly squashed or stretched, smearing the colour. The trick: hit each atom with two ultraviolet laser beams from opposite sides at once. Whatever the atom gains from one beam, it loses from the other, so the smear cancels. The jump it drives has a natural width of just over one wiggle per second. In 2011 scientists measured it to 15 digits: 2,466,061,413,187,035 wiggles per second, give or take 10. The page fires two beams at a moving atom.",
   grown="Two counter-propagating 243.135 nm photons drive 1S–2S: the first-order Doppler shifts (2.468 GHz at 300 m/s) cancel, leaving the second-order 1.235 kHz; at 5.8 K hydrogen’s mean thermal speed is still 349 m/s; the natural linewidth is 1.3 Hz. Parthey et al. (2011): 2466061413187035 ± 10 Hz, 4.06×10⁻¹⁵. One photon at the full frequency is caught. The drawing fires two beams into a moving atom.",
   draw=DH(["",r"""
    const u=(t*.3)%1, x=-1.5+u*3; BALL(g,cam([x,0,0]),9,'#ffffff'); for(const s of [-1,1]){ g.shadowColor='#b48aff'; g.shadowBlur=12; const P=[]; for(let k=0;k<=60;k++){ const xx=s<0?-2.2+k/60*(x+2.2):x+k/60*(2.2-x); P.push(cam([xx,0,.04*Math.sin(xx*40+s*t*20)])); } line(g,P,'#b48aff',2); g.shadowBlur=0; }
    mono(g,'243.135 nm →',cam([-2.1,0,.25]),'#b48aff',12); mono(g,'← 243.135 nm',cam([1.2,0,.25]),'#b48aff',12); mono(g,'first-order Doppler cancels · 1.3 Hz linewidth',cam([-2.1,0,-.6]),A,13);
    TOPL(g,'2466061413187035 ± 10 Hz (4.06×10⁻¹⁵)',cam([-2.3,0,1.35]),A,15);
    """+TL('Doppler-free two-photon 1S–2S at 243 nm','two counter-propagating laser beams (violet) meeting in a moving hydrogen atom (white)')+r"""
    return 'a white dot moving left to right with two violet wavy beams coming into it from both sides'; """]))

sp(n='07', slot=7, when=2013, who='CENTRE · two unknowns', mode='hy', slug='rydberg-and-proton-radius', name='The Centre: One Line, Two Unknowns', check='R.checkTwoUnknowns()', zoom=1.3, blurb=B_,
   eli5="This is the middle, and it's a puzzle about puzzles. Every colour of hydrogen light depends on two things we don't know perfectly: the size of the energy ladder (called the Rydberg constant) and the size of the proton. One measurement is like one equation with two unknowns: you can't solve it! You need a second, different colour. And here's the catch: the 15-digit line is so precise that the proton's size matters to it more than eight thousand times its own error. So everything rides on the second measurements, and those are where the arguments were. The page balances the two unknowns on one line.",
   grown="E(nS) ≈ R∞/n² + L₁S/n³: each line mixes R∞ and r_p. Between r_p = 0.8775 and 0.84087 fm the 1S Lamb shift moves 98.5 kHz, shifting the cR∞ inferred from 1S–2S by 114.9 kHz, 3.492×10⁻¹¹ relative, 8600 times the line’s 4.06×10⁻¹⁵. A second line fixes the pair. Zeroing the size coefficient, or reading the 1S–2S uncertainty in kHz, makes the radius look irrelevant and is caught. The drawing tilts a balance between R∞ and r_p on the one measured line.",
   draw=DH(["",r"""
    const tilt=.25*Math.sin(t*.5); line(g,[cam([-1.5,0,.2+tilt]),cam([1.5,0,.2-tilt])],'#ffffff',3); line(g,[cam([0,0,.2]),cam([0,0,-.9])],'#ffffff',2); BALL(g,cam([0,0,.2]),5,'#ffd06a');
    slab(g,cam,-1.75,-1.25,-.2,.2,.25+tilt,.65+tilt,'#ff8a6a',.95); mono(g,'R∞',cam([-1.62,0,.4+tilt]),'#100606',16); g.fillStyle='#ffd0d0'; const pr=cam([1.5,0,.45-tilt]); g.beginPath(); g.arc(pr[0],pr[1],18+6*Math.sin(t),0,6.283); g.fill(); mono(g,'r_p',[pr[0]-12,pr[1]+5],'#100606',14);
    mono(g,'one line: 2466061413187035 Hz · two unknowns',cam([-2.1,0,-1.1]),A,13); TOPL(g,'r_p 0.8775 → 0.84087 fm moves cR∞ by 114.9 kHz = 8600 × the line’s error',cam([-2.3,0,1.35]),A,13);
    """+TL('one line, two unknowns: R∞ and r_p','a balance on one measured line: the Rydberg constant (block) against the proton’s size (pulsing disc); either can tip it')+r"""
    return 'a white balance beam rocking on a gold pivot, an orange block on the left and a pulsing pale disc on the right'; """]))

sp(n='08', slot=8, when=2010, who='out 1 · the puzzle', mode='hy', slug='proton-radius-puzzle', name='The Shrinking Proton', check='R.checkMuonic()', zoom=1.35, blurb=B_,
   eli5="In 2010 scientists swapped hydrogen's electron for a muon, its heavy cousin, which orbits much closer and is far more sensitive to the proton's size. The answer shocked everyone: the proton was about 4% smaller than all the earlier measurements said. And the disagreement was huge, seven times bigger than the error bars. Was the old measurement wrong? Was the muon different from the electron? Was something new hiding? It became famous as the proton radius puzzle. The page shows the two proton sizes side by side.",
   grown="Muonic hydrogen (2010, 2013): r_p = 0.84087 ± 0.00039 fm; hydrogen spectroscopy plus electron scattering: 0.8775 ± 0.0051 fm; 7.16σ apart. Reading the old uncertainty ten times too large makes the puzzle vanish and is caught. The drawing sets the two radii side by side with their errors.",
   draw=DH(["",r"""
    for(const [cx,r,u,col,fill,lab] of [[-1,.8775,.0051,'#ff8a6a','rgba(255,138,106,.22)','electron: 0.8775 ± 0.0051'],[1,.84087,.00039,'#7ae0ff','rgba(122,224,255,.22)','muon: 0.84087 ± 0.00039']]){ const c0=cam([cx,0,.1]), R=r*95; g.fillStyle=fill; g.beginPath(); g.arc(c0[0],c0[1],R,0,6.283); g.fill(); g.strokeStyle=col; g.lineWidth=2; g.beginPath(); g.arc(c0[0],c0[1],R,0,6.283); g.stroke(); g.setLineDash([4,4]); g.beginPath(); g.arc(c0[0],c0[1],(r+u)*95,0,6.283); g.stroke(); g.setLineDash([]); mono(g,lab+' fm',cam([cx-.75,0,-1.05]),col,12); }
    mono(g,'7.16σ apart',cam([-.3,0,.95]),A,15); TOPL(g,'the proton-radius puzzle (2010)',cam([-2.3,0,1.35]),B,13);
    """+TL('proton radius: 0.8775 vs 0.84087 fm, 7.16σ','the proton’s size from electrons (orange) and from muons (cyan), with dashed error rings (to scale between the two)')+r"""
    return 'two filled circles side by side, the left orange one slightly bigger than the right cyan one, each with a dashed ring'; """]))

sp(n='09', slot=9, when=2026, who='out 2 · settling', mode='hy', slug='proton-radius-settling', name='The Puzzle Mostly Settles', check='R.checkSettled()', zoom=1.35, blurb=B_,
   eli5="Over the next fifteen years, scientists re-measured ordinary hydrogen more carefully, with better lasers, colder atoms and new tricks. One after another, the new results drifted toward the smaller muon answer. In April 2026, a group measured several high rungs of the ladder and got a proton size of 0.8433, matching the muon value within less than one error bar. It seems the old measurements had small hidden problems. Most of the puzzle is solved, but not all of it, as the last page shows. The page shows the new results gathering around the muon answer.",
   grown="Newer electronic-hydrogen measurements moved toward the muonic radius; the 2026 2S–nS result (n = 8, 9, 10), r_p = 0.8433 ± 0.0031 fm, sits 0.78σ from muonic hydrogen and agrees with CODATA 2022. Misreading it as 0.8533 puts it 3.98σ away and is caught. The drawing gathers measurements around the muonic value.",
   draw=DH(["",r"""
    const X=r=>-1.9+(r-.83)/.06*3.8; line(g,[cam([X(.84087),0,-1]),cam([X(.84087),0,.9])],'#7ae0ff',2); mono(g,'muonic 0.84087',cam([X(.84087)-.4,0,.95]),'#7ae0ff',12);
    [['older H + scattering',.8775,.0051,'#ff8a6a',.6],['2S–8D (2022)',.8584,.0051,'#ffb03a',.2],['2S–nS (2026)',.8433,.0031,'#ffffff',-.2]].forEach(([l,r,u,col,z])=>{ line(g,[cam([X(r-u),0,z]),cam([X(r+u),0,z])],col,2.5); BALL(g,cam([X(r),0,z]),6,col); mono(g,l+' '+r,cam([X(r)+.08,0,z+.12]),col,12); });
    mono(g,'proton radius (fm) →',cam([1.1,0,-1.2]),B,12); TOPL(g,'2026: 0.8433 ± 0.0031 fm, 0.78σ from muonic',cam([-2.3,0,1.35]),A,14);
    """+TL('newer hydrogen results move toward the muonic radius','proton-radius results with 1σ bars against the muonic value (cyan line); amber: the 2S–8D result still apart')+r"""
    return 'a cyan vertical line with three horizontal error bars at different heights, the white one close to the line, the amber and orange ones further right'; """]))

sp(n='10', slot=10, when=2018, who='out 3 · antihydrogen', mode='hy', slug='antihydrogen-1s-2s', name='The Mirror Atom', check='R.checkAnti()', zoom=1.35, blurb=B_,
   eli5="Every particle has an antimatter twin with the opposite charge. Put an antiproton together with an antielectron (a positron) and you get antihydrogen, the mirror image of hydrogen. Physics says the mirror atom should glow with exactly the same colours. At CERN, scientists trap antihydrogen atoms in a magnetic bottle, because touching anything would destroy them, and shine the same two-photon laser on them. In 2018 they found the same line to two parts in a trillion. The page shows hydrogen and its mirror twin side by side.",
   grown="ALPHA (CERN) traps antihydrogen magnetically and drives its 1S–2S line: it matches hydrogen’s to 2×10⁻¹² (2018), within 4.93 kHz of 2466 THz, as CPT symmetry requires. Claiming a 10⁻⁹ difference is caught. The drawing mirrors a hydrogen atom into an antihydrogen atom.",
   draw=DH(["",r"""
    line(g,[cam([0,0,-1]),cam([0,0,1])],'rgba(255,255,255,.4)',1.5); for(const [cx,nuc,orb,lab] of [[-1.1,'#ff8a6a','#ffffff','hydrogen: p⁺ e⁻'],[1.1,'#7ae0ff','#ffd06a','antihydrogen: p̄⁻ e⁺']]){ BALL(g,cam([cx,0,0]),10,nuc); const a=(cx<0?1:-1)*t*2; BALL(g,cam([cx+.55*Math.cos(a),0,.55*Math.sin(a)]),5,orb); const P=[]; for(let k=0;k<=40;k++){ const b=k/40*6.283; P.push(cam([cx+.55*Math.cos(b),0,.55*Math.sin(b)])); } line(g,P,'rgba(255,255,255,.25)',1); mono(g,lab,cam([cx-.6,0,-.85]),A,12); }
    mono(g,'same 1S–2S line to 2×10⁻¹² (4.93 kHz)',cam([-1.6,0,-1.2]),A,13); TOPL(g,'ALPHA, CERN, 2018',cam([-2.3,0,1.35]),B,13);
    """+TL('antihydrogen 1S–2S = hydrogen’s to 2×10⁻¹²','hydrogen (left) and its antimatter mirror (right), orbits turning opposite ways')+r"""
    return 'two small atoms either side of a faint vertical mirror line, one orange-cored with a white electron, one cyan-cored with a gold positron'; """]))

sp(n='11', slot=11, when=1951, who='out 4 · 21 cm', mode='hy', slug='hydrogen-21cm-line', name='The Galaxy’s Radio Glow', check='R.check21cm()', zoom=1.35, blurb=B_,
   eli5="Hydrogen has one more famous trick. Both the electron and the proton spin like tiny magnets. When they flip from pointing the same way to opposite ways, hydrogen gives off a faint radio wave about 21 centimetres long. It happens very rarely for any one atom, but space holds so much hydrogen that radio telescopes see it everywhere, and use it to map the spiral arms of our galaxy. The same flip ticks inside hydrogen maser clocks. The page flips the two spins and sends out a radio wave.",
   grown="The ground-state hyperfine transition: 1420405751.768 Hz, λ = 21.106 cm; detected from the galaxy in 1951 (Ewen and Purcell), it maps neutral hydrogen, and hydrogen masers run on it. Reading megahertz as gigahertz puts it at {F:check21cm(1420405751768):wavelength} cm and is caught. The drawing flips the electron’s spin against the proton’s and radiates.",
   draw=DH(["",r"""
    const f=(t*.4)%2<1; BALL(g,cam([-1.2,0,0]),11,'#ff8a6a'); ARROW(g,cam,[-1.2,0,.1],[0,0,.5],'#ffd06a',3); BALL(g,cam([-.6,0,0]),6,'#ffffff'); ARROW(g,cam,[-.6,0,.08],[0,0,f?.4:-.4],f?'#ffd06a':'#7ae0ff',2.5);
    if(!f){ for(let k=1;k<5;k++){ const r=((t*.8+k*.25)%1)*1.6, P=[]; for(let j=0;j<=30;j++){ const b=-.6+j/30*1.2; P.push(cam([-.4+r*Math.cos(b),0,r*Math.sin(b)])); } line(g,P,'rgba(122,224,255,'+(1-r/1.6).toFixed(2)+')',2); } }
    mono(g,f?'aligned':'flip → 21.106 cm radio wave',cam([.3,0,-.7]),A,13); TOPL(g,'1420405751.768 Hz · λ = 21.106 cm',cam([-2.3,0,1.35]),A,14);
    """+TL('the 21 cm hyperfine line: 1420405751.768 Hz','the proton’s spin (gold) and the electron’s spin flipping (gold to cyan), releasing a radio wave (cyan arcs)')+r"""
    return 'an orange ball with a gold up arrow, a white ball whose arrow flips between up and down, and cyan arcs spreading out when it flips'; """]))

sp(n='12', slot=12, when=2026, who='out 5 · anti hyperfine', mode='hy', slug='antihydrogen-hyperfine', name='The Mirror’s Radio Note', check='R.checkAntiHfs()', zoom=1.35, blurb=B_,
   eli5="In 2026 the antihydrogen team measured the mirror atom's own spin-flip radio note, to four parts in a million, and it matched ordinary hydrogen's. That's a different test from the coloured line: it checks the magnetism of the antiproton and positron. Hydrogen's own note is known about six million times more precisely, so the mirror atom has a long way to catch up, and every step is a sharper test of whether matter and antimatter really are perfect twins. The page compares the two notes with their error bars.",
   grown="ALPHA (Nature, May 2026): antihydrogen’s ground-state hyperfine splitting to 4 ppm, 5.68 kHz on 1420 MHz, matching hydrogen’s; hydrogen’s is known to 7 parts in 10¹³, 5.71×10⁶ times finer. Claiming 4 ppb is caught. The drawing sets the two splittings with their error bars on a log scale.",
   draw=DH(["",r"""
    const X=v=>-1.9+(Math.log10(v)+13)/9*3.8; [['hydrogen',7e-13,'#ff8a6a',.4],['antihydrogen',4e-6,'#7ae0ff',-.2]].forEach(([l,v,col,z])=>{ slab(g,cam,-1.9,X(v),-.1,.1,z-.12,z+.12,col,.9); mono(g,l+': '+v.toExponential(0),cam([X(v)+.08,0,z-.03]),col,13); });
    for(const q of [-12,-9,-6]) { line(g,[cam([X(Math.pow(10,q)),0,-.8]),cam([X(Math.pow(10,q)),0,-.7])],'#ffffff',1); mono(g,'10^'+q,cam([X(Math.pow(10,q))-.15,0,-.95]),B,11); }
    mono(g,'relative uncertainty, log scale',cam([-1.9,0,-1.25]),B,12); TOPL(g,'antihydrogen hyperfine 4 ppm (2026) · hydrogen 7×10⁻¹³',cam([-2.3,0,1.35]),A,14);
    """+TL('antihydrogen hyperfine splitting: 4 ppm (2026)','how precisely each atom’s 21 cm splitting is known, on a log scale: hydrogen (orange) and antihydrogen (cyan)')+r"""
    return 'two horizontal bars on a log axis, the orange one short and the cyan one much longer'; """]))

sp(n='13', slot=13, when=2022, who='out 6 · the holdout', mode='hy', slug='hydrogen-2s-8d-tension', name='One Line Still Disagrees', check='R.checkTension()', zoom=1.35, blurb=B_,
   eli5="Most of the proton puzzle is settled, but not all. In 2022 a careful measurement of one particular jump, from the second rung to the eighth, gave a proton size noticeably bigger than the muon answer. Then in 2026 the very same team measured different jumps and got the small answer, so even their own results disagree with each other, by about two and a half times the error bars. Is something about that one jump not understood? Is it a hidden experimental effect? Nobody knows yet. That's why this page is AMBER. It shows the holdout sitting apart.",
   grown="The 2S–8D measurement (2022): r_p = 0.8584 ± 0.0051 fm, 3.43σ from muonic hydrogen and 2.53σ from the same group’s 2026 2S–nS value; cause open (an unrecognised experimental effect or something in the theory of that transition). AMBER: unresolved. Declaring it resolved is caught. The drawing sets the holdout apart from the cluster.",
   draw=DH(["",r"""
    const X=r=>-1.9+(r-.835)/.03*3.8; const pts=[['muonic',.84087,.00039,'#7ae0ff',.3],['2S–nS 2026',.8433,.0031,'#ffffff',0],['2S–8D 2022',.8584,.0051,'#ffb03a',-.3]];
    pts.forEach(([l,r,u,col,z])=>{ line(g,[cam([X(r-u),0,z]),cam([X(r+u),0,z])],col,2.5); BALL(g,cam([X(r),0,z]),6+(col==='#ffb03a'?2*Math.sin(t*2):0),col); mono(g,l,cam([X(r)-.2,0,z+.13]),col,12); });
    mono(g,'2.53σ apart · cause unknown',cam([-1.9,0,-.85]),A,13); mono(g,'AMBER: open',cam([1.1,0,-1.2]),'#ffb03a',14);
    TOPL(g,'2S–8D: 0.8584 ± 0.0051 fm · 2S–nS: 0.8433 ± 0.0031 fm',cam([-2.3,0,1.35]),A,14);
    """+TL('2S–8D vs 2S–nS: 2.53σ, unresolved','the muonic radius (cyan), the 2026 2S–nS value (white) and the 2022 2S–8D holdout (amber, pulsing) with 1σ bars · AMBER')+r"""
    return 'three short error bars stepping right and down, the lowest one amber, pulsing, and set apart'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='hy', slug='critic-of-hydrogen', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one marked AMBER because one hydrogen line still disagrees. It throws out three ideas. 'Bohr's simple model gets the line right to 15 digits': no, it's off in the fifth digit. 'The proton is the bigger size, as the old measurements said': no, the newer ones agree with the muon. 'Every hydrogen measurement now agrees': not yet. Then it re-checks every page ever built here, and every planted mistake on this shelf was checked against a real measurement it actually reads.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages’ functions: accepted '1S–2S is known to about 15 digits' and 'antihydrogen matches hydrogen to parts in 10¹²'; rejected 'Bohr gets 15 digits' (9.32×10⁻⁶ off), 'the proton is 0.8775 fm', 'every line agrees' (2S–8D). A critic with tests off passes all five and is caught. Every probe reads a declared measurement. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('hy',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'one line, two unknowns',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: why two lines · weakest: the 2S–8D holdout',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/hy_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv27=slot_svg
def slot_svg(slot, when, who): return _sv27(slot,when,who).replace('the electron’s magnetism','hydrogen')
