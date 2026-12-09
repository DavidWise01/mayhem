exec(open('/home/claude/mayhem/chemwar_pages.py',encoding='utf-8').read())
INK = INK.replace("flask:['#0f3a6a','#3a9ae0'],litmus:['#d86aa8','#ffd6ec']};","flask:['#0f3a6a','#3a9ae0'],litmus:['#d86aa8','#ffd6ec'],sulfur:['#d8b400','#fff59a'],verdigris:['#0c4a46','#2fae96']};")
INK = INK.replace("} else if(mode==='flask'){", "} else if(mode==='sulfur'){ g.globalAlpha=.22; g.strokeStyle='#8a6a00'; g.lineWidth=1.5; for(let i=0;i<22;i++){ const x=(i*157)%k2.w, y=(i*89)%k2.h, s=18+(i%4)*10; g.beginPath(); for(let k=0;k<8;k++){ const a=k*.785; g.lineTo(x+s*Math.cos(a),y+s*Math.sin(a)); } g.closePath(); g.stroke(); } } else if(mode==='verdigris'){ g.globalAlpha=.18; for(let i=0;i<60;i++){ g.fillStyle=['#7ae8c8','#1a6a5a','#c8f0e0'][i%3]; g.beginPath(); g.arc((i*131.7)%k2.w,(i*77.3)%k2.h,4+(i%6)*5,0,7); g.fill(); } } else if(mode==='flask'){")
S = []
SLOTS = list(range(1,14))
TOK = ['(1|1)','(1|2)','(1|3)','(1|4)','(1|5)','(1|6)','(1|7)','[1|8]','ΔG','pH','E','√m','K']
CPK.update({'Na':'#a85aff','Mg':'#8aff3a','Al':'#c8c8d8','Si':'#e8c88a','P':'#ff8a1a','S':'#ffe83a','Cl':'#3ad84a','Ar':'#c58aff','Fe':'#c8622a','Pb':'#5a5a6a','I':'#7a3aa0'})
def T(m): return ('#3a2a00','#a8321a') if m=='sulfur' else (('#3a0a2a','#5a1a8a') if m=='litmus' else ('#eafff8','#ffe08a'))
BALL = BALL.replace('const CPKJ='+str({k:v for k,v in CPK.items() if k in ['H','He','Li','Be','B','C','N','O','F','Ne','Cl']}).replace("'",'"'), 'const CPKJ='+str(CPK).replace("'",'"'))
assert '"Na"' in BALL

sp(n='01', slot=1, when=1918, who='(1|1) sodium', mode='verdigris', slug='salt-lattice', name='Sodium: Hand It Over and Lock the Cube', check='R.checkSodium()', zoom=1.3,
   blurb="(1|1) · one past neon, sodium gives its electron to chlorine and the ions lock into a cube. Summed over the whole crystal (Madelung constant 1.74756), Born–Landé gives 755 kJ/mol (measured 787; AMBER for the simple repulsion): why salt melts only at 801 °C.",
   eli5="Sodium has one extra electron it doesn't want, and chlorine is one short. So sodium just hands it over! Now sodium is positive and chlorine is negative, and opposites pull together. Billions of them stack into a perfect cube pattern, each one surrounded by six of the other kind, like a checkerboard in 3D. That's table salt, and the pull is so strong you need 801 degrees to melt it. The page adds up all the pulls and pushes in the whole crystal.",
   grown="U = N_A M e²/(4πε₀ r₀)(1 − 1/n), M = 1.74756 (rock salt), r₀ = 2.814 Å, Born exponent n = 8: 755 kJ/mol; Born–Haber experiment 787 (4% gap from the crude repulsion term: AMBER as physics, LIT as arithmetic). Born and Landé, 1918. With M = 1 (one neighbour only) it falls to 432 and is caught. The drawing turns a 4 × 4 × 4 rock-salt cube.",
   draw=D('verdigris',["",r"""
    const P=[]; for(let i=0;i<4;i++) for(let j=0;j<4;j++) for(let k=0;k<4;k++) P.push([(i-1.5)*.55,(j-1.5)*.55,(k-1.5)*.55,(i+j+k)%2]); const Q=P.map(q=>[cam(q),q[3]]); Q.sort((a,b)=>b[0][2]-a[0][2]);
    for(let i=0;i<4;i++) for(let j=0;j<4;j++){ line(g,[cam([(i-1.5)*.55,(j-1.5)*.55,-.825]),cam([(i-1.5)*.55,(j-1.5)*.55,.825])],'#9ad8c8',1.5,.5); line(g,[cam([-.825,(i-1.5)*.55,(j-1.5)*.55]),cam([.825,(i-1.5)*.55,(j-1.5)*.55])],'#9ad8c8',1.5,.5); }
    for(const [p,c] of Q) BALL(g,p,c?15:9,c?CPKJ.Cl:CPKJ.Na);
    """+TL('NaCl lattice energy 755 kJ/mol (measured 787)','violet Na⁺, green Cl⁻ · each surrounded by six of the other · Madelung 1.74756')+r"""
    return 'a rock-salt cube of sodium (violet) and chloride (green) ions turning in 3D'; """]))

