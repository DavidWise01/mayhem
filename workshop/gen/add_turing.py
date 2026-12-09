import json
S=json.load(open('turing.json'))
css=r'''#swiss{margin:28px 0 16px;padding:32px 34px 26px;color:#111;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;background:#fff;box-shadow:12px 12px 0 #111;border-top:12px solid #e3241b}
#swiss h2{margin:0 0 10px;font:700 46px/.95 "Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:-.03em;color:#111}#swiss h2 span{color:#0047bb}
#swiss .eli5{background:#ffd400;border-left:12px solid #e3241b;padding:14px 18px;margin:14px 0 18px;font-size:15.5px;line-height:1.55}#swiss .eli5 b{color:#e3241b}
#swiss .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#swiss .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#swiss a.s{display:block;text-decoration:none;color:#111;background:#fff;border:2px solid #111;box-shadow:4px 4px 0 #0047bb;transition:transform .15s}
#swiss a.s:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 #e3241b}
#swiss a.s.vt{box-shadow:4px 4px 0 #e3241b}
#swiss a.s iframe{width:100%;height:100px;border:0;border-bottom:2px solid #111;display:block;pointer-events:none;background:#e3241b}
#swiss a.s div{padding:4px 8px;font:700 11px/1.3 "Helvetica Neue",Arial,sans-serif}#swiss a.s small{display:block;color:#e3241b;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#swiss .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#111;padding:0 4px;border:1px solid #111}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='swiss'; box.setAttribute('aria-label','Alan Turing: thirteen sheets on machines, Enigma, evidence and morphogenesis, plus a pattern from nothing and the ledger');
    box.innerHTML='<h2>Alan <span>Turing</span></h2><div class="eli5"><b>Like you\\'re five:</b> Alan Turing imagined, in 1936, the simplest machine that could do any calculation at all: a strip of paper, a reader, and a card of rules. Every computer since is that idea in a box. In the war he helped break the Enigma code; after it he asked whether machines could think, and how a leopard gets its spots. These thirteen pages run his machines, break a real Enigma, weigh evidence the way he did and grow spots from nothing, each on a pattern grown fresh by his own chemistry. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('loom10')||document.getElementById('chrome60')||document.getElementById('press'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#e3241b'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_TURING={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+30 · 2026-12-04 · ALAN TURING (appended; nothing above edited). Style drawn at random: SWISS INTERNATIONAL.
     01 busy beavers (2: 6 steps/4 ones, 3: 6 ones, 4: 107/13), 02 the universal machine (one interpreter, two tables), 03 the diagonal,
     04 Enigma (AAAAA -> BDZGO; self-inverse; no letter to itself in 20,000), 05 the crib (true place always survives, 61% do), 06 decibans (sequential test, >95%),
     07 computable numbers (1,000 digits of sqrt 2), 08 zeta zeros (10 below 50, within 0.01), 09 morphogenesis (Turing instability at Dv/Du = 40, none at 1),
     10 sunflowers (nearest steps 55 and 89), 11 Church and Turing (Church numerals), 12 checking a large routine (153 assertions), 13 the key space (1.59e20);
     14 a pattern from nothing (Schnakenberg, 15 spots; equal diffusion stays blank), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +348 re-proved, -276 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT twice.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-turing"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-turing">\n'+css+'\n</style>\n<script id="eris-turing-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "turing_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Alan Turing (Swiss international)\n- 13 pages on Turing (machines, the universal machine, the diagonal, Enigma, cribs, decibans, computable numbers, zeta zeros, morphogenesis, phyllotaxis, Church, program proof, key space) plus one (01-14), each with a Turing pattern grown on load; page 14 grows a pattern from noise and carries the cumulative ledger (348 claims, 276 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
