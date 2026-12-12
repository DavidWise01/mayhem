import json, os, datetime

# ---- inputs -------------------------------------------------------------
S = json.load(open('workshop/gen/first-principles.json', encoding='utf-8'))
BATCH = 'first-principles_2026_12_12'
BLOCK_ID = 'eris-firstprinciples'
ROMAN = 'XLII'
ANCHOR_CHAIN = ("document.getElementById('spaceweather')||document.getElementById('cosmicrays')"
                "||document.getElementById('darkenergy')||document.getElementById('neutrino')")

# ---- css ---------------------------------------------------------------
css = r'''#firstprinciples{margin:28px 0 16px;padding:32px 34px 26px;color:#241a10;font-family:"Cormorant Garamond",Georgia,serif;background:linear-gradient(180deg,#f8eed2,#efdfb6);border:3px solid #241a10;outline:6px solid #d4a52a;outline-offset:4px;box-shadow:0 0 0 16px #1f7a4a,0 0 0 20px #d4a52a,0 12px 40px rgba(0,0,0,.4)}
#firstprinciples h2{margin:0 0 10px;text-align:center;font:400 40px/1.05 "Uncial Antiqua","Cormorant Garamond",Georgia,serif;color:#1f3fa0;text-shadow:2px 2px 0 #d4a52a}
#firstprinciples .eli5{background:#fffaf0;color:#241a10;border:3px solid #241a10;box-shadow:inset 0 0 0 5px #f8eed2,inset 0 0 0 8px #d4a52a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}
#firstprinciples .eli5 b{color:#a3262a}
#firstprinciples .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#firstprinciples .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#firstprinciples a.s{display:block;text-decoration:none;color:#241a10;background:#fffaf0;border:3px solid #241a10;border-radius:6px;box-shadow:0 0 0 3px #1f7a4a;transition:transform .15s}
#firstprinciples a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #1f7a4a}
#firstprinciples a.s.vt{box-shadow:0 0 0 3px #1f7a4a}
#firstprinciples a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #241a10;display:block;pointer-events:none;background:#1f7a4a}
#firstprinciples a.s div{padding:4px 8px;font:700 12px/1.3 "Uncial Antiqua",Georgia,serif}
#firstprinciples a.s small{display:block;color:#1f3fa0;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#firstprinciples .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#241a10;padding:0 4px;border:1px solid #241a10}'''

# ---- js ----------------------------------------------------------------
js = """(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S=%s;
  const box=document.createElement('section'); box.id='firstprinciples'; box.setAttribute('aria-label','First-principles derivation shelf: fourteen pages that derive a result from its governing law before showing a numeric check, with the structural notation {{ brace {n} [[ box [n] (( torroid (n) )) ]] }} on each');
    box.innerHTML='<h2>(( First Principles )) · derivation sheets</h2><div class="eli5"><b>Like you\\'re five:</b> each of these fourteen pages starts from the governing law — the equation or rule that is true — derives the result step by step, then runs a numeric check that must pass on load. The structural mark on every page is {{ brace {n} [[ box [n] (( torroid (n) )) ]] }} with n the page number. The fourteen: Rayleigh inflection, torroidal curvature and its 0−0 pinning, Casimirs of 2D Euler, the Clausius–Clapeyron ice line, Kelvin circulation, torroidal divergence in scale factors, ice IX, Kelvin\\'s vortex polygon, the 0−0 pinning, the torroidal energy budget, Reynolds from first principles, Kelvin-wave dispersion, the torroidal winding invariant, and a synthesis that checks all four ideas together.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=%s; if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#1f7a4a'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_FIRSTPRINCIPLES={count:S.length};
})();""" % (json.dumps(S, ensure_ascii=False), ANCHOR_CHAIN)

