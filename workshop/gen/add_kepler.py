import json
S=json.load(open('kepler.json'))
css=r'''#starplates{margin:28px 0 16px;padding:32px 34px 26px;color:#1a1a3a;font-family:"IM Fell English","Cormorant Garamond",Georgia,serif;background:linear-gradient(180deg,#f6ecd2,#efe0bb);border:2px solid #8a6a2a;box-shadow:0 0 0 7px #e8c25a,0 0 0 9px #8a6a2a,0 12px 40px rgba(10,20,60,.45)}
#starplates h2{margin:0 0 10px;text-align:center;font:400 46px/1 "IM Fell English",Georgia,serif;color:#1d3f9a;text-shadow:0 0 1px #e8c25a}
#starplates .eli5{background:#fbf5e4;border:2px solid #8a6a2a;outline:4px double #e8c25a;outline-offset:3px;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#starplates .eli5 b{color:#d8432b}
#starplates .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#starplates .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#starplates a.s{display:block;text-decoration:none;color:#1a1a3a;background:#fbf5e4;border:2px solid #8a6a2a;box-shadow:0 0 0 3px #e8c25a;transition:transform .15s}
#starplates a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #d8432b}
#starplates a.s.vt{box-shadow:0 0 0 3px #d8432b}
#starplates a.s iframe{width:100%;height:100px;border:0;border-bottom:2px solid #8a6a2a;display:block;pointer-events:none;background:#1d3f9a}
#starplates a.s div{padding:4px 8px;font:italic 700 12px/1.3 "IM Fell English",Georgia,serif}#starplates a.s small{display:block;color:#d8432b;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#starplates .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1a1a3a;padding:0 4px;border:1px solid #1a1a3a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='starplates'; box.setAttribute('aria-label','Johannes Kepler: thirteen star-chart plates on orbits, solids, snow, barrels and the music of the planets, plus a honeycomb and the ledger');
    box.innerHTML='<h2>Johannes Kepler</h2><div class="eli5"><b>Like you\\'re five:</b> about 400 years ago, Johannes Kepler figured out the three rules for how planets move: in ovals, not circles; faster when close to the Sun; and with a neat link between how far they are and how long their year lasts. He also wondered why snowflakes have six arms, how to stack oranges, how to measure wine barrels, and whether the planets make music. These thirteen plates run his discoveries, and one beautiful idea that turned out wrong, each on a star chart engraved fresh on every visit. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='PLATE '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('tessera')||document.getElementById('rose')||document.getElementById('pcb'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1d3f9a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_KEPLER={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+34 · 2026-12-05 · JOHANNES KEPLER (appended; nothing above edited). Subject chosen by Claude; style drawn at random: CELESTIAL ATLAS.
     01 the third law (slope 1.5000; T^2/a^3 within 0.08%), 02 Kepler's equation (10,000 solves to 1e-15; Mars orbit to 3e-8), 03 ellipses (r = p/(1+e cos) to 1e-7; equal areas),
     04 the nested solids (exact in/out radii; off 5%..37%: a beautiful wrong idea), 05 stacking oranges (pi/sqrt18 = 0.74048), 06 six-cornered snow (60-degree symmetric CA),
     07 the wine barrel (optimum h/w = sqrt 2), 08 the square of distance (power 2.003, even rays), 09 star polyhedra (chi = -6), 10 the Kepler triangle, 11 music of the planets (within 5%),
     12 cannonballs (only 1 and 24 to 10^6), 13 great conjunctions (19.86 y, 242.7 deg);
     14 a honeycomb nobody designs (Lloyd: 70% hexagons; unrelaxed 31%), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +404 re-proved, -336 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT twice.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-kepler"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-kepler">\n'+css+'\n</style>\n<script id="eris-kepler-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "kepler_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Johannes Kepler (celestial atlas)\n- 13 pages on Kepler (third law, Kepler equation, ellipses and areas, nested solids, sphere packing, snowflake symmetry, wine barrel, inverse-square light, star polyhedra, Kepler triangle, planetary harmonies, cannonball pyramids, great conjunctions) plus one (01-14), each on a star chart engraved on load; page 14 is Lloyd relaxation to a honeycomb and carries the cumulative ledger (404 claims, 336 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
