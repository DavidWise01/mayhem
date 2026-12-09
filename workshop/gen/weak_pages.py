exec(open('/home/claude/mayhem/qed_pages.py',encoding='utf-8').read())
import json as _json, os as _os
S = []
_o=INK
INK = INK.replace("feynman:['#0a1a10','#3ae88a']};","feynman:['#0a1a10','#3ae88a'],weak:['#1e0e04','#f0a03a']};")
INK = INK.replace("} else if(mode==='feynman'){", "} else if(mode==='weak'){ g.globalAlpha=.22; for(let i=0;i<40;i++){ const x=(i*131.7)%k2.w, y=(i*71.3)%k2.h; g.strokeStyle=i%2?'#f0a03a':'#c89aff'; g.lineWidth=1; g.beginPath(); g.moveTo(x,y); g.lineTo(x+18*Math.cos(i),y+18*Math.sin(i)); g.stroke(); } } else if(mode==='feynman'){",1)
assert INK!=_o and "mode==='weak'" in INK
ART = ART.replace("const P={feynman:","const P={weak:['#f0a03a','#1e0e04','#0e0602'],feynman:")
ART = ART.replace("||kind==='feynman'){","||kind==='feynman'||kind==='weak'){")
assert "weak:['#f0a03a'" in ART and "kind==='weak'" in ART
WK=r"""const WAVY=(g,cam,a,b,col,t,heavy)=>{ const P=[], d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]], L=Math.hypot(...d)||1; for(let s=0;s<=1;s+=.008){ const ph=s*L*(heavy?14:28)-(t||0)*6; P.push(cam([a[0]+d[0]*s+(heavy?.1:.06)*Math.sin(ph)*(-d[2]/L),a[1]+d[1]*s+.04*Math.cos(ph),a[2]+d[2]*s+(heavy?.1:.06)*Math.sin(ph)*(d[0]/L)])); } line(g,P,col,heavy?4:2.5); };"""
def DW(mode, body, **kw):
    b0, b1 = body
    return D(mode, [b0, ARROW + FEYN + WK + b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1956, who='in 1 · the muon clock', mode='weak', slug='muon-clock', name='The Weak Force, Read Off a Clock', check='R.checkMuon()', zoom=1.35, blurb=B_,
   eli5="A muon is like a heavy electron, and it doesn't last: on average it falls apart after about two millionths of a second. The only thing that can make it fall apart is the weak force, so timing muons tells you exactly how strong the weak force is. The page starts with the measured strength and works out the muon's lifetime, and it lands within half a percent of the stopwatch. The leftover is the tiny extra effects of light. The page shows a muon ticking down and splitting into three.",
   grown="Γ(μ → eνν̄) = G_F²m_μ⁵/(192π³) (natural units): with G_F = 1.1664×10⁻⁵ GeV⁻², τ = ħ/Γ = 2.1873 µs vs 2.1969811 µs measured (−0.44%; the QED correction is about +0.42%). In practice the arrow runs the other way: the muon lifetime is how G_F is measured (MuLan, 2011). Doubling G_F gives 0.5468 µs and is caught. The drawing shows a muon ticking down and splitting into an electron and two neutrinos through a virtual W.",
   draw=DW('weak',["",r"""
    const u=(t*.25)%1; if(u<.6){ BALL(g,cam([-1.2,0,0]),12,'#f0a03a'); const a=u/.6*6.283; line(g,[cam([-1.2,0,0]),cam([-1.2+.4*Math.sin(a),0,.4*Math.cos(a)])],'#ffffff',2); mono(g,'muon: 2.197 µs',cam([-1.8,0,.7]),A,14); }
    else { FERM(g,cam,[-2,0,0],[-.6,0,0],'#f0a03a',t); WAVY(g,cam,[-.6,0,0],[.6,0,-.5],'#c89aff',t,true); FERM(g,cam,[-.6,0,0],[1.6,0,.8],'#ffffff',t); FERM(g,cam,[.6,0,-.5],[1.9,0,-.2],'#7ad8ff',t); FERM(g,cam,[.6,0,-.5],[1.6,0,-1.2],'#cccccc',t); VTX(g,cam,[-.6,0,0]); VTX(g,cam,[.6,0,-.5]); mono(g,'W (virtual)',cam([-.2,0,-.6]),'#c89aff',13); mono(g,'e + ν + ν̄',cam([1.4,0,1.1]),A,13); }
    mono(g,'from G_F: 2.1873 µs · measured 2.1969811 µs',cam([-2.3,0,1.35]),A,14);
    """+TL('τ_μ = 192π³ħ/(G_F²m_μ⁵): 2.1873 µs vs 2.1970 measured','a muon ticks down, then splits through a virtual W (violet) into an electron and two neutrinos')+r"""
    return 'an orange muon with a clock hand ticking, then a Feynman diagram of it splitting through a violet W into three lines'; """]))

sp(n='02', slot=2, when=1983, who='in 2 · the W', mode='weak', slug='w-boson-mass', name='Predicting the W Before Anyone Saw It', check='R.checkWmass()', zoom=1.35, blurb=B_,
   eli5="The weak force is carried by a particle called the W, and it's very heavy, about 85 times heavier than a proton. Before anyone had ever seen one, the theory said exactly how heavy it should be, just from the strength of the weak force, the strength of electricity, and one angle that mixes them. In 1983, scientists at CERN smashed protons together, found the W, and it weighed what was predicted. The page works out the W's weight from those three things.",
   grown="M_W = √(πα/(√2G_F))/sin θ_W = 38.58 GeV / sin θ_W; with α(M_W) = 1/127.95 and sin²θ_W = 0.2312 (MS-bar): 80.24 GeV, vs 80.377 measured (the small remainder is higher-order corrections). Discovery: UA1 and UA2, CERN, 1983 (Nobel 1984 to Rubbia and van der Meer). Using α at zero energy gives 77.53 GeV and is caught. The drawing balances G_F, α and the mixing angle to raise a heavy W.",
   draw=DW('weak',["",r"""
    [['G_F','#f0a03a',-1.6],['α','#7ad8ff',0],['θ_W','#c89aff',1.6]].forEach(([l,col,x],i)=>{ BALL(g,cam([x,0,-.8]),12,col); mono(g,l,cam([x-.1,0,-1.15]),A,15); line(g,[cam([x,0,-.7]),cam([0,0,.4])],col,1.5,.6); });
    const b=.05*Math.sin(t*2); g.shadowColor='#c89aff'; g.shadowBlur=30; BALL(g,cam([0,0,.55+b]),26,'#c89aff'); g.shadowBlur=0; mono(g,'W: 80.24 GeV predicted · 80.377 measured',cam([-1.7,0,1.3]),A,15);
    """+TL('M_W = √(πα/√2G_F)/sin θ_W = 80.24 GeV','three measured strengths lift a heavy W · found in 1983 at the predicted weight')+r"""
    return 'three coloured balls for the weak strength, electricity and the mixing angle joined to a large glowing violet W above them'; """]))

sp(n='03', slot=3, when=1967, who='in 3 · the mixing angle', mode='weak', slug='weinberg-angle', name='One Force Seen at an Angle', check='R.checkMixing()', zoom=1.35, blurb=B_,
   eli5="Electricity and the weak force turned out to be two faces of one force, mixed together at a particular angle, like looking at one shape from two sides. The W and its neutral partner, the Z, have slightly different weights, and the ratio of their weights tells you the angle. The light particle, the photon, is the mixture that ends up weightless. The page tilts one arrow into two to show the mixing.",
   grown="cos θ_W = M_W/M_Z = 80.377/91.1876 = 0.8814 → sin²θ_W = 0.2231 (on-shell scheme); the MS-bar value 0.2312 differs by radiative corrections (Glashow 1961, Weinberg 1967, Salam 1968; Nobel 1979). Using M_Z for M_W makes the angle zero and is caught. The drawing rotates the (W³, B) pair by θ_W into the Z and the photon.",
   draw=DW('weak',["",r"""
    const th=Math.acos(.8814)*(.5+.5*Math.sin(t*.5))+0.0; ARROW(g,cam,[0,0,0],[1.4,0,0],'rgba(200,154,255,.5)',2); ARROW(g,cam,[0,0,0],[0,0,1.4],'rgba(240,160,58,.5)',2); mono(g,'W³',cam([1.45,0,0]),B,13); mono(g,'B',cam([0,0,1.5]),B,13);
    ARROW(g,cam,[0,0,0],[1.4*Math.cos(th),0,1.4*Math.sin(th)],'#c89aff',4); ARROW(g,cam,[0,0,0],[-1.4*Math.sin(th),0,1.4*Math.cos(th)],'#ffd06a',4); mono(g,'Z',cam([1.5*Math.cos(th),0,1.5*Math.sin(th)]),'#c89aff',16); mono(g,'photon',cam([-1.6*Math.sin(th),0,1.5*Math.cos(th)]),'#ffd06a',16);
    mono(g,'cos θ_W = M_W/M_Z = 0.8814 · sin²θ_W = 0.2231',cam([-2.3,0,-1.3]),A,14);
    """+TL('cos θ_W = M_W/M_Z → sin²θ_W = 0.2231','two arrows rotated by the mixing angle become the Z (violet) and the massless photon (gold)')+r"""
    return 'two faint axes and two bold arrows rotated together by an angle, labelled Z in violet and photon in gold'; """]))

sp(n='04', slot=4, when=1989, who='in 4 · three neutrinos', mode='weak', slug='three-neutrinos', name='Counting Neutrinos by Weighing What Is Missing', check='R.checkNeutrinos()', zoom=1.35, blurb=B_,
   eli5="Neutrinos are ghostly particles that fly through almost everything without stopping. How do you count how many kinds there are if you can't see them? Clever trick: the Z particle sometimes falls apart into neutrinos you can't see, and that makes it disappear a little faster. Measure how much faster, divide by how much one kind of neutrino should add, and you get the answer: three. Exactly three kinds. The page weighs the invisible part of the Z's decay.",
   grown="Γ(Z → νν̄) per flavour = G_FM_Z³/(12√2π) = 165.9 MeV; LEP's invisible width 499.0 MeV gives N_ν = 3.008 (more precisely 2.984 ± 0.008 from the full fit; LEP, 1989 to 2000). Lowering G_F by 10% gives 3.342 and is caught. The drawing shows a Z decaying into visible pairs and into three ghostly neutrino pairs, its invisible width as three equal bars.",
   draw=DW('weak',["",r"""
    g.shadowColor='#c89aff'; g.shadowBlur=24; BALL(g,cam([-1.4,0,0]),20,'#c89aff'); g.shadowBlur=0; mono(g,'Z',cam([-1.5,0,.35]),A,16); for(let i=0;i<3;i++){ const a=-.6+i*.6; FERM(g,cam,[-1.4,0,0],[-.2,0,a],'rgba(200,200,200,.6)',t+i); FERM(g,cam,[-1.4,0,0],[-.2,0,a-.15],'rgba(200,200,200,.4)',t+i+.5); }
    for(let i=0;i<3;i++) slab(g,cam,.5+i*.5,.9+i*.5,-.1,.1,-1,-1+.95,'#7ad8ff',.85); mono(g,'165.9 MeV each',cam([.5,0,.15]),A,13); mono(g,'499.0 MeV measured ÷ 165.9 = 3.008',cam([-2.3,0,1.35]),A,15);
    """+TL('N_ν = Γ_invisible / Γ_ν = 499.0 / 165.9 = 3.008','a Z sends out three pairs of invisible neutrinos · three equal bars fill the measured invisible width')+r"""
    return 'a violet Z particle with three pale pairs of lines fading away, beside three equal blue bars'; """]))

sp(n='05', slot=5, when=1930, who='in 5 · neutron decay', mode='weak', slug='neutron-decay', name='The Missing Energy That Meant a Neutrino', check='R.checkNeutron()', zoom=1.35, blurb=B_,
   eli5="A free neutron, all on its own, turns into a proton, giving off an electron. The energy released is always the same, so the electron should always fly out with the same speed. But it doesn't! Sometimes fast, sometimes slow. Energy seemed to go missing. In 1930, Wolfgang Pauli guessed a tiny invisible particle was sneaking away with the rest. Twenty-six years later it was caught: the neutrino. The page shows a neutron splitting three ways.",
   grown="Q = (m_n − m_p − m_e)c² = 0.7823 MeV, shared among proton recoil, electron and antineutrino; the continuous electron spectrum (Chadwick 1914) led to Pauli's letter (1930) and Fermi's theory (1934); antineutrinos detected by Cowan and Reines (1956). The muon's mass in place of the electron's makes Q negative (−104.3650 MeV) and is caught. The drawing splits a neutron into a proton, an electron and a faint antineutrino, with the electron's energy spread drawn as a hump.",
   draw=DW('weak',["",r"""
    const u=(t*.3)%1; if(u<.4){ BALL(g,cam([-1,0,0]),18,'#9a9aaa'); mono(g,'n',cam([-1.1,0,.35]),A,16); } else { const k=(u-.4)/.6; BALL(g,cam([-1-k*.3,0,0]),18,'#ff7a3a'); dot(g,cam([-1+k*1.3,0,k*.8]),5,'#7ad8ff'); dot(g,cam([-1+k*1.2,0,-k*.9]),4,'rgba(255,255,255,.5)'); mono(g,'p',cam([-1.4,0,.35]),A,15); mono(g,'e⁻',cam([-1+k*1.3,0,k*.8+.15]),A,14); mono(g,'ν̄',cam([-1+k*1.2,0,-k*.9-.2]),B,14); }
    const P=[]; for(let E=0;E<=.7823;E+=.01){ const p=Math.sqrt(E*E+2*E*.511); P.push(cam([.8+E*1.8,0,-1.1+6*p*(E+.511)*(.7823-E)**2])); } line(g,P,'#ffd06a',3); mono(g,'electron energy: spread, up to 0.7823 MeV',cam([.4,0,.6]),A,13);
    """+TL('Q = (m_n − m_p − m_e)c² = 0.7823 MeV','a neutron becomes a proton, an electron and an unseen antineutrino · the electron’s energy comes out spread (gold)')+r"""
    return 'a grey neutron splitting into an orange proton, a blue electron and a faint antineutrino, beside a gold hump of electron energies'; """]))

sp(n='06', slot=6, when=1957, who='in 6 · handedness', mode='weak', slug='left-handed-force', name='A Force That Can Tell Left From Right', check='R.checkPion()', zoom=1.35, blurb=B_,
   eli5="Every other force treats a thing and its mirror image the same. The weak force doesn't! It only grabs particles spinning one way, left-handed. Here's the proof: a particle called the pion could fall apart into an electron or into a muon, and the electron route has way more energy to spare, so you'd guess it wins. But it almost never happens, because the light electron would have to spin the 'wrong' way. The weak force cares about left and right. The page shows a pion choosing the muon.",
   grown="Γ(π → eν)/Γ(π → μν) = (m_e/m_μ)²[(m_π² − m_e²)/(m_π² − m_μ²)]² = 1.283×10⁻⁴ at tree level (measured 1.2327×10⁻⁴; radiative corrections bring theory to it). The (m_e/m_μ)² is helicity suppression from the V − A coupling. Parity violation: Lee and Yang (1956), Wu et al. with radioactive cobalt (1957). Dropping the mass ratio gives 5.487 (the electron would win) and is caught. The drawing shows a pion decaying to a muon nearly every time, with spin arrows on the daughters, and a rare electron.",
   draw=DW('weak',["const r=R.lcg(6);",r"""
    BALL(g,cam([0,0,0]),14,'#ff7a3a'); mono(g,'π⁺',cam([-.1,0,.35]),A,15); const u=(t*.4)%1; const ev=r()<.15&&u<.05;
    FERM(g,cam,[0,0,0],[-1.6*u,0,0],'#f0a03a',t); ARROW(g,cam,[-1.6*u,0,.15],[-.3,0,0],'#ffffff',2); FERM(g,cam,[0,0,0],[1.6*u,0,0],'#cccccc',t); ARROW(g,cam,[1.6*u,0,.15],[-.3,0,0],'#ffffff',2); mono(g,'μ⁺',cam([-1.6*u,0,-.3]),A,14); mono(g,'ν',cam([1.6*u,0,-.3]),B,14);
    mono(g,'to an electron: 1.283×10⁻⁴ of the time (tree level)',cam([-2.3,0,1.35]),A,14); mono(g,'spins point the same way: only left-handed particles feel the force',cam([-2.3,0,-1.35]),B,12);
    """+TL('Γ(π→eν)/Γ(π→μν) = 1.283×10⁻⁴: helicity suppression','a pion decays into a muon and a neutrino with matching spins · the electron route is suppressed by its handedness')+r"""
    return 'an orange pion splitting into a muon and a neutrino flying apart, each with a white spin arrow pointing the same way'; """]))

sp(n='07', slot=7, when=2012, who='CENTRE · the Higgs value', mode='weak', slug='higgs-value', name='The Centre: The Value That Gives Things Weight', check='R.checkCentre()', zoom=1.3, blurb=B_,
   eli5="This is the middle. All of space is filled with something called the Higgs field, and it has a fixed setting everywhere, like a level of syrup. Particles that 'stick' to it get weight; the stickier, the heavier. Amazingly, that setting can be worked out from the muon's stopwatch on page 1: 246 GeV. Then every particle's weight is just its stickiness times that setting. The top quark is the stickiest, with a stickiness of almost exactly one! The electron barely sticks at all. In 2012 the field's own ripple, the Higgs boson, was found. The page lines up the stickiness of each particle.",
   grown="v = (√2G_F)^(−1/2) = 246.22 GeV. Masses: M_W = gv/2 (g = 0.653), m_f = y_f v/√2: y_t = 0.992, y_b = 0.024, y_e = 2.9×10⁻⁶; self-coupling λ = m_H²/(2v²) = 0.129 for m_H = 125.25 GeV (ATLAS and CMS, 2012; Englert, Brout, Higgs, 1964). G_F entered ten times too small gives v = 778.61 GeV and is caught. The drawing stands particles on a log ladder of couplings to the Higgs field, the top quark at 1.",
   draw=DW('weak',["const Y=[['top',0.992,'#ff7a3a'],['W',0.653,'#c89aff'],['Higgs λ',0.129,'#ffd06a'],['bottom',0.024,'#7aff9a'],['τ',0.0102,'#7ad8ff'],['muon',0.000607,'#f0a03a'],['electron',0.00000294,'#ffffff']];",r"""
    const X=y=>-2.3+(Math.log10(y)+6)/6.2*4.6; line(g,[cam([-2.3,0,-.9]),cam([2.4,0,-.9])],'#c8c8d8',1.5); for(let d=-6;d<=0;d++){ line(g,[cam([X(Math.pow(10,d)),0,-.95]),cam([X(Math.pow(10,d)),0,-.85])],'#c8c8d8',1); mono(g,'10^'+d,cam([X(Math.pow(10,d))-.1,0,-1.12]),B,10); }
    Y.forEach(([l,y,col],i)=>{ const x=X(y); g.shadowColor=col; g.shadowBlur=12; BALL(g,cam([x,0,-.6+.2*Math.sin(t+i)]),6+Math.max(0,(Math.log10(y)+6))*1.6,col); g.shadowBlur=0; mono(g,l,cam([x-.1,0,-.25+.35*(i%2)]),A,12); });
    mono(g,'v = 246.22 GeV, fixed by the muon’s lifetime',cam([-2.3,0,1.35]),A,16); mono(g,'mass = coupling × v',cam([-2.3,0,1.05]),B,14);
    """+TL('v = (√2 G_F)^(−1/2) = 246.22 GeV · m = y v/√2','particles placed by their coupling to the Higgs field on a log ladder · the top quark sits at almost exactly 1')+r"""
    return 'coloured balls of rising size placed along a logarithmic ladder from the tiny electron to the top quark at one'; """]))

sp(n='08', slot=8, when=1998, who='out 1 · oscillation', mode='weak', slug='neutrino-oscillation', name='Neutrinos That Change Their Kind', check='R.checkOsc()', zoom=1.35, blurb=B_,
   eli5="Neutrinos come in three kinds, and here's the strange part: as they travel, they slowly change from one kind into another and back again, like a spinning coin that's sometimes heads, sometimes tails. How far they go before changing depends on their energy. Neutrinos made in the sky on the other side of the world, coming up through the Earth, arrive changed! A Japanese detector saw this in 1998. The page shows a neutrino's kind swinging back and forth as it flies.",
   grown="P(ν_μ → ν_τ) = sin²2θ sin²(1.267 Δm²[eV²] L[km]/E[GeV]); Δm²₃₂ = 2.5×10⁻³ eV², first maximum at L/E = 496 km/GeV. Super-Kamiokande (1998) saw upward-going (Earth-crossing) muon neutrinos depleted; Nobel 2015 (Kajita, McDonald). Dropping the 1.267 factor gives 628 km/GeV and is caught. The drawing flies a neutrino whose colour swings between two kinds along its path, with the probability wave below.",
   draw=DW('weak',["",r"""
    const P=[]; for(let x=0;x<=4.6;x+=.02){ const p=Math.pow(Math.sin(x*1.4),2); P.push(cam([-2.3+x,0,-1.1+p*.8])); } line(g,P,'#ffd06a',3); const u=((t*.15)%1)*4.6, p=Math.pow(Math.sin(u*1.4),2);
    g.shadowColor='#7ad8ff'; g.shadowBlur=20; BALL(g,cam([-2.3+u,0,.4]),12,'rgb('+(Math.round(122+118*p))+','+(Math.round(216-80*p))+','+(Math.round(255-197*p))+')'); g.shadowBlur=0;
    mono(g,'first full swing: L/E = 496 km per GeV',cam([-2.3,0,1.35]),A,15); mono(g,'chance of having changed',cam([-2.3,0,-.15]),B,12);
    """+TL('P = sin²2θ · sin²(1.267 Δm² L/E): first swing at 496 km/GeV','a neutrino whose kind (colour) swings as it flies · gold: the chance it has changed')+r"""
    return 'a glowing ball flying left to right and shifting colour between blue and orange, above a gold wave of probability'; """]))

sp(n='09', slot=9, when=1998, who='out 2 · neutrino mass', mode='weak', slug='neutrino-mass', name='So Neutrinos Weigh Something', check='R.checkNuMass()', zoom=1.35, blurb=B_,
   eli5="If neutrinos change kind as they travel, they can't be weightless: the change only happens if the kinds have different weights. So neutrinos weigh something, just incredibly little: the heaviest is at least about ten million times lighter than an electron, which is already the lightest thing in an atom! The original rules of particle physics said zero; nature said 'not quite'. The page puts the neutrinos on a scale next to the electron.",
   grown="Δm²₃₂ ≈ 2.5×10⁻³ eV² → m₃ ≥ 50.0 meV; Δm²₂₁ ≈ 7.4×10⁻⁵ eV² → m₂ ≥ 8.6 meV (normal ordering); KATRIN (2022) bounds the electron-neutrino mass below 0.8 eV; cosmology below about 0.1 eV for the sum. The original Standard Model had massless neutrinos. Using the solar splitting for the heaviest gives 8.6 meV and is caught. The drawing sets three tiny neutrino weights beside an electron on a log balance.",
   draw=DW('weak',["",r"""
    const X=lm=>-2.3+(lm+4)/10*4.6; [['ν₂ ≥ 8.6 meV',Math.log10(8.6e-3),'#7ad8ff'],['ν₃ ≥ 50 meV',Math.log10(.05),'#c89aff'],['electron 511 keV',Math.log10(511e3),'#ffffff']].forEach(([l,lm,col],i)=>{ const x=X(lm); BALL(g,cam([x,0,-.3]),8+(lm+4)*1.4,col); mono(g,l,cam([x-.3,0,.25+.25*i]),A,13); });
    for(let d=-3;d<=6;d+=3){ line(g,[cam([X(d),0,-.95]),cam([X(d),0,-.85])],'#c8c8d8',1); mono(g,'10^'+d+' eV',cam([X(d)-.15,0,-1.12]),B,10); } line(g,[cam([-2.3,0,-.9]),cam([2.3,0,-.9])],'#c8c8d8',1.5);
    mono(g,'about 1.0×10⁷ times lighter than an electron',cam([-2.3,0,1.35]),A,14);
    """+TL('m₃ ≥ √(2.5×10⁻³ eV²) = 50 meV','the lightest-known masses on a log scale beside the electron')+r"""
    return 'two tiny blue and violet balls far to the left of a large white electron ball on a logarithmic scale of mass'; """]))

sp(n='10', slot=10, when=1968, who='out 3 · the Sun’s neutrinos', mode='weak', slug='solar-neutrinos', name='Sixty Billion Through Your Thumbnail', check='R.checkSolar()', zoom=1.35, blurb=B_,
   eli5="The Sun shines by squeezing hydrogen into helium, and every time it makes one helium, it shoots out two neutrinos. Work out how much helium the Sun must be making to shine as bright as it does, and you find that about sixty billion neutrinos from the Sun pass through every fingernail-sized patch of you every second, day and night. At night they come up through the whole Earth! You never feel a thing. The page shows the stream of neutrinos from the Sun through the Earth.",
   grown="Each 4p → ⁴He + 2e⁺ + 2ν releases 26.73 MeV; L_☉ = 3.828×10²⁶ W → 2L/(26.73 MeV · 4πd²) = 6.36×10¹⁰ cm⁻²s⁻¹ (measured total about 6.5×10¹⁰; the neutrinos' own energy, missing from L, accounts for the 2%). Davis's chlorine experiment (from 1968) saw a third of the expected electron neutrinos: the solar neutrino problem, solved by oscillation (SNO, 2001). One neutrino per helium gives 3.18×10¹⁰ and is caught. The drawing streams neutrinos from the Sun straight through the Earth.",
   draw=DW('weak',["",r"""
    g.shadowColor='#ffd06a'; g.shadowBlur=50; BALL(g,cam([-2.1,0,0]),40,'#ffd06a'); g.shadowBlur=0; BALL(g,cam([1.3,0,0]),28,'#3a8aff'); for(let i=0;i<30;i++){ const u=((t*.4+i*.033)%1), z=((i*37)%11-5)*.1; dot(g,cam([-1.8+u*4.2,((i*13)%7-3)*.08,z]),2,'rgba(240,240,255,.8)'); }
    mono(g,'6.36×10¹⁰ per cm² per second, through you and the Earth',cam([-2.3,0,1.35]),A,14);
    """+TL('2L☉/(26.73 MeV · 4πd²) = 6.36×10¹⁰ cm⁻² s⁻¹','neutrinos from the Sun’s core streaming straight through the Earth')+r"""
    return 'a golden Sun on the left sending a stream of faint white dots straight through a blue Earth on the right'; """]))

sp(n='11', slot=11, when=1983, who='out 4 · the W’s width', mode='weak', slug='w-width', name='Counting Colours by How Fast the W Dies', check='R.checkWidth()', zoom=1.35, blurb=B_,
   eli5="The W particle lasts only a flash before falling apart, and how fast it falls apart depends on how many different ways it can break up. Each way adds a bit to its speed of dying. Count them: three ways into electron-like pairs, and two ways into quarks, but each quark way counts three times because quarks come in three colours. Add them up and you get almost exactly the W's measured speed of dying. It's a way of counting quark colours by stopwatch! The page lines up the W's nine exits.",
   grown="Γ(W → ℓν) = G_FM_W³/(6√2π) = 227 MeV per lepton channel; quarks: 2 doublets × 3 colours × (1 + α_s/π) with α_s = 0.118; total 2.096 GeV vs measured 2.085 GeV (AMBER: leading QCD correction only; the CKM sums to 1 per doublet). Quarks with one colour give 1.153 GeV and is caught. The drawing shows a W with nine exit channels as bars, six of them (the quark ones) in three colours.",
   draw=DW('weak',["",r"""
    g.shadowColor='#c89aff'; g.shadowBlur=20; BALL(g,cam([-1.8,0,0]),20,'#c89aff'); g.shadowBlur=0; mono(g,'W',cam([-1.9,0,.35]),A,16); const C=['#ffffff','#ffffff','#ffffff','#ff4a4a','#4aff7a','#4a8aff','#ff4a4a','#4aff7a','#4a8aff'];
    C.forEach((col,i)=>{ const x=-1+i*.38, h_=i<3?.6:.6*(1+.118/Math.PI); slab(g,cam,x-.12,x+.12,-.1,.1,-1,-1+h_,col,.85); line(g,[cam([-1.8,0,0]),cam([x,0,-1+h_])],'rgba(200,154,255,.3)',1); });
    mono(g,'3 lepton pairs + 2 quark pairs × 3 colours: 2.096 GeV (measured 2.085)',cam([-2.3,0,1.35]),A,13);
    """+TL('Γ_W = 227 MeV × (3 + 6 × 1.038) = 2.096 GeV','nine exit channels: three lepton pairs (white) and quark pairs in three colours · AMBER: leading correction')+r"""
    return 'a violet W ball with lines to nine bars, three white ones for leptons and six in red, green and blue for quark colours'; """]))

sp(n='12', slot=12, when=1979, who='out 5 · why weak is weak', mode='weak', slug='why-weak-is-weak', name='The Weak Force Is Not Weak', check='R.checkWeakness()', zoom=1.35, blurb=B_,
   eli5="Here's a twist: the 'weak' force isn't actually weak! Its basic strength is about twice as strong as electricity's. It only seems weak in everyday life because its messenger, the W, is so heavy that it can barely travel anywhere (remember the uncertainty shelf: heavy messengers don't get far). Smash particles together hard enough, at the energies of big colliders, and the weak force and electricity are equals. The page compares the two strengths up close and far away.",
   grown="g = e/sin θ_W = 0.652 vs e = 0.313 (both at the Z scale); low-energy weakness comes from the propagator 1/(q² − M_W²) ≈ −1/M_W²: G_F/√2 = g²/(8M_W²). In proton units G_Fm_p² = 1.027×10⁻⁵. Unification: Glashow, Weinberg, Salam (Nobel 1979). With no mixing (sin²θ_W = 1) g equals e and is caught. The drawing sets two strength bars that are unequal far away and equal close up.",
   draw=DW('weak',["",r"""
    const z=.5+.5*Math.sin(t*.5); slab(g,cam,-1.2,-.8,-.1,.1,-1,-1+.313*2.5,'#ffd06a',.9); slab(g,cam,-.4,0,-.1,.1,-1,-1+(.652*2.5)*(z+(1-z)*1.027e-5*1e4*.02),'#c89aff',.9);
    mono(g,'electric e = 0.313',cam([-1.5,0,-1.25]),'#ffd06a',13); mono(g,'weak g = 0.652',cam([-.5,0,-1.25]),'#c89aff',13); mono(g,z>.6?'up close: the weak force is the stronger':'far away: the heavy W hides it',cam([.3,0,.6]),A,15);
    """+TL('g = e/sin θ_W = 0.652 > e = 0.313','the weak coupling is the larger · its heavy W only makes it look small at low energy')+r"""
    return 'a gold bar for electricity beside a violet bar for the weak force that grows taller than it when seen up close'; """]))

sp(n='13', slot=13, when=1956, who='out 6 · through the Earth', mode='weak', slug='neutrino-through-earth', name='A Neutrino Through the Whole Earth', check='R.checkEarth()', zoom=1.35, blurb=B_,
   eli5="Neutrinos barely touch anything. Send one through the entire Earth, all thirteen thousand kilometres of rock and iron, and the chance it bumps into anything at all is only about three in a hundred thousand. Nearly every one comes out the other side as if the planet weren't there. That's why neutrino detectors are giant tanks of water or ice, waiting for the rare one that does bump. The page fires neutrinos through the Earth and counts the rare stop.",
   grown="σ(ν N) ≈ 0.67×10⁻³⁸ cm² × (E/GeV) per nucleon (charged current, few-GeV average); column through the diameter at 5.51 g/cm³: 4.23×10³³ nucleons/cm²; P(interaction) = 2.83×10⁻⁵ at 1 GeV (AMBER: average σ and density; the core is denser). Cowan and Reines first detected antineutrinos in 1956. A cross-section per lead nucleus (×207) gives 5.86×10⁻³ and is caught. The drawing fires neutrinos through a cut-away Earth; one in many thousands flashes.",
   draw=DW('weak',["const r=R.lcg(13);",r"""
    for(const R_ of [1.0,.55,.19]){ const P=[]; for(let a=0;a<=6.3;a+=.05) P.push(cam([R_*Math.cos(a),0,R_*Math.sin(a)])); line(g,P,R_===1?'#3a8aff':(R_>.3?'#c8783a':'#ffb03a'),2); }
    for(let i=0;i<14;i++){ const u=((t*.5+i*.07)%1), z=(i-7)*.11; dot(g,cam([-1.5+u*3,0,z]),2.5,'rgba(255,255,255,.85)'); } if((this.f%400)<6){ g.shadowColor='#ff7aa8'; g.shadowBlur=30; BALL(g,cam([.2,0,.1]),10,'#ff7aa8'); g.shadowBlur=0; }
    mono(g,'chance to stop anywhere inside: 2.83×10⁻⁵',cam([-2.3,0,1.35]),A,15); mono(g,'AMBER: average cross-section and density',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('P = σ × column = 0.67×10⁻³⁸ cm² × 4.23×10³³ cm⁻² = 2.83×10⁻⁵','neutrinos passing straight through a cut-away Earth · a rare flash where one stops · AMBER')+r"""
    return 'white dots streaming straight through a cut-away Earth with blue crust and orange core, with a rare pink flash inside'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='weak', slug='critic-of-the-weak-force', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: eleven solid, two that use averages. It throws out three famous mistakes. 'Neutrinos weigh nothing': they do, a tiny bit, page 9. 'The weak force is weak because it's feeble': no, it's stronger than electricity, page 12. And the biggest one: 'the Higgs gives you your weight'. Almost all the weight of the protons and neutrons in you comes from the energy of the strong force holding quarks together, not from the Higgs. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 11, 13; LIT the rest); claims tested by the pages' functions: accepted 'exactly three light neutrinos' (page 4 re-run) and 'the Higgs field holds about 246 GeV'; rejected 'neutrinos are massless', 'the weak coupling is tiny', 'the Higgs gives the proton its mass' (the quarks' Higgs masses are about 1% of the proton's, computed). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('weak',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'your weight is mostly the strong force, not the Higgs',cam([.0,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 11 LIT · 2 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the Higgs value from a muon clock · weakest: the W width and the Earth crossing',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, nearly all green, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/weak_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv10=slot_svg
def slot_svg(slot, when, who): return _sv10(slot,when,who).replace('quantum electrodynamics','the weak force and the Higgs')
