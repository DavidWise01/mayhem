import json
S=json.load(open('archimedes.json'))
css=r'''#tessera{margin:28px 0 16px;padding:32px 34px 26px;color:#3a2a1e;font-family:"Gentium Book Plus","Palatino Linotype",Palatino,Georgia,serif;background:#f4ecd8;border:12px solid transparent;border-image:repeating-linear-gradient(45deg,#3a2a1e 0 10px,#e0a030 10px 20px,#c4502a 20px 30px,#efe6d2 30px 40px) 12;box-shadow:0 12px 34px rgba(58,42,30,.4)}
#tessera h2{margin:0 0 10px;font:700 42px/1 "Cinzel","Trajan Pro",Georgia,serif;letter-spacing:.04em;color:#2b4fa8;text-shadow:2px 2px 0 #e0a030}
#tessera .eli5{background:#fffaf0;border:8px solid transparent;border-image:repeating-linear-gradient(90deg,#1f8a5a 0 8px,#efe6d2 8px 16px,#e0a030 16px 24px,#efe6d2 24px 32px) 8;padding:14px 18px;margin:14px 0 18px;font-size:16.5px;line-height:1.55}#tessera .eli5 b{color:#c4502a}
#tessera .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#tessera .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#tessera a.s{display:block;text-decoration:none;color:#3a2a1e;background:#fffaf0;border:4px solid #3a2a1e;box-shadow:0 0 0 2px #e0a030;transition:transform .15s}
#tessera a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 2px #c4502a}
#tessera a.s.vt{box-shadow:0 0 0 2px #c4502a}
#tessera a.s iframe{width:100%;height:100px;border:0;border-bottom:4px solid #3a2a1e;display:block;pointer-events:none;background:#c4502a}
#tessera a.s div{padding:4px 8px;font:700 11px/1.3 "Cinzel",Georgia,serif}#tessera a.s small{display:block;color:#c4502a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#tessera .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#3a2a1e;padding:0 4px;border:1px solid #3a2a1e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='tessera'; box.setAttribute('aria-label','Archimedes: thirteen mosaic panels on the lever, pi, floating, the sphere and the sand, plus a shoal and the ledger');
    box.innerHTML='<h2>Archimedes of Syracuse</h2><div class="eli5"><b>Like you\\'re five:</b> about 2,250 years ago, in Syracuse on the island of Sicily, lived Archimedes, maybe the greatest inventor and mathematician of the ancient world. He worked out how seesaws balance, why boats float, how big π is, and how much of a tin can a ball fills; he even counted the grains of sand it would take to fill the universe. These thirteen panels run his discoveries and check every one, each on a mosaic floor laid stone by stone on every visit. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='PANEL '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('rose')||document.getElementById('pcb')||document.getElementById('swiss'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#c4502a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_ARCHIMEDES={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+33 · 2026-12-05 · ARCHIMEDES OF SYRACUSE (appended; nothing above edited). Subject chosen by Claude; style drawn at random: ROMAN MOSAIC.
     01 the lever (2,000 beams), 02 squeezing pi (96-gon: 3.14103 < pi < 3.14271, inside 223/71 .. 22/7), 03 the circle's area (gap /4 per doubling, from 192 sides),
     04 the parabola's slice (4/3, 2,000 slices), 05 sphere and cylinder (2/3: MC 0.6668; hat-box zones), 06 the crown (51.8 vs 64.9 cm3; silver recovered exactly),
     07 the balance point (2/3 down the median; L-shape not the vertex average), 08 the spiral (first turn 1/3), 09 the sand reckoner (6.4e62 < 1e63 = 10^7 units of the 8th order),
     10 the cattle of the sun (50,389,082, exact, coprime), 11 thirteen solids (V = 720 deg / defect, Euler), 12 the burning mirror (1,000 rays to 7e-16; legend flagged), 13 the method (slices balance; 4/3 pi);
     14 a shoal turns as one (Vicsek phi 0.99; noise control 0.05), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +390 re-proved, -321 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT twice.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-archimedes"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-archimedes">\n'+css+'\n</style>\n<script id="eris-archimedes-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "archimedes_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Archimedes of Syracuse (Roman mosaic)\n- 13 pages on Archimedes (lever, pi bounds, circle area, parabola quadrature, sphere and cylinder, the crown, centroids, spiral, Sand Reckoner, Cattle Problem, Archimedean solids, burning mirror, the Method) plus one (01-14), each on a mosaic laid on load; page 14 is the Vicsek shoal and carries the cumulative ledger (390 claims, 321 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
