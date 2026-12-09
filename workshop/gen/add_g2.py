import json
S=json.load(open('gminus2.json'))
css=r'''#gminus2{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#eeeef8;background-image:radial-gradient(ellipse at 50% 0,rgba(154,184,255,.18),transparent 60%);border:3px solid #3a3a8a;border-radius:4px;box-shadow:0 0 0 6px #08081a,0 0 0 9px #3a3a8a,0 0 0 18px #eeeef8,0 0 0 21px #08081a,0 12px 40px rgba(0,0,0,.45)}
#gminus2 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(58,58,138,.35)}
#gminus2 .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #08081a;border-radius:2px;box-shadow:inset 0 0 0 5px #eeeef8,inset 0 0 0 7px #3a3a8a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#gminus2 .eli5 b{color:#08081a}
#gminus2 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#3a3a8a}
#gminus2 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#gminus2 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#gminus2 a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #08081a;transition:transform .15s}
#gminus2 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #08081a}
#gminus2 a.s.vt{box-shadow:0 0 0 3px #08081a}
#gminus2 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#08081a}
#gminus2 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#gminus2 a.s small{display:block;color:#08081a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#gminus2 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='gminus2'; box.setAttribute('aria-label','Cellular Warfare XXXIII: the electron’s magnetism, six in, α measured three ways at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXXIII · The Electron’s Magnetism</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · thirteen digits of one tiny magnet</p><div class="eli5"><b>Like you’re five:</b> Every electron is a tiny magnet. A famous equation said exactly how strong, then a careful measurement found it was a little bit stronger, and explaining that little bit became the most precise science ever done. Six pages lead in: the equation’s prediction, the surprise, the electron juggling a particle of light, adding up layers of juggling, catching one electron in a bottle, and measuring it to thirteen digits. The middle page measures the number alpha three different ways and gets the same answer to a billionth. Six pages lead out: a shift in hydrogen, the electron’s heavy cousin, how big a proton is, kicking atoms with light, a chain of measurements, and two atoms that disagree, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#08081a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('constancy')||document.getElementById('si2019')||document.getElementById('qhall'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_GMINUS2={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+99 · 2026-12-08 · CELLULAR WARFARE XXXIII, THE ELECTRON'S MAGNETISM (appended; nothing above edited). From the pasted fix list, item 32.4. Form 6 | 1 | 6 + critic. Folder spheres/gminus2.
     in: Bohr magneton 9.27401008e-24 J/T; Kusch-Foley 1.00119(5); Schwinger alpha/2pi = 0.001161410; four QED orders sum 0.00115965217533 (5.262e-12 short); trap nu_c 150.04 GHz, nu_a 173.99 MHz (illustrative field); 0.13 ppt -> alpha to 1.121e-10;
     centre: 1/alpha from g-2 137.035999166(15), Cs 137.035999046(27), Rb 137.035999206(11); spread 1.168e-9; Cs-Rb 5.49 sigma;
     out: Lamb leading order 1039.3 MHz vs 1057.845; muon 125 ppb, reach x42753, agrees with 2025 lattice consensus; muonic proton radius 6.429e6 x sensitivity, 0.84087 vs 0.8775 fm; recoil Cs 2.066 kHz, Rb 3.771 kHz; alpha^2 = 2 R h/(me c); Cs-Rb gap (AMBER);
     Fix 32.1: GAUSS(x,w) helper and gauss gate. Fix 32.2: vis_check paints a sentinel and flags animated canvases that leave it (ghosts). Fix 32.3: build_shelf.sh chains generate, shoot, ledger, hub; stops at the first failure.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-gminus2"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-gminus2">\n'+css+'\n</style>\n<script id="eris-gminus2-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "gminus2_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXXIII: the electron’s magnetism, form 6 | 1 | 6 + critic (thirteen digits of one tiny magnet)\n- in: Dirac’s g = 2, Kusch and Foley’s anomaly, Schwinger’s α/2π, the QED series to fourth order, the one-electron Penning trap, g/2 to 0.13 ppt; centre: α from g − 2, caesium recoil and rubidium recoil; out: the Lamb shift, the muon g − 2 final result, the proton radius, atom-recoil interferometry, α from the Rydberg constant, the caesium–rubidium gap (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger; every planted fault probed against measured data.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxxiii">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'gminus2\',\'XXXIII\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
