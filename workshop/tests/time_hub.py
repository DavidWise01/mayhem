import sys,time
from playwright.sync_api import sync_playwright
url=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1300,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    t=time.time(); pg.goto(url,wait_until='domcontentloaded',timeout=180000); d=time.time()-t
    pg.wait_for_load_state('load',timeout=180000); l=time.time()-t
    pg.wait_for_timeout(2500)
    r=pg.evaluate("""()=>({frames:document.querySelectorAll('iframe').length,cards:document.querySelectorAll('li.card').length,
      proof:(document.getElementById('proof')||{}).textContent,lit:document.querySelectorAll('.t.LIT').length,wall:document.querySelectorAll('.t.WALL').length,
      slots:document.querySelectorAll('i.fslot').length})""")
    pg.mouse.wheel(0,9000); pg.wait_for_timeout(1500)
    r2=pg.evaluate("()=>[...document.querySelectorAll('li.card iframe')].filter(f=>f.getAttribute('src')&&f.getAttribute('src')!=='about:blank').length")
    print(f'DOMContentLoaded {d:.1f}s  load {l:.1f}s'); print(r); print('live card previews after scroll',r2); print('errors',errs[:5])
    pg.screenshot(path='/home/claude/shots/hub_time.png'); b.close()
