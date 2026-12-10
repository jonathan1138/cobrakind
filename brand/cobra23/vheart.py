# Original coil with only its bottom eased into a soft heart V, and a thinner body.
import sys, math
sys.path.insert(0,'/home/claude/work/logo'); sys.path.insert(0,'/home/claude/cobrakind/brand/cobra18')
import bodies, logo2, glint, wrap
from gen18 import cr, ribbon
ORIG=[(44,29),(48.5,38),(46,47.5),(36,52.5),(24,51),(16,44),(15.6,36)]
SHIFT=0.0
ARCH=0.0   # right-side arch: 0 = B as was; small values round the right shoulder out and tuck the lower right in
def coil(v=0.0,tx=31.0,arch=None):
    # v=0 is the shipped coil; v>0 pulls the bottom into a soft point at x=tx, v units lower than the old bottom
    if v<=0: return ORIG
    a=ARCH if arch is None else arch; L=SHIFT   # SHIFT: move the right side (behind the cyan block) left; bottom point and left side stay put
    return [(44+1.1*a-0.8*L,29-1.0*a),(48.5+0.8*a-1.0*L,38-0.9*a),(46.2-0.3*a-0.85*L,46.6-0.4*a),(39.6-0.3*a-0.35*L,50.6+0.15*v),(tx,53.0+v),(23.2,50.4+0.1*v),(16.4,44),(15.6,36)]
def build(pts,tp,hw,t0=0.18,tk=0.13):
    P=cr(bodies.NECK+pts+tp,24); n=len(P); start=len(cr(bodies.NECK,24))-1; ntail=len(tp)*24
    d=[0.0]*n
    for i in range(n-2,-1,-1): d[i]=d[i+1]+math.dist(P[i],P[i+1])
    W=[]
    for i in range(n):
        t=max(0,i-start)/(n-1-start)
        w=bodies.HW0+(hw-bodies.HW0)*math.sin(min(1,t/0.3)*math.pi/2)
        W.append(max(t0,min(w,t0+d[i]*tk)))
    return ribbon(P,W), ribbon(P[-ntail:],W[-ntail:])
SHIP={'dark':dict(bg='#0B0F17',a='#F5B82E',ad='#665328',b='#67E8F9',bd='#306575',sn='#1A7F96',eye='#06262E'),
      'light':dict(bg='#F6F7F9',a='#B45309',ad='#E1BA9D',b='#0E7490',bd='#9FC7D3',sn='#155E75',eye='#06262E')}
P=dict(ax=21.5,ay=26.6,reach=4.2,drop=33.8)
def logo(th,v=0.0,hw=bodies.HW0+0.6,t0=0.18,tk=0.13,ang=4,gap=2.6,k=.875,x0=11.8,y0=-1.6,hx=37.6,jx=43,jy=23,cut=22,vb=60.0,bg=True):
    T=SHIP[th]; sw=53.03*k; D=logo2.D
    B,TL=build(coil(v),wrap.tailpts(P['ax'],P['ay'],P['drop'],P['reach']),hw,t0,tk)
    sn=(f'<g transform="translate({x0+sw:.3f} {y0:.3f}) scale({-k} {k})"><path d="{D["body"]}" fill="{T["sn"]}" fill-rule="evenodd"/>'
        f'{glint.eyes("dot (now)","#06262E","#4F5A66")}</g>')
    fx0=P['ax']+P.get('fxo',0.2)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="2 {y0-1.5:.2f} 60 {vb-y0:.2f}">'
      f'<defs><clipPath id="top"><rect x="-50" y="-50" width="200" height="{cut+50}"/></clipPath>'
      f'<clipPath id="tl"><rect x="{fx0:.2f}" y="25.45" width="12" height="14"/></clipPath>'
      f'<clipPath id="fr"><rect x="{hx}" y="-50" width="100" height="66.1"/><rect x="{jx}" y="-50" width="100" height="{jy+50}"/></clipPath></defs>'
      +(f'<rect x="-50" y="-50" width="200" height="200" fill="{T["bg"]}"/>' if bg else '')
      +f'<g clip-path="url(#top)">{sn}</g><path d="{B}" fill="{T["sn"]}"/>'
      f'{logo2.bars(T,gap,ang)}<g clip-path="url(#fr)">{sn}</g><path clip-path="url(#tl)" d="{TL}" fill="{T["sn"]}"/></svg>')
def ghost(th,**kw):  # bars faded, to see the body shape
    s=logo(th,**kw); i=s.index('<g transform="translate(0 -1.6)">')
    return s[:i]+'<g opacity=".25">'+s[i:].replace('</g><g clip-path="url(#fr)">','</g></g><g clip-path="url(#fr)">',1)

# ---- tail curl: crest moved right over the middle of row 3's bright tip, then the tip hangs in front and curls back left into itself
def curl_pts(cx=27.6,cy=26.2,r=1.0,wide=1.0):
    # behind row 3 up to the crest, then in front: down the right, round the bottom, back up to the left (clockwise hook)
    s=r; X=lambda dx:cx+dx*wide*s
    behind=[(17,31),(20.6,28.1),(cx-3.4,cy+0.45)]
    front=[(cx,cy),(X(2.3),cy+1.1),(X(3.2),cy+3.7*s),(X(2.6),cy+6.4*s),(X(0.5),cy+8.0*s),(X(-1.8),cy+7.6*s),(X(-2.9),cy+5.8*s),(X(-2.2),cy+4.0*s)]
    return behind,front
