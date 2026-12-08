import json,math,hashlib,html
def H(s):return int(hashlib.md5(s.encode()).hexdigest()[:8],16)
def lum(h):
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    f=lambda c:c/12.92 if c<=.03928 else ((c+.055)/1.055)**2.4
    return .2126*f(r)+.7152*f(g)+.0722*f(b)
def ink(bg):return '#14161C' if lum(bg)>.32 else '#F6F3EA'
def shade(h,k):
    r,g,b=[int(h[i:i+2],16) for i in (1,3,5)]
    return '#%02X%02X%02X'%tuple(max(0,min(255,int(c*k))) for c in (r,g,b))
GEN={'Action':'bolt','Sports':'ball',"Shoot'em Up":'ship','Shooter':'ship','Platform':'steps','Racing':'road','Strategy':'grid','Board':'grid','Adventure':'key',
     'Educational':'abc','Puzzle':'blocks','Simulation':'dial','Gambling':'suit','Card':'suit','Pinball':'pin',"Beat'em Up":'bolt','Role-playing (RPG)':'key','Hunting and Fishing':'ship','Various':'stick'}
def glyph(kind,c,cx,cy,s):
    if kind=='bolt':return f'<path d="M{cx+2*s} {cy-9*s} L{cx-5*s} {cy+1*s} L{cx} {cy+1*s} L{cx-2*s} {cy+9*s} L{cx+5*s} {cy-1*s} L{cx} {cy-1*s} Z" fill="{c}"/>'
    if kind=='ball':return f'<circle cx="{cx}" cy="{cy}" r="{8*s}" fill="none" stroke="{c}" stroke-width="{1.8*s}"/><path d="M{cx-8*s} {cy} Q{cx} {cy-5*s} {cx+8*s} {cy} M{cx-8*s} {cy} Q{cx} {cy+5*s} {cx+8*s} {cy}" stroke="{c}" stroke-width="{1.2*s}" fill="none"/>'
    if kind=='ship':return f'<path d="M{cx} {cy-8*s} L{cx+7*s} {cy+6*s} L{cx} {cy+3*s} L{cx-7*s} {cy+6*s} Z" fill="{c}"/>'+''.join(f'<rect x="{cx-0.7*s}" y="{cy-(16+5*k)*s}" width="{1.4*s}" height="{3*s}" fill="{c}"/>' for k in range(2))
    if kind=='steps':return ''.join(f'<rect x="{cx-9*s+k*6*s}" y="{cy+6*s-k*5*s}" width="{6*s}" height="{2.2*s}" fill="{c}"/>' for k in range(3))+f'<path d="M{cx+5*s} {cy-9*s} V{cy+8*s} M{cx+8*s} {cy-9*s} V{cy+8*s} M{cx+5*s} {cy-5*s} H{cx+8*s} M{cx+5*s} {cy-1*s} H{cx+8*s} M{cx+5*s} {cy+3*s} H{cx+8*s}" stroke="{c}" stroke-width="{1*s}"/>'
    if kind=='road':return f'<path d="M{cx-2*s} {cy-9*s} L{cx+2*s} {cy-9*s} L{cx+10*s} {cy+9*s} L{cx-10*s} {cy+9*s} Z" fill="{c}" opacity=".9"/>'+''.join(f'<rect x="{cx-0.5*s}" y="{cy-6*s+k*5*s}" width="{1*s}" height="{2.5*s}" fill="#000" opacity=".45"/>' for k in range(3))
    if kind=='grid':return f'<path d="M{cx-3*s} {cy-9*s} V{cy+9*s} M{cx+3*s} {cy-9*s} V{cy+9*s} M{cx-9*s} {cy-3*s} H{cx+9*s} M{cx-9*s} {cy+3*s} H{cx+9*s}" stroke="{c}" stroke-width="{1.6*s}"/><circle cx="{cx-6*s}" cy="{cy-6*s}" r="{2*s}" fill="{c}"/><path d="M{cx+4*s} {cy+4*s} l{4*s} {4*s} m0 {-4*s} l{-4*s} {4*s}" stroke="{c}" stroke-width="{1.4*s}"/>'
    if kind=='key':return f'<circle cx="{cx-4*s}" cy="{cy}" r="{4*s}" fill="none" stroke="{c}" stroke-width="{2*s}"/><path d="M{cx} {cy} H{cx+9*s} M{cx+6*s} {cy} V{cy+4*s} M{cx+9*s} {cy} V{cy+3*s}" stroke="{c}" stroke-width="{2*s}"/>'
    if kind=='abc':return ''.join(f'<rect x="{cx-10*s+k*7*s}" y="{cy-3*s-(k%2)*3*s}" width="{6*s}" height="{6*s}" fill="none" stroke="{c}" stroke-width="{1.4*s}"/>' for k in range(3))
    if kind=='blocks':return ''.join(f'<rect x="{cx+dx*5*s-7*s}" y="{cy+dy*5*s-5*s}" width="{4.4*s}" height="{4.4*s}" fill="{c}"/>' for dx,dy in ((0,0),(1,0),(2,0),(1,1),(0,2),(1,2)))
    if kind=='dial':return f'<path d="M{cx-9*s} {cy+4*s} A{9*s} {9*s} 0 0 1 {cx+9*s} {cy+4*s}" stroke="{c}" stroke-width="{1.8*s}" fill="none"/><path d="M{cx} {cy+4*s} L{cx+5*s} {cy-3*s}" stroke="{c}" stroke-width="{1.8*s}"/>'
    if kind=='suit':return f'<path d="M{cx} {cy-9*s} L{cx+6*s} {cy} L{cx} {cy+9*s} L{cx-6*s} {cy} Z" fill="{c}"/>'
    if kind=='pin':return f'<circle cx="{cx}" cy="{cy-4*s}" r="{3*s}" fill="{c}"/><path d="M{cx-9*s} {cy+5*s} L{cx-2*s} {cy+8*s} M{cx+9*s} {cy+5*s} L{cx+2*s} {cy+8*s}" stroke="{c}" stroke-width="{2.2*s}" stroke-linecap="round"/>'
    return f'<rect x="{cx-7*s}" y="{cy+3*s}" width="{14*s}" height="{5*s}" rx="{1*s}" fill="{c}"/><path d="M{cx} {cy+3*s} V{cy-6*s}" stroke="{c}" stroke-width="{2*s}"/><circle cx="{cx}" cy="{cy-7*s}" r="{2.6*s}" fill="{c}"/>'