sp(n='02', slot=2, when=1808, who='(1|2) magnesium', mode='verdigris', slug='magnesium-flare', name='Magnesium: The White Flare', check='R.checkMagnesium()', zoom=1.35,
   blurb="(1|2) · two past neon, magnesium gives both to oxygen: 601.6 kJ per mole of MgO, 24.75 kJ per gram of metal, so hot and white it lights flares and burns even in carbon dioxide.",
   eli5="Magnesium has 2 electrons it would love to give away, and oxygen wants exactly 2. When magnesium burns, it hands them over so fast it glows blinding white, brighter than almost anything. That's how old camera flashes and emergency flares worked. It's so hungry for oxygen it can even pull the oxygen out of carbon dioxide and keep burning! One gram gives about 25 units of energy. The page burns a ribbon of it.",
   grown="ΔH_f(MgO) = −601.6 kJ/mol; per gram Mg = 601.6/24.305 = 24.75 kJ/g. 2Mg + CO₂ → 2MgO + C is also exothermic (−810 kJ). Davy isolated magnesium in 1808. Counting per mole of O₂ doubles it to 49.5 and is caught. The drawing burns a magnesium ribbon from one end, white flame and sparks.",
   draw=D('verdigris',["const r=R.lcg(12); let sp=[];",r"""
    const b=(this.f%500)/500, x0=-2+b*4; slab(g,cam,x0,2,-.08,.08,-.02,.02,'#c8d8c8',.95); for(let i=0;i<6;i++) sp.push({x:x0,y:0,z:0,vx:(r()-.5)*.08,vy:(r()-.5)*.08,vz:r()*.08,l:0}); sp=sp.filter(s=>{ s.x+=s.vx; s.y+=s.vy; s.z+=s.vz; s.vz-=.002; return ++s.l<40; });
    g.shadowColor='#ffffff'; g.shadowBlur=60; BALL(g,cam([x0,0,0]),26+6*Math.sin(this.f),'#ffffff'); g.shadowBlur=0; for(const s of sp) dot(g,cam([s.x,s.y,s.z]),3,'#fff8d0');
    slab(g,cam,-2,x0,-.1,.1,-.03,.03,'#f0f0f0',.6);
    """+TL('Mg burns: 24.75 kJ per gram','2Mg + O₂ → 2MgO · white enough for flares · burns even in CO₂')+r"""
    return 'a magnesium ribbon burning from one end with a blinding white flame and sparks, leaving white oxide behind'; """]))

sp(n='03', slot=3, when=1893, who='(1|3) aluminium', mode='verdigris', slug='thermite', name='Aluminium: Robbing Iron of Its Oxygen', check='R.checkAluminium()', zoom=1.35,
   blurb="(1|3) · aluminium wants oxygen more than iron does: 2Al + Fe₂O₃ → Al₂O₃ + 2Fe gives −1675.7 − (−824.2) = −851.5 kJ (Goldschmidt, 1893), enough to melt the iron it frees: it welds railway track.",
   eli5="Rust is iron that's been grabbed by oxygen. But aluminium wants oxygen even more than iron does! Mix aluminium powder with rust and light it, and the aluminium steals the oxygen right off the iron. It gets so hot that the freed iron comes out as glowing melted metal, which railway workers pour between rails to weld them together. The page works out the heat from how much each side loves oxygen.",
   grown="Hess: ΔH = ΔH_f(Al₂O₃) − ΔH_f(Fe₂O₃) = −1675.7 − (−824.2) = −851.5 kJ per mole of reaction; enough to raise the products above iron's melting point (1,538 °C). Hans Goldschmidt patented the aluminothermic process in 1893. Flipping the sign of iron oxide's formation heat gives −2499.9 and is caught. The drawing pours white-hot iron from a crucible into a rail gap.",
   draw=D('verdigris',["const r=R.lcg(13); let dr=[];",r"""
    slab(g,cam,-2,-.15,-.15,.15,-1,-.7,'#6a6a7a',.95); slab(g,cam,.15,2,-.15,.15,-1,-.7,'#6a6a7a',.95); fill(g,[cam([-.4,-.4,.6]),cam([.4,-.4,.6]),cam([.25,-.25,.1]),cam([-.25,-.25,.1])],'#4a3a2a',.95);
    if(r()<.8) dr.push({z:.1,y:-.2,v:0}); dr=dr.filter(d=>{ d.v+=.004; d.z-=d.v; return d.z>-.95; }); g.shadowColor='#ffb03a'; g.shadowBlur=24; for(const d of dr) BALL(g,cam([0,d.y,d.z]),6,'#ffd06a'); slab(g,cam,-.15,.15,-.15,.15,-1,-.7,'#ffa03a',.9); g.shadowBlur=0;
    """+TL('2Al + Fe₂O₃ → Al₂O₃ + 2Fe · −851.5 kJ','aluminium takes the oxygen; the freed iron runs white-hot into the gap between two rails')+r"""
    return 'white-hot iron dripping from a crucible into the gap between two rails, freed by aluminium taking its oxygen'; """]))

