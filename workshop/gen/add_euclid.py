import json
S=json.load(open('euclid.json'))
css=r'''#batik{margin:28px 0 16px;padding:24px 26px 22px;color:#2a1a10;font-family:Georgia,"Times New Roman",serif;background:#f4ead2;border:10px solid transparent;border-image:repeating-linear-gradient(45deg,#1f3a6e 0 10px,#8a4b1e 10px 20px,#e3a72f 20px 30px) 10;box-shadow:0 10px 26px rgba(42,26,16,.35)}
#batik h2{margin:0 0 8px;font:700 40px/1 Georgia,serif;color:#1f3a6e;text-shadow:2px 2px 0 #e3a72f}
#batik .eli5{background:#fff8e6;border:3px solid #1f3a6e;box-shadow:0 0 0 5px #f4ead2,0 0 0 8px #8a4b1e;padding:14px 18px;margin:12px 0 18px;font-size:15px;line-height:1.55}#batik .eli5 b{color:#a3322a}
#batik .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#batik .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#batik a.s{display:block;text-decoration:none;color:#2a1a10;background:#fffaf0;border:2px solid #2a1a10;box-shadow:4px 4px 0 #8a4b1e;transition:transform .15s}
#batik a.s:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 #a3322a}
#batik a.s.vt{box-shadow:4px 4px 0 #1f3a6e}
#batik a.s iframe{width:100%;height:100px;border:0;border-bottom:2px solid #2a1a10;display:block;pointer-events:none;background:#f4ead2}
#batik a.s div{padding:4px 8px;font:700 11px/1.3 Georgia,serif}#batik a.s small{display:block;color:#8a4b1e;font-size:10px;letter-spacing:.2em}
#batik .t{font:700 9px Georgia,serif;background:#9fd3a8;color:#2a1a10;padding:0 4px;border:1px solid #2a1a10}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='batik'; box.setAttribute('aria-label','Euclid and Plato: thirteen batik cloths where the Elements meet the dialogues, plus one');
  box.innerHTML='<h2>Euclid and Plato</h2><div class="eli5"><b>Like you\\'re five:</b> long ago in Greece, Plato taught that the most perfect things are ideas, like a perfect triangle that no one can draw exactly. Later, Euclid wrote a book that built all of geometry from a few simple rules, and his book ends with Plato\\'s favourite shapes: the five perfect solids. These thirteen pages, dyed like wax-printed batik cloth, mix the two: a boy doubling a square, a forever-list of primes, fire and water made of triangles, a musical scale for the whole world. Every page checks its own maths, and on every cloth tiny creatures find the darkest dye and build roads. Cloth 14 re-checks all thirteen, then lets little magnets on a ball find Plato\\'s shapes all by themselves.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='CLOTH '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('vapor')||document.getElementById('neon')||document.getElementById('pixel'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#f6f1e7'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_EUCLID={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+25 · 2026-12-04 · EUCLID AND PLATO (appended; nothing above edited). Style drawn at random: BATIK.
     Asked: "now euclid mixed with plato". 01 Elements I.1, 02 Meno: doubling the square and sqrt 2, 03 I.47 + Euclid's recipe
     (158 primitive triples under 1000), 04 Euclid's algorithm (Lame bound, Fibonacci worst case), 05 IX.20 primes,
     06 extreme and mean ratio (pentagon), 07 why only five, 08 Timaeus elements trade faces (20 = 4 + 2x8), 09 the two
     Timaeus triangles (108 deg unreachable), 10 XIII.18 edges, 11 duals, 12 the divided line (middle pieces equal),
     13 the world soul scale (9/8, 256/243); 14 the Thomson solids (4, 6, 12 charges -> tetra, octa, icosa; 8 is not
     a cube), a blind colony rejected. 15 planted faults, 15 caught. Real Chrome: every page LIT twice, 0 errors.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-euclid"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-euclid">\n'+css+'\n</style>\n<script id="eris-euclid-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "euclid_plato_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Euclid and Plato (batik)\n- 13 pages where Euclid meets Plato plus one (01–14), each with a generated batik cloth (MODEL), a foraging colony (emergence proved on load, LIT) and a self-checking subject.\n'+''.join(f"- [{o['name']}]({o['path']}): {o['blurb']}\n" for o in S)
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
