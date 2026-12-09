import json
S=json.load(open('supercond.json'))
css=r'''#supercond{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e8f2f8;background-image:radial-gradient(ellipse at 50% 0,rgba(168,138,255,.18),transparent 60%);border:3px solid #2a5a7a;border-radius:4px;box-shadow:0 0 0 6px #06101a,0 0 0 9px #2a5a7a,0 0 0 18px #e8f2f8,0 0 0 21px #06101a,0 12px 40px rgba(0,0,0,.45)}
#supercond h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(42,90,122,.35)}
#supercond .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #06101a;border-radius:2px;box-shadow:inset 0 0 0 5px #e8f2f8,inset 0 0 0 7px #2a5a7a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#supercond .eli5 b{color:#06101a}
#supercond .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#2a5a7a}
#supercond .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#supercond .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#supercond a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #06101a;transition:transform .15s}
#supercond a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #06101a}
#supercond a.s.vt{box-shadow:0 0 0 3px #06101a}
#supercond a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#06101a}
#supercond a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#supercond a.s small{display:block;color:#06101a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#supercond .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='supercond'; box.setAttribute('aria-label','Cellular Warfare XXIX: superconductivity, six in, the Josephson volt at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXIX · Superconductivity</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · frost-white rings that push the field away</p><div class="eli5"><b>Like you’re five:</b> Some metals, when they get extremely cold, let electricity flow with no resistance at all, and they push magnets away so hard that a magnet can float above them. Six pages lead in: the metal that shoves fields out, electrons that pair up like dancers holding hands, one magic number, 3.53, that works for every ordinary superconductor, heavier atoms that need it colder, magnetism that comes in steps sized for pairs, and the field strong enough to break it. The middle page turns a voltage into an exact wiggle frequency, which is how the world checks its volts. Six pages lead out: sensors that feel the brain thinking, hospital scanners whose magnets never need plugging in, ten tonnes floating on a square metre, ceramics that work with cheap liquid nitrogen, a record squeezed between diamonds, and the room-temperature claims that keep failing, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#06101a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('quantum')||document.getElementById('bell')||document.getElementById('holes'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_SUPERCOND={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+95 · 2026-12-08 · CELLULAR WARFARE XXIX, SUPERCONDUCTIVITY (appended; nothing above edited). From the pasted fix list, item 3. Form 6 | 1 | 6 + critic. Folder spheres/supercond.
     in: London depth 16.80 nm, BCS gap 1.406 meV for Nb, 2 Delta / kTc = 3.5278, isotope 4.185 to 4.1447 K, flux quantum h/2e = 2.0678e-15 Wb, lead Hc 52.90 mT at 4.2 K;
     centre: Josephson K_J = 483597.848 GHz/V, 69085 junctions for 10 V at 70 GHz;
     out: SQUID 2.068 fT, MRI 63.866 MHz at 1.5 T, 0.5 T pushes 99.47 kPa, YBCO 15.64 K over liquid nitrogen, H3S 1.530e6 atm, room temperature 160.15 K away (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; CUMULATIVE LEDGER 1188 re-proved, 1187 faults caught, 0 unresolved (Chrome, 199 s).
     Fix 28.1: probe gate. Every planted fault on this shelf carries a one-line claim and a probe against measured data; 16/16 confirmed real breaks before build.
     Fix 28.2: placeholders name the field ({F:checkX(args):field}); the quantum shelf rebuilt byte-identical with field names.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-supercond"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-supercond">\n'+css+'\n</style>\n<script id="eris-supercond-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "supercond_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXIX: superconductivity, form 6 | 1 | 6 + critic (frost-white rings that push the field away)\n- in: Meissner expulsion and the London depth, the BCS gap, the 3.53 ratio, the isotope effect, flux quantisation at h/2e, the critical field; centre: the AC Josephson effect and the volt standard; out: SQUIDs, MRI magnets, magnetic levitation, the cuprates above liquid nitrogen, hydrides under pressure, room-temperature claims (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger 1188/1187/0; every planted fault probed against measured data.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxix">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'supercond\',\'XXIX\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
