import json
S=json.load(open('mutiny.json'))
css=r'''#mutiny{margin:28px 0 16px;padding:32px 34px 26px;color:#2a1a0e;font-family:"Cormorant Garamond",Georgia,serif;background-color:#e9e1c6;background-image:radial-gradient(ellipse at 50% 0,rgba(240,198,74,.18),transparent 60%);border:3px solid #b5321a;border-radius:4px;box-shadow:0 0 0 6px #0b3a33,0 0 0 9px #b5321a,0 0 0 18px #e9e1c6,0 0 0 21px #0b3a33,0 12px 40px rgba(0,0,0,.45)}
#mutiny h2{margin:0 0 10px;text-align:center;font:700 46px/1.05 "Cinzel","Trajan Pro",Georgia,serif;color:#2a1a0e;text-shadow:2px 2px 0 rgba(181,50,26,.35)}
#mutiny .eli5{background:#fffaf0;color:#2a1a0e;background:#fffaf0;border:3px solid #0b3a33;border-radius:2px;box-shadow:inset 0 0 0 5px #e9e1c6,inset 0 0 0 7px #b5321a;padding:14px 18px;margin:14px 0 18px;font-size:17px;line-height:1.55}#mutiny .eli5 b{color:#0b3a33}
#mutiny .sub{text-align:center;margin:-4px 0 8px;font:700 13px "Cinzel",Georgia,serif;letter-spacing:.25em;text-transform:uppercase;color:#b5321a}
#mutiny .rg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}
@media(max-width:1000px){#mutiny .rg{grid-template-columns:repeat(3,minmax(0,1fr))}}
#mutiny a.s{display:block;text-decoration:none;color:#2a1a0e;background:#fffaf0;border:3px solid #2a1a0e;border-radius:6px;box-shadow:0 0 0 3px #0b3a33;transition:transform .15s}
#mutiny a.s:hover{transform:translateY(-2px);box-shadow:0 0 0 3px #0b3a33}
#mutiny a.s.vt{box-shadow:0 0 0 3px #0b3a33}
#mutiny a.s iframe{width:100%;height:100px;border:0;border-bottom:3px solid #2a1a0e;display:block;pointer-events:none;background:#0b3a33}
#mutiny a.s div{padding:4px 8px;font:700 12px/1.3 "Cormorant Garamond",Georgia,serif}#mutiny a.s small{display:block;color:#0b3a33;font:700 10px ui-monospace,monospace;letter-spacing:.2em}
#mutiny .t{font:700 9px ui-monospace,monospace;background:#c9f2c7;color:#2a1a0e;padding:0 4px;border:1px solid #2a1a0e}'''
js='''(function(){
  'use strict'; if(/[?&]thumb=1/.test(location.search)) return;
  const S='''+json.dumps(S,ensure_ascii=False)+''';
  const box=document.createElement('section'); box.id='mutiny'; box.setAttribute('aria-label','Mutiny, 1977 to 1994: thirteen machines and ideas of the PC revolution, plus small-world networks and the ledger');
    box.innerHTML='<h2>Mutiny · 1977 → 1994</h2><p class="sub">the machines of the PC revolution · green phosphor and beige plastic</p><div class="eli5"><b>Like you\\'re five:</b> When computers first came into homes and offices, clever people had to solve lots of puzzles to make them work. You will meet a secret instruction that made a chip count forever, one memory box with 4,096 names, a colour screen that only had room for four colours, a memory chip whose numbers must add up to zero, a grid of boxes that must be worked out in the right order, a way to squeeze messages smaller, a fingerprint that catches crackles on a phone line, an hour to send one floppy disk, a disk cut like a pizza, a trick for drawing far-away players, chat servers joined like a tree, chips that doubled every two years, and a search engine that knows rare words matter. Page 14 shows how a few long-distance links make a big world small.</div><div class="rg"></div>';
  const grid=box.querySelector('.rg');
  for(const s of S){ const a=document.createElement('a'); a.className='s'+(s.n==='14'?' vt':''); a.href=s.path; a.innerHTML='<iframe loading="lazy" tabindex="-1"></iframe><div><small></small><span class="t">LIT ×2</span> <b></b></div>';
    const f=a.querySelector('iframe'); f.dataset.src=s.path+'?thumb=1'; f.title=s.name+' live page'; a.querySelector('small').textContent='SLOT '+s.n; a.querySelector('b').textContent=s.name; a.title=s.blurb; grid.append(a); }
  const io=new IntersectionObserver(es=>es.forEach(e=>{ const a=e.target, f=a._f, ph=a._ph; if(e.isIntersecting){ if(!f.isConnected){ ph.replaceWith(f); f.src=f.dataset.src; } } else if(f.isConnected){ f.replaceWith(ph); } }),{rootMargin:'300px'});
  grid.querySelectorAll('a.s').forEach(a=>{ const f=a.querySelector('iframe'), ph=document.createElement('i'); ph.className='fslot'; ph.style.height='100px'; ph.style.background='#0b3a33'; a._f=f; a._ph=ph; f.replaceWith(ph); io.observe(a); });
  const anchor=document.getElementById('halfsteps8')||document.getElementById('halfsteps7')||document.getElementById('halfsteps6'); if(!anchor) return; anchor.parentElement.insertBefore(box,anchor.nextSibling);
  window.ERIS_MUTINY={count:S.length};
})();'''
head='''<!-- ===================================================================================================
     v0+62 · 2026-12-05 · MUTINY, 1977 - 1994 (appended; nothing above edited). Asked for as "add mutiny pages please". Style: green-phosphor CRT and beige 1980s cases; a 1975-1996 ruler.
     Flags: the name nods to the company in a TV drama about the PC industry; these pages are about the real machines and ideas of that period, with no characters, quotes or logos.
     1977 HCF opcode (65,536 addresses, 65.5 ms), 1981 8088 segments (4,096 aliases), 1981 CGA (16,000 of 16,384 bytes), 1982 ROM checksum (sum 0 mod 256), 1983 spreadsheet order (C1 238), 1984 LZW (191 codes, 45%), 1984 XMODEM-CRC (0 vs 42 missed),
     1985 1200 baud (51.2 min a floppy), 1986 floppy (1,440 KiB), 1987 dead reckoning (0.078 vs 1.25), 1988 IRC tree (11 links), 1989 transistors (doubling 1.86 yr), 1994 TF-IDF;
     14 small world (17.1 -> 5.2 hops, clustering 86% kept) vs the ring, a blind colony rejected, and the CUMULATIVE LEDGER, now +754 re-proved, -711 faults caught, 0 unresolved (Chrome). Real Chrome: every page LIT.
     =================================================================================================== -->
'''