sp(n='04', slot=4, when=1954, who='(1|4) silicon', mode='sulfur', slug='silicon-open-cage', name='Silicon: The Open Cage, 34% Full', check='R.checkSilicon()', zoom=1.35,
   blurb="(1|4) · four bonds like carbon: each atom at the centre of a tetrahedron of four others (the diamond lattice). Touching spheres there fill only π√3/16 = 34.01% of space, against 74.05% for the tightest packing: an open cage, the chip and the solar cell.",
   eli5="Silicon is carbon's big cousin: it also holds 4 hands. Each silicon atom holds hands with 4 others pointing to the corners of a little pyramid, and they build a crystal full of open space, only about a third full! If you packed balls as tightly as possible, like oranges at the shop, you'd fill three quarters. That open cage is just right for letting light knock electrons loose, so silicon makes computer chips and solar panels. The page builds the cage.",
   grown="Diamond cubic: 8 atoms per cubic cell of side a, touching distance a√3/4, so packing fraction 8·(4/3)π(a√3/8)³/a³ = π√3/16 = 0.3401; FCC/HCP: π/(3√2) = 0.7405, caught. Band gap 1.12 eV at 300 K; the first practical silicon solar cell was 1954 (Bell Labs). The drawing turns a diamond-cubic cell with its tetrahedral bonds.",
   draw=D('sulfur',["const B=[[0,0,0],[0,2,2],[2,0,2],[2,2,0],[1,1,1],[1,3,3],[3,1,3],[3,3,1]]; const AT=[]; for(const [x,y,z] of B) for(const o of [[0,0,0],[4,0,0],[0,4,0],[0,0,4],[4,4,0],[4,0,4],[0,4,4],[4,4,4]]){ const p=[x+o[0],y+o[1],z+o[2]]; if(p.every(c=>c<=4)&&!AT.some(q=>q+''===p+'')) AT.push(p); }",r"""
    const s=.42, P=AT.map(p=>p.map(c=>(c-2)*s)); for(let i=0;i<P.length;i++) for(let j=i+1;j<P.length;j++){ const d=Math.hypot(...AT[i].map((c,k)=>c-AT[j][k])); if(Math.abs(d-Math.sqrt(3))<.01) line(g,[cam(P[i]),cam(P[j])],'#5a3a00',4); }
    const Q=P.map(p=>cam(p)).sort((a,b)=>b[2]-a[2]); for(const p of Q) BALL(g,p,12,CPKJ.Si);
    """+TL('diamond lattice: π√3/16 = 34.01% full','four bonds each, at tetrahedral angles · tightest packing would be 74.05%')+r"""
    return 'a diamond-cubic cell of silicon atoms with their four tetrahedral bonds, mostly empty space'; """]))

sp(n='05', slot=5, when=1929, who='(1|5) phosphorus', mode='sulfur', slug='atp-your-weight', name='Phosphorus: Your Weight in ATP Every Day', check='R.checkPhosphorus()', zoom=1.35,
   blurb="(1|5) · phosphorus holds the cell's energy cheque, ATP; its last phosphate bond releases about 30.5 kJ/mol. A 2,000-kcal day with about half captured means 137 mol, 70 kg of ATP made and spent per day, about your own weight (AMBER: the half is approximate).",
   eli5="Every cell in your body runs on tiny batteries called ATP, and each one has a little tail of three phosphorus groups. When the cell needs energy, it snaps off the last one, like spending a coin. Then it recharges the battery and spends it again, over and over. In one day you make and spend about your own body weight in ATP, even though you only have a few spoonfuls at any moment! The page counts how many coins a day of food buys.",
   grown="ΔG°' (ATP → ADP + Pᵢ) ≈ −30.5 kJ/mol (in cells nearer −50; AMBER). 2,000 kcal = 8,368 kJ; with ~50% capture: 137 mol × 507.18 g/mol ≈ 70 kg/day. ATP was discovered in 1929 (Lohmann; Fiske and Subbarow). Reading kcal as kJ gives 17 kg and is caught. The drawing spins an ATP spine of three phosphates, snapping and re-joining the last, with a daily counter.",
   draw=D('sulfur',["",r"""
    const b=(this.f%240)/240, off=b<.5?b*1.2:(1-b)*1.2; MOL(g,cam,[['N',[-2,0,0]],['C',[-1.6,.3,0]],['O',[-1.2,0,0]],['P',[-.6,0,0]],['O',[-.6,.5,0]],['P',[0,0,0]],['O',[0,.5,0]],['P',[.6+off,0,0]],['O',[.6+off,.5,0]],['O',[.6+off,-.5,0]]],[[0,1],[1,2],[2,3],[3,4,2],[3,5],[5,6,2],[5,7],[7,8,2],[7,9]]);
    if(off>.3){ g.shadowColor='#ff8a1a'; g.shadowBlur=30; dot(g,cam([.4+off/2,0,0]),10+off*20,'rgba(255,200,80,.5)'); g.shadowBlur=0; }
    const kg=((this.f%1440)/1440*70).toFixed(1);
    """+TL("ATP turned over today: '+kg+' of ~70 kg",'orange: phosphorus · the last phosphate snaps off (30.5 kJ/mol) and is put back, all day long')+r"""
    return 'an ATP chain of three phosphates whose last one snaps off with a flash of energy and is put back again'; """]))

