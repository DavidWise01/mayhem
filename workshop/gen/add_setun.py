import json
S=json.load(open('setun.json'))
css=r'''#press{margin:28px 0 16px;padding:28px 30px 24px;color:#1b1b1b;font-family:Georgia,"Times New Roman",serif;background:#f3ecdc;box-shadow:inset 0 0 0 8px #f3ecdc,inset 0 0 0 11px #1b1b1b,inset 0 0 0 14px #f3ecdc,inset 0 0 0 15px #c8312b,0 10px 26px rgba(0,0,0,.3)}
#press h2{margin:0 0 8px;font:900 42px/1 "Rockwell","Clarendon",Georgia,serif;color:#1b1b1b}#press h2 span{color:#c8312b}
#press .eli5{background:#fffaf0;border:3px solid #1b1b1b;outline:2px solid #c8312b;outline-offset:3px;padding:14px 18px;margin:14px 0 18px;font-size:15px;line-height:1.55}#press .eli5 b{color:#c8312b}
#press .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#press .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#press a.s{display:block;text-decoration:none;color:#1b1b1b;background:#fffaf0;border:2px solid #1b1b1b;box-shadow:4px 4px 0 #c8312b;transition:transform .15s}
#press a.s:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 #25408f}
#press a.s.vt{box-shadow:4px 4px 0 #25408f}
#press a.s iframe{width:100%;height:100px;border:0;border-bottom:2px solid #1b1b1b;display:block;pointer-events:none;background:#f3ecdc}
#press a.s div{padding:4px 8px;font:700 11px/1.3 Georgia,serif}#press a.s small{display:block;color:#c8312b;font:700 10px "Courier New",monospace;letter-spacing:.2em}
#press .t{font:700 9px "Courier New",monospace;background:#cfe3b8;color:#1b1b1b;padding:0 4px;border:1px solid #1b1b1b}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='press'; box.setAttribute('aria-label','Setun: thirteen letterpress sheets on balanced ternary and the Soviet ternary computer, plus the trit war and the ledger');
  box.innerHTML='<h2>Сетунь · <span>Setun</span></h2><div class="eli5"><b>Like you\\'re five:</b> almost every computer counts with two digits, 0 and 1. But in 1958, at Moscow University, a team led by Nikolai Brusentsov built one that counted with three: minus, zero and plus. They called it Setun, after a little river. With three digits, negative numbers need no minus sign, chopping off digits rounds perfectly, and maths gets neater. These thirteen sheets, printed like old posters with wooden letters, each show one trick and check their own maths. Sheet 14 plays rock-paper-scissors with three kinds of creature, then re-checks every page this world has ever built.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SHEET '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const anchor=document.getElementById('dots')||document.getElementById('batik')||document.getElementById('vapor'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#f6f1e7'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  window.ERIS_SETUN={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+27 · 2026-12-04 · SETUN (appended; nothing above edited). Style drawn at random: LETTERPRESS.
     Asked: "next, but russian ternary" (read as Setun, Moscow State University 1958, balanced ternary).
     01 unique spelling (-100,000..100,000), 02 negation = flip trits, 03 truncation = rounding, 04 radix economy (e, 3),
     05 the trit adder, 06 sign-free multiplication, 07 the 18-trit word (+-193,710,244), 08 three-valued logic,
     09 ternary Gray code, 10 the twelve coins (fixed 3-trit codes, 24 cases distinct), 11 comparison by leading trit,
     12 5 trits per byte (99.1%), 13 two ways to write a half; 14 the trit war (cyclic dominance: grid coexists 3/3,
     same 900 mixed lose a species 3/3), a blind colony rejected, and the CUMULATIVE LEDGER, now +306 re-proved,
     -231 faults caught, 0 unresolved (42 s in Chrome). My first trit-war check compared unequal populations and
     missed its fault; fixed. Real Chrome: every page LIT twice, 0 script errors.
     =================================================================================================== -->
'''
s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-setun"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-setun">\n'+css+'\n</style>\n<script id="eris-setun-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "setun_2026_12_04": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-04 · Setun, balanced ternary (letterpress)\n- 13 pages on balanced ternary and the Setun computer plus one (01–14), each with a generated letterpress broadside; page 14 carries the cumulative ledger (306 claims, 231 planted faults, 0 unresolved) (MODEL), a foraging colony (emergence proved on load, LIT) and a self-checking subject.\n'+''.join(f"- [{o['name']}]({o['path']}): {o['blurb']}\n" for o in S)
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
