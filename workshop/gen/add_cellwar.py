import json
S=json.load(open('cellwar.json'))
css=r'''#cellwar{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e6f3e0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #0c4a30,0 0 0 9px #b5321a,0 0 0 18px #e6f3e0,0 0 0 21px #0c4a30,0 12px 40px rgba(0,0,0,.45)}
#cellwar h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#cellwar .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #0c4a30;border-radius:2px;box-shadow:inset 0 0 0 5px #e6f3e0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#cellwar .eli5 b{color:#0c4a30}
#cellwar .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#cellwar .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#cellwar .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#cellwar a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #0c4a30;transition:transform .15s}
#cellwar a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0c4a30}
#cellwar a.s.vt{box-shadow:0 0 0 3px #0c4a30}
#cellwar a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#0c4a30}
#cellwar a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#cellwar a.s small{display:block;color:#0c4a30;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#cellwar .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='cellwar'; box.setAttribute('aria-label','Cellular Warfare: thirteen laws of a turn-based board where three move together, plus a war of sensing against wandering and the ledger');
    box.innerHTML='<h2>Cellular Warfare · three to move</h2><p class="sub">. = 1 · | = 2 · resource, guard, walker · agar dish and felt war table</p><div class="eli5"><b>Like you\\'re five:</b> A dot is one soldier and a bar is two. A group can only walk if it has at least 3: one carrying supplies, one guarding, one leading. Players take turns. Your army ..||...| has 8 pieces, like neon\\'s full shell of 8, but adds up to 11 soldiers. These pages check every rule of the board, from the 28 ways to build a neon stack to why big armies win twice over, and the last page fights a real war: the army that can SEE beats the army that wanders, every time.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0c4a30'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('noblegases')||document.getElementById('eternals')||document.getElementById('halfsteps8'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_CELLWAR={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+66 · 2026-12-06 · CELLULAR WARFARE (appended; nothing above edited). As stated: ". = 1, | = 2; one resource or one unit; turn based; a minimum of 3 to move: 1 resource, 1 guard, 1 walker"; "the algo is ..||...| = neon".
     Flags: the original Warcraft (1994) was real-time, not turn-based (read as turn-based, as asked; no franchise material used); "..||...|" is 8 marks (neon's octet) but weighs 11 (sodium); "..|...|." is 8 and 10.
     notation, 28 neons, Fibonacci stacks (144 weigh 11), three to move, take-a-dot-or-bar (multiples of 3), Lanchester 8 v 6 -> 5.29, roles 1/3 each, diamond reach 25, supply percolation 59.27%, the glider, Immigration, conservation, the blind walker;
     14 a war: sensing beats wandering 40/40 (control 23/40), a blind colony rejected, and the CUMULATIVE LEDGER, now +796 re-proved, -756 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-cellwar"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-cellwar">\n'+css+'\n</style>\n<script id="eris-cellwar-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "cellwar_2026_12_06": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-06 · Cellular Warfare: three to move (agar dish, felt war table)\n- 13 canvases: the dot-and-bar notation (..||...| = 8 marks, weight 11), the 28 neon stacks, Fibonacci stack counts, the 3-to-move rule, take-a-dot-or-bar, the Lanchester square law, three roles at a third each, the diamond of reach, supply-line percolation, the glider, two-colour Life, conservation under split and merge, the blind walker.\n- 14: a war where an army that senses beats an army that wanders 40 of 40 (control 23 of 40), a blind colony rejected, and the cumulative ledger.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