sp(n='06', slot=6, when=1859, who='(1|6) sulfur', mode='sulfur', slug='twelve-volt-battery', name='Sulfur: Six Cells Make Twelve Volts', check='R.checkSulfur()', zoom=1.35,
   blurb="(1|6) · sulfur rides in sulfate and runs the car battery: Pb + PbO₂ + 2H₂SO₄ → 2PbSO₄ + 2H₂O, +1.685 V at one plate and −0.356 V at the other, 2.041 V a cell; six in series give 12.25 V, the \"12-volt\" battery (Planté, 1859).",
   eli5="Open a car's bonnet and there's a battery full of sulfuric acid and lead plates. Inside each little compartment, the acid pulls electrons off one plate and pushes them onto the other, making about 2 volts. A car battery has six compartments in a row, and 6 times 2 is 12, so it's a 12-volt battery! When the car starts, both plates slowly turn into lead sulfate; driving recharges them. The page lines up the six cells and adds the volts.",
   grown="Positive plate PbO₂ + SO₄²⁻ + 4H⁺ + 2e⁻ → PbSO₄ + 2H₂O, E° = +1.685 V; negative plate Pb + SO₄²⁻ → PbSO₄ + 2e⁻, E° = −0.356 V; cell 2.041 V; 6 cells 12.25 V (nominal 12.6 at full charge with concentrated acid). Gaston Planté, 1859. Five cells give 10.21 V and are caught. The drawing builds six translucent cells with plates, and a voltage stack climbing in 2.04 V steps.",
   draw=D('sulfur',["",r"""
    const k=Math.floor((this.f%420)/60); for(let i=0;i<6;i++){ const x=-2+i*.72; slab(g,cam,x,x+.6,-.5,.5,0,1,'rgba(255,240,150,.35)',.5); slab(g,cam,x+.12,x+.18,-.4,.4,.05,.9,'#5a5a6a',.95); slab(g,cam,x+.42,x+.48,-.4,.4,.05,.9,'#8a3a1a',.95); if(i<=k){ g.shadowColor='#ffe83a'; g.shadowBlur=18; dot(g,cam([x+.3,0,1.15]),8,'#ffe83a'); g.shadowBlur=0; } }
    const V=(Math.min(k+1,6)*2.041).toFixed(2);
    """+TL("cells in series: '+Math.min(k+1,6)+' → '+V+' V",'grey: lead (−0.356 V) · rust: lead dioxide (+1.685 V) · 2.041 V a cell, 12.25 V for six')+r"""
    return 'six battery cells with lead and lead-dioxide plates lighting up one by one, the voltage climbing to 12.25'; """]))

sp(n='07', slot=7, when=1834, who='(1|7) chlorine', mode='verdigris', slug='chlorine-by-the-amp-hour', name='Chlorine: Counted in Electrons', check='R.checkChlorine()', zoom=1.35,
   blurb="(1|7) · one short of argon, chlorine is made by pulling electrons out of salt water: 2Cl⁻ → Cl₂ + 2e⁻, so one amp-hour (0.0373 mol of electrons) makes 1.323 g of chlorine (Faraday, 1834).",
   eli5="Salt water is full of chloride, which is chlorine that grabbed an extra electron. Put two wires in and switch on electricity, and the positive wire pulls those extra electrons back out. Two chlorides that lose their electrons pair up as chlorine gas, bubbling off the wire. Count the electrons that flow and you know exactly how much chlorine you made: one amp for one hour makes 1.3 grams. That's how the chlorine for swimming pools is made. The page counts electrons into grams.",
   grown="Faraday's law: m = (Q/F)·(M/z): Q = 3,600 C, F = 96,485.33 C/mol, z = 2 e⁻ per Cl₂, M = 70.906 g/mol → 1.323 g per A·h. Michael Faraday's laws of electrolysis, 1834. Taking one electron per Cl₂ doubles it to 2.646 g and is caught. The drawing runs a cell: electrons travel the wire, chloride ions give theirs up at the anode and leave as green bubbles.",
   draw=D('verdigris',["const r=R.lcg(17); let bub=[], el=0;",r"""
    slab(g,cam,-1.6,1.6,-.7,.7,-.8,.4,'rgba(180,230,255,.3)',.5); slab(g,cam,-1.1,-.95,-.1,.1,-.6,1.0,'#c8c8d8',.95); slab(g,cam,.95,1.1,-.1,.1,-.6,1.0,'#5a5a6a',.95); line(g,[cam([-1.02,0,1.0]),cam([-1.02,0,1.4]),cam([1.02,0,1.4]),cam([1.02,0,1.0])],'#ffe08a',3);
    el=(el+.01)%1; for(let i=0;i<5;i++){ const u=(el+i/5)%1; dot(g,cam([-1.02+u*2.04,0,1.4]),5,'#ffe08a'); }
    if(r()<.3) bub.push({x:-1.02+(r()-.5)*.2,y:(r()-.5)*.4,z:-.5}); bub=bub.filter(b=>(b.z+=.02)<.4); for(const b of bub) BALL(g,cam([b.x,b.y,b.z]),6,CPKJ.Cl);
    const g_=((this.f%1200)/1200*1.323).toFixed(3);
    """+TL("1 A for 1 h → '+g_+' g of chlorine (of 1.323)",'gold: electrons in the wire · 2 Cl⁻ give up 2 e⁻ at the anode and leave as Cl₂ (green)')+r"""
    return 'an electrolysis cell: electrons run round the wire while green chlorine bubbles rise from the left electrode'; """]))

