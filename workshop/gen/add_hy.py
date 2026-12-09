import json
S=json.load(open('hydrogen.json'))
css=r'''#hydrogen{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f8eeee;background-image:radial-gradient(ellipse at 50% 0,rgba(255,138,106,.18),transparent 60%);border:3px solid #7a2a2a;border-radius:4px;box-shadow:0 0 0 6px #100606,0 0 0 9px #7a2a2a,0 0 0 18px #f8eeee,0 0 0 21px #100606,0 12px 40px rgba(0,0,0,.45)}
#hydrogen h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(122,42,42,.35)}
#hydrogen .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #100606;border-radius:2px;box-shadow:inset 0 0 0 5px #f8eeee,inset 0 0 0 7px #7a2a2a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#hydrogen .eli5 b{color:#100606}
#hydrogen .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#7a2a2a}
#hydrogen .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#hydrogen .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#hydrogen a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #100606;transition:transform .15s}
#hydrogen a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #100606}
#hydrogen a.s.vt{box-shadow:0 0 0 3px #100606}
#hydrogen a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#100606}
#hydrogen a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#hydrogen a.s small{display:block;color:#100606;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#hydrogen .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='hydrogen'; box.setAttribute('aria-label','Cellular Warfare XXXIV: hydrogen, six in, one line with two unknowns at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXXIV · Hydrogen</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · one red line and fifteen digits</p><div class="eli5"><b>Like you’re five:</b> Hydrogen is the simplest atom, one proton and one electron, and it is the most carefully measured thing in all of science. Six pages lead in: four coloured lines and a schoolteacher’s rule, the ladder inside the atom, a heavier twin, adding Einstein, the last big nudge, and a measurement to fifteen digits. The middle page shows why one measurement can’t pin down two unknowns at once. Six pages lead out: the shrinking proton puzzle, how it mostly settled, the antimatter mirror atom, the radio glow that maps our galaxy, the mirror atom’s radio note, and one measurement that still disagrees, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#100606'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('gminus2')||document.getElementById('constancy')||document.getElementById('si2019'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_HYDROGEN={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+100 · 2026-12-08 · CELLULAR WARFARE XXXIV, HYDROGEN (appended; nothing above edited). From the pasted fix list, item 33.4. Form 6 | 1 | 6 + critic. Folder spheres/hydrogen.
     in: H-alpha 656.470 nm (vacuum); ionisation 13.59829 eV; H-D 1S-2S shift 671.0070 GHz (reduced mass) vs 670.994334606 measured; Bohr 22.99 GHz off, Dirac 7.102 GHz; 1S Lamb 8172.742 MHz, residual 48.7 MHz; 1S-2S 2466061413187035(10) Hz at 243.135 nm;
     centre: one line, two unknowns: r_p 0.8775 -> 0.84087 fm moves cR 114.9 kHz = 3.492e-11, 8600 x the line's error;
     out: puzzle 7.16 sigma; 2026 2S-nS 0.8433(31) fm, 0.78 sigma from muonic; antihydrogen 1S-2S to 2e-12 (4.93 kHz); 21 cm 1420405751.768 Hz; antihydrogen hyperfine 4 ppm (2026); 2S-8D 0.8584(51), 2.53 sigma (AMBER);
     Fix 33.1: gen_selftest.sh (awkward names, build_cumul, nothing written; catches last turn's [A-Z_] bug when reverted). Fix 33.2: vis_check judges edge density (blueprint 4.30% vs 0.4% floor). Fix 33.3: every probe must read a declared measurement; a scan of 401 scale factors reports insensitive probes as advisories.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-hydrogen"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-hydrogen">\n'+css+'\n</style>\n<script id="eris-hydrogen-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "hydrogen_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXXIV: hydrogen, form 6 | 1 | 6 + critic (one red line and fifteen digits)\n- in: Balmer’s lines, Bohr’s ladder, the reduced mass and deuterium, Dirac, the 1S Lamb shift, the two-photon 1S–2S line; centre: the Rydberg constant and the proton radius, one line and two unknowns; out: the proton-radius puzzle, its settling, antihydrogen 1S–2S, the 21 cm line, antihydrogen’s hyperfine splitting, the 2S–8D tension (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger; every probe reads a declared measurement.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxxiv">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'hydrogen\',\'XXXIV\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
