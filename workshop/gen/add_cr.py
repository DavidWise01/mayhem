import json
S=json.load(open('cosmicrays.json'))
css=r'''#cosmicrays{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f8eeea;background-image:radial-gradient(ellipse at 50% 0,rgba(255,122,90,.18),transparent 60%);border:3px solid #6a2a1a;border-radius:4px;box-shadow:0 0 0 6px #0c0404,0 0 0 9px #6a2a1a,0 0 0 18px #f8eeea,0 0 0 21px #0c0404,0 12px 40px rgba(0,0,0,.45)}
#cosmicrays h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(106,42,26,.35)}
#cosmicrays .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #0c0404;border-radius:2px;box-shadow:inset 0 0 0 5px #f8eeea,inset 0 0 0 7px #6a2a1a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#cosmicrays .eli5 b{color:#0c0404}
#cosmicrays .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#6a2a1a}
#cosmicrays .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#cosmicrays .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#cosmicrays a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #0c0404;transition:transform .15s}
#cosmicrays a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0c0404}
#cosmicrays a.s.vt{box-shadow:0 0 0 3px #0c0404}
#cosmicrays a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#0c0404}
#cosmicrays a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#cosmicrays a.s small{display:block;color:#0c0404;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#cosmicrays .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='cosmicrays'; box.setAttribute('aria-label','Cellular Warfare XXXIX: cosmic rays, six in, the Pierre Auger Observatory at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXXIX · Cosmic Rays</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · a baseball in one particle</p><div class="eli5"><b>Like you’re five:</b> Tiny particles from space hit the top of our air all the time, and a few carry more energy than anything people have ever built. Six pages lead in: a balloon that found radiation coming from the sky, particles that should die before reaching the ground but don’t, because their clocks slow down, one particle becoming ten billion in the air, how fast the big ones get rare, the Oh-My-God particle that carried a baseball’s worth of energy, and the old light that slows the fastest ones down. The middle page is a detector the size of a county, which found that the biggest ones come from outside our galaxy. Six pages lead out: a particle from an empty patch of sky, why their paths bend, how big a machine would have to be to make them, a puzzle about too many muons, the sky as a collider two hundred times stronger than ours, and the big open question, what makes them, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0c0404'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('darkenergy')||document.getElementById('darkmatter')||document.getElementById('neutrino'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_COSMICRAYS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+107 · 2026-12-09 · CELLULAR WARFARE XXXIX, COSMIC RAYS (appended; nothing above edited). From the pasted fix list, item 38.5. Form 6 | 1 | 6 + critic. Folder spheres/cosmicrays.
     in: Hess 1912, 5.3 km: 0.532 of the air column overhead; muons 2.197 us, c tau 658.6 m: 1.29e-10 vs 31.8% at gamma 19.88; shower ~1e10 particles at 10 EeV over ~20 km2; integral spectrum E^-1.7: 1.58e-7 from 1e15 to 1e19 eV; Oh-My-God 3.2e20 eV = 51.3 J, gamma 3.41e11; GZK head-on 2.512e20 eV, cut-off ~5-6e19;
     centre: Auger ~1600 tanks / 3000 km2, dipole 6.5% above 8 EeV at > 5.2 sigma, 125 deg from the galactic centre;
     out: Amaterasu 2.44e20 eV, 39.1 J, Local Void; deflection p 1.59 deg/kpc, Fe 41.3; Hillas B*R 108 uG kpc; muon puzzle 30-60%; OMG on nitrogen 2889 TeV = 212 x LHC; what makes them (AMBER);
     Fix 38.1: topic-overlap gate in the generator. Fix 38.2: shared critic template (critic_tpl.py). Fix 38.3: overlap gate over the ten Cellular Warfare shelves (notes/overlap-world.md).
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-cosmicrays"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-cosmicrays">\n'+css+'\n</style>\n<script id="eris-cosmicrays-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "cosmicrays_2026_12_09": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-09 · Cellular Warfare XXXIX: cosmic rays, form 6 | 1 | 6 + critic (a baseball in one particle)\n- in: Hess’s balloon, muons and time dilation, the air shower, the spectrum, the Oh-My-God particle, the GZK cut-off; centre: the Pierre Auger Observatory and its dipole; out: Amaterasu, magnetic deflection, the Hillas limit, the muon puzzle, nature’s collider, what makes them (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger; every probe reads a declared measurement.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxxix">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'cosmicrays\',\'XXXIX\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