sp(n='08', slot=8, when=1894, who='[1|8] argon, the closure', mode='verdigris', slug='third-shell', name='Argon [1|8]: The Same War, One Row Down', check='R.checkArgon()', zoom=1.35,
   blurb="[1|8] · the third shell closes at 18, so sodium to argon sit 1, 2, 3, 4, 3, 2, 1, 0 electrons from the nearest closure (10 or 18): exactly their usual valences, the same 1-2-3-4-3-2-1-0 as the row above, which is why the table is a table.",
   eli5="Remember the row from lithium to neon, where each element needed 1, 2, 3, 4, 3, 2, 1, 0 electrons? Here's the next row, sodium to argon, and look: it's the exact same pattern! Sodium is like lithium, chlorine is like fluorine, argon is like neon, sitting out the war. That repeating pattern is why the periodic table has rows and columns at all. The page draws both rows as towers, one behind the other, so you can see them match.",
   grown="Distance to nearest closed shell (10, 18) for Z = 11…18: 1, 2, 3, 4, 3, 2, 1, 0; period 2 (closures 2, 10) gives the same sequence for Z = 3…10. Argon (1894) was the first noble gas found. Putting the closure at 20 gives 1, 2, 3, 4, 5, 4, 3, 2 and is caught. The drawing raises period 2 and period 3 as two rows of towers.",
   draw=D('verdigris',["const E2=['Li','Be','B','C','N','O','F','Ne'], E3=['Na','Mg','Al','Si','P','S','Cl','Ar'], ND=[1,2,3,4,3,2,1,0], TK=['(1|1)','(1|2)','(1|3)','(1|4)','(1|5)','(1|6)','(1|7)','[1|8]'];",r"""
    for(const [row,y,lab] of [[E2,.6,0],[E3,-.4,1]]) for(let i=0;i<8;i++){ const x=-1.9+i*.54, h=.05+ND[i]*.32; slab(g,cam,x-.18,x+.18,y-.18,y+.18,0,h,CPKJ[row[i]]||'#c8c8d8',.95); BALL(g,cam([x,y,h+.18]),ND[i]?7:13,ND[i]?'#ffffff':'#ffd06a'); mono(g,row[i],cam([x-.1,y,h+.42]),A,12); if(lab) mono(g,TK[i],cam([x-.2,y-.5,0]),B,12); }
    """+TL('Na → Ar: 1, 2, 3, 4, 3, 2, 1, 0','back row: Li → Ne (closures 2, 10) · front row: Na → Ar (closures 10, 18) · the same war')+r"""
    return 'two rows of eight towers, period 2 behind and period 3 in front, with the same heights: the pattern that makes the periodic table'; """]))

sp(n='09', slot=9, when=1876, who='ΔG Gibbs', mode='sulfur', slug='gibbs-ice', name='Gibbs: Energy Against Disorder', check='R.checkGibbs()', zoom=1.35,
   blurb="A change goes by itself when ΔG = ΔH − TΔS < 0. Melting ice costs ΔH = 6.01 kJ/mol but gains ΔS = 22.0 J/(mol·K), so they cancel at 273.2 K: at −10 °C ΔG = +224 J (stays ice), at +10 °C −216 J (melts).",
   eli5="Every change in the world is a tug of war between two teams. One team is energy: things like to settle down into low-energy, tidy states, like ice. The other team is messiness: things like to spread out and get jumbled, like water. When it's cold, the energy team wins and water freezes. When it's warm, the messiness team wins and ice melts. At exactly 0 °C it's a tie! The page draws the two teams as lines crossing at the melting point.",
   grown="J. Willard Gibbs, 1876. ΔG(T) = ΔH − TΔS with ΔH_fus = 6,010 J/mol, ΔS_fus = 22.0 J/(mol·K): zero at 273.2 K, +224 J at 263 K, −216 J at 283 K. Flipping the sign of ΔS puts melting at −273.2 K and is caught. The drawing plots ΔH and TΔS against temperature in 3D, with an ice cube melting where they cross.",
   draw=D('sulfur',["",r"""
    const T0=233+(this.f%480)/480*80, sc=1/4000, xT=t_=>-2+(t_-233)/80*4; line(g,[cam([-2,0,6010*sc]),cam([2,0,6010*sc])],'#a8321a',5); line(g,[cam([-2,0,233*22*sc]),cam([2,0,313*22*sc])],'#1a6ae8',5);
    line(g,[cam([xT(273.2),0,0]),cam([xT(273.2),0,2])],'#3a2a00',2,.6); dot(g,cam([xT(T0),0,T0*22*sc]),8,'#1a6ae8');
    const m=Math.max(0,Math.min(1,(T0-268)/10)); slab(g,cam,xT(T0)-.25,xT(T0)+.25,.5,1,0,.5*(1-m)+.05,m<1?'rgba(200,240,255,.8)':'rgba(90,170,255,.6)',.85);
    """+TL("T = '+(T0-273.15).toFixed(0)+' °C · ΔG = '+(6010-T0*22).toFixed(0)+' J/mol","red: ΔH (energy to melt) · blue: TΔS (disorder gained) · they cross at 0 °C")+r"""
    return 'the melting energy (red) and the disorder term (blue) plotted against temperature, crossing at 0 °C where an ice cube melts'; """]))

