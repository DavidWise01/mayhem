# Inject the bands ornament into every page of the given sphere directories (idempotent).
import glob,sys,os
TAG='<script src="../_shared/bands.js"></script>'
n=0
for d in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(d,'*.html'))):
        s=open(f,encoding='utf-8').read()
        if TAG in s: continue
        i=s.rfind('</body>'); assert i>0, f
        open(f,'w',encoding='utf-8').write(s[:i]+TAG+s[i:]); n+=1
print('wired',n)
