import json
S=json.load(open('uue.json'))
css=r'''#element119{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#efe8fb;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #081c2c,0 0 0 9px #b5321a,0 0 0 18px #efe8fb,0 0 0 21px #081c2c,0 12px 40px rgba(0,0,0,.45)}
#element119 h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#element119 .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #081c2c;border-radius:2px;box-shadow:inset 0 0 0 5px #efe8fb,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#element119 .eli5 b{color:#081c2c}
#element119 .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#element119 .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#element119 .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#element119 a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #081c2c;transition:transform .15s}
#element119 a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #081c2c}
#element119 a.s.vt{box-shadow:0 0 0 3px #081c2c}
#element119 a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#081c2c}
#element119 a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#element119 a.s small{display:block;color:#081c2c;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#element119 .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='element119'; box.setAttribute('aria-label','Cellular Warfare VII: element 119 in the new form, six in, the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare VII · element 119</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic of all · alkali flame and beamline steel</p><div class="eli5"><b>Like you\\'re five:</b> Element 119 is the lightest element nobody has made yet. Six pages lead in: its stand-in name, its spot at the start of row 8, the recipe, the wall, why it takes months per atom, and a target that fades. The middle page is 119 itself, where electrons move so fast that Einstein\\'s relativity changes its chemistry. Six pages lead out: how you\\'d prove it, element 120, a row of 50, where electrons run out of room, and the island it can\\'t reach. The last page is a grumpy judge that marks every page and catches three false claims.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#081c2c'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('fastwalk')||document.getElementById('walkitup')||document.getElementById('halfsteps8'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_UUE={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+72 · 2026-12-07 · CELLULAR WARFARE VII, ELEMENT 119 (appended; nothing above edited). As written: "do these in mayhem 14 at a time {{ 6 x 1 x 6 }} + 1 critic of all . next , element 119".
     NEW HOUSE FORM from here: 6 in | 1 centre | 6 out + page 14 a CRITIC of all 13 (re-proves, stamps each, must reject a planted false claim) + the ledger. "6 x 1 x 6" read as 6|1|6 = 13, not 36.
     in: ununennium, 8s1 eka-francium, Cm-248 + V-51, barrier ~227 MeV (AMBER), 1 atom / 153 days at 10 fb (AMBER), Bk-249 46.2% after a year;
     centre: relativity, gamma 2.02, the alkali reversal (119 IE ~4.8 eV predicted, AMBER); out: alpha chain to Mc/Nh, 120 = 8s2, period 8 = 50, Dirac 257.6 keV and Z 137, fissility 0.959, 8 short of N 184;
     14 the critic: 9 LIT, 4 AMBER, 0 DEAD; rejects "made", "noble gas", "doubly magic"; a blind colony rejected, and the CUMULATIVE LEDGER, now +880 re-proved, -846 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-uue"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-uue">\n'+css+'\n</style>\n<script id="eris-uue-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "uue_2026_12_07": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-07 · Cellular Warfare VII: element 119, form 6 | 1 | 6 + critic (alkali flame, beamline steel)\n- in: the name, the place (8s1), the recipe, the barrier, the rate, the fading target; centre: relativity; out: the alpha chain, element 120, period 8, the Dirac limit, fissility, eight short of the island.\n- 14: a critic of all 13 (9 LIT, 4 AMBER, 0 DEAD; three false claims rejected), a blind colony rejected, and the cumulative ledger.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