sp(n='10', slot=10, when=1909, who='pH', mode='litmus', slug='vinegar-half-fights', name='pH: A Weak Acid Only Half-Fights', check='R.checkAcid()', zoom=1.35,
   blurb="Acetic acid gives up its proton only partly (Kₐ = 10^−4.76): 0.1 mol/L gives [H⁺] = 1.31 mmol/L, pH 2.88, not the 1.00 of a strong acid that surrenders every proton: only 1.3% of its molecules fight.",
   eli5="An acid is a molecule that throws a tiny hydrogen piece (a proton) into the water. Strong acids throw every single one. But vinegar is a weak acid: out of every hundred vinegar molecules, only about one throws its proton; the rest hold on. That's why vinegar is safe on chips but strong acids burn. The pH number counts how many protons are loose: vinegar comes out 2.88, a strong acid of the same strength would be 1. The page draws 100 molecules and shows which ones let go.",
   grown="x²/(C − x) = Kₐ, Kₐ = 1.74×10⁻⁵, C = 0.1 M → x = 1.31×10⁻³, pH 2.88, 1.3% dissociated. Sørensen introduced pH in 1909. Treating acetic acid as strong gives pH 1.00 and is caught. The drawing stands 100 acetic-acid molecules in a 10 × 10 block; about one in seventy-seven at any moment has thrown its proton (gold), the rest hold on.",
   draw=D('litmus',["const r=R.lcg(10);",r"""
    for(let i=0;i<100;i++){ const x=(i%10-4.5)*.38, y=(Math.floor(i/10)-4.5)*.38, off=((i*37+Math.floor(this.f/30))%77)===0; BALL(g,cam([x,y,.1]),8,'#404048'); if(off) BALL(g,cam([x+.12,y,.5+.1*Math.sin(this.f*.2)]),6,'#ffd06a'); else BALL(g,cam([x+.12,y,.2]),5,'#f4f4f4'); }
    """+TL('0.1 M vinegar: pH 2.88, not 1.00','100 molecules: gold = a proton thrown loose (about 1.3%) · white = still held')+r"""
    return 'a block of a hundred acetic-acid molecules, about one in seventy-seven letting its proton go at any moment'; """]))

sp(n='11', slot=11, when=1889, who='E Nernst', mode='verdigris', slug='nernst-supplies', name='Nernst: A Battery Fades as Supplies Run Down', check='R.checkNernst()', zoom=1.35,
   blurb="A zinc–copper cell gives 1.10 V with equal concentrations; with copper ions 100 times richer (Q = 0.01), E = E° − (RT/nF) ln Q with n = 2 gives 1.159 V: a battery pushes harder while its enemy is well supplied and fades as supplies run down.",
   eli5="A battery is a little war between two metals: zinc wants to give away electrons and copper wants to take them. The push is strongest when there's lots of copper waiting to grab electrons and little zinc left over. As the battery runs, copper gets used up and zinc builds up, and the push gets weaker and weaker until the battery is flat. The page shows the voltage sliding down as the supplies change.",
   grown="E = E° − (RT/nF) ln([Zn²⁺]/[Cu²⁺]); E° = 1.10 V, n = 2, T = 298.15 K; Q = 0.01 → 1.159 V; Q = 1 → 1.100; Q = 100 → 1.041. Walther Nernst, 1889. With n = 1 the slope doubles (1.218 V at Q = 0.01) and is caught. The drawing slides Q from 0.001 to 1,000 and plots the voltage as a 3D ribbon with two beakers whose colours fade.",
   draw=D('verdigris',["",r"""
    const u=(this.f%600)/600, lq=-3+u*6, E=1.10-(8.314*298.15/(2*96485))*Math.log(Math.pow(10,lq)); const P=[]; for(let l=-3;l<=3;l+=.1) P.push(cam([-2+(l+3)/6*4,0,(1.10-(8.314*298.15/(2*96485))*Math.log(Math.pow(10,l))-1)*8])); line(g,P,'#ffe08a',5); dot(g,cam([-2+u*4,0,(E-1)*8]),10,'#ffffff');
    slab(g,cam,-2.2,-1.5,.6,1.2,-1,-.2,'rgba(160,190,200,'+(.2+u*.6).toFixed(2)+')',.8); slab(g,cam,1.5,2.2,.6,1.2,-1,-.2,'rgba(40,120,255,'+(.8-u*.6).toFixed(2)+')',.8);
    """+TL("Q = 10^'+lq.toFixed(1)+' → E = '+E.toFixed(3)+' V","left beaker: zinc ions build up · right: copper ions run down · 1.159 V at Q = 0.01, 1.10 at 1")+r"""
    return 'a Nernst voltage ribbon sliding from 1.19 to 1.01 volts as the zinc beaker fills and the copper beaker empties'; """]))

