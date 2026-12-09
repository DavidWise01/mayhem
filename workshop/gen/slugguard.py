# slugguard.py — v0+83 gate: "refuse any slug already sealed anywhere".
# A slug is refused if a seal for it exists, or a page with that name exists on any OTHER shelf. Regenerating the same shelf is allowed
# (the seal and page belong to it). Usage: python3 slugguard.py pages.py shelfdir   (exit 1 on any collision)
import sys, os, glob, json
pages_py, shelf = sys.argv[1], sys.argv[2]
exec(open(pages_py, encoding='utf-8').read())
ROOT='/home/claude/mayhem/repo'; bad=0; seen=set()
for s in S:
    slug=s['slug']
    if slug in seen: print('SLUG GATE: duplicate within this shelf:', slug); bad+=1
    seen.add(slug)
    own=os.path.exists(f'{ROOT}/spheres/{shelf}/{slug}.html')
    others=[p for p in glob.glob(f'{ROOT}/spheres/*/{slug}.html') if f'/spheres/{shelf}/' not in p]
    if others: print('SLUG GATE: "%s" is already a page on another shelf: %s' % (slug, others[0].replace(ROOT+'/',''))); bad+=1
    elif os.path.exists(f'{ROOT}/seals/{slug}.dlw') and not own: print('SLUG GATE: "%s" already has a seal (seals/%s.dlw) but no page on this shelf' % (slug, slug)); bad+=1
print('SLUG GATE: %s (%d slugs)' % ('FAIL' if bad else 'PASS', len(S))); sys.exit(1 if bad else 0)
