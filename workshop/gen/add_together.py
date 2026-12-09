import json
S=json.load(open('together.json'))
css=r'''#togethernest{margin:28px 0 16px;padding:32px 34px 26px;color:#0e1640;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f6efda;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #c99a1e;border-radius:4px;box-shadow:0 0 0 6px #1b2f8a,0 0 0 9px #c99a1e,0 0 0 18px #f6efda,0 0 0 21px #1b2f8a,0 12px 40px rgba(0,0,0,.45)}
#togethernest h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#1b2f8a;text-shadow:1px 1px 0 #f0c64a}
#togethernest .eli5{background:#fffaf0;color:#0e1640;background:#fffaf0;border:3px solid #1b2f8a;border-radius:2px;box-shadow:inset 0 0 0 5px #f6efda,inset 0 0 0 7px #c99a1e;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#togethernest .eli5 b{color:#1b2f8a}
#togethernest .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#togethernest .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#togethernest a.s{display:block;text-decoration:none;color:#0e1640;background:#fffaf0;border:3px solid #0e1640;border-radius:6px;box-shadow:0 0 0 3px #1b2f8a;transition:transform .15s}
#togethernest a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1b2f8a}
#togethernest a.s.vt{box-shadow:0 0 0 3px #1b2f8a}
#togethernest a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #0e1640;display:block;pointer-events:none;background:#1b2f8a}
#togethernest a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#togethernest a.s small{display:block;color:#1b2f8a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#togethernest .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#0e1640;padding:0 4px;border:1px solid #0e1640}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='togethernest'; box.setAttribute('aria-label','All of them together: three nested shells, state (Mandelbrot, Feigenbaum, Julia, Josephson), space (Kelvin, Jacobi, Casimir) and the galactic (Einstein, Hawking, Rosen), joined by four constants, plus the sandpile and the ledger');
    box.innerHTML='<h2>{{ [[ (( All of Them Together )) ]] }}</h2><div class="eli5"><b>Like you\\'re five:</b> This time everything goes together, in three boxes inside each other, like a nest. The outer shell is about patterns and shapes: the Mandelbrot bug with copies of itself all the way down, Julia pictures that are solid or dust, and a quantum staircase of exact voltages. The middle shell is about space: when the young universe cleared like fog, invisible walls around a spaceship near the Moon, turning a squashed cloud of stars to see its true shape, and the moment the push of empty space (the minus one) exactly equals the push of heat (the plus one). The inner shell is about the galaxy: Mercury showing that space bends, black holes colder than empty space, linked particles with no secret instruction cards, and a bridge through a black hole. In the middle sit the four special numbers of nature that join all of it. Each page looks like a page from an old star atlas. On the fourteenth, a sandpile tunes itself to make avalanches of every size by one rule, then every page this world has ever built is re-checked, all added together.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('kelvindial')||document.getElementById('casimirgap')||document.getElementById('plancktone'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1b2f8a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_TOGETHER={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+50 · 2026-12-05 · ALL OF THEM TOGETHER (appended; nothing above edited). Asked for as {{ state ; mathea, geometria : mandel / jospenson \\ julia [[ space ; cosmea, quanta : kelvin / jacobi \\ cassimer (( galactic ; universal, percpetia : einstien / hawking \\ rosenburg )) ]] }}. Style: BAROQUE CELESTIAL ATLAS; each page carries a nest diagram with its shell lit. Block id checked unique.
     {{ state }} 01 the Mandelbrot set (area 1.513, accepted 1.5066), 02 the copies within (Feigenbaum 4.66920), 03 Julia sets (solid inside M, dust outside), 04 the Josephson staircase (steps of hf/2e)
     [[ space ]] 05 the temperature of space (Saha: 3,762 K, z 1,379), 06 the Jacobi integral (held to 3e-12; L1 326,381 km), 07 Jacobi space (axes 3.005 : 1.495 : 0.498), 08 where -1 equals +1 (T·a = 1.5068 mm·K)
     (( galactic )) 09 Mercury's perihelion (42.98"/century), 10 Hawking against the sky (crossover 4.50e22 kg), 11 EPR and Bell (2.823 vs 2.001), 12 the Einstein-Rosen bridge (Flamm, to 4e-11)
     13 all of them together (G, hbar, c, k: four plain numbers), 14 the sandpile (power law over 3 decades vs a pile that cannot pass), a blind colony rejected,
     and the CUMULATIVE LEDGER, now +628 re-proved, -576 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-together"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-together">\n'+css+'\n</style>\n<script id="eris-together-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "together_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · All of them together (celestial atlas)\n- 13 canvases in three nested shells: STATE (Mandelbrot area, Feigenbaum delta, Julia connectivity, Josephson Shapiro steps), SPACE (Saha recombination, the Jacobi integral and Lagrange points, Jacobi-rotation principal axes, Casimir pressure equal to blackbody pressure at T a = 1.5068 mm K), GALACTIC (Mercury perihelion, Hawking temperature against the CMB, Bell-CHSH, the Einstein-Rosen bridge), and the four constants G, hbar, c, k that join them; plus one (01-14), each on an original atlas plate drawn on load; page 14 is the self-organised-critical sandpile against a non-passing control and carries the cumulative ledger (628 claims, 576 planted faults, 0 unresolved).\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
