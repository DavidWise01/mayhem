exec(open('/home/claude/mayhem/strong_pages.py',encoding='utf-8').read())
import json as _json, os as _os
S = []
_o=INK
INK = INK.replace("strong:['#200410','#ff3a6a']};","strong:['#200410','#ff3a6a'],nucleus:['#04161a','#3ad8c8']};")
INK = INK.replace("} else if(mode==='strong'){", "} else if(mode==='nucleus'){ g.globalAlpha=.2; for(let i=0;i<60;i++){ const x=(i*97.1)%k2.w, y=(i*61.7)%k2.h; g.fillStyle=i%2?'#3ad8c8':'#ffb03a'; g.beginPath(); g.arc(x,y,5,0,7); g.fill(); } } else if(mode==='strong'){",1)
assert INK!=_o and "mode==='nucleus'" in INK
ART = ART.replace("const P={strong:","const P={nucleus:['#3ad8c8','#04161a','#020a0c'],strong:")
ART = ART.replace("||kind==='strong'){","||kind==='strong'||kind==='nucleus'){")
assert "nucleus:['#3ad8c8'" in ART and "kind==='nucleus'" in ART
NUC=r"""const NUCL=(g,cam,c,A,s,t,seed)=>{ const n=Math.min(A,240), R0=s*Math.cbrt(n)*.22; for(let i=0;i<n;i++){ const a=i*2.399+(seed||0), b=Math.acos(1-2*((i+.5)/n)), r=R0*Math.cbrt((i+.5)/n); const p=[c[0]+r*Math.sin(b)*Math.cos(a+t*.2),c[1]+r*Math.sin(b)*Math.sin(a+t*.2),c[2]+r*Math.cos(b)]; dot(g,cam(p),Math.max(2,s*5),i%2?'#ff7a3a':'#9aa8b8'); } };
const SEMFJ=(A,Z)=>{ const N=A-Z; let d=0; if(A%2===0) d=(Z%2===0?1:-1)*11.18/Math.sqrt(A); return 15.75*A-17.8*Math.pow(A,2/3)-0.711*Z*(Z-1)/Math.pow(A,1/3)-23.7*(N-Z)*(N-Z)/A+d; };
const CURVE=(g,cam,x0,x1,z0,h,col,t)=>{ const P=[]; for(let A=4;A<=250;A+=2){ const Z=Math.round(A/(2+0.0154*Math.pow(A,2/3))); const b=SEMFJ(A,Z)/A; P.push(cam([x0+(A/250)*(x1-x0),0,z0+Math.max(0,b)/9*h])); } line(g,P,col||'#3ad8c8',3); };"""
def DN(mode, body, **kw):
    b0, b1 = body
    return D(mode, [b0, ARROW + NUC + b1], **kw)
B_='(blurb from the check)'

sp(n='01', slot=1, when=1911, who='in 1 · constant density', mode='nucleus', slug='nuclear-density', name='Every Nucleus Is Equally Dense', check='R.checkDensity()', zoom=1.35, blurb=B_,
   eli5="The middle of an atom, the nucleus, is a tight little ball of protons and neutrons. Here's a surprise: a small nucleus and a giant one are packed exactly as tightly as each other, like a small bag of marbles and a huge bag of marbles. And they're packed incredibly tight: a teaspoon of nucleus stuff would weigh as much as a mountain range! The page builds nuclei of different sizes and shows they're all equally dense.",
   grown="R = r₀A^⅓ with r₀ = 1.2 fm (electron scattering, Hofstadter, 1950s; Rutherford found the nucleus in 1911): ρ = 3/(4πr₀³) = 0.1382 fm⁻³, 2.31×10¹⁷ kg/m³, computed identical for A = 16, 56 and 208. A radius constant of 2.1 fm gives 0.0258 and is caught. The drawing builds three nuclei of growing size from packed nucleons, each with the same density reading.",
   draw=DN('nucleus',["",r"""
    [[16,-1.6],[56,-.2],[208,1.5]].forEach(([Am,x],i)=>{ NUCL(g,cam,[x,0,0],Am,.9+i*.05,t,i); mono(g,['oxygen-16','iron-56','lead-208'][i],cam([x-.35,0,-1.0]),A,13); mono(g,'0.1382 /fm³',cam([x-.3,0,-1.25]),B,12); });
    mono(g,'2.31×10¹⁷ kg/m³, the same in each',cam([-2.3,0,1.35]),'#3ad8c8',15);
    """+TL('ρ = 3/(4π r₀³) = 0.1382 nucleons/fm³ for every nucleus','three nuclei of very different size, all packed exactly as tightly')+r"""
    return 'three balls of packed orange and grey nucleons, small, medium and large, each labelled with the same density'; """]))

