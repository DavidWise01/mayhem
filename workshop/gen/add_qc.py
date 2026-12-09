import json
S=json.load(open('quantum.json'))
css=r'''#quantum{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e6eef4;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #3a6a8a;border-radius:4px;box-shadow:0 0 0 6px #0a0c10,0 0 0 9px #3a6a8a,0 0 0 18px #e6eef4,0 0 0 21px #0a0c10,0 12px 40px rgba(0,0,0,.45)}
#quantum h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(58,106,138,.35)}
#quantum .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #0a0c10;border-radius:2px;box-shadow:inset 0 0 0 5px #e6eef4,inset 0 0 0 7px #3a6a8a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#quantum .eli5 b{color:#0a0c10}
#quantum .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#3a6a8a}
#quantum .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#quantum .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#quantum a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #0a0c10;transition:transform .15s}
#quantum a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0a0c10}
#quantum a.s.vt{box-shadow:0 0 0 3px #0a0c10}
#quantum a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#0a0c10}
#quantum a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#quantum a.s small{display:block;color:#0a0c10;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#quantum .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='quantum'; box.setAttribute('aria-label','Cellular Warfare XXVIII: quantum computing, six in, Shor factoring fifteen at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXVIII · Quantum Computing</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · cyan wires of a quantum circuit</p><div class="eli5"><b>Like you’re five:</b> A quantum computer uses qubits, arrows that can point anywhere instead of plain on-or-off switches, and it wins by making wrong answers cancel out. Six pages lead in: the arrow on its ball, two paths that cancel, how fast the numbers pile up, one question instead of five, twenty-five steps to search a thousand doors, and why you can’t copy a qubit. The middle page splits 15 into 3 and 5 with Shor’s recipe. Six pages lead out: how errors can shrink, the short time a qubit stays sharp, how mistakes pile up, why some codes stay safe, more numbers than atoms, and a race against ordinary computers that keeps moving. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0a0c10'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('bell')||document.getElementById('holes')||document.getElementById('cosmos'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_QUANTUM={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+94 · 2026-12-08 · CELLULAR WARFARE XXVIII, QUANTUM COMPUTING (appended; nothing above edited). From the pasted fix list, item 3. Form 6 | 1 | 6 + critic. Folder spheres/quantum.
     in: P(0) = 0.75 at 60 deg, H H = 1 by simulation, 50 qubits = 18.01 PB, Deutsch-Jozsa one query vs 5, Grover 25 steps at 0.9995 for 1024, no cloning 0.7071 vs 0.5;
     centre: Shor on 15 simulated, peaks 0/64/128/192, period 4, 3 x 5;
     out: threshold 1e-14 at d 25, 4000 gates per T2, 0.999^1000 = 0.3677, AES-128 vs Grover 5.84e5 yr, 2^300 = 10^90.31, supremacy 1.58e9 claimed vs 270 after catch-up (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; CUMULATIVE LEDGER 1174 re-proved, 1171 faults caught, 0 unresolved (Chrome, 223 s; slowest: the old naming fault, 88.1 s, kept visible by choice).
     Fix 27.1: wire_check.py parses every index script block before commit (it names the broken block; proven on the apostrophe break).
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-quantum"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-quantum">\n'+css+'\n</style>\n<script id="eris-quantum-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "quantum_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXVIII: quantum computing, form 6 | 1 | 6 + critic (cyan wires of a quantum circuit)\n- in: the qubit and Bloch sphere, Hadamard interference, the exponential state space, Deutsch–Jozsa, Grover search, no-cloning; centre: Shor’s algorithm factoring 15 (simulated: period 4, 3 × 5); out: the threshold theorem, coherence budgets, error pile-up, Grover against AES-128, 2^300 against the atoms, the 2019 supremacy claim (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1174/1171/0, which names its slowest items.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
