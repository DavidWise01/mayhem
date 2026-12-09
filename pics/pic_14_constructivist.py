# picture 14 · style: constructivist poster (red, black and cream; hard diagonals; circles and bars) · rendered in code to a .jpg
# ornament: the shower's branching, the bar angles and the speck positions are drawn fresh at runtime
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(); W,H=1000,1414
CREAM=(236,226,200); RED=(196,36,32); BLACK=(22,20,20); GREY=(150,140,124)
im=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(im)
# paper grain
a=np.asarray(im).astype(float); a*= (0.96+0.05*rng.random((H,W,1))); im=Image.fromarray(np.uint8(np.clip(a,0,255))); d=ImageDraw.Draw(im)
# big red disc, off-centre top right: the sky
d.ellipse([430,120,980,670],fill=RED)
# black diagonal band from top left to bottom right: the path of the primary
ang=math.radians(rng.uniform(56,64)); L=2000; cx,cy=330,250
def band(x0,y0,ang,w,col):
    dx,dy=math.cos(ang),math.sin(ang); nx,ny=-dy,dx
    d.polygon([(x0-nx*w,y0-ny*w),(x0+nx*w,y0+ny*w),(x0+nx*w+dx*L,y0+ny*w+dy*L),(x0-nx*w+dx*L,y0-ny*w+dy*L)],fill=col)
band(cx-math.cos(ang)*400,cy-math.sin(ang)*400,ang,34,BLACK)
# the cascade: binary branching of red and black wedges below the impact point
ix,iy=cx+math.cos(ang)*300, cy+math.sin(ang)*300
pts=[(ix,iy,ang)]
for lvl in range(7):
    nxt=[]
    for (x,y,a0) in pts:
        for s in (-1,1):
            a1=a0+s*rng.uniform(.12,.32)/(1+lvl*.25); ln=160/(1+lvl*.45)
            x1,y1=x+math.cos(a1)*ln, y+math.sin(a1)*ln
            d.line([(x,y),(x1,y1)],fill=RED if lvl%2 else BLACK,width=max(2,int(14/(1+lvl))))
            nxt.append((x1,y1,a1))
    pts=nxt
for (x,y,_) in pts: d.ellipse([x-4,y-4,x+4,y+4],fill=BLACK)
# horizontal bars: the ground and the detector array
d.rectangle([0,1180,W,1196],fill=BLACK)
for k in range(14):
    x=40+k*68; d.rectangle([x,1150,x+36,1180],fill=RED if k%3==0 else BLACK)
# a white balloon with its basket, small, at left: Hess
d.ellipse([90,520,170,600],outline=BLACK,width=6); d.line([(130,600),(130,640)],fill=BLACK,width=3); d.rectangle([118,640,142,656],fill=BLACK)
# lettering-as-blocks (no font): three stacked bars and a slanted bar, ornament
d.rectangle([60,1240,520,1290],fill=RED); d.rectangle([60,1300,380,1330],fill=BLACK); d.rectangle([60,1340,460,1352],fill=BLACK)
d.polygon([(600,1240),(940,1240),(900,1352),(560,1352)],fill=BLACK); d.ellipse([700,1262,790,1330],fill=CREAM)
im=im.filter(ImageFilter.SMOOTH)
im.save('/home/claude/mayhem/pics/pic_14_constructivist.jpg',quality=92); print('ok')
