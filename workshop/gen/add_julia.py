import json
S=json.load(open('julia.json'))
css=r'''#neon{margin:28px 0 16px;padding:26px 28px 24px;color:#f3e6ff;font-family:"Avenir Next","Futura",Arial,sans-serif;border-radius:20px;border:2px solid #ff2fd0;box-shadow:0 0 12px #ff2fd0,0 0 42px rgba(255,47,208,.4),inset 0 0 24px rgba(255,47,208,.2);background:linear-gradient(rgba(0,0,0,.2) 2px,transparent 2px) 0 0/100% 28px,linear-gradient(90deg,rgba(0,0,0,.2) 2px,transparent 2px) 0 0/56px 56px,#4a1652}
#neon h2{margin:0 0 8px;font:400 52px/1 "Brush Script MT","Segoe Script",cursive;color:#fff;text-shadow:0 0 4px #fff,0 0 14px #ff2fd0,0 0 32px #ff2fd0}
#neon .eli5{border:2px solid #21f3ff;border-radius:14px;background:rgba(33,243,255,.07);box-shadow:0 0 10px #21f3ff,inset 0 0 14px rgba(33,243,255,.2);padding:14px 18px;margin:10px 0 16px;font-size:15px;line-height:1.55}#neon .eli5 b{color:#b6ff3b;text-shadow:0 0 8px #b6ff3b}
#neon .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#neon .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#neon a.s{display:block;text-decoration:none;color:#f3e6ff;background:rgba(20,6,40,.85);border-radius:12px;border:1px solid #a66bff;box-shadow:0 0 8px rgba(166,107,255,.6);transition:box-shadow .2s}
#neon a.s:hover{box-shadow:0 0 6px #fff,0 0 18px #21f3ff,0 0 36px #21f3ff}
#neon a.s.vt{border-color:#b6ff3b;box-shadow:0 0 10px #b6ff3b}
#neon a.s iframe{width:100%;height:100px;border:0;border-radius:12px 12px 0 0;display:block;pointer-events:none;background:#4a1340}
#neon a.s div{padding:5px 8px;font:600 11px/1.3 "Avenir Next",Arial,sans-serif}#neon a.s small{display:block;color:#21f3ff;font-size:10px;letter-spacing:.2em;text-shadow:0 0 6px #21f3ff}
#neon .t{font:700 9px Arial,sans-serif;color:#b6ff3b;border:1px solid #b6ff3b;border-radius:7px;padding:0 4px;box-shadow:0 0 5px #b6ff3b}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='neon'; box.setAttribute('aria-label','Julia Set World: thirteen neon signs on Julia sets, plus one');
  box.innerHTML='<h2>Julia Set World</h2><div class="eli5"><b>Like you\\'re five:</b> pick a number c and play a game with every spot on a map: multiply the spot by itself, add c, and repeat. Spots that never fly away make a shape called a Julia set, and every c makes a different one: a circle, a row of domes, a lightning-tree, an airplane, a cloud of dust, a spinning disc. These thirteen glowing neon signs each show one, and each checks its own maths while you watch. On every sign, tiny creatures find the brightest glass and build roads. Sign 14 re-checks all thirteen, then lets 3,000 coin-flipping runners trace a Julia set together without knowing its shape.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SIGN '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('pixel')||document.getElementById('memphis')||document.getElementById('riso'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#f6f1e7'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_JULIA={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+23 · 2026-12-04 · JULIA SET WORLD (appended; nothing above edited). Style drawn at random: NEON SIGN.
     Asked: "now julia set world please 13+1". 01 c = 0, the unit circle, 02 the basilica (all bounded points join
     0 <-> -1), 03 the dendrite c = i (cells 2,860 -> 0), 04 Cantor dust, 05 the airplane (real slice [-1.9159, 1.9159]),
     06 the escape height G(z^2 + c) = 2G(z), 07 one critical point, one loop (Fatou), 08 the golden Siegel disc
     (rotation 0.61803), 09 the cauliflower (n(1/2 - z_n) -> 1), 10 half-turn symmetry, 11 box dimension (circle 1.004,
     basilica 1.302), 12 Brolin (arcsine law), 13 the escape radius max(2,|c|); 14 the preimage swarm (100% of the edge
     vs 0% without coins), a blind colony rejected. Newton basins and the rabbit were skipped (already in Mayhem).
     15 planted faults, 15 caught (two first missed and were fixed). Real Chrome: every page LIT twice, 0 errors.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-julia"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-julia">\n'+css+'\n</style>\n<script id="eris-julia-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "julia_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Julia Set World (neon)\n- 13 pages on Julia sets plus one (01–14), each with a generated neon sign (MODEL), a foraging colony (emergence proved on load, LIT) and a self-checking subject.\n'+''.join(f"- [{o['name']}]({o['path']}): {o['blurb']}\n" for o in S)
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
