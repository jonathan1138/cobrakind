import math
from gen9 import D,L,card,helix,offset_poly,poly
from gen10 import board,wrap
def mute(P,a):return f'stroke="{P["g"]}" stroke-opacity="{a}"'
# hood seen from the front, leaning toward you: wide flare, narrowing into the neck
def hood_path(cx,top,w,mid,bot,neck):
    return (f'M{cx} {top} C{cx+w*.55} {top} {cx+w} {mid-6} {cx+w} {mid} C{cx+w} {mid+6} {cx+neck+3} {bot-4} {cx+neck} {bot} '
            f'L{cx-neck} {bot} C{cx-neck-3} {bot-4} {cx-w} {mid+6} {cx-w} {mid} C{cx-w} {mid-6} {cx-w*.55} {top} {cx} {top} Z')
def head(P,cx,cy,s,a):
    # foreshortened: broad crown toward you, short snout; slit eyes set wide; muted lines only, dark fill so it sits in front
    g=f'<g transform="translate({cx} {cy}) scale({s})">'
    sh='M-5.6 -2.2 C-5.4 -5.6 5.4 -5.6 5.6 -2.2 C5.8 .8 3.6 4.4 0 4.8 C-3.6 4.4 -5.8 .8 -5.6 -2.2 Z'
    g+=f'<path d="{sh}" fill="{P["bg"]}" stroke="none"/><path d="{sh}" fill="{P["g"]}" fill-opacity=".10" {mute(P,a)} stroke-width="1.1" stroke-linejoin="round"/>'
    g+=f'<path d="M-4.2 -1.1 L-1.7 .1 M4.2 -1.1 L1.7 .1" {mute(P,min(1,a*1.6))} stroke-width="1.2" stroke-linecap="round"/>'
    g+=f'<path d="M-2.6 -4.1 C-1 -3.3 1 -3.3 2.6 -4.1" fill="none" {mute(P,a*.6)} stroke-width=".7" stroke-linecap="round"/>'
    g+=f'<path d="M-.8 2.9 L-.5 2.6 M.8 2.9 L.5 2.6" {mute(P,a*.8)} stroke-width=".6" stroke-linecap="round"/>'
    return g+'</g>'
def R1(P,ha=.62,fo=.82):
    # the hood rises out of the board and leans forward over the top rows
    b,f=wrap(P,a=.5,y0=36,y1=55,ry=5)
    hp=hood_path(32,3,17.5,16,31,4.2)
    hood=f'<path d="{hp}" fill="{P["bg"]}" fill-opacity="{fo}"/><path d="{hp}" fill="{P["g"]}" fill-opacity=".07" {mute(P,ha)} stroke-width="1.3" stroke-linejoin="round"/>'
    inner=f'<path d="M22.5 19.5 C23.4 25 27.4 28.6 29.6 30 M41.5 19.5 C40.6 25 36.6 28.6 34.4 30" fill="none" {mute(P,ha*.45)} stroke-width=".9" stroke-linecap="round"/>'
    return b+board(P,top=18)+f+hood+inner+head(P,32,9.2,1.18,ha)
def R2(P):   # quieter hood, see more of the board through it
    return R1(P,ha=.5,fo=.62)
def R3(P,ha=.6):
    # just the head and the top of the hood come over the board's top edge; the rest stays behind
    b,f=wrap(P,a=.5,y0=34,y1=55,ry=5)
    hp=hood_path(32,4,18,15,30,4.2)
    behind=f'<path d="{hp}" fill="{P["g"]}" fill-opacity=".06" {mute(P,ha*.7)} stroke-width="1.2" stroke-linejoin="round"/>'
    clip=f'<clipPath id="hc{id(P)%997}"><rect x="0" y="0" width="64" height="21"/></clipPath>'
    front=f'<g clip-path="url(#hc{id(P)%997})"><path d="{hp}" fill="{P["bg"]}" fill-opacity=".85"/><path d="{hp}" fill="none" {mute(P,ha)} stroke-width="1.3"/></g>'
    return clip+behind+b+board(P,top=16)+f+front+head(P,32,10,1.25,ha)
MARKS=dict(R1=R1,R2=R2,R3=R3)
def svg(m,P,size):return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true">{MARKS[m](P)}</svg>'
if __name__=='__main__':
    h='<html><head><meta charset="utf-8"></head><body style="margin:0;padding:16px;background:#6b6f78;font-family:Inter,Arial,sans-serif;width:1060px">'
    for m,lab in (('R1','R1 · Hood rises out and leans over the board'),('R2','R2 · Same, see-through hood'),('R3','R3 · Head over the top edge, hood behind')):
        h+=f'<div style="color:#fff;font:600 17px Inter,Arial;margin:6px 4px 8px">{lab}</div><div style="display:flex;gap:14px;margin-bottom:14px">'
        for P,nm in ((D,'dark'),(L,'light')):
            h+=f'<div style="background:{P["bg"]};padding:12px;border-radius:14px;display:flex;align-items:flex-end;gap:14px"><div style="width:260px;height:260px">{svg(m,P,260)}</div><div style="display:flex;flex-direction:column;gap:10px;align-items:center">{svg(m,P,64)}<div style="display:flex;align-items:center;gap:6px;color:{"#EDE8DD" if nm=="dark" else "#141A26"};font:700 15px Inter,Arial">{svg(m,P,30)}cobrakind</div></div></div>'
        h+='</div>'
    open('/tmp/cands11.html','w').write(h+'</body></html>')
