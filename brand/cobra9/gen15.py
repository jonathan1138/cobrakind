import math,sys
sys.path.insert(0,'/home/claude/work/logo')
from gen7 import V3,D as D7,L as L7
from gen9 import offset_poly,poly,cr
# board: exactly the current logo board (V3), shrunk into the lower part of the box; the cobra is one solid slate shape
D=dict(D7,sn='#8C97AB',bl='#0F1626')
L=dict(L7,sn='#3B4352',bl='#F4F6FB')
BT='translate(7.2 13.6) scale(.79)'
def board(P):return f'<g transform="{BT}">{V3(P)}</g>'
def snake(P,eye=True,belly=.55):
    # centre line: tail curls at the bottom right in front of the board, sweeps left across the bottom rows,
    # slips behind the board at the left edge, comes out at the top right, and arches over the board to strike
    pts=[(57.2,55.4),(55.6,59.6),(50,61.4),(41,60.2),(30,58.4),(19,56.6),(10.6,54.2),(6.2,49.6),
         (12,44),(28,36),(46,28),(56.5,24),(60,17.5),(57.6,10.6),(50.4,6.2),(41.4,5.8),(33.2,8.6)]
    C=cr(pts,10);n=len(C)-1
    def w(t):  # half width: thin tail, full body, the neck swelling a little into a hood behind the head
        base=.5+2.6*min(1,t/.22)
        hood=2.8*math.exp(-((t-.9)/.055)**2)
        return base+hood
    kf=next(i for i,p in enumerate(C) if p[0]<8 and i>n*.3)   # where it slips behind (left edge)
    def ribbon(a,b):
        R=C[a:b+1];m=len(R)-1
        Lp,Rp=offset_poly(R,lambda t:w((a+t*m)/n),lambda t:w((a+t*m)/n))
        return Lp,Rp,f'<path d="{poly(Lp+Rp[::-1])}" fill="{P["sn"]}"/>'
    Lf,Rf,front=ribbon(0,kf);Lb,Rb,back=ribbon(kf,n)
    # belly scales: short light strokes across the inner side of the body
    def scales(a,b,Lp,Rp,step=5,flip=False):
        if flip:Lp,Rp=Rp,Lp
        o=''
        for j in range(3,b-a-2,step):
            i=a+j
            if i/n<.08 or i/n>.84:continue
            (rx,ry),(lx,ly)=Lp[j],Rp[j]
            mx,my=(lx+rx)/2,(ly+ry)/2
            o+=f'<path d="M{mx+(lx-mx)*.85:.2f} {my+(ly-my)*.85:.2f} L{mx+(lx-mx)*.05:.2f} {my+(ly-my)*.05:.2f}" stroke="{P["bl"]}" stroke-opacity="{belly}" stroke-width=".9" stroke-linecap="round"/>'
        return o
    sf=scales(0,kf,Lf,Rf,flip=True);sb=scales(kf,n,Lb,Rb)
    # head: a blunt wedge pointing down and left at the board
    (x1,y1),(x0,y0)=C[-1],C[-4];ang=math.degrees(math.atan2(y1-y0,x1-x0))
    hd=f'<g transform="translate({x1:.2f} {y1:.2f}) rotate({ang:.1f})"><path d="M-2.6 -3.6 L2.6 -4.1 C5 -3.6 7 -2.4 8.2 -.9 C8.7 -.3 8.7 .5 8.2 1 C7 2.4 5 3.6 2.6 4.1 L-2.6 3.6 Z" fill="{P["sn"]}"/>'
    if eye:hd+=f'<path d="M2.2 -2.2 L4.6 -1.7" stroke="{P["bl"]}" stroke-opacity=".7" stroke-width="1" stroke-linecap="round"/>'
    hd+='</g>'
    return back+sb,front+sf,hd
def Z1(P):
    b,f,h=snake(P);return b+h+board(P)+f
def Z2(P):
    b,f,h=snake(P,eye=False);return b+h+board(P)+f
def Z3(P):   # quieter belly lines
    b,f,h=snake(P,eye=False,belly=.3);return b+h+board(P)+f
MARKS=dict(Z1=Z1,Z2=Z2,Z3=Z3)
def svg(m,P,size):return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true">{MARKS[m](P)}</svg>'
if __name__=='__main__':
    h='<html><head><meta charset="utf-8"></head><body style="margin:0;padding:16px;background:#6b6f78;font-family:Inter,Arial,sans-serif;width:1060px">'
    for m,lab in (('Z1','Z1 · Slate cobra, small eye slit'),('Z2','Z2 · No eye'),('Z3','Z3 · No eye, quieter scales')):
        h+=f'<div style="color:#fff;font:600 17px Inter,Arial;margin:6px 4px 8px">{lab}</div><div style="display:flex;gap:14px;margin-bottom:14px">'
        for P,nm in ((D,'dark'),(L,'light')):
            h+=f'<div style="background:{P["bg"]};padding:12px;border-radius:14px;display:flex;align-items:flex-end;gap:14px"><div style="width:260px;height:260px">{svg(m,P,260)}</div><div style="display:flex;flex-direction:column;gap:10px;align-items:center">{svg(m,P,64)}<div style="display:flex;align-items:center;gap:6px;color:{"#EDE8DD" if nm=="dark" else "#141A26"};font:700 15px Inter,Arial">{svg(m,P,30)}cobrakind</div></div></div>'
        h+='</div>'
    open('/tmp/cands15.html','w').write(h+'</body></html>')
