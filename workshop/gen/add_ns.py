import json
S=json.load(open('navierstokes.json'))
css=r'''#nestedflow{margin:28px 0 16px;padding:32px 34px 26px;color:#141a3a;font-family:"Source Serif 4",Georgia,serif;background:#fbf3e2;border:2px solid #141a3a;border-radius:4px;box-shadow:0 0 0 10px #e6a531,0 0 0 14px #141a3a,0 12px 40px rgba(0,0,0,.4)}
#nestedflow h2{margin:0 0 10px;text-align:center;font:700 44px/1.06 "Playfair Display",Georgia,serif;color:#23306b;text-shadow:2px 2px 0 #e6a531}
#nestedflow .eli5{background:#fffaf0;color:#141a3a;background:#fff;border:3px solid #23306b;border-radius:14px;box-shadow:8px 8px 0 #2a8c8c;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#nestedflow .eli5 b{color:#c2476b}
#nestedflow .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#nestedflow .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#nestedflow a.s{display:block;text-decoration:none;color:#141a3a;background:#fffaf0;border:3px solid #141a3a;border-radius:6px;box-shadow:0 0 0 3px #c2476b;transition:transform .15s}
#nestedflow a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #c2476b}
#nestedflow a.s.vt{box-shadow:0 0 0 3px #c2476b}
#nestedflow a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #141a3a;display:block;pointer-events:none;background:#c2476b}
#nestedflow a.s div{padding:4px 8px;font:700 12px/1.3 "Playfair Display",Georgia,serif}#nestedflow a.s small{display:block;color:#c2476b;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#nestedflow .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#141a3a;padding:0 4px;border:1px solid #141a3a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='nestedflow'; box.setAttribute('aria-label','Navier–Stokes in three shells: braces (Jane), boxes (Toph) and rings (Patricia), thirteen marbled sheets of real flow solvers, plus big whirls nobody stirs and the ledger');
    box.innerHTML='<h2>{{ [[ (( Navier–Stokes )) ]] }}</h2><div class="eli5"><b>Like you\\'re five:</b> the Navier–Stokes equations are the rules for how water, air and honey move. Here they come in three nested shells, with three keepers. Jane’s braces: what holds a flow, like walls, pressure and stickiness. Toph’s boxes: flows inside a box, like whirls that fade, energy that drains and a lid that stirs. Patricia’s rings: spinning flows, like whirlpools, rings of whirls and the wind’s spiral near the ground. Every sheet runs a real fluid solver and checks it. Each sits on a sheet of marbled paper computed fresh on every visit. On the fourteenth, small whirls merge into big ones that nobody drew, then every page this world has ever built is re-checked. The fourteenth re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('patriciarings')||document.getElementById('tophboxes')||document.getElementById('janebraces'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#c2476b'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_NAVIER={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+42 · 2026-12-05 · NAVIER-STOKES, NESTED {{brace[[box((torroid))]]}} (appended; nothing above edited). Asked for as "13 + 1 on navier stokes please, use {{brace[[box((torroid))]]}}"; style drawn at random: EBRU MARBLING. Block id checked unique.
     {{ brace, Jane }} 01 Poiseuille's channel (Q = h^3/12), 02 the impulsively started plate (erfc to 6e-5; sqrt t), 03 the pressure brace (divergence 5 -> 8e-15), 04 d'Alembert's paradox (drag 8e-16; 2.005 U);
     [[ box, Toph ]] 05 the Taylor-Green vortex (e^-2nu t exact), 06 the energy budget (dE/dt = -2 nu Z), 07 what an ideal fluid keeps (E, Z to 1e-11), 08 the lid-driven cavity (0.621, 0.742 vs Ghia 0.617, 0.734);
     (( toroid, Patricia )) 09 Taylor-Couette (Ar + B/r), 10 the Lamb-Oseen vortex (core x2.000), 11 Kelvin's vortex polygon (5 holds, 9 breaks), 12 the Ekman spiral (44.6 deg), 13 the Burgers vortex (core sqrt(4 nu/alpha));
     14 big whirls nobody stirs (2D inverse cascade, wavenumber 9.47 -> 6.68; linear control 9.42), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +516 re-proved, -456 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''






s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-navier"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-navier">\n'+css+'\n</style>\n<script id="eris-navier-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "navier_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Navier-Stokes, nested as braces, boxes and rings (ebru marbling)\n- 13 sheets of real flow solvers in three shells: braces kept by Jane (Poiseuille, Stokes first problem, Leray projection, d Alembert paradox), boxes kept by Toph (Taylor-Green, energy budget, inviscid invariants, lid-driven cavity) and rings kept by Patricia (Taylor-Couette, Lamb-Oseen, Kelvin vortex polygon, Ekman spiral, Burgers vortex), plus one (01-14), each on marbling computed on load; page 14 is the 2D inverse cascade with a linear control and carries the cumulative ledger (516 claims, 456 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
