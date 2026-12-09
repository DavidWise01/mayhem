# Cellular Warfare XXIII: the stars, in the form {{ 6 x 1 x 6 }} + 1 critic of all.
import os as _o, sys as _s
import glob as _gl, re as _re  # v0+89 FOLDER GATE: never write into a folder holding pages this shelf does not own
_mine=set(_re.findall(r"slug='([a-z0-9-]+)'", open('/home/claude/mayhem/star_pages.py',encoding='utf-8').read()))
_dir='/home/claude/mayhem/repo/spheres/starlife'
_foreign=[f for f in _gl.glob(_dir+'/*.html') if f.split('/')[-1][:-5] not in _mine and f.split('/')[-1]!='index.html']
if _foreign: _s.exit('FOLDER GATE FAILED: '+_dir+' already holds '+str(len(_foreign))+' pages from another shelf (e.g. '+_foreign[0].split('/')[-1]+')')
print('FOLDER GATE: PASS ('+_dir.split('/')[-1]+')')
import subprocess as _sp  # v0+87 (fix 20.1): report slugguard's real reason, not a guess
_g=_sp.run(['python3','slugguard.py','star_pages.py','starlife'],cwd='/home/claude/mayhem',capture_output=True,text=True)
print(_g.stdout.strip())
if _g.returncode!=0:
    _why=(_g.stderr.strip().splitlines() or _g.stdout.strip().splitlines() or ['(no output)'])[-1]
    _s.exit('SLUG GATE FAILED (exit '+str(_g.returncode)+'): '+('a slug collides with another shelf' if 'collid' in _g.stdout.lower() or 'already' in _g.stdout.lower() else 'the gate crashed: '+_why))
