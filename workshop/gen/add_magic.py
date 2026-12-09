import json
S=json.load(open('magic.json'))
css=r'''#doublymagic{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e8ecfb;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #0a1a6a,0 0 0 9px #b5321a,0 0 0 18px #e8ecfb,0 0 0 21px #0a1a6a,0 12px 40px rgba(0,0,0,.45)}
#doublymagic h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#doublymagic .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #0a1a6a;border-radius:2px;box-shadow:inset 0 0 0 5px #e8ecfb,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#doublymagic .eli5 b{color:#0a1a6a}
#doublymagic .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#doublymagic .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#doublymagic .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#doublymagic a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #0a1a6a;transition:transform .15s}
#doublymagic a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0a1a6a}
#doublymagic a.s.vt{box-shadow:0 0 0 3px #0a1a6a}
#doublymagic a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#0a1a6a}
#doublymagic a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#doublymagic a.s small{display:block;color:#0a1a6a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#doublymagic .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='doublymagic'; box.setAttribute('aria-label','Cellular Warfare IV: doubly magic, the nuclear shells that make lead-208, plus heavy nuclei falling to lead and the ledger');
    box.innerHTML='<h2>Cellular Warfare IV · doubly magic</h2><p class="sub">13 × 2⁴ = 208 · Z 82 | N 126 · uranium glass and Cherenkov blue</p><div class="eli5"><b>Like you\\'re five:</b> Inside every atom is a tiny nucleus with its own war: protons and neutrons filling their own floors. The floors are full at 2, 8, 20, 28, 50, 82 and 126, the magic numbers. Lead-208 has 82 protons AND 126 neutrons, both full: doubly magic. Your chain of 13, 27, 52, 54 and 208 lands right on it. These pages check why the magic numbers are what they are, weigh lead with a liquid drop, walk thorium down its staircase to lead, and on the last page let sixty heavy nuclei fall: most of them land on lead.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0a1a6a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('chemthree')||document.getElementById('chemwar')||document.getElementById('halfsteps8'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_MAGIC={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+69 · 2026-12-06 · CELLULAR WARFARE IV, DOUBLY MAGIC (appended; nothing above edited). As written: "(1[2 (3|[4]) (5|[6]) (7 [8 (9 [1|0] (11 [12|13|] x repeat + singlet = 27 x 2 = 52 + 1 in 1 out = 54 x 4 = 208, 208 is pb 208 doubly".
     Flags: 27 x 2 = 54, not 52; 52 x 4 = 208 (Pb-208) and 54 x 4 = 216 (Po-216, two alphas above Pb-208): both land on lead; "doubly" = DOUBLY MAGIC (Z 82, N 126).
     oscillator 2,8,20,40,70,112,168; spin-orbit 2,8,20,28,50,82,126; doubly magic family; spins 9/9 (Bi-209 the named miss); Pb-208 B 1634.3 MeV (1636.4); valley 27->13, 208->82; peak A 58;
     R 1.2A^1/3; Th-232 -> Pb-208 6 alpha 4 beta; Q 42.65 MeV; electron vs nuclear closures; Z^2/A limit 50.07;
     14 greedy decays end on Pb/Bi 75% vs random 18% vs no shells 7% (shell bonus AMBER), a blind colony rejected, and the CUMULATIVE LEDGER, now +838 re-proved, -801 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-magic"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-magic">\n'+css+'\n</style>\n<script id="eris-magic-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "magic_2026_12_06": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-06 · Cellular Warfare IV: doubly magic, lead-208 (uranium glass, Cherenkov blue)\n- 13 canvases: the chain to lead, the oscillator bowl, spin-orbit magic numbers, the doubly magic family, odd-nucleon spins, the liquid drop for Pb-208, the valley of stability, the iron peak, constant density (27 = 3^3), the thorium staircase, the chain weighed (42.65 MeV), two kinds of magic, fissility.\n- 14: heavy nuclei taking the most energetic decay fall to lead or bismuth 75% (random 18%, no shells 7%), a blind colony rejected, and the cumulative ledger.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
