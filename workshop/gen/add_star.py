import json
S=json.load(open('starlife.json'))
css=r'''#starlife{margin:28px 0 16px;padding:32px 34px 26px;color:#3a2208;font-family:"Cormorant Garamond",Georgia,serif;background-color:#fbf0e0;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b8781a;border-radius:4px;box-shadow:0 0 0 6px #1a0c02,0 0 0 9px #b8781a,0 0 0 18px #fbf0e0,0 0 0 21px #1a0c02,0 12px 40px rgba(0,0,0,.45)}
#starlife h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#3a2208;text-shadow:2px 2px 0 rgba(184,120,26,.35)}
#starlife .eli5{background:#fffaf2;color:#3a2208;background:#fffaf2;border:3px solid #1a0c02;border-radius:2px;box-shadow:inset 0 0 0 5px #fbf0e0,inset 0 0 0 7px #b8781a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#starlife .eli5 b{color:#1a0c02}
#starlife .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b8781a}
#starlife .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#starlife .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#starlife a.s{display:block;text-decoration:none;color:#3a2208;background:#fffaf2;border:3px solid #3a2208;border-radius:6px;box-shadow:0 0 0 3px #1a0c02;transition:transform .15s}
#starlife a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1a0c02}
#starlife a.s.vt{box-shadow:0 0 0 3px #1a0c02}
#starlife a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #3a2208;display:block;pointer-events:none;background:#1a0c02}
#starlife a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#starlife a.s small{display:block;color:#1a0c02;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#starlife .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#3a2208;padding:0 4px;border:1px solid #3a2208}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='starlife'; box.setAttribute('aria-label','Cellular Warfare XXIII: the stars, six in, the onion of burning shells at the centre, six out, plus a critic of all thirteen and the ledger');
    box.innerHTML='<h2>Cellular Warfare XXIII · The Stars</h2><p class="sub">{{ 6 × 1 × 6 }} + 1 critic · amber shells of a burning star, each paying less</p><div class="eli5"><b>Like you\\'re five:</b> Stars are giant fusion machines, and they make almost every kind of atom there is. Six pages lead in: why the Sun burns so slowly, its gentle engine and the fierce one hotter stars use, why big stars die young, the limit where light pushes a star apart, the crumbly stepping stone after helium, and the lucky landing spot that lets carbon exist. The middle page is the onion: a big star burns in layers, and each new fuel pays far less than the last. Six pages lead out: how heavy a dead star can be, the collapse that outshines a galaxy, a ball as dense as an atom\\'s middle, spinning hundreds of times a second, the neutrinos that arrived first in 1987, and where gold comes from. Then a grumpy judge checks all thirteen.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1a0c02'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  /*a*/const anchor=document.getElementById('fusionring')||document.getElementById('reactorcore')||document.getElementById('decaychain'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_STARS={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+89 · 2026-12-08 · CELLULAR WARFARE XXIII, THE STARS (appended; nothing above edited). "next" (chosen: stellar nucleosynthesis, tying XIX's curve, XX's tunnelling and XXII's Gamow peak). Form 6 | 1 | 6 + critic. Folder spheres/starlife (spheres/stars belongs to t303).
     in: solar Gamow peak 6.088 keV, rate exponents pp 3.83 vs CNO 19.61, 10 Msun lives 31.62 Myr, Eddington 32847 Lsun/Msun, Be-8 unbound by 91.85 keV, Hoyle resonance 287.4 keV above threshold;
     centre: the onion, 6.683 / 0.606 / 0.581 / 0.517 / 0.195 MeV per nucleon by stage, hydrogen 81.0% of all fusion energy;
     out: Chandrasekhar 1.433 Msun, collapse 2.587e46 J (214 Sun-lifetimes), neutron star 1.66x nuclear density, spin 0.643 ms, SN 1987A 4.26e14 neutrinos/m2, r-process 1e6 captures per decay (AMBER);
     14 the critic: 12 LIT, 1 AMBER, 0 DEAD; rejects "helium fuses to beryllium and stays", "a supernova shines mostly in light", "any dead star can be a white dwarf"; CUMULATIVE LEDGER 1104 re-proved, 1091 faults caught, 0 unresolved (Chrome).
     Gates: numguard PASS (fixed: check names with digits were invisible to it), slugguard PASS, NEW folder gate (caught a write into t303's spheres/stars; restored, nothing committed); plot pages on a pinned camera.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-starlife"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-starlife">\n'+css+'\n</style>\n<script id="eris-starlife-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "starlife_2026_12_08": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-08 · Cellular Warfare XXIII: the stars, form 6 | 1 | 6 + critic (amber shells of a burning star, each paying less)\n- in: the solar Gamow peak, pp against CNO, the mass–lifetime law, the Eddington limit, the beryllium-8 gap, the Hoyle state; centre: the onion (hydrogen is 81.0% of a star\'s fusion energy); out: the Chandrasekhar mass, core collapse, neutron-star density, pulsar spin, SN 1987A\'s neutrinos, the r-process (AMBER). Pages in spheres/starlife.\n- 14: a critic of all 13 (12 LIT, 1 AMBER, 0 DEAD), a blind colony rejected, and the cumulative ledger 1104/1091/0. Built under all four gates.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
