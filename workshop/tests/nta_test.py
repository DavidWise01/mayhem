from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1300,'height':900}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    for path in ['cellwar/'+__import__('json').load(open('/home/claude/mayhem/cellwar.json'))[0]['slug'],'pauli/turn-twice','dirac/fine-structure-split','uue/critic-of-all']:
        pg.goto('http://localhost:8765/spheres/'+path+'.html',wait_until='load'); pg.wait_for_timeout(3500)
        print(path, pg.evaluate('''JSON.stringify([window.NUMTRACE_AUTO||null,(document.body.innerText.match(/(LIT|AMBER|DEAD) self-check[^\\n]{0,24}/)||[''])[0]])'''))
    pg.goto('http://localhost:8765/spheres/dirac/fine-structure-split.html',wait_until='load'); pg.wait_for_timeout(3000); pg.evaluate('document.querySelector("#numtraceauto").open=true'); pg.locator('#numtraceauto').screenshot(path='/tmp/nta.png')
    print('errors',errs); b.close()
