from gen9 import D,L
from gen10 import board,wrap
def mute(P,a):return f'stroke="{P["g"]}" stroke-opacity="{a}"'
# one silhouette: small head on top, the hood flaring wide, tapering into the neck. No face.
# hood: tall rounded flare, widest a little above the middle, drawing in to the neck; the head is a low dome on its crown
HOOD='M32 4.2 C41.2 4.2 49.4 9.8 49.4 17.2 C49.4 23.8 41.6 28.2 36.2 33.2 L27.8 33.2 C22.4 28.2 14.6 23.8 14.6 17.2 C14.6 9.8 22.8 4.2 32 4.2 Z'
HEADC='M26.6 7.2 C26.6 2.8 37.4 2.8 37.4 7.2 C37.4 10.6 35 12.8 32 13.4 C29 12.8 26.6 10.6 26.6 7.2 Z'
RIBS='M19.4 17.6 C19.6 22.2 25.6 26.2 29.4 31 M44.6 17.6 C44.4 22.2 38.4 26.2 34.6 31'
def P1(P,a=.6,fo=.85):   # outlined hood leaning over the top rows
    b,f=wrap(P,a=.45,y0=36,y1=55,ry=5)
    o=f'<path d="{HOOD}" fill="{P["bg"]}" fill-opacity="{fo}"/><path d="{HOOD}" fill="{P["g"]}" fill-opacity=".08" {mute(P,a)} stroke-width="1.4" stroke-linejoin="round"/><path d="{RIBS}" fill="none" {mute(P,a*.45)} stroke-width=".9" stroke-linecap="round"/>'
    o+=f'<path d="{HEADC}" fill="{P["bg"]}"/><path d="{HEADC}" fill="{P["g"]}" fill-opacity=".10" {mute(P,a)} stroke-width="1.3" stroke-linejoin="round"/>'
    return b+board(P,top=18)+f+o
def P2(P):   # soft solid hood, head a shade lighter
    b,f=wrap(P,a=.42,y0=36,y1=55,ry=5)
    o=f'<path d="{HOOD}" fill="{P["bg"]}"/><path d="{HOOD}" fill="{P["g"]}" fill-opacity=".30"/><path d="{RIBS}" fill="none" stroke="{P["bg"]}" stroke-opacity=".5" stroke-width="1.1" stroke-linecap="round"/>'
    o+=f'<path d="{HEADC}" fill="{P["bg"]}"/><path d="{HEADC}" fill="{P["g"]}" fill-opacity=".45"/>'
    return b+board(P,top=18)+f+o
def P3(P,a=.55):   # hood behind the board: head and flare above, board in front
    b,f=wrap(P,a=.45,y0=36,y1=55,ry=5)
    o=f'<path d="{HOOD}" fill="{P["g"]}" fill-opacity=".12" {mute(P,a)} stroke-width="1.4" stroke-linejoin="round"/>'
    o+=f'<path d="{HEADC}" fill="{P["bg"]}"/><path d="{HEADC}" fill="{P["g"]}" fill-opacity=".12" {mute(P,a)} stroke-width="1.3" stroke-linejoin="round"/>'
    return o+b+board(P,top=18)+f
MARKS=dict(P1=P1,P2=P2,P3=P3)
def svg(m,P,size):return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true">{MARKS[m](P)}</svg>'
if __name__=='__main__':
    h='<html><head><meta charset="utf-8"></head><body style="margin:0;padding:16px;background:#6b6f78;font-family:Inter,Arial,sans-serif;width:1060px">'
    for m,lab in (('P1','P1 · Hood over the board, outlined'),('P2','P2 · Hood, soft solid'),('P3','P3 · Hood behind the board')):
        h+=f'<div style="color:#fff;font:600 17px Inter,Arial;margin:6px 4px 8px">{lab}</div><div style="display:flex;gap:14px;margin-bottom:14px">'
        for P,nm in ((D,'dark'),(L,'light')):
            h+=f'<div style="background:{P["bg"]};padding:12px;border-radius:14px;display:flex;align-items:flex-end;gap:14px"><div style="width:260px;height:260px">{svg(m,P,260)}</div><div style="display:flex;flex-direction:column;gap:10px;align-items:center">{svg(m,P,64)}<div style="display:flex;align-items:center;gap:6px;color:{"#EDE8DD" if nm=="dark" else "#141A26"};font:700 15px Inter,Arial">{svg(m,P,30)}cobrakind</div></div></div>'
        h+='</div>'
    open('/tmp/cands13.html','w').write(h+'</body></html>')
