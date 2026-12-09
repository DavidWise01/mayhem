from playwright.sync_api import sync_playwright
import json
S=json.load(open('/home/claude/mayhem/navierstokes.json'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for s in S:
        pg=b.new_page(viewport={'width':1100,'height':1500}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        pg.goto('http://localhost:8765/'+s['path'],wait_until='load'); pg.wait_for_timeout(9000)
        pr=pg.inner_text('#proof')[:70].replace('\n',' '); em=pg.inner_text('#emer'); st=pg.inner_text('#stat')[:80]
        pg.screenshot(path=f"/home/claude/shots/ns_{s['slug']}.png")
        print(s['n'],s['slug'],'|',pr,'|',em[19:24],'|',st,'|',errs[:2]); pg.close()
    b.close()
