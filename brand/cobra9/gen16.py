import math
from gen9 import offset_poly,poly,cr
# a cobra in profile, S-shaped, rearing; its chest carries the market: rows of blocks, wants (left) and offers (right)
P_D=dict(bg='#0F1626',sn='#8C97AB',a='#F5B82E',a2='#7A5D1E',b='#67E8F9',b2='#25616E',eye='#0F1626',bl='#0F1626',g='#4ADE80')
P_L=dict(bg='#F4F6FB',sn='#3B4352',a='#C9650A',a2='#EBC3A0',b='#137EA6',b2='#A9D3E4',eye='#F4F6FB',bl='#F4F6FB',g='#16A34A')
CL=[(15,13),(22.5,9),(31.5,7.6),(39.8,10.6),(44.2,17.4),(43.6,26.4),(38.6,35.4),(31.4,43.4),(24.8,50.4),(23.4,56),(29.2,59.6),(41,60.2),(52,58.2),(58.4,54)]
def xs_at(poly_pts,y):
    out=[];n=len(poly_pts)
    for i in range(n):
        (x1,y1),(x2,y2)=poly_pts[i],poly_pts[(i+1)%n]
        if (y1-y)*(y2-y)<0:out.append(x1+(y-y1)*(x2-x1)/(y2-y1))
    return sorted(out)
def cobra(P,col=None,eye=True,scales=True,rowh=2.9,rgap=1.0,tilt=0):
    sn=col or P['sn']
    C=cr(CL,12);n=len(C)-1
    # travel runs head -> tail. Left of travel = the back (hood side), right of travel = the chest
    def back(t):
        base=2.9 if t<.03 else 2.9+4.6*math.sin(math.pi*min(1,(t-.03)/.52))**.7 if t<.55 else 2.6*(1-(t-.55)/.45)+.5
        return base
    def chest(t):
        if t<.03:return 2.9
        if t<.6:return 2.9+3.8*math.sin(math.pi*min(1,(t-.03)/.57))**.6
        return 2.4*(1-(t-.6)/.4)+.45
    Rp,Lp=offset_poly(C,chest,back)   # first side is the chest (inside of the curl) here
    body=f'<path d="{poly(Lp+Rp[::-1])}" fill="{sn}"/>'
    # the chest panel: from just off the centre line to just inside the chest edge, middle stretch of the neck
    i0,i1=int(n*.13),int(n*.6)
    inner=[(c[0]+(l[0]-c[0])*.45,c[1]+(l[1]-c[1])*.45) for c,l in zip(C[i0:i1],Lp[i0:i1])]
    outer=[(c[0]+(r[0]-c[0])*.84,c[1]+(r[1]-c[1])*.84) for c,r in zip(C[i0:i1],Rp[i0:i1])]
    panel=inner+outer[::-1]
    o='';y=min(p[1] for p in panel)+.6;ymax=max(p[1] for p in panel)-.4
    while y+rowh<ymax:
        X=xs_at(panel,y+rowh/2)
        if len(X)>=2:
            x0,x1=X[0],X[-1];w=x1-x0
            if w>3.2:
                mid=x0+w/2;g=.55
                o+=f'<rect x="{x0:.2f}" y="{y:.2f}" width="{mid-g-x0:.2f}" height="{rowh}" fill="{P["a"]}"/>'
                o+=f'<rect x="{mid+g:.2f}" y="{y:.2f}" width="{x1-mid-g:.2f}" height="{rowh}" fill="{P["b"]}"/>'
        y+=rowh+rgap
    clip=f'<clipPath id="cp{id(P)%991}"><path d="{poly(panel)}"/></clipPath>'
    bars=f'<g clip-path="url(#cp{id(P)%991})">{o}</g>'
    # belly scales on the lower body
    sc=''
    if scales:
        for i in range(int(n*.66),int(n*.93),4):
            c,r=C[i],Rp[i]
            sc+=f'<path d="M{c[0]+(r[0]-c[0])*.25:.2f} {c[1]+(r[1]-c[1])*.25:.2f} L{c[0]+(r[0]-c[0])*.9:.2f} {c[1]+(r[1]-c[1])*.9:.2f}" stroke="{P["bl"]}" stroke-opacity=".55" stroke-width=".8" stroke-linecap="round"/>'
    # head: blunt, pointing left, an almond eye
    (x1,y1),(x0,y0)=C[0],C[3];ang=math.degrees(math.atan2(y1-y0,x1-x0))
    hd=f'<g transform="translate({x1:.2f} {y1:.2f}) rotate({ang:.1f}) scale(1.15)"><path d="M-5 -2.9 C-1 -4.9 5.6 -4.9 8.4 -2.4 C9.8 -1.1 9.8 1.4 8.4 2.5 C5.8 4.4 -1 4.4 -5 2.9 Z" fill="{sn}"/>'
    if eye:hd+=f'<path d="M2.4 -1.5 C3.4 -2.4 5.2 -2.4 6 -1.5 C5.2 -.8 3.4 -.7 2.4 -1.5 Z" fill="{P["eye"]}"/>'
    hd+='</g>'
    return clip+body+bars+sc+hd
def M1(P):return cobra(P)
def M2(P):return cobra(P,col=P['g'])
def M3(P):return cobra(P,eye=False,scales=False)
MARKS=dict(M1=M1,M2=M2,M3=M3)
def svg(m,P,size):return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true">{MARKS[m](P)}</svg>'
if __name__=='__main__':
    h='<html><head><meta charset="utf-8"></head><body style="margin:0;padding:16px;background:#6b6f78;font-family:Inter,Arial,sans-serif;width:1060px">'
    for m,lab in (('M1','M1 · Slate, the market on its chest, small eye'),('M2','M2 · Green'),('M3','M3 · Slate, no eye, no scales')):
        h+=f'<div style="color:#fff;font:600 17px Inter,Arial;margin:6px 4px 8px">{lab}</div><div style="display:flex;gap:14px;margin-bottom:14px">'
        for P,nm in ((P_D,'dark'),(P_L,'light')):
            h+=f'<div style="background:{P["bg"]};padding:12px;border-radius:14px;display:flex;align-items:flex-end;gap:14px"><div style="width:260px;height:260px">{svg(m,P,260)}</div><div style="display:flex;flex-direction:column;gap:10px;align-items:center">{svg(m,P,64)}<div style="display:flex;align-items:center;gap:6px;color:{"#EDE8DD" if nm=="dark" else "#141A26"};font:700 15px Inter,Arial">{svg(m,P,30)}cobrakind</div></div></div>'
        h+='</div>'
    open('/tmp/cands16.html','w').write(h+'</body></html>')
