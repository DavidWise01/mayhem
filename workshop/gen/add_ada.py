import json
S=json.load(open('ada.json'))
css=r'''#loom10{margin:28px 0 16px;padding:30px 32px 24px;color:#1e1a14;font-family:"Baskerville","Libre Baskerville",Georgia,serif;background:#f5ecd7;border:3px double #5a4210;outline:5px solid #e0b13a;outline-offset:5px;box-shadow:0 0 0 14px #8c1c2b,0 12px 34px rgba(0,0,0,.35)}
#loom10 h2{margin:0 0 8px;font:700 italic 42px/1 "Baskerville",Georgia,serif;color:#0f6b6b;text-shadow:2px 3px 0 rgba(224,177,58,.7)}#loom10 h2 span{color:#8c1c2b}
#loom10 .eli5{background:#fffaf0;border:2px solid #e0b13a;outline:2px solid #0f6b6b;outline-offset:4px;padding:14px 18px;margin:14px 0 18px;font-size:15.5px;line-height:1.55}#loom10 .eli5 b{color:#8c1c2b}
#loom10 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#loom10 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#loom10 a.s{display:block;text-decoration:none;color:#1e1a14;background:#fffaf0;border:2px solid #e0b13a;box-shadow:0 0 0 2px #0f6b6b;transition:transform .15s}
#loom10 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 2px #8c1c2b}
#loom10 a.s.vt{box-shadow:0 0 0 2px #8c1c2b}
#loom10 a.s iframe{width:100%;height:100px;border:0;border-bottom:2px solid #e0b13a;display:block;pointer-events:none;background:#0b4f52}
#loom10 a.s div{padding:4px 8px;font:700 11px/1.3 Georgia,serif}#loom10 a.s small{display:block;color:#8c1c2b;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#loom10 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1e1a14;padding:0 4px;border:1px solid #3a3222}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='loom10'; box.setAttribute('aria-label','Base 10: thirteen woven cards on decimal numbers around Ada Lovelace and the Analytical Engine, plus the sandpile and the ledger');
    box.innerHTML='<h2>Base 10 · <span>Ada Lovelace</span></h2><div class="eli5"><b>Like you\\'re five:</b> nearly 200 years ago, Ada Lovelace, the daughter of the poet Lord Byron, wrote long notes about a machine her friend Charles Babbage had designed: the Analytical Engine, a computer made of brass gears that counted in tens, just like us. In the last note she wrote out every step for the machine to work out some tricky numbers, and many people call that the first computer program. These thirteen pages show how counting in tens works and what Ada and Babbage did with it (adding without multiplying, carrying, loops of punched cards), each on a cloth woven from made-up punched cards. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='CARD '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('chrome60')||document.getElementById('press')||document.getElementById('dots'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0b4f52'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_ADA={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+29 · 2026-12-04 · BASE 10 + ADA LOVELACE (appended; nothing above edited). Style drawn at random: JACQUARD BROCADE.
     01 ten digits and a zero (50,000 round trips), 02 the Difference Engine (x^2+x+41 by additions only), 03 Note G (her equation, exact, B1..B15),
     04 anticipating carriage (50-digit sums, ripple vs lookahead), 05 one seventh (full-period primes < 100), 06 casting out nines (98% / 0 swaps),
     07 Briggs's logs (log 2 = 0.30103), 08 cycles of cards (3-card loop), 09 first digits (Benford on 2^n), 10 divisibility rules (3, 7, 9, 11),
     11 a tenth (0.1 + 0.2 in binary), 12 the store (50 digits hold 41!, not 42!), 13 the check digit (Luhn, misses only 09/90);
     14 carries that cascade (BTW sandpile, density 2.08, avalanches to 4,615; leaky control max 78), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +334 re-proved, -261 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT twice.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-ada"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-ada">\n'+css+'\n</style>\n<script id="eris-ada-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "ada_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Base 10 and Ada Lovelace (Jacquard brocade)\n- 13 pages on decimal numbers around Ada Lovelace, Babbage and the Analytical Engine plus one (01-14), each with a brocade woven on load from a randomly punched card deck; page 14 is the Bak-Tang-Wiesenfeld sandpile and carries the cumulative ledger (334 claims, 261 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
