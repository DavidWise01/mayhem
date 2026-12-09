# Builds the cumulative ledger for each turn's page 14: every earlier library (+n claims) and every planted fault list (−n) found on disk.
import os, re, json
M='/home/claude/mayhem'; T='/home/claude/tests'
def build(current_lib_name, current_lib_file):
    libs=[f for f in sorted(os.listdir(M)) if f.endswith('lib.js') and f not in ('ukiyolib.js',current_lib_file)]
    src=[]; names=[]
    for f in libs:
        s=open(f'{M}/{f}',encoding='utf-8').read()
        name=re.search(r'^const ([A-Z0-9_]+)=',s,re.M).group(1)
        s=re.sub(r"if\(typeof module!=='undefined'\)\s*module\.exports\s*=\s*\w+;?",'',s)
        src.append(s); names.append(name)
    faults=[]
    for f in sorted(os.listdir(T)):
        if not re.match(r't_.*\.js$',f) or f=='t_cumul.js': continue
        s=open(f'{T}/{f}',encoding='utf-8').read()
        if 'const faults=[' not in s: continue
        m=re.search(r"require\('/home/claude/mayhem/(\w+)\.js'\)",s); lf=m.group(1)+'.js'
        lname=re.search(r'^const ([A-Z0-9_]+)=',open(f'{M}/{lf}',encoding='utf-8').read(),re.M).group(1)
        i=s.index('const faults=[')+len('const faults='); j=s.index('\n];',i)+2
        faults.append((lname,s[i:j]))
    js='// ---- the cumulative ledger: every earlier library and every planted fault list, carried forward (n = n_before + this turn) ----\n'+'\n'.join(src)
    js+='\nconst CUMUL_LIBS=['+','.join(f"['{n}',()=>{n}]" for n in names+[current_lib_name])+'];\n'
    js+='const CUMUL_FAULTS=['+','.join(f"['{n}',(N,U)=>{body}]" for n,body in faults)+'];\n'
    return js, names, [n for n,_ in faults]
if __name__=='__main__':
    js,names,fl=build('EINSTEIN_LIB','einsteinlib.js'); open(f'{M}/cumul_bundle.js','w',encoding='utf-8').write(js); print(len(js), len(names), names, fl)
