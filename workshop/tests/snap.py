# fix 35.4: capture every page's drawing at a FIXED animation moment. Math.random is seeded, requestAnimationFrame is
# queued and stepped by hand N times, performance.now advances 1000/60 ms per step; then the canvas is captured.
# usage: python3 snap.py FOLDER [N] [--free]   (--free = the old way, real-time capture: the known-bad control)
import sys, json, hashlib, os
from playwright.sync_api import sync_playwright
from PIL import Image
FOLDER=sys.argv[1]; N=int(next((a for a in sys.argv[2:] if a.isdigit()),'600')); FREE='--free' in sys.argv
S=json.load(open('/home/claude/mayhem/'+FOLDER+'.json'))
INIT=r"""(()=>{ const P=CanvasRenderingContext2D.prototype; window.__rec=false; window.__txt=[]; window.__poly=[]; window.__seg=[]; window.__dot=[]; window.__disc=[]; let pts=[], subs=[], arcs=[];
  const first=c=>c===document.querySelector('canvas');
  const tf=(g,x,y)=>{ const m=g.getTransform(); return [m.a*x+m.c*y+m.e, m.b*x+m.d*y+m.f]; };
  const oFT=P.fillText; P.fillText=function(t,x,y,...r){ if(window.__rec&&first(this.canvas)&&String(t).trim()&&this.globalAlpha>=0.2&&solid(this.fillStyle)){ const mt=this.measureText(t), w=mt.width, al=this.textAlign, x0=al==='center'?x-w/2:(al==='right'||al==='end')?x-w:x, asc=mt.actualBoundingBoxAscent||8, des=mt.actualBoundingBoxDescent||2; const p=tf(this,x0,y-asc), q=tf(this,x0+w,y+des); window.__txt.push({obj:String(t).charCodeAt(0)===0x2060,t:String(t).replace(/\u2060/g,'').slice(0,40),x0:Math.min(p[0],q[0]),y0:Math.min(p[1],q[1]),x1:Math.max(p[0],q[0]),y1:Math.max(p[1],q[1])}); } return oFT.call(this,t,x,y,...r); };
  const oBP=P.beginPath; P.beginPath=function(){ pts=[]; subs=[]; arcs=[]; return oBP.call(this); };
  const oMT=P.moveTo; P.moveTo=function(x,y){ const q=tf(this,x,y); pts.push(q); subs.push([q]); return oMT.call(this,x,y); };
  const oLT=P.lineTo; P.lineTo=function(x,y){ const q=tf(this,x,y); pts.push(q); if(!subs.length) subs.push([]); subs[subs.length-1].push(q); return oLT.call(this,x,y); };
  const sc=g=>{ const m=g.getTransform(); return Math.sqrt(Math.abs(m.a*m.d-m.b*m.c)); };
  const solid=s=>{ const m=/rgba\([^)]*,\s*([0-9.]+)\s*\)/.exec(String(s)); return !m||parseFloat(m[1])>=0.2; };  // marks at 20% opacity or more count (37.1)
  const oAR=P.arc; P.arc=function(x,y,r,...rest){ const q=tf(this,x,y); arcs.push([q[0],q[1],r*sc(this)]); return oAR.call(this,x,y,r,...rest); };
  const oST=P.stroke; P.stroke=function(...r){ if(window.__rec&&first(this.canvas)&&this.globalAlpha>=0.2&&solid(this.strokeStyle)){ const w=Math.max(1,this.lineWidth*sc(this)); for(const sp of subs) for(let i=1;i<sp.length;i++) window.__seg.push([sp[i-1][0],sp[i-1][1],sp[i][0],sp[i][1],w]); for(const a of arcs) window.__seg.push(['ring',a[0],a[1],a[2],w]); } return oST.call(this,...r); };
  const oF=P.fill; P.fill=function(...r){ if(window.__rec&&first(this.canvas)&&this.globalAlpha>=0.2&&solid(this.fillStyle)) for(const a of arcs){ if(a[2]>=1.5) window.__dot.push(a); if(a[2]>=8) window.__disc.push(a); } if(window.__rec&&first(this.canvas)&&pts.length>=3&&this.globalAlpha>0.5&&!/rgba\([^)]*,\s*0?\.[0-4]\d*\)/.test(String(this.fillStyle))) window.__poly.push(pts.slice()); return oF.call(this,...r); };
 let s=12345; Math.random=()=>{ s=(s+0x6D2B79F5)|0; let t=Math.imul(s^s>>>15,1|s); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; };
  let now=0; performance.now=()=>now; Date.now=()=>1765000000000+now; window.__q=[]; crypto.getRandomValues=a=>{ for(let i=0;i<a.length;i++) a[i]=Math.floor(Math.random()*4294967296)%(2**(8*(a.BYTES_PER_ELEMENT||1))); return a; };
  window.requestAnimationFrame=cb=>{ window.__q.push(cb); return window.__q.length; };
  window.__step=n=>{ for(let i=0;i<n;i++){ now+=1000/60; const q=window.__q; window.__q=[]; q.forEach(f=>f(now)); } }; })();"""
