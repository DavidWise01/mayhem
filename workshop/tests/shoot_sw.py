from playwright.sync_api import sync_playwright
import json
S=json.load(open('/home/claude/mayhem/spaceweather.json'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for s in S:
        pg=b.new_page(viewport={'width':1100,'height':1500}); errs=[]; jserr=[]; pg.on('pageerror',lambda e:(errs.append(str(e)),jserr.append(str(e)))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        pg.goto('http://localhost:8765/'+s['path'],wait_until='load'); pg.wait_for_timeout(9000)
        pr=pg.inner_text('#proof')[:70].replace('\n',' '); pr=('DRAW-ERROR '+jserr[0][:40]) if jserr else pr; em=pg.inner_text('#emer'); st=pg.inner_text('#stat')[:80]
        pg.screenshot(path=f"/home/claude/shots/st_{s['slug']}.png")
        tw=pg.evaluate('[window.ERIS_TLW||0,Math.round(window.ERIS_TLB||0),Math.round(window.ERIS_TOPL||0)]'); print(s['n'],s['slug'],'| TLW',tw,'|',pr,'|',em[19:24],'|',st,'|',errs[:2]); pg.close()
    b.close()
