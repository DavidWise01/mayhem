import json
S=json.load(open('halfsteps.json'))
css=r'''#halfsteps5{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f3dca0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #1f3fa0,0 0 0 9px #b5321a,0 0 0 18px #f3dca0,0 0 0 21px #1f3fa0,0 12px 40px rgba(0,0,0,.45)}
#halfsteps5 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#halfsteps5 .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #1f3fa0;border-radius:2px;box-shadow:inset 0 0 0 5px #f3dca0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#halfsteps5 .eli5 b{color:#1f3fa0}
#halfsteps5 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#halfsteps5 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#halfsteps5 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#halfsteps5 a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #1f3fa0;transition:transform .15s}
#halfsteps5 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1f3fa0}
#halfsteps5 a.s.vt{box-shadow:0 0 0 3px #1f3fa0}
#halfsteps5 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#1f3fa0}
#halfsteps5 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#halfsteps5 a.s small{display:block;color:#1f3fa0;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#halfsteps5 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='halfsteps5'; box.setAttribute('aria-label','Half-steps 945 to 1935 and the 1980 slot: one person every 90 years between the earlier slots, plus spiral waves and the ledger');
    box.innerHTML='<h2>Half-Steps · 945 → 1935, and 1980</h2><p class="sub">the slots between the slots · tile, bamboo, palm leaf, vellum, print, computer paper</p><div class="eli5"><b>Like you\\'re five:</b> This time we stopped halfway between the earlier stops, and finished the big walk at 1980. You will meet the first decimal point, the Earth measured from one mountain, a balance that catches fake gold, a hill that tells you if a puzzle has an answer, a triangle of numbers 350 years before Pascal, pi from a magic leftover piece, fractions that fence in a square root, impossible numbers giving real answers, a dice game with odds of 1 in 1,158, clock arithmetic that keeps the internet safe, four numbers that spin space, a lady tasting tea, and four crayons that colour every map. Page 14 shows spiral waves appearing all by themselves.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('ancientslots4')||document.getElementById('ancientslots3')||document.getElementById('ancientslots2'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1f3fa0'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_HALFSTEPS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+55 · 2026-12-05 · HALF-STEPS 945 - 1935, AND 1980 (appended; nothing above edited). Asked for as "next". Change of plan, flagged: half-steps taken where the record is rich (945 ... 1935), not back in deep antiquity where it is thin; 1980 closes the main 90-year walk.
     Swapped because this world already has them: Mandelbrot (1980 -> Appel and Haken), Huygens' tautochrone (-> his dice wager), Euler topology (-> totient theorem), termites (-> spiral waves).
     945 al-Uqlidisi (decimal fractions, 0'59375), 1035 al-Biruni (Earth 6,577 km from a 34' dip), 1125 al-Khazini (alloy by hydrostatic balance), 1215 Sharaf al-Din (root iff d <= 4b^3/27), 1305 Zhu Shijie (triangle to row 8; cube root 123),
     1395 Madhava (pi series + correction: 2.5e-11 at 30 terms), 1485 Chuquet (mediants to sqrt 6), 1575 Bombelli ((2+i)^3 = 2+11i), 1665 Huygens (5^12 : 9^12), 1755 Euler (a^phi(n) = 1 mod n), 1845 Hamilton (quaternion rotations), 1935 Fisher (1/70),
     1980 Appel and Haken (four colours, 150 maps), 14 Greenberg-Hastings spirals vs no recovery, a blind colony rejected, and the CUMULATIVE LEDGER, now +698 re-proved, -651 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-halfsteps5"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-halfsteps5">\n'+css+'\n</style>\n<script id="eris-halfsteps5-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "halfsteps_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Half-steps 945-1935 and 1980 (tile, bamboo, palm leaf, vellum, print, computer paper)\n- 13 canvases: al-Uqlidisi (decimal fractions), al-Biruni (Earth radius from a dip), al-Khazini (hydrostatic balance), Sharaf al-Din al-Tusi (cubic maximum), Zhu Shijie (triangle; root extraction), Madhava (pi series with correction), Chuquet (mediants), Bombelli (complex numbers), Huygens (dice wager), Euler (totient theorem), Hamilton (quaternions), Fisher (lady tasting tea), Appel and Haken (four colours). Page 14: Greenberg-Hastings spiral waves; cumulative ledger 698/651/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
