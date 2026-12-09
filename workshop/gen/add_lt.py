import json
S=json.load(open('lightning.json'))
css=r'''#lightning{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#efeaf8;background-image:radial-gradient(ellipse at 50% 0,rgba(200,182,255,.2),transparent 60%);border:3px solid #3a2a6a;border-radius:4px;box-shadow:0 0 0 6px #05030c,0 0 0 9px #3a2a6a,0 0 0 18px #efeaf8,0 0 0 21px #05030c,0 12px 40px rgba(0,0,0,.45)}
#lightning h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(58,42,106,.35)}
#lightning .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #05030c;border-radius:2px;box-shadow:inset 0 0 0 5px #efeaf8,inset 0 0 0 7px #3a2a6a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#lightning .eli5 b{color:#05030c}
#lightning .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#3a2a6a}
#lightning .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#lightning .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#lightning a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #05030c;transition:transform .15s}
#lightning a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #05030c}
#lightning a.s.vt{box-shadow:0 0 0 3px #05030c}
#lightning a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#05030c}
#lightning a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#lightning a.s small{display:block;color:#05030c;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#lightning .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='lightning'; box.setAttribute('aria-label','Cellular Warfare XLI: lightning, six in, the breakdown threshold at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XLI · Lightning</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · the air gets easier to break</p><div class="eli5"><b>Like you’re five:</b> Lightning is a giant spark between a cloud and the ground. Six pages lead in: Franklin’s kite and the pointed rod, how ice rubbing ice charges a cloud, the faint leader that feels its way down, the flash that is five times hotter than the Sun’s surface, why thunder booms and how to count how far away it is, and why lightning flickers. The middle page is the big secret: thin air is much easier to break than thick air. Six pages lead out: red sprites high above storms, glowing rings called elves, gamma rays from thunderstorms, a single flash 829 kilometres long, lightning that strikes from a blue sky, and ball lightning, which nobody can explain yet, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#05030c'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('spaceweather')||document.getElementById('cosmicrays')||document.getElementById('darkenergy'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_LIGHTNING={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+109 · 2026-12-09 · CELLULAR WARFARE XLI, LIGHTNING (appended; nothing above edited). From the pasted fix list, item 40.5. Form 6 | 1 | 6 + critic. Folder spheres/lightning.
     in: Franklin 1752, rod h/r 1000: 10 kV/m to 10 MV/m; cloud 5 C at 100 MV = 5e8 J; leader 200 km/s, 5 km in 25 ms; return stroke 30 kA, 30000 K = 5.2 x Sun; thunder 2.92 s/km; flicker 4 strokes 120 ms;
     centre: breakdown 3 MV/m x exp(-h/7.2 km): 374 kV/m at 15 km, 90 V/m at 75 km;
     out: sprites 1989 50-90 km; elves 572 km ring in 1 ms; TGF 1994 runaway 0.28 MV/m; megaflash 829 km 7.4 s (2017, WMO 2025); bolt from the blue 10 km; ball lightning (AMBER);
     Fix 40.1: line test uses the glyph core. Fix 40.2: drawings report counts, the gate checks captions. Fix 40.3: wrapper names checked up the exec chain.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-lightning"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-lightning">\n'+css+'\n</style>\n<script id="eris-lightning-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "lightning_2026_12_09": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-09 · Cellular Warfare XLI: lightning, form 6 | 1 | 6 + critic (the air gets easier to break)\n- in: Franklin and the rod, the charged cloud, the stepped leader, the return stroke, thunder, the flicker; centre: the breakdown threshold against height; out: sprites, elves, gamma-ray flashes, the 829 km megaflash, the bolt from the blue, ball lightning (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger; every probe reads a declared measurement.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xli">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'lightning\',\'XLI\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
