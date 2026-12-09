import json
S=json.load(open('eternals.json'))
css=r'''#eternals{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e8eefc;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #122a66,0 0 0 9px #b5321a,0 0 0 18px #e8eefc,0 0 0 21px #122a66,0 12px 40px rgba(0,0,0,.45)}
#eternals h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#eternals .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #122a66;border-radius:2px;box-shadow:inset 0 0 0 5px #e8eefc,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#eternals .eli5 b{color:#122a66}
#eternals .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#eternals .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#eternals .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#eternals a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #122a66;transition:transform .15s}
#eternals a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #122a66}
#eternals a.s.vt{box-shadow:0 0 0 3px #122a66}
#eternals a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#122a66}
#eternals a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#eternals a.s small{display:block;color:#122a66;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#eternals .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='eternals'; box.setAttribute('aria-label','Eternals: thirteen constants and invariants that never change, plus Hopfield memory and the ledger');
    box.innerHTML='<h2>Eternals · things that never change</h2><p class="sub">constants and invariants · lapis and gold, veined marble</p><div class="eli5"><b>Like you\\'re five:</b> Some numbers and rules are the same everywhere, for everyone, forever: an alien on another planet would find exactly the same ones. You will meet pi found by averaging, an arrow that walks half a circle to land on minus one, a game whose average is always e, a calculator button that always ends on 0.739, a bell curve hiding pi, a secret average inside every number, a sequence that always grows by 1.3036, a number every number falls into, 1 over 137, the speed of light made of magnets, the exact red of glowing hydrogen, a length every fast traveller agrees on, and a pattern that can always run backwards. Page 14 shows memories that come back even when damaged.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#122a66'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  const anchor=document.getElementById('mutiny')||document.getElementById('halfsteps8')||document.getElementById('halfsteps7'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_ETERNALS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+64 · 2026-12-05 · ETERNALS, THINGS THAT NEVER CHANGE (appended; nothing above edited). Asked for as "13 + 1 on eternals". Style: lapis lazuli with gold, veined marble; a 1730-2000 ruler.
     Flags: "eternals" read literally (constants and invariants), not the comic-book characters; topics already in the world (derangements, Euclid numbers, golden ratio, Feigenbaum, Euler-Mascheroni, zeta(3) ...) were skipped.
     pi by the AGM (2, 7, 18, 40, 83, 170 digits vs Machin), e^(i pi) = -1 (4.71e-6 = pi^2/2n), e from draws (2.7183), Dottie 0.7390851332, Gaussian sqrt(pi), Khinchin 2.692, Conway 1.304, Kaprekar 6174 (8,991 numbers, <= 7 steps),
     1/alpha 137.035999, c = 1/sqrt(mu0 eps0) 299,792,458.0, Rydberg -> H-alpha 656.470 nm, spacetime interval (2.8e-13), reversible automaton (0 cells wrong after 600 + 600 steps);
     14 Hopfield memory (overlaps 1.00) vs random wiring (0.14), a blind colony rejected, and the CUMULATIVE LEDGER, now +768 re-proved, -726 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-eternals"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-eternals">\n'+css+'\n</style>\n<script id="eris-eternals-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "eternals_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Eternals: thirteen things that never change (lapis and gold, marble)\n- 13 canvases: pi by the AGM, Euler identity, e from random draws, the Dottie number, the Gaussian integral, Khinchin constant, Conway constant, Kaprekar 6174, the fine-structure constant, c from mu0 and eps0, the Rydberg constant, the spacetime interval, a reversible automaton. Page 14: Hopfield memory; cumulative ledger 768/726/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
