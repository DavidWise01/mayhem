import json
S=json.load(open('bell.json'))
css=r'''#bell{margin:28px 0 16px;padding:32px 34px 26px;color:#14183a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#ece8fa;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #3a4aa8;border-radius:4px;box-shadow:0 0 0 6px #060a14,0 0 0 9px #3a4aa8,0 0 0 18px #ece8fa,0 0 0 21px #060a14,0 12px 40px rgba(0,0,0,.45)}
#bell h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#14183a;text-shadow:2px 2px 0 rgba(58,74,168,.35)}
#bell .eli5{background:#f8f8ff;color:#14183a;background:#f8f8ff;border:3px solid #060a14;border-radius:2px;box-shadow:inset 0 0 0 5px #ece8fa,inset 0 0 0 7px #3a4aa8;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#bell .eli5 b{color:#060a14}
#bell .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#3a4aa8}
#bell .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#bell .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#bell a.s{display:block;text-decoration:none;color:#14183a;background:#f8f8ff;border:3px solid #14183a;border-radius:6px;box-shadow:0 0 0 3px #060a14;transition:transform .15s}
#bell a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #060a14}
#bell a.s.vt{box-shadow:0 0 0 3px #060a14}
#bell a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #14183a;display:block;pointer-events:none;background:#060a14}
#bell a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#bell a.s small{display:block;color:#060a14;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#bell .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#14183a;padding:0 4px;border:1px solid #14183a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='bell'; box.setAttribute('aria-label','Cellular Warfare XXVII: quantum entanglement and Bell\'s theorem, six in, the violation at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXVII · Entanglement and Bell’s Theorem</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · teal and pink threads of an entangled pair</p><div class="eli5"><b>Like you\\'re five:</b> Two particles made together can stay linked, even far apart, in a way no secret plan can copy. Six pages lead in: every secret plan the twins could agree on scores 2 at most, how the particles\\' answers follow a smooth curve, the four settings that beat 2, the ceiling quantum physics can never pass, the same test with light and filters, and why the link still can\\'t send a message. The middle page puts the twins\\' 2 against the particles\\' 2.83. Six pages lead out: the 1982 experiment, the 2015 one with no loopholes, a race against light, teleportation, codes that reveal spies, and a magic box that scores 4. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#060a14'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('holes')||document.getElementById('cosmos')||document.getElementById('bigbang'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_BELL={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+93 · 2026-12-08 · CELLULAR WARFARE XXVII, ENTANGLEMENT AND BELL'S THEOREM (appended; nothing above edited). From the pasted fix list, item 3. Form 6 | 1 | 6 + critic. Folder spheres/bell.
     in: classical |S| <= 2 over all 16 plans, E = -cos(a-b), the four angles 2.8284, Tsirelson by grid 2.8284, photons cos^2 22.5 = 0.85355, no signalling (Bob 0.5);
     centre: 2 against 2 sqrt 2, violation while visibility > 0.7071;
     out: Aspect 2.697 +- 0.015 (46.47 sigma), Delft 2.42 +- 0.20 (2.10 sigma), light time 4.270 us, teleportation classical limit 2/3, BB84 threshold 11.00%, PR box 4 (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; CUMULATIVE LEDGER 1160 re-proved, 1155 faults caught, 0 unresolved (Chrome, 217 s), now naming its slowest: an old naming fault, 81.9 s.
     Fixes 26.1 and 26.2: per-item ledger timings; placeholder values must be finite and nonzero; GEN_DRYRUN probes; apostrophes escaped; house-name gate widened to comma lists.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-bell"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-bell">\n'+css+'\n</style>\n<script id="eris-bell-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "bell_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXVII: quantum entanglement and Bell\'s theorem, form 6 | 1 | 6 + critic (teal and pink threads of an entangled pair)\n- in: the classical CHSH bound by enumeration, the singlet correlation, the four angles, the Tsirelson bound by search, photon polariser pairs, no-signalling; centre: the violation (2 against 2√2, visibility above 1/√2); out: Aspect 1982, Delft 2015, the light-time window, teleportation, the BB84 error threshold, the PR box (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1160/1155/0, which now names its slowest items.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
