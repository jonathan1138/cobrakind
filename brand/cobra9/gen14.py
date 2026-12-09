import math
from gen9 import D,L,card,helix,offset_poly,poly,cr
from gen10 import wrap
def rows(P,widths,top,h,gap,cg=1.2,tilt=6,tab=4.2):
    o='';y=top
    for w in widths:
        cy=y+h/2
        o+=f'<g transform="rotate(-{tilt} {32-cg} {cy:.2f})">'+card(32-cg-w,y,w,h,P['a'],P['a2'],True,tab=tab,r=1.2)+'</g>'
        o+=f'<g transform="rotate({tilt} {32+cg} {cy:.2f})">'+card(32+cg,y,w,h,P['b'],P['b2'],False,tab=tab,r=1.2)+'</g>'
        y+=h+gap
    return o
def S1(P):
    # the market IS the hood: row lengths swell and narrow like a spread hood; a plain head on top, the tail curling out below
    W=[7.5,13.5,17.5,19.5,19.5,17,13,8.5]
    head=f'<path d="M26.8 10.6 C26.8 5.2 37.2 5.2 37.2 10.6 C37.2 12.4 35.6 13.6 32 13.8 C28.4 13.6 26.8 12.4 26.8 10.6 Z" fill="{P["g"]}" fill-opacity=".55"/>'
    tail=cr([(32,56),(33.5,59.2),(38,60.6),(44,59.4),(47.5,56.4)],10)
    Lp,Rp=offset_poly(tail,lambda t:1.4*(1-t)+.25,lambda t:1.4*(1-t)+.25)
    t=f'<path d="{poly(Lp+Rp[::-1])}" fill="{P["g"]}" fill-opacity=".55"/>'
    return head+rows(P,W,14.6,4.3,1.35)+t
def S2(P):
    # a large muted cobra shadow behind the board: coils at the base, neck up the right, hood spread over the top right
    C=cr([(10,58),(20,61),(36,61.5),(52,59.5),(57,54),(54,47),(50,38),(50.5,28),(52.5,20),(51.5,13)],10)
    n=len(C)-1
    def wl(t):return 1.6+3.4*min(1,t*3)
    Lp,Rp=offset_poly(C,wl,wl)
    body=f'<path d="{poly(Lp+Rp[::-1])}" fill="{P["g"]}" fill-opacity=".26"/>'
    hood=f'<path d="M51.5 2.8 C58.6 2.8 63.2 8.6 62.6 14.6 C62.1 19.6 57.6 22.6 54.6 25.6 L48.4 25.6 C45.4 22.6 40.9 19.6 40.4 14.6 C39.8 8.6 44.4 2.8 51.5 2.8 Z" fill="{P["g"]}" fill-opacity=".30"/>'
    head=f'<path d="M47.8 6.6 C47.8 2.6 55.2 2.6 55.2 6.6 C55.2 8.6 53.6 9.8 51.5 10.2 C49.4 9.8 47.8 8.6 47.8 6.6 Z" fill="{P["g"]}" fill-opacity=".38"/>'
    from gen10 import board
    return body+hood+head+board(P,top=17,w=22,h=6.2,gap=2.1)
MARKS=dict(S1=S1,S2=S2)
def svg(m,P,size):return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true">{MARKS[m](P)}</svg>'
if __name__=='__main__':
    h='<html><head><meta charset="utf-8"></head><body style="margin:0;padding:16px;background:#6b6f78;font-family:Inter,Arial,sans-serif;width:1060px">'
    for m,lab in (('S1','1 · The market is the hood: the rows swell and narrow like a spread hood'),('S2','2 · A cobra shadow behind the board, coiled at the base, hood up at the top right')):
        h+=f'<div style="color:#fff;font:600 17px Inter,Arial;margin:6px 4px 8px">{lab}</div><div style="display:flex;gap:14px;margin-bottom:14px">'
        for P,nm in ((D,'dark'),(L,'light')):
            h+=f'<div style="background:{P["bg"]};padding:12px;border-radius:14px;display:flex;align-items:flex-end;gap:14px"><div style="width:260px;height:260px">{svg(m,P,260)}</div><div style="display:flex;flex-direction:column;gap:10px;align-items:center">{svg(m,P,64)}<div style="display:flex;align-items:center;gap:6px;color:{"#EDE8DD" if nm=="dark" else "#141A26"};font:700 15px Inter,Arial">{svg(m,P,30)}cobrakind</div></div></div>'
        h+='</div>'
    open('/tmp/cands14.html','w').write(h+'</body></html>')
