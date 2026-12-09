# Clean rebuild of the licensed VectorStock 56905917 cobra: stripes removed, retraced, eye kept as its own shape.
import re, sys, json, numpy as np, cairosvg, io, potrace
from PIL import Image
from scipy import ndimage as nd
SRC=sys.argv[1]; OUT=sys.argv[2]
svg=open(SRC).read()
dark=[m for m in re.findall(r'<path class="([^"]+)" d="([^"]+)"',svg)]
cls_dark=re.search(r'\.(uuid-[0-9a-f-]+) \{\s*fill: #3b4451',svg).group(1)
paths=[d for c,d in dark if c==cls_dark]
main=paths[0]; tails=paths[1:]
i=main.index('ZM14.31'); body=main[:i+1]; eye=main[i+1:]
S=40; W,H=53.03,64
def raster(ds):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -3 {W+6} {H+6}" width="{int((W+6)*S)}" height="{(H+6)*S}"><rect x="-3" y="-3" width="100%" height="100%" fill="#fff"/>'+''.join(f'<path d="{d}" fill="#000"/>' for d in ds)+'</svg>'
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert('L')
    return np.asarray(im)<128
m=raster([body]+tails)
r=22; yy,xx=np.mgrid[-r:r+1,-r:r+1]; disk=(xx*xx+yy*yy)<=r*r
pad=40; mp=np.pad(m,pad)
c=nd.binary_closing(mp,structure=disk)[pad:-pad,pad:-pad]|m
def boxclose(mask,x0,y0,x1,y1,rr):
    Y0,Y1,X0,X1=[int((v+3)*S) for v in (y0,y1,x0,x1)]
    yy,xx=np.mgrid[-rr:rr+1,-rr:rr+1]; dk=(xx*xx+yy*yy)<=rr*rr
    sub=np.pad(mask[Y0-rr*2:Y1+rr*2,X0-rr*2:X1+rr*2],rr)
    cl=nd.binary_closing(sub,structure=dk)[rr:-rr,rr:-rr]
    out=mask.copy(); out[Y0:Y1,X0:X1]|=cl[rr*2:-rr*2,rr*2:-rr*2]; return out
from skimage.morphology import convex_hull_image
def boxhull(mask,x0,y0,x1,y1):
    Y0,Y1,X0,X1=[int((v+3)*S) for v in (y0,y1,x0,x1)]
    out=mask.copy(); sub=mask[Y0:Y1,X0:X1]
    if sub.any(): out[Y0:Y1,X0:X1]|=convex_hull_image(sub)
    return out
c_pre=c.copy(); c=boxhull(c,0,9.5,6,16.5)      # fill the snout notch...
far=c&~c_pre                                    # ...and keep it as the far eye
c=boxhull(c,9,0.6,19,4.2)      # dent on top of the head
g1=nd.gaussian_filter(c.astype(float),8); g2=nd.gaussian_filter(c.astype(float),44)
yy2,xx2=np.mgrid[0:c.shape[0],0:c.shape[1]]
wgt=np.clip(((xx2/S-3-17)/4),0,1)  # head (x<17) keeps detail, body smooth; ramp over 4 units
wgt=np.maximum(wgt,np.clip((yy2/S-3-21)/3,0,1))
gm=nd.gaussian_filter(c.astype(float),18); w0=np.clip((xx2/S-3-7)/2,0,1)
c=((g1*(1-w0)+gm*w0)*(1-wgt)+g2*wgt)>.5
def f(p): return f'{p.x/S-3:.3f},{p.y/S-3:.3f}'
def trace(mask,turd=50):
    pl=potrace.Bitmap(~mask).trace(turdsize=turd,alphamax=1.0,opticurve=True,opttolerance=0.2)
    out=[]
    for cv in pl:
        s='M'+f(cv.start_point)
        for sg in cv.segments:
            s+=(' L'+f(sg.c)+' L'+f(sg.end_point)) if sg.is_corner else (' C'+f(sg.c1)+' '+f(sg.c2)+' '+f(sg.end_point))
        out.append(s+'Z')
    return ' '.join(out)
far=nd.gaussian_filter(far.astype(float),3)>.5
bm=potrace.Bitmap(~c)
pl=bm.trace(turdsize=50,alphamax=1.0,opticurve=True,opttolerance=0.2)
def f(p): return f'{p.x/S-3:.3f},{p.y/S-3:.3f}'
out=[]
for cv in pl:
    s='M'+f(cv.start_point)
    for sg in cv.segments:
        if sg.is_corner: s+=' L'+f(sg.c)+' L'+f(sg.end_point)
        else: s+=' C'+f(sg.c1)+' '+f(sg.c2)+' '+f(sg.end_point)
    out.append(s+'Z')
json.dump({'body':' '.join(out),'far':trace(far,10),'eye':eye,'w':W,'h':H},open(OUT,'w'))
print(len(pl),'curves', sum(len(cv.segments) for cv in pl),'segments')
