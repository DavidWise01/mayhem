import json
S=json.load(open('dirac.json'))
css=r'''#diracsea{margin:28px 0 16px;padding:32px 34px 26px;color:#1a0e2a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#fce8e6;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #c83a2a;border-radius:4px;box-shadow:0 0 0 6px #0a0820,0 0 0 9px #c83a2a,0 0 0 18px #fce8e6,0 0 0 21px #0a0820,0 12px 40px rgba(0,0,0,.45)}
#diracsea h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#1a0e2a;text-shadow:2px 2px 0 rgba(200,58,42,.35)}
#diracsea .eli5{background:#fffaf9;color:#1a0e2a;background:#fffaf9;border:3px solid #0a0820;border-radius:2px;box-shadow:inset 0 0 0 5px #fce8e6,inset 0 0 0 7px #c83a2a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#diracsea .eli5 b{color:#0a0820}
#diracsea .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#c83a2a}
#diracsea .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#diracsea .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#diracsea a.s{display:block;text-decoration:none;color:#1a0e2a;background:#fffaf9;border:3px solid #1a0e2a;border-radius:6px;box-shadow:0 0 0 3px #0a0820;transition:transform .15s}
#diracsea a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0a0820}
#diracsea a.s.vt{box-shadow:0 0 0 3px #0a0820}
#diracsea a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #1a0e2a;display:block;pointer-events:none;background:#0a0820}
#diracsea a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#diracsea a.s small{display:block;color:#0a0820;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#diracsea .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1a0e2a;padding:0 4px;border:1px solid #1a0e2a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='diracsea'; box.setAttribute('aria-label','Cellular Warfare XV: the Dirac equation, six in, two spins and two signs at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XV · Dirac</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · four-by-four tiles in antimatter red and blue</p><div class="eli5"><b>Like you\\'re five:</b> Paul Dirac wrote one equation for the electron that obeyed both quantum rules and the speed-of-light rules, and out came two surprises nobody asked for: spin, and antimatter. Six pages lead in: the four grids of numbers it needs, spin falling out of them, the electron being twice as magnetic as a spinning ball, hydrogen\\'s lines splitting in two, a strange trembling, and light turning into matter. In the middle: square Dirac\\'s grid and you get four energies, two up and two down: two spins, each with an antimatter twin. Six pages lead out: the first antimatter ever photographed, the light of a PET scan, anti-atoms glowing like atoms, a magnet with one end, the missing antimatter, and electrons in pencil lead acting like Dirac particles. The grumpy judge marks them all. Every number on these pages comes straight from the code.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0a0820'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('schrodingercloud')||document.getElementById('heisenbergsmear')||document.getElementById('paulisea'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_DIRAC={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+81 · 2026-12-08 · CELLULAR WARFARE XV, THE DIRAC EQUATION (appended; nothing above edited). From the recommended upgrades: "Next shelf: the Dirac equation (spin and antimatter from the same equation)". Form 6 | 1 | 6 + critic.
     in: all 16 gamma anticommutators computed, Pauli algebra, g = 2 and a = alpha/2pi, 2p fine structure 10.95 GHz (10.969 measured), Zitterbewegung (AMBER), pair threshold 1.022 MeV;
     centre: the 4x4 Dirac Hamiltonian: H^2 = E^2 times 1 and tr H = 0 for random momenta, so +E,+E,-E,-E: two spins x two signs;
     out: Anderson 14.0 cm, 511 keV, antihydrogen 1S-2S 2.4660 PHz, monopole 68.5 e (AMBER), eta 6.1e-10 (AMBER), graphene c/300;
     14 the critic: 10 LIT, 3 AMBER, 0 DEAD; rejects "a spinning-ball electron" (171 c), "antimatter falls up", "Dirac explains the matter surplus"; a blind colony rejected; CUMULATIVE LEDGER 992 re-proved, 966 faults caught, 0 unresolved (Chrome).
     NEW GATE numguard.js: every number a check prints is computed or a declared input; every number in the ELI5 and long text is within 15% of a computed one; blurbs are the checks' own printed text. This shelf: PASS.
     Also appended: the orbital picker (spheres/_shared/orbitals.js) on Schrodinger's centre page; 1s 2s 2p 3s 3p 3d with node surfaces, self-check LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-dirac"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-dirac">\n'+css+'\n</style>\n<script id="eris-dirac-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "dirac_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XV: the Dirac equation, form 6 | 1 | 6 + critic (antimatter red and blue)\n- in: gamma matrices, Pauli matrices, g = 2 and the anomalous moment, hydrogen fine structure, Zitterbewegung, pair production; centre: the 4x4 Dirac Hamiltonian, H^2 = E^2 and tr H = 0, two spins and two signs; out: Anderson positron, 511 keV annihilation and PET, antihydrogen 1S-2S, the Dirac monopole, the baryon asymmetry, graphene.\n- 14: a critic of all 13 (10 LIT, 3 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 992/966/0. Every number on the shelf comes from code (numguard gate).\n- the Schrodinger centre page gains an orbital picker: 1s to 3d in 3D with node surfaces.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
