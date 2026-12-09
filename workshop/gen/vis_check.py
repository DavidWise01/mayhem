# fix 31.3: render a picture or ad, and fail if any canvas is blank: too little pixel variety, or one colour covering almost everything.
import sys, io
from playwright.sync_api import sync_playwright
from PIL import Image, ImageStat, ImageFilter
bad=0
def judge(im,name,what,errs=()):   # the same three numbers for a canvas or a still image (fix: pictures are now .jpg files)
    global bad
    im=im.convert('RGB').resize((200,140)); sd=sum(ImageStat.Stat(im).stddev)/3; top=max(im.getcolors(200*140))[0]/(200*140)
    E=im.convert('L').filter(ImageFilter.FIND_EDGES).crop((3,3,197,137)).tobytes(); ed=sum(1 for v in E if v>24)/len(E)
    ok=ed>=0.004 and top<0.97 and not errs
    if not ok: bad+=1
    print(('  ok   ' if ok else '  BLANK')+f' {name} {what}: edge density {ed*100:.2f}% (floor 0.4%), pixel spread {sd:.1f} (shown, not judged), largest single colour {top*100:.0f}% (ceiling 97%)'+(f' errors {list(errs)}' if errs else ''))
IMGS=[f for f in sys.argv[1:] if f.lower().endswith(('.jpg','.jpeg','.png'))]
for f in IMGS: judge(Image.open(f),f.split('/')[-1],'image (static)')
sys.argv=[sys.argv[0]]+[f for f in sys.argv[1:] if f not in IMGS]
with sync_playwright() as p:
    b=p.chromium.launch()
    for f in sys.argv[1:]:
        pg=b.new_page(viewport={'width':950,'height':1100}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script("window.__raf=0; const __r=window.requestAnimationFrame.bind(window); window.requestAnimationFrame=f=>{ window.__raf++; return __r(f); };")   # fix 34.2: count animation frames
        pg.goto('file://'+f); pg.wait_for_timeout(1200)
        cs=pg.query_selector_all('canvas')
        for i,c in enumerate(cs):
            im=Image.open(io.BytesIO(c.screenshot())).convert('RGB').resize((200,140))
            sd=sum(ImageStat.Stat(im).stddev)/3
            top=max(im.getcolors(200*140))[0]/(200*140)
            E=im.convert('L').filter(ImageFilter.FIND_EDGES).crop((3,3,197,137)).tobytes(); ed=sum(1 for v in E if v>24)/len(E)   # fix 33.2: line work, not colour spread (3 px border trimmed: the filter fires on the frame)
            ok=ed>=0.004 and top<0.97 and not errs
            if not ok: bad+=1
            print(('  ok   ' if ok else '  BLANK')+f' {f.split("/")[-1]} canvas {i}: edge density {ed*100:.2f}% (floor 0.4%), pixel spread {sd:.1f} (shown, not judged), largest single colour {top*100:.0f}% (ceiling 97%)'+(f' errors {errs}' if errs else ''))
        if not cs: bad+=1; print('  NO CANVAS '+f)
        for i,c in enumerate(cs):
            r=pg.evaluate('''([i])=>{ const cv=document.querySelectorAll('canvas')[i], g=cv.getContext('2d'); if(!g) return {skip:'no 2d'};
              const a=g.getImageData(0,0,cv.width,cv.height).data, r0=window.__raf; return new Promise(res=>setTimeout(()=>{ const b=g.getImageData(0,0,cv.width,cv.height).data; let diff=0; for(let k=0;k<a.length;k+=4) if(a[k]!==b[k]||a[k+1]!==b[k+1]||a[k+2]!==b[k+2]) diff++;
                if(diff<cv.width*cv.height*0.001&&(window.__raf-r0)<20) return res({anim:false});
                g.save(); g.setTransform(1,0,0,1,0,0); g.fillStyle='rgb(255,0,255)'; for(let x=0;x<cv.width;x+=Math.max(2,cv.width/40|0)) g.fillRect(x,0,1,cv.height); g.restore();
                setTimeout(()=>{ const d=g.getImageData(0,0,cv.width,cv.height).data; let m=0,n=0; for(let k=0;k<d.length;k+=4){ n++; if(d[k]===255&&d[k+1]===0&&d[k+2]===255) m++; } res({anim:true,left:m/n}); },1000); },2000)); }''',[i])
            if r.get('anim'):
                ok=r['left']<0.0005
                if not ok: bad+=1
                print(('  ok   ' if ok else '  GHOST')+f' {f.split("/")[-1]} canvas {i}: animated; sentinel pixels left after 1 s: {r["left"]*100:.3f}% (ceiling 0.05%)')
            else: print(f'  ok    {f.split("/")[-1]} canvas {i}: '+('static' if 'skip' not in r else r['skip'])+' (no ghost test needed)')
print('VIS CHECK: '+('FAIL' if bad else 'PASS')); sys.exit(1 if bad else 0)
