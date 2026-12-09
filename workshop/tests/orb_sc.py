from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':1300,'height':900}); pg=c.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/spheres/schrodinger/the-hydrogen-cloud.html',wait_until='load')
    print((pg.wait_for_timeout(4000) or pg.evaluate('JSON.stringify([window.ORBITALS_CHECK, document.querySelector("#proof")&&document.querySelector("#proof").textContent.slice(0,40), (()=>{ const b=[...document.querySelectorAll("#orbbtns button")]; b[5].click(); return document.querySelector("#orbinfo").textContent.slice(0,120); })()])')))
    pg.evaluate('document.getElementById("memphis").scrollIntoView()'); pg.wait_for_timeout(6000)
    pg.locator('#schrodingercloud').screenshot(path='/home/claude/shots/hub_pf.png'); print('errors',errs)
    b.close()
