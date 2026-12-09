import json
S=json.load(open('babbage.json'))
css=r'''#babbageplate{margin:28px 0 16px;padding:32px 34px 26px;color:#1c241f;font-family:"IM Fell English",Georgia,serif;background-color:#f4f0e1;background-image:repeating-radial-gradient(circle at 15% 50%,rgba(31,107,79,.10) 0 1px,transparent 1px 6px),repeating-radial-gradient(circle at 85% 50%,rgba(29,47,92,.10) 0 1px,transparent 1px 8px);border:2px solid #1f6b4f;outline:5px double #1f6b4f;outline-offset:5px;box-shadow:0 0 0 14px #e9e1c8,0 0 0 16px #1f6b4f,0 12px 40px rgba(0,0,0,.35)}
#babbageplate h2{margin:0 0 10px;text-align:center;font:400 50px/1.04 "IM Fell English","Libre Caslon Text",Georgia,serif;color:#1d2f5c;text-shadow:1px 1px 0 #c9a227}
#babbageplate .eli5{background:#fffaf0;color:#1c241f;background:#fffdf5;border:2px solid #1f6b4f;border-radius:2px;box-shadow:inset 0 0 0 5px #f4f0e1,inset 0 0 0 7px #c9a227;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#babbageplate .eli5 b{color:#b2232f}
#babbageplate .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#babbageplate .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#babbageplate a.s{display:block;text-decoration:none;color:#1c241f;background:#fffaf0;border:3px solid #1c241f;border-radius:6px;box-shadow:0 0 0 3px #b2232f;transition:transform .15s}
#babbageplate a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #b2232f}
#babbageplate a.s.vt{box-shadow:0 0 0 3px #b2232f}
#babbageplate a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #1c241f;display:block;pointer-events:none;background:#b2232f}
#babbageplate a.s div{padding:4px 8px;font:700 12px/1.3 "IM Fell English",Georgia,serif}#babbageplate a.s small{display:block;color:#b2232f;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#babbageplate .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1c241f;padding:0 4px;border:1px solid #1c241f}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='babbageplate'; box.setAttribute('aria-label','Babbage: thirteen banknote plates, from table errors and ciphers to railways, lighthouses, games, cards, insurance, the mill, labour, checks and witnesses, plus a program nobody wrote and the ledger');
    box.innerHTML='<h2>Babbage</h2><div class="eli5"><b>Like you\\'re five:</b> Charles Babbage, in the 1800s, designed machines that could do sums by themselves, the great-great-grandparents of computers. But he did lots more! These thirteen pages check his ideas: finding a mistake in a book of numbers, cracking a secret code, a machine that counts and then suddenly jumps, how fast a train can take a bend, blinking lighthouse codes, a machine that plays noughts and crosses, cards that let a machine choose, how long people live, why his engine held such long numbers, multiplying by adding, splitting up jobs, catching swapped digits, and why two honest witnesses beat one. Each sits on a banknote drawn fresh on every visit. On the fourteenth, a card program writes itself that nobody planned, then every page this world has ever built is re-checked.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('dotzeta')||document.getElementById('nestedflow')||document.getElementById('patriciarings'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#b2232f'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_BABBAGE={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+44 · 2026-12-05 · BABBAGE (appended; nothing above edited). Asked for as "merge it and next do babbage"; style drawn at random: VICTORIAN BANKNOTE ENGRAVING. Block id checked unique.
     01 the error in the differences (1, -4, 6, -4, 1), 02 breaking Vigenere (ENGINE, DIFFERENCE, LOVELACE recovered), 03 the engine that changes its law (1..8 then 40,329), 04 the broad gauge (48.44 vs 59.15 m/s, ratio 1.221),
     05 the lighthouse codes (necklaces by Burnside, n = 1..12), 06 the tic-tac-toe machine (5,478 positions, a draw), 07 the engine that decides (9 cards, gcd 300/300), 08 the assurance tables (e0 69.26, median 71.53, premium 11.99),
     09 why thirty-one digits (C(1000,7), 18 digits), 10 the mill's table of multiples (29 additions max), 11 the division of labour (136 vs 62), 12 casting out elevens (nines 0, elevens 17,997 of 17,997), 13 the witnesses (2 needed);
     14 a program nobody wrote (selection 10/10, blind 1/10), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +544 re-proved, -486 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''








s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-babbage"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-babbage">\n'+css+'\n</style>\n<script id="eris-babbage-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "babbage_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Babbage (Victorian banknote engraving)\n- 13 canvases on Charles Babbage (table errors in the differences, breaking the Vigenere cipher, the engine that changes its law, the broad gauge, lighthouse codes, the tic-tac-toe machine, the conditional jump, assurance tables, why 31 digits, the mill multiplier, the division of labour, casting out elevens, the witnesses) plus one (01-14), each on an original banknote face drawn on load; page 14 evolves a card deck nobody wrote against blind search and carries the cumulative ledger (544 claims, 486 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
