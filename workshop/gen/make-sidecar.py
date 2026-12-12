import json, re, os

BASE = '/A/mayhem-work'
files = [
 ('navier-stokes','rayleigh-inflection'),
 ('torus','torroidal-curvature-pinning'),
 ('navier-stokes','casimir-invariants-euler'),
 ('thermodynamics','clausius-clapeyron-ice'),
 ('navier-stokes','kelvin-circulation'),
 ('torus','torroidal-divergence-scalefactors'),
 ('thermodynamics','ice-ix-clapeyron'),
 ('navier-stokes','kelvin-vortex-polygon'),
 ('torus','torroidal-pinning-00'),
 ('navier-stokes','torroidal-navier-stokes-energy'),
 ('navier-stokes','reynolds-number-first-principles'),
 ('wave','kelvin-wave-dispersion'),
 ('torus','torroidal-wrapping-invariant'),
 ('torus','torroidal-synthesis-00'),
]

out = []
for fol, slug in files:
    p = f'spheres/{fol}/{slug}.html'
    s = open(os.path.join(BASE, p), encoding='utf-8').read()
    nm = re.search(r'NAME="([^"]*)"', s).group(1)
    sl = re.search(r'SLUG="([^"]*)"', s).group(1)
    bl = re.search(r'BLURB="([^"]*)"', s).group(1)
    seal = re.search(r'SEAL="([0-9a-f]{64})"', s).group(1)
    n = re.search(r'const N = (\d+);', s).group(1)
    n2 = n.zfill(2)
    out.append({
        'n': n2,
        'name': nm,
        'slug': slug,
        'path': p,
        'blurb': bl,
        'seal': seal,
        'claim': 'LIT',
    })

os.makedirs('workshop/gen', exist_ok=True)
with open('workshop/gen/first-principles.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

print('wrote workshop/gen/first-principles.json with', len(out), 'entries')
print('sample name:', out[0]['name'])
print('sample blurb:', out[0]['blurb'][:80])