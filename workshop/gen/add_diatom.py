import json
S=json.load(open('diatoms.json'))
css=r'''#slideplate{margin:28px 0 16px;padding:32px 34px 26px;color:#3b2a1e;font-family:"Cormorant Garamond","Libre Caslon Text",Georgia,serif;background:linear-gradient(180deg,#f8f2e0,#efe4c6);border:2px solid #3b2a1e;outline:8px double #3b2a1e;outline-offset:6px;box-shadow:0 0 0 18px #1a9a9a,0 0 0 24px #e8a838,0 12px 40px rgba(0,0,0,.35)}
#slideplate h2{margin:0 0 10px;text-align:center;font:600 46px/1 "Cormorant Garamond",Georgia,serif;font-variant:small-caps;letter-spacing:.04em;color:#167a7a;text-shadow:2px 2px 0 #e8a838}
#slideplate .eli5{background:#fffaf0;border:2px solid #3b2a1e;box-shadow:inset 0 0 0 5px #f6efdc,inset 0 0 0 7px #d99a2b;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#slideplate .eli5 b{color:#c8506a}
#slideplate .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#slideplate .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#slideplate a.s{display:block;text-decoration:none;color:#3b2a1e;background:#fffaf0;border:3px solid #3b2a1e;border-radius:6px;box-shadow:0 0 0 3px #d99a2b;transition:transform .15s}
#slideplate a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #c8506a}
#slideplate a.s.vt{box-shadow:0 0 0 3px #c8506a}
#slideplate a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #3b2a1e;display:block;pointer-events:none;background:#c8506a}
#slideplate a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#slideplate a.s small{display:block;color:#c8506a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#slideplate .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#3b2a1e;padding:0 4px;border:1px solid #3b2a1e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='slideplate'; box.setAttribute('aria-label','Diatoms: thirteen natural-history plates on glass-shelled algae, plus a self-drawing pore lattice and the ledger');
    box.innerHTML='<h2>Diatoms, living in glass</h2><div class="eli5"><b>Like you\\'re five:</b> diatoms are tiny living things in water that build houses out of glass, with two halves like a pill box. There are so many that they make about one breath in every five you take. These thirteen pages check how their glass boxes shrink, how they bloom, sink, glide, feed, catch light and get eaten. Each page sits on a microscope slide of invented diatoms arranged fresh on every visit. The fourteenth shows a pattern of pores drawing itself, then re-checks every page this world has ever built. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='PLATE '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('embroidery')||document.getElementById('radiumdeco')||document.getElementById('starplates'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#c8506a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_DIATOMS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+37 · 2026-12-05 · DIATOMS, LIVING IN GLASS (appended; nothing above edited). Subject asked for by the user; style drawn at random: KUNSTFORMEN CHROMOLITHOGRAPH. Block id checked unique.
     01 the shrinking glass box (MacDonald-Pfitzer, exactly binomial after 12 divisions), 02 the sexual clock (281 generations), 03 a bloom (Monod, stops at 2.00e7),
     04 every fifth breath (0.4 x 48.5 / 104.9 = 18%), 05 sinking (Stokes, exponent 2.000), 06 colour from pores (blue 64.2 deg; red no first order), 07 gliding (D 62.5, sim 59.8),
     08 small cells feed better (RK4 radial solve, exponent -2.00), 09 light with depth (1% at 46 m), 10 the critical depth (Sverdrup, 100 m), 11 uptake kinetics (7% vs 43%),
     12 grazers (Lotka-Volterra invariant to 4e-12), 13 life without coasting (Re 2e-4, 0.24 nm);
     14 a pore lattice nobody draws (Swift-Hohenberg: 53 spots, 17% area; stripes control 33%), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +446 re-proved, -381 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''

s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-diatoms"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-diatoms">\n'+css+'\n</style>\n<script id="eris-diatoms-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "diatoms_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Diatoms, living in glass (Kunstformen chromolithograph)\n- 13 pages on diatoms (shrinking frustules, the sexual size clock, blooms, their share of photosynthesis, Stokes sinking, pore gratings, gliding, diffusion-limited uptake, light with depth, Sverdrup critical depth, uptake kinetics, grazers, low Reynolds number) plus one (01-14), each on an arranged slide drawn on load; page 14 is a self-organising pore lattice and carries the cumulative ledger (446 claims, 381 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
