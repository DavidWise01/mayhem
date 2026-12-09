import json, sys
from playwright.sync_api import sync_playwright
G=json.load(open('/home/claude/mayhem/gardens.json'))
paths=[g['path'] for g in G]+['spheres/qcd/jacobi-sphere.html']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' and 'favicon' not in m.location.get('url','') else None)
    for path in paths:
        errs.clear()
        pg.goto('http://localhost:8765/'+path); pg.wait_for_timeout(6000)
        proof=pg.inner_text('#proof'); stat=pg.inner_text('#stat'); eli=len(pg.inner_text('.eli5'))
        pg.locator('canvas#sim').screenshot(animations='disabled',timeout=8000,path='/home/claude/shots/'+path.split('/')[-1].replace('.html','.png'))
        print(path.split('/')[-1], '|', proof[:60], '|', stat[:90], '| eli5', eli, '| errors', errs[:2]);
    b.close()
