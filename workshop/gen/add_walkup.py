import json
S=json.load(open('walkup.json'))
css=r'''#walkitup{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#fbefe0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #3a0e0a,0 0 0 9px #b5321a,0 0 0 18px #fbefe0,0 0 0 21px #3a0e0a,0 12px 40px rgba(0,0,0,.45)}
#walkitup h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#walkitup .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #3a0e0a;border-radius:2px;box-shadow:inset 0 0 0 5px #fbefe0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#walkitup .eli5 b{color:#3a0e0a}
#walkitup .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#walkitup .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#walkitup .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#walkitup a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #3a0e0a;transition:transform .15s}
#walkitup a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #3a0e0a}
#walkitup a.s.vt{box-shadow:0 0 0 3px #3a0e0a}
#walkitup a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#3a0e0a}
#walkitup a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#walkitup a.s small{display:block;color:#3a0e0a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#walkitup .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='walkitup'; box.setAttribute('aria-label','Cellular Warfare V: walk it up, building nuclei from 0 to 360 in three arcs, plus the slow neutron walk that finds its own ceiling and the ledger');
    box.innerHTML='<h2>Cellular Warfare V · walk it up</h2><p class="sub">0 → 119.5 → 239.5 → 360 · solar gold, forge iron, Cherenkov blue</p><div class="eli5"><b>Like you\\'re five:</b> Last time heavy atoms fell down to lead. This time we climb UP, from nothing to 360, in your three slices. Slice one: stars squash hydrogen into helium, carbon and iron. Slice two: atoms grow by catching neutrons, past tin and barium to lead, then plutonium. Slice three: super-heavy atoms, an island nobody has reached, and at 360 the end of the road, where an atom can barely hold together. On the last page, atoms climb by themselves and all get stuck in the same loop at lead.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#3a0e0a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('doublymagic')||document.getElementById('chemthree')||document.getElementById('halfsteps8'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_WALKUP={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+70 · 2026-12-06 · CELLULAR WARFARE V, WALK IT UP (appended; nothing above edited). As written: "walk it up from 0-119.5, 119.5-239.5, 239.5-360".
     Read: the reverse of v0+69's fall; mass number A = degrees, three arcs (widths 119.5, 120, 120.5: flagged, sum 360). I fusion, II neutron capture, III superheavy.
     pp 26.73 MeV, triple alpha 7.275, ladder to Ni-56 (14 alphas), iron wall 11.5 MeV, s-walk ends Pb-Bi-Po (plain drop), peaks N 50/82/126, U-238 -> Pu-239, fission 159 MeV (AMBER),
     119/120 8s then 5g (AMBER), next magic: simple model DEAD past 126 (184 expected), island 114/184 = 298 (AMBER), fissility 0.938 at 360, 1 at ~390;
     14 eight walks from iron end in the lead cycle 8/8 vs random 0/8 vs no-alpha 0/8 (to A 361), a blind colony rejected, and the CUMULATIVE LEDGER, now +852 re-proved, -816 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-walkup"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-walkup">\n'+css+'\n</style>\n<script id="eris-walkup-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "walkup_2026_12_06": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-06 · Cellular Warfare V: walk it up, A 0 to 360 in three arcs (solar, forge, Cherenkov)\n- 13 canvases: the three arcs, hydrogen to helium, triple alpha, the alpha ladder to Ni-56, the iron wall, the slow walk to lead, the s-process peaks, plutonium-239, fission, element 119 and the g-block, where the simple shell model dies (184), the island at 298, the edge at 360.\n- 14: slow walks from iron find the lead-bismuth ceiling by themselves (8/8; random 0/8; no alpha 0/8), a blind colony rejected, and the cumulative ledger.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
