# fix 32.1: a new pages file must use the shared GAUSS(x,w) helper; a hand-written Math.exp(-(...)**2) stops the build.
import re,sys
src=open(sys.argv[1],encoding='utf-8').read()
own=src.split('\n',1)[1] if src.startswith('exec(') else src   # only this file's own drawings, not the exec'd ancestors
own='\n'.join(l for l in own.split('\n') if 'const GAUSS=' not in l)   # the helper's own definition is the one allowed place
hits=[m.start() for m in re.finditer(r'Math\.exp\(\s*-',own)]
for h in hits: print('  GAUSS by hand:',own[h:h+60].replace('\n',' '))
print('GAUSS GATE: '+('FAIL' if hits else 'PASS')+f' · {len(hits)} hand-written exponentials'); sys.exit(1 if hits else 0)
