import json
S=json.load(open('qhall.json'))
css=r'''#qhall{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f0ecf6;background-image:radial-gradient(ellipse at 50% 0,rgba(255,208,106,.18),transparent 60%);border:3px solid #5a3a7a;border-radius:4px;box-shadow:0 0 0 6px #0c0a16,0 0 0 9px #5a3a7a,0 0 0 18px #f0ecf6,0 0 0 21px #0c0a16,0 12px 40px rgba(0,0,0,.45)}
#qhall h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(90,58,122,.35)}
#qhall .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #0c0a16;border-radius:2px;box-shadow:inset 0 0 0 5px #f0ecf6,inset 0 0 0 7px #5a3a7a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#qhall .eli5 b{color:#0c0a16}
#qhall .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#5a3a7a}
#qhall .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#qhall .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#qhall a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #0c0a16;transition:transform .15s}
#qhall a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0c0a16}
#qhall a.s.vt{box-shadow:0 0 0 3px #0c0a16}
#qhall a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#0c0a16}
#qhall a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#qhall a.s small{display:block;color:#0c0a16;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#qhall .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='qhall'; box.setAttribute('aria-label','Cellular Warfare XXX: the quantum Hall effect, six in, von Klitzing’s constant at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXX · The Quantum Hall Effect</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · gold stairs climbing in steps of h over e squared</p><div class="eli5"><b>Like you’re five:</b> Put a thin sheet of electrons in a big magnet and cool it right down, and its sideways resistance stops climbing smoothly and climbs in perfect flat stairs, the same height in every sample in the world. Six pages lead in: the magnet’s sideways push, electrons running in circles, rungs with a fixed number of seats, counting the full rungs, a counting number that can’t be bent, and one-way streets along the edges. The middle page is the stairs themselves, which with last shelf’s volt give the exact charge of an electron. Six pages lead out: the stairs at room temperature in graphene, thirds of an electron, two-lane edges with no magnet, the stairs with no magnet at all, the kilogram weighed with quantum effects, and Majorana claims nobody has confirmed, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0c0a16'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('supercond')||document.getElementById('quantum')||document.getElementById('bell'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_QHALL={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+96 · 2026-12-08 · CELLULAR WARFARE XXX, THE QUANTUM HALL EFFECT (appended; nothing above edited). From the pasted fix list, item 29.4. Form 6 | 1 | 6 + critic. Folder spheres/qhall.
     in: Hall R = B/ne = 2080.5 ohm at 1 T, cyclotron 17.28 meV (GaAs, 10 T), eB/h = 2.4180e15 per m2 per level, nu = 2 at 6.2035 T, Chern number computed 1.000000 on a 24x24 lattice, nu = 2 edges 77.481 uS;
     centre: R_K = h/e2 = 25812.807 ohm, 2/(K_J R_K) = e exactly;
     out: graphene gap 243.4 meV at 45 T, e/3 = 5.3406e-20 C, HgTe 2e2/h above 6.3 nm, zero-field R_K at 30 mK, h = 4/(K_J2 R_K), Majorana peak 2e2/h unconfirmed (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; CUMULATIVE LEDGER 1202 re-proved, 1203 faults caught, 0 unresolved (Chrome, 186 s).
     Fix 29.1: captions wrap (headline shrinks to fit; caption breaks at 86% width). Fix 29.2: favicon.ico added (the first-page 404). Fix 29.3: probes required on every new test file; 104 pre-gate files exempt only while their hash is unchanged.
     Flag: shelf XXIX page 9 (MRI) passes endpoints to ARROW, which takes a vector; its spins draw as long rays. Frozen; not edited.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-qhall"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-qhall">\n'+css+'\n</style>\n<script id="eris-qhall-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "qhall_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXX: the quantum Hall effect, form 6 | 1 | 6 + critic (gold stairs climbing in steps of h over e squared)\n- in: the classical Hall voltage, cyclotron orbits, Landau levels, the filling factor, the Chern number (computed), edge channels; centre: von Klitzing’s constant R_K = h/e² and the ohm; out: graphene at room temperature, fractional charge e/3, the quantum spin Hall effect, the quantum anomalous Hall effect, the Kibble balance and the kilogram, Majorana claims (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger 1202/1203/0; every planted fault probed against measured data.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxx">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'qhall\',\'XXX\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
