import json
S=json.load(open('holes.json'))
css=r'''#holes{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a08;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f4ece0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #a8641a;border-radius:4px;box-shadow:0 0 0 6px #050302,0 0 0 9px #a8641a,0 0 0 18px #f4ece0,0 0 0 21px #050302,0 12px 40px rgba(0,0,0,.45)}
#holes h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a08;text-shadow:2px 2px 0 rgba(168,100,26,.35)}
#holes .eli5{background:#fdf8f0;color:#2a1a08;background:#fdf8f0;border:3px solid #050302;border-radius:2px;box-shadow:inset 0 0 0 5px #f4ece0,inset 0 0 0 7px #a8641a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#holes .eli5 b{color:#050302}
#holes .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#a8641a}
#holes .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#holes .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#holes a.s{display:block;text-decoration:none;color:#2a1a08;background:#fdf8f0;border:3px solid #2a1a08;border-radius:6px;box-shadow:0 0 0 3px #050302;transition:transform .15s}
#holes a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #050302}
#holes a.s.vt{box-shadow:0 0 0 3px #050302}
#holes a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a08;display:block;pointer-events:none;background:#050302}
#holes a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#holes a.s small{display:block;color:#050302;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#holes .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a08;padding:0 4px;border:1px solid #2a1a08}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='holes'; box.setAttribute('aria-label','Cellular Warfare XXVI: black holes and gravitational waves, six in, GW150914 at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXVI · Black Holes and Gravitational Waves</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · a gold ring of light around a dark shadow</p><div class="eli5"><b>Like you\\'re five:</b> A black hole is something squeezed so small that not even light can get out. Six pages lead in: how small you\\'d have to squeeze the Sun, where light goes in circles, why small ones stretch you like spaghetti, clocks that slow to a stop, a glow colder than space, and the messiest thing in nature. The middle page is the day two black holes crashed and turned three Suns\\' worth of stuff into ripples in space. Six pages lead out: the chirp you can hear, a detector that measured a thousandth of a proton, the first picture of a black hole\\'s shadow, the star that weighed ours, how even black holes end, and the puzzle of where information goes. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#050302'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('cosmos')||document.getElementById('bigbang')||document.getElementById('starlife'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_HOLES={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+92 · 2026-12-08 · CELLULAR WARFARE XXVI, BLACK HOLES AND GRAVITATIONAL WAVES (appended; nothing above edited). From the pasted fix list, item 3. Form 6 | 1 | 6 + critic. Folder spheres/holes.
     in: horizon 2.954 km per sun, photon sphere 44.31 / ISCO 88.62 km at 10 suns, tides 2.10e7 g vs 1.14e-4 g, clocks 0.7071 at 2 r_s, Hawking 6.169e-8 K, entropy 1.049e77;
     centre: GW150914, 36 + 29 -> 62, three suns radiated, 5.363e47 J, chirp mass 28.10;
     out: ISCO chirp 67.63 Hz, LIGO arm 4.00e-18 m, M87* 39.70 uas (EHT 42 +- 3), S2 Kepler 4.254e6 suns, lifetime 2.10e67 yr, Page time 64.64% (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; CUMULATIVE LEDGER 1146 re-proved, 1139 faults caught, 0 unresolved (Chrome).
     New this shelf (fixes 25.1, 25.2): fault values in prose come from {F:...} placeholders filled from the real error messages (proven byte-identical on XXV); a fault that never touches its own shelf's library is proved once per ledger run and credited to each shelf (74 copies of the blind-colony fault; ledger 186 s).
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-holes"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-holes">\n'+css+'\n</style>\n<script id="eris-holes-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "holes_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXVI: black holes and gravitational waves, form 6 | 1 | 6 + critic (a gold ring of light around a dark shadow)\n- in: the Schwarzschild horizon, the photon sphere and ISCO, tides, time dilation, the Hawking temperature, Bekenstein entropy; centre: GW150914 (three solar masses radiated, 5.363×10⁴⁷ J); out: the chirp, LIGO\'s arm, the M87* shadow, Sgr A* and S2, evaporation, the Page time (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1146/1139/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