sp(n='12', slot=12, when=1848, who='√m Graham', mode='verdigris', slug='graham-escape', name='Graham: The Light Escape First', check='R.checkGraham()', zoom=1.35,
   blurb="At one temperature every molecule carries the same average kinetic energy, so speed goes as 1/√mass: hydrogen (2.016) leaks through a pinhole 3.98× faster than oxygen (32.00). Isotopes were separated this way, and hydrogen balloons go flat overnight.",
   eli5="Gas molecules zoom around and bump into walls. At the same temperature, they all have the same amount of 'oomph', so the light ones zoom much faster than heavy ones, like a ping-pong ball versus a bowling ball hit equally hard. Hydrogen is 16 times lighter than oxygen, so it goes 4 times faster and escapes through tiny holes 4 times quicker. That's why hydrogen balloons go flat faster. The page races both gases out of a box through a hole.",
   grown="½mv² equal ⇒ v ∝ m^(−1/2); rate(H₂)/rate(O₂) = √(32.00/2.016) = 3.98. Thomas Graham, 1848. Gaseous diffusion of UF₆ separated ²³⁵U from ²³⁸U (rate ratio 1.0043). Using 1/m instead gives 15.87 and is caught. The drawing races white hydrogens and red oxygens in a box with a pinhole, counting escapes.",
   draw=D('verdigris',["const r=R.lcg(12); let G=[...Array(60)].map((_,i)=>({h:i%2===0,x:r()*1.6-.8,y:r()*1.6-.8,z:r()*1.6-.8,vx:r()-.5,vy:r()-.5,vz:r()-.5})); let out=[0,0];",r"""
    for(const m of G){ const s=m.h?.06:.015; m.x+=m.vx*s; m.y+=m.vy*s; m.z+=m.vz*s; for(const k of ['x','y','z']) if(Math.abs(m[k])>.8){ if(k==='x'&&m.x>.8&&Math.abs(m.y)<.25&&Math.abs(m.z)<.25){ out[m.h?0:1]++; m.x=-.7; } else m['v'+k]*=-1; } }
    if(this.f%1800===0) out=[0,0];
    for(const [a,b] of [[[-.8,-.8,-.8],[.8,-.8,-.8]],[[-.8,.8,-.8],[.8,.8,-.8]],[[-.8,-.8,.8],[.8,-.8,.8]],[[-.8,.8,.8],[.8,.8,.8]],[[-.8,-.8,-.8],[-.8,.8,-.8]],[[.8,-.8,-.8],[.8,.8,-.8]],[[-.8,-.8,.8],[-.8,.8,.8]],[[.8,-.8,.8],[.8,.8,.8]],[[-.8,-.8,-.8],[-.8,-.8,.8]],[[.8,-.8,-.8],[.8,-.8,.8]],[[-.8,.8,-.8],[-.8,.8,.8]],[[.8,.8,-.8],[.8,.8,.8]]]) line(g,[cam(a),cam(b)],'#bfeee0',2,.7);
    fill(g,[cam([.8,-.25,-.25]),cam([.8,.25,-.25]),cam([.8,.25,.25]),cam([.8,-.25,.25])],'#ffe08a',.5); for(const m of G) BALL(g,cam([m.x,m.y,m.z]),m.h?5:9,m.h?'#f4f4f4':'#e8302a');
    """+TL("escaped: H₂ '+out[0]+' · O₂ '+out[1]+(out[1]?' · ratio '+(out[0]/out[1]).toFixed(1):'')+'","speed ∝ 1/√mass · hydrogen escapes √(32/2) = 3.98× faster than oxygen")+r"""
    return 'hydrogen (white) and oxygen (red) bouncing in a box; the light hydrogens find the gold pinhole about four times as often'; """]))

sp(n='13', slot=13, when=1864, who='K equilibrium', mode='litmus', slug='equilibrium-truce', name='Equilibrium: The War Ends in a Truce', check='R.checkEquilibrium()', zoom=1.35,
   blurb="H₂ + I₂ ⇌ 2HI with K = [HI]²/[H₂][I₂] = 50: from 1 mol/L of each, fighting stops at [HI] = 1.559 and [H₂] = [I₂] = 0.220. Not a victory but a truce, forward and backward running at the same rate (Guldberg & Waage, 1864).",
   eli5="Some reactions never fully finish. Hydrogen and iodine join to make hydrogen iodide, but hydrogen iodide also keeps splitting back apart. At first the joining wins. But as more hydrogen iodide builds up, more of it splits, until joining and splitting happen at exactly the same speed. Then the amounts stop changing, even though molecules are still swapping every second! It's a truce, not a victory. The page runs the reaction until the bars stop moving.",
   grown="Mass action: K = [HI]²/([H₂][I₂]) = 50 (near 450 °C); x from 2x/(1 − x) = √50 → x = 0.7795, [HI] = 1.559, [H₂] = [I₂] = 0.2205, K back = 50.00. Cato Guldberg and Peter Waage, 1864. Leaving [HI] unsquared gives [HI] = 1.923 (K back 2,500) and is caught. The drawing runs the kinetics forward and backward until the three bars settle.",
   draw=D('litmus',["",r"""
    const u=Math.min(1,(this.f%600)/400), x=.7795*(1-Math.exp(-u*5)), H=1-x, HI=2*x; const bar=(px,v,c,lab)=>{ slab(g,cam,px-.25,px+.25,-.25,.25,0,v*1.2,c,.95); mono(g,lab+' '+v.toFixed(3),cam([px-.3,0,v*1.2+.2]),A,13); };
    bar(-1.2,H,'#f4f4f4','H₂'); bar(0,H,'#7a3aa0','I₂'); bar(1.2,HI,'#d86aa8','HI'); const fw=H*H, bw=HI*HI/50; line(g,[cam([-1.8,.8,1.8]),cam([-1.8+fw*2,.8,1.8])],'#3a0a2a',6); line(g,[cam([-1.8,.8,1.6]),cam([-1.8+bw*2,.8,1.6])],'#5a1a8a',6);
    """+TL("K = '+(HI*HI/(H*H)).toFixed(1)+(u>=1?' · truce: K = 50':'')+'","bars: concentrations (mol/L) · upper line forward rate, lower line backward rate · they meet at equilibrium")+r"""
    return 'bars for hydrogen, iodine and hydrogen iodide settling as the forward and backward rate lines meet: the truce at K = 50'; """]))

