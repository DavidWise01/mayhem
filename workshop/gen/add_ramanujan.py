import json
S=json.load(open('ramanujan.json'))
css=r'''#memphis{margin:28px 0 16px;padding:24px 26px 22px;color:#111;font-family:"Avenir Next","Futura",Arial,sans-serif;border:4px solid #111;box-shadow:10px 10px 0 #111;background:radial-gradient(circle,#111 2.5px,transparent 3px) 0 0/22px 22px,#ff8cc6;position:relative}
#memphis::before{content:"";position:absolute;left:-4px;right:-4px;top:-20px;height:12px;background:repeating-linear-gradient(90deg,#111 0 12px,#fff 12px 24px);border:4px solid #111}
#memphis h2{margin:0 0 6px;font:900 36px/1 "Avenir Next","Futura",Arial,sans-serif;color:#111;text-shadow:4px 4px 0 #ffd23f}
#memphis .eli5{background:#ffd23f;border:4px solid #111;padding:12px 16px;margin:10px 0 14px;box-shadow:6px 6px 0 #00b4d8;font-size:15px;line-height:1.5}
#memphis .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#memphis .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#memphis a.s{display:block;text-decoration:none;color:#111;background:#fff;border:3px solid #111;box-shadow:4px 4px 0 #3ddc97;transition:transform .2s,box-shadow .2s}
#memphis a.s:hover{transform:translate(-2px,-2px) rotate(-1deg);box-shadow:6px 6px 0 #ff5aa5}
#memphis a.s.vt{box-shadow:4px 4px 0 #b388ff}
#memphis a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #111;display:block;pointer-events:none;background:#fff6d6}
#memphis a.s div{padding:4px 8px;font:900 11px/1.3 "Avenir Next",Arial,sans-serif}#memphis a.s small{display:block;color:#00b4d8;font-size:10px;letter-spacing:.2em}
#memphis .t{font:900 9px Arial,sans-serif;background:#3ddc97;color:#111;padding:0 4px;border:1px solid #111}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='memphis'; box.setAttribute('aria-label','The Ramanujan Room: thirteen Memphis-style pages on Srinivasa Ramanujan, plus one');
  box.innerHTML='<h2>The Ramanujan Room</h2><div class="eli5"><b>Like you\\'re five:</b> Ramanujan grew up in India, taught himself maths from one old book, and wrote a letter full of wild formulas to a famous professor in England, who invited him over. These thirteen pages are each about one of his discoveries: the taxi number 1729, a magic recipe for pi, the secret patterns in ways of splitting numbers. They are painted in loud 1980s colours, a fresh picture every time you look, and each page checks its own maths while you watch. On every picture, tiny creatures find the black lines and build roads. The fourteenth page re-checks all thirteen, then shows termites piling up wood chips with no boss.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='PAGE '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('riso')||document.getElementById('blueprint')||document.getElementById('folio'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#f6f1e7'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_RAMANUJAN={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+21 · 2026-12-04 · THE RAMANUJAN ROOM (appended; nothing above edited). Style drawn at random: MEMPHIS (Milan, 1981).
     Asked: "next 13 + 1". Euler was skipped (seven Euler spheres already here). 01 taxicab 1729, 02 the 1/pi series,
     03 partition congruences mod 5, 7, 11 (exact to 600), 04 Hardy-Ramanujan (ratios 0.873, 0.956, 0.986), 05 nested
     radical = 3, 06 highly composite numbers (29 to 100,000), 07 sums of two squares (216,341; Landau-Ramanujan),
     08 tau (Hecke, 691, Deligne), 09 ellipse perimeter (max error 3.8e-4), 10 Rogers-Ramanujan (2,785 = 2,785 at 60),
     11 Ramanujan primes, 12 -1/12 by smoothing, 13 the continued fraction at e^-2pi; 14 Resnick's termites piling
     chips (control: random droppers), a blind colony rejected. 15 planted faults, 15 caught (Node); Python agrees.
     Three of my first claims were wrong and fixed before shipping: two tolerances and three quoted numbers.
     Real Chrome: every page LIT twice, 0 script errors.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-ramanujan"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-ramanujan">\n'+css+'\n</style>\n<script id="eris-ramanujan-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "ramanujan_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · the Ramanujan Room (Memphis)\n- 13 pages on Srinivasa Ramanujan plus one (01–14), each with a generated Memphis-style composition (MODEL), a foraging colony (emergence proved on load, LIT) and a self-checking subject.\n'+''.join(f"- [{o['name']}]({o['path']}): {o['blurb']}\n" for o in S)
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
