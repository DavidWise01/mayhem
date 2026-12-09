import json
S=json.load(open('noble.json'))
css=r'''#noblegases{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#efe6fb;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #241052,0 0 0 9px #b5321a,0 0 0 18px #efe6fb,0 0 0 21px #241052,0 12px 40px rgba(0,0,0,.45)}
#noblegases h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#noblegases .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #241052;border-radius:2px;box-shadow:inset 0 0 0 5px #efe6fb,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#noblegases .eli5 b{color:#241052}
#noblegases .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#noblegases .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#noblegases .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#noblegases a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #241052;transition:transform .15s}
#noblegases a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #241052}
#noblegases a.s.vt{box-shadow:0 0 0 3px #241052}
#noblegases a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#241052}
#noblegases a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#noblegases a.s small{display:block;color:#241052;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#noblegases .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='noblegases'; box.setAttribute('aria-label','Eternals II: the seven noble gases and the element before each, plus argon condensing and the ledger');
    box.innerHTML='<h2>Eternals II · the noble gases</h2><p class="sub">and the element one place before each · discharge glow and mineral crystal</p><div class="eli5"><b>Like you\\'re five:</b> The noble gases are the proudest elements: their electron shells are completely full, so they almost never join with anything. Most of them last forever, but two do not: radon fades in days and oganesson in less than a thousandth of a second. Next to each one lives the element just before it, one electron short and desperate to grab one. You will meet a balloon gas that leaks into space, the glow of a neon sign, a clock inside rocks, a colour that once was the metre, a gentle space engine, a gas kept alive by its parent, the shell that 118 electrons close, the radio whisper of hydrogen, the grabbiest element, a 9 : 6 : 1 fingerprint, a liquid that breathes, two clocks in one dose, and the rarest element on Earth. Page 14 shows argon atoms huddling into a droplet by themselves.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#241052'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  const anchor=document.getElementById('eternals')||document.getElementById('mutiny')||document.getElementById('halfsteps8'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_NOBLE={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+65 · 2026-12-05 · ETERNALS II, THE NOBLE GASES AND THE ELEMENT BEFORE EACH (appended; nothing above edited). As meant: "noble gases that are eternal, pre noble gases".
     Flags: "eternal" read as primordial or stable; radon (3.82 d) and oganesson (~0.7 ms) are not, and their pages say so; "pre" read as the element one place before each noble gas (H, F, Cl, Br, I, At; tennessine left out).
     He lift 1.038 kg/m3 and leakage, Ne Paschen minimum 314 V at 3.14, Ar K-Ar clock (1.000000 Gyr back), Kr metre 605.7802 nm, Xe thruster 47.0 km/s, Rn equilibrium 99.6% at 30 d, Og closures 2,10,18,36,54,86,118,
     H 21 cm (1421.2 MHz by formula), F chi 3.88, Cl 35.453 and 9.8:6.3:1, Br vapour 0.292 atm, I-131 effective 7.29 d, At well under 1 g in the crust;
     14 argon condenses (Lennard-Jones, 54% in one droplet) vs repulsion only (16%), a blind colony rejected, and the CUMULATIVE LEDGER, now +782 re-proved, -741 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-noble"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-noble">\n'+css+'\n</style>\n<script id="eris-noble-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "noble_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Eternals II: the noble gases and the element before each (discharge glow, mineral crystal)\n- 13 canvases: helium lift, neon breakdown, argon dating, the krypton metre, the xenon ion engine, radon equilibrium (not eternal), oganesson shell closure (not eternal), hydrogen 21 cm, fluorine electronegativity, chlorine isotopes, bromine vapour, iodine-131, astatine rarity. Page 14: argon condensing (Lennard-Jones); cumulative ledger 782/741/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
