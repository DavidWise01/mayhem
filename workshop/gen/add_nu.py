import json
S=json.load(open('neutrino.json'))
css=r'''#neutrino{margin:28px 0 16px;padding:32px 34px 26px;color:#16202a;font-family:"Cormorant Garamond",Georgia,serif;background-color:#eef4f8;background-image:radial-gradient(ellipse at 50% 0,rgba(143,216,255,.18),transparent 60%);border:3px solid #2a5a7a;border-radius:4px;box-shadow:0 0 0 6px #040a10,0 0 0 9px #2a5a7a,0 0 0 18px #eef4f8,0 0 0 21px #040a10,0 12px 40px rgba(0,0,0,.45)}
#neutrino h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#16202a;text-shadow:2px 2px 0 rgba(42,90,122,.35)}
#neutrino .eli5{background:#f6fafc;color:#16202a;background:#f6fafc;border:3px solid #040a10;border-radius:2px;box-shadow:inset 0 0 0 5px #eef4f8,inset 0 0 0 7px #2a5a7a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#neutrino .eli5 b{color:#040a10}
#neutrino .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#2a5a7a}
#neutrino .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#neutrino .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#neutrino a.s{display:block;text-decoration:none;color:#16202a;background:#f6fafc;border:3px solid #16202a;border-radius:6px;box-shadow:0 0 0 3px #040a10;transition:transform .15s}
#neutrino a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #040a10}
#neutrino a.s.vt{box-shadow:0 0 0 3px #040a10}
#neutrino a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #16202a;display:block;pointer-events:none;background:#040a10}
#neutrino a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#neutrino a.s small{display:block;color:#040a10;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#neutrino .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#16202a;padding:0 4px;border:1px solid #16202a}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='neutrino'; box.setAttribute('aria-label','Cellular Warfare XXXVI: the neutrino, six in, the Sun counted twice at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXXVI · The Neutrino</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · nothing was missing</p><div class="eli5"><b>Like you’re five:</b> The neutrino is a ghost particle: it has almost no mass, no electric charge, and it can fly through the whole Earth without touching anything. Sixty billion of them pass through your thumbnail every second. Six pages lead in: a letter about missing energy, the first catch beside a nuclear reactor, why catching one needs light-years of water, the Sun’s endless stream, a famous count that came up two-thirds short, and a tank in Japan that saw neutrinos change kind on their way through the Earth. The middle page is where the mystery was solved: counted two ways, nothing was missing. Six pages lead out: how heavy they must at least be, a supernova’s messengers, weighing one directly, the universe’s ceiling pressing down on the floor, which way up the masses go, and the big open question, whether the neutrino is its own antiparticle, marked AMBER. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#040a10'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('antimatter')||document.getElementById('hydrogen')||document.getElementById('gminus2'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_NEUTRINO={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+102 · 2026-12-09 · CELLULAR WARFARE XXXVI, THE NEUTRINO (appended; nothing above edited). From the pasted fix list, item 35.5. Form 6 | 1 | 6 + critic. Folder spheres/neutrino.
     in: neutron endpoint 782.3 keV (two-body would be a line); inverse beta threshold 1.8061 MeV (1956); mean free path 2.18e19 cm of water, about 23 ly at 4 MeV; solar flux 6.357e10 /cm2/s; Homestake 2.56 of 7.6 SNU, 33.7%; Super-K up/down asymmetry -0.296 +- 0.048 +- 0.01, 6.04 sigma;
     centre: SNO 2002 CC 1.76, NC 5.09, model 5.05 (x1e6 /cm2/s): NC/model 1.008, CC/NC 0.346;
     out: floors 0.0587 eV (normal) / 0.1007 eV (inverted); SN 1987A m < ~20 eV (10.6 s per 20 eV at 10 MeV); KATRIN 2025 m < 0.45 eV; DESI DR2 sum < 0.0642 eV (95%), 0.0055 above the floor; JUNO 59 days, ordering open; KamLAND-Zen T1/2 > 3.8e26 yr, m_bb < 28-122 meV (AMBER: Dirac or Majorana);
     Fix 35.1: reference gate runs every drawing 3 frames on a stub canvas before any write. Fix 35.2: --prev is required and the hub test asserts the section before the new one. Fix 35.3: add_KEY.py rendered from add_template.txt by make_add.py. Fix 35.4: snap.py captures at a fixed seeded frame.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-neutrino"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-neutrino">\n'+css+'\n</style>\n<script id="eris-neutrino-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "neutrino_2026_12_09": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-09 · Cellular Warfare XXXVI: the neutrino, form 6 | 1 | 6 + critic (nothing was missing)\n- in: Pauli’s missing energy, the reactor catch, light-years of water, the Sun’s flux, Homestake’s third, Super-K’s up and down; centre: SNO counted twice; out: the mass floors, SN 1987A, KATRIN, the cosmological ceiling, the ordering, Dirac or Majorana (AMBER).\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, the cumulative ledger; every probe reads a declared measurement.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
s=open('repo/index.html',encoding='utf-8').read(); k=s.rindex('</body>'); s=s[:k]+'<script id="eris-shelfindex-xxxvi">window.ERIS_SHELF_ADD&&ERIS_SHELF_ADD(\'neutrino\',\'XXXVI\');</script>\n'+s[k:]; open('repo/index.html','w',encoding='utf-8').write(s); print('shelf ok')
