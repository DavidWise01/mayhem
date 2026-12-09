import json
S=json.load(open('heisenberg.json'))
css=r'''#heisenbergsmear{margin:28px 0 16px;padding:32px 34px 26px;color:#2a240e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#fbf6e0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b8961a;border-radius:4px;box-shadow:0 0 0 6px #1e1a04,0 0 0 9px #b8961a,0 0 0 18px #fbf6e0,0 0 0 21px #1e1a04,0 12px 40px rgba(0,0,0,.45)}
#heisenbergsmear h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a240e;text-shadow:2px 2px 0 rgba(184,150,26,.35)}
#heisenbergsmear .eli5{background:#fffdf5;color:#2a240e;background:#fffdf5;border:3px solid #1e1a04;border-radius:2px;box-shadow:inset 0 0 0 5px #fbf6e0,inset 0 0 0 7px #b8961a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#heisenbergsmear .eli5 b{color:#1e1a04}
#heisenbergsmear .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b8961a}
#heisenbergsmear .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#heisenbergsmear .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#heisenbergsmear a.s{display:block;text-decoration:none;color:#2a240e;background:#fffdf5;border:3px solid #2a240e;border-radius:6px;box-shadow:0 0 0 3px #1e1a04;transition:transform .15s}
#heisenbergsmear a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1e1a04}
#heisenbergsmear a.s.vt{box-shadow:0 0 0 3px #1e1a04}
#heisenbergsmear a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a240e;display:block;pointer-events:none;background:#1e1a04}
#heisenbergsmear a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#heisenbergsmear a.s small{display:block;color:#1e1a04;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#heisenbergsmear .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a240e;padding:0 4px;border:1px solid #2a240e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='heisenbergsmear'; box.setAttribute('aria-label','Cellular Warfare XIII: the uncertainty principle, six in, x p minus p x at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XIII · Uncertainty</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · gold wave packets smeared in place and speed</p><div class="eli5"><b>Like you\\'re five:</b> Tiny things are waves, and a wave can\\'t be sharp in place and in speed at the same time: squeeze one and the other blurs. Six pages lead in: the blur never goes below one half, which is why atoms don\\'t collapse, why nothing can sit perfectly still, why electrons spread out like light, why short-lived things have fuzzy colours, and why electrons can\\'t live inside a nucleus. In the middle: position-then-speed is not the same as speed-then-position, and no finite grid of numbers can hold that rule. Six pages lead out: the weight of the nuclear force\\'s messenger, why the weak force is weak, empty space pushing two mirrors together, walking through walls, the limit on watching a mirror, and why a baseball has no blur. The grumpy judge marks them all.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1e1a04'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('paulisea')||document.getElementById('maxwellfield')||document.getElementById('hawkingglow'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_HEISENBERG={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+79 · 2026-12-07 · CELLULAR WARFARE XIII, THE UNCERTAINTY PRINCIPLE (appended; nothing above edited). "next" after Pauli (chosen: Heisenberg). Form 6 | 1 | 6 + critic.
     in: dx dp computed for four shapes, Gaussian 0.5000; atom from minimising: a0 52.92 pm, -13.606 eV; H2 zero-point 0.2728 eV; 50 eV electron 0.1734 nm; 2p linewidth 99.7 MHz; no electrons in 5 fm nuclei (39.5 MeV);
     centre: [x,p] = i hbar, 12x12 diagonal 1..1,-11, no finite representation (trace);
     out: pion 140 MeV from 1.41 fm, W range 2.46e-3 fm, Casimir 1.30 mPa at 1 um, tunnelling 3.55e-5 (AMBER), mirror SQL 3.65e-21 m/rtHz (AMBER), baseball 3.64e-28 m/s;
     14 the critic: 11 LIT, 2 AMBER, 0 DEAD; rejects "a clever shape beats hbar/2", "electrons live in nuclei", "it is only measurement disturbance"; a blind colony rejected; CUMULATIVE LEDGER 964 re-proved, 936 faults caught, 0 unresolved (Chrome). Every page LIT; colour bands on.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-heisenberg"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-heisenberg">\n'+css+'\n</style>\n<script id="eris-heisenberg-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "heisenberg_2026_12_07": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-07 · Cellular Warfare XIII: the uncertainty principle, form 6 | 1 | 6 + critic (gold smear)\n- in: the hbar/2 floor computed for four wave shapes, atom size from minimising, zero-point energy, electron diffraction, natural linewidth, no electrons in nuclei; centre: [x,p] = i hbar and why no finite matrix obeys it; out: Yukawa pion mass, the range of the W, the Casimir force, tunnelling, the standard quantum limit, a baseball.\n- 14: a critic of all 13 (11 LIT, 2 AMBER, 0 DEAD; three false claims rejected incl. uncertainty as mere measurement disturbance), a blind colony rejected, and the cumulative ledger 964/936/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
