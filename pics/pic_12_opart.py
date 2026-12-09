# picture 12 · style: Op art (black-and-white stripes, moiré, optical vibration) · rendered in code to a .jpg
# ornament: the hidden masses' positions and weights are drawn fresh at every run (no seed fixed)
import numpy as np
from PIL import Image
rng=np.random.default_rng()
W,H=1500,1000
y,x=np.mgrid[0:H,0:W].astype(float)
# invisible masses: a lensing deflection field (point masses with a soft core)
M=[(rng.uniform(.25,.75)*W, rng.uniform(.3,.7)*H, rng.uniform(.6,1.0)*9000, rng.uniform(40,90)) for _ in range(rng.integers(2,4))]
dx=np.zeros_like(x); dy=np.zeros_like(y)
for (mx,my,k,c) in M:
    rx,ry=x-mx,y-my; r2=rx*rx+ry*ry+c*c
    dx-=k*rx/r2; dy-=k*ry/r2
X,Y=x+dx,y+dy
# concentric stripes from a far centre plus straight bands: the "background galaxy field"
f1=np.sin(2*np.pi*Y/22.0)
f2=np.sin(2*np.pi*np.hypot(X-W*1.4,Y+H*.6)/26.0)
v=np.where(X<W*0.5+80*np.sin(Y/140), f1, f2)
img=(v>0).astype(float)
# a thin red line where the deflection is strongest: the only colour, the critical curve
mag=np.hypot(dx,dy); edge=np.abs(mag-np.percentile(mag,97))<0.6
rgb=np.stack([img,img,img],-1)*np.array([.95,.93,.90])+(1-np.stack([img]*3,-1))*np.array([.06,.06,.07])
rgb[edge]=np.array([.85,.12,.12])
Image.fromarray(np.uint8(np.clip(rgb,0,1)*255)).save('/home/claude/mayhem/pics/pic_12_opart.jpg',quality=93)
print('masses',len(M))
