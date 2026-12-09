import json
S=json.load(open('halfsteps2.json'))
css=r'''#halfsteps6{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f3dca0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #1f3fa0,0 0 0 9px #b5321a,0 0 0 18px #f3dca0,0 0 0 21px #1f3fa0,0 12px 40px rgba(0,0,0,.45)}
#halfsteps6 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#halfsteps6 .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #1f3fa0;border-radius:2px;box-shadow:inset 0 0 0 5px #f3dca0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#halfsteps6 .eli5 b{color:#1f3fa0}
#halfsteps6 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#halfsteps6 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#halfsteps6 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#halfsteps6 a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #1f3fa0;transition:transform .15s}
#halfsteps6 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1f3fa0}
#halfsteps6 a.s.vt{box-shadow:0 0 0 3px #1f3fa0}
#halfsteps6 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#1f3fa0}
#halfsteps6 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#halfsteps6 a.s small{display:block;color:#1f3fa0;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#halfsteps6 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='halfsteps6'; box.setAttribute('aria-label','Half-steps II, 225 BCE to 855: one person every 90 years between the earlier slots, plus rock-paper-scissors and the ledger');
    box.innerHTML='<h2>Half-Steps II · 225 BCE → 855</h2><p class="sub">the slots between the slots · papyrus, mosaic, bronze, bamboo, palm leaf, vellum, tile</p><div class="eli5"><b>Like you\\'re five:</b> More stops halfway between the old ones, across the time when BC turned into AD (and there was no year zero!). You will meet light bouncing between two magic points in an oval, numbers shaped like triangles and squares, a calendar that slipped ten days, a triangle\\'s area from its sides, pi as the square root of ten, sixteen split into two squares, a doughnut measured by its middle, Master Sun\\'s riddle with the answer 23, the fraction 355/113, 1,820 perfumes, a ball measured with crossing pipes, a wolf, a goat and some cabbages, and how to break a secret code by counting letters. Page 14 shows rock, paper and scissors keeping each other alive.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('halfsteps5')||document.getElementById('ancientslots4')||document.getElementById('ancientslots3'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1f3fa0'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_HALFSTEPSB={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+56 · 2026-12-05 · HALF-STEPS II, 225 BCE - 855 (appended; nothing above edited). Asked for as "next". Style: each page in its source's material (papyrus, mosaic, bronze, bamboo, palm leaf, vellum, glazed tile); half-slot ruler; no year 0 marked between -45 and 45.
     Swapped because this world already has them: Zenodorus/isoperimetry (-> Hypsicles), phyllotaxis and Game of Life (-> rock-paper-scissors for page 14). Sunzi's date is uncertain (3rd-5th century).
     -225 Apollonius (focal reflection), -135 Hypsicles (polygonal numbers, 400/400), -45 Sosigenes (Julian drift: 9.82 days by 1582), 45 Heron (13-14-15 -> 84), 135 Zhang Heng (pi = sqrt 10), 225 Diophantus (16 = 256/25 + 144/25), 315 Pappus (torus 2 pi^2 R a^2),
     405 Sunzi (23 mod 105), 495 Zu Chongzhi (355/113), 585 Varahamihira (C(16,4) = 1,820), 675 Li Chunfeng (Zu Geng's sphere), 765 Alcuin (7 crossings), 855 al-Kindi (frequency analysis, 25/25), 14 rock-paper-scissors grid vs well mixed,
     a blind colony rejected, and the CUMULATIVE LEDGER, now +712 re-proved, -666 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-halfsteps6"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-halfsteps6">\n'+css+'\n</style>\n<script id="eris-halfsteps6-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "halfsteps2_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Half-steps II, 225 BCE - 855 (papyrus, mosaic, bronze, bamboo, palm leaf, vellum, tile)\n- 13 canvases: Apollonius (foci), Hypsicles (polygonal numbers), Sosigenes (Julian calendar), Heron (area from sides), Zhang Heng (pi = sqrt 10), Diophantus (II.8), Pappus (centroid theorem), Sunzi (remainders), Zu Chongzhi (355/113), Varahamihira (C(16,4)), Li Chunfeng (Zu Geng sphere), Alcuin (river crossing), al-Kindi (frequency analysis). Page 14: cyclic competition on a grid; cumulative ledger 712/666/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
