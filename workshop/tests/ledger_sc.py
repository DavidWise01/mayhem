from playwright.sync_api import sync_playwright
import time, json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page()
    pg.goto('http://localhost:8765/spheres/supercond/critic-of-superconductivity.html'); t=time.time()
    while time.time()-t<500:
        L=pg.evaluate('window.ERIS_LEDGER||null')
        if L and L.get('done'): break
        if L and L==globals().get('prev') and L.get('claims',0)>300: break
        prev=L
        time.sleep(6)
    print(round(time.time()-t),'s', json.dumps(L)[:600], pg.evaluate("JSON.stringify(window.ERIS_SLOW||null)")); b.close()