sp(n='02', slot=2, when=1935, who='in 2 · five terms', mode='nucleus', slug='binding-formula', name='A Nucleus in Five Terms', check='R.checkIron()', zoom=1.35, blurb=B_,
   eli5="How tightly is a nucleus held together? You can estimate it like a drop of liquid, with five simple ideas: every nucleon is glued to its neighbours; the ones on the surface have fewer neighbours; protons push each other apart electrically; nuclei like equal numbers of protons and neutrons; and they like things in pairs. Add those five up, and you get iron's binding within 1% of the measured value. The page builds the number from its five pieces.",
   grown="Semi-empirical mass formula (von Weizsäcker, 1935; Bethe and Bacher, 1936): B = a_VA − a_SA^⅔ − a_CZ(Z−1)/A^⅓ − a_A(N−Z)²/A ± δ, coefficients 15.75, 17.8, 0.711, 23.7, 11.18 MeV: Fe-56 gives 8.846 MeV per nucleon vs 8.790 measured. A volume term of 14 MeV gives 7.096 and is caught. The drawing stacks the five terms as 3D bars that add up to the total.",
   draw=DN('nucleus',["",r"""
    const Am=56,Z=26,N=30, T=[['volume',15.75*Am,'#3ad8c8'],['surface',-17.8*Math.pow(Am,2/3),'#ff7a3a'],['electric',-0.711*Z*(Z-1)/Math.pow(Am,1/3),'#ff4a6a'],['asymmetry',-23.7*(N-Z)*(N-Z)/Am,'#c89aff'],['pairing',11.18/Math.sqrt(Am),'#ffd06a']];
    let y=0; T.forEach(([l,v],i)=>{ const x=-2.1+i*.85, z0=y/900*2-1, z1=(y+v)/900*2-1; slab(g,cam,x-.2,x+.2,-.15,.15,Math.min(z0,z1),Math.max(z0,z1),T[i][2],.9); mono(g,l,cam([x-.3,0,-1.25]),A,12); y+=v; });
    line(g,[cam([-2.4,0,y/900*2-1]),cam([2.2,0,y/900*2-1])],'#ffffff',2); mono(g,'iron-56: 8.846 MeV per nucleon (measured 8.790)',cam([-2.3,0,1.35]),A,14);
    """+TL('SEMF: Fe-56 B/A = 8.846 MeV (measured 8.790)','five terms as stacked bars: volume up, surface, electric push and imbalance down, pairing a nudge')+r"""
    return 'five coloured bars stepping up and down like a waterfall chart, ending at a white line for iron’s binding'; """]))

sp(n='03', slot=3, when=1948, who='in 3 · the peak', mode='nucleus', slug='binding-peak-search', name='Why Iron Is at the Top', check='R.checkPeak()', zoom=1.35, blurb=B_,
   eli5="Use the five-piece recipe on every possible nucleus and ask: which one is glued the tightest per piece? The answer is iron and its neighbours. Small nuclei have too much surface; big ones have too many protons pushing each other apart. Iron sits right in the sweet spot. That's why stars can make energy by building nuclei up to iron, but not past it, and why there's so much iron in the universe. The page searches every nucleus and finds the top.",
   grown="Maximising B/A over all A ≤ 260 and Z: the formula's best is A = 58, Z = 26 (8.865 MeV); measured tightest per nucleon: nickel-62 (8.7945 MeV), then iron-58 and iron-56. Iron-group abundance peaks in stellar matter follow (Burbidge, Burbidge, Fowler and Hoyle, 1957). Dropping the asymmetry term sends the 'best' to A = 260 with Z = 2 and is caught. The drawing traces the curve of binding energy along the valley of stability, with the peak marked.",
   draw=DN('nucleus',["",r"""
    CURVE(g,cam,-2.3,2.3,-1.1,2.2,'#3ad8c8',t); const xp=-2.3+58/250*4.6, zp=-1.1+8.865/9*2.2; g.shadowColor='#ffd06a'; g.shadowBlur=24; BALL(g,cam([xp,0,zp]),10,'#ffd06a'); g.shadowBlur=0; mono(g,'A = 58, Z = 26: 8.865 MeV',cam([xp-.2,0,zp+.2]),'#ffd06a',14);
    mono(g,'mass number A →',cam([1.4,0,-1.3]),B,12); mono(g,'binding per nucleon ↑',cam([-2.3,0,1.35]),B,12);
    """+TL('the curve of binding energy peaks in the iron group','binding energy per nucleon along the valley of stability · the gold peak is iron')+r"""
    return 'a teal curve rising steeply and then sloping gently down, with a glowing gold point at its peak labelled iron'; """]))

