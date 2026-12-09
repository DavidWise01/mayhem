import json
S=json.load(open('shannon.json'))
css=r'''#pcb{margin:28px 0 16px;padding:30px 32px 24px;color:#141414;font-family:"JetBrains Mono","SFMono-Regular",Menlo,monospace;background:#f4f4ec;border:3px solid #f2c14e;border-radius:10px;box-shadow:0 0 0 9px #0b7a3b,0 0 0 12px #f2c14e,0 12px 34px rgba(0,0,0,.35)}
#pcb h2{margin:0 0 8px;font:800 40px/1 "JetBrains Mono",Menlo,monospace;letter-spacing:-.03em;color:#0b5e2e}#pcb h2 span{color:#b3202a}
#pcb .eli5{background:#fffbe9;border:3px solid #f2c14e;border-left:12px solid #ff3b30;border-radius:8px;padding:14px 18px;margin:14px 0 18px;font:15.5px/1.55 "Helvetica Neue",Arial,sans-serif}#pcb .eli5 b{color:#b3202a}
#pcb .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#pcb .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#pcb a.s{display:block;text-decoration:none;color:#141414;background:#fff;border:2px solid #f2c14e;border-radius:6px;box-shadow:0 0 0 2px #0b7a3b;transition:transform .15s}
#pcb a.s:hover{transform:translateY(-2px);box-shadow:0 0 12px rgba(255,59,48,.7)}
#pcb a.s.vt{box-shadow:0 0 0 2px #ff3b30}
#pcb a.s iframe{width:100%;height:100px;border:0;border-bottom:2px solid #f2c14e;display:block;pointer-events:none;background:#0b7a3b}
#pcb a.s div{padding:4px 8px;font:700 11px/1.3 "JetBrains Mono",Menlo,monospace}#pcb a.s small{display:block;color:#b3202a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#pcb .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#141414;padding:0 4px;border:1px solid #141414}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='pcb'; box.setAttribute('aria-label','Base 2: thirteen circuit boards on Claude Shannon and information theory, plus fireflies in step and the ledger');
    box.innerHTML='<h2>Base 2 · <span>Claude Shannon</span></h2><div class="eli5"><b>Like you\\'re five:</b> Claude Shannon worked out that every message, a word, a song, a picture, can be written as a string of yes-or-no answers called bits, and then he worked out exactly how much any wire or radio can carry and how to fix the mistakes noise makes. He also built a robot mouse that learned a maze, and he juggled! These thirteen pages show his ideas working (codes that squash, codes that fix, a code nobody can break), each on a circuit board laid out fresh by a little router. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='BOARD '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('swiss')||document.getElementById('loom10')||document.getElementById('chrome60'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0b7a3b'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_SHANNON={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+31 · 2026-12-04 · BASE 2 + CLAUDE SHANNON (appended; nothing above edited). Subject chosen by Claude; style drawn at random: CIRCUIT BOARD.
     01 one bit (50,000 round trips, 20 questions), 02 relays are algebra (4-bit adder, all 256 sums), 03 entropy (coin 1, die 2.585, English 4.18),
     04 Huffman (prefix-free, 4.206 vs 4.18), 05 typical runs (1,998/2,000 within 0.1 bit), 06 say it three times (2.8%, 0.86%), 07 Hamming (7,4) (112/112 fixed, d = 3),
     08 capacity (BSC 0.5 at 11%; 29,902 bit/s phone line), 09 sampling (rebuilt to 0.0002; 7 Hz aliases to 3), 10 the one-time pad (reuse leaks),
     11 Theseus (second run = shortest path, 50 mazes), 12 juggling ((F+D)H = (V+D)N), 13 every game (255,168 tic-tac-toe games, a draw);
     14 fireflies in step (Kuramoto r = 0.97; uncoupled 0.03), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +362 re-proved, -291 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT twice.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-shannon"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-shannon">\n'+css+'\n</style>\n<script id="eris-shannon-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "shannon_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Base 2 and Claude Shannon (circuit board)\n- 13 pages on information theory and Shannon (bits, relays, entropy, Huffman, typical sets, repetition, Hamming, capacity, sampling, one-time pad, Theseus, juggling, game trees) plus one (01-14), each with a circuit board routed on load; page 14 is Kuramoto synchronisation and carries the cumulative ledger (362 claims, 291 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
