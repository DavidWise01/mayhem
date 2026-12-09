# fix 31.2: render each frozen page with an ARROW written as an end point, beside a corrected TEMPORARY copy. The frozen page is never edited.
import os, json, hashlib
from playwright.sync_api import sync_playwright
REPO='/home/claude/mayhem/repo'
FIX=[('bell','quantum-teleportation','XXVII · entanglement',[("ARROW(g,cam,[-1.6,0,.3],[-1.6+.4*Math.cos(a),0,.3+.4*Math.sin(a)]","ARROW(g,cam,[-1.6,0,.3],[.4*Math.cos(a),0,.4*Math.sin(a)]"),("ARROW(g,cam,[1.6,0,.3],[1.6+.4*Math.cos(a),0,.3+.4*Math.sin(a)]","ARROW(g,cam,[1.6,0,.3],[.4*Math.cos(a),0,.4*Math.sin(a)]")]),
     ('quantum','qubit-bloch-sphere','XXVIII · quantum computing',[("ARROW(g,cam,[-.6,0,0],[-.6+v[0],v[1],v[2]]","ARROW(g,cam,[-.6,0,0],[v[0],v[1],v[2]]")]),
     ('supercond','mri-superconducting-magnet','XXIX · superconductivity',[("ARROW(g,cam,p,[p[0]+.15*Math.cos(a),.15*Math.sin(a),p[2]+.25]","ARROW(g,cam,p,[.15*Math.cos(a),.15*Math.sin(a),.25]")]),
     ('starlife','eddington-limit','XXV · the lives of stars',[("ARROW(g,cam,[1.6,0,0],[1.6-.5,0,0]","ARROW(g,cam,[1.6,0,0],[-.5,0,0]"),("ARROW(g,cam,[.6,0,.0],[.6+Math.min(1.4,.5*Lr),0,0]","ARROW(g,cam,[.6,0,.0],[Math.min(1.4,.5*Lr),0,0]")])]
os.makedirs(REPO+'/errata/arrows',exist_ok=True); out=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for folder,slug,shelf,reps in FIX:
        src=f'{REPO}/spheres/{folder}/{slug}.html'; s=open(src,encoding='utf-8').read(); h0=hashlib.sha256(s.encode()).hexdigest()[:16]; t=s
        for a,c in reps:
            assert t.count(a)==1,(slug,a[:40]); t=t.replace(a,c)
        tmp=f'{REPO}/spheres/{folder}/_errata_{slug}.html'; open(tmp,'w',encoding='utf-8').write(t)
        for tag,url in [('as-built',f'spheres/{folder}/{slug}.html'),('corrected',f'spheres/{folder}/_errata_{slug}.html')]:
            pg=b.new_page(viewport={'width':1100,'height':1500}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.goto('http://localhost:8765/'+url,wait_until='load'); pg.wait_for_timeout(5000)
            pg.query_selector('canvas').screenshot(path=f'{REPO}/errata/arrows/{slug}-{tag}.png'); assert not errs,(slug,tag,errs); pg.close()
        os.remove(tmp)
        assert hashlib.sha256(open(src,encoding='utf-8').read().encode()).hexdigest()[:16]==h0, 'frozen page changed!'
        out.append({'folder':folder,'slug':slug,'shelf':shelf,'calls':[[a,c] for a,c in reps],'sha':h0})
json.dump(out,open('/tmp/errata.json','w'),ensure_ascii=False); print('errata renders:',len(out),'pages ·',sum(len(o['calls']) for o in out),'calls · frozen pages unchanged')
