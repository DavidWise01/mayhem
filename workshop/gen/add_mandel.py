import json
S=json.load(open('mandel.json'))
css=r'''#pixel{margin:28px 0 16px;padding:24px 26px 22px;color:#fcfcfc;font-family:"Courier New",ui-monospace,monospace;background:linear-gradient(transparent 0 92%,#00a800 92% 95%,#ac7c00 95%),#5c94fc;box-shadow:0 -6px 0 0 #000,0 6px 0 0 #000,-6px 0 0 0 #000,6px 0 0 0 #000,12px 12px 0 0 rgba(0,0,0,.4);image-rendering:pixelated}
#pixel h2{margin:0 0 8px;font:900 34px/1 "Courier New",monospace;text-transform:uppercase;color:#e40058;text-shadow:4px 4px 0 #000,4px 0 0 #000}
#pixel .eli5{background:#000;color:#fcfcfc;padding:14px 18px;margin:10px 0 14px;box-shadow:inset 0 0 0 4px #000,inset 0 0 0 7px #fcfcfc,6px 6px 0 0 #f8b800;font-size:15px;line-height:1.55}#pixel .eli5 b{color:#f8b800}
#pixel .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px;padding-bottom:22px}
@media(max-width:1000px){#pixel .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#pixel a.s{display:block;text-decoration:none;color:#000;background:#fcfcfc;box-shadow:0 -4px 0 0 #000,0 4px 0 0 #000,-4px 0 0 0 #000,4px 0 0 0 #000;transition:transform .15s steps(2)}
#pixel a.s:hover{transform:translateY(-6px)}
#pixel a.s.vt{background:#f8b800}
#pixel a.s iframe{width:100%;height:100px;border:0;display:block;pointer-events:none;background:#5c94fc}
#pixel a.s div{padding:4px 8px;font:900 11px/1.3 "Courier New",monospace}#pixel a.s small{display:block;color:#6844fc;font-size:10px;letter-spacing:.15em}
#pixel .t{font:900 9px "Courier New",monospace;background:#b8f818;color:#000;padding:0 4px}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='pixel'; box.setAttribute('aria-label','Mandelbrot World: thirteen 8-bit levels on the Mandelbrot set, plus one');
  box.innerHTML='<h2>Mandelbrot World</h2><div class="eli5"><b>▶ Like you\\'re five:</b> take a number, multiply it by itself, add where you started, and do it again and again. Some starting spots stay small forever; colour them black and you get the Mandelbrot set, a bug-shaped blob with endless curls. These thirteen levels, drawn like an old video game, each explore one of its secrets: its heart, its bulbs, π hiding in its neck, a rabbit, an airplane. Every level checks its own maths, and on every pixel picture tiny creatures find the black pixels and build roads. Level 14 re-checks all thirteen, then grows a branching tree from random wanderers that nobody planned.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='LEVEL '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('memphis')||document.getElementById('riso')||document.getElementById('blueprint'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#f6f1e7'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_MANDEL={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+22 · 2026-12-04 · MANDELBROT WORLD (appended; nothing above edited). Style drawn at random: PIXEL ART, 8-BIT.
     Asked: "remember the style is random every turn, next do 13 on mandelbrot + 1". 01 area by cell count (1.513),
     02 the cardioid, 03 bulbs p/q have period q (17 bulbs), 04 Feigenbaum (delta 4.66917 from centres to period 512),
     05 c = i Misiurewicz (exact), 06 Julia sets connected iff c in M, 07 pi in the neck (Boll), 08 the period-3 window
     at -7/4 (centre -1.7548776662), 09 centres counted 1, 1, 3, 6, 15, 27, 10 Douady's rabbit, 11 [-2, 1/4] and angle
     doubling at -2, 12 multibrot symmetry, 13 the logistic map conjugacy; 14 the Brownian tree (DLA, dimension 1.69
     vs Eden 2.0), a blind colony rejected. 15 planted faults, 15 caught; mpmath confirms the centres.
     Real Chrome: every page LIT twice, 0 script errors.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-mandel"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-mandel">\n'+css+'\n</style>\n<script id="eris-mandel-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "mandelbrot_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Mandelbrot World (8-bit pixel art)\n- 13 pages on the Mandelbrot set plus one (01–14), each with a generated 8-bit pixel scene (MODEL), a foraging colony (emergence proved on load, LIT) and a self-checking subject.\n'+''.join(f"- [{o['name']}]({o['path']}): {o['blurb']}\n" for o in S)
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