s=open('repo/index.html',encoding='utf-8').read(); assert 'id="eris-mutiny"' not in s
k=s.rindex('</body>'); s=s[:k]+head+'<style id="eris-mutiny">\n'+css+'\n</style>\n<script id="eris-mutiny-js">\n'+js+'\n</script>\n'+s[k:]
open('repo/index.html','w',encoding='utf-8').write(s)
m=open('repo/mayhem.json',encoding='utf-8').read(); i=m.rindex('}')
m=m[:i].rstrip()+', "mutiny_2026_12_05": '+json.dumps([{k:o[k] for k in ('n','name','path','seal','claim')} for o in S],ensure_ascii=False)+'\n}'
json.loads(m); open('repo/mayhem.json','w',encoding='utf-8').write(m)
L='\n## 2026-12-05 · Mutiny, 1977-1994 (green-phosphor CRT, beige cases)\n- 13 canvases on the real machines of the PC revolution: the HCF opcode, 8088 segments, CGA memory, the ROM checksum, spreadsheet recalculation, LZW, XMODEM-CRC, the 1200-baud modem, floppy geometry, dead reckoning, IRC, transistor doubling, TF-IDF search. Page 14: small-world networks; cumulative ledger 754/711/0.\n'
open('repo/llms.txt','a',encoding='utf-8').write(L)
print('ok')