import subprocess; subprocess.run(['/home/claude/tests/ensure_server.sh'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,stdin=subprocess.DEVNULL)  # snap starts the server itself
hs=[]; ims=[]; OV=[]
OVL=r'''()=>{ const c=document.querySelector('canvas'), W=c.width, H=c.height, T=window.__txt, out=[];
  const inside=(p,poly)=>{ let r=false; for(let i=0,j=poly.length-1;i<poly.length;j=i++){ const a=poly[i],b=poly[j]; if(((a[1]>p[1])!==(b[1]>p[1]))&&(p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0])) r=!r; } return r; };
  const area=q=>{ let s=0; for(let i=0,j=q.length-1;i<q.length;j=i++) s+=(q[j][0]+q[i][0])*(q[j][1]-q[i][1]); return Math.abs(s/2); };
  const polys=window.__poly.filter(q=>area(q)<0.3*W*H&&area(q)>30); const discs=window.__disc.filter(d=>Math.PI*d[2]*d[2]<0.3*W*H);
  for(let i=0;i<T.length;i++) for(let j=i+1;j<T.length;j++){ const a=T[i],b=T[j], ix=Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0), iy=Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0); if(ix>0&&iy>0){ const m=Math.min((a.x1-a.x0)*(a.y1-a.y0),(b.x1-b.x0)*(b.y1-b.y0)); if(ix*iy>0.10*m) out.push('text on text: "'+a.t+'" / "'+b.t+'"'); } }
  for(const a of T){ if(a.obj) continue; const bw=a.x1-a.x0, bh=a.y1-a.y0, cy0=a.y0+.22*bh, cy1=a.y1-.22*bh, inb=(x,y)=>x>a.x0&&x<a.x1&&y>cy0&&y<cy1; /* fix 40.1: only the glyph core counts (box minus 22% top and bottom, no margin): a line grazing the edge no longer fires */ let len=0;
    for(const sg of window.__seg){ if(sg[0]==='ring'){ const [,cx,cy,r]=sg; if(r>3*bw) continue; for(let k=0;k<64;k++){ const th=k/64*6.283; if(inb(cx+r*Math.cos(th),cy+r*Math.sin(th))) len+=6.283*r/64; } }
      else { const [x0,y0,x1,y1]=sg, L=Math.hypot(x1-x0,y1-y0), n=Math.max(1,Math.ceil(L/2)); for(let k=0;k<n;k++){ const u=(k+.5)/n; if(inb(x0+u*(x1-x0),y0+u*(y1-y0))) len+=L/n; } } }
    if(len>Math.max(12,0.1*bw)) out.push('a line through a label: "'+a.t+'" ('+Math.round(len)+' px of line in '+Math.round(bw)+' px of label)');
    const dots=window.__dot.filter(d=>d[0]>a.x0-2&&d[0]<a.x1+2&&d[1]>a.y0-2&&d[1]<a.y1+2).length; if(dots>=2) out.push('dots under a label: "'+a.t+'" ('+dots+')');
  }
  for(const a of T){ if(a.obj) continue; let hit=0; for(let u=0;u<5;u++) for(let v=0;v<3;v++){ const p=[a.x0+(u+.5)*(a.x1-a.x0)/5, a.y0+(v+.5)*(a.y1-a.y0)/3]; if(polys.some(q=>inside(p,q))||discs.some(d=>Math.hypot(p[0]-d[0],p[1]-d[1])<d[2])) hit++; } if(hit>=4) out.push('text on a block: "'+a.t+'" ('+hit+'/15)'); }
  const C=window.__count||{}; for(const k in C){ const want=C[k]+' '+k; if(!T.some(a=>a.t.includes(want))) out.push('count mismatch: the drawing has '+want+' but no label says so'); }  /* fix 40.2 */
  return {n:T.length, polys:polys.length, segs:window.__seg.length, dots:window.__dot.length, out}; }'''
with sync_playwright() as p:
    b=p.chromium.launch(); 
    for s in S:
        pg=b.new_page(viewport={'width':1100,'height':1500})
        if not FREE: pg.add_init_script(INIT)
        pg.goto('http://localhost:8765/'+s['path'],wait_until='load')
        if FREE: pg.wait_for_timeout(1000+int(400*len(hs)%900))
        else:
            pg.wait_for_function("()=>/LIT|FAIL/.test((document.getElementById('proof')||{}).innerText||'')",timeout=20000); pg.evaluate('n=>window.__step(n-1)',N); pg.evaluate('()=>{ window.__rec=true; window.__txt=[]; window.__poly=[]; window.__seg=[]; window.__dot=[]; window.__disc=[]; window.__step(1); window.__rec=false; }'); ov=pg.evaluate(OVL); OV.append((s['n'],s['slug'],ov))
        png=pg.query_selector('canvas').screenshot(); hs.append(hashlib.sha256(pg.evaluate("document.querySelector('canvas').toDataURL()").encode()).hexdigest()[:12])  # hash the canvas pixels only, not the HTML overlay on top
        f='/tmp/snap_%s_%s.png'%(FOLDER,s['n']); open(f,'wb').write(png); ims.append(f); pg.close()
    b.close()
I=[Image.open(f) for f in ims]; w,h=I[0].size; sc=.5; W,H=int(w*sc),int(h*sc)
sheet=Image.new('RGB',(W*2,H*((len(I)+1)//2)))
for i,im in enumerate(I): sheet.paste(im.resize((W,H)),((i%2)*W,(i//2)*H))
sheet.save('/tmp/sheet_%s.png'%FOLDER)
ALLOW=json.load(open('/home/claude/tests/overlap_allow.json',encoding='utf-8')) if os.path.exists('/home/claude/tests/overlap_allow.json') else []
for n,sl,o in OV: o['out']=[m for m in o['out'] if not any(w['folder']==FOLDER and w['n']==n and ('"'+w['label']+'"') in m for w in ALLOW)]  # reviewed and accepted by eye (39.2)
bad=[(n,sl,o) for n,sl,o in OV if o['out']]
for n,sl,o in OV: print('  overlap '+n+' '+sl+': '+str(o['n'])+' labels, '+str(o['polys'])+' blocks, '+str(o.get('segs'))+' line pieces, '+str(o.get('dots'))+' dots'+(' · '+' · '.join(o['out'][:3]) if o['out'] else ' · clear'))
print(' '.join(hs)); print('OVERLAP GATE: '+('FAIL · '+str(len(bad))+' pages' if bad else 'PASS')+' (fix 36.2)'); print('SNAP: '+('free-running (control)' if FREE else 'fixed at frame %d'%N)+' · '+str(len(hs))+' pages · digest '+hashlib.sha256(''.join(hs).encode()).hexdigest()[:16])
# fix 36.3: keep each page's fingerprint; report what changed since the last snap, and fail if a page outside --touched changed
import os
FP='/home/claude/tests/.snap_'+FOLDER+'.json'; now={n:h for (n,_,_),h in zip(OV,hs)} if not FREE else {}
TOUCH=next((a.split('=',1)[1].split(',') for a in sys.argv if a.startswith('--touched=')),None); stray=[]
if not FREE and os.path.exists(FP):
    old=json.load(open(FP)); ch=[n for n in now if old.get(n)!=now[n]]
    print('CHANGED SINCE LAST SNAP: '+(', '.join(ch) if ch else 'none'))
    if TOUCH is not None:
        stray=[n for n in ch if n not in TOUCH]
        print('TOUCH CHECK: '+('FAIL · changed but not declared: '+', '.join(stray) if stray else 'PASS · every changed page was declared ('+','.join(TOUCH)+')'))
if not FREE and not stray and '--no-save' not in sys.argv: json.dump(now,open(FP,'w'))
sys.exit(1 if (not FREE and ((bad and '--report' not in sys.argv) or stray)) else 0)
