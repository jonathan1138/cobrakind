from gen9 import D,L
from gen10 import board,wrap
def mute(P,a):return f'stroke="{P["g"]}" stroke-opacity="{a}"'
# the hood is a heart (cobra + kind); a plain head rises from the dip between the lobes. No face.
HEART='M32 12.6 C29.2 6.8 14.2 5.4 14.2 16 C14.2 23.6 25.6 28.4 32 33.6 C38.4 28.4 49.8 23.6 49.8 16 C49.8 5.4 34.8 6.8 32 12.6 Z'
HEAD='M32 2.6 C35.7 2.6 36.8 5.4 36.4 8 C36 10.6 34.1 12.5 32 13.1 C29.9 12.5 28 10.6 27.6 8 C27.2 5.4 28.3 2.6 32 2.6 Z'
INNER='M32 17 C30 13.4 19.6 12 19.6 17.6 C19.6 21.8 26.2 25.4 32 29.4 C37.8 25.4 44.4 21.8 44.4 17.6 C44.4 12 34 13.4 32 17 Z'
def H1(P,a=.6,fo=.85):   # outlined heart hood leaning over the top rows
    b,f=wrap(P,a=.45,y0=36,y1=55,ry=5)
    hood=f'<path d="{HEART}" fill="{P["bg"]}" fill-opacity="{fo}"/><path d="{HEART}" fill="{P["g"]}" fill-opacity=".08" {mute(P,a)} stroke-width="1.4" stroke-linejoin="round"/>'
    inner=f'<path d="{INNER}" fill="none" {mute(P,a*.4)} stroke-width=".9" stroke-linejoin="round"/>'
    head=f'<path d="{HEAD}" fill="{P["bg"]}"/><path d="{HEAD}" fill="{P["g"]}" fill-opacity=".08" {mute(P,a)} stroke-width="1.3" stroke-linejoin="round"/>'
    return b+board(P,top=18)+f+hood+inner+head
def H2(P):   # soft solid heart, no outlines
    b,f=wrap(P,a=.42,y0=36,y1=55,ry=5)
    hood=f'<path d="{HEART}" fill="{P["bg"]}"/><path d="{HEART}" fill="{P["g"]}" fill-opacity=".32"/>'
    inner=f'<path d="{INNER}" fill="{P["g"]}" fill-opacity=".14"/>'
    head=f'<path d="{HEAD}" fill="{P["bg"]}"/><path d="{HEAD}" fill="{P["g"]}" fill-opacity=".42"/>'
    return b+board(P,top=18)+f+hood+inner+head
def H3(P,a=.55):   # heart hood behind the board: lobes and head above, the board in front
    b,f=wrap(P,a=.45,y0=36,y1=55,ry=5)
    hood=f'<path d="{HEART}" fill="{P["g"]}" fill-opacity=".10" {mute(P,a)} stroke-width="1.4" stroke-linejoin="round"/>'
    head=f'<path d="{HEAD}" fill="{P["g"]}" fill-opacity=".10" {mute(P,a)} stroke-width="1.3" stroke-linejoin="round"/>'
    return hood+head+b+board(P,top=18)+f
MARKS=dict(H1=H1,H2=H2,H3=H3)
def svg(m,P,size):return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true">{MARKS[m](P)}</svg>'
if __name__=='__main__':
    h='<html><head><meta charset="utf-8"></head><body style="margin:0;padding:16px;background:#6b6f78;font-family:Inter,Arial,sans-serif;width:1060px">'
    for m,lab in (('H1','H1 · Heart hood over the board, outlined'),('H2','H2 · Heart hood, soft solid'),('H3','H3 · Heart hood behind the board')):
        h+=f'<div style="color:#fff;font:600 17px Inter,Arial;margin:6px 4px 8px">{lab}</div><div style="display:flex;gap:14px;margin-bottom:14px">'
        for P,nm in ((D,'dark'),(L,'light')):
            h+=f'<div style="background:{P["bg"]};padding:12px;border-radius:14px;display:flex;align-items:flex-end;gap:14px"><div style="width:260px;height:260px">{svg(m,P,260)}</div><div style="display:flex;flex-direction:column;gap:10px;align-items:center">{svg(m,P,64)}<div style="display:flex;align-items:center;gap:6px;color:{"#EDE8DD" if nm=="dark" else "#141A26"};font:700 15px Inter,Arial">{svg(m,P,30)}cobrakind</div></div></div>'
        h+='</div>'
    open('/tmp/cands12.html','w').write(h+'</body></html>')