sp(n='04', slot=4, when=1928, who='in 4 · the wall', mode='nucleus', slug='coulomb-wall', name='The Wall the Sun Climbs Through', check='R.checkBarrier()', zoom=1.35, blurb=B_,
   eli5="To fuse, two protons have to get really close, but they both have positive charge and push each other away, like two magnets the wrong way round. In the Sun's core, protons zip around hot, but not nearly hot enough to push through that wall, about 500 times too weak! By the old rules, the Sun shouldn't shine at all. It shines because of quantum tunnelling: once in a while, a proton slips through the wall. The page shows protons bouncing off the wall and the rare one slipping through.",
   grown="V = e²/(4πε₀r) = 1.440 MeV·fm / 2 fm = 0.720 MeV vs kT = 1.35 keV at 1.57×10⁷ K (532× short); fusion proceeds through the Gamow peak by tunnelling (Gamow 1928; Atkinson and Houtermans 1929; Bethe 1939). Protons 20 fm apart see 0.072 MeV and is caught. The drawing sends protons at a Coulomb hill; most bounce back, one in a long while appears inside.",
   draw=DN('nucleus',["const r=R.lcg(4);",r"""
    const P=[]; for(let x=-2.3;x<=2.3;x+=.02){ const d=Math.abs(x); P.push(cam([x,0,-1+(d<.3?-.3:Math.min(1.8,.25/d))])); } line(g,P,'#ff7a3a',3);
    for(let j=0;j<5;j++){ const u=((t*.4+j*.2)%1), x=-2.2+u*1.6; const tun=(j===2&&((this.f/150)|0)%3===0); const xx=tun&&u>.5?(-.6+(u-.5)*1.2):x-(u>.5?(u-.5)*3.2:0); BALL(g,cam([xx,0,-.9+.12*j]),6,tun?'#ffd06a':'#9aa8b8'); }
    mono(g,'wall 0.720 MeV · proton energy kT = 1.35 keV',cam([-2.3,0,1.35]),A,15); mono(g,'532 times short: only tunnelling gets through',cam([-2.3,0,1.05]),B,13);
    """+TL('V = e²/(4πε₀ · 2 fm) = 0.720 MeV vs kT = 1.35 keV','protons rolling at the electric wall · most bounce back, a rare gold one tunnels through')+r"""
    return 'an orange hill of electric repulsion with grey protons rolling up and back, and a rare gold proton appearing on the far side'; """]))

sp(n='05', slot=5, when=1935, who='in 5 · the valley', mode='nucleus', slug='stability-valley-floor', name='The Valley Where Nuclei Live', check='R.checkValley()', zoom=1.35, blurb=B_,
   eli5="If you make a map of every nucleus, with protons along one side and neutrons along the other, the stable ones all lie in a narrow valley. Small nuclei have about the same number of each. Big ones need extra neutrons, which act like padding between the protons that push each other apart. Lead has 82 protons and 126 neutrons! Nuclei outside the valley fall apart, sliding down into it. The page draws the valley and rolls nuclei into it.",
   grown="Minimising the SEMF over Z at fixed A: Z₀ = A/(2 + (a_C/2a_A)A^⅔) ≈ A/(2 + 0.0154A^⅔); A = 208 → Z₀ = 81.87 vs lead-208's 82 (N = 126). Beta decay (shelf XVII page 5) moves nuclei along constant A toward the floor. With no neutron excess the formula gives Z = 104 for A = 208 and is caught. The drawing plots the valley floor in the (N, Z) plane with the energy rising on either side.",
   draw=DN('nucleus',["",r"""
    for(let i=-6;i<=6;i++){ const P=[]; for(let A=4;A<=240;A+=4){ const Z0=A/(2+0.0154*Math.pow(A,2/3)), Z=Z0+i*4, N=A-Z; if(Z<0||N<0) continue; P.push(cam([-2.2+N/150*3.6,0,-1.1+Z/100*2.2+.0*i])); } line(g,P,i===0?'#ffd06a':'rgba(58,216,200,'+(0.6-Math.abs(i)*.08).toFixed(2)+')',i===0?3.5:1.2); }
    const u=(t*.3)%1, Ab=208, Z0=Ab/(2+0.0154*Math.pow(Ab,2/3)), Zs=Z0+12*(1-u); BALL(g,cam([-2.2+(Ab-Zs)/150*3.6,0,-1.1+Zs/100*2.2]),8,'#ff7a3a');
    mono(g,'A = 208: valley at Z = 81.87 · lead has 82',cam([-2.3,0,1.35]),A,15); mono(g,'neutrons N →',cam([1.4,0,-1.3]),B,12);
    """+TL('Z₀ = A/(2 + 0.0154A^⅔): 81.87 for A = 208','the valley of stability in the neutron–proton plane · a nucleus slides down into it by beta decay')+r"""
    return 'a gold line curving across a plane of protons against neutrons with fainter parallel lines either side, an orange nucleus sliding onto the gold line'; """]))

