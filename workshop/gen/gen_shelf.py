# gen_shelf.py · v0+90 (fix 23.1): ONE generator with arguments, replacing find-and-replace clones.
# It renders the frozen template gen_star.py with an exact replacement list, then refuses to run if any
# template-shelf name survives (the stale-name class that cost three shelves: json path, slug-gate shelf, folder).
# usage: python3 gen_shelf.py KEY FOLDER LIB LIBVAR PAGES TEST ROMAN "TITLE" "SHORT" "MATERIAL"
import sys, os
if len(sys.argv)!=11: sys.exit(__doc__ if __doc__ else 'usage: gen_shelf.py KEY FOLDER LIB LIBVAR PAGES TEST ROMAN TITLE SHORT MATERIAL')
KEY,FOLDER,LIB,LIBVAR,PAGES,TEST,ROMAN,TITLE,SHORT,MAT=sys.argv[1:]
_q=lambda v: v.replace('\\','\\\\').replace("'","\\'")  # v0+93: free text goes into quoted Python strings; escape it (an apostrophe broke shelf XXVII)
TITLE,SHORT,MAT=_q(TITLE),_q(SHORT),_q(MAT)
import re as _re0  # v0+91 (fix 24.2): page code must never redeclare the house colours A or B
_pg=open('/home/claude/mayhem/'+PAGES,encoding='utf-8').read(); _pg=_pg[_pg.find("sp(n='01'"):]
_hit=_re0.findall(r"(?:\b(?:const|let|var)\s+(?:A|B)\s*=|\b(?:const|let|var)\s[^;]*?,\s*(?:A|B)\s*=(?![=>])|\(\[\s*(?:A|B)\s*,|,\s*(?:A|B)\s*\]\s*\)\s*=>)",_pg)  # v0+93: also inside comma lists (const m=..., A=...)
if _hit: sys.exit('HOUSE-NAME GATE FAILED: page code redeclares A or B: '+', '.join(_hit[:3]))
print('HOUSE-NAME GATE: PASS')
_wg=__import__('subprocess').run(['python3','/home/claude/mayhem/wrap_gate.py','/home/claude/mayhem/'+PAGES],capture_output=True,text=True)  # fix 40.3
print((_wg.stdout+_wg.stderr).strip()[:300])
if _wg.returncode: sys.exit('WRAPPER GATE FAILED; nothing written')
_tg=['python3','/home/claude/mayhem/topic_gate.py','/home/claude/mayhem/'+PAGES]+(['--revisit','/home/claude/mayhem/'+os.environ['TOPIC_REVISIT']] if os.environ.get('TOPIC_REVISIT') else [])
_tr=__import__('subprocess').run(_tg,capture_output=True,text=True); print('\n'.join(l[:160] for l in _tr.stdout.splitlines()[-2:]))
if _tr.returncode!=0: sys.exit('TOPIC GATE FAILED: more than 3 pages repeat a frozen shelf; nothing written (set TOPIC_REVISIT=OLD_pages.py to state a revisit)')  # v0+106, fix 38.1
import subprocess as _sp0  # v0+103 (observed 2026-12: a planted fault that did not fire was only caught later, at the ledger)
_tout=_sp0.run(['node','/home/claude/tests/'+TEST],capture_output=True,text=True,timeout=280).stdout
_miss=[l for l in _tout.splitlines() if l.startswith('MISSED')]
if _miss: sys.exit('FAULT GATE FAILED: '+str(len(_miss))+' planted fault(s) did not fire: '+'; '.join(m[7:60] for m in _miss[:3]))
print('FAULT GATE: PASS · '+next((l for l in _tout.splitlines() if 'planted faults caught' in l),'?'))
T=open('/home/claude/mayhem/gen_star.py',encoding='utf-8').read()
R=[('Cellular Warfare XXIII: the stars','Cellular Warfare '+ROMAN+': '+TITLE),
   ('Cellular Warfare XXIII, the stars','Cellular Warfare '+ROMAN+', '+TITLE),
   ("'star_pages.py','starlife'","'"+PAGES+"','"+FOLDER+"'"),
   ('/home/claude/mayhem/star_pages.py','/home/claude/mayhem/'+PAGES),
   ('dump_pages.py star_pages.py','dump_pages.py '+PAGES),
   ('numguard.js starlib.js','numguard.js '+LIB),
   ('tests/t_star.js star_blurbs.json','tests/'+TEST+' '+KEY+'_blurbs.json'),
   ("module.exports=STAR_LIB;","module.exports="+LIBVAR+";"),
   ("build('STAR_LIB','starlib.js')","build('"+LIBVAR+"','"+LIB+"')"),
   ('/home/claude/mayhem/starlib.js','/home/claude/mayhem/'+LIB),
   ('R=STAR_LIB','R='+LIBVAR),
   ('Stars __N__',SHORT+' __N__'),
   ('amber shells of a burning star, each paying less',MAT),
   ('/home/claude/mayhem/starlife.json','/home/claude/mayhem/'+FOLDER+'.json'),
   ('spheres/starlife','spheres/'+FOLDER)]
