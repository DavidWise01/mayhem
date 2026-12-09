from playwright.sync_api import sync_playwright
import time, json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page()
    pg.goto('http://localhost:8765/spheres/sixty/the-silver-of-ur.html'); t=time.time()
    while time.time()-t<240:
        L=pg.evaluate('window.ERIS_LEDGER||null')
        if L and L.get('done'): break
        time.sleep(2)
    print(round(time.time()-t),'s', json.dumps(L)[:600]); b.close()