sp(n='06', slot=6, when=1949, who='in 6 · magic numbers', mode='nucleus', slug='magic-numbers', name='Where the Simple Model Breaks', check='R.checkMagic()', zoom=1.35, blurb=B_,
   eli5="Some nuclei are extra stable, like the noble gases are for atoms. They have special 'magic' numbers of protons or neutrons: 2, 8, 20, 28, 50, 82, 126. Can a simple model explain them? Put nucleons on shelves like electrons in an atom, and you get 2, 8, 20, and then 40, 70, 112: right for the first three, then wrong! The fix was a strong link between each nucleon's spin and its motion, which shifts the shelves to the real magic numbers. The page compares the two lists, honest about where the simple one fails.",
   grown="3D harmonic oscillator shells: degeneracy (N+1)(N+2), cumulative 2, 8, 20, 40, 70, 112; observed magic numbers 2, 8, 20, 28, 50, 82, 126. A strong spin–orbit coupling splits the j = l + ½ level down into the shell below (Maria Goeppert Mayer and Hans Jensen, 1949; Nobel 1963). Nucleons without spin (one per state) agree only at 20 and are caught. The drawing stacks oscillator shells beside the real magic levels, the mismatch shown in red.",
   draw=DN('nucleus',["",r"""
    const H=[2,8,20,40,70,112], M=[2,8,20,28,50,82,126], Y=v=>-1.1+v/130*2.4; H.forEach(v=>{ line(g,[cam([-1.8,0,Y(v)]),cam([-.4,0,Y(v)])],M.includes(v)?'#7aff9a':'#ff5a5a',3); mono(g,String(v),cam([-2.15,0,Y(v)]),M.includes(v)?'#7aff9a':'#ff7a7a',13); }); M.forEach(v=>{ line(g,[cam([.4,0,Y(v)]),cam([1.8,0,Y(v)])],'#ffd06a',3); mono(g,String(v),cam([1.9,0,Y(v)]),'#ffd06a',13); });
    mono(g,'oscillator',cam([-1.6,0,1.45]),A,13); mono(g,'nature',cam([.8,0,1.45]),A,13); mono(g,'agree at 2, 8, 20 · then spin–orbit is needed',cam([-2.3,0,-1.35]),B,13);
    """+TL('oscillator 2, 8, 20, 40 … vs magic 2, 8, 20, 28, 50, 82, 126','left: the simple shells (green where right, red where wrong) · right: the real magic numbers')+r"""
    return 'two ladders of levels, the left one green for its first three rungs then red, the right one gold for the real magic numbers'; """]))

sp(n='07', slot=7, when=1939, who='CENTRE · the curve', mode='nucleus', slug='curve-of-binding', name='The Centre: Two Roads to Iron', check='R.checkCentre()', zoom=1.3, blurb=B_,
   eli5="This is the middle. Picture the binding-energy curve as a hill with iron at the top. Nuclei want to climb up toward iron, because higher on the hill means more tightly held, and the climb releases energy. From the left side, small nuclei climb by sticking together: that's fusion, what powers the Sun. From the right side, big nuclei climb by splitting in half: that's fission, what powers nuclear reactors. Split one uranium nucleus and you release about a hundred million times more energy than burning one molecule of fuel! Both roads lead to iron. The page shows a uranium nucleus splitting and both halves climbing the curve.",
   grown="SEMF: U-236 (B/A = 7.641 MeV) → 2 × Pd-118 (8.436 MeV) releases Q = 187.7 MeV (measured average for U-235 + n about 200 MeV, most as the fragments' kinetic energy). Fission discovered by Hahn and Strassmann, explained by Meitner and Frisch (1938 and 1939); the liquid-drop theory by Bohr and Wheeler (1939). Splitting U-238 gives 183.7 MeV and is caught. The drawing splits a large nucleus into two that rise up the curve, with the light side's fusion arrow climbing the other way.",
   draw=DN('nucleus',["",r"""
    CURVE(g,cam,-2.3,2.3,-1.1,2.2,'#3ad8c8',t); const u=(t*.25)%1, xU=-2.3+236/250*4.6, zU=-1.1+7.641/9*2.2, xP=-2.3+118/250*4.6, zP=-1.1+8.436/9*2.2;
    if(u<.4) NUCL(g,cam,[xU,0,zU+.35],120,.6,t,1); else { const k=(u-.4)/.6; NUCL(g,cam,[xU+(xP-xU)*k,.2,zU+.35+(zP-zU)*k],60,.5,t,2); NUCL(g,cam,[xU+(xP-xU)*k,-.2,zU+.35+(zP-zU)*k],60,.5,t,3); }
    ARROW(g,cam,[-2.2,0,-1.0],[.5,0,1.4],'#ffd06a',3); mono(g,'fusion →',cam([-2.2,0,-.3]),'#ffd06a',13); mono(g,'← fission: 187.7 MeV per split',cam([.3,0,.85]),A,14);
    """+TL('U-236 → 2 Pd-118: Q = 187.7 MeV from the curve','the binding curve: a heavy nucleus splits and both halves climb toward iron · fusion climbs from the left')+r"""
    return 'a teal binding curve with a large ball of nucleons on its right splitting into two smaller balls that move up toward the peak, and a gold arrow climbing from the left'; """]))

