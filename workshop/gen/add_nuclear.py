import json
S=json.load(open('nuclear.json'))
css=r'''#nucleus{margin:28px 0 16px;padding:32px 34px 26px;color:#04262a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e2f8f5;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #1a9a8c;border-radius:4px;box-shadow:0 0 0 6px #04161a,0 0 0 9px #1a9a8c,0 0 0 18px #e2f8f5,0 0 0 21px #04161a,0 12px 40px rgba(0,0,0,.45)}
#nucleus h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#04262a;text-shadow:2px 2px 0 rgba(26,154,140,.35)}
#nucleus .eli5{background:#f8fffe;color:#04262a;background:#f8fffe;border:3px solid #04161a;border-radius:2px;box-shadow:inset 0 0 0 5px #e2f8f5,inset 0 0 0 7px #1a9a8c;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#nucleus .eli5 b{color:#04161a}
#nucleus .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#1a9a8c}
#nucleus .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#nucleus .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#nucleus a.s{display:block;text-decoration:none;color:#04262a;background:#f8fffe;border:3px solid #04262a;border-radius:6px;box-shadow:0 0 0 3px #04161a;transition:transform .15s}
#nucleus a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #04161a}
#nucleus a.s.vt{box-shadow:0 0 0 3px #04161a}
#nucleus a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #04262a;display:block;pointer-events:none;background:#04161a}
#nucleus a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#nucleus a.s small{display:block;color:#04161a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#nucleus .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#04262a;padding:0 4px;border:1px solid #04262a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='nucleus'; box.setAttribute('aria-label','Cellular Warfare XIX: the nucleus, six in, the curve of binding energy at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XIX · The Nucleus</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · teal and orange nucleons on the curve of binding energy</p><div class="eli5"><b>Like you\\'re five:</b> The nucleus is the tiny ball in the middle of every atom, made of protons and neutrons glued tight. Six pages lead in: every nucleus is packed equally tight, a five-ingredient recipe for how strongly it\\'s glued, why iron is glued tightest of all, the electric wall the Sun has to tunnel through, the valley where stable nuclei live, and the magic numbers where the simple recipe breaks. The middle page is a hill with iron on top: small nuclei climb it by joining (that\\'s the Sun), big ones by splitting (that\\'s a reactor). Six pages lead out: a kilogram of uranium against a mountain of coal, the fusion reactors chase, the Sun losing four million tonnes a second, carbon dating, a natural reactor two billion years old, and the biggest a nucleus can get. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#04161a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('strongforce')||document.getElementById('weakhiggs')||document.getElementById('qedlines'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_NUCLEAR={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+85 · 2026-12-08 · CELLULAR WARFARE XIX, THE NUCLEUS (appended; nothing above edited). "next" (chosen: nuclear physics, building on shelf XVIII). Form 6 | 1 | 6 + critic.
     in: density 0.1382 /fm3 for every A, SEMF Fe-56 8.846 (8.790 measured), formula peak A=58 Z=26, Coulomb wall 0.720 MeV vs kT 1.35 keV (532x), valley Z=81.87 at A=208, oscillator shells 2,8,20,40 vs magic 2,8,20,28;
     centre: U-236 -> 2 Pd-118, Q = 187.7 MeV from the curve of binding energy;
     out: 1 kg U-235 = 8.21e13 J = 19.6 kt, D-T 17.589 MeV, Sun 4.26 Mt/s, carbon-14 29.8% after 10,000 yr, Oklo 3.67% U-235 2e9 yr ago, fission limit Z ~ 125 (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; rejects "fusing iron releases energy", "bigger nuclei are denser", "gravity holds the nucleus"; CUMULATIVE LEDGER 1048 re-proved, 1027 faults caught, 0 unresolved (Chrome).
     Gates: numguard PASS (now with F: no placeholder faults), slugguard PASS (caught 3 collisions: oklo-reactor, iron-peak, valley-of-stability).
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-nuclear"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-nuclear">\n'+css+'\n</style>\n<script id="eris-nuclear-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "nuclear_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XIX: the nucleus, form 6 | 1 | 6 + critic (nucleons on the curve of binding energy)\n- in: constant nuclear density, the five-term binding formula, the iron peak, the Coulomb wall, the valley of stability, the magic numbers; centre: the curve of binding energy (fission of U-236, 187.7 MeV); out: a kilogram of uranium, D-T fusion, the Sun\'s mass loss, carbon dating, the Oklo natural reactor, the fission limit.\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1048/1027/0. Built under all three gates.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