def wrap(t,maxch):
    w=t.split();L=[];cur=''
    for x in w:
        if len(cur)+len(x)+(1 if cur else 0)<=maxch:cur=(cur+' '+x).strip()
        else:
            if cur:L.append(cur)
            cur=x
    if cur:L.append(cur)
    return L
def box(g,pal,plat='ATARI 2600'):
    h=H(g['i']);p=pal or ['#3C4A63','#C7923E','#E7E1D2','#1C2230']
    p=p+['#1C2230','#E7E1D2'][:max(0,4-len(p))]
    bg,a1,a2=p[0],p[1],p[2]
    W,Hh=100,136;o=[]
    o.append(f'<rect width="{W}" height="{Hh}" fill="{bg}"/>')
    lay=h%4;top=36
    if lay==0:  # horizon: sun and two hills
        o.append(f'<circle cx="{30+h%40}" cy="{64+h%12}" r="{14+h%8}" fill="{a2}"/>')
        o.append(f'<path d="M0 {96+h%8} L{25+h%20} {74+h%10} L{55+h%15} {94} L{80} {78+h%8} L100 {90} V124 H0 Z" fill="{a1}"/>')
    elif lay==1:  # bands
        for k in range(4):o.append(f'<rect x="0" y="{58+k*13}" width="100" height="{7-k}" fill="{(a1,a2)[k%2]}"/>')
    elif lay==2:  # rays
        cx,cy=50,(90 if h%2 else 70)
        for k in range(12):
            a=math.radians(k*30+h%30);b=math.radians(k*30+12+h%30)
            if k%2==0:o.append(f'<path d="M{cx} {cy} L{cx+90*math.cos(a):.1f} {cy+90*math.sin(a):.1f} L{cx+90*math.cos(b):.1f} {cy+90*math.sin(b):.1f} Z" fill="{a1}" opacity=".75"/>')
    else:  # framed panel
        o.append(f'<rect x="9" y="{top+6}" width="82" height="{124-top-12}" fill="{a1}" stroke="{a2}" stroke-width="2.4"/>')
    # genre glyph in the middle of the art area
    gc=ink(a1 if lay==3 else bg)
    o.append(glyph(GEN.get(g.get('g'),'stick'),gc,50,84,1.35))
    # title band
    band=shade(bg,.55) if lum(bg)>.2 else shade(a1,.6) if lum(a1)<.5 else '#14161C'
    o.append(f'<rect width="{W}" height="{top}" fill="{band}"/>')
    t=g['t'];L=wrap(t,12) if len(t)>12 else [t]
    if len(L)>3:L=wrap(t,16)[:3]
    fs=min(15,max(8.5,88/max(len(x) for x in L)*1.72))
    if len(L)>=3:fs=min(fs,10.5)
    tc=ink(band);y0=top/2-(len(L)-1)*fs*.55+fs*.36
    for k,x in enumerate(L):o.append(f'<text x="50" y="{y0+k*fs*1.1:.1f}" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="{fs:.1f}" fill="{tc}" letter-spacing="-.3">{html.escape(x)}</text>')
    # bottom strip: platform, maker, year
    o.append(f'<rect y="124" width="{W}" height="12" fill="#14161C"/>')
    o.append(f'<text x="5" y="132.2" font-family="Inter" font-weight="700" font-size="5.2" fill="#F6F3EA" letter-spacing=".4">{plat}</text>')
    o.append(f'<text x="95" y="132.2" text-anchor="end" font-family="Inter" font-size="4.6" fill="#B9B4A8">{html.escape((g.get("p") or "")[:22])}{(" · "+str(g["y"])) if g.get("y") else ""}</text>')
    return f'<svg viewBox="0 0 100 136" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(t)}"><g>{"".join(o)}</g><rect x=".5" y=".5" width="99" height="135" fill="none" stroke="#000" stroke-opacity=".25"/></svg>'

