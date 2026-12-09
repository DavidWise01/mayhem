import json
S=json.load(open('einstein.json'))
css=r'''#dots{margin:28px 0 16px;padding:24px 26px 22px;color:#2d2a4a;font-family:"Gill Sans","Trebuchet MS",Arial,sans-serif;background:radial-gradient(circle,#e8505b 2px,transparent 2.4px) 0 0/13px 13px,radial-gradient(circle,#3fa7d6 2px,transparent 2.4px) 6px 6px/13px 13px,#f9dc8a;border:10px dotted #3fa7d6;box-shadow:0 10px 26px rgba(45,42,74,.3)}
#dots h2{margin:0 0 8px;font:600 40px/1 "Gill Sans",Arial,sans-serif;color:#2d2a4a;text-shadow:3px 3px 0 #f6c443}
#dots .eli5{background:#fff;border:5px dotted #e8505b;border-radius:18px;padding:14px 18px;margin:12px 0 18px;font-size:15px;line-height:1.55}#dots .eli5 b{color:#e8505b}
#dots .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#dots .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#dots a.s{display:block;text-decoration:none;color:#2d2a4a;background:#fff8ea;border:3px solid #2d2a4a;box-shadow:4px 4px 0 #5bb55b;transition:transform .15s}
#dots a.s:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 #e8505b}
#dots a.s.vt{box-shadow:4px 4px 0 #7a5cc7}
#dots a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2d2a4a;display:block;pointer-events:none;background:#fff8ea}
#dots a.s div{padding:4px 8px;font:700 11px/1.3 "Gill Sans",Arial,sans-serif}#dots a.s small{display:block;color:#7a5cc7;font-size:10px;letter-spacing:.2em}
#dots .t{font:700 9px Arial,sans-serif;background:#bfe3b4;color:#2d2a4a;padding:0 4px;border:1px dotted #2d2a4a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='dots'; box.setAttribute('aria-label','Einstein: thirteen pointillist canvases on Einstein\\'s physics, plus the condensate and the cumulative ledger');
  box.innerHTML='<h2>Einstein, in dots</h2><div class="eli5"><b>Like you\\'re five:</b> Albert Einstein changed how we think about light, time, space and gravity. Light comes in little packets; fast clocks tick slowly; mass is frozen energy; heavy things bend light and make ripples in space. These thirteen pages are painted the way the artist Seurat painted, entirely from little dots of colour, and each one checks its own maths. Page 14 is special: it shows tiny particles crowding into one place, and then it re-checks everything from every earlier batch in this world, hundreds of checks, and re-plants every known mistake to be sure each one still gets caught. Its score must come out zero problems.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='CANVAS '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('batik')||document.getElementById('vapor')||document.getElementById('neon'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#f6f1e7'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_EINSTEIN={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+26 · 2026-12-04 · EINSTEIN, IN DOTS (appended; nothing above edited). Style drawn at random: POINTILLISM.
     Asked: "next, einstein and on the 14th one have all the previous input every turn so n = n + -n".
     Flagged: n + (-n) = 0 literally (additive inverse); built as a running total plus the claim/fault balance.
     01 photoelectric (h/e exact), 02 Brownian motion, 03 muon time dilation (48.5% survive), 04 velocity addition,
     05 E = mc^2 (He-4 28.296 MeV), 06 interval and twins (12 vs 20 years), 07 Mercury 42.98"/century, 08 light bending
     1.751", 09 GPS +38.5 us/day, 10 Einstein solid, 11 A and B coefficients -> Planck, 12 Hulse-Taylor -2.403e-12,
     13 EPR/CHSH S = 2.828; 14 Bose-Einstein condensate as agents (~80% vs ~1%), a blind colony rejected, and the
     CUMULATIVE LEDGER: every earlier library re-run and every planted-fault list re-planted in a background worker:
     +292 claims re-proved, -216 faults caught, 0 unresolved, 39 s in Chrome. Two of my checks were NaN-blind and
     missed their faults until fixed. Real Chrome: every page LIT twice, 0 script errors.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-einstein"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-einstein">\n'+css+'\n</style>\n<script id="eris-einstein-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "einstein_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Einstein, in dots (pointillism)\n- 13 pages on Einstein plus one (01–14), each with a generated pointillist painting; page 14 carries the cumulative ledger of every earlier batch (292 claims, 216 planted faults, 0 unresolved) (MODEL), a foraging colony (emergence proved on load, LIT) and a self-checking subject.\n'+''.join(f"- [{o['name']}]({o['path']}): {o['blurb']}\n" for o in S)
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
