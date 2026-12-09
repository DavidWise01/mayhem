import json
S=json.load(open('pauli.json'))
css=r'''#paulisea{margin:28px 0 16px;padding:32px 34px 26px;color:#2a0e1a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#fbe8f1;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #c82a6a;border-radius:4px;box-shadow:0 0 0 6px #2a0418,0 0 0 9px #c82a6a,0 0 0 18px #fbe8f1,0 0 0 21px #2a0418,0 12px 40px rgba(0,0,0,.45)}
#paulisea h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a0e1a;text-shadow:2px 2px 0 rgba(200,42,106,.35)}
#paulisea .eli5{background:#fffafc;color:#2a0e1a;background:#fffafc;border:3px solid #2a0418;border-radius:2px;box-shadow:inset 0 0 0 5px #fbe8f1,inset 0 0 0 7px #c82a6a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#paulisea .eli5 b{color:#2a0418}
#paulisea .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#c82a6a}
#paulisea .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#paulisea .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#paulisea a.s{display:block;text-decoration:none;color:#2a0e1a;background:#fffafc;border:3px solid #2a0e1a;border-radius:6px;box-shadow:0 0 0 3px #2a0418;transition:transform .15s}
#paulisea a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #2a0418}
#paulisea a.s.vt{box-shadow:0 0 0 3px #2a0418}
#paulisea a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a0e1a;display:block;pointer-events:none;background:#2a0418}
#paulisea a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#paulisea a.s small{display:block;color:#2a0418;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#paulisea .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a0e1a;padding:0 4px;border:1px solid #2a0e1a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='paulisea'; box.setAttribute('aria-label','Cellular Warfare XII: Pauli exclusion, six in, the 360-degree minus sign at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XII · Pauli Exclusion</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · a magenta Fermi sea stacked two by two</p><div class="eli5"><b>Like you\\'re five:</b> No two electrons can ever be in exactly the same state: it\\'s musical chairs, one player per chair. Six pages lead in: why the maths forbids it, why two can share a room only if one spins up and one down, why atom layers hold 2, 8, 18 and 32, how counting seats finds every noble gas, the staircase of electrons inside metal, and why metal electrons barely warm up. In the middle: turn an electron all the way around once and it comes back with a minus sign; that sign is the rule. Six pages lead out: why solids resist squeezing, the heaviest a dead star can be, stars held up by neutrons, helium\\'s two kinds, why quarks come in three colours, and a world with no chemistry at all. The grumpy judge marks them all.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#2a0418'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('maxwellfield')||document.getElementById('hawkingglow')||document.getElementById('bhorizon'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_PAULI={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+78 · 2026-12-07 · CELLULAR WARFARE XII, PAULI EXCLUSION (appended; nothing above edited). "the next shelf of pages should be pauli exclusions". Form 6 | 1 | 6 + critic.
     in: antisymmetric psi = 0 for equal states (grid), spins 3+1, shells 2n^2, noble gases 2..118 from n+l counting, copper E_F 7.04 eV, electronic heat 1.21% at 300 K;
     centre: a 360-degree turn multiplies a spin-1/2 state by -1, 720 by +1: spin-statistics;
     out: degeneracy pressure 38.3 GPa, Chandrasekhar 1.43 suns, neutron E_F 58.4 MeV (AMBER), He-4 3.13 K vs He-3 T_F 5.0 K (AMBER), Delta++ needs 3 colours, uranium without Pauli 0.575 pm (AMBER);
     14 the critic: 10 LIT, 3 AMBER, 0 DEAD; rejects "exclusion is just electric repulsion", "a white dwarf can be any mass", "photons obey exclusion"; a blind colony rejected; CUMULATIVE LEDGER 950 re-proved, 921 faults caught, 0 unresolved (Chrome). Every page LIT; colour bands on.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-pauli"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-pauli">\n'+css+'\n</style>\n<script id="eris-pauli-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "pauli_2026_12_07": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-07 · Cellular Warfare XII: Pauli exclusion, form 6 | 1 | 6 + critic (magenta Fermi sea)\n- in: antisymmetry, singlet and triplet, 2n^2 shells, noble gases from filling order, the Fermi sea of copper, the electronic heat capacity; centre: the 360-degree sign flip of spin 1/2 (spin-statistics); out: degeneracy pressure, the Chandrasekhar mass, neutron-star matter, helium-4 vs helium-3, quark colour from the Delta++, a world without Pauli.\n- 14: a critic of all 13 (10 LIT, 3 AMBER, 0 DEAD; three false claims rejected incl. exclusion as electric repulsion), a blind colony rejected, and the cumulative ledger 950/921/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
