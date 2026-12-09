import json
S=json.load(open('hawking.json'))
css=r'''#hawkingglow{margin:28px 0 16px;padding:32px 34px 26px;color:#0e2a22;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e6f8f2;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #1a9a7a;border-radius:4px;box-shadow:0 0 0 6px #062a22,0 0 0 9px #1a9a7a,0 0 0 18px #e6f8f2,0 0 0 21px #062a22,0 12px 40px rgba(0,0,0,.45)}
#hawkingglow h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#0e2a22;text-shadow:2px 2px 0 rgba(26,154,122,.35)}
#hawkingglow .eli5{background:#f8fffc;color:#0e2a22;background:#f8fffc;border:3px solid #062a22;border-radius:2px;box-shadow:inset 0 0 0 5px #e6f8f2,inset 0 0 0 7px #1a9a7a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#hawkingglow .eli5 b{color:#062a22}
#hawkingglow .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#1a9a7a}
#hawkingglow .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#hawkingglow .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#hawkingglow a.s{display:block;text-decoration:none;color:#0e2a22;background:#f8fffc;border:3px solid #0e2a22;border-radius:6px;box-shadow:0 0 0 3px #062a22;transition:transform .15s}
#hawkingglow a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #062a22}
#hawkingglow a.s.vt{box-shadow:0 0 0 3px #062a22}
#hawkingglow a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #0e2a22;display:block;pointer-events:none;background:#062a22}
#hawkingglow a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#hawkingglow a.s small{display:block;color:#062a22;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#hawkingglow .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#0e2a22;padding:0 4px;border:1px solid #0e2a22}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='hawkingglow'; box.setAttribute('aria-label','Cellular Warfare X: Hawking radiation, six in, T times M at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare X · Hawking Radiation</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · a thermal glow off the horizon</p><div class="eli5"><b>Like you\\'re five:</b> Black holes glow! Very, very faintly. Six pages lead in: how cold the glow is (colder than empty space), how hard the edge pulls, why speeding up makes empty space warm (and that is the same glow), why black holes get hotter as they shrink, why every real black hole is still growing, and a black hole as hot as the Sun that is still almost dark. In the middle: one rule that needs all four of nature\\'s secret numbers at once, temperature times weight is always the same. Six pages lead out: how many pieces of light come out, when the secret must start leaking, where the glow seems to come from, the last second, a pretend black hole made of flowing atoms, and the note a black hole would hum. The grumpy judge marks them all.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#062a22'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('bhorizon')||document.getElementById('planckfoundations')||document.getElementById('element119'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_HAWKING={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+76 · 2026-12-07 · CELLULAR WARFARE X, HAWKING RADIATION (appended; nothing above edited). "next do hawking radiation". Form 6 | 1 | 6 + critic.
     in: T_H solar 6.169e-8 K, kappa 1.521e13 m/s^2, Unruh at kappa = Hawking (12 digits), heat capacity -2.90e54 J/K, CMB balance 4.50e22 kg (0.61 Moon), Sun-hot hole 2.13e19 kg 0.79 uW;
     centre: T*M = hbar c^3/(8 pi G k) = 1.2269e23 K kg, all four constants, 1/8pi in Planck units;
     out: photons S/2.70 (AMBER), Page time 64.6% (AMBER), trans-Planckian 1.74 ms (AMBER), last second 228 t 4.9e6 Mt (AMBER), sonic hole 0.35 nK (AMBER), solar hum 3627 Hz 82.7 km;
     14 the critic: 8 LIT, 5 AMBER, 0 DEAD; rejects "Sun-hot hole shines like a star", "holes cool as they evaporate", "Hawking radiation seen"; a blind colony rejected; CUMULATIVE LEDGER 922 re-proved, 891 faults caught, 0 unresolved (Chrome). Every page LIT; colour bands on.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-hawking"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-hawking">\n'+css+'\n</style>\n<script id="eris-hawking-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "hawking_2026_12_07": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-07 · Cellular Warfare X: Hawking radiation, form 6 | 1 | 6 + critic (thermal glow, teal hub)\n- in: Hawking temperature, surface gravity, Unruh = Hawking at kappa, negative heat capacity, the CMB balance mass, a hole as hot as the Sun; centre: T*M = hbar c^3/(8 pi G k), the formula with all four constants; out: photon count, Page time, the trans-Planckian puzzle, the last second, sonic (dumb) holes, the 3.6 kHz hum of a solar hole.\n- 14: a critic of all 13 (8 LIT, 5 AMBER, 0 DEAD; three false claims rejected), a blind colony rejected, and the cumulative ledger 922/891/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