def box2(g,P,plat='ATARI 2600'):
    """Level 2+3: the platform's box form (a coloured frame round an art panel), the box's real frame colour, and the
    artwork's main colours as abstract shapes. Nothing is traced: only colours are taken from the real image."""
    h=H(g['i']);P=P or {'f':'#3C4A63','a':['#C7923E','#E7E1D2','#1C2230']}
    fr=P['f'];a0,a1,a2=P['a'][:3]
    W,Hh=100,136;o=[f'<rect width="{W}" height="{Hh}" fill="{fr}"/>']
    top=34;px,py,pw,ph=8,top,84,124-top-6
    cid=f'c{h}'
    o.append(f'<defs><clipPath id="{cid}"><rect x="{px}" y="{py}" width="{pw}" height="{ph}"/></clipPath></defs><rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{a0}"/><g clip-path="url(#{cid})">')
    lay=h%4
    if lay==0:
        o.append(f'<circle cx="{px+20+h%44}" cy="{py+28+h%10}" r="{13+h%7}" fill="{a2}"/>')
        o.append(f'<path d="M{px} {py+ph*.72} L{px+18+h%18} {py+ph*.5} L{px+46+h%12} {py+ph*.7} L{px+66} {py+ph*.55} L{px+pw} {py+ph*.66} V{py+ph} H{px} Z" fill="{a1}"/>')
    elif lay==1:
        for k in range(5):o.append(f'<rect x="{px}" y="{py+ph*.42+k*9}" width="{pw}" height="{6-k}" fill="{(a1,a2)[k%2]}"/>')
    elif lay==2:
        cx,cy=px+pw/2,py+ph*(.72 if h%2 else .35)
        for k in range(12):
            if k%2:continue
            a=math.radians(k*30+h%30);b=math.radians(k*30+14+h%30)
            o.append(f'<path d="M{cx} {cy} L{cx+90*math.cos(a):.1f} {cy+90*math.sin(a):.1f} L{cx+90*math.cos(b):.1f} {cy+90*math.sin(b):.1f} Z" fill="{a1}"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{a2}"/>')
    else:
        for k in range(7):
            x=px+((h>>k)%9)*9;y=py+((h>>(k+3))%8)*10;o.append(f'<rect x="{x}" y="{y}" width="{6+(h>>k)%10}" height="{6+(h>>(k+1))%10}" fill="{(a1,a2)[k%2]}"/>')
    o.append('</g>')
    gx,gy=px+pw/2,py+ph*.55
    o.append(glyph(GEN.get(g.get('g'),'stick'),ink(a0),gx,gy,1.4))
    # title on the frame, above the panel
    t=g['t'];L=wrap(t,13) if len(t)>13 else [t]
    if len(L)>2:L=wrap(t,18)[:3]
    fs=min(15,max(7.5,84/max(len(x) for x in L)*1.72))
    if len(L)>=3:fs=min(fs,9.5)
    tc=ink(fr);y0=top/2-(len(L)-1)*fs*.55+fs*.36
    for k,x in enumerate(L):o.append(f'<text x="50" y="{y0+k*fs*1.1:.1f}" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="{fs:.1f}" fill="{tc}" letter-spacing="-.3">{html.escape(x)}</text>')
    o.append(f'<text x="{px}" y="131.4" font-family="Inter" font-weight="700" font-size="4.8" fill="{tc}" letter-spacing=".4">{plat}</text>')
    o.append(f'<text x="{px+pw}" y="131.4" text-anchor="end" font-family="Inter" font-size="4.4" fill="{tc}" opacity=".8">{html.escape((g.get("p") or "")[:22])}{(" · "+str(g["y"])) if g.get("y") else ""}</text>')
    return f'<svg viewBox="0 0 100 136" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(t)}">{"".join(o)}<rect x=".5" y=".5" width="99" height="135" fill="none" stroke="#000" stroke-opacity=".25"/></svg>'
