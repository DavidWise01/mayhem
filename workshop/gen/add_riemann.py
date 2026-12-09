import json
S=json.load(open('riemann.json'))
css=r'''#dotzeta{margin:28px 0 16px;padding:32px 34px 26px;color:#1f1640;font-family:"Bodoni Moda",Georgia,serif;background-color:#fffaf0;background-image:radial-gradient(circle,rgba(255,216,77,.5) 2px,transparent 3px),radial-gradient(circle,rgba(255,111,168,.4) 2px,transparent 3px);background-size:19px 19px,27px 27px;background-position:0 0,9px 13px;border:3px solid #3b2a8a;box-shadow:0 0 0 12px #fff8ea,0 0 0 16px #3b2a8a,0 12px 40px rgba(0,0,0,.35)}
#dotzeta h2{margin:0 0 10px;text-align:center;font:700 46px/1.04 "Bodoni Moda","Didot",Georgia,serif;color:#3b2a8a;text-shadow:2px 2px 0 #ffd84d}
#dotzeta .eli5{background:#fffaf0;color:#1f1640;background:#fff;border:3px dotted #ff8a3d;border-radius:18px;box-shadow:inset 0 0 0 6px #fff3d6;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#dotzeta .eli5 b{color:#ff6fa8}
#dotzeta .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#dotzeta .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#dotzeta a.s{display:block;text-decoration:none;color:#1f1640;background:#fffaf0;border:3px solid #1f1640;border-radius:6px;box-shadow:0 0 0 3px #ff6fa8;transition:transform .15s}
#dotzeta a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #ff6fa8}
#dotzeta a.s.vt{box-shadow:0 0 0 3px #ff6fa8}
#dotzeta a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #1f1640;display:block;pointer-events:none;background:#ff6fa8}
#dotzeta a.s div{padding:4px 8px;font:700 12px/1.3 "Bodoni Moda",Georgia,serif}#dotzeta a.s small{display:block;color:#ff6fa8;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#dotzeta .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#1f1640;padding:0 4px;border:1px solid #1f1640}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='dotzeta'; box.setAttribute('aria-label','Riemann: thirteen dot paintings, from sums and series to ζ, its zeros, the primes, curvature, surfaces and shocks, plus the zeros that repel and the ledger');
    box.innerHTML='<h2>Riemann</h2><div class="eli5"><b>Like you\\'re five:</b> Bernhard Riemann was a mathematician in the 1850s whose ideas are everywhere. These thirteen pages check them: measuring areas with thin strips, a list of numbers you can shuffle to add up to anything, squares that add up to a circle number, the primes hidden in a product, the famous zeros of the zeta function, counting primes, the special rules for smooth complex functions, a ball that turns infinity into a point, curvature you can feel from inside, a two-floor spiral surface, shock waves, wiggles that cancel out, and the primes rebuilt from waves. Each sits on a dot painting of the zeta function, computed fresh on every visit. On the fourteenth, the zeros keep their distance like nobody planned, then every page this world has ever built is re-checked. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('nestedflow')||document.getElementById('patriciarings')||document.getElementById('tophboxes'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#ff6fa8'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_RIEMANN={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+43 · 2026-12-05 · RIEMANN (appended; nothing above edited). Asked for as "now do reiman please"; style drawn at random: POINTILLISM. Block id checked unique.
     01 sums under a curve (left x2, middle x4), 02 the rearrangement theorem (pi, -1, 1/2 from one series), 03 zeta(2) and zeta(4) (1e-12), 04 the Euler product (78,498 primes), 05 the zeros on the critical line (10 below 50; 14.134725),
     06 counting primes (R(x) off by 29, li by 130, x/ln x by 6,116), 07 Cauchy-Riemann (3e-10 vs 2), 08 the Riemann sphere (circles to circles, 5e-14), 09 curvature from inside (turn = K x area),
     10 the surface of root z (2 trips, cube root 3), 11 the Riemann problem (shock speed 0.5000), 12 the Riemann-Lebesgue lemma (1/n), 13 the explicit formula (108 zeros: 0.062 vs 0.710);
     14 the zeros repel (gaps under 1/4: 0.0% vs random 24.3%), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +530 re-proved, -471 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''







s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-riemann"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-riemann">\n'+css+'\n</style>\n<script id="eris-riemann-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "riemann_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Riemann (pointillism)\n- 13 canvases on Riemann (Riemann sums, the rearrangement theorem, zeta(2) and zeta(4), the Euler product, zeros on the critical line, prime counting with R(x), Cauchy-Riemann, the Riemann sphere, curvature by parallel transport, the surface of root z, the Riemann problem, the Riemann-Lebesgue lemma, the explicit formula) plus one (01-14), each on a dot painting of zeta computed on load; page 14 is zero-spacing repulsion against random points and carries the cumulative ledger (530 claims, 471 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
