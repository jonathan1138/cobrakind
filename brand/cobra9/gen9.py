import math
# palettes: dark (app default) and light
D=dict(bg='#0F1626',a='#F5B82E',a2='#7A5D1E',b='#67E8F9',b2='#25616E',g='#4ADE80',g2='#15803D',g3='#BBF7D0',ol='#0B1220',eye='#FDE047',tg='#F43F5E')
L=dict(bg='#F4F6FB',a='#C9650A',a2='#EBC3A0',b='#137EA6',b2='#A9D3E4',g='#16A34A',g2='#14532D',g3='#DCFCE7',ol='#0B1220',eye='#FACC15',tg='#E11D48')
def card(x,y,w,h,col,dim,inner_right,tab=4.6,r=1.4):
    o=f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" rx="{r}" fill="{dim}"/>'
    if inner_right:o+=f'<rect x="{x+w-tab:.2f}" y="{y:.2f}" width="{tab}" height="{h}" rx="{r}" fill="{col}"/><rect x="{x+w-tab:.2f}" y="{y:.2f}" width="{r}" height="{h}" fill="{col}"/>'
    else:o+=f'<rect x="{x:.2f}" y="{y:.2f}" width="{tab}" height="{h}" rx="{r}" fill="{col}"/><rect x="{x+tab-r:.2f}" y="{y:.2f}" width="{r}" height="{h}" fill="{col}"/>'
    return o
def board(P,top=25,rows=5,w=21,h=5.6,gap=2.1,cg=1.1,tilt=8):
    o='';y=top
    for i in range(rows):
        cy=y+h/2
        o+=f'<g transform="rotate(-{tilt} {32-cg} {cy:.2f})">'+card(32-cg-w,y,w,h,P['a'],P['a2'],True)+'</g>'
        o+=f'<g transform="rotate({tilt} {32+cg} {cy:.2f})">'+card(32+cg,y,w,h,P['b'],P['b2'],False)+'</g>'
        y+=h+gap
    return o
def tube(pts,P,w0,w1,front,belly=True):
    """snake body: dark outline under green, with light belly ticks; split into back/front by front(t)"""
    n=len(pts)-1;B=[];F=[]
    for i in range(n):
        t=i/n;w=w0+(w1-w0)*t
        seg=f'M{pts[i][0]:.2f} {pts[i][1]:.2f} L{pts[i+1][0]:.2f} {pts[i+1][1]:.2f}'
        (F if front(t) else B).append((seg,w,i))
    def draw(L,dark_back=False):
        o=''.join(f'<path d="{s}" stroke="{P["ol"]}" stroke-width="{w+1.5:.2f}" stroke-linecap="round" fill="none"/>' for s,w,i in L)
        o+=''.join(f'<path d="{s}" stroke="{P["g2"] if dark_back else P["g"]}" stroke-width="{w:.2f}" stroke-linecap="round" fill="none"/>' for s,w,i in L)
        if belly and not dark_back:
            o+=''.join(f'<path d="{s}" stroke="{P["g3"]}" stroke-opacity=".55" stroke-width="{w*.34:.2f}" stroke-dasharray=".55 1.05" fill="none"/>' for s,w,i in L)
        return o
    return draw(B,True),draw(F)
def helix(cx,rx,ry,y0,y1,a0,a1,N=260):
    P=[];A=[]
    for k in range(N+1):
        u=k/N;a=math.radians(a0+(a1-a0)*u)
        P.append((cx+rx*math.cos(a),y0+(y1-y0)*u+ry*math.sin(a)));A.append(a)
    return P,A
