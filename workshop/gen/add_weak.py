import json
S=json.load(open('weak.json'))
css=r'''#weakhiggs{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#fdf1e2;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #c8781a;border-radius:4px;box-shadow:0 0 0 6px #1e0e04,0 0 0 9px #c8781a,0 0 0 18px #fdf1e2,0 0 0 21px #1e0e04,0 12px 40px rgba(0,0,0,.45)}
#weakhiggs h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(200,120,26,.35)}
#weakhiggs .eli5{background:#fffbf6;color:#2a1a0e;background:#fffbf6;border:3px solid #1e0e04;border-radius:2px;box-shadow:inset 0 0 0 5px #fdf1e2,inset 0 0 0 7px #c8781a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#weakhiggs .eli5 b{color:#1e0e04}
#weakhiggs .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#c8781a}
#weakhiggs .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#weakhiggs .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#weakhiggs a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffbf6;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #1e0e04;transition:transform .15s}
#weakhiggs a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1e0e04}
#weakhiggs a.s.vt{box-shadow:0 0 0 3px #1e0e04}
#weakhiggs a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#1e0e04}
#weakhiggs a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#weakhiggs a.s small{display:block;color:#1e0e04;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#weakhiggs .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='weakhiggs'; box.setAttribute('aria-label','Cellular Warfare XVII: the weak force and the Higgs, six in, the Higgs value from the muon clock at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XVII · The Weak Force and the Higgs</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · amber and violet: the W, the neutrinos and the Higgs value</p><div class="eli5"><b>Like you\\'re five:</b> The weak force is the one that lets particles change into other particles: it\\'s why the Sun can burn. Six pages lead in: timing a muon to measure the weak force, predicting the heavy W before anyone saw it, two forces that are one force seen at an angle, counting ghostly neutrinos by weighing what\\'s missing, the missing energy that meant a neutrino, and a force that can tell left from right. In the middle: the Higgs field fills all of space with one setting, 246, worked out from that muon stopwatch, and every particle\\'s weight is how strongly it sticks to it. Six pages lead out: neutrinos changing their kind, so they weigh a tiny bit, sixty billion from the Sun through your thumbnail every second, counting quark colours with a stopwatch, why the weak force isn\\'t really weak, and a neutrino flying through the whole Earth. Every number comes from the code.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1e0e04'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('qedlines')||document.getElementById('diracsea')||document.getElementById('schrodingercloud'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_WEAK={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+83 · 2026-12-08 · CELLULAR WARFARE XVII, THE WEAK FORCE AND THE HIGGS (appended; nothing above edited). From the recommended upgrades: "Next shelf: the weak force and the Standard Model". Form 6 | 1 | 6 + critic.
     in: muon lifetime from G_F 2.1873 us (2.1970), M_W 80.24 GeV predicted (80.377), sin^2 theta_W 0.2231 on-shell, N_nu 3.008 from the Z invisible width, neutron Q 0.7823 MeV, pi->e/pi->mu 1.283e-4 (helicity);
     centre: v = (sqrt2 G_F)^(-1/2) = 246.22 GeV; couplings y_t 0.992, y_b 0.024, y_e 2.9e-6, g 0.653, lambda 0.129;
     out: oscillation 496 km/GeV, m3 >= 50 meV, solar flux 6.36e10 cm^-2 s^-1, Gamma_W 2.096 GeV (AMBER), g 0.652 > e 0.313, Earth crossing 2.83e-5 (AMBER);
     14 the critic: 11 LIT, 2 AMBER, 0 DEAD; rejects "neutrinos massless", "a tiny weak coupling", "the Higgs gives the proton its mass"; a blind colony rejected; CUMULATIVE LEDGER 1020 re-proved, 997 faults caught, 0 unresolved (Chrome).
     Gates: numguard (per page) PASS and slugguard PASS, both now inside the generator. Also appended: an automatic number trace on all 196 pages of shelves I-XIII and XV.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-weak"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-weak">\n'+css+'\n</style>\n<script id="eris-weak-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "weak_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XVII: the weak force and the Higgs, form 6 | 1 | 6 + critic (amber and violet)\n- in: the muon lifetime and G_F, the W mass predicted, the weak mixing angle, three neutrinos from the Z width, neutron decay, pion helicity suppression; centre: the Higgs vacuum value 246 GeV and masses as couplings; out: neutrino oscillation, neutrino mass bounds, the solar neutrino flux, the W width, why the weak force looks weak, a neutrino crossing the Earth.\n- 14: a critic of all 13 (11 LIT, 2 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1020/997/0. Built under two gates: numbers from code, and no reused slugs.\n- every earlier Cellular Warfare page now carries an automatic number trace.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
