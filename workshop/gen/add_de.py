import json
S=json.load(open('darkenergy.json'))
css=r'''#darkenergy{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#eef8f6;background-image:radial-gradient(ellipse at 50% 0,rgba(122,255,208,.18),transparent 60%);border:3px solid #1f5a50;border-radius:4px;box-shadow:0 0 0 6px #030a0a,0 0 0 9px #1f5a50,0 0 0 18px #eef8f6,0 0 0 21px #030a0a,0 12px 40px rgba(0,0,0,.45)}
#darkenergy h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(31,90,80,.35)}
#darkenergy .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #030a0a;border-radius:2px;box-shadow:inset 0 0 0 5px #eef8f6,inset 0 0 0 7px #1f5a50;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#darkenergy .eli5 b{color:#030a0a}
#darkenergy .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#1f5a50}
#darkenergy .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#darkenergy .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#darkenergy a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #030a0a;transition:transform .15s}
#darkenergy a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #030a0a}
#darkenergy a.s.vt{box-shadow:0 0 0 3px #030a0a}
#darkenergy a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#030a0a}
#darkenergy a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#darkenergy a.s small{display:block;color:#030a0a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#darkenergy .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='darkenergy'; box.setAttribute('aria-label','Cellular Warfare XXXVIII: dark energy, six in, the cosmological constant at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXXVIII · Dark Energy</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · a revisit of the expansion shelf with 2025 data</p><div class="eli5"><b>Like you’re five:</b> The universe is not just expanding, it is speeding up, and nobody knows what is pushing. Scientists call the push dark energy, and it is more than two-thirds of everything. Six pages lead in: galaxies rushing apart, the slowing everyone expected, exploding stars that came out too dim, a universe that is flat but missing most of its stuff, a ruler printed in the sky by ancient sound waves, and the moment the braking turned into speeding up. The middle page shows how little dark energy there is in each cubic metre, and how much it adds up to. Six pages lead out: the worst prediction in physics, the age of the universe, two speedometers that disagree, a 2025 hint that dark energy is weakening, a lonely far future, and the big open question, what it is, marked AMBER. Some of these pages revisit the expansion shelf with newer measurements. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#030a0a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('darkmatter')||document.getElementById('neutrino')||document.getElementById('antimatter'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_DARKENERGY={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+105 · 2026-12-09 · CELLULAR WARFARE XXXVIII, DARK ENERGY (appended; nothing above edited). From the pasted fix list, item 37.5. Form 6 | 1 | 6 + critic. Folder spheres/darkenergy.
     NOTE: 7 of the 13 topics repeat the frozen expansion shelf (spheres/cosmos); its numbers agree (q0 -0.5273 vs -0.528, age 13.791 vs 13.79, SN 0.388 mag both, doubling 12.15 Gyr = e-folding 17.53 x ln 2); the tension is updated (SH0ES 73.04 +- 1.04, 4.89 sigma -> 73.17 +- 0.86, 5.80 sigma).
     in: 1/H0 14.51 Gyr; matter-only q0 0.50, age 9.67; SN at z=0.5: 70.0% of matter-only flux; flat, missing 0.685; BAO 147 Mpc, DESI DR2 14M; turnover z 0.632, Lambda ahead z 0.296;
     centre: rho_L 5.845e-27 kg/m3 = 3.49 proton masses/m3, q0 -0.528;
     out: vacuum mismatch 10^122.9; age 13.79; tension 5.80 sigma, CCHP 70.39 1.50 sigma; DESI w0wa 3.1 sigma, 2.8-4.2 with SNe; e-fold 17.53 Gyr; what it is (AMBER);
     Fix 37.1: overlap gate sees strokes, rings and dots. Fix 37.2: notes linked from the hub. Fix 37.4: fault gate in the self-test.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-darkenergy"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-darkenergy">\n'+css+'\n</style>\n<script id="eris-darkenergy-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "darkenergy_2026_12_09": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-09 · Cellular Warfare XXXVIII: dark energy, form 6 | 1 | 6 + critic (a revisit of the expansion shelf with 2025 data)\n- in: Hubble’s law, the expected slowing, the supernovae, flatness, the BAO ruler, the turnover; centre: the cosmological constant, 3.49 proton masses per m³; out: the vacuum mismatch, the age, the Hubble tension (5.80σ), DESI’s weakening hint, the far future, what it is (AMBER).\n- 7 of 13 topics repeat the expansion shelf (spheres/cosmos); the two independently written libraries agree.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxxviii">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'darkenergy\',\'XXXVIII\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
