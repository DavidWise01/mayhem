import json
S=json.load(open('newton.json'))
css=r'''#newtonfolio{margin:28px 0 16px;padding:32px 34px 26px;color:#3a2414;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f3e6c4;background-image:radial-gradient(ellipse at 8% 12%,rgba(138,90,42,.16),transparent 40%),radial-gradient(ellipse at 92% 88%,rgba(138,90,42,.16),transparent 45%);border:3px solid #3a2414;box-shadow:0 0 0 7px #e8b923,0 0 0 10px #3a2414,0 0 0 20px #f3e6c4,0 0 0 23px #1f3fa8,0 12px 40px rgba(0,0,0,.35)}
#newtonfolio h2{margin:0 0 10px;text-align:center;font:600 52px/1.04 "Cormorant Garamond","Cormorant Garamond",Georgia,serif;color:#1f3fa8;text-shadow:1px 1px 0 #e8b923}
#newtonfolio .eli5{background:#fffaf0;color:#3a2414;background:#fffaf0;border:3px solid #c8361d;border-radius:2px;box-shadow:inset 0 0 0 5px #f3e6c4,inset 0 0 0 7px #e8b923;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#newtonfolio .eli5 b{color:#c8361d}
#newtonfolio .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#newtonfolio .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#newtonfolio a.s{display:block;text-decoration:none;color:#3a2414;background:#fffaf0;border:3px solid #3a2414;border-radius:6px;box-shadow:0 0 0 3px #c8361d;transition:transform .15s}
#newtonfolio a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #c8361d}
#newtonfolio a.s.vt{box-shadow:0 0 0 3px #c8361d}
#newtonfolio a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #3a2414;display:block;pointer-events:none;background:#c8361d}
#newtonfolio a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#newtonfolio a.s small{display:block;color:#c8361d;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#newtonfolio .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#3a2414;padding:0 4px;border:1px solid #3a2414}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='newtonfolio'; box.setAttribute('aria-label','Newton, science and alchemy: thirteen manuscript folios, from the moon, orbits, light and sound to growing metals, the Mint, transmutation and the burning diamond, plus gravity gathering and the ledger');
    box.innerHTML='<h2>Newton: Science + Alchemy</h2><div class="eli5"><b>Like you\\'re five:</b> Isaac Newton worked out why the moon goes round, what colours are made of and how to find a square root super fast. But he also spent years secretly doing alchemy, trying to change one metal into another! These thirteen pages check both sides: the moon falling like an apple, planets on their paths, the pull inside a hollow ball, a prism making a rainbow, rings of light, a quick way to find roots, a hot iron cooling, sound racing through air, a silver tree that grows by itself, metals pushing each other out of water, catching coin cheats at the Mint, the metal-change that really happens in rocks, and why diamond can burn. Each sits on an alchemy picture drawn fresh on every visit. On the fourteenth, evenly spread stuff pulls itself into lumps that nobody planned, then every page this world has ever built is re-checked.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('babbageplate')||document.getElementById('dotzeta')||document.getElementById('nestedflow'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#c8361d'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_NEWTON={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+45 · 2026-12-05 · NEWTON, SCIENCE + ALCHEMY (appended; nothing above edited). Asked for as "next do newton ; science + alchemy"; style drawn at random: ALCHEMICAL MANUSCRIPT. Block id checked unique.
     01 the moon test (2.723 vs 2.694 mm/s², 1.1%), 02 Kepler from the inverse square (power 1.5000, closes), 03 the shell theorem (inside 8e-6), 04 the prism (1.57° fan, recombined), 05 Newton's rings (r² slope = λR, 15 rings),
     06 Newton's method (digits 5, 11, 24, 48, 97, 195), 07 the law of cooling (806 vs 800 °C), 08 the speed of sound (342.0 vs 289.0 m/s), 09 the vegetation of metals (DLA, D = 1.63), 10 metals throw one another out (one order of 7),
     11 the trial of the pyx (linear tolerance passes shaving 100%, root-n catches 100%), 12 the transmutation that is real (U-Pb ages within 0.63%), 13 the diamond will burn (refractive power 1.377);
     14 gravity gathers (clumpiness 3.9, 4.3, 7.7 vs control 1.4, 1.1, 1.4), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +558 re-proved, -501 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''









s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-newton"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-newton">\n'+css+'\n</style>\n<script id="eris-newton-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "newton_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Newton, science + alchemy (alchemical manuscript)\n- 13 canvases on Isaac Newton (the moon test, Kepler from the inverse square, the shell theorem, the prism, Newton rings, Newton method, the law of cooling, the speed of sound, the vegetation of metals, metals displacing one another, the trial of the pyx, uranium-lead transmutation, refractive power and the diamond) plus one (01-14), each on an original alchemical emblem drawn on load; page 14 is gravitational clumping against a no-attraction control and carries the cumulative ledger (558 claims, 501 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
