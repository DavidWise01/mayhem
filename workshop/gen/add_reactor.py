import json
S=json.load(open('reactor.json'))
css=r'''#reactorcore{margin:28px 0 16px;padding:32px 34px 26px;color:#061a3a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e4eeff;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #1a5ac8;border-radius:4px;box-shadow:0 0 0 6px #02081a,0 0 0 9px #1a5ac8,0 0 0 18px #e4eeff,0 0 0 21px #02081a,0 12px 40px rgba(0,0,0,.45)}
#reactorcore h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#061a3a;text-shadow:2px 2px 0 rgba(26,90,200,.35)}
#reactorcore .eli5{background:#f6f9ff;color:#061a3a;background:#f6f9ff;border:3px solid #02081a;border-radius:2px;box-shadow:inset 0 0 0 5px #e4eeff,inset 0 0 0 7px #1a5ac8;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#reactorcore .eli5 b{color:#02081a}
#reactorcore .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#1a5ac8}
#reactorcore .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#reactorcore .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#reactorcore a.s{display:block;text-decoration:none;color:#061a3a;background:#f6f9ff;border:3px solid #061a3a;border-radius:6px;box-shadow:0 0 0 3px #02081a;transition:transform .15s}
#reactorcore a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #02081a}
#reactorcore a.s.vt{box-shadow:0 0 0 3px #02081a}
#reactorcore a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #061a3a;display:block;pointer-events:none;background:#02081a}
#reactorcore a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#reactorcore a.s small{display:block;color:#02081a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#reactorcore .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#061a3a;padding:0 4px;border:1px solid #061a3a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='reactorcore'; box.setAttribute('aria-label','Cellular Warfare XXI: the fission reactor, six in, the inhour equation at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXI · The Reactor</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · blue chains of neutrons held to the pace of the late ones</p><div class="eli5"><b>Like you\\'re five:</b> A reactor splits uranium atoms, and each split shoots out neutrons that split more atoms: a chain reaction. Six pages lead in: there are barely enough spare neutrons, they must be slowed by bumping into things, the right thing to bump into, why fuel is enriched, how fast it would run away if every neutron came at once, and the few neutrons that come out late. The middle page shows how those latecomers slow the whole reaction down so people can steer it. Six pages lead out: a tonne of fuel against four million tonnes of coal, the heat that keeps coming after switch-off, a poison that grows overnight, what happened when the brake came off at Chernobyl, the blue glow in the pool, and the ghost particles pouring out. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#02081a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('decaychain')||document.getElementById('nucleus')||document.getElementById('strongforce'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_REACTOR={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+87 · 2026-12-08 · CELLULAR WARFARE XXI, THE FISSION REACTOR (appended; nothing above edited). "next" (chosen: reactors, building on XIX page 8 and XX). Form 6 | 1 | 6 + critic. Scope: control and safety only; no critical masses, no weapons physics.
     in: eta 1.353 for natural uranium, 115.3 collisions in carbon (18.2 in hydrogen), moderating ratios 68.7 / 212 / 4158, eta 1.883 at 3.5%, prompt period 0.100 s, delayed neutrons 0.65% at a mean 13.03 s;
     centre: the inhour equation, 55.0 s period at rho = 0.001, 550x slower than prompt;
     out: 1153 kg split a year vs 3.94 Mt coal, decay heat 6.02% at 1 s and 1.01% at 1 h, xenon peak 11.13 h, past one dollar 0.308 s (AMBER), Cherenkov above 264 keV, 5.62e20 antineutrinos/s;
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; rejects "off means cold", "neutrons are born slow", "below one dollar it runs away in a blink"; CUMULATIVE LEDGER 1076 re-proved, 1059 faults caught, 0 unresolved (Chrome).
     Gates: numguard PASS (F: 0 placeholder faults), slugguard PASS; fix 20.1: the generator now prints slugguard's real failure reason.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-reactor"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-reactor">\n'+css+'\n</style>\n<script id="eris-reactor-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "reactor_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXI: the fission reactor, form 6 | 1 | 6 + critic (neutron chains held to the pace of the late ones)\n- in: eta for natural uranium, moderation by collisions, moderating ratios, enrichment, the prompt period, the six delayed-neutron groups; centre: the inhour equation (55.0 s against 0.100 s); out: a year of fuel against coal, decay heat after shutdown, the xenon pit, past one dollar (AMBER), Cherenkov light, reactor antineutrinos. Scope: control and safety only.\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1076/1059/0. Built under all three gates.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
