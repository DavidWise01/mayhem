import json
S=json.load(open('casimir.json'))
css=r'''#casimirgap{margin:28px 0 16px;padding:32px 34px 26px;color:#111;font-family:"Futura","Helvetica Neue",Arial,sans-serif;background-color:#f4f1ea;background-image:linear-gradient(#d7261e,#d7261e),linear-gradient(#f2c300,#f2c300);background-size:90px 60px,60px 40px;background-position:100% 0,0 100%;background-repeat:no-repeat;border:10px solid #111;box-shadow:12px 12px 0 #1f3fae,0 12px 40px rgba(0,0,0,.35)}
#casimirgap h2{margin:0 0 10px;text-align:center;font:800 50px/1.02 "Futura","Helvetica Neue",Arial,sans-serif;color:#111;text-transform:uppercase}
#casimirgap .eli5{background:#fffaf0;color:#111;background:#fff;border:8px solid #111;border-radius:0;box-shadow:inset 16px 0 0 #f2c300;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#casimirgap .eli5 b{color:#d7261e}
#casimirgap .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#casimirgap .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#casimirgap a.s{display:block;text-decoration:none;color:#111;background:#fffaf0;border:3px solid #111;border-radius:6px;box-shadow:0 0 0 3px #d7261e;transition:transform .15s}
#casimirgap a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #d7261e}
#casimirgap a.s.vt{box-shadow:0 0 0 3px #d7261e}
#casimirgap a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #111;display:block;pointer-events:none;background:#d7261e}
#casimirgap a.s div{padding:4px 8px;font:700 12px/1.3 "Futura","Helvetica Neue",Arial,sans-serif}#casimirgap a.s small{display:block;color:#d7261e;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#casimirgap .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#111;padding:0 4px;border:1px solid #111}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='casimirgap'; box.setAttribute('aria-label','Casimir, as above, so below: thirteen De Stijl compositions, from the zero-point energy and the pressure between mirrors to the orbit–atom mirror, the fractal quantum path, van der Waals, stiction and the sphere and plate, plus a force from jostling and the ledger');
    box.innerHTML='<h2>Casimir: As Above, So Below</h2><div class="eli5"><b>Like you\\'re five:</b> Empty space is not really empty: it is full of tiny jiggles. Put two mirrors very close together and fewer jiggles fit between them than outside, so the outside pushes the mirrors together. That push is the Casimir effect. These thirteen pages check it, and also check an old idea: as above, so below, the way an atom is a bit like a little solar system. The pages find where that is true (the same orbit rules, energy levels that copy closed orbits, big atoms acting like planets) and where it breaks (a pretend atom would crash in a blink, while Earth would take forever). They also look at patterns that look the same when you zoom in, and where that stops. Each page looks like a Dutch painting of black lines and red, blue and yellow blocks, with a bar showing what size of the world it is about. On the fourteenth, two big disks get pushed together by a crowd of tiny bumping walkers, though nothing pulls them, then every page this world has ever built is re-checked.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('plancktone')||document.getElementById('infernoleaf')||document.getElementById('newtonfolio'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#d7261e'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_CASIMIR={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+48 · 2026-12-05 · CASIMIR: AS ABOVE, SO BELOW (appended; nothing above edited). Asked for as "now do cassimir, 13 + 1", framed by "with plank think fractal, self similar, as above so below, or orbital / quantum mechanics are mirrored for the most part". Style in the subject's own manner: DUTCH DE STIJL; each page carries a scale bar from the Planck length to the universe. Block id checked unique.
     01 the zero-point energy (½ħω), 02 counting the modes (−π³/360 to 1e-7), 03 the Casimir pressure (1.300 mPa at 1 µm, 1.28 atm at 10 nm), 04 as above, so below (slope −4.0000; breaks at 3.28 µm), 05 the vacuum catastrophe (10^123), 06 the mirror: closed orbits, shared levels (hydrogen degeneracy),
     07 the correspondence principle (ratio → 1.0002), 08 where the mirror cracks (16 ps vs 1e23 yr), 09 the fractal quantum path (D = 2.03), 10 the force changes its law (1/r⁶ → 1/r⁷ at 41 nm), 11 stiction (pull-in at 4/5), 12 the sphere and the plate (272 pN), 13 Kepler's third law in the atom (1.500000);
     14 a force from jostling (depletion: 47%, 11%, 54% vs control 9%, 3%, 8%), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +600 re-proved, -546 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''












s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-casimir"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-casimir">\n'+css+'\n</style>\n<script id="eris-casimir-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "casimir_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Casimir: as above, so below (De Stijl)\n- 13 canvases on the Casimir effect and the orbit-atom mirror: zero-point energy, the Casimir energy by regularised mode counting, the Casimir pressure, scale invariance and its thermal breakdown, the vacuum catastrophe, hydrogen degeneracy as the counterpart of closed Kepler orbits, the correspondence principle, the classical atom collapse vs gravitational-wave decay, the dimension-2 quantum path, van der Waals to Casimir-Polder, MEMS pull-in, sphere-plate proximity force, Kepler third law in the Bohr atom; plus one (01-14), each on an original De Stijl composition drawn on load with a Planck-to-universe scale bar; page 14 is the depletion force against a pass-through control and carries the cumulative ledger (600 claims, 546 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
