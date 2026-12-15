# CK basket sheet: every basket variant with the final snake (lowered 1, handle under the neck), facing right and left
import json,os
svg=open('/tmp/ckmark.svg').read()
i=svg.index('<g transform="translate(58.201 -1.600) scale(-0.875 0.875)">');j=svg.index('</g>',i)+4
snake=svg[i:j]
DY=1.0
POLY='M39 %.2fH66V%.2fH44L41 %.2fL39 %.2fZ'%(-14+DY,15+DY,4+DY,-3+DY)
def icon(tilt=7,taper=3.0,sp=9.6,rows=4,handle=True,stakes=False,left=False,rimY=13.5,HD=15,SX=-1.5,SY=-7.5+DY):
    M=' transform="translate(64 0) scale(-1 1)"' if left else ''
    sn=f'<g transform="translate({SX} {SY})">{snake}</g>'
    o=['<defs><clipPath id="CLIPa"><rect x="-20" y="-60" width="120" height="%.2f"/></clipPath><clipPath id="CLIPh"><path d="%s"/></clipPath></defs>'%(60+rimY+1.5,POLY)]
    o.append(f'<g{M}><g clip-path="url(#CLIPa)">{sn}</g></g>')
    if handle:
        o.append(f'<path d="M5.5 {rimY+1} C5.5 {rimY-HD} 58.5 {rimY-HD} 58.5 {rimY+1}" fill="none" stroke="var(--lggl)" stroke-width="2.6" stroke-linecap="round"/>')
        o.append(f'<g{M}><g clip-path="url(#CLIPh)">{sn}</g></g>')
    top=rimY+3.4
    for r in range(rows):
        y=top+sp*r;cy=y+3.7;t=taper*(r+0.4);lw=25-t;lx=5.7+t
        o.append(f'<g transform="rotate({tilt} 30.7 {cy:.2f})"><rect x="{lx:.2f}" y="{y:.2f}" width="{lw:.2f}" height="7.4" rx="1.6" fill="var(--lgad)"/><rect x="25.20" y="{y:.2f}" width="5.5" height="7.4" rx="1.6" fill="var(--lga)"/><rect x="25.20" y="{y:.2f}" width="1.6" height="7.4" fill="var(--lga)"/><rect x="{lx+1.7:.2f}" y="{y+1.75:.2f}" width="6.5" height="1.45" rx=".72" fill="var(--lgln)" fill-opacity=".93"/><rect x="{lx+1.7:.2f}" y="{y+4.35:.2f}" width="{max(5,14.5-t):.2f}" height=".95" rx=".47" fill="var(--lgln)" fill-opacity=".58"/></g>')
        o.append(f'<g transform="rotate({-tilt} 33.3 {cy:.2f})"><rect x="33.30" y="{y:.2f}" width="{lw:.2f}" height="7.4" rx="1.6" fill="var(--lgbd)"/><rect x="33.30" y="{y:.2f}" width="5.5" height="7.4" rx="1.6" fill="var(--lgb)"/><rect x="37.20" y="{y:.2f}" width="1.6" height="7.4" fill="var(--lgb)"/><rect x="40.4" y="{y+1.75:.2f}" width="6.5" height="1.45" rx=".72" fill="var(--lgln)" fill-opacity=".93"/><rect x="40.4" y="{y+4.35:.2f}" width="{max(5,14.5-t):.2f}" height=".95" rx=".47" fill="var(--lgln)" fill-opacity=".58"/></g>')
    if stakes:
        b=top+sp*rows
        for x0,x1 in [(12.5,18),(51.5,46)]:o.append(f'<path d="M{x0} {rimY+2} L{x1} {b-1}" stroke="var(--lggl)" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4.2"/>')
    o.append(f'<rect x="3.4" y="{rimY-1}" width="28.6" height="5" rx="2.5" fill="var(--lga)"/><rect x="32" y="{rimY-1}" width="28.6" height="5" rx="2.5" fill="var(--lgb)"/><rect x="5" y="{rimY+.1}" width="25" height="1" rx=".5" fill="#fff" fill-opacity=".35"/><rect x="34" y="{rimY+.1}" width="25" height="1" rx=".5" fill="#fff" fill-opacity=".35"/>')
    o.append(f'<rect x="19" y="{top+sp*rows+0.4:.2f}" width="26" height="3" rx="1.5" fill="var(--lggl)"/>')
    return f'<svg class="ckmark cbv" viewBox="-3.5 -11.5 69 70.5" aria-hidden="true">{"".join(o)}</svg>'
VAR=[('Deep bowl + handle (live)',dict()),('Snake in a basket',dict(tilt=6,taper=2.7,sp=9.2,handle=False)),('Deep bowl',dict(handle=False)),('Woven',dict(tilt=0,taper=2.4,sp=9.2,stakes=True,handle=False)),('Woven + handle',dict(tilt=0,taper=2.4,sp=9.2,stakes=True))]
os.makedirs('variants',exist_ok=True)
S={}
for side in ('right','left'):
    for n,kw in VAR:
        s=icon(left=side=='left',**kw);S[f'{side}|{n}']=s
        open('variants/'+n.lower().replace(' + ','-').replace(' (live)','').replace(' ','-')+f'-faces-{side}.svg','w').write(s)
json.dump(S,open('sheet.json','w'));print(len(S),sorted(os.listdir('variants'))[:3])
