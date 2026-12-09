import json
S=json.load(open('dante.json'))
css=r'''#infernoleaf{margin:28px 0 16px;padding:32px 34px 26px;color:#2b1a10;font-family:"EB Garamond",Georgia,serif;background-color:#f4e6c6;background-image:radial-gradient(ellipse at 8% 12%,rgba(138,90,42,.15),transparent 40%),linear-gradient(90deg,transparent 14px,rgba(63,127,74,.6) 14px 18px,transparent 18px);border:3px solid #2b1a10;box-shadow:0 0 0 7px #e8b923,0 0 0 10px #2b1a10,0 0 0 20px #f4e6c6,0 0 0 24px #c2557a,0 12px 40px rgba(0,0,0,.35)}
#infernoleaf h2{margin:0 0 10px;text-align:center;font:600 52px/1.04 "UnifrakturMaguntia","EB Garamond",Georgia,serif;color:#2a3f9e;text-shadow:1px 1px 0 #e8b923}
#infernoleaf .eli5{background:#fffaf0;color:#2b1a10;background:#fffaf0;border:3px solid #2a3f9e;border-radius:2px;box-shadow:inset 0 0 0 5px #f4e6c6,inset 0 0 0 7px #e8b923;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#infernoleaf .eli5 b{color:#d2401e}
#infernoleaf .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#infernoleaf .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#infernoleaf a.s{display:block;text-decoration:none;color:#2b1a10;background:#fffaf0;border:3px solid #2b1a10;border-radius:6px;box-shadow:0 0 0 3px #d2401e;transition:transform .15s}
#infernoleaf a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #d2401e}
#infernoleaf a.s.vt{box-shadow:0 0 0 3px #d2401e}
#infernoleaf a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2b1a10;display:block;pointer-events:none;background:#d2401e}
#infernoleaf a.s div{padding:4px 8px;font:700 12px/1.3 "EB Garamond",Georgia,serif}#infernoleaf a.s small{display:block;color:#d2401e;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#infernoleaf .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2b1a10;padding:0 4px;border:1px solid #2b1a10}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='infernoleaf'; box.setAttribute('aria-label','Dante’s Inferno, poetic, statistical, semantic and alchemical: thirteen illuminated leaves, from terza rima and the eleven-syllable line to word counts, fire and ice, Virgil’s names, the false florin, the frozen lake, the cone of Hell and the Earth’s centre, plus the starlings and the ledger');
    box.innerHTML='<h2>Dante’s Inferno</h2><div class="eli5"><b>Like you\\'re five:</b> Dante wrote a giant poem, 700 years ago, about walking down through Hell, a huge funnel going all the way to the middle of the Earth. These thirteen pages check it four ways. As a poem: rhymes that chain together, eleven beats in every line, everything in threes. With counting: which words come most often, how new words keep turning up, and a dice machine that writes fake Italian. By meaning: fire words in the middle of Hell and ice words at the bottom, and a computer figuring out that leader and master are the same guide. And with alchemy and science: catching fake gold coins in water, a lake freezing, how big Hell would be, why Lucifer would be crushed by his own weight, and falling through the middle of the Earth. Each page looks like an old hand-painted book and starts with a little three-line rhyme. On the fourteenth, birds fly together with no leader, then every page this world has ever built is re-checked.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('newtonfolio')||document.getElementById('babbageplate')||document.getElementById('dotzeta'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#d2401e'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_DANTE={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+46 · 2026-12-05 · DANTE'S INFERNO: POETIC, STATISTICAL, SEMANTIC, ALCHEMICAL (appended; nothing above edited). Asked for as "next do dantes inferno , poetic, stoatic, semantic and alchemical", pages in the subject's own style: a FOURTEENTH-CENTURY ILLUMINATED COMMEDIA, each page headed by an original tercet, the fourteen chained in terza rima. Block id checked unique.
     01 terza rima (99.2% of 3,124 rhyme pairs), 02 the eleven-syllable line (73.6% exactly 11, 96.5% 10-12), 03 the numbers of three (34 cantos, all 3k+1, 4,720 lines), 04 Zipf (slope -1.04), 05 Heaps (0.73), 06 chance writes Tuscan (3.93, 3.11, 2.63, 2.20 bits),
     07 fire and ice (21 of 27 ice words in the last 4 cantos, p < 0.001), 08 Virgil's many names (duca's nearest word: maestro), 09 the counterfeit florin (Archimedes catches 100%), 10 congelation (ice ∝ t^0.50), 11 the cone of Hell (1/14.9 of the Earth), 12 Lucifer and the square-cube law (221 MPa), 13 through the centre (42.2 min);
     14 the starlings of canto V (order 0.92, 0.91, 0.91 vs control 0.02-0.06), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +572 re-proved, -516 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''










s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-dante"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-dante">\n'+css+'\n</style>\n<script id="eris-dante-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "dante_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Dante, Inferno: poetic, statistical, semantic, alchemical (illuminated manuscript)\n- 13 canvases on the Inferno, checked against its Italian text (34 cantos, 4,720 lines): terza rima, the eleven-syllable line, numbers of three, Zipf law, Heaps law, letter entropy and a Markov babbler, fire and ice words, distributional semantics of Virgil names, the counterfeit florin by hydrostatic weighing, Stefan freezing of Cocytus, the cone of Hell, the square-cube law for Lucifer, a fall through the Earth centre; plus one (01-14), each on an original manuscript leaf drawn on load and headed by an original English tercet chained in terza rima; page 14 is the Vicsek flock of canto V starlings against a no-alignment control and carries the cumulative ledger (572 claims, 516 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
