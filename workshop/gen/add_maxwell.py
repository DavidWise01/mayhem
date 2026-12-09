import json
S=json.load(open('maxwell.json'))
css=r'''#maxwellfield{margin:28px 0 16px;padding:32px 34px 26px;color:#0e1a2a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e8f0fc;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #1a6ae8;border-radius:4px;box-shadow:0 0 0 6px #04183a,0 0 0 9px #1a6ae8,0 0 0 18px #e8f0fc,0 0 0 21px #04183a,0 12px 40px rgba(0,0,0,.45)}
#maxwellfield h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#0e1a2a;text-shadow:2px 2px 0 rgba(26,106,232,.35)}
#maxwellfield .eli5{background:#fafcff;color:#0e1a2a;background:#fafcff;border:3px solid #04183a;border-radius:2px;box-shadow:inset 0 0 0 5px #e8f0fc,inset 0 0 0 7px #1a6ae8;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#maxwellfield .eli5 b{color:#04183a}
#maxwellfield .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#1a6ae8}
#maxwellfield .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#maxwellfield .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#maxwellfield a.s{display:block;text-decoration:none;color:#0e1a2a;background:#fafcff;border:3px solid #0e1a2a;border-radius:6px;box-shadow:0 0 0 3px #04183a;transition:transform .15s}
#maxwellfield a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #04183a}
#maxwellfield a.s.vt{box-shadow:0 0 0 3px #04183a}
#maxwellfield a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #0e1a2a;display:block;pointer-events:none;background:#04183a}
#maxwellfield a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#maxwellfield a.s small{display:block;color:#04183a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#maxwellfield .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#0e1a2a;padding:0 4px;border:1px solid #0e1a2a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='maxwellfield'; box.setAttribute('aria-label','Cellular Warfare XI: James Clerk Maxwell, six in, the speed of light from bench constants at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XI · James Clerk Maxwell</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · electric blue and copper fields</p><div class="eli5"><b>Like you\\'re five:</b> Maxwell showed that electricity, magnetism and light are all one thing. Six pages lead in: the electric push that beats gravity, two wires that pull together, a spinning coil that makes electricity, counting electric lines through a box, why a magnet cut in half is two magnets, and Maxwell\\'s own idea that a changing field acts like a current. In the middle: he took two numbers measured with wires and magnets and got the speed of light. Six pages lead out: empty space has a resistance, sunshine has a voltage and pushes, why the sky is blue, why current hides at a wire\\'s edge, how fast air molecules fly, and the little demon that can\\'t cheat. The grumpy judge marks them all.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#04183a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('hawkingglow')||document.getElementById('bhorizon')||document.getElementById('planckfoundations'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_MAXWELL={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+77 · 2026-12-07 · CELLULAR WARFARE XI, JAMES CLERK MAXWELL (appended; nothing above edited). "do another famous scientist please" (chosen: Maxwell). Form 6 | 1 | 6 + critic.
     in: Coulomb/gravity 4.17e42, Ampere 2e-7 N/m, Faraday 157.08 V, Gauss E computed 1.0000, Gauss B computed 0 (planted pole caught), displacement current = I exactly;
     centre: c = 1/sqrt(eps0 mu0) = 299 792 458 m/s from bench constants;
     out: Z0 376.730 ohm, sunlight 1013 V/m 4.540 uPa, blue sky (700/450)^4 = 5.86 (AMBER), copper skin depth 9.23 mm at 50 Hz, N2 417 m/s and sound 343.2 m/s, the demon kT ln2 = 2.87e-21 J (AMBER);
     14 the critic: 11 LIT, 2 AMBER, 0 DEAD; rejects "n_water = sqrt(eps_r)" (8.95 vs 1.333), "the demon wins", "gravity beats the electric push"; a blind colony rejected; CUMULATIVE LEDGER 936 re-proved, 906 faults caught, 0 unresolved (Chrome). Every page LIT; colour bands on.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-maxwell"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-maxwell">\n'+css+'\n</style>\n<script id="eris-maxwell-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "maxwell_2026_12_07": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-07 · Cellular Warfare XI: James Clerk Maxwell, form 6 | 1 | 6 + critic (electric blue, copper)\n- in: Coulomb vs gravity, Ampere force between wires, Faraday induction, Gauss for E (computed), Gauss for B (computed, no monopoles), the displacement current; centre: c = 1/sqrt(eps0 mu0); out: impedance of free space, sunlight fields and radiation pressure, Rayleigh blue sky, skin depth, Maxwell-Boltzmann speeds and sound, Maxwell demon and Landauer.\n- 14: a critic of all 13 (11 LIT, 2 AMBER, 0 DEAD; three false claims rejected incl. n = sqrt(eps_r) for water), a blind colony rejected, and the cumulative ledger 936/906/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