sp(n='08', slot=8, when=1942, who='out 1 · a kilogram of uranium', mode='nucleus', slug='kilogram-of-uranium', name='A Kilogram, Fully Split', check='R.checkUranium()', zoom=1.35, blurb=B_,
   eli5="Each uranium nucleus that splits releases a burst of energy. A kilogram of uranium has an enormous number of nuclei, so if every one split, the energy would equal about twenty thousand tonnes of explosive, or about two and a half thousand tonnes of coal burned. That's why a small amount of nuclear fuel can power a city for a long time. The page compares a lump of uranium with a mountain of coal.",
   grown="E = (200 MeV)(1 kg / 235 u) = 8.21×10¹³ J = 19.6 kt TNT (4.184×10¹² J/kt) ≈ 2488 t of coal at 33 MJ/kg. First sustained chain reaction: Chicago Pile-1, Fermi, 1942. At 20 MeV per fission it would be 2.0 kt, caught. The drawing sets a small glowing uranium cube beside a heap of coal of the same energy.",
   draw=DN('nucleus',["",r"""
    g.shadowColor='#7aff9a'; g.shadowBlur=24; slab(g,cam,-1.9,-1.6,-.15,.15,-1,-.7,'#7aff9a',.95); g.shadowBlur=0; mono(g,'1 kg U-235',cam([-2.1,0,-.5]),A,13);
    for(let i=0;i<220;i++){ const a=i*2.399, r=Math.sqrt(i)*.06, h=Math.max(0,1.2-r*1.3); dot(g,cam([1+r*Math.cos(a)*.8,r*Math.sin(a)*.4,-1+h*((i*.37)%1)]),3,'#3a3a3a'); }
    mono(g,'≈ 2488 tonnes of coal',cam([.6,0,.5]),A,13); mono(g,'8.21×10¹³ J = 19.6 kilotons of TNT',cam([-2.3,0,1.35]),A,15);
    """+TL('1 kg U-235 fully fissioned: 8.21×10¹³ J = 19.6 kt','a small glowing cube of uranium beside a mountain of coal holding the same energy')+r"""
    return 'a small glowing green cube beside a large heap of dark coal'; """]))

sp(n='09', slot=9, when=1952, who='out 2 · D–T fusion', mode='nucleus', slug='deuterium-tritium', name='The Fusion Reactors Chase', check='R.checkDT()', zoom=1.35, blurb=B_,
   eli5="Fusion reactors try to copy the Sun, but with the easiest reaction there is: two heavy kinds of hydrogen, deuterium and tritium, squeezed together to make helium and a fast neutron. Weigh everything before and after: afterwards it's a tiny bit lighter, and that missing weight became energy, more per piece than splitting uranium. The trouble is getting it hot enough, over a hundred million degrees. The page fuses the pair and shows the missing mass.",
   grown="Q = (m_D + m_T − m_He4 − m_n)c² = 0.018883 u × 931.494 MeV/u = 17.589 MeV (14.1 MeV to the neutron, 3.5 MeV to the alpha); per nucleon 3.52 MeV, 4.2 times fission's. First man-made D–T release: Ivy Mike (1952); controlled ignition at NIF (2022). Using hydrogen's mass for deuterium makes Q hugely negative and is caught. The drawing brings D and T together, out comes an alpha and a fast neutron, and a balance tips by the lost mass.",
   draw=DN('nucleus',["",r"""
    const u=(t*.35)%1; if(u<.5){ const d=(1-u*2)*1.2; NUCL(g,cam,[-d-.1,0,0],2,.8,t,1); NUCL(g,cam,[d+.1,0,0],3,.8,t,2); mono(g,'D',cam([-d-.2,0,.3]),A,14); mono(g,'T',cam([d,0,.3]),A,14); }
    else { const k=(u-.5)*2; NUCL(g,cam,[-k*.6,0,.2],4,.8,t,3); BALL(g,cam([k*2,0,-.2]),6,'#9aa8b8'); mono(g,'⁴He',cam([-k*.6-.1,0,.5]),A,14); mono(g,'n, 14.1 MeV',cam([k*2-.2,0,-.45]),A,13); }
    mono(g,'mass lost: 0.018883 u → 17.589 MeV',cam([-2.3,0,1.35]),'#ffd06a',15);
    """+TL('D + T → ⁴He + n: Q = 17.589 MeV','deuterium and tritium merge; a helium nucleus and a fast neutron fly out, lighter than what went in')+r"""
    return 'two small clusters of nucleons merging, then a four-nucleon cluster and a single grey neutron flying apart'; """]))