for a,b in R:
    if a not in T: sys.exit('TEMPLATE DRIFT: "'+a+'" not found in gen_star.py')
    T=T.replace(a,b)
if KEY!='star':
    stale=[w for w in ['star_pages','starlib','STAR_LIB','starlife','t_star','amber shells','Stars __N__','star_blurbs'] if w in T]
    import re as _rs
    if _rs.search(r'(?<![IVXLC])XXIII(?![IVXLC])',T): stale.append('XXIII')   # whole numeral only: XXXIII contains XXIII
    if stale: sys.exit('STALE NAMES SURVIVED: '+', '.join(stale))
import subprocess as _spF, json as _jsF  # v0+92 (fix 25.1): {F:checkX(args)} or {F:checkX(args)#k} in prose -> k-th number of that fault's real error message
def _fillF(S):
    pat=_re0.compile(r"\{F:(check[A-Za-z0-9]+\([^)]*\))(?:#(\d+)|:([A-Za-z_][A-Za-z_ ]*?))?\}"); jobs=sorted({m.group(1) for s in S for f in ('eli5','grown','blurb') for m in pat.finditer(s.get(f) or '')})
    if not jobs: return
    js="const R=require('/home/claude/mayhem/"+LIB+"'); const out={}; for(const e of "+_jsF.dumps(jobs)+"){ try{ eval('R.'+e); out[e]=null; }catch(er){ out[e]=er.message; } } console.log(JSON.stringify(out));"
    res=_jsF.loads(_spF.run(['node','-e',js],capture_output=True,text=True).stdout)
    for e,msg in res.items():
        if msg is None: sys.exit('FAULT PLACEHOLDER FAILED: '+e+' did not fault, so its prose value would be invented')
    def sub(m):
        if m.group(3):
            msg=res[m.group(1)]; fm=_re0.search(_re0.escape(m.group(3))+r"\s*[=:]?\s*(-?\d+(?:\.\d+)?(?:e[+-]?\d+)?)",msg)
            if not fm: sys.exit('FAULT PLACEHOLDER FAILED: '+m.group(1)+' has no number labelled "'+m.group(3)+'": '+msg)
            if float(fm.group(1))==0: sys.exit('FAULT PLACEHOLDER FAILED: '+m.group(1)+' field "'+m.group(3)+'" is zero at its printed precision: '+msg)
            return fm.group(1)
        nums=_re0.findall(r"-?\d+(?:\.\d+)?(?:e[+-]?\d+)?",res[m.group(1)]); k=int(m.group(2) or 1)
        msg=res[m.group(1)]
        if _re0.search(r'\bNaN\b|Infinity',msg): sys.exit('FAULT PLACEHOLDER FAILED: '+m.group(1)+' prints NaN or Infinity, no number to quote: '+msg)
        if len(nums)<k: sys.exit('FAULT PLACEHOLDER FAILED: '+m.group(1)+' message has no number #'+str(k)+': '+msg)
        if float(nums[k-1])==0: sys.exit('FAULT PLACEHOLDER FAILED: '+m.group(1)+' number #'+str(k)+' is zero at its printed precision ('+nums[k-1]+'); pick a fault whose value can be read: '+msg)
        return nums[k-1]
    n=0
    for s in S:
        for f in ('eli5','grown','blurb'):
            if s.get(f): s[f],c=pat.subn(sub,s[f]); n+=c
    print('FAULT PLACEHOLDERS: '+str(n)+' filled from '+str(len(jobs))+' real fault messages')
