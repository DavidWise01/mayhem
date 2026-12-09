import json
S=json.load(open('kelvin.json'))
css=r'''#kelvindial{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1d12;font-family:"Libre Baskerville",Georgia,serif;background-color:#f3ead6;background-image:radial-gradient(circle at 96% 8%,#f6dc8c 0 12px,#d4a94e 13px 24px,#8a6420 25px 27px,transparent 28px);border:4px solid #b8892e;border-radius:10px;box-shadow:0 0 0 3px #f6dc8c,0 0 0 10px #6b2a1a,0 0 0 14px #b8892e,0 12px 40px rgba(0,0,0,.4)}
#kelvindial h2{margin:0 0 10px;text-align:center;font:700 50px/1.04 "Libre Baskerville",Georgia,serif;color:#6b2a1a;text-shadow:1px 1px 0 #f6dc8c}
#kelvindial .eli5{background:#fffaf0;color:#2a1d12;background:#fffaf0;border:3px solid #b8892e;border-radius:8px;box-shadow:inset 0 0 0 5px #f3ead6,inset 0 0 0 7px #3e8e7e;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#kelvindial .eli5 b{color:#6b2a1a}
#kelvindial .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#kelvindial .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#kelvindial a.s{display:block;text-decoration:none;color:#2a1d12;background:#fffaf0;border:3px solid #2a1d12;border-radius:6px;box-shadow:0 0 0 3px #6b2a1a;transition:transform .15s}
#kelvindial a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #6b2a1a}
#kelvindial a.s.vt{box-shadow:0 0 0 3px #6b2a1a}
#kelvindial a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1d12;display:block;pointer-events:none;background:#6b2a1a}
#kelvindial a.s div{padding:4px 8px;font:700 12px/1.3 "Libre Baskerville",Georgia,serif}#kelvindial a.s small{display:block;color:#6b2a1a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#kelvindial .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1d12;padding:0 4px;border:1px solid #2a1d12}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='kelvindial'; box.setAttribute('aria-label','Kelvin, the +1: thirteen brass instruments, from absolute zero, the Carnot engine and Joule–Kelvin cooling to the ages of the Earth and Sun, the Atlantic cable, the tide machine, whirls, waves and wakes, droplets, negative temperature and the unreachable zero, plus Kac’s ring and the ledger');
    box.innerHTML='<h2>Kelvin: the +1</h2><div class="eli5"><b>Like you\\'re five:</b> Lord Kelvin was a Scottish scientist and inventor who gave us the temperature scale that starts at absolute zero, the coldest anything can be. If the Casimir pages were the minus side (empty space pushing in), these are the plus side: heat, energy and time running forwards. They check his ideas: why every gas points to the same coldest temperature, the best a steam engine can ever do, why spraying gas makes it cold, how old he thought the Earth and Sun were (and why he was wrong), why messages under the ocean arrived slowly, his tide-predicting machine of brass wheels, whirlpools that keep their spin, wind making waves, the V behind every boat, why clouds need dust, temperatures below zero that are actually hotter than infinity, and why you can never quite reach absolute zero. Each page looks like an old brass scientific instrument, with a thermometer showing what temperatures it is about. On the fourteenth, simple back-and-forth rules make things mix and never unmix by themselves, then every page this world has ever built is re-checked.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('casimirgap')||document.getElementById('plancktone')||document.getElementById('infernoleaf'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#6b2a1a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_KELVIN={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+49 · 2026-12-05 · KELVIN, THE +1 (appended; nothing above edited). Asked for as "do the same but for kelvin , cassimir is considered -1, kelvin is +1". Style in the subject's own manner: VICTORIAN BRASS INSTRUMENT; each page carries a temperature ladder from 10^-10 K to 10^32 K. Block id checked unique.
     01 absolute zero (two gases meet at -273.150 °C), 02 the Carnot engine (40.0000% for three gases), 03 Joule-Kelvin cooling (0.244 K/bar, inversion 852 K), 04 Kelvin's age of the Earth (96 Myr vs 4,540), 05 Kelvin's age of the Sun (15.7 Myr; fusion 10.4 Gyr), 06 the law of squares (delay ∝ L^2.000),
     07 the tide-predicting machine (0.4 cm forecast), 08 the circulation theorem (1.0000 held), 09 Kelvin-Helmholtz (6.68 m/s), 10 the Kelvin wake (19.471° at every speed), 11 the Kelvin equation (×2.943 at 1 nm), 12 below zero, above infinity (energy flows out of the negative system), 13 the unreachable zero (÷100 a cycle);
     14 Kac's ring (imbalance 0.010, 0.046, 0.010, exactly reversed; control 1), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +614 re-proved, -561 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''













s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-kelvin"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-kelvin">\n'+css+'\n</style>\n<script id="eris-kelvin-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "kelvin_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Kelvin, the +1 (Victorian brass instrument)\n- 13 canvases on Lord Kelvin: absolute zero from gas thermometers, the Carnot engine and the absolute scale, Joule-Kelvin throttling, his conductive age of the Earth, the Kelvin-Helmholtz age of the Sun, the telegraph law of squares, harmonic tide prediction, the circulation theorem, the Kelvin-Helmholtz instability threshold, the 19.47 degree Kelvin wake, the Kelvin equation for droplets, negative absolute temperature, the unattainability of absolute zero; plus one (01-14), each on an original brass instrument drawn on load with a temperature ladder; page 14 is Kac ring irreversibility against a no-marker control and carries the cumulative ledger (614 claims, 561 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
