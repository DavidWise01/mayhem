import json
S=json.load(open('halfsteps4.json'))
css=r'''#halfsteps8{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f3dca0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #1f3fa0,0 0 0 9px #b5321a,0 0 0 18px #f3dca0,0 0 0 21px #1f3fa0,0 12px 40px rgba(0,0,0,.45)}
#halfsteps8 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#halfsteps8 .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #1f3fa0;border-radius:2px;box-shadow:inset 0 0 0 5px #f3dca0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#halfsteps8 .eli5 b{color:#1f3fa0}
#halfsteps8 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#halfsteps8 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#halfsteps8 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#halfsteps8 a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #1f3fa0;transition:transform .15s}
#halfsteps8 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1f3fa0}
#halfsteps8 a.s.vt{box-shadow:0 0 0 3px #1f3fa0}
#halfsteps8 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#1f3fa0}
#halfsteps8 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#halfsteps8 a.s small{display:block;color:#1f3fa0;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#halfsteps8 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='halfsteps8'; box.setAttribute('aria-label','Half-steps IV, 2565 to 1485 BCE, the thin end: one king, official, builder or artifact every 90 years between the earlier slots, plus random Boolean networks and the ledger');
    box.innerHTML='<h2>Half-Steps IV · 2565 → 1485 BCE</h2><p class="sub">the thin end · stone, clay, papyrus, coffin wood, leather</p><div class="eli5"><b>Like you\\'re five:</b> The oldest half-way stops of all. So long ago that almost nobody\\'s name survives, so the stops are a king\\'s pyramid, a ring of stones, a boat, a coffin lid, a clay tablet. You will meet a pyramid that changed its angle halfway up, a stone circle that points at the midsummer sunrise, numbers that cost four times the clay with no zero, a boat that sinks a little for each tonne, years counted in cows, stone weights that count in binary, star clocks painted inside coffins, grain measured in halves of halves, pi as three and an eighth, fifteen secret right triangles, Venus dancing every eight years, a leather cheat sheet of fractions, and a shadow clock. Page 14 shows random switches that fall into order all by themselves.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('halfsteps7')||document.getElementById('halfsteps6')||document.getElementById('halfsteps5'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1f3fa0'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_HALFSTEPSD={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+58 · 2026-12-05 · HALF-STEPS IV, 2565 - 1485 BCE, THE THIN END (appended; nothing above edited). Asked for as "next". Style: carved stone, clay, papyrus, painted coffin wood, leather; half-slot ruler.
     Flags: no named mathematician survives for most slots (kings' works, officials, builders, artifacts; each page says which); 2655 BCE left out; Weni's barge and the Harappan weights are models (AMBER); the Harappan slot is placement by convenience; sources already used in batch I not reused.
     -2565 Sneferu (bent summit 105.4 vs 104.71 m), -2475 Stonehenge (sunrise az 49.68), -2385 Ebla (18.00 marks vs 3.89 digits), -2295 Weni (258 t per cubit draft), -2205 Pepi II (31st count -> year 62), -2115 Harappa (binary 1-127), -2025 Asyut (39.3 min per decade),
     -1935 Hekanakht (320 ro = 5 x 64), -1845 Susa (pi 3;7,30), -1755 Plimpton 322 (15 triples, regular sides), -1665 Ammisaduqa (5 x 583.92 ~ 8 yr), -1575 Leather Roll (8 sums exact), -1485 Thutmose III (shadow marks 9.3x uneven),
     14 random Boolean networks K=2 vs K=4, a blind colony rejected, and the CUMULATIVE LEDGER, now +740 re-proved, -696 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-halfsteps8"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-halfsteps8">\n'+css+'\n</style>\n<script id="eris-halfsteps8-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "halfsteps4_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Half-steps IV, 2565-1485 BCE, the thin end (stone, clay, papyrus, coffin wood, leather)\n- 13 canvases: Sneferu (Bent Pyramid), Stonehenge builders (midsummer azimuth), Ebla scribes (additive numerals), Weni (barge displacement, model), Pepi II (cattle-count years), Harappan weights (binary, model), Asyut star clocks (decans), Hekanakht (hekat fractions), Susa (pi 3 1/8), Plimpton 322 (triples), Ammisaduqa (Venus 5:8), Leather Roll (unit fractions), Thutmose III (shadow clock). Page 14: random Boolean networks; cumulative ledger 740/696/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
