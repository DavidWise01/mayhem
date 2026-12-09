import json
S=json.load(open('chem3.json'))
css=r'''#chemthree{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e8f6f0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #0c4a46,0 0 0 9px #b5321a,0 0 0 18px #e8f6f0,0 0 0 21px #0c4a46,0 12px 40px rgba(0,0,0,.45)}
#chemthree h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#chemthree .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #0c4a46;border-radius:2px;box-shadow:inset 0 0 0 5px #e8f6f0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#chemthree .eli5 b{color:#0c4a46}
#chemthree .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#chemthree .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#chemthree .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#chemthree a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #0c4a46;transition:transform .15s}
#chemthree a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0c4a46}
#chemthree a.s.vt{box-shadow:0 0 0 3px #0c4a46}
#chemthree a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#0c4a46}
#chemthree a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#chemthree a.s small{display:block;color:#0c4a46;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#chemthree .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='chemthree'; box.setAttribute('aria-label','Cellular Warfare III: the third shell, sodium to argon, and five laws of the battlefield, plus fluorine and chlorine fighting over hydrogen and the ledger');
    box.innerHTML='<h2>Cellular Warfare III · the third shell</h2><p class="sub">(1|1)(1|2)(1|3)(1|4)(1|5)(1|6)(1|7)[1|8] · sulfur crystal and copper verdigris</p><div class="eli5"><b>Like you\\'re five:</b> The next row of atoms, sodium to argon, fights the very same war as the row above: 1, 2, 3, 4, 3, 2, 1, 0 electrons to win or lose, and argon sits it out. Sodium hands its electron to chlorine to make salt, magnesium burns white, aluminium steals oxygen from rust, sulfur runs your car battery. Then five rules of every battle: energy against messiness, weak acids that only half fight, batteries that fade, light gases that escape first, and wars that end in a truce. On the last page, fluorine and chlorine fight over hydrogen, and the stronger grip wins nearly all of it.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0c4a46'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('chemwar')||document.getElementById('cellwar')||document.getElementById('halfsteps8'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_CHEMIII={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+68 · 2026-12-06 · CELLULAR WARFARE III, THE THIRD SHELL (appended; nothing above edited). "keep going with this, whatever fits naturally": the next row, (1|1)...[1|8], in the house bracket style.
     Na lattice 755 kJ/mol (Born-Lande; measured 787, AMBER), Mg 24.75 kJ/g, thermite -851.5, Si packing 34.01%, ATP ~70 kg/day (AMBER), lead-acid 2.041 V x6 = 12.25, Cl 1.323 g/Ah, valences 1,2,3,4,3,2,1,0 again,
     Gibbs 273.2 K, vinegar pH 2.88, Nernst 1.159 V, Graham 3.98x, H2+I2 K=50 -> 1.559 M;
     14 closes last turn's slots: bond energy decides who keeps the hydrogen, fluorine 96% vs 49% (no stealing) and 49% (equal bonds), a blind colony rejected, and the CUMULATIVE LEDGER, now +824 re-proved, -786 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-chem3"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-chem3">\n'+css+'\n</style>\n<script id="eris-chem3-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "chem3_2026_12_06": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-06 · Cellular Warfare III: the third shell, Na to Ar (sulfur, verdigris)\n- 13 canvases: the salt lattice, the magnesium flare, thermite, the silicon cage, ATP turnover, the 12-volt battery, chlorine by the amp-hour, the repeating valences, Gibbs and ice, vinegar pH, Nernst, Graham, the H2 + I2 truce.\n- 14: fluorine and chlorine fight over hydrogen; the stronger bond keeps 96% (controls 49%, 49%), a blind colony rejected, and the cumulative ledger.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
