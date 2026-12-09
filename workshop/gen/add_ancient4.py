import json
S=json.load(open('ancients4.json'))
css=r'''#ancientslots4{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f3dca0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #1f3fa0,0 0 0 9px #b5321a,0 0 0 18px #f3dca0,0 0 0 21px #1f3fa0,0 12px 40px rgba(0,0,0,.45)}
#ancientslots4 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#ancientslots4 .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #1f3fa0;border-radius:2px;box-shadow:inset 0 0 0 5px #f3dca0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#ancientslots4 .eli5 b{color:#1f3fa0}
#ancientslots4 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#ancientslots4 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#ancientslots4 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#ancientslots4 a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #1f3fa0;transition:transform .15s}
#ancientslots4 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1f3fa0}
#ancientslots4 a.s.vt{box-shadow:0 0 0 3px #1f3fa0}
#ancientslots4 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#1f3fa0}
#ancientslots4 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#ancientslots4 a.s small{display:block;color:#1f3fa0;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#ancientslots4 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='ancientslots4'; box.setAttribute('aria-label','Slots IV, 810 to 1890: one person every 90 years, in the materials of their sources, plus percolation and the ledger');
    box.innerHTML='<h2>Slots IV · 810 → 1890</h2><p class="sub">one slot every 90 years · glazed tile, palm leaf, vellum, print</p><div class="eli5"><b>Like you\\'re five:</b> A thousand more years, a stop every 90. You will meet the man whose name became the word algorithm, a pair of friendly numbers, the sine of a tiny angle, a calendar better than ours, a puzzle answer nearly two billion long, a little wheel rolling inside a big one that draws a straight line, a sum that never stops growing, pi to sixteen places, a maths duel over cube puzzles, two runners who invented logarithms, why the casino always wins, a 17-sided shape drawn with ruler and compass, and the discovery of chaos. Page 14 shows how a path across a board appears all at once, when just enough squares are open.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('ancientslots3')||document.getElementById('ancientslots2')||document.getElementById('ancientslots'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1f3fa0'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_ANCIENTSD={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+54 · 2026-12-05 · SLOTS IV, 810 - 1890 (appended; nothing above edited). Asked for as "next". Style: each page in its source's material (Islamic glazed tile, palm leaf, vellum, early print); slot ruler as before.
     Skipped because this world already has them: Newton, Kepler, Fibonacci; their slots go to the nearest other name.
     810 al-Khwarizmi (completing the square, x = 3), 900 Thabit ibn Qurra (amicable rule: n = 2, 4, 7), 990 Abu'l-Wafa (sin 1/2 deg to 8 places), 1080 Omar Khayyam (8/33: a day per 4,269 yr), 1170 Bhaskara II (chakravala: 1766319049, 226153980),
     1260 al-Tusi (couple: straight line from circles), 1350 Oresme (harmonic series diverges), 1440 al-Kashi (pi to 16 decimals, 3*2^28 sides), 1530 Tartaglia (cubic formula; sqrt(-121)), 1620 Napier (two runners make a logarithm),
     1710 Jacob Bernoulli (25,550 draws: 0.99996), 1800 Gauss (reciprocity, 1,830 pairs; 17-gon), 1890 Poincare (chaos: rate ~0.1 at E = 1/6), 14 percolation (threshold ~0.593) vs too sparse,
     a blind colony rejected, and the CUMULATIVE LEDGER, now +684 re-proved, -636 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-ancients4"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-ancients4">\n'+css+'\n</style>\n<script id="eris-ancients4-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "slots4_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Slots IV, 810-1890 (glazed tile, palm leaf, vellum, print)\n- 13 canvases, one per 90-year slot: al-Khwarizmi (completing the square), Thabit ibn Qurra (amicable numbers), Abu\'l-Wafa (sin 1/2 degree), Omar Khayyam (Jalali calendar), Bhaskara II (chakravala, N = 61), al-Tusi (Tusi couple), Oresme (harmonic series), al-Kashi (pi to 16 decimals), Tartaglia (cubic), Napier (logarithms), Jacob Bernoulli (law of large numbers), Gauss (reciprocity, 17-gon), Poincare (chaos, Henon-Heiles). Page 14: site percolation; cumulative ledger 684/636/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
