from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1300,'height':1000}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html'); pg.wait_for_timeout(4000)
    print('proof', pg.inner_text('#proof')[-80:]); print('plates', pg.locator('#herbarium a.p').count())
    pg.locator('#herbarium').scroll_into_view_if_needed(); pg.wait_for_timeout(7000); print('frames', pg.evaluate('window.frames.length'))
    pg.locator('#herbarium').screenshot(path='/home/claude/shots/hub-herbarium.png'); print('errors', errs[:3]); b.close()