print('GEN_SHELF: rendered for '+KEY+' → spheres/'+FOLDER)
_ex="exec(open('/home/claude/mayhem/"+PAGES+"',encoding='utf-8').read())"
if _ex not in T: sys.exit('TEMPLATE DRIFT: pages exec line not found')
T=T.replace(_ex,_ex+'\n_fillF(S)',1)
_rl='RUNNER = _e[_e.index(\'RUNNER = r"""\')+len(\'RUNNER = r"""\'):_e.index(\'"""\',_e.index(\'RUNNER = r"""\')+14)]'
if _rl not in T: sys.exit('TEMPLATE DRIFT: RUNNER line not found')
T=T.replace(_rl,_rl+'\n_OLDF="for(const [n,F] of FL) for(const [d,fn] of F){ let caught=false; try{ fn(); }catch(e){ caught=true; } postMessage({type:\'fault\',lib:n,d,caught}); }"\n_NEWF="const SEEN=new Map(); for(const [n,F] of FL) for(const [d,fn] of F){ const src=String(fn), shared=!/\\\\bN\\\\b/.test(src); let caught=false; if(shared&&SEEN.has(src)) caught=SEEN.get(src); else { try{ fn(); }catch(e){ caught=true; } if(shared) SEEN.set(src,caught); } postMessage({type:\'fault\',lib:n,d,caught}); } /* v0+92: a fault that never touches its own shelf\'s library (no N) is the same computation on every shelf: proved once per run, credited to each shelf that planted it */"\nassert _OLDF in RUNNER, \'RUNNER drift\'\nRUNNER=RUNNER.replace(_OLDF,_NEWF)\n',1)
_ng="_s.exit('NUMGUARD FAILED: a stated number does not come from code')  # v0+81 gate"
if _ng not in T: sys.exit('TEMPLATE DRIFT: numguard gate line not found')
T=T.replace(_ng,_ng+"\nif _o.system('node /home/claude/mayhem/probe_gate.js /home/claude/tests/"+TEST+"')!=0: _s.exit('PROBE GATE FAILED: a planted fault is a true statement')  # v0+95",1)
T=T.replace("_s.exit('PROBE GATE FAILED: a planted fault is a true statement')  # v0+95","_s.exit('PROBE GATE FAILED: a planted fault is a true statement')  # v0+95\nif _o.system('python3 /home/claude/mayhem/draw_dump.py /home/claude/mayhem/"+PAGES+" /tmp/_draw.json && node /home/claude/mayhem/arrow_gate.js /tmp/_draw.json')!=0: _s.exit('ARROW GATE FAILED: an ARROW direction is written as an end point')  # v0+97",1)
if 'ARROW GATE FAILED' not in T: sys.exit('TEMPLATE DRIFT: arrow gate not placed')
T=T.replace("_s.exit('ARROW GATE FAILED: an ARROW direction is written as an end point')  # v0+97","_s.exit('ARROW GATE FAILED: an ARROW direction is written as an end point')  # v0+97\nif _o.system('node /home/claude/mayhem/syntax_gate.js /tmp/_draw.json')!=0: _s.exit('SYNTAX GATE FAILED: a drawing does not parse; nothing written')  # v0+98",1)
if 'SYNTAX GATE FAILED' not in T: sys.exit('TEMPLATE DRIFT: syntax gate not placed')
T=T.replace("_s.exit('SYNTAX GATE FAILED: a drawing does not parse; nothing written')  # v0+98","_s.exit('SYNTAX GATE FAILED: a drawing does not parse; nothing written')  # v0+98\nif _o.system('python3 /home/claude/mayhem/gauss_gate.py /home/claude/mayhem/"+PAGES+"')!=0: _s.exit('GAUSS GATE FAILED: use GAUSS(x,w), not a hand-written exponential; nothing written')  # v0+99",1)
if 'GAUSS GATE FAILED' not in T: sys.exit('TEMPLATE DRIFT: gauss gate not placed')
T=T.replace("_s.exit('GAUSS GATE FAILED: use GAUSS(x,w), not a hand-written exponential; nothing written')  # v0+99","_s.exit('GAUSS GATE FAILED: use GAUSS(x,w), not a hand-written exponential; nothing written')  # v0+99\nif _o.system('node /home/claude/mayhem/ref_gate.js /tmp/_draw.json /home/claude/mayhem/"+LIB+"')!=0: _s.exit('REFERENCE GATE FAILED: a drawing throws on its first frames; nothing written')  # v0+102",1)
if 'REFERENCE GATE FAILED' not in T: sys.exit('TEMPLATE DRIFT: reference gate not placed')  # fix 35.1
import re as _re2
_m=_re2.search(r"os\.system\('(node /home/claude/mayhem/lint\.js [^']*?) \|\| echo LINT FAILED'\)",T)
if not _m: sys.exit('TEMPLATE DRIFT: lint line not found')
T=T.replace(_m.group(0),"(os.system('"+_m.group(1)+"')==0) or sys.exit('LINT FAILED: pages were written; restore them with git checkout/clean before retrying')  # v0+98")
# v0+93 (fix 26.1): every fault now carries its time, and the critic page names the slowest three items
for _a,_b in [("postMessage({type:'fault',lib:n,d,caught}); } /* v0+92","postMessage({type:'fault',lib:n,d,caught,ms:Date.now()-t1}); } /* v0+92"),("for(const [d,fn] of F){ const src=String(fn),","for(const [d,fn] of F){ const t1=Date.now(); const src=String(fn),")]:
    if _a not in T: sys.exit('TEMPLATE DRIFT: runner timing anchor missing: '+_a[:40])
    T=T.replace(_a,_b,1)