def hood_front(P,cx=32,top=3.2,w=13.5,bot=24.5,neck=3.4):
    hood=(f'<path d="M{cx} {top} C{cx+6.5} {top} {cx+w+.6} {top+5.4} {cx+w} {top+11.4} C{cx+w-.6} {top+16.6} {cx+6.4} {bot-3.4} {cx+neck} {bot} '
          f'L{cx-neck} {bot} C{cx-6.4} {bot-3.4} {cx-w+.6} {top+16.6} {cx-w} {top+11.4} C{cx-w-.6} {top+5.4} {cx-6.5} {top} {cx} {top} Z" '
          f'fill="{P["g"]}" stroke="{P["ol"]}" stroke-width="1.3" stroke-linejoin="round"/>')
    # darker hood rim, lighter belly plates down the middle
    rim=(f'<path d="M{cx-w+1.6} {top+11.4} C{cx-w+2} {top+6.5} {cx-5} {top+2.6} {cx} {top+2.6} C{cx+5} {top+2.6} {cx+w-2} {top+6.5} {cx+w-1.6} {top+11.4}" '
         f'stroke="{P["g2"]}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    pl=''
    for i,(y,hw) in enumerate([(13.6,5.4),(16.4,4.9),(19.1,4.2),(21.6,3.4)]):
        pl+=f'<rect x="{cx-hw:.2f}" y="{y:.2f}" width="{2*hw:.2f}" height="2.1" rx="1.05" fill="{P["g3"]}" stroke="{P["g2"]}" stroke-width=".45"/>'
    # hood spots
    sp=''.join(f'<ellipse cx="{cx+s*8.2:.2f}" cy="{top+10.6:.2f}" rx="1.9" ry="1.3" fill="{P["g2"]}" transform="rotate({s*24} {cx+s*8.2:.2f} {top+10.6:.2f})"/>' for s in (-1,1))
    return hood+rim+sp+pl
def head_front(P,cx=32,cy=8.6,s=1.0):
    g=f'<g transform="translate({cx} {cy}) scale({s})">'
    g+=f'<path d="M0 -4.6 C3.4 -4.6 4.9 -2.2 4.6 .4 C4.3 2.8 2.2 4.4 0 4.6 C-2.2 4.4 -4.3 2.8 -4.6 .4 C-4.9 -2.2 -3.4 -4.6 0 -4.6 Z" fill="{P["g"]}" stroke="{P["ol"]}" stroke-width="1.1"/>'
    g+=f'<path d="M-3.2 -3 C-1.4 -4 1.4 -4 3.2 -3" stroke="{P["g2"]}" stroke-width=".7" fill="none" stroke-linecap="round"/>'
    for sx in (-1,1):g+=f'<path d="M{sx*1.0} -.6 L{sx*3.4} -1.5 L{sx*3.0} .5 Z" fill="{P["eye"]}" stroke="{P["ol"]}" stroke-width=".45" stroke-linejoin="round"/><circle cx="{sx*2.4}" cy="-.5" r=".42" fill="{P["ol"]}"/>'
    g+=f'<circle cx="-.7" cy="2.6" r=".3" fill="{P["ol"]}"/><circle cx=".7" cy="2.6" r=".3" fill="{P["ol"]}"/>'
    g+=f'<path d="M0 4.4 L0 7.6 M0 7.6 L-1.1 9.1 M0 7.6 L1.1 9.1" stroke="{P["tg"]}" stroke-width=".8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return g+'</g>'
def C1(P):
    # body: from the neck behind the board, one and a half turns around it, tail ending at the bottom left in front
    pts,A=helix(32,30.5,4.6,27,57,-90,470)
    front=lambda t:math.sin(math.radians(-90+(470+90)*t))>0
    b,f=tube(pts,P,5.0,1.3,front)
    neck=f'<path d="M32 22 L32 28" stroke="{P["ol"]}" stroke-width="6.8" stroke-linecap="round"/><path d="M32 22 L32 28" stroke="{P["g2"]}" stroke-width="5.3" stroke-linecap="round"/>'
    return neck+b+board(P)+f+hood_front(P)+head_front(P)
def C2(P):
    # fewer wraps: one turn, the front pass sweeping diagonally down across the middle rows
    pts,A=helix(32,30,6.5,28,54,-90,300)
    front=lambda t:math.sin(math.radians(-90+(390)*t))>0
    b,f=tube(pts,P,5.2,1.3,front)
    neck=f'<path d="M32 22 L32 28" stroke="{P["ol"]}" stroke-width="7" stroke-linecap="round"/><path d="M32 22 L32 28" stroke="{P["g2"]}" stroke-width="5.5" stroke-linecap="round"/>'
    return neck+b+board(P)+f+hood_front(P)+head_front(P)
MARKS=dict(C1=C1,C2=C2)
def svg(m,P,size):return f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true">{MARKS[m](P)}</svg>'
if __name__=='__main__':
    h='<html><body style="margin:0;display:flex;flex-wrap:wrap;gap:12px;padding:12px;background:#777;width:1100px">'
    for m in MARKS:
        for P in (D,L):h+=f'<div style="background:{P["bg"]};padding:12px;border-radius:12px;display:flex;align-items:flex-end;gap:10px"><div style="width:300px;height:300px">{svg(m,P,300)}</div>{svg(m,P,64)}{svg(m,P,32)}</div>'
    open('/tmp/marks9.html','w').write(h+'</body></html>')

def offset_poly(C,wl,wr):
    """outline around a centre line: wl(t) on the left of travel, wr(t) on the right"""
    Lp=[];Rp=[];n=len(C)-1
    for i,(x,y) in enumerate(C):
        a=C[max(i-1,0)];b=C[min(i+1,n)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l;t=i/n
        Lp.append((x+nx*wl(t),y+ny*wl(t)));Rp.append((x-nx*wr(t),y-ny*wr(t)))
    return Lp,Rp
def cr(pts,k=10):
    S=[]
    for i in range(len(pts)-1):
        p0=pts[max(i-1,0)];p1=pts[i];p2=pts[i+1];p3=pts[min(i+2,len(pts)-1)]
        for j in range(k):
            t=j/k;t2=t*t;t3=t2*t
            S.append(tuple(0.5*((2*p1[q])+(-p0[q]+p2[q])*t+(2*p0[q]-5*p1[q]+4*p2[q]-p3[q])*t2+(-p0[q]+3*p1[q]-3*p2[q]+p3[q])*t3) for q in (0,1)))
    S.append(pts[-1]);return S
def poly(pts):return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+' Z'
def head_side(P,x,y,ang,s=1.0):
    g=f'<g transform="translate({x:.2f} {y:.2f}) rotate({ang:.1f}) scale({s})">'
    g+=f'<path d="M7.6 .8 L9.6 .8 M9.6 .8 L11 -.4 M9.6 .8 L11 2" stroke="{P["tg"]}" stroke-width=".75" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    g+=f'<path d="M-3.4 -2.6 C0 -4.4 5 -3.6 7.4 -1.4 C8.4 -.4 8.2 1.2 7 1.8 C4.6 3 .4 3.4 -3.4 2.8 Z" fill="{P["g"]}" stroke="{P["ol"]}" stroke-width="1" stroke-linejoin="round"/>'
    g+=f'<path d="M-2.4 .9 C1 1.6 4.6 1.4 7 .9" stroke="{P["g2"]}" stroke-width=".6" fill="none" stroke-linecap="round"/>'
    g+=f'<path d="M1.6 -1.9 L4.4 -1.6 L3.6 -.6 L1.6 -.8 Z" fill="{P["eye"]}" stroke="{P["ol"]}" stroke-width=".4" stroke-linejoin="round"/><circle cx="3.1" cy="-1.25" r=".36" fill="{P["ol"]}"/>'
    g+=f'<path d="M-1 -3.6 C1.6 -4.3 4.8 -3.6 6.4 -2.4" stroke="{P["g2"]}" stroke-width=".7" fill="none" stroke-linecap="round"/>'
    return g+'</g>'
def C3(P):
    # profile cobra: neck rises out of the board's top right, hood flared on its back, head turned left over the board
    C=cr([(43.5,29),(45.5,21),(46.6,14.5),(45.2,9.6),(41.6,6.6),(37.4,6.0)],8)
    n=len(C)-1
    wl=lambda t:2.7-0.9*t
    wr=lambda t:2.7+5.6*math.sin(math.pi*min(1,max(0,(t-0.08)/0.78)))**0.9*(1 if t<.86 else max(0,(1-t)/.14))
    Rp,Lp=offset_poly(C,wr,wl)   # offset's first side is the right of the picture here (travel is upward)
    hood=f'<path d="{poly(Lp+Rp[::-1])}" fill="{P["g"]}" stroke="{P["ol"]}" stroke-width="1.2" stroke-linejoin="round"/>'
    Rin=[(x*.78+c[0]*.22,y*.78+c[1]*.22) for (x,y),c in zip(Rp,C)]
    rim=f'<path d="{"M"+" L".join(f"{x:.2f} {y:.2f}" for x,y in Rin[3:-6])}" stroke="{P["g2"]}" stroke-width="1.4" fill="none" stroke-linecap="round"/>'
    pl=''
    for i in range(4,n-7,4):
        (lx,ly),(cx,cy)=Lp[i],C[i]
        mx,my=lx*.15+cx*.85,ly*.15+cy*.85
        pl+=f'<path d="M{lx+(cx-lx)*.12:.2f} {ly+(cy-ly)*.12:.2f} L{mx:.2f} {my:.2f}" stroke="{P["g3"]}" stroke-width="1.5" stroke-linecap="round"/>'
    sp=f'<ellipse cx="{C[int(n*.42)][0]+2.6:.2f}" cy="{C[int(n*.42)][1]:.2f}" rx="1.3" ry="2.2" fill="{P["g2"]}"/>'
    pts,A=helix(32,28.5,5.4,31,55,-20,410)
    front=lambda t:math.sin(math.radians(-20+(430)*t))>0
    b,f=tube(pts,P,5.0,1.3,front)
    return b+hood+rim+sp+pl+head_side(P,38.4,6.4,184,1.28)+board(P,top=24)+f
def C2b(P):
    pts,A=helix(32,28,5.4,28.5,53.5,-90,452)
    front=lambda t:math.sin(math.radians(-90+(542)*t))>0
    b,f=tube(pts,P,5.4,1.1,front)
    neck=f'<path d="M32 22 L32 30" stroke="{P["ol"]}" stroke-width="7.2" stroke-linecap="round"/><path d="M32 22 L32 30" stroke="{P["g2"]}" stroke-width="5.7" stroke-linecap="round"/>'
    return neck+b+board(P)+f+hood_front(P,w=14.4)+head_front(P,s=1.12)
MARKS=dict(C2b=C2b,C3=C3)
if __name__=='__main__':
    h='<html><body style="margin:0;display:flex;flex-wrap:wrap;gap:12px;padding:12px;background:#777;width:1100px">'
    for m in MARKS:
        for P in (D,L):h+=f'<div style="background:{P["bg"]};padding:12px;border-radius:12px;display:flex;align-items:flex-end;gap:10px"><div style="width:300px;height:300px">{svg(m,P,300)}</div>{svg(m,P,64)}{svg(m,P,32)}</div>'
    open('/tmp/marks9.html','w').write(h+'</body></html>')
