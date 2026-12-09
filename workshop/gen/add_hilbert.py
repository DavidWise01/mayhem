import json
S=json.load(open('hilbert.json'))
css=r'''#riso{margin:16px 0;padding:24px 26px 22px;color:#2a2a35;font-family:"Space Grotesk","Helvetica Neue",Arial,sans-serif;background:radial-gradient(circle,rgba(0,120,191,.35) 30%,transparent 32%) 0 0/14px 14px,radial-gradient(circle,rgba(255,72,176,.4) 30%,transparent 32%) 7px 7px/14px 14px,linear-gradient(135deg,#ffe800,#ff9fd3);box-shadow:6px 6px 0 #ff48b0,3px 3px 0 #0078bf}
#riso h2{margin:0 0 6px;font:800 34px/1 "Space Grotesk","Helvetica Neue",Arial,sans-serif;color:#ff48b0;text-shadow:3px 2px 0 rgba(0,120,191,.8)}
#riso .eli5{background:#f6f1e7;padding:12px 16px;margin:10px 0 14px;box-shadow:4px 4px 0 #0078bf;font-size:15px;line-height:1.5}
#riso .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#riso .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#riso a.s{display:block;text-decoration:none;color:#2a2a35;background:#f6f1e7;box-shadow:4px 4px 0 #0078bf;transition:transform .2s,box-shadow .2s}
#riso a.s:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 #ff48b0}
#riso a.s.vt{box-shadow:4px 4px 0 #ff48b0,7px 7px 0 #0078bf}
#riso a.s iframe{width:100%;height:100px;border:0;display:block;pointer-events:none;background:#f6f1e7}
#riso a.s div{padding:4px 8px;font:800 11px/1.3 "Space Grotesk",Arial,sans-serif}#riso a.s small{display:block;color:#0078bf;font-size:10px;letter-spacing:.2em}
#riso .t{font:800 9px Arial,sans-serif;background:#7fe0a8;color:#022;padding:0 4px}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='riso'; box.setAttribute('aria-label','The Hilbert Press: thirteen risograph pages on David Hilbert, plus one');
  box.innerHTML='<h2>The Hilbert Press</h2><div class="eli5"><b>Like you\\'re five:</b> David Hilbert was a mathematician who asked the biggest questions of his time: can every maths question be answered? Can every equation be solved by a recipe? These thirteen pages are printed like bright two-colour posters, a fresh print every time you look, and each one checks a piece of Hilbert\\'s work itself: his wiggly curve, his tricky table of fractions, his problems from 1900. On every print a colony of tiny creatures finds where the inks overlap and builds roads there, with no boss. The fourteenth page re-checks all thirteen, then shows ants choosing the shorter of two bridges just by smell.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live print'; a.querySelector('small').textContent='PRINT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('blueprint')||document.getElementById('folio')||document.getElementById('glass'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#f6f1e7'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_HILBERT={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+20 · 2026-12-04 · THE HILBERT PRESS (appended; nothing above edited). Style drawn at random: RISOGRAPH.
     Asked: "now do the next ones about hilbert, 13 pages + 1". 01 curve locality (21.2 vs 127), 02 Hilbert matrix
     (exact BigInt inverse, float solve fails), 03 Legendre basis by Gram-Schmidt, 04 Hilbert transform (cos->sin, H^2=-I),
     05 tenth problem (x^2-xy-y^2=+-1 is Fibonacci only), 06 third problem (Dehn: arccos(1/3)/pi no fraction q<=100000),
     07 Hilbert-Polya (202 zeta zeros to height 400, matched to mpmath; repulsion), 08 eighteenth (FCC pi/sqrt18),
     09 seventh (2^sqrt2: no small polynomial near zero; 1+sqrt2 control found), 10 first (Cantor diagonal),
     11 Entscheidungsproblem (all 20,736 two-state machines; BB(2) = 6 steps, 4 ones), 12 Hilbert's inequality
     (norms 1.5566, 1.8800, 2.1213 < pi), 13 Hilbert cube (diameter pi/sqrt6); 14: the double-bridge ant swarm,
     a blind colony rejected. 15 planted faults, 15 caught (Node). My first zeta was off (14.1372); replaced by
     Euler-Maclaurin, exact to ~1e-14. Real Chrome: every page LIT twice, 0 errors; colonies (AMBER) 18-60%.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-hilbert"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-hilbert">\n'+css+'\n</style>\n<script id="eris-hilbert-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "hilbert_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · the Hilbert Press (risograph)\n- 13 pages on David Hilbert plus one (01–14), each with a generated risograph print (MODEL), a foraging colony (emergence proved on load, LIT) and a self-checking subject.\n'+''.join(f"- [{o['name']}]({o['path']}): {o['blurb']}\n" for o in S)
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