_eh="_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()"
if _eh not in T: sys.exit('TEMPLATE DRIFT: head read line not found')
_EP=[("w.onmessage=e=>{ const m=e.data;","const SLOW=[]; w.onmessage=e=>{ const m=e.data;"),
 ("else if(m.type==='claim'){ const r=row(m.lib);","else if(m.type==='claim'){ SLOW.push([m.ms||0,m.lib+' '+m.k]); const r=row(m.lib);"),
 ("else if(m.type==='fault'){ const r=row(m.lib);","else if(m.type==='fault'){ SLOW.push([m.ms||0,m.lib+' fault: '+m.d]); const r=row(m.lib);"),
 ("sum.textContent+=' · finished in '+(m.ms/1000).toFixed(0)+' s'","SLOW.sort((a,b)=>b[0]-a[0]); window.ERIS_SLOW=SLOW.slice(0,3); sum.textContent+=' · finished in '+(m.ms/1000).toFixed(0)+' s · slowest: '+SLOW.slice(0,3).map(x=>x[1]+' '+(x[0]/1000).toFixed(1)+' s').join('; ')")]
T=T.replace(_eh,_eh+"\nfor _a,_b in "+repr(_EP)+":\n    assert _a in _e, 'HEAD DRIFT: '+_a[:40]\n    _e=_e.replace(_a,_b,1)\n",1)
# v0+93: GEN_DRYRUN=1 stops after the gates and the placeholder fill, before anything is written (a probe must never rebuild a live shelf)
if os.environ.get('GEN_DRYRUN'): T=T.replace("\n_fillF(S)","\n_fillF(S)\nsys.exit('DRYRUN: gates and placeholders passed; nothing written')",1)
exec(compile(T,'gen_'+KEY+'(rendered)','exec'))
