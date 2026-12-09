import json
S=json.load(open('strong.json'))
css=r'''#strongforce{margin:28px 0 16px;padding:32px 34px 26px;color:#2a0e14;font-family:"Cormorant Garamond",Georgia,serif;background-color:#fde6ec;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #c8284a;border-radius:4px;box-shadow:0 0 0 6px #200410,0 0 0 9px #c8284a,0 0 0 18px #fde6ec,0 0 0 21px #200410,0 12px 40px rgba(0,0,0,.45)}
#strongforce h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a0e14;text-shadow:2px 2px 0 rgba(200,40,74,.35)}
#strongforce .eli5{background:#fff9fa;color:#2a0e14;background:#fff9fa;border:3px solid #200410;border-radius:2px;box-shadow:inset 0 0 0 5px #fde6ec,inset 0 0 0 7px #c8284a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#strongforce .eli5 b{color:#200410}
#strongforce .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#c8284a}
#strongforce .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#strongforce .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#strongforce a.s{display:block;text-decoration:none;color:#2a0e14;background:#fff9fa;border:3px solid #2a0e14;border-radius:6px;box-shadow:0 0 0 3px #200410;transition:transform .15s}
#strongforce a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #200410}
#strongforce a.s.vt{box-shadow:0 0 0 3px #200410}
#strongforce a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a0e14;display:block;pointer-events:none;background:#200410}
#strongforce a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#strongforce a.s small{display:block;color:#200410;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#strongforce .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a0e14;padding:0 4px;border:1px solid #2a0e14}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='strongforce'; box.setAttribute('aria-label','Cellular Warfare XVIII: the strong force, six in, the proton mass budget at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XVIII · The Strong Force</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · red, green and blue quarks on gold gluon strings</p><div class="eli5"><b>Like you\\'re five:</b> The strong force holds quarks together inside protons and neutrons, and it\\'s the strangest force of all. Six pages lead in: quarks come in three colours carried by eight gluons, a collider counts the colours, the force gets weaker up close and stronger far away, the point where it goes wild, a rope between quarks that snaps rather than let go, and how squeezing quarks makes them zoom. In the middle: the quarks\\' own weight is under 1% of a proton; the other 99% is their motion and the gluon rope, so your weight is almost all trapped energy. Six pages lead out: why the pion is so light, how loosely nuclei are glued, melting protons into soup, the families of particles, a particle predicted from a gap, and the only quark that escapes. Every number comes from the code.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#200410'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('weakhiggs')||document.getElementById('qedlines')||document.getElementById('diracsea'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_STRONG={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+84 · 2026-12-08 · CELLULAR WARFARE XVIII, THE STRONG FORCE (appended; nothing above edited). "next" (chosen: the strong force, answering shelf XVII's critic). Form 6 | 1 | 6 + critic.
     in: 8 gluons, R = 2.000/3.333/3.667, alpha_s 0.173 at 10 GeV (one loop), Lambda 87.3 MeV (one loop), string 0.912 GeV/fm, 3hbar c/R = 704 MeV (AMBER);
     centre: 2m_u + m_d = 8.99 MeV = 0.96% of the proton; the rest is motion and gluon field;
     out: GMOR pion 112 MeV (AMBER), deuteron 2.2246 MeV, QGP 1.80e12 K, 27 = 10+8+8+1, Omega predicted 1682.2 (1672.45), top decays ~7x faster than binding (AMBER);
     14 the critic: 10 LIT, 3 AMBER, 0 DEAD; rejects "a lone quark", "stronger at high energy", "just three quarks"; a blind colony rejected; CUMULATIVE LEDGER 1034 re-proved, 1012 faults caught, 0 unresolved (Chrome). Gates: numguard PASS, slugguard PASS.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-strong"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-strong">\n'+css+'\n</style>\n<script id="eris-strong-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "strong_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XVIII: the strong force, form 6 | 1 | 6 + critic (colour on gold strings)\n- in: eight gluons, the R ratio counting colours, asymptotic freedom, Lambda QCD, the colour string, the confinement energy scale; centre: the proton mass budget (quark masses under 1%); out: the light pion (GMOR), deuteron binding, quark-gluon plasma, the eightfold way, the Omega-minus prediction, the bare top quark.\n- 14: a critic of all 13 (10 LIT, 3 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1034/1012/0. Built under both gates.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
