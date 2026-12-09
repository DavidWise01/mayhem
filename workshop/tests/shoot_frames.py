from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1300,'height':1000}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html'); pg.wait_for_timeout(4000)
    st=lambda: pg.evaluate("()=>({frames:window.frames.length, managed:ERIS_FRAMES.managed, attached:ERIS_FRAMES.attached()})")
    print('top     ', st(), pg.inner_text('#proof')[-90:])
    pg.locator('#gardens').scroll_into_view_if_needed(); pg.wait_for_timeout(6000); print('gardens ', st()); pg.locator('#gardens').screenshot(path='/home/claude/shots/hub-gardens.png')
    pg.locator('#qcd-wing').scroll_into_view_if_needed(); pg.wait_for_timeout(4000); pg.locator('#qcd-wing').screenshot(path='/home/claude/shots/hub-qcd.png')
    last=pg.locator('li.card').last; last.scroll_into_view_if_needed(); pg.wait_for_timeout(6000)
    print('bottom  ', st(), 'last card iframe h=', pg.evaluate("()=>{const li=[...document.querySelectorAll('li.card')].pop();const f=li.querySelector('iframe');return [li.querySelector('b')?.textContent, f?f.getBoundingClientRect().height:null]}"))
    pg.screenshot(path='/home/claude/shots/hub-bottom.png'); print('errors', errs[:3]); b.close()
