import json
S=json.load(open('fusion.json'))
css=r'''#fusionring{margin:28px 0 16px;padding:32px 34px 26px;color:#2a0a3a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f6e8fa;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #8a2aaa;border-radius:4px;box-shadow:0 0 0 6px #14041a,0 0 0 9px #8a2aaa,0 0 0 18px #f6e8fa,0 0 0 21px #14041a,0 12px 40px rgba(0,0,0,.45)}
#fusionring h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a0a3a;text-shadow:2px 2px 0 rgba(138,42,170,.35)}
#fusionring .eli5{background:#fdf6ff;color:#2a0a3a;background:#fdf6ff;border:3px solid #14041a;border-radius:2px;box-shadow:inset 0 0 0 5px #f6e8fa,inset 0 0 0 7px #8a2aaa;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#fusionring .eli5 b{color:#14041a}
#fusionring .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#8a2aaa}
#fusionring .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#fusionring .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#fusionring a.s{display:block;text-decoration:none;color:#2a0a3a;background:#fdf6ff;border:3px solid #2a0a3a;border-radius:6px;box-shadow:0 0 0 3px #14041a;transition:transform .15s}
#fusionring a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #14041a}
#fusionring a.s.vt{box-shadow:0 0 0 3px #14041a}
#fusionring a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a0a3a;display:block;pointer-events:none;background:#14041a}
#fusionring a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#fusionring a.s small{display:block;color:#14041a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#fusionring .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a0a3a;padding:0 4px;border:1px solid #2a0a3a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='fusionring'; box.setAttribute('aria-label','Cellular Warfare XXII: fusion energy, six in, the Lawson triple product at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXII · Fusion</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · violet plasma rings climbing to the Lawson floor</p><div class="eli5"><b>Like you\\'re five:</b> Fusion is the Sun\\'s trick: squeeze tiny hydrogen nuclei together until they stick, and they give off lots of energy. Six pages lead in: which nuclei actually manage to fuse, the easiest fuel to light, why it must be hotter than about fifty million degrees, how magnets hold a gas nothing can touch, how thin that gas really is, and how each fusion\\'s energy splits. The middle page is the big test: thick enough, hot enough and held long enough, all at once. Six pages lead out: the laser shot that got more out than in, a giant machine that heats itself, fuel that has to be grown, less than a gram inside, beating the Sun per cubic metre, and a cleaner fuel that\\'s much harder to light. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#14041a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('reactorcore')||document.getElementById('decaychain')||document.getElementById('nucleus'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_FUSION={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+88 · 2026-12-08 · CELLULAR WARFARE XXII, FUSION ENERGY (appended; nothing above edited). "next" (chosen: fusion, building on XIX page 9 and XX page 3). Form 6 | 1 | 6 + critic.
     in: Gamow peak 30.92 keV at kT 10 keV, D-T <sigma v> 1.136e-22 m3/s (Bosch-Hale), ideal ignition 4.31 keV, Larmor radius 3.855 mm in 5.3 T, beta 2.87%, neutron share 79.9%;
     centre: the Lawson triple product, minimum 2.79e21 keV s/m3 at 13.5 keV, 14.5x more at 100 keV;
     out: NIF Q 1.537 (2022), ITER alpha heating 66.7%, tritium 56.1 kg per GW-year, 0.3487 g of fuel in the plasma, 2153x the Sun's core power density, p-B11 Gamow energy 19.11x D-T (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; rejects "cooler than the Sun", "hotter is always better", "the Sun burns more intensely"; CUMULATIVE LEDGER 1090 re-proved, 1075 faults caught, 0 unresolved (Chrome).
     Gates: numguard PASS, slugguard PASS; lint caught "three times the average" (really 2.06x the mean energy); gen now passes its own shelf to slugguard.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-fusion"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-fusion">\n'+css+'\n</style>\n<script id="eris-fusion-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "fusion_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXII: fusion energy, form 6 | 1 | 6 + critic (violet plasma rings climbing to the Lawson floor)\n- in: the Gamow peak, the D–T reactivity, the bremsstrahlung floor, the Larmor orbit, plasma beta, the neutron energy share; centre: the Lawson triple product (2.79×10²¹ keV·s/m³ at 13.5 keV); out: NIF ignition, ITER\'s burning plasma, tritium breeding, under a gram of fuel, the Sun\'s core against a reactor, proton–boron (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1090/1075/0. Built under all three gates.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
