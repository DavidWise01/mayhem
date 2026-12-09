import json
S=json.load(open('horizon.json'))
css=r'''#bhorizon{margin:28px 0 16px;padding:32px 34px 26px;color:#1a0e2a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f1e8fb;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #6a2ab5;border-radius:4px;box-shadow:0 0 0 6px #120420,0 0 0 9px #6a2ab5,0 0 0 18px #f1e8fb,0 0 0 21px #120420,0 12px 40px rgba(0,0,0,.45)}
#bhorizon h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#1a0e2a;text-shadow:2px 2px 0 rgba(106,42,181,.35)}
#bhorizon .eli5{background:#fdfaff;color:#1a0e2a;background:#fdfaff;border:3px solid #120420;border-radius:2px;box-shadow:inset 0 0 0 5px #f1e8fb,inset 0 0 0 7px #6a2ab5;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#bhorizon .eli5 b{color:#120420}
#bhorizon .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#6a2ab5}
#bhorizon .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#bhorizon .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#bhorizon a.s{display:block;text-decoration:none;color:#1a0e2a;background:#fdfaff;border:3px solid #1a0e2a;border-radius:6px;box-shadow:0 0 0 3px #120420;transition:transform .15s}
#bhorizon a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #120420}
#bhorizon a.s.vt{box-shadow:0 0 0 3px #120420}
#bhorizon a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #1a0e2a;display:block;pointer-events:none;background:#120420}
#bhorizon a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#bhorizon a.s small{display:block;color:#120420;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#bhorizon .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1a0e2a;padding:0 4px;border:1px solid #1a0e2a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='bhorizon'; box.setAttribute('aria-label','Cellular Warfare IX: Horizon, six in, the Planck-mass black hole at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare IX · Horizon</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · event-horizon violet and accretion gold</p><div class="eli5"><b>Like you\\'re five:</b> A black hole is something squashed so small that not even light can get out. Six pages lead in: how small you would have to squash the Sun (3 kilometres!), why escape speed becomes light speed, where quantum fuzziness meets black-hole size, why the biggest black holes are thinner than water, how long they live, and why their secret count is just their skin area. In the middle: the tiniest black hole, one Planck mass, where every measurement turns into a plain number made of pi. Six pages lead out: it holds only 18 bits, every black hole glows with waves 16 times its own size, how bright they glow, why looking too closely makes a black hole, the one that would be popping today, and the real photo of one. The grumpy judge marks them all, and says the middle page is the shakiest.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#120420'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('planckfoundations')||document.getElementById('element119')||document.getElementById('fastwalk'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_HORIZON={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+75 · 2026-12-07 · CELLULAR WARFARE IX, HORIZON (appended; nothing above edited). "expand on the black hole page": the Planck-mass hole (r_s = 2 l_P, quantum size 1 l_P) grown into its own batch. Form 6 | 1 | 6 + critic.
     in: r_s (Sun 2.95 km, Earth 8.87 mm), escape = c, crossing at 0.707 m_P, density = water at 1.36e8 suns, lifetime 5120 pi G^2 M^3/(hbar c^4) (AMBER), S = A/4 l_P^2;
     centre: the Planck-mass hole in Planck units: r 2, size 1, T 1/8pi, life 5120pi, S 4pi, P 1/15360pi (AMBER: semiclassics least trusted there);
     out: 18.13 bits, lambda_peak/r_s = 15.90 for every mass, Hawking power, sqrt2 l_P probe limit (AMBER), the hole ending today 1.73e11 kg 0.26 fm (AMBER), Sgr A* shadow 53.3 vs EHT 51.8 +- 2.3 uas;
     14 the critic: 9 LIT, 4 AMBER, 0 DEAD; rejects "every hole denser than lead", "Hawking radiation detected", "Planck length proves space grainy"; a blind colony rejected, and the CUMULATIVE LEDGER, now 908 re-proved, 876 faults caught, 0 unresolved (Chrome). Every page LIT; colour bands on.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-horizon"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-horizon">\n'+css+'\n</style>\n<script id="eris-horizon-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "horizon_2026_12_07": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-07 · Cellular Warfare IX: Horizon, the black-hole page expanded, form 6 | 1 | 6 + critic (event-horizon violet, accretion gold)\n- in: Schwarzschild radius, escape speed c, quantum-size/horizon crossing, density falling as 1/M^2, evaporation time, entropy as area; centre: the Planck-mass black hole in Planck units (2, 1, 1/8pi, 5120pi, 4pi); out: 18 bits, glow wavelength = 15.9 radii for every mass, Hawking power, the measurement limit sqrt2 l_P, the primordial hole ending today, the Sgr A* shadow vs EHT.\n- 14: a critic of all 13 (9 LIT, 4 AMBER, 0 DEAD; the centre named weakest; three false claims rejected), a blind colony rejected, and the cumulative ledger 908/876/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
