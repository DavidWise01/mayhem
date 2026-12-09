import json
S=json.load(open('planck.json'))
css=r'''#plancktone{margin:28px 0 16px;padding:32px 34px 26px;color:#2a2420;font-family:"Josefin Sans","Futura",sans-serif;background-color:#f7efd9;background-image:radial-gradient(ellipse at 90% 10%,rgba(107,45,92,.12),transparent 40%),radial-gradient(ellipse at 10% 90%,rgba(47,127,127,.12),transparent 40%);border:3px solid #6b2d5c;border-radius:34px 6px 34px 6px;box-shadow:0 0 0 7px #e0b030,0 0 0 10px #6b2d5c,0 0 0 20px #f7efd9,0 0 0 24px #2f7f7f,0 12px 40px rgba(0,0,0,.35)}
#plancktone h2{margin:0 0 10px;text-align:center;font:600 52px/1.04 "Poiret One","Josefin Sans","Futura",sans-serif;color:#6b2d5c;text-shadow:1px 1px 0 #e0b030}
#plancktone .eli5{background:#fffaf0;color:#2a2420;background:#fffaf0;border:3px solid #2f7f7f;border-radius:26px 4px 26px 4px;box-shadow:inset 0 0 0 5px #f7efd9,inset 0 0 0 7px #e0b030;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#plancktone .eli5 b{color:#c4572e}
#plancktone .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#plancktone .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#plancktone a.s{display:block;text-decoration:none;color:#2a2420;background:#fffaf0;border:3px solid #2a2420;border-radius:6px;box-shadow:0 0 0 3px #c4572e;transition:transform .15s}
#plancktone a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #c4572e}
#plancktone a.s.vt{box-shadow:0 0 0 3px #c4572e}
#plancktone a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a2420;display:block;pointer-events:none;background:#c4572e}
#plancktone a.s div{padding:4px 8px;font:700 12px/1.3 "Josefin Sans","Futura",sans-serif}#plancktone a.s small{display:block;color:#c4572e;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#plancktone .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a2420;padding:0 4px;border:1px solid #2a2420}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='plancktone'; box.setAttribute('aria-label','Planck, lengths and times: thirteen Jugendstil panels, from natural units, the black body and the cosmic background to your body in Planck units, the smallest length, an evaporating black hole and quanta in a box, plus quanta shared at random and the ledger');
    box.innerHTML='<h2>Planck: Lengths and Times</h2><div class="eli5"><b>Like you\\'re five:</b> Max Planck asked a big question: does nature have its own ruler and its own clock? He mixed three numbers that never change (how strong gravity is, the size of the tiniest chunk of energy, and the speed of light) and got the smallest length and the shortest time there could be. These thirteen pages check his ideas: why a hot oven does not blast out endless blue light, why hot things glow redder or bluer, the glow left over from the young universe, the Sun as a glowing ball, where tiny-thing physics meets black-hole physics, the numbers Planck himself worked out in 1899, how tall you are and how long your heartbeat is in his units, the invisible glow of your own body, the smallest thing anyone could ever see, black holes that slowly glow away, and an electron trapped in a box. Each page looks like a poster from 1900 with a little tune made of its numbers. On the fourteenth, energy passed around at random settles into a pattern nobody planned, then every page this world has ever built is re-checked.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('infernoleaf')||document.getElementById('newtonfolio')||document.getElementById('babbageplate'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#c4572e'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_PLANCK={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+47 · 2026-12-05 · PLANCK, LENGTHS AND TIMES (appended; nothing above edited). Asked for as "how about plank and his lengths and times", with "somantic" read as somatic: two bodily pages. Style in the subject's own manner: GERMAN JUGENDSTIL c. 1900 with a music staff (Planck the pianist); each page's motif sets its headline digits as notes. Block id checked unique.
     01 units from three constants (exponents solved; 2e-7 to the standard values), 02 the ultraviolet catastrophe (π⁴/15, σ exact), 03 Wien's peak (2.897771955e-3 m·K), 04 the quantised oscillator (Metropolis vs Planck), 05 the cosmic background (160.2 GHz, 410.7 /cm³),
     06 the Sun as a black body (3.828e26 W, 1,361 W/m²), 07 where the quantum meets gravity (√2 ℓP), 08 Planck's own numbers (1899 units within 2%), 09 your body in Planck units (1.08e35 ℓP, heartbeat 1.59e43 tP), 10 your body's glow (9.47 µm, 140 W), 11 the smallest length (2 ℓP), 12 a black hole evaporates (M³), 13 quanta in a box (1:4:9:16:25);
     14 quanta shared at random (Einstein solid: distance 0.030, 0.026, 0.031 vs control 0.85), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +586 re-proved, -531 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''











s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-planck"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-planck">\n'+css+'\n</style>\n<script id="eris-planck-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "planck_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Planck, lengths and times (Jugendstil with a music staff)\n- 13 canvases on Max Planck: natural units from G, hbar and c by dimensional analysis, the ultraviolet catastrophe and Stefan-Boltzmann, Wien peak, the quantised oscillator, the cosmic background, the Sun as a black body, Compton meets Schwarzschild, Planck 1899 units from his own constants, the human body in Planck units, the human body thermal glow, the smallest measurable length, black hole evaporation, an electron in a box; plus one (01-14), each on an original Jugendstil panel drawn on load with a digit motif; page 14 is an Einstein solid relaxing to the exponential law against a no-trade control and carries the cumulative ledger (586 claims, 531 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
