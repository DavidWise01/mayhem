import json
S=json.load(open('cosmos.json'))
css=r'''#cosmos{margin:28px 0 16px;padding:32px 34px 26px;color:#06262e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e2f4f8;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #1a7a8a;border-radius:4px;box-shadow:0 0 0 6px #020a10,0 0 0 9px #1a7a8a,0 0 0 18px #e2f4f8,0 0 0 21px #020a10,0 12px 40px rgba(0,0,0,.45)}
#cosmos h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#06262e;text-shadow:2px 2px 0 rgba(26,122,138,.35)}
#cosmos .eli5{background:#f4fcfe;color:#06262e;background:#f4fcfe;border:3px solid #020a10;border-radius:2px;box-shadow:inset 0 0 0 5px #e2f4f8,inset 0 0 0 7px #1a7a8a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#cosmos .eli5 b{color:#020a10}
#cosmos .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#1a7a8a}
#cosmos .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#cosmos .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#cosmos a.s{display:block;text-decoration:none;color:#06262e;background:#f4fcfe;border:3px solid #06262e;border-radius:6px;box-shadow:0 0 0 3px #020a10;transition:transform .15s}
#cosmos a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #020a10}
#cosmos a.s.vt{box-shadow:0 0 0 3px #020a10}
#cosmos a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #06262e;display:block;pointer-events:none;background:#020a10}
#cosmos a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#cosmos a.s small{display:block;color:#020a10;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#cosmos .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#06262e;padding:0 4px;border:1px solid #06262e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='cosmos'; box.setAttribute('aria-label','Cellular Warfare XXV: the expanding universe, six in, the age of the universe at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXV · The Expanding Universe</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · cyan threads of a stretching universe</p><div class="eli5"><b>Like you\\'re five:</b> The whole universe is growing, like a loaf of raisin bread rising in the oven, carrying every galaxy away from every other. Six pages lead in: far galaxies racing away faster, how little stuff space holds, light stretched from blue to red on its trip, the moment matter took over from light, the brakes coming off, and when the speeding-up began. The middle page adds up all that growing to get the universe\\'s age: 13.79 billion years. Six pages lead out: why we can see 46 billion light-years away, the earliest galaxy ever seen, the exploding stars that showed the speed-up, the biggest wrong guess in physics, a lonely far future, and two measurements that won\\'t agree. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#020a10'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('bigbang')||document.getElementById('starlife')||document.getElementById('fusionring'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_COSMOS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+91 · 2026-12-08 · CELLULAR WARFARE XXV, THE EXPANDING UNIVERSE (appended; nothing above edited). "next" (chosen: cosmology, from XXIV's clock and the CMB). Form 6 | 1 | 6 + critic. Folder spheres/cosmos.
     in: Hubble time 14.507 Gyr, critical density 5.10 H atoms/m3, Lyman-alpha at z 14.32 observed 1862.4 nm, matter-radiation equality z 3419, q0 -0.5273, acceleration from z 0.632;
     centre: the age, integral da/(aH) = 13.791 Gyr (Planck 13.797);
     out: horizon 46.1 Gly (CMB source 45.2), JADES-GS-z14-0 at 285.6 Myr, supernovae 0.388 mag dimmer at z 0.5, vacuum 10^122.95, future doubling 12.15 Gyr, Hubble tension 4.89 sigma (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; rejects "observable radius 13.8 Gly", "always speeding up", "mostly matter"; CUMULATIVE LEDGER 1132 re-proved, 1123 faults caught, 0 unresolved (Chrome).
     New this shelf: house-name gate in gen_shelf.py, ensure_server before shoots, and the shoot now marks a page DRAW-ERROR when its script throws (it caught page 6).
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-cosmos"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-cosmos">\n'+css+'\n</style>\n<script id="eris-cosmos-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "cosmos_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXV: the expanding universe, form 6 | 1 | 6 + critic (cyan threads of a stretching universe)\n- in: Hubble\'s law, the critical density, stretched light, matter–radiation equality, the deceleration parameter, the onset of acceleration; centre: the age of the universe (13.791 Gyr by integration); out: the particle horizon (46.1 Gly), the earliest galaxy, supernova dimming, the vacuum energy problem, the far future, the Hubble tension (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1132/1123/0. Built by one generator under five gates.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
