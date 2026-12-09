from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1300,'height':900}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html'); pg.wait_for_timeout(9000)
    print('proof', pg.inner_text('#proof')[-70:]); print('typed', pg.evaluate('ERIS_HCF.typed()'), '| card', pg.inner_text('#hcf-card')[:60])
    pg.evaluate('ERIS_HCF.strike()'); pg.wait_for_timeout(40); pg.screenshot(path='/home/claude/shots/hub-hcf.png')
    pg.locator('#office').scroll_into_view_if_needed(); pg.wait_for_timeout(7000); pg.locator('#office').screenshot(path='/home/claude/shots/hub-office.png')
    print('office sheets', pg.locator('#office a.s').count(), '| frames', pg.evaluate('window.frames.length')); print('errors', errs[:3]); b.close()
