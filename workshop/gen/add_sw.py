import json
S=json.load(open('spaceweather.json'))
css=r'''#spaceweather{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e8f4f0;background-image:radial-gradient(ellipse at 50% 0,rgba(90,255,154,.18),transparent 60%);border:3px solid #1a4a5a;border-radius:4px;box-shadow:0 0 0 6px #02060a,0 0 0 9px #1a4a5a,0 0 0 18px #e8f4f0,0 0 0 21px #02060a,0 12px 40px rgba(0,0,0,.45)}
#spaceweather h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(26,74,90,.35)}
#spaceweather .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #02060a;border-radius:2px;box-shadow:inset 0 0 0 5px #e8f4f0,inset 0 0 0 7px #1a4a5a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#spaceweather .eli5 b{color:#02060a}
#spaceweather .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#1a4a5a}
#spaceweather .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#spaceweather .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#spaceweather a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #02060a;transition:transform .15s}
#spaceweather a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #02060a}
#spaceweather a.s.vt{box-shadow:0 0 0 3px #02060a}
#spaceweather a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#02060a}
#spaceweather a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#spaceweather a.s small{display:block;color:#02060a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#spaceweather .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='spaceweather'; box.setAttribute('aria-label','Cellular Warfare XL: space weather, six in, the Dst ruler at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XL · Space Weather</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · the Sun reaches the ground</p><div class="eli5"><b>Like you’re five:</b> The Sun doesn’t just shine: it breathes out a wind of tiny charged particles, and sometimes it throws whole clouds of them at us. Six pages lead in: the wind itself, the magnetic bubble that shields Earth, the radiation belts a little satellite found in 1958, why the northern lights are green below and red above, the 1859 storm that set telegraph paper on fire, and the 1989 storm that switched off Quebec in ninety seconds. The middle page is the ruler every storm is measured on. Six pages lead out: thirty-eight satellites lost to a small storm, the night in May 2024 when everyone saw the aurora, a giant cloud that missed us in 2012, a burst the trees remember from the year 774, how much warning we get, and the big open question, when the next huge one comes, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#02060a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('cosmicrays')||document.getElementById('darkenergy')||document.getElementById('darkmatter'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_SPACEWEATHER={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+108 · 2026-12-09 · CELLULAR WARFARE XL, SPACE WEATHER (appended; nothing above edited). From the pasted fix list, item 39.5. Form 6 | 1 | 6 + critic. Folder spheres/spaceweather.
     in: solar wind 400 km/s, 5 /cm3: 4.33 days, 1.34 nPa; magnetopause 10.2 RE; Van Allen 1958: 10 MeV proton at L=1.5 gyrates 50 km; aurora 557.7 nm 2.223 eV, 630.0 nm 1.968 eV; Carrington 1859 17.6 h = 2361 km/s, about -900 nT; Quebec 1989 -589 nT, 6 million for 9 h;
     centre: Dst and the ring current, DPS: E_dip 8.39e17 J; -412 nT 1.66e16 J;
     out: Starlink 2022 38 of 49, density +50-125%; May 2024 G5, -412 nT, Ap 271; July 2012 near miss > 3000 km/s; Miyake 774 +1.2% 14C; L1 warning 63 min / 10.6 min; the next big one (AMBER);
     Fix 39.1: overlap gate counts filled discs as blocks, label-on-label at 10%. Fix 39.2: on-object labels marked or allow-listed. Fix 39.3: a stopped build undoes its own changes.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-spaceweather"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-spaceweather">\n'+css+'\n</style>\n<script id="eris-spaceweather-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "spaceweather_2026_12_09": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-09 · Cellular Warfare XL: space weather, form 6 | 1 | 6 + critic (the Sun reaches the ground)\n- in: the solar wind, the magnetopause, the Van Allen belts, the aurora, Carrington 1859, Quebec 1989; centre: the ring current and the Dst ruler; out: Starlink 2022, May 2024, the July 2012 near miss, the 774 tree rings, the L1 warning, the next big one (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger; every probe reads a declared measurement.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xl">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'spaceweather\',\'XL\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