sp(n='10', slot=10, when=1939, who='out 3 · the Sun’s fuel', mode='nucleus', slug='sun-mass-loss', name='Four Million Tonnes a Second', check='R.checkSun()', zoom=1.35, blurb=B_,
   eli5="The Sun turns hydrogen into helium. Four hydrogen atoms weigh a bit more than one helium atom, less than one percent more, and that little bit of missing weight becomes sunlight. To shine as bright as it does, the Sun turns about four million tonnes of itself into light every single second, by burning around six hundred million tonnes of hydrogen. And it's so huge that it can keep doing this for billions of years. The page shows the Sun shrinking, very slightly, as it shines.",
   grown="4·m(¹H) − m(⁴He) = 0.0287 u = 0.71% of the input: Q = 26.73 MeV per helium (shelf XVII page 10 counted its neutrinos); dm/dt = L/c² = 4.26 million tonnes a second, hydrogen burned 598 million tonnes a second (Bethe, 1939, the pp chain and CNO cycle). A luminosity ten times low gives 0.426 Mt/s and is caught. The drawing shows the Sun streaming light while a counter tallies the mass it loses.",
   draw=DN('nucleus',["",r"""
    g.shadowColor='#ffd06a'; g.shadowBlur=60; BALL(g,cam([-.6,0,0]),70,'#ffd06a'); g.shadowBlur=0; for(let i=0;i<24;i++){ const a=i*.2618+t*.1, u=((t*.5+i*.04)%1); dot(g,cam([-.6+(.8+u*1.8)*Math.cos(a),0,(.8+u*1.8)*Math.sin(a)]),2.5,'rgba(255,240,180,.8)'); }
    const sec=Math.floor(this.f/60); mono(g,'mass turned to light: '+(4.26*(sec%1000)).toFixed(2)+' million tonnes',cam([-2.3,0,1.35]),A,14); mono(g,'4 H weigh 0.71% more than 1 He · 26.73 MeV each',cam([-2.3,0,-1.35]),B,13);
    """+TL('dm/dt = L/c²: 4.26 million tonnes a second','the Sun shining, losing 4.26 million tonnes of mass every second · counter: seconds since the page opened')+r"""
    return 'a glowing golden Sun with light streaming outward and a counter of mass lost climbing'; """]))

sp(n='11', slot=11, when=1949, who='out 4 · carbon dating', mode='nucleus', slug='carbon-clock', name='A Clock Inside Every Living Thing', check='R.checkCarbon()', zoom=1.35, blurb=B_,
   eli5="Living things breathe and eat carbon, and a tiny bit of it is a special kind, carbon-14, that slowly falls apart. While something is alive it keeps topping up. When it dies, the topping-up stops and the carbon-14 starts running out, half of it every 5,730 years. So measure how much is left in an old bone or a piece of wood, and you know how long ago it died! After 10,000 years, about 30% is left. The page runs the clock on a bone.",
   grown="N/N₀ = (½)^(t/T½), T½ = 5730 yr: after 10,000 yr, 29.8% remains. Willard Libby, 1949 (Nobel 1960); calibrated against tree rings since. A half-life of 573 years leaves almost nothing and is caught. The drawing decays a cloud of carbon-14 atoms one by one beside the exponential curve.",
   draw=DN('nucleus',["const r=R.lcg(11); const C=[]; for(let i=0;i<200;i++) C.push([r()*1.4-.7,r()*1.4-.7,r()*1.4-.7,r()]);",r"""
    const yrs=((this.f*40)%20000), left=Math.pow(.5,yrs/5730); for(const c of C){ const alive=c[3]<left; dot(g,cam([c[0]-1.2,c[1],c[2]]),3,alive?'#7aff9a':'rgba(150,150,150,.4)'); }
    const P=[]; for(let y=0;y<=20000;y+=200) P.push(cam([.4+y/20000*1.9,0,-1+Math.pow(.5,y/5730)*2])); line(g,P,'#ffd06a',3); dot(g,cam([.4+yrs/20000*1.9,0,-1+left*2]),6,'#ffffff');
    mono(g,(yrs|0)+' years: '+(left*100).toFixed(1)+'% left',cam([-2.3,0,1.35]),A,15); mono(g,'10000 years: 29.8%',cam([.4,0,-1.3]),B,13);
    """+TL('(½)^(t/5730): 29.8% left after 10,000 years','carbon-14 atoms (green) dying away one by one · gold: the halving curve')+r"""
    return 'a cloud of green dots turning grey one by one beside a gold curve halving again and again'; """]))