head = """<!-- ===================================================================================================
     v0+42 · 2026-12-12 · FIRST PRINCIPLES DERIVATION SHELF (appended; nothing above edited). Block id checked unique.
     Fourteen derivation sheets, each deriving a result from its governing law then proving it with a numeric check() recomputed on load:
     01 Rayleigh inflection criterion (sin y: 2 inflections; e^y: 0) · 02 torroidal curvature K=cos v/(r(R+r cos v)), pinned 0 at v=pi/2,3pi/2 (+0.25 outer / -0.5 inner)
     03 Casimirs of 2D Euler via the conservative form (total and int w divForm(w) ~ 0) · 04 Clausius-Clapeyron on the ice line (dP/dT<0, dV<0)
     05 Kelvin circulation (point vortex: Gamma invariant at r=.1/.5/2.0) · 06 torroidal divergence in scale factors (max|div| ~ 1e-10)
     07 ice IX generic Clapeyron sign rule · 08 Kelvin's vortex polygon (N=3,4,6,8 all = 2 pi) · 09 torroidal pinning at 0-0 (zero at v=0 only)
     10 torroidal viscous energy budget · 11 Reynolds from first principles (Re=UL/nu, viscous/advective = 1/Re)
     12 Kelvin-wave dispersion (omega^2=gk+(T/rho)k^3, both limits + k_min) · 13 torroidal winding invariant ((2,1),(1,0) integers, preserved)
     14 synthesis: divergence-free + winding (2,1) + 0-0 pinning + Casimir rate all zero.
     Every page carries the structural notation {{ brace {n} [[ box [n] (( torroid (n) )) ]] }} with n the page number. Real Chrome: every page LIT.
     =================================================================================================== -->"""

# ---- inject into index.html -------------------------------------------
idx = open('index.html', encoding='utf-8').read()
assert 'id="%s"' % BLOCK_ID not in idx, "block id already present!"
k = idx.rindex('</body>')
idx = idx[:k] + head + '<style id="%s">\n%s\n</style>\n<script id="%s-js">\n%s\n</script>\n' % (BLOCK_ID, css, BLOCK_ID, js) + idx[k:]
open('index.html', 'w', encoding='utf-8').write(idx)
print('index.html: injected block', BLOCK_ID)

# ---- append to mayhem.json ---------------------------------------------
m = open('mayhem.json', encoding='utf-8').read()
i = m.rindex('}')
entries = [{k: o[k] for k in ('n','name','path','seal','claim','blurb')} for o in S]
m = m[:i].rstrip() + ', "%s": ' % BATCH + json.dumps(entries, ensure_ascii=False) + '\n}'
json.loads(m)  # validate
open('mayhem.json', 'w', encoding='utf-8').write(m)
print('mayhem.json: appended key', BATCH, '(', len(entries), 'entries )')

# ---- append to llms.txt -------------------------------------------------
L = ("\n## 2026-12-12 · First-principles derivation shelf (cream paper, ink, serif)\n"
     "- Fourteen pages that derive a result from its governing law before showing a numeric check(), each carrying the structural notation "
     "{{ brace {n} [[ box [n] (( torroid (n) )) ]] }} with n the page number: 01 Rayleigh inflection criterion; 02 torroidal curvature "
     "K=cos v/(r(R+r cos v)) with the 0-0 pinning on the top/bottom circles; 03 Casimirs of 2D Euler via the conservative form; "
     "04 Clausius-Clapeyron on the ice line (negative slope, dV<0); 05 Kelvin circulation for a point vortex; 06 torroidal divergence in "
     "scale factors h_u=R+r cos v, h_v=r; 07 ice IX generic Clapeyron sign rule; 08 Kelvin's vortex polygon (any enclosing shape = Gamma); "
     "09 torroidal invariant pinned to 0-0 at the elliptical, zeros at v=0; 10 torroidal viscous energy budget dE=-nu*int|grad u|^2 dt; "
     "11 Reynolds number derived as UL/nu from the non-dimensionalized Navier-Stokes; 12 Kelvin-wave dispersion omega^2=gk+(T/rho)k^3 "
     "with both limits and k_min; 13 torroidal winding invariant (m,n) integers preserved under deformation; 14 a synthesis checking "
     "divergence-free + winding (2,1) + 0-0 pinning + a vanishing Casimir rate. Real Chrome: every page LIT; seals are SHA-256(NAME|SLUG|BLURB).\n")
open('llms.txt', 'a', encoding='utf-8').write(L)
print('llms.txt: appended derivation-shelf block')