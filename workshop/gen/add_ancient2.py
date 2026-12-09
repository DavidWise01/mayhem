import json
S=json.load(open('ancients2.json'))
css=r'''#ancientslots2{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f3dca0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #1f3fa0,0 0 0 9px #b5321a,0 0 0 18px #f3dca0,0 0 0 21px #1f3fa0,0 12px 40px rgba(0,0,0,.45)}
#ancientslots2 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#ancientslots2 .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #1f3fa0;border-radius:2px;box-shadow:inset 0 0 0 5px #f3dca0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#ancientslots2 .eli5 b{color:#1f3fa0}
#ancientslots2 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#ancientslots2 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#ancientslots2 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#ancientslots2 a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #1f3fa0;transition:transform .15s}
#ancientslots2 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1f3fa0}
#ancientslots2 a.s.vt{box-shadow:0 0 0 3px #1f3fa0}
#ancientslots2 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#1f3fa0}
#ancientslots2 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#ancientslots2 a.s small{display:block;color:#1f3fa0;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#ancientslots2 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='ancientslots2'; box.setAttribute('aria-label','The ancients II, 1530 to 450 BCE: one person every 90 years, in the materials of their sources, plus Kuramoto oscillators and the ledger');
    box.innerHTML='<h2>The Ancients II · 1530 → 450 BCE</h2><p class="sub">one slot every 90 years · papyrus, bone, bronze, palm leaf, clay and pottery</p><div class="eli5"><b>Like you\\'re five:</b> We kept walking forward through time, stopping every 90 years, and this time the world gets bigger: Egypt, China, India, Babylon and Greece. You will meet a man who built a water clock that keeps fair hours, a calendar of 365 days that slowly wandered through the seasons, a measuring stick carved into sixteenths, two wheels of day names that meet every 60 days, a stick whose shadow measures the seasons, a giant bronze bowl that might say pi is 3, a priest who wrote the square root of 2 with a cord, eclipses that come back every 18 years, a shadow that measured a pyramid, a musical puzzle that never quite closes, and a crescent shape with exactly the area of a triangle. Some of these people are half-legend, and the pages say so. Page 14 shows how clocks that nudge each other fall into step all by themselves.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('ancientslots')||document.getElementById('togethernest')||document.getElementById('kelvindial'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1f3fa0'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_ANCIENTSB={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+52 · 2026-12-05 · THE ANCIENTS II, 1530-450 BCE (appended; nothing above edited). Asked for as "next" after the first thirteen 90-year slots. Style: each page in the material of its source (papyrus, oracle bone, bronze, palm leaf, clay, black-figure pottery); slot ruler as before.
     Flags: Duke of Zhou is legend (text a thousand years later); Lagadha's date is uncertain by centuries; Amenemhet an official, Hiram a craftsman, Nabonassar a king, none mathematicians.
     1530 Amenemhet (water clock: r^4 ~ h, 0.00% vs 10.0%), 1440 Senenmut (365 = 36x10+5; Sothic 1,460), 1350 Maya (cubit rod; lcm 2..16 = 720,720), 1260 Hori (ramp 1,204,500 cubic cubits), 1170 Wu Ding's diviners (60-day cycle, 60 of 120 pairs),
     1080 Duke of Zhou (gnomon 1.50 / 12.93 chi; 3-4-5), 990 Hiram (pi = 3 or a 0.225-cubit wall), 900 Lagadha (1,830 days, 62 and 67 months), 810 Baudhayana (577/408), 720 Nabonassar (saros 223/242/239 within 0.22 d),
     630 Thales (semicircle angle; pyramid 146.6 m), 540 Pythagoras (158 triples; comma 23.46 cents), 450 Hippocrates of Chios (lune = 1/2), 14 Kuramoto (r = sqrt(1 - Kc/K) to 0.005) vs uncoupled,
     a blind colony rejected, and the CUMULATIVE LEDGER, now +656 re-proved, -606 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-ancients2"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-ancients2">\n'+css+'\n</style>\n<script id="eris-ancients2-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "ancients2_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · The ancients II, 1530-450 BCE (papyrus, bone, bronze, palm leaf, clay, pottery)\n- 13 canvases, one per 90-year slot: Amenemhet (outflow clepsydra), Senenmut (civil year, Sothic cycle), Maya (cubit rod subdivisions), Hori (ramp volume), Wu Ding\'s diviners (sexagenary cycle), Duke of Zhou (gnomon shadows, gougu; legend), Hiram (molten sea and pi), Lagadha (Vedanga Jyotisha yuga), Baudhayana (577/408), Nabonassar (saros), Thales (semicircle; pyramid shadow), Pythagoras (triples; comma), Hippocrates of Chios (lune). Page 14: Kuramoto synchrony; cumulative ledger 656/606/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