sp(n='12', slot=12, when=1972, who='out 5 · Oklo', mode='nucleus', slug='natural-reactor-gabon', name='The Reactor Nature Built', check='R.checkOklo()', zoom=1.35, blurb=B_,
   eli5="Nuclear reactors need uranium that's rich in a special kind, uranium-235. Today natural uranium has too little, so we have to enrich it. But uranium-235 falls apart faster than the common kind, so long ago there was more of it. Two billion years ago, natural uranium was rich enough to run a reactor all by itself! And in Gabon, in Africa, it did: groundwater soaked into a uranium deposit and it started chain-reacting, on and off, for hundreds of thousands of years. Scientists found its leftovers in 1972. The page winds the clock back.",
   grown="Today U-235/U = 0.72%; with T½ = 7.04×10⁸ yr (U-235) and 4.468×10⁹ yr (U-238), 2×10⁹ years ago it was 3.67% (light-water reactors use about 3–5%). Oklo, Gabon: discovered 1972 from a U-235 deficit in ore; pulsed with water moderation for a few hundred thousand years. Going back only 2 million years gives 0.72% and is caught. The drawing winds a time slider back while the U-235 fraction climbs past reactor grade.",
   draw=DN('nucleus',["",r"""
    const ago=((t*.15)%1)*2.4e9, l5=Math.LN2/7.04e8, l8=Math.LN2/4.468e9, r5=.0072*Math.exp(l5*ago), r8=(1-.0072)*Math.exp(l8*ago), p=r5/(r5+r8)*100;
    slab(g,cam,-.3,.3,-.2,.2,-1,-1+p/5*2,p>3?'#7aff9a':'#3ad8c8',.9); line(g,[cam([-.6,0,-1+3/5*2]),cam([.6,0,-1+3/5*2])],'#ffd06a',2); mono(g,'reactor grade ~3%',cam([.65,0,-1+3/5*2]),'#ffd06a',12);
    mono(g,(ago/1e9).toFixed(2)+' billion years ago: U-235 = '+p.toFixed(2)+'%',cam([-2.3,0,1.35]),A,15); if(p>3){ for(let i=0;i<8;i++) dot(g,cam([(i-4)*.08,0,-1+p/5*2+.1+.1*Math.sin(t*5+i)]),3,'#7aff9a'); }
    """+TL('2×10⁹ years ago natural uranium was 3.67% U-235','winding back time, the U-235 share (bar) climbs past reactor grade (gold) · Oklo, Gabon')+r"""
    return 'a bar rising as a time readout winds back billions of years, turning green and sparking as it passes a gold reactor-grade line'; """]))

