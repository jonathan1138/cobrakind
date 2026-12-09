import math, sys
sys.path.insert(0,'/home/claude/cobrakind/brand/cobra18')
from gen18 import cr, ribbon
import logo2
D=logo2.D
NECK=[(31.4,12),(33.3,18),(36.0,22)]          # centreline of the licensed neck where the new body joins
HW0=2.95
BODIES={
 'S loop (now)':None,
 'C curl':[(28,29),(19,36),(13,45),(17,53),(28,57),(41,56.5)],
 'C wrap':[(27,29),(15,33),(6,41),(4.5,50),(11,57),(23,59.5),(36,58)],
 'straight drop':[(37.8,27),(38.4,34),(37,42),(33.5,49),(27.5,54),(21,55.5)],
 'tail out right':[(41.5,31),(46.5,40),(51.5,47.5),(57.5,52.5),(64.5,54.5)],
 'coil':[(44,29),(48.5,38),(46,47.5),(36,52.5),(24,51),(16,44),(16,35),(22,29.5)],
}
def body_path(pts):
    P=cr(NECK+pts,24); n=len(P)
    start=len(cr(NECK,24))-1            # where the new part begins
    W=[]
    for i in range(n):
        t=max(0,(i-start))/(n-1-start)
        w=HW0+0.6*math.sin(min(1,t/0.45)*math.pi/2) if t<0.45 else (HW0+0.6)*(1-((t-0.45)/0.55)**1.6)
        W.append(max(0.25,w))
    return ribbon(P,W)
def logo(th,body,ang=4,gap=2.6,k=.875,x0=11.8,y0=-1.6,hx=37.6,jx=43,jy=23,T=None,cut=22):
    T=T or logo2.TH[th]; sw=53.03*k
    eyes=f'<path d="{D["eye"]}" fill="{T["eye"]}"/><path d="{D["far"]}" fill="{T["eye"]}"/>'
    sn=f'<g transform="translate({x0+sw:.3f} {y0:.3f}) scale({-k} {k})"><path d="{D["body"]}" fill="{T["sn"]}" fill-rule="evenodd"/>{eyes}</g>'
    pts=BODIES[body]
    if pts is None:
        back=f'<g clip-path="url(#bk)">{sn}</g>'
    else:
        back=f'<g clip-path="url(#top)">{sn}</g><path d="{body_path(pts)}" fill="{T["sn"]}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 {y0-1.5:.2f} 67 {63-y0:.2f}">'
      f'<defs><clipPath id="bk"><rect x="-50" y="-50" width="200" height="104.7"/></clipPath>'
      f'<clipPath id="top"><rect x="-50" y="-50" width="200" height="{cut+50}"/></clipPath>'
      f'<clipPath id="fr"><rect x="{hx}" y="-50" width="100" height="66.1"/><rect x="{jx}" y="-50" width="100" height="{jy+50}"/></clipPath></defs>'
      f'<rect x="-50" y="-50" width="200" height="200" fill="{T["bg"]}"/>'
      f'{back}{logo2.bars(T,gap,ang)}<g clip-path="url(#fr)">{sn}</g></svg>')
