import json
S=json.load(open('darkmatter.json'))
css=r'''#darkmatter{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f2eef8;background-image:radial-gradient(ellipse at 50% 0,rgba(154,122,255,.18),transparent 60%);border:3px solid #3a2a5a;border-radius:4px;box-shadow:0 0 0 6px #06040c,0 0 0 9px #3a2a5a,0 0 0 18px #f2eef8,0 0 0 21px #06040c,0 12px 40px rgba(0,0,0,.45)}
#darkmatter h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(58,42,90,.35)}
#darkmatter .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #06040c;border-radius:2px;box-shadow:inset 0 0 0 5px #f2eef8,inset 0 0 0 7px #3a2a5a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#darkmatter .eli5 b{color:#06040c}
#darkmatter .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#3a2a5a}
#darkmatter .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#darkmatter .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#darkmatter a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #06040c;transition:transform .15s}
#darkmatter a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #06040c}
#darkmatter a.s.vt{box-shadow:0 0 0 3px #06040c}
#darkmatter a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#06040c}
#darkmatter a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#darkmatter a.s small{display:block;color:#06040c;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#darkmatter .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='darkmatter'; box.setAttribute('aria-label','Cellular Warfare XXXVII: dark matter, six in, the budget at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXXVII · Dark Matter</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · five parts to one</p><div class="eli5"><b>Like you’re five:</b> Most of the stuff in the universe is invisible. We can’t see it, touch it or catch it, but we can feel its pull: it holds galaxies together and makes them spin. Six pages lead in: a swarm of galaxies moving far too fast, galaxies whose edges spin too fast, two clusters that crashed and left their mass behind, sound waves in the oldest light, the ordinary atoms counted two different ways, and why there wouldn’t have been time to make galaxies without it. The middle page is the universe’s budget: five parts dark matter to every one part of ordinary stuff. Six pages lead out: about three dark particles in every litre around you, why it isn’t neutrinos, why it isn’t dead stars, a tank of xenon that has heard nothing, the neutrinos coming back as a fog, and the big open question, what it is, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#06040c'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('neutrino')||document.getElementById('antimatter')||document.getElementById('hydrogen'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_DARKMATTER={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+103 · 2026-12-09 · CELLULAR WARFARE XXXVII, DARK MATTER (appended; nothing above edited). From the pasted fix list, item 36.5. Form 6 | 1 | 6 + critic. Folder spheres/darkmatter.
     in: Zwicky (1000/80)^2 = 156 (he wrote ~400; ~50 today); flat rotation 230 km/s, M(<30)/M(<10) = 3.00, Kepler 133 km/s; Bullet Cluster offset 8 sigma, ~90% dark; Omega_c h2 0.120 / Omega_b h2 0.0224 = 5.36; eta 6.12 -> 0.02234; atoms alone grow to 1.10e-2;
     centre: Omega_c 0.264, Omega_b 0.0493, 84.3% of matter dark;
     out: 3.0 per litre at 0.3 GeV/cm3 and 100 GeV; neutrinos < 0.57% of DM (11.2 eV needed); EROS-2 1 of ~42, < 8% of halo; LZ 4.2 t-yr, sigma < 2.2e-48 cm2 at 40 GeV; neutrino fog: xenon B8 4.7 vs SNO 5.09 (x1e6); what it is (AMBER);
     Fix 36.1: reference gate takes its helpers from op_page.tmpl every run. Fix 36.2: overlap gate on the fixed frame. Fix 36.3: per-page fingerprints, --touched. Fix 36.4: notes/neutrino-sources.md. Also: a fault gate refuses a planted fault that does not fire.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-darkmatter"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-darkmatter">\n'+css+'\n</style>\n<script id="eris-darkmatter-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "darkmatter_2026_12_09": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-09 · Cellular Warfare XXXVII: dark matter, form 6 | 1 | 6 + critic (five parts to one)\n- in: Zwicky’s cluster, Rubin’s flat curves, the Bullet Cluster, the background’s peaks, the atoms counted twice, too little time to grow; centre: the budget, 84.3% of matter dark; out: three per litre, not neutrinos, not dark stars, LZ’s silence, the neutrino fog, what it is (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger; every probe reads a declared measurement.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxxvii">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'darkmatter\',\'XXXVII\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