sp(n='13', slot=13, when=1939, who='out 6 · the limit', mode='nucleus', slug='fission-limit', name='The End of the Periodic Table', check='R.checkLimit()', zoom=1.35, blurb=B_,
   eli5="How big can a nucleus get? Each proton pushes on every other proton, and that push grows faster than the glue holding them. Past a certain size, a nucleus would split itself in two straight away, like a wobbly water drop breaking. The simple drop model says that happens around 125 protons. The heaviest element ever made has 118, and it only lasts a split second, held together a bit longer by the magic-number shelves. The page swells a nucleus until it wobbles and splits.",
   grown="Liquid-drop fissility: spontaneous fission when Z²/A ≳ 2a_S/a_C = 50.1; with A ≈ 2.5Z, Z ≈ 125 (Bohr and Wheeler, 1939). Oganesson-294 (Z = 118, Dubna 2002/2006) lives under a millisecond; shell corrections (page 6) predict an 'island of stability' near Z = 114–126, N = 184 (AMBER: liquid-drop estimate). With A = Z the limit falls to 50 and is caught. The drawing grows a nucleus that stretches into a peanut and splits.",
   draw=DN('nucleus',["",r"""
    const u=(t*.25)%1, st=Math.min(1,u*1.4); if(u<.75){ const n=140; for(let i=0;i<n;i++){ const a=i*2.399, b=Math.acos(1-2*((i+.5)/n)), r=.7*Math.cbrt((i+.5)/n); const z=r*Math.cos(b)*(1+st*.8), x=r*Math.sin(b)*Math.cos(a)*(1-st*.3*Math.cos(b)*Math.cos(b)); dot(g,cam([x,r*Math.sin(b)*Math.sin(a),z]),4,i%2?'#ff7a3a':'#9aa8b8'); } }
    else { const k=(u-.75)*4; NUCL(g,cam,[0,0,.5+k*.6],70,.6,t,1); NUCL(g,cam,[0,0,-.5-k*.6],70,.6,t,2); }
    mono(g,'Z²/A > 50.1: about Z = 125 (liquid drop)',cam([-2.3,0,1.35]),A,15); mono(g,'heaviest made: 118 · AMBER',cam([-2.3,0,-1.35]),'#ffb03a',13);
    """+TL('Z²/A > 2a_S/a_C = 50.1 → Z ≈ 125','a swollen nucleus stretches into a peanut and splits on its own · AMBER: liquid-drop')+r"""
    return 'a ball of nucleons stretching into a peanut shape and splitting into two balls'; """]))

sp(n='14', slot=None, when=None, who='the critic of all', mode='nucleus', slug='critic-of-the-nucleus', name='The Critic of All Thirteen, and the Ledger', check='R.checkAll(U)', zoom=1.3, blurb=B_,
   eli5="The grumpy judge checks all thirteen: twelve solid, one rough estimate that says so. It throws out three ideas. 'Fusing iron gives energy': no, iron is at the top of the hill, so pushing it further costs energy, and that's what makes giant stars collapse. 'Bigger nuclei are squashed tighter': no, all nuclei are equally dense. And 'gravity holds the nucleus together': gravity is far, far too weak, unimaginably weaker than the strong force. Then it re-checks every page ever built here.",
   grown="Critic: re-runs the 13 checks; written stamps (AMBER 13; LIT the rest); claims tested by the pages' functions: accepted 'the iron group is the most tightly bound' (page 3 re-run) and 'the Sun loses about four million tonnes a second'; rejected 'fusing iron releases energy' (Te-112 is less bound per nucleon than Fe-56, computed), 'bigger nuclei are denser', 'gravity holds the nucleus' (computed ratio). A critic with tests off passes all five and is caught. Its blurb is its own printed output. Then a blind colony rejected and the cumulative ledger below. The drawing lays the 13 tiles out 6 | 1 | 6.",
   draw=D('nucleus',["const res=R.lastAll||R.CHECKS.map(()=>({ok:true})); const CRT=R.CRITIC; const CLM=R.CLAIMS.map(([t,f])=>[t,!!f()]);",r"""
    for(let i=0;i<13;i++){ const side=i<6?0:(i===6?1:2), x=side===0?-2.3+i*.32:(side===1?0:.4+(i-7)*.32), st=CRT[i][0], hh=st==='LIT'?.6:.4; slab(g,cam,x-.13,x+.13,-.13,.13,0,side===1?.9:hh,st==='LIT'?'#7aff9a':'#ffb03a',.95); mono(g,String(i+1),cam([x-.05,0,(side===1?.9:hh)+.15]),A,12); }
    mono(g,'past iron, fusion costs energy',cam([.2,-.4,1.0]),'#ff7a7a',14);
    const k=Math.floor((this.f%500)/100); CLM.forEach(([tx,ok],i)=>{ if(i<=k){ g.font='15px "Courier New",monospace'; g.fillStyle=ok?'#7aff9a':'#ff7a7a'; g.fillText((ok?'✓ accept  ':'✗ reject  ')+tx,k2.w*.06,k2.h*(.66+i*.05)); } });
    txt(g,'the critic: 12 LIT · 1 AMBER · 0 DEAD · 3 false claims rejected',[k2.w*.07,k2.h*.12],A,20); mono(g,'strongest: the curve and its peak · weakest: the liquid-drop fission limit',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#7aff9a':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'thirteen tiles laid out six, one, six, all green but one, above five claims marked accepted or rejected · the ledger of every batch is below'; """], pitch='.6'))

_bp='/home/claude/mayhem/nuclear_blurbs.json'
if _os.path.exists(_bp):
    _bl=_json.load(open(_bp,encoding='utf-8'))
    for s in S:
        if s['n'] in _bl: s['blurb']=_bl[s['n']]
for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
_sv12=slot_svg
def slot_svg(slot, when, who): return _sv12(slot,when,who).replace('the strong force','the nucleus')
