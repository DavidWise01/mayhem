exec(open('/home/claude/mayhem/weak_pages.py',encoding='utf-8').read())
import json as _json, os as _os
S = []
_o=INK
INK = INK.replace("weak:['#1e0e04','#f0a03a']};","weak:['#1e0e04','#f0a03a'],strong:['#200410','#ff3a6a']};")
INK = INK.replace("} else if(mode==='weak'){", "} else if(mode==='strong'){ g.globalAlpha=.2; for(let i=0;i<24;i++){ const a=i*.2618; g.strokeStyle=['#ff3a3a','#3aff6a','#3a7aff'][i%3]; g.lineWidth=1.5; g.beginPath(); g.moveTo(k2.w*.5,k2.h*.5); g.lineTo(k2.w*.5+k2.w*.6*Math.cos(a),k2.h*.5+k2.h*.6*Math.sin(a)); g.stroke(); } } else if(mode==='weak'){",1)
assert INK!=_o and "mode==='strong'" in INK
ART = ART.replace("const P={weak:","const P={strong:['#ff3a6a','#200410','#0e0208'],weak:")
ART = ART.replace("||kind==='weak'){","||kind==='weak'||kind==='strong'){")
assert "strong:['#ff3a6a'" in ART and "kind==='strong'" in ART
QK=r"""const QCOL=['#ff4a4a','#4aff7a','#4a8aff'];
const QUARK=(g,cam,p,c,r)=>{ g.shadowColor=QCOL[c]; g.shadowBlur=16; BALL(g,cam(p),r||10,QCOL[c]); g.shadowBlur=0; };
const TUBE=(g,cam,a,b,t)=>{ for(let k=0;k<5;k++){ const P=[]; for(let s=0;s<=1;s+=.02){ const w=.05*Math.sin(s*Math.PI)*Math.cos(k*1.2566+t*3); P.push(cam([a[0]+(b[0]-a[0])*s,a[1]+(b[1]-a[1])*s+w,a[2]+(b[2]-a[2])*s+.05*Math.sin(s*Math.PI)*Math.sin(k*1.2566+t*3)])); } line(g,P,'rgba(255,208,106,.55)',2); } };"""
def DS2(mode, body, **kw):
    b0, b1 = body
    return D(mode, [b0, ARROW + FEYN + QK + b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1973, who='in 1 · colour', mode='strong', slug='eight-gluons', name='Three Colours, Eight Gluons', check='R.checkGluons()', zoom=1.35, blurb=B_,
   eli5="Quarks have a special label called 'colour': red, green or blue (not real colours, just names). The strong force is carried by gluons, and each gluon carries a colour and an anti-colour, like 'red-antigreen'. There are 3 times 3 = 9 combinations, but one of them is perfectly balanced and doesn't count, so there are 8 gluons. And because gluons carry colour themselves, they grab each other too, which makes the strong force behave completely differently from electricity. The page shows the eight gluons as colour pairs.",
   grown="SU(3): N² − 1 = 8 generators (Gell-Mann's λ matrices); gluons carry colour–anticolour, so they self-interact (three- and four-gluon vertices), unlike photons. Fritzsch, Gell-Mann, Leutwyler (1973). With two colours there would be 3 gluons, and the planted fault is caught. The drawing lays out the 3 × 3 grid of colour–anticolour pairs with the colourless combination removed.",
   draw=DS2('strong',["",r"""
    for(let i=0;i<3;i++) for(let j=0;j<3;j++){ const x=-1.2+j*.9, z=.8-i*.8, diag=i===j; QUARK(g,cam,[x-.15,0,z],i,9); g.strokeStyle=QCOL[j]; g.lineWidth=3; const q=cam([x+.15,0,z]); g.beginPath(); g.arc(q[0],q[1],9,0,7); g.stroke(); if(diag&&i===1){ line(g,[cam([x-.35,0,z-.25]),cam([x+.35,0,z+.25])],'#ffffff',2); } }
    mono(g,'9 colour–anticolour pairs − 1 colourless = 8 gluons',cam([-2.3,0,1.35]),A,15); mono(g,'filled: colour · ring: anticolour',cam([-2.3,0,-1.35]),B,12);
    """+TL('N² − 1 = 8 gluons for N = 3 colours','a grid of colour–anticolour pairs; one balanced mixture is struck out')+r"""
    return 'a three-by-three grid of coloured balls paired with coloured rings, one struck out, leaving eight'; """]))

sp(n='02', slot=2, when=1974, who='in 2 · counting colours', mode='strong', slug='r-ratio', name='Counting Colours at a Collider', check='R.checkR()', zoom=1.35, blurb=B_,
   eli5="How do we know there are three colours? Smash electrons into positrons. Sometimes they make a pair of muons, sometimes a spray of quark stuff. The ratio between those depends on how many kinds of quarks there are and how many colours each comes in. With three colours, the ratio comes out 2 at low energy, then jumps up as heavier quarks become possible. Measured: exactly that staircase. The page builds the staircase step by step.",
   grown="R = N_c Σ_q Q_q²: u, d, s → 3 × (4/9 + 1/9 + 1/9) = 2.000; + c → 3.333; + b → 3.667 (plus a small QCD correction factor 1 + α_s/π). Steps measured at SPEAR (1974, charm) and later; N_c = 1 would give 0.667. The drawing raises the staircase of R against collision energy, with the one-colour staircase ghosted beneath.",
   draw=DS2('strong',["",r"""
    [[2,'u d s'],[10/3,'+ c'],[11/3,'+ b']].forEach(([v,l],i)=>{ slab(g,cam,-1.8+i*1.3,-.7+i*1.3,-.1,.1,-1,-1+v*.55,'#ff3a6a',.9); slab(g,cam,-1.8+i*1.3,-.7+i*1.3,.15,.35,-1,-1+v/3*.55,'rgba(200,200,200,.35)',.5); mono(g,l+': '+v.toFixed(3),cam([-1.8+i*1.3,0,-1+v*.55+.15]),A,14); });
    mono(g,'three colours (pink) vs one colour (grey)',cam([-2.3,0,1.35]),A,15);
    """+TL('R = 3 Σ q²: 2.000, 3.333, 3.667','the measured staircase as new quarks switch on · grey: what one colour would give')+r"""
    return 'three pink steps rising across collision energy, each with a lower grey step behind it'; """]))

sp(n='03', slot=3, when=1973, who='in 3 · asymptotic freedom', mode='strong', slug='asymptotic-freedom', name='A Force That Weakens Up Close', check='R.checkRunning()', zoom=1.35, blurb=B_,
   eli5="Electricity gets stronger the closer you get. The strong force does the opposite! Up close, quarks hardly pull on each other at all, they rattle around almost free. Far apart, the pull gets enormous. It's like quarks tied together with rubber bands: loose when close, tight when stretched. That's because gluons pull on each other too, and smear the force out the closer you look. The page plots the strength falling as you zoom in.",
   grown="One loop: α_s(Q) = α_s(M_Z)/(1 + α_s(M_Z) b₀ ln(Q²/M_Z²)/(4π)), b₀ = 11 − 2n_f/3 = 7.667 for n_f = 5: from 0.1179 at 91.19 GeV to 0.173 at 10 GeV (measured near 0.18). Gross, Wilczek, Politzer (1973; Nobel 2004). Running with three flavours instead of five gives 0.1881 and is caught. The drawing plots α_s against energy on a log axis, falling, with electromagnetism's rising curve for contrast.",
   draw=DS2('strong',["",r"""
    const X=lq=>-2.3+(lq-0)/3.2*4.6; const P=[],Q=[]; for(let lq=.2;lq<=3.2;lq+=.03){ const q=Math.pow(10,lq); P.push(cam([X(lq),0,-1.1+Math.min(2.2,.1179/(1+.1179*7.667/(4*Math.PI)*Math.log(q*q/8315.2))*7)])); Q.push(cam([X(lq),0,-1.1+(1/(137-1.3*lq))*120])); } line(g,P,'#ff3a6a',4); line(g,Q,'#7ad8ff',2);
    const u=.2+((t*.1)%1)*3; QUARK(g,cam,[X(u),0,-1.1+Math.min(2.2,.1179/(1+.1179*7.667/(4*Math.PI)*Math.log(Math.pow(10,2*u)/8315.2))*7)],0,7);
    mono(g,'strong (pink) falls with energy · electric (blue) rises',cam([-2.3,0,1.35]),A,14); mono(g,'10 GeV: 0.173 · Z: 0.1179',cam([-2.3,0,-1.35]),B,13);
    """+TL('α_s: 0.1179 at the Z → 0.173 at 10 GeV (one loop)','the strong coupling falls as you look closer · the electric one rises slowly')+r"""
    return 'a pink curve of the strong coupling falling from left to right and a blue curve of the electric coupling rising slightly'; """]))

sp(n='04', slot=4, when=1977, who='in 4 · Λ', mode='strong', slug='lambda-qcd', name='The Scale Where the Force Takes Over', check='R.checkLambda()', zoom=1.35, blurb=B_,
   eli5="Turn the strong force's strength around and follow it the other way: the farther apart you look, the stronger it gets, until at a certain point it goes completely wild and the usual maths stops working. That point is called Lambda, and it's about 90 million electron-volts, much bigger than the up and down quarks' own weights. It's this number, not the quarks' weights, that decides how big and heavy a proton is. The page follows the strength up until it blows up.",
   grown="One-loop Λ = M_Z exp(−2π/(b₀α_s(M_Z))) = 87.3 MeV (n_f = 5, MS-bar-like); with flavour thresholds and higher loops the standard Λ^(5) is near 210 MeV and Λ^(3) near 330 MeV; the one-loop number is the shape, not the precise value. Pure-gluon b₀ = 11 gives 718 MeV and is caught. The drawing climbs the coupling toward lower energy until it diverges at Λ.",
   draw=DS2('strong',["",r"""
    const X=lq=>-2.3+(lq+1.2)/4.4*4.6; const P=[]; for(let lq=3.2;lq>=-1.05;lq-=.01){ const q=Math.pow(10,lq), a=.1179/(1+.1179*7.667/(4*Math.PI)*Math.log(q*q/8315.2)); if(a<0||a>3) break; P.push(cam([X(lq),0,-1.1+a*.8])); } line(g,P,'#ff3a6a',4);
    const xl=X(Math.log10(.0873)); line(g,[cam([xl,0,-1.2]),cam([xl,0,1.2])],'#ffd06a',2); mono(g,'Λ = 87.3 MeV (one loop)',cam([xl+.1,0,1.0]),'#ffd06a',15); mono(g,'lower energy ←',cam([-2.3,0,-1.35]),B,12);
    """+TL('Λ = M_Z e^(−2π/b₀α_s) = 87.3 MeV','the coupling climbing as energy falls, diverging at Λ, the scale of protons')+r"""
    return 'a pink curve shooting upward toward a gold vertical line labelled Lambda'; """]))

sp(n='05', slot=5, when=1974, who='in 5 · the string', mode='strong', slug='colour-string', name='A Rope That Never Lets Go', check='R.checkString()', zoom=1.35, blurb=B_,
   eli5="Try to pull two quarks apart and the gluons between them squeeze into a thin rope. That rope pulls back with about the same force no matter how far you stretch it, about the weight of fifteen tonnes! Keep pulling, and instead of letting go, the rope snaps, and the energy you put in turns into two new quarks at the broken ends. Now you've got two pairs instead of one, and still no lonely quark. That's why nobody has ever seen a quark on its own. The page stretches the rope until it snaps.",
   grown="Linear potential V(r) ≈ σr at large r, σ = 0.18 GeV² = 0.912 GeV/fm (from heavy-quarkonium spectra and lattice QCD): 146 kN, 15 tonnes-force. String breaking: once σr exceeds about twice a light-quark-pair cost, q q̄ creation is favoured (seen on the lattice). Reading 0.9 GeV/fm as GeV² gives 4.561 and is caught. The drawing pulls two quarks apart with a glowing tube that snaps into two pairs.",
   draw=DS2('strong',["",r"""
    const u=(t*.25)%1, d=.3+u*2.0; if(u<.75){ QUARK(g,cam,[-d/2,0,0],0); QUARK(g,cam,[d/2,0,0],0,8); TUBE(g,cam,[-d/2,0,0],[d/2,0,0],t); mono(g,'tension 0.912 GeV/fm · 15 tonnes',cam([-2.3,0,1.35]),A,15); }
    else { const s=(u-.75)*4; QUARK(g,cam,[-d/2,0,0],0); QUARK(g,cam,[-.1-s*.3,0,0],1,8); TUBE(g,cam,[-d/2,0,0],[-.1-s*.3,0,0],t); QUARK(g,cam,[.1+s*.3,0,0],1); QUARK(g,cam,[d/2,0,0],0,8); TUBE(g,cam,[.1+s*.3,0,0],[d/2,0,0],t); mono(g,'snap: two pairs, never a lone quark',cam([-2.3,0,1.35]),'#ff7aa8',15); }
    """+TL('σ = 0.18 GeV² = 0.912 GeV/fm: a constant pull','two quarks joined by a glowing gluon tube that stretches, then snaps into two pairs')+r"""
    return 'two glowing quarks joined by a gold tube that stretches and then snaps, a new pair of quarks appearing at the break'; """]))

sp(n='06', slot=6, when=1974, who='in 6 · the squeeze', mode='strong', slug='confinement-energy', name='Most of the Mass Is Motion', check='R.checkScale()', zoom=1.35, blurb=B_,
   eli5="Remember the blur rule: squeeze something into a small space and it has to move fast. A proton squeezes three quarks into a space less than a millionth of a billionth of a metre wide! So each quark has to zoom around with huge energy. Add up that zooming energy for three quarks and you already get most of the proton's whole weight, before even counting the glue. The page squeezes three quarks into a ball and shows their energy climbing.",
   grown="Δp ≳ ħ/R with R = 0.8409 fm (the proton charge radius from muonic hydrogen, shelf XIV): pc ≳ 235 MeV per quark, 3ħc/R = 704 MeV for three, against m_p = 938 MeV. A bag-model or lattice calculation adds the gluon field and binding (AMBER: uncertainty-scale estimate). The radius of a lead nucleus gives 108 MeV and is caught. The drawing shrinks a ball around three quarks while an energy bar rises toward the proton's mass line.",
   draw=DS2('strong',["",r"""
    const R_=1.4-.9*(.5+.5*Math.sin(t*.5)), E=704*(0.8409/(R_/.5*0.8409)); for(let k=0;k<3;k++){ const P=[]; for(let a=0;a<=6.3;a+=.06){ const v=[0,0,0]; v[k]=R_*Math.cos(a); v[(k+1)%3]=R_*Math.sin(a); P.push(cam([v[0]-.6,v[1],v[2]])); } line(g,P,'rgba(255,58,106,.5)',1.5); }
    for(let c=0;c<3;c++){ const a=t*(3+2/R_)+c*2.094; QUARK(g,cam,[-.6+R_*.6*Math.cos(a),R_*.6*Math.sin(a),.2*Math.sin(a*2)],c,8); }
    slab(g,cam,1.6,1.9,-.1,.1,-1,-1+Math.min(2,E/938*1.6),'#ffd06a',.9); line(g,[cam([1.5,0,-1+1.6]),cam([2.0,0,-1+1.6])],'#ffffff',2); mono(g,'938 MeV',cam([2.05,0,.6]),A,12); mono(g,'at 0.8409 fm: 3ħc/R = 704 MeV',cam([-2.3,0,1.35]),A,15);
    """+TL('3ħc/R = 704 MeV at R = 0.8409 fm (AMBER: an estimate)','three quarks squeezed into a shrinking ball · the energy of their motion (gold) nears the proton’s 938 MeV')+r"""
    return 'three coloured quarks racing faster inside a shrinking pink sphere, beside a gold bar climbing toward a white line'; """]))

sp(n='07', slot=7, when=2008, who='CENTRE · the mass budget', mode='strong', slug='proton-mass-budget', name='The Centre: Where Your Weight Comes From', check='R.checkCentre()', zoom=1.3, blurb=B_,
   eli5="This is the middle, and it answers the last shelf's biggest question. You're made mostly of protons and neutrons. Each proton has three quarks inside, and the Higgs gives those quarks their own little weight. Add those weights up: it's less than 1% of the proton! So where's the other 99%? It's the energy of the quarks zooming around and of the gluon rope holding them, turned into weight by Einstein's E = mc². Your weight is almost all trapped motion and force. The page draws the proton as a pie: a sliver of Higgs, and a huge slice of strong-force energy.",
   grown="m_u = 2.16 MeV, m_d = 4.67 MeV (MS-bar at 2 GeV): 2m_u + m_d = 8.99 MeV, 0.96% of m_p = 938.27 MeV; the rest is quark kinetic energy, gluon field energy and the trace anomaly (Ji's decomposition; lattice QCD reproduces the light hadron masses to about 2%, Dürr et al., Science 2008). Using 2.16 GeV for the up quark gives 461% and is caught. The drawing builds a 3D pie of the proton's mass: a thin gold Higgs sliver, the rest in strong-force pink, with three quarks orbiting inside.",
   draw=DS2('strong',["",r"""
    const f=0.0096, seg=60; for(let i=0;i<seg;i++){ const a0=i/seg*6.2832, a1=(i+1)/seg*6.2832, isH=(i/seg)<f*4; const P=[cam([0,0,0]),cam([1.2*Math.cos(a0+t*.2),1.2*Math.sin(a0+t*.2)*.5,0]),cam([1.2*Math.cos(a1+t*.2),1.2*Math.sin(a1+t*.2)*.5,0])]; g.fillStyle=isH?'#ffd06a':(i%2?'#ff3a6a':'#e02a5a'); g.beginPath(); g.moveTo(P[0][0],P[0][1]); g.lineTo(P[1][0],P[1][1]); g.lineTo(P[2][0],P[2][1]); g.fill(); }
    for(let c=0;c<3;c++){ const a=t*2+c*2.094; QUARK(g,cam,[.5*Math.cos(a),.5*Math.sin(a)*.5,.35],c,7); }
    mono(g,'quarks’ Higgs masses: 8.99 MeV = 0.96% (gold, widened 4× to see)',cam([-2.3,0,1.35]),'#ffd06a',13); mono(g,'the other 99.04%: motion and the gluon field, E = mc²',cam([-2.3,0,-1.35]),'#ff7aa8',13);
    """+TL('2m_u + m_d = 8.99 MeV = 0.96% of 938.27 MeV','the proton’s mass as a pie: a thin Higgs sliver (gold) and strong-force energy (pink)')+r"""
    return 'a turning pink pie chart with a thin gold slice, three coloured quarks circling above it'; """]))

sp(n='08', slot=8, when=1968, who='out 1 · the light pion', mode='strong', slug='nearly-massless-pion', name='Why the Pion Is So Light', check='R.checkPion()', zoom=1.35, blurb=B_,
   eli5="If quarks weighed nothing at all, the strong force would have a hidden balance that breaks in the vacuum, and when a balance like that breaks it leaves behind a weightless ripple. That ripple is the pion! Because the real quarks weigh just a tiny bit, the pion isn't quite weightless, just much lighter than a proton. The page works out its weight from the quarks' tiny masses and the 'thickness' of the vacuum.",
   grown="Gell-Mann–Oakes–Renner (1968): m_π²f_π² = (m_u + m_d)|⟨q̄q⟩|; with |⟨q̄q⟩|^(1/3) = 250 MeV and f_π = 92.1 MeV: m_π ≈ 112 MeV vs 139.6 (AMBER: the condensate value is scheme-dependent, roughly 230–280 MeV). Chiral symmetry breaking: Nambu (1960, Nobel 2008). A condensate of (100 MeV)³ gives 28 MeV and is caught. The drawing shows a tilted 'Mexican hat' of the vacuum with the pion as a ripple along its rim.",
   draw=DS2('strong',["",r"""
    for(let i=0;i<14;i++){ const a=i/14*6.2832, P=[]; for(let r=0;r<=1.5;r+=.05) P.push(cam([r*Math.cos(a),r*Math.sin(a),.9*(r*r-1)*(r*r-1)*.6-.6+.05*r*Math.cos(a)])); line(g,P,'rgba(255,58,106,.5)',1.5); }
    const P=[]; for(let a=0;a<=6.3;a+=.05) P.push(cam([Math.cos(a),Math.sin(a),-.6+.05*Math.cos(a)])); line(g,P,'#ffd06a',2); const a=t*.8; BALL(g,cam([Math.cos(a),Math.sin(a),-.55+.05*Math.cos(a)]),9,'#7ad8ff');
    mono(g,'GMOR: m_π ≈ 112 MeV (measured 139.6)',cam([-2.3,0,1.35]),A,15); mono(g,'AMBER: the condensate is uncertain',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('m_π² f_π² = (m_u + m_d)|⟨q̄q⟩| → about 112 MeV','the vacuum as a tilted hat · the pion is the near-free roll around its rim')+r"""
    return 'a pink hat-shaped surface with a gold rim and a blue ball rolling around the rim'; """]))

sp(n='09', slot=9, when=1931, who='out 2 · the deuteron', mode='strong', slug='deuteron-binding', name='The Loose Glue of Nuclei', check='R.checkDeuteron()', zoom=1.35, blurb=B_,
   eli5="A proton and a neutron can stick together to make the smallest nucleus with more than one piece: heavy hydrogen. Weigh it, and it's a tiny bit lighter than a separate proton and neutron. That missing weight is the energy that holds them together. It's only about a tenth of a percent! Compare that with the 99% of each proton that's strong-force energy inside. So nuclei are held together by a weak leftover of the strong force, like the faint stickiness between two magnets wrapped in cloth. The page shows the pair and the missing weight.",
   grown="B = m_p + m_n − m_d = 2.2246 MeV (deuteron discovered by Urey, 1931), 0.12% of its mass; the nuclear force is the residual colour-neutral interaction between nucleons (pion exchange at long range, shelf XIII page 8). Raising the deuteron mass by 1 MeV gives 1.2246 MeV and is caught. The drawing sets a proton and neutron loosely joined, each holding three tightly bound quarks.",
   draw=DS2('strong',["",r"""
    for(const [x,cols] of [[-.6,[0,1,2]],[.6,[1,2,0]]]){ const P=[]; for(let a=0;a<=6.3;a+=.06) P.push(cam([x+.45*Math.cos(a),.45*Math.sin(a),0])); line(g,P,x<0?'#ff7a3a':'#9a9aaa',2.5); cols.forEach((c,i)=>{ const a=t*3+i*2.094; QUARK(g,cam,[x+.22*Math.cos(a),.22*Math.sin(a),.08*Math.sin(a*2)],c,6); }); }
    for(let i=0;i<5;i++){ const u=((t*.5+i*.2)%1); dot(g,cam([-.15+u*.3,0,.1*Math.sin(u*Math.PI*2)]),2.5,'rgba(255,208,106,.7)'); }
    mono(g,'binding 2.2246 MeV: 0.12% of the deuteron',cam([-2.3,0,1.35]),A,15); mono(g,'vs 99% field energy inside each nucleon',cam([-2.3,0,-1.35]),B,13);
    """+TL('B = m_p + m_n − m_d = 2.2246 MeV','a proton (orange) and neutron (grey) loosely joined, each with three tightly bound quarks')+r"""
    return 'an orange ring and a grey ring side by side, each with three coloured quarks circling inside, faint gold dots passing between them'; """]))

sp(n='10', slot=10, when=2005, who='out 3 · quark soup', mode='strong', slug='quark-gluon-plasma', name='Melting Protons Into Soup', check='R.checkPlasma()', zoom=1.35, blurb=B_,
   eli5="Heat anything enough and it melts. Heat protons and neutrons to almost two trillion degrees, hotter than the middle of the Sun by a hundred thousand times, and they melt too: the quarks and gluons spill out into a hot soup. The whole universe was this soup for its first tiny fraction of a second. Scientists make little drops of it by smashing gold or lead atoms together, and it turns out to flow like an almost perfect liquid. The page melts a crowd of protons into soup.",
   grown="Crossover temperature T_c ≈ 155 MeV (lattice QCD) = 1.80×10¹² K. Created in Au–Au collisions at RHIC (announced 2005, near-perfect fluid with η/s near the bound 1/4π) and Pb–Pb at the LHC. 155 GeV for 155 MeV gives 1.8×10¹⁵ K and is caught. The drawing heats a lattice of three-quark nucleons until their quarks spill into a single flowing soup.",
   draw=DS2('strong',["",r"""
    const h=.5+.5*Math.sin(t*.4); for(let i=0;i<9;i++){ const cx=-1.2+(i%3)*1.2, cz=-.8+Math.floor(i/3)*.8; for(let c=0;c<3;c++){ const a=t*3+c*2.094+i, r=.18+h*.6*((c+i)%3)/2; QUARK(g,cam,[cx+r*Math.cos(a)*(1+h*1.5),r*Math.sin(a),cz+.1*Math.sin(a*2)*(1+h*3)],c,6); } if(h<.5){ const P=[]; for(let a=0;a<=6.3;a+=.1) P.push(cam([cx+.3*Math.cos(a),.3*Math.sin(a),cz])); line(g,P,'rgba(255,255,255,.3)',1); } }
    mono(g,'T_c ≈ 155 MeV = 1.80×10¹² K: '+(h>.5?'soup':'nucleons'),cam([-2.3,0,1.35]),A,15);
    """+TL('155 MeV = 1.80×10¹² K: nucleons melt','a lattice of nucleons heated until their quarks spill out into one soup')+r"""
    return 'nine groups of three coloured quarks that spread out and mix into one swirling soup as the heat rises'; """]))

sp(n='11', slot=11, when=1961, who='out 4 · the eightfold way', mode='strong', slug='eightfold-way', name='Twenty-Seven Ways to Make a Baryon', check='R.checkMultiplets()', zoom=1.35, blurb=B_,
   eli5="In the 1950s, scientists kept finding new particles, dozens of them, a whole zoo! Murray Gell-Mann noticed they fit into neat patterns of 8 and 10, like a periodic table for particles. The reason: they're all made of three light quarks, and there are 27 ways to choose three from up, down and strange. Sorted by symmetry, those 27 split into a family of 10, two families of 8, and a single one. The proton and neutron live in one of the eights. The page lays out the families.",
   grown="3 ⊗ 3 ⊗ 3 = 10 ⊕ 8 ⊕ 8 ⊕ 1 for SU(3) flavour: totally symmetric 10 (decuplet, spin 3/2 with colour antisymmetric, shelf XII page 12), mixed-symmetry octets (spin 1/2: p, n, Λ, Σ, Ξ), antisymmetric singlet. Gell-Mann and Ne'eman (1961). Two flavours give 8 = 4 + 2 + 2 + 0 and is caught. The drawing arranges the decuplet as a triangle and the octet as a hexagon in 3D.",
   draw=DS2('strong',["",r"""
    for(let row=0;row<4;row++) for(let k=0;k<=3-row;k++){ const x=-2.0+k*.4+row*.2, z=1.0-row*.45; BALL(g,cam([x,0,z]),8,row===3?'#ffd06a':'#ff3a6a'); } mono(g,'decuplet: 10',cam([-2.1,0,-.8]),A,14);
    const H=[[0,1],[.87,.5],[.87,-.5],[0,-1],[-.87,-.5],[-.87,.5]]; H.forEach(([x,z])=>BALL(g,cam([1.3+x*.6,0,.2+z*.6]),8,'#7ad8ff')); BALL(g,cam([1.25,0,.2]),7,'#7ad8ff'); BALL(g,cam([1.35,0,.2]),7,'#c89aff'); mono(g,'octet: 8 (p and n at top)',cam([.7,0,-.8]),A,14);
    mono(g,'27 = 10 + 8 + 8 + 1',cam([-2.3,0,1.35]),A,17);
    """+TL('3 ⊗ 3 ⊗ 3 = 10 + 8 + 8 + 1','the decuplet triangle (Ω⁻ in gold at its tip) and the octet hexagon where the proton and neutron live')+r"""
    return 'a triangle of ten pink balls with a gold one at the tip, beside a hexagon of eight blue and violet balls'; """]))

sp(n='12', slot=12, when=1964, who='out 5 · the Ω⁻', mode='strong', slug='omega-minus', name='Predicting a Particle From a Gap', check='R.checkOmega()', zoom=1.35, blurb=B_,
   eli5="The family of 10 had a missing member! Its masses went up in equal steps, about 150 each, as strange quarks were added: one step, two steps, three. So the tenth member, with three strange quarks, had to be one more step up. Gell-Mann predicted its weight, and in 1964 it was found almost exactly where he said. Like spotting the gap in a staircase and saying exactly how high the missing step must be. The page climbs the staircase to the missing step.",
   grown="Equal spacing in the decuplet (Gell-Mann–Okubo): Δ 1232, Σ* 1384.6, Ξ* 1533.4 MeV, steps 152.6 and 148.8 MeV; one more step: 1682.2 MeV; found at Brookhaven (Barnes et al., 1964) at 1672.45 MeV, +0.6%. Two steps past the Ξ* gives 1831.0 MeV and is caught. The drawing climbs a 3D staircase of the decuplet to a glowing predicted step.",
   draw=DS2('strong',["",r"""
    [[1232,'Δ'],[1384.6,'Σ*'],[1533.4,'Ξ*'],[1682.2,'Ω⁻?']].forEach(([m,l],i)=>{ const z=-1+(m-1200)/520*2; slab(g,cam,-2+i*1.1,-1.2+i*1.1,-.3,.3,-1.1,z,i===3?'rgba(255,208,106,.6)':'#ff3a6a',.9); mono(g,l+' '+m,cam([-2+i*1.1,0,z+.15]),i===3?'#ffd06a':A,13); });
    const zo=-1+(1672.45-1200)/520*2; line(g,[cam([1.2,0,zo]),cam([2.2,0,zo])],'#7aff9a',2); mono(g,'found: 1672.45 (1964)',cam([1.0,0,zo-.2]),'#7aff9a',13);
    """+TL('equal steps predict the Ω⁻ at 1682.2 MeV; found at 1672.45','the decuplet as a staircase · one more step (gold) predicted the missing member (green)')+r"""
    return 'a pink staircase of three steps with a pale gold fourth step and a green line just below it marking where the particle was found'; """]))

sp(n='13', slot=13, when=1995, who='out 6 · the bare quark', mode='strong', slug='top-quark-bare', name='The Only Quark Ever Seen Alone', check='R.checkTop()', zoom=1.35, blurb=B_,
   eli5="Every quark gets trapped inside particles, because the gluon rope never lets go. Every quark except one! The top quark is so heavy that it falls apart incredibly fast, about seven times faster than the strong force needs to wrap it up with other quarks. So it dies before it can be trapped, and scientists can study a quark on its own, through what it turns into. The page races the top's decay against the rope trying to catch it.",
   grown="Γ_t ≈ 1.42 GeV → τ_t = ħ/Γ_t = 4.6×10⁻²⁵ s; hadronisation time ~ ħ/Λ with Λ ~ 0.2 GeV: 3.3×10⁻²⁴ s, about 7 times longer, so top quarks decay (t → W b) before forming hadrons (AMBER: the hadronisation time is a scale). Discovered at Fermilab (CDF and D0, 1995). A width of 0.142 GeV would let it bind and is caught. The drawing races a top quark's decay against a gluon tube closing in around it.",
   draw=DS2('strong',["",r"""
    const u=(t*.4)%1; if(u<.4){ g.shadowColor='#ff3a6a'; g.shadowBlur=26; BALL(g,cam([0,0,0]),18,'#ff3a6a'); g.shadowBlur=0; mono(g,'top',cam([-.15,0,.4]),A,15); for(let k=0;k<6;k++){ const a=k*1.047, r=1.4-u*1.2; dot(g,cam([r*Math.cos(a),r*Math.sin(a)*.5,0]),3,'rgba(255,208,106,.6)'); } }
    else { const k=(u-.4)*3; WAVY(g,cam,[0,0,0],[k,0,.5*k],'#c89aff',t,true); QUARK(g,cam,[-k,0,-.4*k],2,8); mono(g,'W',cam([k,0,.5*k+.15]),'#c89aff',14); mono(g,'b',cam([-k,0,-.4*k-.25]),A,14); for(let j=0;j<6;j++){ const a=j*1.047, r=.25; dot(g,cam([r*Math.cos(a),r*Math.sin(a)*.5,0]),3,'rgba(255,208,106,.35)'); } }
    mono(g,'decays in 4.6×10⁻²⁵ s · binding needs about 7 times longer',cam([-2.3,0,1.35]),A,14); mono(g,'AMBER: binding time is a scale',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('τ_top = ħ/Γ_t = 4.6×10⁻²⁵ s, about 7 times shorter than binding','a top quark decays to a W and a b before the gluon field (gold) can close around it')+r"""
    return 'a large pink top quark surrounded by closing gold dots, then splitting into a violet wavy W and a blue b quark before they close'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='strong', slug='critic-of-the-strong-force', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: ten solid, three rough estimates that say so. It throws out three ideas. 'You can pull out one quark on its own': no, the rope snaps into new quarks first. 'The strong force gets stronger up close': the opposite, page 3. And 'a proton is just three quarks': the three quarks' own weight is under 1% of it; the rest is motion and glue. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 6, 8, 13; LIT the rest); claims tested by the pages' functions: accepted 'there are eight gluons' and 'the quarks' Higgs masses are about 1% of the proton'; rejected 'a single quark can be pulled out' (stretching 2 fm stores 1.82 GeV, enough for new pairs), 'the strong force strengthens at high energy', 'a proton is three quarks and nothing else'. A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('strong',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'the string snaps before a quark gets free',cam([.1,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 10 LIT · 3 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the 1% and the Ω⁻ · weakest: confinement estimate, the pion, the top’s binding time',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, mostly green, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/strong_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv11=slot_svg
def slot_svg(slot, when, who): return _sv11(slot,when,who).replace('the weak force and the Higgs','the strong force')