def build2(pts,behind,front,hw,tw=0.21,tmin=0.45):
    tp=behind+front
    P=cr(bodies.NECK+pts+tp,24); n=len(P); start=len(cr(bodies.NECK,24))-1
    d=[0.0]*n
    for i in range(n-2,-1,-1): d[i]=d[i+1]+math.dist(P[i],P[i+1])
    W=[]
    for i in range(n):
        t=max(0,i-start)/(n-1-start)
        w=bodies.HW0+(hw-bodies.HW0)*math.sin(min(1,t/0.3)*math.pi/2)
        W.append(max(tmin,min(w,tmin+d[i]*tw)))
    ic=min(range(n),key=lambda i:math.dist(P[i],front[0]))   # crest
    i0=max(0,ic-18)
    return ribbon(P,W), ribbon(P[i0:],W[i0:])
def bartop(x): return 27.67-0.0698*(x-27)
def tlclip(cx,lead=1.5,roll=0.55):
    # in front: anything above row 3's top edge (below row 2), plus everything right of a short slanted edge where the body rolls over the bar
    # everything from y=25.45 down, minus a strip just under row 3's top edge left of a slanted line (where the body is still behind the bar)
    a=cx-lead; h=3.0; b=a+roll*h
    return (f'M-50 25.45H200V80H-50Z M-50 {bartop(-50):.2f}L{a:.2f} {bartop(a):.2f}L{b:.2f} {bartop(a)+h:.2f}L-50 {bartop(-50)+h:.2f}Z')
def logo2c(th,lead=1.5,roll=0.55,v=2.6,hw=2.5,curl=None,tw=0.21,tmin=0.45,ang=4,gap=2.6,k=.875,x0=11.8,y0=-1.6,hx=37.6,jx=43,jy=23,cut=22,vb=60.6,bg=True,ghost=False):
    T=SHIP[th]; sw=53.03*k; D=logo2.D
    be,fr=curl_pts(**(curl or {}))
    B,TL=build2(coil(v),be,fr,hw,tw,tmin)
    sn=(f'<g transform="translate({x0+sw:.3f} {y0:.3f}) scale({-k} {k})"><path d="{D["body"]}" fill="{T["sn"]}" fill-rule="evenodd"/>'
        f'{glint.eyes("dot (now)","#06262E","#4F5A66")}</g>')
    bars=logo2.bars(T,gap,ang)
    if ghost: bars=f'<g opacity=".25">{bars}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="2 {y0-1.5:.2f} 60 {vb-y0:.2f}">'
      f'<defs><clipPath id="top"><rect x="-50" y="-50" width="200" height="{cut+50}"/></clipPath>'
      f'<clipPath id="tl"><path clip-rule="evenodd" d="{tlclip(fr[0][0],lead,roll)}"/></clipPath>'
      f'<clipPath id="fr"><rect x="{hx}" y="-50" width="100" height="66.1"/><rect x="{jx}" y="-50" width="100" height="{jy+50}"/></clipPath></defs>'
      +(f'<rect x="-50" y="-50" width="200" height="200" fill="{T["bg"]}"/>' if bg else '')
      +f'<g clip-path="url(#top)">{sn}</g><path d="{B}" fill="{T["sn"]}"/>'
      f'{bars}<g clip-path="url(#fr)">{sn}</g><path clip-path="url(#tl)" d="{TL}" fill="{T["sn"]}"/></svg>')

# ---- no curl: the tip comes over the top of row 3 and falls naturally down and away to the left
def fall_pts(cx=27.2,cy=26.2,sweep=1.0,drop=1.0):
    behind=[(17,31),(20.6,28.1),(cx-3.4,cy+0.45)]
    f=lambda dx,dy:(cx+dx,cy+dy*drop)
    front=[(cx,cy),f(2.0,1.0),f(2.7-0.3*sweep,3.4),f(2.0-1.0*sweep,5.8),f(0.6-2.2*sweep,7.7)]
    return behind,front
_cp=curl_pts
def logo_fall(th,fall=None,**kw):
    global curl_pts
    import vheart as M
    M.curl_pts=lambda **c: fall_pts(**(fall or {}))
    try: return M.logo2c(th,**kw)
    finally: M.curl_pts=_cp

_n=[0]
def uniq(s):  # unique clip ids so several logos can share one page
    _n[0]+=1; k=_n[0]
    for i in ('top','tl','fr'): s=s.replace(f'id="{i}"',f'id="{i}{k}"').replace(f'url(#{i})',f'url(#{i}{k})')
    return s

# ---- v3: along the top of row 3 to the middle of its bright tip, drop straight down in front, slight fall left, short tip
def drop_pts(cx=28.0,cy=26.4,fall=1.0,end=5.4):
    behind=[(17,31),(20.6,28.1),(cx-4.2,cy+0.35)]
    front=[(cx,cy),(cx+1.0,cy+1.0),(cx+1.25,cy+2.6),(cx+1.0-0.4*fall,cy+0.5+end*0.75),(cx+0.4-1.2*fall,cy+end)]
    return behind,front
def logo_drop(th,drop=None,**kw):
    import vheart as M
    M.curl_pts=lambda **c: drop_pts(**(drop or {}))
    try: return M.logo2c(th,**kw)
    finally: M.curl_pts=_cp
