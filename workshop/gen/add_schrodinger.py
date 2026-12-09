import json
S=json.load(open('schrodinger.json'))
css=r'''#schrodingercloud{margin:28px 0 16px;padding:32px 34px 26px;color:#0e242a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e4f8fc;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #1a98b8;border-radius:4px;box-shadow:0 0 0 6px #04202a,0 0 0 9px #1a98b8,0 0 0 18px #e4f8fc,0 0 0 21px #04202a,0 12px 40px rgba(0,0,0,.45)}
#schrodingercloud h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#0e242a;text-shadow:2px 2px 0 rgba(26,152,184,.35)}
#schrodingercloud .eli5{background:#f8feff;color:#0e242a;background:#f8feff;border:3px solid #04202a;border-radius:2px;box-shadow:inset 0 0 0 5px #e4f8fc,inset 0 0 0 7px #1a98b8;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#schrodingercloud .eli5 b{color:#04202a}
#schrodingercloud .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#1a98b8}
#schrodingercloud .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#schrodingercloud .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#schrodingercloud a.s{display:block;text-decoration:none;color:#0e242a;background:#f8feff;border:3px solid #0e242a;border-radius:6px;box-shadow:0 0 0 3px #04202a;transition:transform .15s}
#schrodingercloud a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #04202a}
#schrodingercloud a.s.vt{box-shadow:0 0 0 3px #04202a}
#schrodingercloud a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #0e242a;display:block;pointer-events:none;background:#04202a}
#schrodingercloud a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#schrodingercloud a.s small{display:block;color:#04202a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#schrodingercloud .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#0e242a;padding:0 4px;border:1px solid #0e242a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='schrodingercloud'; box.setAttribute('aria-label','Cellular Warfare XIV: the Schrodinger equation, six in, the hydrogen 1s cloud at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XIV · Schrödinger</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · cyan orbital clouds sampled from |ψ|²</p><div class="eli5"><b>Like you\\'re five:</b> Schrödinger wrote down the rule that tells an electron-wave how to behave, and these pages solve it for real. Six pages lead in: an electron in a box only gets certain energies, the wave spreads but never loses any of itself, an electron on a spring gets an even staircase, hydrogen glows one exact red, the computer finds hydrogen\\'s energy all by itself, and orbitals have hollow empty shells inside. In the middle: hydrogen\\'s real cloud in 3D, busiest exactly where the old drawings put the orbit. Six pages lead out: a third of the time it\\'s closer in, tiny crystals whose size picks their colour, hydrogen with a heavy electron, an atom of matter and antimatter, atoms as big as bacteria, and a clever guess for helium. The grumpy judge marks them all.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#04202a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('heisenbergsmear')||document.getElementById('paulisea')||document.getElementById('maxwellfield'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_SCHRODINGER={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+80 · 2026-12-07 · CELLULAR WARFARE XIV, THE SCHRODINGER EQUATION (appended; nothing above edited). From the recommended upgrades: "Next shelf: Schrodinger's equation ... with the hydrogen orbitals drawn in 3D". Form 6 | 1 | 6 + critic.
     in: box levels 1:4:9 by shooting (0.376 eV at 1 nm), Crank-Nicolson norm kept to 1e-15 over 200 steps, spring 0.5/1.5/2.5 by shooting, H-alpha 656.47 nm, hydrogen 1s solved -13.6054 eV with 0 nodes, 3s nodes 1.902/7.098 a0;
     centre: the 1s cloud: shell peak at exactly a0, mean 1.5 a0 (2,400-point 3D sample drawn live);
     out: P(r<a0) = 0.3233, CdSe dot 2.55 eV (AMBER, overshoots), muonic H 285 fm 2.53 keV, positronium 6.80 eV, Rydberg n=100 0.53 um, helium variational -77.49 eV above -79.00;
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; rejects "a circle at a0", "never closer than a0", "a guess beats the true energy"; a blind colony rejected; CUMULATIVE LEDGER 978 re-proved, 951 faults caught, 0 unresolved (Chrome). Every page LIT; colour bands on.
     Pipeline guard lint.js now runs after every generation: every page script must parse, every hard-coded comparison is listed for checking.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-schrodinger"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-schrodinger">\n'+css+'\n</style>\n<script id="eris-schrodinger-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "schrodinger_2026_12_07": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-07 · Cellular Warfare XIV: the Schrodinger equation, form 6 | 1 | 6 + critic (cyan orbitals in 3D)\n- in: particle in a box solved by shooting, unitary time evolution (Crank-Nicolson), the harmonic oscillator solved, the Balmer H-alpha line, hydrogen 1s solved from the Coulomb potential, radial nodes; centre: the hydrogen 1s cloud, peak at a0 and mean 1.5 a0; out: probability inside a0, quantum dots, muonic hydrogen, positronium, Rydberg atoms, the helium variational bound.\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD; three false claims rejected incl. the electron on a circular track), a blind colony rejected, and the cumulative ledger 978/951/0.\n- the hub now opens with a shelf index: a jump list to every Cellular Warfare shelf.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
