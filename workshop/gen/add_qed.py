import json
S=json.load(open('qed.json'))
css=r'''#qedlines{margin:28px 0 16px;padding:32px 34px 26px;color:#0e2a1a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e6fcee;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #1a9a5a;border-radius:4px;box-shadow:0 0 0 6px #0a1a10,0 0 0 9px #1a9a5a,0 0 0 18px #e6fcee,0 0 0 21px #0a1a10,0 12px 40px rgba(0,0,0,.45)}
#qedlines h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#0e2a1a;text-shadow:2px 2px 0 rgba(26,154,90,.35)}
#qedlines .eli5{background:#f9fffb;color:#0e2a1a;background:#f9fffb;border:3px solid #0a1a10;border-radius:2px;box-shadow:inset 0 0 0 5px #e6fcee,inset 0 0 0 7px #1a9a5a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#qedlines .eli5 b{color:#0a1a10}
#qedlines .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#1a9a5a}
#qedlines .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#qedlines .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#qedlines a.s{display:block;text-decoration:none;color:#0e2a1a;background:#f9fffb;border:3px solid #0e2a1a;border-radius:6px;box-shadow:0 0 0 3px #0a1a10;transition:transform .15s}
#qedlines a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0a1a10}
#qedlines a.s.vt{box-shadow:0 0 0 3px #0a1a10}
#qedlines a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #0e2a1a;display:block;pointer-events:none;background:#0a1a10}
#qedlines a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#qedlines a.s small{display:block;color:#0a1a10;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#qedlines .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#0e2a1a;padding:0 4px;border:1px solid #0e2a1a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='qedlines'; box.setAttribute('aria-label','Cellular Warfare XVI: quantum electrodynamics, six in, the electron g-2 series at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XVI · Quantum Electrodynamics</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · green photon lines and gold vertices, Feynman\\'s diagrams</p><div class="eli5"><b>Like you\\'re five:</b> Richard Feynman drew little pictures for how light and electrons push, pull and bounce, and each picture is a rule for adding up a number. Six pages lead in: the one number that sets the strength of electricity (about 1 in 137), a force as a photon being swapped, light bouncing off electrons, light hitting like a ball, matter and antimatter turning into something new, and where the old physics breaks. In the middle: add up the pictures with one, two, three, four and five loops, and the electron\\'s magnet comes out matching the lab to less than one part in a billion, the best-tested prediction in all of science. Six pages lead out: the same number found two different ways, the radio line that maps the galaxy, how long matter and antimatter can dance, electricity getting stronger up close, tearing matter out of nothing, and light too bright to cross the universe. Every number here comes from the code, even the grumpy judge\\'s.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0a1a10'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('diracsea')||document.getElementById('schrodingercloud')||document.getElementById('heisenbergsmear'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_QED={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+82 · 2026-12-08 · CELLULAR WARFARE XVI, QUANTUM ELECTRODYNAMICS (appended; nothing above edited). From the recommended upgrades: "Next shelf: Feynman and quantum electrodynamics, the theory that computes the 0.00116". Form 6 | 1 | 6 + critic.
     in: alpha 1/137.036, one-photon exchange gives 1/r (quadrature), Thomson 6.6525e-29 m^2, Compton 2.4263 pm, e+e- to mu+mu- 0.869 nb at 10 GeV, classical radius 2.818 fm;
     centre: a_e to five loops + muon/tau loops + hadronic/weak = 0.00115965218032 vs measured 0.00115965218059 (0.2 ppb);
     out: 1/alpha from a_e 137.035999174 vs rubidium 137.035999206, hyperfine 1.4205 GHz (0.0056%), para-positronium 0.1245 ns, alpha running (AMBER), Schwinger field 1.323e18 V/m (1454x the record laser), gamma-ray horizon 412 TeV (AMBER);
     14 the critic: 11 LIT, 2 AMBER, 0 DEAD; its blurb is its own printed output. A blind colony rejected; CUMULATIVE LEDGER 1006 re-proved, 982 faults caught, 0 unresolved (Chrome).
     numguard is now per page (a page's prose may match only its own check, inputs and faults). Also appended: a number trace on all 14 Schrodinger pages (43 typed numbers; 20 derived, all agree with the code).
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-qed"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-qed">\n'+css+'\n</style>\n<script id="eris-qed-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "qed_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XVI: quantum electrodynamics, form 6 | 1 | 6 + critic (Feynman diagrams in 3D)\n- in: the fine-structure constant, photon exchange giving Coulomb, Thomson scattering, the Compton shift, e+e- to mu+mu-, the classical electron radius; centre: the electron anomalous magnetic moment to five loops vs experiment (0.2 ppb); out: alpha from g-2 vs atom recoil, the 21 cm hyperfine line, positronium decay, running alpha, the Schwinger critical field, the gamma-ray horizon.\n- 14: a critic of all 13 (11 LIT, 2 AMBER, 0 DEAD; blurb generated from its own output), a blind colony rejected, and the cumulative ledger 1006/982/0.\n- the Schrodinger shelf gains a number trace on every page: each hand-typed number, its kind, and the value recomputed in code.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
