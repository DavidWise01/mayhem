import json
S=json.load(open('antimatter.json'))
css=r'''#antimatter{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f4eef8;background-image:radial-gradient(ellipse at 50% 0,rgba(255,122,208,.18),transparent 60%);border:3px solid #5a2a6a;border-radius:4px;box-shadow:0 0 0 6px #0a0612,0 0 0 9px #5a2a6a,0 0 0 18px #f4eef8,0 0 0 21px #0a0612,0 12px 40px rgba(0,0,0,.45)}
#antimatter h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(90,42,106,.35)}
#antimatter .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #0a0612;border-radius:2px;box-shadow:inset 0 0 0 5px #f4eef8,inset 0 0 0 7px #5a2a6a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#antimatter .eli5 b{color:#0a0612}
#antimatter .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#5a2a6a}
#antimatter .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#antimatter .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#antimatter a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #0a0612;transition:transform .15s}
#antimatter a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0a0612}
#antimatter a.s.vt{box-shadow:0 0 0 3px #0a0612}
#antimatter a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#0a0612}
#antimatter a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#antimatter a.s small{display:block;color:#0a0612;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#antimatter .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='antimatter'; box.setAttribute('aria-label','Cellular Warfare XXXV: antimatter, six in, all of the mass turned to light at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXXV · Antimatter</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · a billion and one</p><div class="eli5"><b>Like you’re five:</b> Every particle has a mirror twin with the opposite charge: antimatter. When a particle meets its twin, both vanish in a flash of light. Six pages lead in: an equation with two answers, a track that bent the wrong way, two flashes flying apart, a tiny atom that eats itself, a giant machine built to make the antiproton, and twins weighed equal to sixteen parts in a trillion. The middle page shows why antimatter is the strongest fuel there is: all of the mass becomes energy. Six pages lead out: antimatter in hospital scanners, antimatter falling down not up, the one extra particle of matter per billion that became everything, the recipe for making it, the neutrino hunt, and the big unanswered question, why matter won, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0a0612'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('hydrogen')||document.getElementById('gminus2')||document.getElementById('constancy'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_ANTIMATTER={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+101 · 2026-12-09 · CELLULAR WARFARE XXXV, ANTIMATTER (appended; nothing above edited). From the pasted fix list, item 34.4. Form 6 | 1 | 6 + critic. Folder spheres/antimatter.
     in: Dirac pair threshold 1.021998 MeV; Anderson 1932 track 63 -> 23 MeV/c (a proton would carry 281.9 keV); 2 x 510.99895 keV back to back; positronium 6.8028 eV; antiproton threshold 6 m_p c^2 = 5629.6 MeV (Bevatron 6.2 GeV, 1955); BASE q/m equal to 16 ppt;
     centre: E = 2mc^2, 1 g + 1 g = 1.7975e14 J = 42.96 kt; fission converts 0.091%;
     out: PET dx = c dt/2 = 7.49 cm per 500 ps; ALPHA-g (0.75 +- 0.13 +- 0.16) g, 1.21 sigma from 1 g, 8.49 sigma from -1 g; eta 6.12e-10 (CMB) vs 6.143e-10 (BBN), 0.12 sigma; Sakharov + kaon |eps| 2.228e-3; T2K+NOvA 2025 delta_CP NO interval includes 0; why matter won (AMBER);
     Fix 34.1: probe scan adds 30 factors 1 +- 10^-k (hydrogen advisories 3 -> 0). Fix 34.2: ghost check samples 2 s and counts requestAnimationFrame frames. Fix 34.3: build_shelf.sh --pages-only, gated by a ledger stamp over every lib and test.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-antimatter"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-antimatter">\n'+css+'\n</style>\n<script id="eris-antimatter-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "antimatter_2026_12_09": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-09 · Cellular Warfare XXXV: antimatter, form 6 | 1 | 6 + critic (a billion and one)\n- in: Dirac’s two answers, Anderson’s positron, two photons of 511 keV, positronium, the antiproton, twins to 16 ppt; centre: E = 2mc², all of the mass; out: PET, antimatter falls down, the baryon-to-photon ratio, Sakharov and kaon CP violation, neutrino CP, why matter won (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger; every probe reads a declared measurement.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxxv">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'antimatter\',\'XXXV\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
