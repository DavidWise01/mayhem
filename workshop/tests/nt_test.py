from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1300,'height':900}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    for slug in ['muonic-hydrogen','hydrogen-solved','wave-in-a-box']:
        pg.goto('http://localhost:8765/spheres/schrodinger/'+slug+'.html',wait_until='load'); pg.wait_for_timeout(3500)
        print(slug, pg.evaluate('''JSON.stringify([window.NUMTRACE||null,(document.body.innerText.match(/(LIT|AMBER|DEAD) self-check[^\\n]{0,30}/)||[''])[0], (document.querySelector("#numtrace summary")||{}).textContent])'''))
    pg.goto('http://localhost:8765/spheres/schrodinger/muonic-hydrogen.html',wait_until='load'); pg.wait_for_timeout(3000); pg.evaluate('document.querySelector("#numtrace").open=true'); pg.locator('#numtrace').screenshot(path='/tmp/nt.png')
    print('errors',errs); b.close()
