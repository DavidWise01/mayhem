import json
S=json.load(open('toroids.json'))
css=r'''#patriciarings{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1d14;font-family:"Cormorant Garamond",Georgia,serif;background:linear-gradient(180deg,#f8eed2,#efdfb6);border:3px solid #2a1d14;outline:6px solid #d4a52a;outline-offset:4px;box-shadow:0 0 0 16px #1f7a4a,0 0 0 20px #d4a52a,0 12px 40px rgba(0,0,0,.4)}
#patriciarings h2{margin:0 0 10px;text-align:center;font:400 46px/1.05 "Uncial Antiqua","Cormorant Garamond",Georgia,serif;color:#1f4e9c;text-shadow:2px 2px 0 #d4a52a}
#patriciarings .eli5{background:#fffaf0;color:#2a1d14;background:#fffaf0;border:3px solid #2a1d14;box-shadow:inset 0 0 0 5px #f8eed2,inset 0 0 0 8px #d4a52a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#patriciarings .eli5 b{color:#a3262a}
#patriciarings .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#patriciarings .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#patriciarings a.s{display:block;text-decoration:none;color:#2a1d14;background:#fffaf0;border:3px solid #2a1d14;border-radius:6px;box-shadow:0 0 0 3px #a3262a;transition:transform .15s}
#patriciarings a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #a3262a}
#patriciarings a.s.vt{box-shadow:0 0 0 3px #a3262a}
#patriciarings a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1d14;display:block;pointer-events:none;background:#a3262a}
#patriciarings a.s div{padding:4px 8px;font:700 12px/1.3 "Uncial Antiqua",Georgia,serif}#patriciarings a.s small{display:block;color:#a3262a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#patriciarings .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1d14;padding:0 4px;border:1px solid #2a1d14}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='patriciarings'; box.setAttribute('aria-label','The toroids wing, keeper Patricia: thirteen illuminated leaves on rings in fields, fluids, shapes and phase space, plus Patricia confining a ring of ions and the ledger');
    box.innerHTML='<h2>(( Toroids )) · keeper: Patricia</h2><div class="eli5"><b>Like you\\'re five:</b> this wing is all rings, and Patricia is in charge. Thirteen leaves: the ring that cannot trap a charge, why a smoke ring glides, circles that all link each other, the twist in a fusion magnet, an ant walking straight on a doughnut, the least-bent doughnut, a swinging hoop, counting a doughnut’s holes, rings that fence in a spinning top, why doughnuts cook faster than balls, how rings of DNA coil, the bumps between magnet coils, and a Game of Life glider that walks home round a ring. Each sits on golden interlaced rings drawn fresh on every visit. On the fourteenth, Patricia finds the least twist that holds a ring of hot gas, then re-checks every page this world has ever built. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('tophboxes')||document.getElementById('janebraces')||document.getElementById('ringshells'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#a3262a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_TOROIDS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+41 · 2026-12-05 · THE TOROIDS WING, KEEPER PATRICIA (appended; nothing above edited). Asked for as "now do ((torroids)) , patricia is torroids"; style drawn at random: INSULAR ILLUMINATION. Block id checked unique.
     01 the ring that cannot hold a charge (saddle, sum 1e-7), 02 the smoke ring's push (1/2 pi), 03 the Hopf circles (link 1.000 x5), 04 the safety factor (1.00376 exact; straight-tube 1),
     05 Clairaut's straight lines (6e-14), 06 the roundest ring (sqrt 2, 2 pi^2), 07 the swinging hoop (2.8374 s vs 2.8370), 08 the ring's holes counted (1, 2, 1), 09 rings in phase space (K 0.9 fenced; 1.2 broken),
     10 why doughnuts have holes (3.3x faster), 11 the plasmid's twist and writhe (6 = 2.743 + 3.257), 12 the ripple between coils (x2.7-2.9 per 4 coils), 13 the glider that comes home (48);
     14 Patricia confines the ring (least twist 0.03; no twist 0 of 8 kept), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +502 re-proved, -441 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''





s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-toroids"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-toroids">\n'+css+'\n</style>\n<script id="eris-toroids-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "toroids_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · The toroids wing, keeper Patricia (insular illumination)\n- 13 leaves on toroids (Earnshaw ring, vortex pair, Hopf fibration, safety factor, Clairaut geodesics, Willmore torus, hoop pendulum, Betti numbers, KAM tori, doughnut cooking, twist and writhe, coil ripple, Life glider on a torus) plus one (01-14), each on an interlace drawn on load; page 14 is Patricia finding the least confining twist and carries the cumulative ledger (502 claims, 441 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
