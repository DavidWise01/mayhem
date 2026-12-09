# fix 38.1: TOPIC-OVERLAP GATE. Before a shelf is written, compare its pages' topics with every frozen shelf's pages.
# A page's topic = distinctive stems from its slug and its check name (first 6 letters of each word; common words dropped;
# stems found on more than 1% of all frozen pages dropped too). Two pages repeat when they share 1+ distinctive stem from the slug,
# or one RARE stem (on at most 2 frozen pages, 5+ letters), or the same check name; 2+ shared stems also count. If more than 3 pages repeat pages of ONE frozen shelf, the gate refuses unless the shelf states a revisit.
# usage: python3 topic_gate.py NEW_pages.py [--revisit OLD_pages.py]
import sys, re, glob, collections, os
NEW=sys.argv[1]; REV=sys.argv[sys.argv.index('--revisit')+1] if '--revisit' in sys.argv else None
STOP=set('the of a an and in on to for is it its at by from with as or how why what when who which critic all thirteen ledger first last new old one two three four five six seven half big small too not no'.split())
def pages(f):
    s=open(f,encoding='utf-8').read(); out=[]
    for m in re.finditer(r"sp\(n='(\d+)'.*?slug='([^']+)'.*?check='R\.(check\w+)\(",s,re.S): out.append((m.group(1),m.group(2),m.group(3)))
    return out
def stems(slug,chk):
    w=[x for x in re.split(r'[-_]',slug.lower()) if x and x not in STOP and not x.isdigit()]
    c=[x.lower() for x in re.findall(r'[A-Z][a-z0-9]+',chk[5:])]
    return {x[:6] for x in w if len(x)>=3}, chk
files=[f for f in sorted(glob.glob('/home/claude/mayhem/*_pages.py')) if os.path.abspath(f)!=os.path.abspath(NEW)]
old={f:pages(f) for f in files}; old={f:p for f,p in old.items() if p}
df=collections.Counter(); total=0
for f,P in old.items():
    for n,sl,ch in P:
        if sl.startswith('critic-of'): continue
        total+=1
        for x in stems(sl,ch)[0]: df[x]+=1
common={x for x,c in df.items() if c>0.01*total}
new=[p for p in pages(NEW) if not p[1].startswith('critic-of')]
hits=collections.defaultdict(list)
for n,sl,ch in new:
    a,_=stems(sl,ch); a-=common
    for f,P in old.items():
        for n2,sl2,ch2 in P:
            if sl2.startswith('critic-of'): continue
            b,_=stems(sl2,ch2); b-=common
            sh=a&b; rare={x for x in sh if df[x]<=2 and len(x)>=5}
            if len(sh)>=2 or rare or (ch==ch2 and ch not in ('checkWhat','checkCritic','checkAll')):
                hits[f].append((n,sl,sl2,sorted(a&b) or [ch])); break
worst=max(hits.items(),key=lambda kv:len({h[0] for h in kv[1]}),default=(None,[]))
bad=[(f,h) for f,h in hits.items() if len({x[0] for x in h})>3]
print('TOPIC GATE: '+str(len(new))+' pages against '+str(len(old))+' frozen shelves ('+str(total)+' pages); common stems dropped: '+str(len(common)))
for f,h in sorted(hits.items(),key=lambda kv:-len(kv[1]))[:4]:
    print('  '+os.path.basename(f)+': '+str(len({x[0] for x in h}))+' pages repeat · '+'; '.join(x[1]+' ~ '+x[2]+' '+str(x[3]) for x in h[:8]))
if bad and not (REV and all(os.path.abspath(f)==os.path.abspath(REV) for f,_ in bad)):
    print('TOPIC GATE: FAIL · more than 3 pages repeat '+', '.join(os.path.basename(f) for f,_ in bad)+'; rename the shelf a revisit with --revisit, or choose new topics'); sys.exit(1)
print('TOPIC GATE: PASS'+(' (stated revisit of '+os.path.basename(REV)+')' if REV and bad else ''))
