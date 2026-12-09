import json
S=json.load(open('constancy.json'))
css=r'''#constancy{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f6eee8;background-image:radial-gradient(ellipse at 50% 0,rgba(240,200,144,.18),transparent 60%);border:3px solid #6a3a2a;border-radius:4px;box-shadow:0 0 0 6px #120a0a,0 0 0 9px #6a3a2a,0 0 0 18px #f6eee8,0 0 0 21px #120a0a,0 12px 40px rgba(0,0,0,.45)}
#constancy h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(106,58,42,.35)}
#constancy .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #120a0a;border-radius:2px;box-shadow:inset 0 0 0 5px #f6eee8,inset 0 0 0 7px #6a3a2a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#constancy .eli5 b{color:#120a0a}
#constancy .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#6a3a2a}
#constancy .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#constancy .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#constancy a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #120a0a;transition:transform .15s}
#constancy a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #120a0a}
#constancy a.s.vt{box-shadow:0 0 0 3px #120a0a}
#constancy a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#120a0a}
#constancy a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#constancy a.s small{display:block;color:#120a0a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#constancy .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='constancy'; box.setAttribute('aria-label','Cellular Warfare XXXII: are the constants constant, six in, the fine-structure constant at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXXII · Are the Constants Constant?</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · a fine-structure constant held still across two billion years</p><div class="eli5"><b>Like you’re five:</b> Last shelf fixed seven of nature’s numbers to build our units. But could nature’s own pure numbers, ones with no units at all, slowly change? Six pages lead in: a famous guess that gravity weakens with time, the number alpha hidden in every atom, a natural nuclear reactor from two billion years ago, two clocks inside one atom, laser flashes bounced off mirrors on the Moon, and the helium made in the first minutes. The middle page is alpha itself, about 1 divided by 137. Six pages lead out: alpha when the universe was young, fingerprints in quasar light, the most careful look yet, why there is carbon at all, a clock made of a nucleus, and a claimed pattern across the sky nobody has confirmed, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#120a0a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('si2019')||document.getElementById('qhall')||document.getElementById('supercond'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_CONSTANCY={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+98 · 2026-12-08 · CELLULAR WARFARE XXXII, ARE THE CONSTANTS CONSTANT? (appended; nothing above edited). From the pasted fix list, item 31.4. Form 6 | 1 | 6 + critic. Folder spheres/constancy.
     in: Dirac ke2/(G mp me) = 2.2687e39 and 1/t0 = 7.246e-11/yr; hydrogen 2P split 10.949 GHz; Oklo U-235 3.67% at 2 Gyr, |da/a| < 1.1e-8 over 1.8 Gyr; Yb+ clocks (1.0 +- 1.1)e-18/yr; LLR Gdot/G (7.1 +- 7.6)e-14/yr, Dirac out by 953 sigma; helium Y = 0.2500;
     centre: 1/alpha = 137.035999, mu0 measured since 2019 (1 + 5.44e-10);
     out: Planck alpha ratio 0.9934 +- 0.0042; many-multiplet 0.215 km/s per 1e-5 (illustrative q); ESPRESSO 1.3 +- 1.36 ppm; Hoyle state 0.3795 MeV above 3 alpha; Th-229 8.355734 eV / 148.382 nm; quasar dipole 0.97e-5 at 4.1 sigma (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; CUMULATIVE LEDGER 1230 re-proved, 1235 faults caught, 0 unresolved (Chrome, 174 s).
     Fix 31.1: syntax gate before any write (it stopped this shelf's first build); final lint now exits non-zero. Fix 31.2: errata page for 6 ARROW calls on 4 frozen pages (gate widened to start-minus). Fix 31.3: vis_check.py for pictures and ads.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-constancy"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-constancy">\n'+css+'\n</style>\n<script id="eris-constancy-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "constancy_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXXII: are the constants constant, form 6 | 1 | 6 + critic (a fine-structure constant held still across two billion years)\n- in: Dirac’s large numbers, α in hydrogen, the Oklo natural reactor, atomic-clock limits on α drift, lunar laser ranging and G, primordial helium; centre: α as a pure number; out: α at recombination (Planck), the many-multiplet method, ESPRESSO, the Hoyle state, the thorium-229 nuclear transition, the quasar α dipole (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger 1230/1235/0; every planted fault probed against measured data.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxxii">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'constancy\',\'XXXII\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
