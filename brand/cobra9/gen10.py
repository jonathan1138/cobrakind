import math
from gen9 import D,L,card,helix,offset_poly,poly
# the market board is the logo; the cobra is a muted outline behind it, peering over the top, its body round the board
def board(P,top=17,rows=5,w=23.5,h=6.4,gap=2.2,cg=1.2,tilt=8):
    o='';y=top
    for i in range(rows):
        cy=y+h/2
        o+=f'<g transform="rotate(-{tilt} {32-cg} {cy:.2f})">'+card(32-cg-w,y,w,h,P['a'],P['a2'],True,tab=5)+'</g>'
        o+=f'<g transform="rotate({tilt} {32+cg} {cy:.2f})">'+card(32+cg,y,w,h,P['b'],P['b2'],False,tab=5)+'</g>'
        y+=h+gap
    return o
def mute(P,a):return f'stroke="{P["g"]}" stroke-opacity="{a}"'
def hood(P,a=.5,fill=.0):
    d='M12.5 24 C13.2 17.5 19.5 11.2 26.4 6.8 C29.4 4.9 34.6 4.9 37.6 6.8 C44.5 11.2 50.8 17.5 51.5 24'
    inner='M18.6 22 C19.6 17.6 23.6 13.4 27.8 10.6 M45.4 22 C44.4 17.6 40.4 13.4 36.2 10.6'
    f=f'<path d="{d} Z" fill="{P["g"]}" fill-opacity="{fill}" stroke="none"/>' if fill else ''
    return f+f'<path d="{d}" fill="none" {mute(P,a)} stroke-width="1.5" stroke-linecap="round"/><path d="{inner}" fill="none" {mute(P,a*.55)} stroke-width="1" stroke-linecap="round"/>'
def head(P,cx=32,cy=7.4,a=.55,s=1.0,fill=0):
    g=f'<g transform="translate({cx} {cy}) scale({s})">'
    shape='M-4.4 -.8 C-4.4 -4.2 4.4 -4.2 4.4 -.8 C4.4 2.4 2.2 4.6 0 4.6 C-2.2 4.6 -4.4 2.4 -4.4 -.8 Z'
    if fill:g+=f'<path d="{shape}" fill="{P["bg"]}" fill-opacity="{fill}"/>'
    g+=f'<path d="{shape}" fill="none" {mute(P,a)} stroke-width="1.2" stroke-linejoin="round"/>'
    g+=f'<path d="M-3.3 -1.5 L-1.5 -.4 M3.3 -1.5 L1.5 -.4" {mute(P,a*1.3)} stroke-width="1.15" stroke-linecap="round"/>'   # eyes: two narrow slits, angled in
    return g+'</g>'
def wrap(P,a=.55,y0=29,y1=54,ry=5.2,w0=3.6,w1=0.5,a0=-90,a1=410,rx=29.5):
    pts,A=helix(32,rx,ry,y0,y1,a0,a1,N=240)
    n=len(pts)-1;runs=[];cur=[];side=None
    for i,(p,ang) in enumerate(zip(pts,A)):
        f=math.sin(ang)>0
        if side is None:side=f
        if f!=side:runs.append((side,cur+[p]));cur=[p];side=f
        else:cur.append(p)
    runs.append((side,cur))
    B='';F='';k=0
    for f,R in runs:
        m=len(R);i0=k;k+=m-1
        W=lambda t,i0=i0,m=m:(w0+(w1-w0)*((i0+t*(m-1))/n))/2
        Lp,Rp=offset_poly(R,W,W)
        sh=f'<path d="{poly(Lp+Rp[::-1])}" fill="{P["g"]}" fill-opacity="{a if f else a*.45}"/>'
        if f:F+=sh
        else:B+=sh
    return B,F
def K1(P):   # outline only
    b,f=wrap(P)
    return hood(P)+b+board(P)+f+head(P,fill=1)
def K2(P):   # faint silhouette: hood barely filled
    b,f=wrap(P,a=.5)
    return hood(P,a=.42,fill=.12)+b+board(P)+f+head(P,a=.5,fill=1)
def K3(P):   # quieter still: thinner lines, fainter body
    b,f=wrap(P,a=.38,w0=2.8,w1=.4)
    return hood(P,a=.36)+b+board(P)+f+head(P,a=.42,fill=1)
MARKS=dict(K1=K1,K2=K2,K3=K3)
def svg(m,P,size):return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true">{MARKS[m](P)}</svg>'
if __name__=='__main__':
    h='<html><head><meta charset="utf-8"></head><body style="margin:0;padding:16px;background:#6b6f78;font-family:Inter,Arial,sans-serif;width:1060px">'
    for m,lab in (('K1','K1 · Outline cobra behind the board'),('K2','K2 · Faint hood silhouette'),('K3','K3 · Quietest')):
        h+=f'<div style="color:#fff;font:600 17px Inter,Arial;margin:6px 4px 8px">{lab}</div><div style="display:flex;gap:14px;margin-bottom:14px">'
        for P,nm in ((D,'dark'),(L,'light')):
            h+=f'<div style="background:{P["bg"]};padding:12px;border-radius:14px;display:flex;align-items:flex-end;gap:14px"><div style="width:260px;height:260px">{svg(m,P,260)}</div><div style="display:flex;flex-direction:column;gap:10px;align-items:center">{svg(m,P,64)}<div style="display:flex;align-items:center;gap:6px;color:{"#EDE8DD" if nm=="dark" else "#141A26"};font:700 15px Inter,Arial">{svg(m,P,30)}cobrakind</div></div></div>'
        h+='</div>'
    open('/tmp/cands10.html','w').write(h+'</body></html>')
