from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':1300,'height':900}); pg=c.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html',wait_until='load')
    print(pg.evaluate('JSON.stringify([window.ERIS_SPACEWEATHER,document.getElementById("spaceweather").previousElementSibling.id,document.getElementById("spaceweather").querySelectorAll("a.s").length, document.getElementById("memphis").nextElementSibling.id])'))
    pg.evaluate('document.getElementById("memphis").scrollIntoView()'); pg.wait_for_timeout(6000)
    pg.locator('#starlife').screenshot(path='/home/claude/shots/hub_pf.png'); print('errors',errs)
    b.close()
