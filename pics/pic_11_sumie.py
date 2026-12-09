# picture 11 · style: sumi-e ink wash (Japanese/Chinese ink painting) · rendered in code to a .jpg
# ornament: every brush jitter, mist band and paper fibre is seeded fresh at runtime (no seed is fixed)
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
rng=np.random.default_rng()
W,H=1500,1000
def noise1d(n,octaves=6,rough=.55):
    out=np.zeros(n); amp=1; tot=0
    for o in range(octaves):
        k=2**o*3; pts=rng.normal(size=k+2); x=np.linspace(0,k,n); out+=amp*np.interp(x,np.arange(k+2),pts); tot+=amp; amp*=rough
    return out/tot
# rice paper: warm off-white with fibres
paper=np.ones((H,W,3))*np.array([238,231,214])/255
fib=rng.normal(0,1,(H//4,W//4)); fib=np.array(Image.fromarray(((fib-fib.min())/(np.ptp(fib))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC))/255
paper*= (0.97+0.05*fib)[...,None]
ink=np.zeros((H,W))  # ink density 0..1
Y=np.arange(H)[:,None]; X=np.arange(W)[None,:]
# mountain ranges, far (pale) to near (dark), each a wash fading downward into mist
for depth,(base,amp,dens) in enumerate([(430,170,.22),(520,140,.38),(610,110,.62)]):
    ridge=base-amp*(noise1d(W,7,.6)*1.2+0.15*np.sin(np.linspace(0,3,W)+rng.uniform(0,6)))
    ridge=ridge-amp*0.6*np.exp(-((X[0]-rng.uniform(.2,.8)*W)/(W*.12))**2)
    d=Y-ridge[None,:]; band=np.clip(1-d/(120+60*depth),0,1)*(d>0)
    edge=np.exp(-np.clip(d,0,None)/6)*(d>0)
    ink=np.maximum(ink, dens*(0.55*band+0.45*edge))
# mist bands erase ink
for my in [470,560,650]:
    m=np.exp(-((Y-my-rng.uniform(-20,20))/22)**2)*(0.6+0.4*noise1d(W,5)[None,:])
    ink*=1-0.85*np.clip(m,0,1)
# lake: very pale, with ripple strokes
lake=(Y>690)
ink=np.where(lake, ink*0.15, ink)
im=Image.fromarray(np.uint8(255*np.clip(ink,0,1)))
im=im.filter(ImageFilter.GaussianBlur(1.6))
dr=ImageDraw.Draw(im)
# ripples
for i in range(40):
    y=rng.uniform(720,980); x=rng.uniform(0,W); L=rng.uniform(40,160)
    dr.line([(x,y),(x+L,y+rng.uniform(-2,2))],fill=int(rng.uniform(40,90)),width=int(rng.uniform(1,3)))
# pine on the left cliff: trunk + needle clumps
pts=[(120,980)]; x,y=120,980
for k in range(14):
    x+=rng.uniform(-6,14); y-=rng.uniform(28,40); pts.append((x,y))
dr.line(pts,fill=235,width=11)
for (px,py) in pts[5::2]:
    for j in range(60):
        a=rng.uniform(-2.6,-.5) if rng.random()<.5 else rng.uniform(-.4,.6); r=rng.uniform(10,55)
        dr.line([(px,py),(px+r*np.cos(a)+rng.uniform(15,40),py+r*np.sin(a))],fill=int(rng.uniform(150,240)),width=2)
# the boat and the fisherman, small, mid-lake
bx,by=880,770
dr.polygon([(bx-70,by),(bx+70,by),(bx+50,by+14),(bx-55,by+14)],fill=225)
dr.line([(bx-10,by),(bx-14,by-34)],fill=235,width=6)  # body
dr.ellipse([(bx-22,by-52),(bx-4,by-34)],fill=235)     # hat
dr.polygon([(bx-34,by-40),(bx+8,by-40),(bx-13,by-58)],fill=240)
dr.line([(bx-12,by-30),(bx+150,by-160)],fill=200,width=2)  # rod
dr.line([(bx+150,by-160),(bx+165,by+5)],fill=120,width=1)   # line, falling into the water
im=im.filter(ImageFilter.GaussianBlur(.7))
inkA=np.asarray(im)/255.0
# faint dotted traces crossing the whole picture: the ghosts, passing through everything, drawn in diluted ink
tr=Image.new('L',(W,H),0); td=ImageDraw.Draw(tr)
for i in range(7):
    y0=rng.uniform(-200,H); sl=rng.uniform(.15,.45)
    for x in range(0,W,14): td.ellipse([(x-1.5,y0+sl*x-1.5),(x+1.5,y0+sl*x+1.5)],fill=70)
inkA=np.maximum(inkA,np.asarray(tr.filter(ImageFilter.GaussianBlur(.8)))/255.0*0.5)
rgb=paper*(1-inkA[...,None]*np.array([0.92,0.93,0.95]))
# red seal (hanko) bottom right: a square with carved strokes
seal=Image.new('L',(W,H),0); sd=ImageDraw.Draw(seal); sx,sy=1340,850
sd.rectangle([(sx,sy),(sx+90,sy+90)],fill=255)
for (a,b,c,d) in [(12,18,78,18),(45,18,45,74),(12,46,78,46),(20,74,70,74),(20,30,20,62),(70,30,70,62)]:
    sd.line([(sx+a,sy+b),(sx+c,sy+d)],fill=0,width=7)
sA=np.asarray(seal.filter(ImageFilter.GaussianBlur(.6)))/255.0*(0.8+0.2*rng.random((H,W)))
rgb=rgb*(1-sA[...,None])+sA[...,None]*np.array([178,34,34])/255
Image.fromarray(np.uint8(np.clip(rgb,0,1)*255)).save('/home/claude/mayhem/pics/pic_11_sumie.jpg',quality=92)
print('ok')
