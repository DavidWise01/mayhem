import json
S=json.load(open('sexa.json'))
css=r'''#chrome60{margin:28px 0 16px;padding:28px 30px 24px;color:#1a1230;font-family:"Avenir Next","Helvetica Neue",Arial,sans-serif;border-radius:6px;background:linear-gradient(180deg,#ffffff 0%,#e3e7ec 18%,#c3c9d1 50%,#e9ecf0 82%,#ffffff 100%);box-shadow:0 0 0 2px #fff,0 0 0 5px #8a929c,0 0 26px rgba(123,44,255,.55),0 12px 34px rgba(255,59,31,.4)}
#chrome60 h2{margin:0 0 8px;font:800 42px/1 "Avenir Next",Arial,sans-serif;background:linear-gradient(180deg,#fff 0%,#b9c0c9 38%,#3b3f46 50%,#9aa3ad 62%,#fff 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 1px #3b3f46)}#chrome60 h2 span{background:linear-gradient(90deg,#7b2cff,#ff3b1f);-webkit-background-clip:text;background-clip:text}
#chrome60 .eli5{background:linear-gradient(135deg,rgba(123,44,255,.12),rgba(255,59,31,.12));border:2px solid #7b2cff;outline:2px solid #ff3b1f;outline-offset:3px;padding:14px 18px;margin:14px 0 18px;font-size:15px;line-height:1.55}#chrome60 .eli5 b{color:#7b2cff}
#chrome60 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#chrome60 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#chrome60 a.s{display:block;text-decoration:none;color:#1a1230;background:#f4f6f8;border:1px solid #8a929c;border-radius:4px;box-shadow:0 0 10px rgba(123,44,255,.35);transition:transform .15s}
#chrome60 a.s:hover{transform:translateY(-2px);box-shadow:0 0 16px rgba(255,59,31,.6)}
#chrome60 a.s.vt{box-shadow:0 0 12px rgba(255,59,31,.6)}
#chrome60 a.s iframe{width:100%;height:100px;border:0;border-bottom:1px solid #8a929c;display:block;pointer-events:none;background:#2b2f36}
#chrome60 a.s div{padding:4px 8px;font:700 11px/1.3 "Avenir Next",Arial,sans-serif}#chrome60 a.s small{display:block;color:#7b2cff;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#chrome60 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1a1230;padding:0 4px;border:1px solid #3b3f46}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='chrome60'; box.setAttribute('aria-label','Base 60: thirteen tablets on Babylonian sexagesimal numbers around Enheduanna and her 42 Temple Hymns, plus the silver of Ur and the ledger');
    box.innerHTML='<h2>Base 60 · <span>the 42 Temple Hymns</span></h2><div class="eli5"><b>Like you\\'re five:</b> about 4,300 years ago, in the city of Ur, lived Enheduanna: the daughter of King Sargon, the high priestess of the moon god, and the first author in history whose name we know. She gathered 42 hymns, one for each temple in her land. Her people counted in sixties, not tens, and that is why an hour still has 60 minutes and a circle 360 degrees. These thirteen pages show how counting in sixties works and what the Babylonians did with it (square roots, right triangles, the moon\\'s month), each on a made-up clay tablet seen in chrome, infrared or ultraviolet light. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='TABLET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('press')||document.getElementById('dots')||document.getElementById('batik'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#2b2f36'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_SEXA={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+28 · 2026-12-04 · BASE 60 + ENHEDUANNA'S 42 TEMPLE HYMNS (appended; nothing above edited). Style chosen by him: CHROME ; INFRA ; ULTRA.
     01 place value (50,000 round trips), 02 why sixty (12 divisors, most up to 60), 03 the reciprocal table (30 entries exact; 7, 11, 13, 14 refused),
     04 YBC 7289 (1;24,51,10, error 6e-7; 30x = 42;25,35), 05 Plimpton 322 (15 rows from regular p/q), 06 average-and-repeat (577/408),
     07 the 42 hymns (1/42 = 0;1,(25,42,51) repeating), 08 Nanna's month (29;31,50,8,20 d, 0.46 s off), 09 19 years / 235 months (2.1 h),
     10 sixty on your wrist, 11 no zero no point ("1 30" read five ways), 12 dividing by multiplying (refuses 7), 13 regular numbers (33 vs 14);
     14 the silver of Ur (fair random trades -> exponential wealth, Gini 0.47, 61% below mean; even-split control Gini 0), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +320 re-proved, -246 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT twice, 0 script errors.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-sexa"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-sexa">\n'+css+'\n</style>\n<script id="eris-sexa-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "sexa_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Base 60 and the 42 Temple Hymns (chrome; infra; ultra)\n- 13 pages on sexagesimal numbers around Enheduanna (Ur, c. 2285-2250 BCE) plus one (01-14), each with a generated cuneiform tablet imaged in chrome, infrared or ultraviolet false colour; page 14 is the silver of Ur (kinetic exchange model) and carries the cumulative ledger (320 claims, 246 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
