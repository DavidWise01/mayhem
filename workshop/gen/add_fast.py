import json
S=json.load(open('fast.json'))
css=r'''#fastwalk{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#f6e6f8;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #24063a,0 0 0 9px #b5321a,0 0 0 18px #f6e6f8,0 0 0 21px #24063a,0 12px 40px rgba(0,0,0,.45)}
#fastwalk h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#fastwalk .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #24063a;border-radius:2px;box-shadow:inset 0 0 0 5px #f6e6f8,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#fastwalk .eli5 b{color:#24063a}
#fastwalk .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#fastwalk .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#fastwalk .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#fastwalk a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #24063a;transition:transform .15s}
#fastwalk a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #24063a}
#fastwalk a.s.vt{box-shadow:0 0 0 3px #24063a}
#fastwalk a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#24063a}
#fastwalk a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#fastwalk a.s small{display:block;color:#24063a;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#fastwalk .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='fastwalk'; box.setAttribute('aria-label','Cellular Warfare VI: the fast walk, a neutron flood that carries iron past lead to uranium and gold, plus five floods landing on the heaviest natural elements and the ledger');
    box.innerHTML='<h2>Cellular Warfare VI · the fast walk</h2><p class="sub">iron + 180 neutrons = uranium · kilonova violet and beaten gold</p><div class="eli5"><b>Like you\\'re five:</b> The slow walk gets stuck at lead. To make uranium and gold you need the fast walk: a flood of neutrons so thick that an atom swallows hundreds of them in a blink, before it can change. That only happens when two dead neutron stars crash together. One iron atom plus 180 neutrons becomes uranium! These pages check the flood, the uranium clock that dates the Earth, a natural nuclear reactor that ran in Africa two billion years ago, and where your gold came from.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#24063a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('walkitup')||document.getElementById('doublymagic')||document.getElementById('halfsteps8'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_FAST={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+71 · 2026-12-07 · CELLULAR WARFARE VI, THE FAST WALK (appended; nothing above edited). "next": v0+70's slot 360.1, the r-process as its own climb.
     free neutron 0.782 MeV / 879 s; drip lines 48/102/176 (drop, AMBER); race 300 captures per beta vs 11 y; Fe-56 + 180 n -> U-236; N-Z 72 vs 52; freeze-out 130->Xe, 195->Pt, 197->Au;
     slow walk max Z 84 vs fast 92; U-235 24.3% at Earth's birth; Oklo 3.67% at 2 Gyr; left: Th 80%, U-238 49%, U-235 1.1%; overshoot to Z 114 and fission recycling; Ye 0.110; gold made fast;
     14 five floods 170-190 all land Z >= 88 vs slow 0/5 vs random 0/5, a blind colony rejected, and the CUMULATIVE LEDGER, now +866 re-proved, -831 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-fast"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-fast">\n'+css+'\n</style>\n<script id="eris-fast-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "fast_2026_12_07": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-07 · Cellular Warfare VI: the fast walk, r-process (kilonova, gold)\n- 13 canvases: the free neutron, the drip line, the capture race, iron + 180 neutrons = uranium, the neutron excess, freeze-out, thorium and uranium made fast, the uranium clock, Oklo, what is left, overshoot and fission recycling, neutron-star matter, gold.\n- 14: five floods carry iron to radium-plutonium (5/5; slow walk 0/5; random 0/5), a blind colony rejected, and the cumulative ledger.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
