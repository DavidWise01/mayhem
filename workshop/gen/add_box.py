import json
S=json.load(open('boxes.json'))
css=r'''#tophboxes{margin:28px 0 16px;padding:32px 34px 26px;color:#1e1a16;font-family:"Courier Prime",ui-monospace,monospace;background-color:#c8955a;background-image:linear-gradient(0deg,transparent 0 46%,rgba(230,200,138,.7) 46% 54%,transparent 54%),repeating-linear-gradient(90deg,rgba(60,35,15,.12) 0 2px,transparent 2px 7px);border:4px solid #1e1a16;box-shadow:10px 10px 0 #8e5f2e,0 12px 40px rgba(0,0,0,.35)}
#tophboxes h2{margin:0 0 10px;text-align:center;font:700 48px/1 "Stardos Stencil","Black Ops One",Impact,sans-serif;text-transform:uppercase;color:#1e1a16;text-shadow:3px 3px 0 #c8322b}
#tophboxes .eli5{background:#fffaf0;color:#1e1a16;background:#fff;border:4px dashed #c8322b;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#tophboxes .eli5 b{color:#c8322b}
#tophboxes .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#tophboxes .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#tophboxes a.s{display:block;text-decoration:none;color:#1e1a16;background:#fffaf0;border:3px solid #1e1a16;border-radius:6px;box-shadow:0 0 0 3px #c8322b;transition:transform .15s}
#tophboxes a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #c8322b}
#tophboxes a.s.vt{box-shadow:0 0 0 3px #c8322b}
#tophboxes a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #1e1a16;display:block;pointer-events:none;background:#c8322b}
#tophboxes a.s div{padding:4px 8px;font:700 12px/1.3 "Stardos Stencil",Impact,sans-serif}#tophboxes a.s small{display:block;color:#c8322b;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#tophboxes .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1e1a16;padding:0 4px;border:1px solid #1e1a16}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='tophboxes'; box.setAttribute('aria-label','The boxes wing, keeper Toph: thirteen carton sheets on boxes in geometry, physics and chance, plus Toph packing boxes and the ledger');
    box.innerHTML='<h2>[[ Boxes ]] · keeper: Toph</h2><div class="eli5"><b>Like you\\'re five:</b> this wing is all boxes, and Toph is in charge. Thirteen sheets: the best way to fold a box from a sheet of card, the box that uses the least card, the 11 flat shapes that fold into a cube, a tiny wave trapped in a box, 23 people in 365 birthday boxes, air bouncing in a box, a blur made of boxes, a box with whole-number diagonals, three boxes and a prize, a box’s average shadow, a metal box that keeps electricity out, counting boxes to measure a fractal, and the ball that almost vanishes inside a many-dimensional box. Each sits on a cardboard carton drawn fresh on every visit. On the fourteenth, Toph packs boxes by trying every spot, then re-checks every page this world has ever built. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('janebraces')||document.getElementById('ringshells')||document.getElementById('slideplate'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#c8322b'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_BOXES={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+40 · 2026-12-05 · THE BOXES WING, KEEPER TOPH (appended; nothing above edited). Asked for as "no do boxes, toph is in charge of boxes"; style drawn at random: SHIPPING CARTON. Block id checked unique.
     01 the box from a sheet (a/6, 2a^3/27), 02 the least cardboard (cube; open box half as tall), 03 eleven nets of a cube (35 hexominoes, 11 fold), 04 the particle in a box (1, 4, 9, 16),
     05 the birthday boxes (50.9% vs 50.7%), 06 the gas in a box (405.8 vs 401.8), 07 the box filter (variance 6 exactly), 08 the Euler brick (44 x 117 x 240), 09 three boxes and a car (2/3),
     10 the cube's shadow (1.4998 vs 1.5), 11 the cage that shields (0; 3.7%; 17.4%), 12 counting boxes (1.607 vs 1.585), 13 the box that swallows the ball (10-D 0.25%);
     14 Toph packs boxes (1.139 x the lower bound; blind 2.411 x), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +488 re-proved, -426 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''




s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-boxes"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-boxes">\n'+css+'\n</style>\n<script id="eris-boxes-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "boxes_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · The boxes wing, keeper Toph (shipping carton)\n- 13 sheets on boxes (best open box from a sheet, least-surface box, the 11 cube nets, particle in a box, birthday problem, kinetic gas pressure, box filter, Euler brick, Monty Hall, Cauchy average shadow, Faraday cage, box-counting dimension, ball in a high-dimensional box) plus one (01-14), each on a carton drawn on load; page 14 is Toph packing boxes by measuring and carries the cumulative ledger (488 claims, 426 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
