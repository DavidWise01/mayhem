import json
S=json.load(open('foundations.json'))
css=r'''#planckfoundations{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#fbece0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #3a0a04,0 0 0 9px #b5321a,0 0 0 18px #fbece0,0 0 0 21px #3a0a04,0 12px 40px rgba(0,0,0,.45)}
#planckfoundations h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#planckfoundations .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #3a0a04;border-radius:2px;box-shadow:inset 0 0 0 5px #fbece0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#planckfoundations .eli5 b{color:#3a0a04}
#planckfoundations .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#planckfoundations .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#planckfoundations .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#planckfoundations a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #3a0a04;transition:transform .15s}
#planckfoundations a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #3a0a04}
#planckfoundations a.s.vt{box-shadow:0 0 0 3px #3a0a04}
#planckfoundations a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#3a0a04}
#planckfoundations a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#planckfoundations a.s small{display:block;color:#3a0a04;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#planckfoundations .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='planckfoundations'; box.setAttribute('aria-label','Cellular Warfare VIII: Planck foundations, six in, the Planck units at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare VIII · Planck foundations</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · black-body glow and violet quanta</p><div class="eli5"><b>Like you\\'re five:</b> In 1900 Max Planck found that light comes in tiny lumps. Six pages lead in: the lumps, the glow of hot things and its peak, the total glow, the old formula that went crazy, why only ultraviolet knocks electrons out of zinc, and why atoms have a size. In the middle: the Planck units, the ruler nature itself would use. Six pages lead out: how tiny the Planck length is, the smallest black hole, the impossible energy gap, black holes that glow, the mystery number 137, and the Big Bang\\'s leftover glow. The grumpy judge marks them all and catches a famous myth.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#3a0a04'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('element119')||document.getElementById('fastwalk')||document.getElementById('halfsteps8'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_FOUNDATIONS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+74 · 2026-12-07 · CELLULAR WARFARE VIII, PLANCK FOUNDATIONS (appended; nothing above edited). "next do plank foundations" ("plank" = the house spelling of Planck). Form 6 | 1 | 6 + critic.
     Directory spheres/foundations (spheres/planck is the separate 2026-12-05 Planck batch, untouched; some topics overlap: Wien, UV catastrophe, units, CMB, black holes).
     in: E = h nu, Wien peak 502 nm, Stefan-Boltzmann by integral, the UV catastrophe x1000, zinc threshold 288.3 nm (AMBER), Bohr 13.606 eV; centre: the Planck units;
     out: proton = 10^19.72 l_P, Planck-mass hole r_s = 2 l_P, LHC 10^14.95 short, Hawking T (unobserved, AMBER), alpha = (e/q_P)^2 = 1/137.036, CMB peak 160.2 GHz;
     14 the critic: 10 LIT, 3 AMBER, 0 DEAD; rejects "Planck length proven smallest", "peak fixed", "Hawking observed"; a blind colony rejected, and the CUMULATIVE LEDGER, now + re-proved, - faults caught,  unresolved (Chrome). Every page LIT; colour bands on.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-foundations"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-foundations">\n'+css+'\n</style>\n<script id="eris-foundations-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "foundations_2026_12_07": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-07 · Cellular Warfare VIII: Planck foundations, form 6 | 1 | 6 + critic (black-body, quanta)\n- in: E = h nu, the Wien peak, Stefan-Boltzmann, the ultraviolet catastrophe, the photoelectric threshold, Bohr hydrogen; centre: the Planck units; out: proton vs Planck length, the Planck-mass black hole, the energy gap, Hawking temperature, the fine-structure constant, the CMB.\n- 14: a critic of all 13 (10 LIT, 3 AMBER, 0 DEAD; three false claims rejected incl. the smallest-length myth), a blind colony rejected, and the cumulative ledger.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
