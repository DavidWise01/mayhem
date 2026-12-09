import json
S=json.load(open('noether.json'))
css=r'''#rose{margin:28px 0 16px;padding:32px 34px 26px;color:#1f1a17;font-family:"Cormorant Garamond","EB Garamond",Georgia,serif;background:#fbf4e4;border:6px solid #2a2320;border-radius:120px 120px 10px 10px;box-shadow:0 0 0 5px #f0a020,0 0 0 10px #2a2320,0 0 40px rgba(255,243,196,.5)}
#rose h2{margin:0 0 10px;text-align:center;font:700 44px/1 "Cormorant Garamond",Georgia,serif;background:linear-gradient(90deg,#c0182f,#6b2fa0,#1f3fb5,#138a4a,#f0a020);-webkit-background-clip:text;background-clip:text;color:transparent}
#rose .eli5{background:#fffaf0;border:4px solid #2a2320;border-image:linear-gradient(90deg,#c0182f,#f0a020,#138a4a,#1f3fb5,#6b2fa0) 1;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#rose .eli5 b{color:#6b2fa0}
#rose .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#rose .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#rose a.s{display:block;text-decoration:none;color:#1f1a17;background:#fffaf0;border:4px solid #2a2320;box-shadow:0 0 0 2px #f0a020;transition:transform .15s}
#rose a.s:hover{transform:translateY(-2px);box-shadow:0 0 14px rgba(240,160,32,.8)}
#rose a.s.vt{box-shadow:0 0 0 2px #c0182f}
#rose a.s iframe{width:100%;height:100px;border:0;border-bottom:4px solid #2a2320;display:block;pointer-events:none;background:#14246e}
#rose a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#rose a.s small{display:block;color:#c0182f;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#rose .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1f1a17;padding:0 4px;border:1px solid #2a2320}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='rose'; box.setAttribute('aria-label','Emmy Noether: thirteen windows on symmetry and conservation, plus broken symmetry and the ledger');
    box.innerHTML='<h2>Emmy Noether</h2><div class="eli5"><b>Like you\\'re five:</b> Emmy Noether discovered one of the most beautiful ideas in all of science: every sameness in nature\\'s rules comes with something that never changes. Because the rules are the same at every moment, energy is kept. The same everywhere: motion is kept. The same in every direction: spin is kept. Einstein called her a genius. These thirteen windows show her rule working (swings, planets, spinning books, waves, circuits) and her algebra, each on a rose window with its own symmetry, made fresh on every visit. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='WINDOW '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('pcb')||document.getElementById('swiss')||document.getElementById('loom10'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#14246e'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_NOETHER={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+32 · 2026-12-05 · EMMY NOETHER (appended; nothing above edited). Subject chosen by Claude; style drawn at random: STAINED GLASS.
     01 time gives energy (pendulum, 1.4e-5), 02 space gives momentum (5 bodies, 4e-14), 03 rotation gives spin (L 4e-14), 04 equal areas (200 slices, 3e-14),
     05 the hidden symmetry (LRL: 21 perihelia fixed; 1/r^2.1 precesses), 06 the steady centre (CM straight to 1.4e-13), 07 phase gives charge (Crank-Nicolson norm 1e-10, 52% tunnels),
     08 the spinning book (5 flips, E and |L| to 6e-14), 09 invariants (Newton's identities), 10 chains that stop (720 -> 1 in 7), 11 twin notes (square 108 repeats, 80 mirror twins; 1:2^(1/4) none),
     12 a string keeps its energy (8e-15), 13 charge in, charge out (Kirchhoff, 30 junctions);
     14 broken symmetry (Ising 24x24 T=1.8: median |m| 0.96, both signs; hot 0.12), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +376 re-proved, -306 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT twice.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-noether"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-noether">\n'+css+'\n</style>\n<script id="eris-noether-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "noether_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Emmy Noether (stained glass)\n- 13 pages on Noether (symmetry gives conservation: energy, momentum, angular momentum, Kepler areas, Laplace-Runge-Lenz, centre of mass, charge, the tennis-racket flip, a string, Kirchhoff; invariants; ascending chains; drum degeneracy) plus one (01-14), each with a rose window made on load; page 14 is spontaneous symmetry breaking (Ising) and carries the cumulative ledger (376 claims, 306 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
