import sys, math, io
sys.path.insert(0,'/home/claude/work/logo'); sys.path.insert(0,'/home/claude/cobrakind/brand/cobra18')
import bodies, logo2
from gen18 import cr, ribbon
COIL=[(44,29),(48.5,38),(46,47.5),(36,52.5),(24,51),(16,44),(15.6,36)]
def tailpts(ax=22.5,ay=26.2,drop=34.2,reach=3.4):
    # up behind row 3, over its top edge in the gap, then down in front of it
    return [(17,31),(ax-3.2,ay+1.6),(ax,ay),(ax+reach*0.75,ay+0.55),(ax+reach,ay+2.8),(ax+reach+0.2,ay+5.6),(ax+reach-0.3,drop)]
def build(tp):
    P=cr(bodies.NECK+COIL+tp,24); n=len(P); start=len(cr(bodies.NECK,24))-1; W=[]
    ntail=len(tp)*24
    d=[0.0]*n
    for i in range(n-2,-1,-1): d[i]=d[i+1]+math.dist(P[i],P[i+1])
    for i in range(n):
        t=max(0,i-start)/(n-1-start)
        w=bodies.HW0+0.6*math.sin(min(1,t/0.3)*math.pi/2) if t<0.3 else bodies.HW0+0.6
        W.append(max(0.18,min(w,0.18+d[i]*0.13)))
    return ribbon(P,W), ribbon(P[-ntail:],W[-ntail:])
def logo(th,ang=4,gap=2.6,k=.875,x0=11.8,y0=-1.6,hx=37.6,jx=43,jy=23,cut=22,ax=22.5,ay=26.2,drop=34.2,reach=3.4):
    T=logo2.TH[th]; sw=53.03*k; D=logo2.D
    B,TL=build(tailpts(ax,ay,drop,reach))
    sn=(f'<g transform="translate({x0+sw:.3f} {y0:.3f}) scale({-k} {k})"><path d="{D["body"]}" fill="{T["sn"]}" fill-rule="evenodd"/>'
        f'<path d="{D["eye"]}" fill="{T["eye"]}"/><path d="{D["far"]}" fill="{T["eye"]}"/></g>')
    fx0=ax+0.2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="2 {y0-1.5:.2f} 60 {60-y0:.2f}">'
      f'<defs><clipPath id="top"><rect x="-50" y="-50" width="200" height="{cut+50}"/></clipPath>'
      f'<clipPath id="tl"><rect x="{fx0:.2f}" y="25.45" width="12" height="14"/></clipPath>'
      f'<clipPath id="fr"><rect x="{hx}" y="-50" width="100" height="66.1"/><rect x="{jx}" y="-50" width="100" height="{jy+50}"/></clipPath></defs>'
      f'<rect x="-50" y="-50" width="200" height="200" fill="{T["bg"]}"/>'
      f'<g clip-path="url(#top)">{sn}</g><path d="{B}" fill="{T["sn"]}"/>'
      f'{logo2.bars(T,gap,ang)}<g clip-path="url(#fr)">{sn}</g><path clip-path="url(#tl)" d="{TL}" fill="{T["sn"]}"/></svg>')
