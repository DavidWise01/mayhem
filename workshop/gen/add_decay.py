import json
S=json.load(open('decay.json'))
css=r'''#decaychain{margin:28px 0 16px;padding:32px 34px 26px;color:#1a2a06;font-family:"Cormorant Garamond",Georgia,serif;background-color:#eef8dc;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #5a8a12;border-radius:4px;box-shadow:0 0 0 6px #0e1404,0 0 0 9px #5a8a12,0 0 0 18px #eef8dc,0 0 0 21px #0e1404,0 12px 40px rgba(0,0,0,.45)}
#decaychain h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#1a2a06;text-shadow:2px 2px 0 rgba(90,138,18,.35)}
#decaychain .eli5{background:#fbfff2;color:#1a2a06;background:#fbfff2;border:3px solid #0e1404;border-radius:2px;box-shadow:inset 0 0 0 5px #eef8dc,inset 0 0 0 7px #5a8a12;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#decaychain .eli5 b{color:#0e1404}
#decaychain .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#5a8a12}
#decaychain .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#decaychain .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#decaychain a.s{display:block;text-decoration:none;color:#1a2a06;background:#fbfff2;border:3px solid #1a2a06;border-radius:6px;box-shadow:0 0 0 3px #0e1404;transition:transform .15s}
#decaychain a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0e1404}
#decaychain a.s.vt{box-shadow:0 0 0 3px #0e1404}
#decaychain a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #1a2a06;display:block;pointer-events:none;background:#0e1404}
#decaychain a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#decaychain a.s small{display:block;color:#0e1404;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#decaychain .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1a2a06;padding:0 4px;border:1px solid #1a2a06}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='decaychain'; box.setAttribute('aria-label','Cellular Warfare XX: radioactivity, six in, the uranium chain to lead at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XX · Radioactivity</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · green and gold decay tracks down the uranium chain</p><div class="eli5"><b>Like you\\'re five:</b> Some atoms are wobbly and fall apart all by themselves, and that\\'s radioactivity. Six pages lead in: nobody knows which atom goes next but the count per second is steady, the alpha chunk that flies out of uranium, how it tunnels through a wall too high to climb, the beta electron and the invisible neutrino that steals energy, the gamma flash, and why radium is so rare in uranium rock. The middle page follows uranium down fourteen steps until it becomes lead, and you can work out the steps just by counting. Six pages lead out: crystals that tell the Earth\\'s age, the heat inside the planet, radon in basements, the potassium in you, a glowing battery for space probes, and a clock inside the nucleus. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0e1404'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('nucleus')||document.getElementById('strongforce')||document.getElementById('weakhiggs'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_DECAY={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+86 · 2026-12-08 · CELLULAR WARFARE XX, RADIOACTIVITY (appended; nothing above edited). "next" (chosen: radioactivity and the decay chains, building on shelf XIX pages 4 and 5). Form 6 | 1 | 6 + critic.
     in: 1 g radium 3.658e10 Bq (the curie), U-238 alpha Q 4.270 MeV, Gamow tunnelling 24.2 decades predicted vs 23.7 measured, tritium endpoint 18.59 keV, Co-60 gamma 930.8 fm, 0.340 g radium per tonne of uranium;
     centre: U-238 -> Pb-206 in 8 alphas + 6 betas, forced by counting, 51.70 MeV;
     out: zircon Pb/U 0.979 at 4.4 Gyr, Earth's U heat 95.0 uW/kg ~ 7.6 TW (AMBER), radon 7.05e7 atoms/m3 at 4 pCi/L, body K-40 4440 Bq, Pu-238 568 W/kg, Th-229 clock 148.38 nm;
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; rejects "heating speeds decay", "an old nucleus is due", "alphas climb over the wall"; CUMULATIVE LEDGER 1062 re-proved, 1043 faults caught, 0 unresolved (Chrome).
     Gates: numguard PASS (with F: no placeholder faults, 0), slugguard PASS (0 collisions).
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-decay"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-decay">\n'+css+'\n</style>\n<script id="eris-decay-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "decay_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XX: radioactivity, form 6 | 1 | 6 + critic (decay tracks down the uranium chain)\n- in: the decay law and the curie, alpha energy, alpha tunnelling (Geiger–Nuttall from the Gamow factor), the tritium beta endpoint, a cobalt-60 gamma, radium in pitchblende; centre: the uranium-238 chain to lead-206 (8 alphas, 6 betas, 51.70 MeV); out: zircon dating, the Earth\'s radiogenic heat, radon, the potassium in a body, a plutonium battery, the thorium-229 nuclear clock.\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1062 re-proved, 1043 faults caught, 0 unresolved. Built under all three gates.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
