import json
from playwright.sync_api import sync_playwright
G=json.load(open('/home/claude/mayhem/ukiyo.json'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    for x in G:
        errs.clear(); pg.goto('http://localhost:8765/'+x['path']); pg.wait_for_timeout(7000)
        pr=pg.inner_text('#proof'); n_lit=pr.count('LIT')
        pg.locator('canvas#sim').screenshot(animations='disabled',timeout=8000,path='/home/claude/shots/uk_'+x['slug']+'.png'); pg.locator('canvas#art').screenshot(animations='disabled',timeout=8000,path='/home/claude/shots/ukart_'+x['slug']+'.png')
        print(x['slug'],'| LIT x',n_lit,'|',pr[:50].replace('\n',' '),'|',pg.inner_text('#stat')[:60],'|',pg.inner_text('#emer')[:70],'| eli5',len(pg.inner_text('.eli5')),'| errors',errs[:2])
    b.close()
