import json
S=json.load(open('mendel.json'))
css=r'''#embroidery{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a1a;font-family:"Alegreya","Gentium Book Plus",Georgia,serif;background:#fbf3df;border:4px solid #2a1a1a;border-radius:8px;box-shadow:0 0 0 7px #1f4fbf,0 0 0 11px #f4b400,0 0 0 15px #2e9e44,0 12px 40px rgba(0,0,0,.35)}
#embroidery h2{margin:0 0 10px;text-align:center;font:800 44px/1 "Alegreya",Georgia,serif;color:#1f4fbf;text-shadow:3px 3px 0 #f4b400}
#embroidery .eli5{background:#fffaf0;border:4px dashed #d42a2a;outline:3px solid #1f4fbf;outline-offset:3px;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#embroidery .eli5 b{color:#d42a2a}
#embroidery .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#embroidery .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#embroidery a.s{display:block;text-decoration:none;color:#2a1a1a;background:#fffaf0;border:3px solid #2a1a1a;border-radius:6px;box-shadow:0 0 0 3px #f4b400;transition:transform .15s}
#embroidery a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #d42a2a}
#embroidery a.s.vt{box-shadow:0 0 0 3px #d42a2a}
#embroidery a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a1a;display:block;pointer-events:none;background:#d42a2a}
#embroidery a.s div{padding:4px 8px;font:700 12px/1.3 "Alegreya",Georgia,serif}#embroidery a.s small{display:block;color:#d42a2a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#embroidery .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a1a;padding:0 4px;border:1px solid #2a1a1a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='embroidery'; box.setAttribute('aria-label','Gregor Mendel: thirteen embroidered pages on peas, ratios and an audit of his numbers, plus Hardy-Weinberg and the ledger');
    box.innerHTML='<h2>Gregor Mendel, and an audit</h2><div class="eli5"><b>Like you\\'re five:</b> Gregor Mendel was a monk who grew thousands of pea plants and discovered how living things pass traits to their children: each parent gives one of two hidden instructions, at random. That is why one in four grandchildren of two round-pea plants can be wrinkly. These thirteen pages check his ideas, and also check his numbers, which a famous statistician found were a little too perfect. Each page sits on a folk embroidery stitched fresh on every visit. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='STITCH '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('radiumdeco')||document.getElementById('starplates')||document.getElementById('tessera'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#d42a2a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_MENDEL={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+36 · 2026-12-05 · GREGOR MENDEL, AND AN AUDIT OF HIS NUMBERS (appended; nothing above edited). Subject chosen by Claude; style drawn at random: MORAVIAN FOLK EMBROIDERY. Block id checked unique.
     01 three to one (seven traits, 2.984:1), 02 how surprising? (chi-square per trait, P 0.44..0.90), 03 9:3:3:1 (315/108/101/32, P 0.93), 04 the Punnett square (1:2:1),
     05 the test cross (Aa escapes 10 offspring 0.1%), 06 three traits (27:9:9:9:3:3:3:1), 07 the 2:1 trap (honest 1.696:1; Mendel 399:201, 1.8 SE off),
     08 too good to be true (chi2 41.6 / 84 df: tail 0.999971 by gamma and SciPy; Fisher printed 0.99993), 09 how much scatter (mean |z| 0.51 vs 0.80; 10% of replays),
     10 drift (fixation = starting share), 11 linkage (Haldane, within 0.003), 12 the bell from many genes (20 loci), 13 how many peas (319 seeds for 95/95);
     14 Hardy-Weinberg in one generation (50.5% Aa after one random generation; assortative control 0%), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +432 re-proved, -366 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT twice.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-mendel"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-mendel">\n'+css+'\n</style>\n<script id="eris-mendel-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "mendel_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Gregor Mendel, and an audit (Moravian folk embroidery)\n- 13 pages on Mendel and the audit of his numbers (seven 3:1 traits, chi-square, 9:3:3:1, Punnett square, test cross, trihybrid, Fisher on the 2:1 trap and the too-good fit, scatter, drift, linkage, the bell from many genes, power) plus one (01-14), each on an embroidery stitched on load; page 14 is Hardy-Weinberg in one generation and carries the cumulative ledger (432 claims, 366 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
