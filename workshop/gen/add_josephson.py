import json
S=json.load(open('josephson.json'))
css=r'''#vapor{margin:28px 0 16px;padding:0 0 22px;color:#2b1055;font-family:"Helvetica Neue",Arial,sans-serif;background:linear-gradient(transparent 0 calc(100% - 1px),rgba(255,113,206,.5) calc(100% - 1px)) 0 0/100% 36px,linear-gradient(90deg,transparent 0 calc(100% - 1px),rgba(255,113,206,.5) calc(100% - 1px)) 0 0/36px 100%,linear-gradient(180deg,#ff71ce,#b967ff 50%,#01cdfe);border:2px solid #fff;outline:2px solid #2b1055;box-shadow:10px 10px 0 rgba(43,16,85,.5)}
#vapor::before{content:"josephson.exe      _  □  ×";display:block;padding:6px 12px;margin-bottom:18px;font:700 13px "Helvetica Neue",Arial,sans-serif;letter-spacing:.08em;color:#fff;background:linear-gradient(90deg,#2b1055,#b967ff 60%,#ff71ce);white-space:pre}
#vapor>*{margin-left:24px;margin-right:24px}
#vapor h2{margin-top:0;margin-bottom:10px;font:italic 900 44px/1 "Helvetica Neue",Arial,sans-serif;letter-spacing:.04em;background:linear-gradient(180deg,#01cdfe,#fff 46%,#ff71ce 54%,#b967ff);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(3px 3px 0 #2b1055)}
#vapor .eli5{background:#fff;border:2px solid #2b1055;box-shadow:6px 6px 0 #ff71ce;padding:12px 16px;margin-bottom:16px;font-size:15px;line-height:1.55}#vapor .eli5 b{color:#b967ff}
#vapor .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#vapor .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#vapor a.s{display:block;text-decoration:none;color:#2b1055;background:#f8f2ff;border:2px solid #2b1055;box-shadow:4px 4px 0 #01cdfe;transition:transform .15s}
#vapor a.s:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 #ff71ce}
#vapor a.s.vt{box-shadow:4px 4px 0 #05ffa1}
#vapor a.s iframe{width:100%;height:100px;border:0;border-bottom:2px solid #2b1055;display:block;pointer-events:none;background:#2b1055}
#vapor a.s div{padding:4px 8px;font:700 11px/1.3 "Helvetica Neue",Arial,sans-serif}#vapor a.s small{display:block;color:#b967ff;font-size:10px;letter-spacing:.2em}
#vapor .t{font:700 9px Arial,sans-serif;background:#05ffa1;color:#2b1055;padding:0 4px;border:1px solid #2b1055}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='vapor'; box.setAttribute('aria-label','Josephson.exe: thirteen vaporwave tracks on the Josephson effect, plus one');
  box.innerHTML='<h2>ＪＯＳＥＰＨＳＯＮ</h2><div class="eli5"><b>Like you\\'re five:</b> in 1962 a 22-year-old student named Brian Josephson predicted that electricity can flow through a wall between two super-cold metals with no push at all, steered by a hidden angle. That one idea gave us the world\\'s definition of the volt, magnet detectors that feel your brain working, super-fast computer chips and the qubits inside quantum computers. These thirteen pages, painted like an endless 1980s sunset, each show one piece and check its own maths. On every sunset, tiny creatures find the black palm trees and build roads. Page 14 re-checks all thirteen, then lets magnetic whirlpools arrange themselves into a perfect honeycomb.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='TRACK '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('neon')||document.getElementById('pixel')||document.getElementById('memphis'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#f6f1e7'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_JOSEPHSON={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+24 · 2026-12-04 · JOSEPHSON.EXE (appended; nothing above edited). Style drawn at random: VAPORWAVE.
     Asked: "do josephson now" (read as the 13 + 1 format). 01 dc effect I = Ic sin(phi), 02 ac effect K_J = 483597.8484 GHz/V
     (exact SI), 03 RSJ I-V sqrt(I^2 - Ic^2), 04 Shapiro steps / the volt, 05 plasma frequency (1 - i^2)^(1/4), 06 hysteresis
     (retrap 0.38 vs 4/(pi sqrt 10) = 0.40), 07 SQUID 2|cos(pi Phi/Phi0)|, 08 Fraunhofer sinc, 09 the fluxon (energy 8,
     8/sqrt(1-u^2)), 10 the transmon (E01 18.94 EC, anharmonicity -1.15 EC), 11 BCS gap 1.7645 kTc, I_cR_n(Nb) 2.21 mV,
     12 Josephson inductance 329.1 pH at 1 uA, 13 single flux quanta (whole 2pi slips only); 14 the Abrikosov vortex
     lattice (about 80% sixfold vs 2% without repulsion), a blind colony rejected. 15 planted faults, 15 caught.
     Real Chrome: every page LIT twice, 0 script errors.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-josephson"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-josephson">\n'+css+'\n</style>\n<script id="eris-josephson-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "josephson_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Josephson.exe (vaporwave)\n- 13 pages on the Josephson effect plus one (01–14), each with a generated vaporwave sunset (MODEL), a foraging colony (emergence proved on load, LIT) and a self-checking subject.\n'+''.join(f"- [{o['name']}]({o['path']}): {o['blurb']}\n" for o in S)
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
