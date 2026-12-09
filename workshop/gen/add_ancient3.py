import json
S=json.load(open('ancients3.json'))
css=r'''#ancientslots3{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f3dca0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #1f3fa0,0 0 0 9px #b5321a,0 0 0 18px #f3dca0,0 0 0 21px #1f3fa0,0 12px 40px rgba(0,0,0,.45)}
#ancientslots3 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#ancientslots3 .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #1f3fa0;border-radius:2px;box-shadow:inset 0 0 0 5px #f3dca0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#ancientslots3 .eli5 b{color:#1f3fa0}
#ancientslots3 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#ancientslots3 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#ancientslots3 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#ancientslots3 a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #1f3fa0;transition:transform .15s}
#ancientslots3 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1f3fa0}
#ancientslots3 a.s.vt{box-shadow:0 0 0 3px #1f3fa0}
#ancientslots3 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#1f3fa0}
#ancientslots3 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#ancientslots3 a.s small{display:block;color:#1f3fa0;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#ancientslots3 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='ancientslots3'; box.setAttribute('aria-label','The ancients III, 360 BCE to 720 CE: one person every 90 years, in the materials of their sources, plus the Ising model and the ledger');
    box.innerHTML='<h2>The Ancients III · 360 BCE → 720 CE</h2><p class="sub">one slot every 90 years · pottery, papyrus, bronze, bamboo, mosaic, palm leaf, vellum</p><div class="eli5"><b>Like you\\'re five:</b> Another walk through time, a stop every 90 years, across the turn from BC to AD (there was never a year zero!). You will meet spinning balls that make planets go backwards, a half moon that measures the Sun, the first angle table, a bronze computer full of gears from a shipwreck, an emperor\\'s perfect measuring cup that hides pi, a line through a triangle whose pieces multiply to exactly 1, four dots on a circle with a secret rule, a circle cut into 3,072 slices, a square root built from strips, a flat map of the sky where circles stay circles, a poem full of sines, a puzzle answer of 1151 and 120, and a 532-year wheel of Easter dates. Page 14 shows tiny magnets agreeing with their neighbours until the whole board points one way.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('ancientslots2')||document.getElementById('ancientslots')||document.getElementById('togethernest'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1f3fa0'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_ANCIENTSC={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+53 · 2026-12-05 · THE ANCIENTS III, 360 BCE - 720 CE (appended; nothing above edited). Asked for as "next". Style: each page in its source's material (pottery, papyrus, bronze, bamboo slips, mosaic, palm leaf, vellum); slot ruler as before.
     Flags: there is no year 0 (the slot after 90 BCE is 1 BCE / 1 CE, given to Liu Xin, 9 CE); the Antikythera maker is unnamed.
     -360 Eudoxus (hippopede 12 x 0.315 deg; Saturn retrograde 3.18 deg), -270 Aristarchus (87 deg -> 19.1; true 390), -180 Hipparchus (R = 3438; chords by halving), -90 Antikythera (64/38 x 48/24 x 127/32 = 254/19), 0 Liu Xin (pi 3.1547),
     90 Menelaus (ratios multiply to 1, flat and spherical), 180 Ptolemy (AC.BD = AB.CD + AD.BC), 270 Liu Hui (192-gon bounds; 3,072-gon 3.14159), 360 Theon (sqrt 4500 = 67;4,55), 450 Hypatia (stereographic: circles stay circles),
     540 Aryabhata (sine differences 22/24 exact, 2 off by 1), 630 Brahmagupta (1151^2 - 92*120^2 = 1; cyclic area), 720 Bede (Easter repeats after 532), 14 Ising (Onsager 0.986/0.911) vs too hot,
     a blind colony rejected, and the CUMULATIVE LEDGER, now +670 re-proved, -621 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-ancients3"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-ancients3">\n'+css+'\n</style>\n<script id="eris-ancients3-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "ancients3_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · The ancients III, 360 BCE - 720 CE (pottery, papyrus, bronze, bamboo, mosaic, palm leaf, vellum)\n- 13 canvases, one per 90-year slot: Eudoxus (hippopede, retrograde), Aristarchus (dichotomy), Hipparchus (chord table), the Antikythera maker (lunar gear train 254/19), Liu Xin (pi 3.1547; no year 0), Menelaus (transversal theorem), Ptolemy (cyclic quadrilateral), Liu Hui (polygon doubling), Theon (sexagesimal sqrt 4500), Hypatia (stereographic projection), Aryabhata (sine differences), Brahmagupta (Pell 92; cyclic area), Bede (532-year Easter cycle). Page 14: 2D Ising vs Onsager; cumulative ledger 670/621/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
