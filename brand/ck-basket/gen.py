import re,json,sys
svg=open('/tmp/ckmark.svg').read()
i=svg.index('<g transform="translate(58.201 -1.600) scale(-0.875 0.875)">');j=svg.index('</g>',i)+4
snake=svg[i:j]
POLY='M39 -14H66V15H44L41 4L39 -3Z'
HD=float(sys.argv[1]) if len(sys.argv)>1 else 15
DY=float(sys.argv[2]) if len(sys.argv)>2 else 0
POLY='M39 %.2fH66V%.2fH44L41 %.2fL39 %.2fZ'%(-14+DY,15+DY,4+DY,-3+DY)
HX0,HY0,HX1,HY1=(38,-14,62,-0.5)
def icon(guide=False,rimY=13.5,tilt=7,taper=3.0,sp=9.6,rows=4,SX=-1.5,SY=None):
    SY=-7.5+DY if SY is None else SY
    o=['<defs><clipPath id="CLIPa"><rect x="-20" y="-60" width="120" height="%.2f"/></clipPath><clipPath id="CLIPh"><path d="%s"/></clipPath></defs>'%(60+rimY+1.5,POLY)]
    sn=f'<g transform="translate({SX} {SY})">{snake}</g>'
    o.append(f'<g clip-path="url(#CLIPa)">{sn}</g>')
    o.append(f'<path d="M5.5 {rimY+1} C5.5 {rimY-HD} 58.5 {rimY-HD} 58.5 {rimY+1}" fill="none" stroke="var(--lggl)" stroke-width="2.6" stroke-linecap="round"/>')
    o.append(f'<g clip-path="url(#CLIPh)">{sn}</g>')
    if guide:o.append('<path d="%s" fill="none" stroke="#ff0" stroke-width=".3"/>'%POLY);o.append(''.join('<path d="M%d -12V14" stroke="#f00" stroke-width=".12"/><text x="%d" y="-10.5" font-size="1.6" fill="#f66">%d</text>'%(x,x,x) for x in range(30,62,2))+''.join('<path d="M28 %dH62" stroke="#0f0" stroke-width=".12"/><text x="28.5" y="%d" font-size="1.6" fill="#6f6">%d</text>'%(y,y,y) for y in range(-12,15,2)));o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="none" stroke="red" stroke-width=".3"/>'%(HX0,HY0,HX1-HX0,HY1-HY0))
    top=rimY+3.4
    for r in range(rows):
        y=top+sp*r;cy=y+3.7;t=taper*(r+0.4);lw=25-t;lx=5.7+t
        o.append(f'<g transform="rotate({tilt} 30.7 {cy:.2f})"><rect x="{lx:.2f}" y="{y:.2f}" width="{lw:.2f}" height="7.4" rx="1.6" fill="var(--lgad)"/><rect x="25.20" y="{y:.2f}" width="5.5" height="7.4" rx="1.6" fill="var(--lga)"/><rect x="25.20" y="{y:.2f}" width="1.6" height="7.4" fill="var(--lga)"/><rect x="{lx+1.7:.2f}" y="{y+1.75:.2f}" width="6.5" height="1.45" rx=".72" fill="var(--lgln)" fill-opacity=".93"/><rect x="{lx+1.7:.2f}" y="{y+4.35:.2f}" width="{max(5,14.5-t):.2f}" height=".95" rx=".47" fill="var(--lgln)" fill-opacity=".58"/></g>')
        o.append(f'<g transform="rotate({-tilt} 33.3 {cy:.2f})"><rect x="33.30" y="{y:.2f}" width="{lw:.2f}" height="7.4" rx="1.6" fill="var(--lgbd)"/><rect x="33.30" y="{y:.2f}" width="5.5" height="7.4" rx="1.6" fill="var(--lgb)"/><rect x="37.20" y="{y:.2f}" width="1.6" height="7.4" fill="var(--lgb)"/><rect x="40.4" y="{y+1.75:.2f}" width="6.5" height="1.45" rx=".72" fill="var(--lgln)" fill-opacity=".93"/><rect x="40.4" y="{y+4.35:.2f}" width="{max(5,14.5-t):.2f}" height=".95" rx=".47" fill="var(--lgln)" fill-opacity=".58"/></g>')
    o.append(f'<rect x="3.4" y="{rimY-1}" width="28.6" height="5" rx="2.5" fill="var(--lga)"/><rect x="32" y="{rimY-1}" width="28.6" height="5" rx="2.5" fill="var(--lgb)"/><rect x="5" y="{rimY+.1}" width="25" height="1" rx=".5" fill="#fff" fill-opacity=".35"/><rect x="34" y="{rimY+.1}" width="25" height="1" rx=".5" fill="#fff" fill-opacity=".35"/>')
    b=top+sp*rows+0.4
    o.append(f'<rect x="19" y="{b:.2f}" width="26" height="3" rx="1.5" fill="var(--lggl)"/>')
    return f'<svg class="ckmark cbv" viewBox="-3.5 -11.5 69 70.5" aria-hidden="true">{"".join(o)}</svg>'
V={'guide':icon(True),'Handle under his neck':icon()}
json.dump(V,open('v.json','w'))
open('final.svg','w').write(icon())
