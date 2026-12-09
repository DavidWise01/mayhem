# picture 15 · risograph: two inks (fluorescent pink, teal) printed as rotated halftone screens, slightly off register, multiplied onto cream paper
import numpy as np, math, random
from PIL import Image, ImageDraw
W,H=1200,1500; rng=np.random.default_rng(1859); random.seed(1859)
y,x=np.mgrid[0:H,0:W].astype(float)
pink=np.zeros((H,W)); teal=np.zeros((H,W))
# sky: teal deepens toward the top
teal+=np.clip(1.0-y/H*1.1,0,1)*.85
# aurora curtains: pink on top fringe, teal+pink overlap lower (green-ish where they meet)
for k in range(5):
    base=380+k*70; amp=60+20*k; ph=k*1.3
    crest=base+amp*np.sin(x/180+ph)+25*np.sin(x/53+ph*2)
    band=np.exp(-((y-crest)/(55+10*k))**2)
    rays=.6+.4*np.sin(x/9+k)**2
    pink+=band*rays*(.75-.08*k)
    tail=np.clip((y-crest)/220,0,1)*np.exp(-np.clip((y-crest)/220,0,9))*2.2
    teal-=tail*rays*.35
teal=np.clip(teal,0,1)
# ground: a dark hill in both inks
hill=980+40*np.sin(x/260)+18*np.sin(x/77)
gnd=(y>hill)
teal[gnd]=.95; pink[gnd]=.55
pink=np.clip(pink,0,1)
# telegraph poles receding to the right, wires sagging, sparks
def pole(px,top,bot,w):
    m=(abs(x-px)<w)&(y>top)&(y<bot); teal[m]=1; pink[m]=.9
    m=(abs(y-top-12)<w*.6)&(abs(x-px)<w*6); teal[m]=1; pink[m]=.9
poles=[(120,620,1060,9),(420,720,1030,7),(650,790,1010,5),(830,840,1000,4),(970,875,995,3),(1080,900,992,2.5)]
for p in poles: pole(*p)
for i in range(len(poles)-1):
    (x0,t0,_,_),(x1,t1,_,_)=poles[i],poles[i+1]
    for off in (6,18):
        xs=np.linspace(x0,x1,400); ys=np.linspace(t0+off,t1+off*.5,400)+40*np.sin(np.linspace(0,math.pi,400))*(1-i*.15)
        for a,b in zip(xs.astype(int),ys.astype(int)):
            if 0<=b<H: teal[b-1:b+2,a]=1; pink[b-1:b+2,a]=.7
# the station: a hut with one lit window (pink only = hot glow)
hx0,hx1,hy0,hy1=180,420,1040,1230
m=(x>hx0)&(x<hx1)&(y>hy0)&(y<hy1); teal[m]=.9; pink[m]=.35
roof=(y<hy0)&(y>hy0-90)&(abs(x-(hx0+hx1)/2)<(y-(hy0-90))*1.45); teal[roof]=1; pink[roof]=.6
win=(x>250)&(x<330)&(y>1090)&(y<1170); teal[win]=0; pink[win]=1
glow=np.exp(-(((x-290)/160)**2+((y-1130)/90)**2)); pink=np.clip(pink+glow*.35*(~gnd|win),0,1)
# sparks on the first wire span
for _ in range(14):
    sx=random.uniform(160,400); sy=640+random.uniform(-10,60)
    m=((x-sx)**2+(y-sy)**2)<random.uniform(9,40); pink[m]=1; teal[m]=0
# stars where the sky is dark and clear of aurora
for _ in range(220):
    sx,sy=random.randrange(W),random.randrange(330)
    if pink[sy,sx]<.2: teal[max(0,sy-1):sy+2,max(0,sx-1):sx+2]=0
def screen(d,angle,cell,dx,dy):
    img=Image.new('L',(W,H),255); dr=ImageDraw.Draw(img); ca,sa=math.cos(angle),math.sin(angle); n=int(max(W,H)*1.5/cell)
    for i in range(-n,n):
        for j in range(-n,n):
            cx=W/2+(i*ca-j*sa)*cell; cy=H/2+(i*sa+j*ca)*cell
            if -cell<cx<W+cell and -cell<cy<H+cell:
                v=d[min(H-1,max(0,int(cy))),min(W-1,max(0,int(cx)))]
                if v>.03:
                    r=cell*.72*math.sqrt(v)*(1+rng.normal(0,.06)); dr.ellipse([cx-r+dx,cy-r+dy,cx+r+dx,cy+r+dy],fill=0)
    return 1-np.asarray(img,float)/255
cov_t=screen(teal,math.radians(15),9,0,0); cov_p=screen(pink,math.radians(75),9,4,-3)   # misregistered by (4,-3) px
paper=np.array([244,236,218],float); T=np.array([0,120,150],float); P=np.array([255,72,176],float)
grain=rng.normal(1,.05,(H,W))[...,None]
out=paper*(1-cov_t[...,None]*(1-T/255)*.95*grain)*(1-cov_p[...,None]*(1-P/255)*.92*grain)
fib=rng.random((H,W))<.0015; out[fib]*=.85
Image.fromarray(np.clip(out,0,255).astype('uint8')).save('/home/claude/mayhem/pics/pic_15_risograph.jpg',quality=90)
print('ok')
