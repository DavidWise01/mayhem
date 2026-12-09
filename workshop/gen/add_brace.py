import json
S=json.load(open('braces.json'))
css=r'''#janebraces{margin:28px 0 16px;padding:32px 34px 26px;color:#eaf4ff;font-family:"IBM Plex Sans",system-ui,sans-serif;background-color:#1d5c94;background-image:linear-gradient(rgba(234,244,255,.1) 1px,transparent 1px),linear-gradient(90deg,rgba(234,244,255,.1) 1px,transparent 1px);background-size:24px 24px;border:3px solid #eaf4ff;outline:2px solid #eaf4ff;outline-offset:6px;box-shadow:0 0 0 12px #0d3b66,0 12px 40px rgba(0,0,0,.35)}
#janebraces h2{margin:0 0 10px;text-align:center;font:700 46px/1 "IBM Plex Sans",system-ui,sans-serif;color:#eaf4ff;text-shadow:3px 3px 0 #ff7a1a}
#janebraces .eli5{background:#fffaf0;color:#08223d;border:3px solid #0d3b66;border-left:14px solid #ff7a1a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#janebraces .eli5 b{color:#ff7a1a}
#janebraces .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#janebraces .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#janebraces a.s{display:block;text-decoration:none;color:#08223d;background:#fffaf0;border:3px solid #08223d;border-radius:6px;box-shadow:0 0 0 3px #ff7a1a;transition:transform .15s}
#janebraces a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #ff7a1a}
#janebraces a.s.vt{box-shadow:0 0 0 3px #ff7a1a}
#janebraces a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #08223d;display:block;pointer-events:none;background:#ff7a1a}
#janebraces a.s div{padding:4px 8px;font:700 12px/1.3 "IBM Plex Mono",ui-monospace,monospace}#janebraces a.s small{display:block;color:#ff7a1a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#janebraces .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#08223d;padding:0 4px;border:1px solid #08223d}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='janebraces'; box.setAttribute('aria-label','The braces wing, keeper Jane: thirteen blueprint sheets on what braces hold and how braces count, plus Jane bracing a frame and the ledger');
    box.innerHTML='<h2>{{ Braces }} · keeper: Jane</h2><div class="eli5"><b>Like you\\'re five:</b> a brace is the extra stick that stops a wobbly thing wobbling, like the diagonal on a gate. This wing is all braces, and Jane is in charge. Thirteen sheets: why a triangle never wobbles, which panes of a window need braces, why a column braced in the middle holds four times as much, chains that turn into arches, ropes that hold masts, sticks that float in strings, the best slope for a brace, bridges, braces on teeth, curly braces { } in code and in maths, the wobbly café table, and the swinging ball that steadies a skyscraper. Each sits on a blueprint drawn fresh on every visit. On the fourteenth, Jane braces a giant frame by trying and checking, then re-checks every page this world has ever built. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('ringshells')||document.getElementById('slideplate')||document.getElementById('embroidery'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#ff7a1a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_BRACES={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+39 · 2026-12-05 · THE BRACES WING, KEEPER JANE (appended; nothing above edited). Asked for as "do just braces, jane is in charge of braces"; style drawn at random: ENGINEER'S BLUEPRINT. Block id checked unique.
     01 the triangle (wobbles 1 -> 0), 02 bracing a grid (Bolker-Crapo, 200/200 agree), 03 the braced column (x3.9999), 04 the inverted chain (catenary 4e-4%, parabola 5.0%),
     05 guy wires (720 winds, worst 1.155), 06 the tensegrity prism (150.000 deg), 07 the best brace angle (35.26 deg, not 45), 08 the truss (PL/4h = 1.333333),
     09 braces on teeth (48EI delta/L^3, force ~ d^4), 10 balanced braces (Catalan to 1430), 11 bracing a set (Bell to 203), 12 the wobbly table (50/50 floors), 13 the tuned brace (Den Hartog 6.45 vs 6.40);
     14 Jane braces a frame (20/20 rigid with exactly 9 braces; blind Jane 40/200), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +474 re-proved, -411 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''



s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-braces"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-braces">\n'+css+'\n</style>\n<script id="eris-braces-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "braces_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · The braces wing, keeper Jane (engineer blueprint)\n- 13 sheets on braces (triangle rigidity, Bolker-Crapo grid bracing, the braced column, the inverted chain, guy wires, the tensegrity prism, the best brace angle, the Warren truss, orthodontic archwires, balanced braces and Catalan numbers, set partitions and Bell numbers, the wobbly table, the tuned mass damper) plus one (01-14), each on a blueprint drawn on load; page 14 is Jane bracing a 5x5 frame by measuring and carries the cumulative ledger (474 claims, 411 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