sp(n='14', slot=None, when=None, who='all thirteen', mode='verdigris', slug='who-keeps-the-hydrogen', name='Who Keeps the Hydrogen: The Strongest Bond Wins, and the Ledger', check='R.checkAll(U)', zoom=1.35,
   blurb="24 hydrogens, 24 red fluorines, 24 blue chlorines on a 16 × 16 board for 800 turns. A free halogen may steal a bonded hydrogen only if its own bond is stronger (H–F 570 > H–Cl 432): red ends holding 96%. No stealing (control) 49%; equal bonds (second control) 49%. Then a blind colony, and the ledger.",
   eli5="Two armies want the same prize: hydrogen. Red is fluorine and blue is chlorine. When a halogen bumps into a free hydrogen, they hold hands. But if a red fluorine bumps into a hydrogen that blue chlorine is holding, fluorine can steal it, because fluorine's grip (570) is stronger than chlorine's (432). Blue can never steal back. Nobody tells red to win, but by the end red holds almost all the hydrogen! If stealing is switched off, or both grips are equal, it's a fifty-fifty split. Then, like always, the page re-checks every page this world has ever built.",
   grown="Rules: 16 × 16 torus; unbonded atoms random-walk; a hydrogen touching (side contact) a free halogen bonds; a free halogen touching a bonded hydrogen takes it iff its H–X bond energy exceeds the current partner's (H–F 570, H–Cl 432 kJ/mol), the loser freed. Seeds 70–81, 800 turns: red holds 96%; no exchange (control) 49%; equal bond energies (second control) 49%. This closes last turn's slots 14.1 (bond energy now in the rule) and 14.2 (red vs blue for the same hydrogen). With the energy rule off the result is 49% and is caught as blind. Then the thirteen checks, a blind colony rejected, and the cumulative ledger below. The drawing plays it live.",
   draw=D('verdigris',["let Sx=null, seed=70; const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));",r"""
    if(!Sx||Sx.turn>800){ Sx=R.contest(seed++,true,true); } if(this.f%2===0) Sx.step();
    const N=Sx.N, sz=.28; BRD(g,cam,N,sz,'#1a6a5a','#22786a'); const P=a=>cam([(a.x-N/2+.5)*sz,(a.y-N/2+.5)*sz,.15]);
    for(const a of Sx.A) if(a.e==='H'&&a.p&&Math.abs(a.x-a.p.x)+Math.abs(a.y-a.p.y)===1) line(g,[P(a),P(a.p)],a.p.s?'#5a9aff':'#ff6a5a',4);
    const L=Sx.A.slice().sort((x,y)=>P(y)[2]-P(x)[2]); for(const a of L) BALL(g,P(a),a.e==='H'?7:11,a.e==='H'?'#f4f4f4':(a.s?'#2a6ae8':'#e8402a'));
    txt(g,'turn '+Sx.turn+' · red fluorine holds '+(Sx.share()*100).toFixed(0)+'% of the bonded hydrogen · steals '+Sx.swaps,[k2.w*.07,k2.h*.12],A,19); mono(g,'H–F 570 beats H–Cl 432: red may steal, blue never can · over 12 games red ends with 96% (no stealing: 49%)',[k2.w*.07,k2.h*.19],B,13);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'#2fae96':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'a live contest: white hydrogens bonded to red fluorine or blue chlorine, with fluorine stealing hydrogen from chlorine because its bond is stronger · teal tiles: the thirteen pages, re-proved · the ledger of every batch is below'; """], pitch='.7'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
ART = ART.replace("const P={flask:","const P={sulfur:['#fff59a','#d8b400','#3a2a00'],verdigris:['#2fae96','#0c4a46','#06221f'],flask:")
ART = ART.replace("||kind==='flask'||kind==='litmus'){","||kind==='flask'||kind==='litmus'||kind==='sulfur'||kind==='verdigris'){")
assert "sulfur:['#fff59a'" in ART and "kind==='verdigris'" in ART

def slot_svg(slot, when, who):
    W=620; H=96; x0=30; x1=W-30; xs=lambda k: x0+(k-.5)/13*(x1-x0)
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="%s">'%(W,H,('the third shell (1|1) to [1|8] and five laws of the battlefield' if slot is None else who))]
    s.append('<rect x="%d" y="40" width="%d" height="22" fill="#0c4a46"/>'%(x0-6,x1-x0+12))
    for k in SLOTS:
        x=xs(k); on=(slot is None) or (k==slot); br=TOK[k-1].startswith('[')
        s.append('<text x="%.1f" y="57" font-size="%d" font-family="Courier New,monospace" font-weight="700" text-anchor="middle" fill="%s">%s</text>'%(x,14 if on else 11,'#ffd06a' if on else ('#ff9ad0' if br else '#cfeee6'),TOK[k-1]))
    if slot is not None: s.append('<text x="%d" y="88" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#3a2a00">%s</text>'%(W//2,who))
    else: s.append('<text x="%d" y="88" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#3a2a00">Na to Ar, the third shell (pink: [1|8], argon) · then ΔG pH E √m K, five laws of the battlefield</text>'%(W//2))
    s.append('</svg>'); return ''.join(s)
