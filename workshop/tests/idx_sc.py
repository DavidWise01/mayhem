from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':1300,'height':900}); pg=c.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html',wait_until='load')
    print((pg.wait_for_timeout(7000) or pg.evaluate('JSON.stringify([window.ERIS_SHELFINDEX, document.getElementById("shelfindex")&&document.getElementById("shelfindex").previousElementSibling.tagName, [...document.querySelectorAll("#shelfindex a")].map(a=>a.textContent).slice(-3), [...document.querySelectorAll("#shelfindex a")].filter(a=>!document.querySelector(a.getAttribute("href"))).length])')))
    pg.evaluate('document.getElementById("memphis").scrollIntoView()'); pg.wait_for_timeout(6000)
    pg.locator('#schrodingercloud').screenshot(path='/home/claude/shots/hub_pf.png'); print('errors',errs)
    b.close()
