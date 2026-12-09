from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1300,'height':900}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/spheres/schrodinger/the-hydrogen-cloud.html',wait_until='load'); pg.wait_for_timeout(5000)
    print(pg.evaluate('''JSON.stringify([window.ORBITALS_CHECK, (document.body.innerText.match(/(LIT|AMBER|DEAD) self-check[^\\n]{0,60}/)||[''])[0], (()=>{ const b=[...document.querySelectorAll("#orbbtns button")]; b[5].click(); return [b.length, document.querySelector("#orbinfo").textContent.slice(0,150)]; })()])'''))
    pg.wait_for_timeout(1500); pg.locator('#orbitalpicker').screenshot(path='/tmp/orb.png')
    print('errors',errs); b.close()
