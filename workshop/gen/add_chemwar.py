import json
S=json.load(open('chemwar.json'))
css=r'''#chemwar{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e6f0fb;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #0f3a6a,0 0 0 9px #b5321a,0 0 0 18px #e6f0fb,0 0 0 21px #0f3a6a,0 12px 40px rgba(0,0,0,.45)}
#chemwar h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#chemwar .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #0f3a6a;border-radius:2px;box-shadow:inset 0 0 0 5px #e6f0fb,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#chemwar .eli5 b{color:#0f3a6a}
#chemwar .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#chemwar .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#chemwar .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#chemwar a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #0f3a6a;transition:transform .15s}
#chemwar a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0f3a6a}
#chemwar a.s.vt{box-shadow:0 0 0 3px #0f3a6a}
#chemwar a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#0f3a6a}
#chemwar a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#chemwar a.s small{display:block;color:#0f3a6a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#chemwar .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='chemwar'; box.setAttribute('aria-label','Cellular Warfare II: chemical interactions of hydrogen to neon and three laws of reaction, plus atoms assembling molecules by valence and the ledger');
    box.innerHTML='<h2>Cellular Warfare II · chemical interactions</h2><p class="sub">(1)[2](3|4)(5|6)(7)[8](9)[1|0] · laboratory flask and litmus paper</p><div class="eli5"><b>Like you\\'re five:</b> Every atom is fighting to get a full shell of electrons. Helium [2] and neon [1|0] already have one, so they sit out the war. Everyone else grabs, gives away or shares electrons: hydrogen shares, lithium gives, fluorine grabs, carbon builds. The [8] is the octet, the 8 electrons most atoms want. These pages check each of the ten fighters and three rules of every reaction, and the last page lets atoms bump around until they snap into finished molecules like water.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0f3a6a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('cellwar')||document.getElementById('noblegases')||document.getElementById('halfsteps8'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_CHEMWAR={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+67 · 2026-12-06 · CELLULAR WARFARE II, CHEMICAL INTERACTIONS (appended; nothing above edited). As written: "its warfare guy so {{ (1)[2](3|4)(5|6)(7)[8](9)[1|0] }} chemical interactions".
     Read: H to Ne; [2] and [1|0] are the closed shells (He, Ne); [8] is the octet count (oxygen's Z, but oxygen is not closed); pipes pair neighbours.
     H burn -482 kJ, He IE 23.1 eV, Li 1.615 L H2/g, Be/B/C angles 180/120/109.47, B 10.811, C skeletons 1,1,1,2,3,5,9,18, N2+3H2 -93, octet 8 x6, H2+F2 -545, valences 1,0,1,2,3,4,3,2,1,0, TNT 2;3,5,7,7, Hess -393.5, Arrhenius x2.00;
     14 atoms bonding by valence: 76% finished molecules vs 0% blind, a blind colony rejected, and the CUMULATIVE LEDGER, now +810 re-proved, -771 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-chemwar"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-chemwar">\n'+css+'\n</style>\n<script id="eris-chemwar-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "chemwar_2026_12_06": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-06 · Cellular Warfare II: chemical interactions, H to Ne (flask, litmus)\n- 13 canvases: hydrogen burning, helium closed, lithium in water, VSEPR shapes, boron neutron capture, carbon skeletons (18 octanes), the nitrogen triple bond, the octet, H2 + F2, valence as distance to closure, TNT balanced, Hess, Arrhenius.\n- 14: atoms bonding by valence finish 76% of themselves in molecules (blind bonding 0%), a blind colony rejected, and the cumulative ledger.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
