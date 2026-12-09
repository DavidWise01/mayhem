import json
S=json.load(open('halfsteps3.json'))
css=r'''#halfsteps7{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f3dca0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #1f3fa0,0 0 0 9px #b5321a,0 0 0 18px #f3dca0,0 0 0 21px #1f3fa0,0 12px 40px rgba(0,0,0,.45)}
#halfsteps7 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#halfsteps7 .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #1f3fa0;border-radius:2px;box-shadow:inset 0 0 0 5px #f3dca0,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#halfsteps7 .eli5 b{color:#1f3fa0}
#halfsteps7 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#halfsteps7 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#halfsteps7 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#halfsteps7 a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #1f3fa0;transition:transform .15s}
#halfsteps7 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1f3fa0}
#halfsteps7 a.s.vt{box-shadow:0 0 0 3px #1f3fa0}
#halfsteps7 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#1f3fa0}
#halfsteps7 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#halfsteps7 a.s small{display:block;color:#1f3fa0;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#halfsteps7 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='halfsteps7'; box.setAttribute('aria-label','Half-steps III, 1395 to 315 BCE: one person, work or source every 90 years between the earlier slots, plus phantom traffic jams and the ledger');
    box.innerHTML='<h2>Half-Steps III · 1395 → 315 BCE</h2><p class="sub">the slots between the slots · papyrus, stone, clay, bone, palm leaf, pottery</p><div class="eli5"><b>Like you\\'re five:</b> More stops halfway between the old ones, going way back. Long ago the names get scarce, so some stops are a king\\'s temple or a scribe\\'s clay tablet instead of a mathematician. You will meet water that halves the work of dragging a giant statue, a temple where sunlight reaches the back wall on two days a year, grain measured in 240ths, clocks made of stars, 64 symbols that pair up by turning over, letters used as numbers, an altar that grows without changing shape, a star calendar that drifted a month, a tunnel dug from both ends that met in the middle, a number no fraction can hit, a spiral that stops at 17, and two curves that double a cube. Page 14 shows traffic jams that appear from nowhere.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('halfsteps6')||document.getElementById('halfsteps5')||document.getElementById('ancientslots4'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1f3fa0'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_HALFSTEPSC={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+57 · 2026-12-05 · HALF-STEPS III, 1395 - 315 BCE (appended; nothing above edited). Asked for as "next". Style: papyrus, carved stone, clay, oracle bone, palm leaf, painted pottery; half-slot ruler.
     Flags: thin before c. 900 BCE (an official, two kings' works, palace scribes, a named inscription); King Wen is legend; Yajnavalkya's date uncertain; Amenhotep son of Hapu's page is a model (AMBER) on approximate friction values. Page 14 swapped from lane formation (my lattice model did not form lanes) to Nagel-Schreckenberg jams.
     -1395 Hapu (sledge: 12,950 dry vs 7,064 wet), -1305 Abu Simbel (delta -10.81: ~23 Feb / 20 Oct), -1215 Pylos (Linear B 10/6/4 -> 1/240), -1125 Ramesses VI star clocks (0.983 h per 15 days), -1035 King Wen (8 symmetric, 36 classes), -945 Byblos (22 letters; 27 Greek numerals for 1-999),
     -855 Yajnavalkya (10,800 bricks; sqrt(17/15)), -765 Hesiod (Pleiades 38 days later), -675 Nabu-zuqup-kenu (MUL.APIN 2:1 -> 49.1 deg), -585 Eupalinos (two-ended tunnel), -495 Hippasus (sqrt 2), -405 Theodorus (351.15 deg by sqrt 17), -315 Menaechmus (a cbrt 2),
     14 phantom traffic jams vs no random braking, a blind colony rejected, and the CUMULATIVE LEDGER, now +726 re-proved, -681 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-halfsteps7"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-halfsteps7">\n'+css+'\n</style>\n<script id="eris-halfsteps7-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "halfsteps3_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Half-steps III, 1395-315 BCE (papyrus, stone, clay, bone, palm leaf, pottery)\n- 13 canvases: Amenhotep son of Hapu (sledge friction, model), Abu Simbel (solar alignment), Pylos (Linear B measures), Ramesses VI (star clocks), King Wen (hexagram symmetry; legend), Byblos (alphabet; Greek numerals), Yajnavalkya (altar scaling), Hesiod (Pleiades precession), Nabu-zuqup-kenu (MUL.APIN day ratio), Eupalinos (tunnel), Hippasus (sqrt 2), Theodorus (spiral), Menaechmus (doubling the cube). Page 14: Nagel-Schreckenberg traffic; cumulative ledger 726/681/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
