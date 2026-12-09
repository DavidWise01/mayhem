# picture 13 · style: Art Nouveau poster (whiplash curves, flat colour, ornamental frame) · rendered in code to a .jpg
# ornament: vine paths, flower count and the scattered galaxies are drawn fresh at runtime
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(); W,H=1000,1500
im=Image.new('RGB',(W,H),(236,224,196)); d=ImageDraw.Draw(im)
GOLD=(196,150,64); OLIVE=(96,112,72); PLUM=(92,52,84); TEAL=(48,104,104); INK=(40,32,28); CREAM=(244,236,214)
# outer border bands
for i,(c,w) in enumerate([(INK,10),(GOLD,8),(INK,3)]): o=18+i*14; d.rectangle([o,o,W-o,H-o],outline=c,width=w)
# the central arch window: night sky, with a single bright galaxy and others drifting off
cx,cy,rx,ry=W//2,600,330,420
sky=Image.new('RGB',(W,H),(0,0,0)); sd=ImageDraw.Draw(sky)
sd.rectangle([0,0,W,H],fill=(20,26,52))
for k in range(60):  # flat colour bands, dusk to night
    t=k/59; col=tuple(int(a+(b-a)*t) for a,b in zip((198,120,96),(20,26,52))); sd.rectangle([0,int(cy-ry+k*(2*ry/60)),W,int(cy-ry+(k+1)*(2*ry/60))+1],fill=col)
mask=Image.new('L',(W,H),0); md=ImageDraw.Draw(mask); md.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=255); md.rectangle([cx-rx,cy,cx+rx,cy+ry+120],fill=255)
im.paste(sky,(0,0),mask); d=ImageDraw.Draw(im)
# the lone galaxy: an elliptical swirl of cream dots
for k in range(900):
    r=abs(rng.normal(0,1))*38; a=rng.uniform(0,2*math.pi)+r*0.06
    x=cx+r*math.cos(a)*1.6; y=cy-40+r*math.sin(a)*0.7; d.point((x,y),fill=CREAM)
d.ellipse([cx-10,cy-48,cx+10,cy-32],fill=(255,248,220))
# distant galaxies, small and fading toward the arch edge
for k in range(14):
    a=rng.uniform(0,2*math.pi); rr=rng.uniform(.45,.95)
    x=cx+rx*rr*math.cos(a)*.9; y=cy-40+ry*rr*math.sin(a)*.8
    if (x-cx)**2/rx**2+(y-cy)**2/ry**2<0.95 and y<cy+ry:
        s=int(6*(1-rr)+2); f=int(255*(1-rr*0.8)); d.ellipse([x-s*1.6,y-s*.6,x+s*1.6,y+s*.6],fill=(f,int(f*.92),int(f*.8)))
# arch frame
for w,c in [(16,INK),(8,GOLD)]: d.arc([cx-rx,cy-ry,cx+rx,cy+ry],180,360,fill=c,width=w); d.line([cx-rx,cy,cx-rx,cy+ry+120],fill=c,width=w); d.line([cx+rx,cy,cx+rx,cy+ry+120],fill=c,width=w)
# whiplash vines up both sides
def vine(x0,side):
    pts=[]; ph=rng.uniform(0,6.28)
    for k in range(200):
        t=k/199; y=H-80-t*(H-260); x=x0+side*(55*math.sin(t*11+ph)*(1-.4*t)+30*math.sin(t*23+ph*2)*t)
        pts.append((x,y))
    for w,c in [(9,INK),(5,OLIVE)]: d.line(pts,fill=c,width=w,joint='curve')
    for k in range(rng.integers(4,7)):   # leaves and lilies
        x,y=pts[int(rng.uniform(.1,.95)*199)]; L=rng.uniform(30,55); a=rng.uniform(-.8,.8)+(0 if side>0 else math.pi)
        p=[(x,y),(x+L*math.cos(a-.35),y+L*math.sin(a-.35)),(x+L*1.4*math.cos(a),y+L*1.4*math.sin(a)),(x+L*math.cos(a+.35),y+L*math.sin(a+.35))]
        d.polygon(p,fill=OLIVE,outline=INK)
    x,y=pts[-1]
    for k in range(5):
        a=-math.pi/2+(k-2)*0.45; p=[(x,y),(x+26*math.cos(a-.25),y+26*math.sin(a-.25)),(x+58*math.cos(a),y+58*math.sin(a)),(x+26*math.cos(a+.25),y+26*math.sin(a+.25))]
        d.polygon(p,fill=CREAM,outline=INK)
    d.ellipse([x-8,y-8,x+8,y+8],fill=GOLD,outline=INK)
vine(110,1); vine(W-110,-1)
# title cartouche
d.rounded_rectangle([150,1180,W-150,1330],radius=30,fill=PLUM,outline=INK,width=6); d.rounded_rectangle([166,1196,W-166,1314],radius=22,outline=GOLD,width=3)
# lettering drawn as simple geometric glyph bars (no font dependency): seven bar-letters across the cartouche, ornament
x=230
for k in range(7):
    h=rng.integers(40,70); d.rectangle([x,1255-h//2,x+14,1255+h//2],fill=CREAM); d.ellipse([x-6,1255-h//2-12,x+20,1255-h//2+6],fill=GOLD); x+=82
im=im.filter(ImageFilter.SMOOTH)
im.save('/home/claude/mayhem/pics/pic_13_nouveau.jpg',quality=92); print('ok')
