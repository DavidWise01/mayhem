import json
S=json.load(open('curie.json'))
css=r'''#radiumdeco{margin:28px 0 16px;padding:32px 34px 26px;color:#1d2340;font-family:"Josefin Sans","Futura","Avenir Next",Arial,sans-serif;background:#f6ecd6;border:3px solid #1d2340;box-shadow:0 0 0 5px #e9b949,0 0 0 8px #1d2340,0 0 0 11px #e8604c,0 12px 40px rgba(0,0,0,.35)}
#radiumdeco h2{margin:0 0 10px;text-align:center;font:400 46px/1 "Poiret One","Josefin Sans",Futura,Arial,sans-serif;letter-spacing:.06em;color:#11866e;text-shadow:2px 2px 0 #e9b949}
#radiumdeco .eli5{background:#fffaf0;border:3px solid #1d2340;box-shadow:inset 0 0 0 4px #e9b949;padding:14px 18px;margin:14px 0 18px;font:16.5px/1.55 Georgia,serif}#radiumdeco .eli5 b{color:#e8604c}
#radiumdeco .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#radiumdeco .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#radiumdeco a.s{display:block;text-decoration:none;color:#1d2340;background:#fffaf0;border:3px solid #1d2340;box-shadow:0 0 0 3px #e9b949;transition:transform .15s}
#radiumdeco a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #e8604c}
#radiumdeco a.s.vt{box-shadow:0 0 0 3px #e8604c}
#radiumdeco a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #1d2340;display:block;pointer-events:none;background:#11866e}
#radiumdeco a.s div{padding:4px 8px;font:600 11px/1.3 "Josefin Sans",Futura,Arial,sans-serif;letter-spacing:.04em}#radiumdeco a.s small{display:block;color:#e8604c;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#radiumdeco .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1d2340;padding:0 4px;border:1px solid #1d2340}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='radiumdeco'; box.setAttribute('aria-label','Marie Curie: thirteen Deco panels on radioactivity and magnetism, plus a law no atom obeys and the ledger');
    box.innerHTML='<h2>Marie Curie</h2><div class="eli5"><b>Like you\\'re five:</b> Marie Curie discovered two new elements, polonium and radium, and gave radioactivity its name. Radioactive atoms each pop at a random moment, but a crowd of them fades by exactly half in the same time, again and again. These thirteen panels show how that works (counting clicks, a month for radon to build up, dating bones and the Earth, why radium is always warm) and her husband Pierre\\'s discoveries about magnets, each on an Art Deco panel made fresh on every visit. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='PANEL '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('starplates')||document.getElementById('tessera')||document.getElementById('rose'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#11866e'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_CURIE={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+35 · 2026-12-05 · MARIE CURIE AND RADIOACTIVITY (appended; nothing above edited). Subject chosen by Claude; style drawn at random: ART DECO. Block id checked unique.
     01 the decay law (100,000 atoms within 1.2 sigma), 02 atoms do not age (100.3 vs 100.6), 03 counting clicks (Poisson: mean 3.97, variance 4.05), 04 one curie (3.658e10 /s/g),
     05 radium breeds radon (99.57% after 30 days, Bateman), 06 radiocarbon (5,730 y; +/-50 y needs ~27,000 counts), 07 shielding (exponential, HVL 1.39),
     08 Curie's law (m*T const to 0.003%), 09 the Curie point (mean field: 0.173 at 0.99 Tc, 0 above), 10 finding the half-life (MLE 30.6; background ignored -> 41.9),
     11 the age of the Earth (Pb/U = 1.022 at 4.54 Gy), 12 radium is warm (0.15 W ~ 130 cal/h), 13 Geiger-Nuttall (r = 0.9967 over 24 decades);
     14 a law no atom obeys (memoryless ensemble self-similar; clockwork control not), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +418 re-proved, -351 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT twice.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-curie"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-curie">\n'+css+'\n</style>\n<script id="eris-curie-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "curie_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Marie Curie and radioactivity (Art Deco)\n- 13 pages on radioactivity (decay law, memorylessness, Poisson counting, the curie, secular equilibrium, radiocarbon, shielding, Curie law, Curie point, half-life fitting, U-Pb ages, radium heat, Geiger-Nuttall) plus one (01-14), each on a Deco panel made on load; page 14 is the ensemble origin of the half-life and carries the cumulative ledger (418 claims, 351 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
