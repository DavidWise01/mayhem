# fix 35.3: render the hub-wiring script add_KEY.py from ONE template (add_template.txt) and a spec, instead of
# find-and-replace on the previous shelf's script (last turn a blanket rename turned the anchor into the shelf itself).
# usage: python3 make_add.py SPEC.json KEY      -> writes add_KEY.py
import sys, json, re
spec=json.load(open(sys.argv[1],encoding='utf-8')); KEY=sys.argv[2]
NEED=['FOLDER','ROMAN','PREV','PREV2','PREV3','H2','SUB','ELI5','ARIA','HEAD','LLMS','DATEU','BG','LINE','INK','GLOW','SHADOW']
miss=[k for k in NEED if not str(spec.get(k,'')).strip()]
if miss: sys.exit('MAKE_ADD REFUSED: missing fields '+', '.join(miss))
F=spec['FOLDER']
if F in (spec['PREV'],spec['PREV2'],spec['PREV3']): sys.exit('MAKE_ADD REFUSED: the shelf cannot anchor on itself ('+F+')')
if len(spec['ELI5'])<400: sys.exit('MAKE_ADD REFUSED: the ELI5 is '+str(len(spec['ELI5']))+' characters; the floor is 400')
spec['FOLDERU']=F.upper(); spec['romanl']=spec['ROMAN'].lower()
T=open('/home/claude/mayhem/add_template.txt',encoding='utf-8').read()
out=re.sub(r'\{\{(\w+)\}\}',lambda m: spec[m.group(1)],T)
left=re.findall(r'\{\{(\w+)\}\}',T) and re.findall(r'\{\{([A-Za-z]\w*)\}\}',out)
if left: sys.exit('MAKE_ADD REFUSED: unfilled fields '+', '.join(left))
m=re.search(r"getElementById\('(\w+)'\)\|\|",out)
if not m or m.group(1)!=spec['PREV']: sys.exit('MAKE_ADD REFUSED: anchor renders as '+(m.group(1) if m else 'nothing')+', not '+spec['PREV'])
compile(out,'add_'+KEY+'.py','exec')
open('/home/claude/mayhem/add_'+KEY+'.py','w',encoding='utf-8').write(out)
print('MAKE_ADD: wrote add_'+KEY+'.py · folder '+F+' · after '+spec['PREV']+' · '+spec['ROMAN'])
