from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1300,'height':1000}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html'); pg.wait_for_timeout(5000)
    print('v0  :', pg.inner_text('#proof')[-150:]); print('qcd :', pg.inner_text('#qcd-proof')[:60]); print('gardens cards', pg.locator('#gardens a.g').count(), '| ocho', pg.inner_text('#erisProof')[:30] if pg.locator('#erisProof').count() else None)
    pg.locator('#gardens').scroll_into_view_if_needed(); pg.wait_for_timeout(7000)
    pg.locator('#gardens').screenshot(path='/home/claude/shots/hub-gardens.png'); print('errors', errs[:3]); b.close()
