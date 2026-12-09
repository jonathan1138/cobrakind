import json
D=json.load(open('/home/claude/work/logo/snake.json'))
TH={'dark':dict(bg='#0E1524',a='#4ADE80',b='#FB7185',ad='#22573F',bd='#6B3A4A',sn='#3E5C80',eye='#070A12'),
    'light':dict(bg='#E9EEF8',a='#16A34A',b='#6D1A1F',ad='#8FCFAF',bd='#C79A9D',sn='#3E5C80',eye='#070A12')}
def bars(T,gap,ang=0):
    # left column ends at 32-gap/2, right starts at 32+gap/2; outer edges fixed at 5.7 and 58.3
    gl=32-gap/2; gr=32+gap/2; wl=gl-5.7; wr=58.3-gr
    o=['<g transform="translate(0 -1.6)">']
    for y in (9,19,29,39,49):
        c=y+3.7
        o.append(f'<g transform="rotate({-ang} {gl} {c})"><rect x="5.7" y="{y}" width="{wl:.2f}" height="7.4" rx="1.6" fill="{T["ad"]}"/><rect x="{gl-5.5:.2f}" y="{y}" width="5.5" height="7.4" rx="1.6" fill="{T["a"]}"/><rect x="{gl-5.5:.2f}" y="{y}" width="1.6" height="7.4" fill="{T["a"]}"/></g>'
                 f'<g transform="rotate({ang} {gr} {c})"><rect x="{gr:.2f}" y="{y}" width="{wr:.2f}" height="7.4" rx="1.6" fill="{T["bd"]}"/><rect x="{gr:.2f}" y="{y}" width="5.5" height="7.4" rx="1.6" fill="{T["b"]}"/><rect x="{gr+3.9:.2f}" y="{y}" width="1.6" height="7.4" fill="{T["b"]}"/></g>')
    return ''.join(o)+'</g>'
def logo(th,ang=0,gap=2.6,k=.875,x0=11.8,y0=.5,hx=36.2,jx=43,jy=23,yb=54.7,T=None):
    T=T or TH[th]; sw=53.03*k
    sn=f'<g transform="translate({x0+sw:.3f} {y0:.3f}) scale({-k} {k})"><path d="{D["body"]}" fill="{T["sn"]}" fill-rule="evenodd"/><path d="{D["eye"]}" fill="{T["eye"]}"/><path d="{D["far"]}" fill="{T["eye"]}"/></g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="2 {y0-1.5:.2f} 60 {56.5-y0+(4 if ang else 0):.2f}">'
      f'<defs><clipPath id="bk"><rect x="-50" y="-50" width="200" height="{yb+50}"/></clipPath>'
      f'<clipPath id="fr"><rect x="{hx}" y="-50" width="100" height="66.1"/><rect x="{jx}" y="-50" width="100" height="{jy+50}"/></clipPath></defs>'
      f'<rect x="-50" y="-50" width="200" height="200" fill="{T["bg"]}"/>'
      f'<g clip-path="url(#bk)">{sn}</g>{bars(T,gap,ang)}<g clip-path="url(#fr)">{sn}</g></svg>')
