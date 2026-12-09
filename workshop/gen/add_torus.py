import json
S=json.load(open('torus.json'))
css=r'''#ringshells{margin:28px 0 16px;padding:32px 34px 26px;color:#1c1a18;font-family:"Source Serif 4",Georgia,serif;background:linear-gradient(118deg,#f3e7c9 0 70%,#e3a72f 70%);border:8px solid #1c1a18;box-shadow:16px 16px 0 #d7261e,0 12px 40px rgba(0,0,0,.35)}
#ringshells h2{margin:0 0 10px;text-align:center;font:700 48px/1 Oswald,Impact,"Arial Narrow",sans-serif;text-transform:uppercase;color:#1c1a18;text-shadow:3px 3px 0 #d7261e}
#ringshells .eli5{background:#fffaf0;border:6px solid #1c1a18;box-shadow:8px 8px 0 #e3a72f;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#ringshells .eli5 b{color:#d7261e}
#ringshells .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#ringshells .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#ringshells a.s{display:block;text-decoration:none;color:#1c1a18;background:#fffaf0;border:3px solid #1c1a18;border-radius:6px;box-shadow:0 0 0 3px #e3a72f;transition:transform .15s}
#ringshells a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #d7261e}
#ringshells a.s.vt{box-shadow:0 0 0 3px #d7261e}
#ringshells a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #1c1a18;display:block;pointer-events:none;background:#d7261e}
#ringshells a.s div{padding:4px 8px;font:700 12px/1.3 Oswald,Impact,"Arial Narrow",sans-serif}#ringshells a.s small{display:block;color:#d7261e;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#ringshells .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1c1a18;padding:0 4px;border:1px solid #1c1a18}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='ringshells'; box.setAttribute('aria-label','The torus read from outside in: thirteen constructivist sheets on what holds a ring, the glued box and the curved ring, plus a beat nobody conducts and the ledger');
    box.innerHTML='<h2>{{ [[ (( The Torus )) ]] }}</h2><div class="eli5"><b>Like you\\'re five:</b> a doughnut shape has three layers of secrets. On the outside, the curly braces: what holds a ring together, like the tank that splits on its inside edge and the magnet ring that must be twisted. In the middle, the square brackets: a doughnut is really a square box with its edges glued, like a video game screen where you walk off one side and come back on the other. In the centre, the round brackets: the curved ring itself, with its hidden circles and the knot you can tie on it. Each page sits on a poster drawn fresh on every visit. The fourteenth has 500 clappers falling into one beat, then re-checks every page this world has ever built. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('slideplate')||document.getElementById('embroidery')||document.getElementById('radiumdeco'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#d7261e'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_TORUS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+38 · 2026-12-05 · THE TORUS FROM OUTSIDE IN (appended; nothing above edited). Subject asked for by the user as {{brace[[box((torroid))]]}}; style drawn at random: CONSTRUCTIVIST POSTER. Block id checked unique.
     {{ brace }} 01 the ring tank (inner wall +30%), 02 the flywheel (R^2 + 3/4 r^2), 03 the speed that breaks any ring (lambda v^2; steel 252 m/s), 04 why a plasma ring needs a twist (Boris drift 1.504e-3 vs 1.500e-3);
     [[ box ]] 05 glue the box (V-E+F = 0; unglued 1), 06 lines that wrap (2/3 closes; root 2 fills 100%), 07 seven neighbours (K7 on the torus), 08 a walk in a wraparound room (0.987764);
     (( toroid )) 09 Pappus (2 pi^2 R r^2), 10 a ball and a saddle (+4 pi, -4 pi, 0), 11 Villarceau's circles (1e-15), 12 the trefoil (crossings 3, 5, 8), 13 the coil keeps its field (0.08%);
     14 a beat nobody conducts (Kuramoto r 0.812 vs 0.816; below threshold 0.054), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +460 re-proved, -396 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''


s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-torus"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-torus">\n'+css+'\n</style>\n<script id="eris-torus-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "torus_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · The torus from outside in, {{brace[[box((torroid))]]}} (constructivist poster)\n- 13 sheets on the torus in three nested shells: what holds a ring (pressure vessel, flywheel inertia, burst speed, plasma drift), the glued box (Euler characteristic, wrapping lines, seven-colour map, random walk) and the curved ring (Pappus, Gauss-Bonnet, Villarceau circles, torus knots, toroidal coil field), plus one (01-14), each on a poster drawn on load; page 14 is Kuramoto synchronisation on the N-torus and carries the cumulative ledger (460 claims, 396 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
