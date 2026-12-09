import json
S=json.load(open('si2019.json'))
css=r'''#si2019{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#eef4ee;background-image:radial-gradient(ellipse at 50% 0,rgba(232,216,160,.18),transparent 60%);border:3px solid #3a6a4a;border-radius:4px;box-shadow:0 0 0 6px #0a0e0c,0 0 0 9px #3a6a4a,0 0 0 18px #eef4ee,0 0 0 21px #0a0e0c,0 12px 40px rgba(0,0,0,.45)}
#si2019 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(58,106,74,.35)}
#si2019 .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #0a0e0c;border-radius:2px;box-shadow:inset 0 0 0 5px #eef4ee,inset 0 0 0 7px #3a6a4a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#si2019 .eli5 b{color:#0a0e0c}
#si2019 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#3a6a4a}
#si2019 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#si2019 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#si2019 a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #0a0e0c;transition:transform .15s}
#si2019 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0a0e0c}
#si2019 a.s.vt{box-shadow:0 0 0 3px #0a0e0c}
#si2019 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#0a0e0c}
#si2019 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#si2019 a.s small{display:block;color:#0a0e0c;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#si2019 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='si2019'; box.setAttribute('aria-label','Cellular Warfare XXXI: the 2019 SI, six in, the seven fixed constants at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXXI · The 2019 SI</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · seven pillars of fixed numbers holding up every unit</p><div class="eli5"><b>Like you’re five:</b> Every measurement in the world, every second, metre and kilogram, used to lean on things people made: a metal bar, a metal lump in a vault. On 20 May 2019 they were all rebuilt from seven numbers of nature, fixed forever. Six pages lead in: the second from a caesium atom’s wiggle, the metre from the speed of light, the kilogram from Planck’s constant, the ampere by counting charges, the kelvin from jiggling energy, and the mole as a plain number. The middle page shows the seven numbers holding up every unit. Six pages lead out: the unit built on your eye, the retired metal kilogram, the roundest ball ever made, how your phone’s GPS needs Einstein, clocks that tick with light, and the plan to rewrite the second, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0a0e0c'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('qhall')||document.getElementById('supercond')||document.getElementById('quantum'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_SI2019={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+97 · 2026-12-08 · CELLULAR WARFARE XXXI, THE 2019 SI (appended; nothing above edited). From the pasted fix list, item 30.4. Form 6 | 1 | 6 + critic. Folder spheres/si2019.
     in: second (Cs 9192631770 Hz, 32.6123 mm), metre (c exact 1983), kilogram (1.4755214e40 h dv/c2), ampere (6.2415090745e18 e/s), kelvin (kT 23.5391 meV at 273.16 K), mole (carbon-12 mole 11.9999999959 g);
     centre: 20 May 2019, seven exact constants; K_J and R_K exact, volt moved 1.0667e-7, ohm -1.7794e-8, Faraday 96485.33212 C/mol;
     out: candela 555.171 nm, Le Grand K drift ~50 ug vs Kibble 9.1 ppb, Si-28 sphere 93.60 mm / 2.15254e25 atoms, GPS +38.51 us/day (4.4567e-10 vs built-in 4.4673e-10), Sr/Cs 46692.61, a new second (AMBER, decision set for 2030);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; CUMULATIVE LEDGER 1216 re-proved, 1219 faults caught, 0 unresolved (Chrome, 186 s).
     Fix 30.1: arrow gate (an ARROW direction written as an end point stops the build); it finds 5 such calls on frozen shelves (bell 2, quantum 1, supercond 1, starlife 1), not edited.
     Fix 30.2: the caption records where it ends; top labels (TOPL) sit below it. Fix 30.3: live_check.sh waits for the deploy, then checks every path.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-si2019"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-si2019">\n'+css+'\n</style>\n<script id="eris-si2019-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "si2019_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXXI: the 2019 SI, form 6 | 1 | 6 + critic (seven pillars of fixed numbers holding up every unit)\n- in: the second, the metre, the kilogram, the ampere, the kelvin, the mole; centre: the seven exact constants of 20 May 2019; out: the candela, Le Grand K, the silicon-28 sphere, GPS and relativity, optical clocks, a new definition of the second (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger 1216/1219/0; every planted fault probed against measured data.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxxi">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'si2019\',\'XXXI\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