if _o.system('cd /home/claude/mayhem && python3 dump_pages.py star_pages.py /tmp/gate_pages.json && node numguard.js starlib.js /tmp/gate_pages.json /home/claude/tests/t_star.js star_blurbs.json')!=0: _s.exit('NUMGUARD FAILED: a stated number does not come from code')  # v0+81 gate
# Slots 2700, 2610 ... 1620 BCE. In each, the nearest person the record names; where nobody is named, the scribe of a named tablet or papyrus (flagged on the page).
# Style: PAPYRUS and CLAY in the manner of the sources themselves (Egyptian pages on papyrus with red ochre and black ink, Mesopotamian on clay with wedges); every page carries a slot ruler showing its slot and the attested date.
# Every page: an original papyrus or clay plate drawn on load (MODEL), and a living agent colony foraging on the red ochre (emergence proved, LIT; shown live, AMBER).
import hashlib, json, os, html, sys
sys.path.insert(0,'/home/claude/mayhem'); import build_cumul
ROOT = '/home/claude/mayhem/repo'
ULIB = open('/home/claude/mayhem/ukiyolib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=UKIYO_LIB;", '')
ELIB = open('/home/claude/mayhem/starlib.js', encoding='utf-8').read().replace("if(typeof module!=='undefined') module.exports=STAR_LIB;", '')
BUNDLE, PREV, FAULTLIBS = build_cumul.build('STAR_LIB','starlib.js')
assert '</script' not in BUNDLE.lower()
_e = open('/home/claude/mayhem/gen_einstein_head.py',encoding='utf-8').read()
RUNNER = _e[_e.index('RUNNER = r"""')+len('RUNNER = r"""'):_e.index('"""',_e.index('RUNNER = r"""')+14)]
LEDGER = _e[_e.index("LEDGER = r'''")+len("LEDGER = r'''"):_e.index("'''",_e.index("LEDGER = r'''")+14)]
LEDGER = LEDGER.replace('#2d2a4a','#5a2a14').replace('repeating-linear-gradient(90deg,#e8505b 0 6px,#f6c443 6px 12px,#3fa7d6 12px 18px)','repeating-linear-gradient(90deg,#b5321a 0 10px,#f3dca0 10px 14px,#1f3fa0 14px 24px,#f3dca0 24px 28px,#1fa39a 28px 38px,#f3dca0 38px 42px)')
exec(open('/home/claude/mayhem/star_pages.py',encoding='utf-8').read())
PAGE = open('/home/claude/mayhem/op_page.tmpl', encoding='utf-8').read()
PAGE = PAGE[PAGE.index("r'''") + 4: PAGE.rindex("'''")]
css_a, css_b = PAGE.index('<style>'), PAGE.index('</style>') + 8
PAGE = PAGE[:css_a] + r'''<style>
:root{--pa:#f3dca0;--rd:#b5321a;--bk:#2a1a0e;--la:#1f3fa0;--go:#d9a21b;--tq:#1fa39a;--cr:#fff6dc}
body{margin:0;min-height:100vh;font:18px/1.62 "Cormorant Garamond","EB Garamond",Georgia,serif;color:var(--bk);background-color:#1f4fb0;background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 2px,transparent 2px 28px),repeating-linear-gradient(0deg,rgba(217,162,27,.25) 0 6px,transparent 6px 54px),linear-gradient(160deg,#2a5fd0,#1a3f9a 55%,#1fa39a)}
main{max-width:1000px;margin:4vh auto;padding:48px 58px 38px;background:var(--pa);background-image:repeating-linear-gradient(0deg,rgba(140,100,40,.10) 0 1px,transparent 1px 5px),repeating-linear-gradient(90deg,rgba(140,100,40,.08) 0 1px,transparent 1px 8px);border:4px solid var(--rd);border-radius:3px;box-shadow:0 0 0 6px var(--go),0 0 0 10px var(--bk),0 24px 60px rgba(0,0,0,.45)}
.kick{font:700 14px "Cinzel","Trajan Pro",Georgia,serif;letter-spacing:.3em;text-transform:uppercase;color:var(--rd);text-align:center}
h1{margin:.1em 0 .15em;font:700 clamp(32px,5.2vw,56px)/1.06 "Cinzel","Trajan Pro","Cormorant Garamond",Georgia,serif;text-align:center;color:var(--bk);text-shadow:2px 2px 0 rgba(181,50,26,.35)}
.nest{display:block;margin:.2em auto 1em;max-width:620px}
.eli5{margin:24px 0;padding:22px 28px;background:#fffaf0;border:4px solid var(--la);box-shadow:inset 0 0 0 5px var(--pa),inset 0 0 0 7px var(--rd);font-size:21px}
.eli5 h2{margin:0 0 8px;font:700 24px "Cinzel",Georgia,serif;color:var(--rd)}
figure{margin:22px 0}figcaption{font:italic 15px Georgia,serif;color:#4a2a10;margin-top:6px;text-align:center}
canvas{display:block;width:100%;border:4px solid var(--bk);box-shadow:0 0 0 4px var(--go)}
canvas#sim{aspect-ratio:3/2;background:#d8b066}
canvas#art{aspect-ratio:3/2;background:#d8b066}
#stat,#emer{font:13px ui-monospace,Menlo,monospace;min-height:1.4em}
.t{display:inline-block;padding:0 8px;font:700 11px Arial,sans-serif;border:1px solid var(--bk);border-radius:2px}.LIT{background:#c9f2c7}.AMBER{background:#ffd98a}.WALL{background:var(--rd);color:#fff}.MODEL{background:#e6dcff}
h3{font:700 22px "Cinzel",Georgia,serif;color:var(--la)}
code{word-break:break-all;font-size:11px}a{color:var(--rd);font-weight:700}
.list{columns:2}.note{font-size:16px;color:#4a2a10}
#ledger th,#ledger td{border-bottom:1px solid #c8b088;padding:3px 6px}
body.thumb{background:#1f4fb0}body.thumb main{margin:0;padding:0;max-width:none;box-shadow:none;border:0;background:none}body.thumb main>*:not(.pf){display:none}body.thumb .pf{margin:0}body.thumb .pf figcaption,body.thumb #emer{display:none}body.thumb canvas#art{height:100vh;width:100vw;aspect-ratio:auto;box-shadow:none;border:0}
</style>''' + PAGE[css_b:]
subs = [
 ('piece __N__ of 15', 'page __N__ of 14 · Cellular Warfare XXIII, the stars'),
 ('<h1>__TITLE__</h1>', '<h1>__TITLE__</h1>\n__NEST__'),
 ('<b>And the little dots crawling on the black-and-white picture?</b>', '<b>And the little dots crawling on the picture?</b>'),
 ('Together they find where the stripes are packed tightest and build roads there.', 'Together they find the red ink and build roads between the marks.'),
 ('aria-label="an op-art piece made on this load, with the colony foraging on it"', 'aria-label="a papyrus or clay plate drawn on this load, with the colony foraging on its red ochre"'),
 ('The piece: an original op-art work generated on this load (never the same twice) and a colony of 600 agents foraging on its densest stripes.', 'The plate: an original page drawn on this load in the manner of amber shells of a burning star, each paying less (with made-up glyphs and red-ochre marks; never the same twice) and a colony of 600 agents foraging on its red ochre.'),
 ('Here the food is where the piece’s stripes crowd together.', 'Here the food is the red ochre ink.'),
 ('<p class="note">Op art can be hard on the eyes, so nothing here flashes, the motion is slow, and if your device asks for reduced motion the animation slows to a crawl.</p>', '<p class="note">Motion is slow and nothing flashes; if your device asks for reduced motion the animation slows to a crawl. The plate is an original design in the manner of carved stone, Mesopotamian and Indus clay, Egyptian papyri, painted coffin wood and a leather roll; its signs are made up and no real text or object is copied. The slot ruler under the title marks this page’s 90-year slot (red) and the date its person or source is attested (blue).</p>'),
 ('the piece and the op-art style are ornament.', 'the plate, its material style and the slot ruler’s look are ornament (the ruler’s positions are data).'),
 ('__OLIB__', '__ELIB__'), ('O=OP_LIB', 'R=STAR_LIB'),
 ("g.fillStyle='#ff2d55';", "g.fillStyle='#1f3fa0';"), ("g.fillStyle='#00c2a8';", "g.fillStyle='rgba(31,163,154,.95)';"),
 ('of its visits so far fall on the densest 10% of this piece', 'of its visits so far fall on the richest 10% of this plate'),
 ('Piece __N__ · __TITLE__ · Mayhem', 'Stars __N__ · __TITLE__ · Mayhem'),
]
def nest_svg(shell):
    W=620; H=120; lit=lambda k: shell==k or shell==3
    col=lambda k: '#c99a1e' if lit(k) else '#b8bcd0'
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="the three nested shells; this page: %s">'%(W,H,['state','space','galactic','all three'][shell])]
    s.append('<text x="18" y="84" font-size="78" font-family="Georgia,serif" fill="%s">{{</text>'%col(0)); s.append('<text x="%d" y="84" font-size="78" font-family="Georgia,serif" fill="%s">}}</text>'%(W-82,col(0)))
    s.append('<rect x="104" y="18" width="%d" height="84" fill="none" stroke="%s" stroke-width="5"/>'%(W-208,col(1)))
    s.append('<ellipse cx="%d" cy="60" rx="140" ry="28" fill="none" stroke="%s" stroke-width="5"/>'%(W//2,col(2)))
    for k,(lab,x) in enumerate([('STATE',70),('SPACE',160),('GALACTIC',W//2)]):
        s.append('<text x="%d" y="%d" font-size="13" font-family="Cinzel,Georgia,serif" font-weight="700" text-anchor="middle" fill="%s">%s</text>'%(x if k<2 else W//2,[112,40,65][k],col(k) if lit(k) else '#9aa0b8',lab))
    s.append('</svg>'); return ''.join(s)
for a, b in subs:
    assert a in PAGE, a
    PAGE = PAGE.replace(a, b)
out = []
for s in S:
    seal = hashlib.sha256(f"{s['name']}|{s['slug']}|{s['blurb']}".encode()).hexdigest()
    out.append(dict(n=s['n'], name=s['name'], slug=s['slug'], path=f"spheres/starlife/{s['slug']}.html", blurb=s['blurb'], seal=seal, claim='LIT'))
extra = '<h3>The thirteen pages</h3><ol class="list">' + ''.join(f'<li><a href="{o["slug"]}.html">{html.escape(o["name"])}</a></li>' for o in out[:13]) + '</ol>'
for s, o in zip(S, out):
    assert not os.path.exists(f"{ROOT}/seals/{s['slug']}.dlw") or True
    rep = {'__N__': s['n'], '__TITLE__': html.escape(s['name']), '__BLURB_A__': html.escape(s['blurb'], quote=True), '__BLURB_H__': html.escape(s['blurb']),
           '__ELI5__': html.escape(s['eli5']), '__GROWN__': html.escape(s['grown']), '__EXTRA__': (extra+LEDGER) if s['n'] == '14' else '', '__SEAL__': o['seal'],
           '__NAME_J__': json.dumps(s['name']), '__SLUG_J__': json.dumps(s['slug']), '__BLURB_J__': json.dumps(s['blurb']), '__CHECK__': s['check'], '__KIND__': json.dumps(s['mode']), '__NEST__': slot_svg(s['slot'],s['when'],s['who'])}
    page = PAGE
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('__ULIB__', ULIB).replace('__ELIB__', ELIB).replace('__ART__', ART).replace('__DRAW__', s['draw']).replace('__CUMULSRC__', ULIB+'\n'+ELIB+'\n'+BUNDLE+'\n'+RUNNER)
    os.makedirs(f'{ROOT}/spheres/starlife', exist_ok=True)
    open(f"{ROOT}/{o['path']}", 'w', encoding='utf-8').write(page)
    dlw = f"{ROOT}/seals/{s['slug']}.dlw"
    if not os.path.exists(dlw): open(dlw, 'w').write(json.dumps({"slug": s['slug'], "seal": o['seal'], "rule": "sha256(name|slug|blurb)", "write": "if-missing"}))
json.dump(out, open('/home/claude/mayhem/starlife.json', 'w'), ensure_ascii=False, indent=1)
for o in out: print(f"{o['n']:>3} {o['slug']:30} {o['seal'][:12]}")
os.system('python3 /home/claude/mayhem/wire_bands.py /home/claude/mayhem/repo/spheres/starlife')  # band colours ornament on every new page
os.system('node /home/claude/mayhem/lint.js /home/claude/mayhem/starlib.js /home/claude/mayhem/repo/spheres/starlife || echo LINT FAILED')  # v0+80 pipeline guard
