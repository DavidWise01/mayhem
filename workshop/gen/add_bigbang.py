import json
S=json.load(open('bigbang.json'))
css=r'''#bigbang{margin:28px 0 16px;padding:32px 34px 26px;color:#3a0e08;font-family:"Cormorant Garamond",Georgia,serif;background-color:#fbe6e0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b8401a;border-radius:4px;box-shadow:0 0 0 6px #1a0606,0 0 0 9px #b8401a,0 0 0 18px #fbe6e0,0 0 0 21px #1a0606,0 12px 40px rgba(0,0,0,.45)}
#bigbang h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#3a0e08;text-shadow:2px 2px 0 rgba(184,64,26,.35)}
#bigbang .eli5{background:#fff6f2;color:#3a0e08;background:#fff6f2;border:3px solid #1a0606;border-radius:2px;box-shadow:inset 0 0 0 5px #fbe6e0,inset 0 0 0 7px #b8401a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#bigbang .eli5 b{color:#1a0606}
#bigbang .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b8401a}
#bigbang .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#bigbang .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#bigbang a.s{display:block;text-decoration:none;color:#3a0e08;background:#fff6f2;border:3px solid #3a0e08;border-radius:6px;box-shadow:0 0 0 3px #1a0606;transition:transform .15s}
#bigbang a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1a0606}
#bigbang a.s.vt{box-shadow:0 0 0 3px #1a0606}
#bigbang a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #3a0e08;display:block;pointer-events:none;background:#1a0606}
#bigbang a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#bigbang a.s small{display:block;color:#1a0606;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#bigbang .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#3a0e08;padding:0 4px;border:1px solid #3a0e08}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='bigbang'; box.setAttribute('aria-label','Cellular Warfare XXIV: the first three minutes, six in, the primordial helium fraction at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXIV · The First Three Minutes</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · ember-red glow of the first three minutes</p><div class="eli5"><b>Like you\\'re five:</b> Right after the Big Bang, the whole universe was a hot soup that cooled as it spread out, and in the first few minutes it cooked the first atoms. Six pages lead in: over a billion light particles for every atom, a clock made of heat, the moment neutrons stopped turning into protons, the stepping stone that kept breaking, the neutrons falling apart while they waited, and why the cooking stopped at helium. The middle page adds it all up: about a quarter of all atom-stuff came out as helium, just what we see. Six pages lead out: the fog clearing, the microwave hiss in every direction, a sea of ghostly neutrinos, why most matter isn\\'t atoms, helium counting neutrino kinds, and the lithium nobody can explain. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1a0606'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('starlife')||document.getElementById('fusionring')||document.getElementById('reactorcore'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_BIGBANG={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+90 · 2026-12-08 · CELLULAR WARFARE XXIV, THE FIRST THREE MINUTES (appended; nothing above edited). "next" (chosen: Big Bang nucleosynthesis, reusing XXIII's mass-5/8 gap). Form 6 | 1 | 6 + critic. Folder spheres/bigbang.
     in: eta 6.117e-10 (410.7 photons/cm3), clock 1.320 s at 1 MeV, n/p frozen 0.1986 at 0.8 MeV, deuterium bottleneck 0.06604 MeV at 303 s (Saha), 70.85% of neutrons survive the wait, He-4 28.30 MeV and the 5/8 gap;
     centre: Y = 2 X_n = 0.2347 against 0.245 measured (4.2% under: freeze-out is not sudden);
     out: recombination half at 3762 K, CMB peak 1.0632 mm, neutrino sea 336.1/cm3 at 1.9454 K, atoms 15.6% of matter, +0.0127 Y per extra neutrino family, lithium 3.125x over (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; rejects "the Big Bang made your carbon", "fusion started as soon as it was hot enough", "most matter is atoms"; CUMULATIVE LEDGER 1118 re-proved, 1107 faults caught, 0 unresolved (Chrome).
     Built by gen_shelf.py (one generator with arguments; proven byte-identical on shelf XXIII) under numguard, slugguard and the folder gate.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-bigbang"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-bigbang">\n'+css+'\n</style>\n<script id="eris-bigbang-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "bigbang_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXIV: the first three minutes, form 6 | 1 | 6 + critic (ember-red glow of the first three minutes)\n- in: photons per baryon, the time–temperature clock, neutron freeze-out, the deuterium bottleneck, neutron decay while waiting, why it stops at helium; centre: the primordial helium fraction (Y = 0.2347 against 0.245 measured); out: recombination, the CMB peak today, the cosmic neutrino sea, atoms as 15.6% of matter, counting neutrino families, the lithium problem (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1118/1107/0. Built under all four gates by one generator.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
