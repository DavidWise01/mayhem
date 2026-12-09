import json
S=json.load(open('ancients.json'))
css=r'''#ancientslots{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f3dca0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #1f3fa0,0 0 0 9px #b5321a,0 0 0 18px #f3dca0,0 0 0 21px #1f3fa0,0 12px 40px rgba(0,0,0,.45)}
#ancientslots h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#ancientslots .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #1f3fa0;border-radius:2px;box-shadow:inset 0 0 0 5px #f3dca0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#ancientslots .eli5 b{color:#1f3fa0}
#ancientslots .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#ancientslots .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#ancientslots .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#ancientslots a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #1f3fa0;transition:transform .15s}
#ancientslots a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1f3fa0}
#ancientslots a.s.vt{box-shadow:0 0 0 3px #1f3fa0}
#ancientslots a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#1f3fa0}
#ancientslots a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#ancientslots a.s small{display:block;color:#1f3fa0;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#ancientslots .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='ancientslots'; box.setAttribute('aria-label','The ancients, 2700 to 1620 BCE: one person or named source every 90 years, thirteen pages on papyrus and clay plus the naming game and the ledger');
    box.innerHTML='<h2>The Ancients · 2700 → 1620 BCE</h2><p class="sub">one slot every 90 years · papyrus and clay</p><div class="eli5"><b>Like you\\'re five:</b> We went back almost five thousand years and stopped every 90 years to meet whoever was doing maths. Very few names survive from that long ago, so sometimes the person is just “the student who wrote this clay tablet”. You will meet the man who built the first pyramid out of six giant steps; the builder whose slope hides the circle number by accident; scribes who shared a huge grain store between workers and measured wonky fields; a moon priestess whose calendar slipped 11 days a year; kings whose scribes counted in sixties and wrote numbers that float; Egyptians who multiplied by doubling, which is secretly binary; a scribe who found the exact volume of a pyramid with its top cut off; a student who wrote the square root of 2 to six decimal places; and Ahmes, the first person named as a maths writer. Page 14 shows how a whole crowd can agree on one word, with nobody in charge. Every page checks its own maths when you open it.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('togethernest')||document.getElementById('kelvindial')||document.getElementById('casimirgap'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1f3fa0'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_ANCIENTS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+51 · 2026-12-05 · THE ANCIENTS, 2700-1620 BCE (appended; nothing above edited). Asked for as "start at 2700 bce and pick one math person every 90 years, start the first 13 + 1". Style: PAPYRUS AND CLAY in the manner of the sources; each page has a slot ruler (90-year slot in red, attested date in blue).
     Flag: no mathematician is named before c. 2650 BCE and few after; slots with nobody named go to the scribe of a named tablet or papyrus; Enheduanna is a priestess-poet, not a mathematician (nearest named person whose office ran on counting).
     2700 Imhotep (step volume (n+1)(2n+1)/6n^2), 2610 Hemiunu (seked 5.5: perimeter/height 44/7), 2520 Shuruppak scribe (1,152,000/7 = 164,571 r 3 in base 60), 2430 Lagash surveyor (never below true area, +2.6%),
     2340 Enheduanna (lunar year 10.875 d short; 360 highly composite), 2250 Sargon's scribes (30 regular numbers 2-81; Akkadian factors all regular), 2160 Gudea (lcm 2..6 = 60; area by s^2), 2070 Shulgi (floating base-60, 600/600),
     1980 Reisner scribe (doubling = binary), 1890 Moscow scribe (frustum 56, exact), 1800 Hammurabi (doubling 3;47,13,20 vs 3.8018), 1710 YBC 7289 (1;24,51,10 = 577/408 cut), 1620 Ahmes (2/n exact, pi 256/81, 19,607),
     14 the naming game (one word from talk alone; time toward N^1.5) vs listeners who never adopt, a blind colony rejected, and the CUMULATIVE LEDGER, now +642 re-proved, -591 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-ancients"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-ancients">\n'+css+'\n</style>\n<script id="eris-ancients-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "ancients_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · The ancients, 2700-1620 BCE (papyrus and clay)\n- 13 canvases, one per 90-year slot: Imhotep (stepped pyramid volume), Hemiunu (seked and 44/7), the Shuruppak scribe (base-60 long division by 7), the Lagash surveyor (surveyors formula bound), Enheduanna (lunar year; 360 highly composite), Sargon\'s scribes (regular numbers), Gudea (lcm 60; scale plans), Shulgi (floating sexagesimal), the Reisner scribe (doubling = binary), the Moscow scribe (frustum), Hammurabi (compound doubling 3;47,13,20), YBC 7289 (root 2), Ahmes (2/n table, 256/81, 19,607). Page 14: the naming game; cumulative ledger 642/591/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
