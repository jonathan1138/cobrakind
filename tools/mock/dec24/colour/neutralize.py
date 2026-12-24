# Mock only: writes zz_neutral.html (deleted after the shots). Dark surfaces (navy, blue, teal fills) become near-greys at
# the same lightness, with a faint cool hint; accents (gold, cyan, green, red), their tints and the corner glows are kept.
# Dialogs: a real scrim, no blur, the sheet one step above the page (dark) or white (light).
import re,colorsys,sys
src=open('index.html').read()
def parse(c):
    c=c.strip()
    if c.startswith('#'):
        h=c[1:]
        if len(h) in(3,4):h=''.join(x*2 for x in h)
        r,g,b=(int(h[i:i+2],16) for i in (0,2,4));a=int(h[6:8],16)/255 if len(h)==8 else None
        return r,g,b,a
    m=re.findall(r'[\d.]+',c);r,g,b=(float(x) for x in m[:3]);a=float(m[3]) if len(m)>3 else None
    return r,g,b,a
def fmt(r,g,b,a):
    r,g,b=(max(0,min(255,round(x))) for x in (r,g,b))
    return f'rgba({r},{g},{b},{a})' if a is not None else '#%02x%02x%02x'%(r,g,b)
def neut(c):
    try:r,g,b,a=parse(c)
    except Exception:return c
    h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255);H=h*360;ch=(max(r,g,b)-min(r,g,b))/255
    surface=(160<=H<=265) and l<0.46 and ch>0.035
    if not surface:return c
    R,G,B=colorsys.hls_to_rgb(220/360,l,min(s,0.07))
    return fmt(R*255,G*255,B*255,a)
n=[0]
def rep(m):
    L,Dk=m.group(1),m.group(2);nd=neut(Dk)
    if nd!=Dk:n[0]+=1
    return f'light-dark({L},{nd})'
COL=r'(#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b|rgba?\([^)]*\))'
def any_(m):
    c=m.group(1);nc=neut(c)
    if nc!=c:n[0]+=1
    return nc
css_parts=re.split(r'(<style>[\s\S]*?</style>|<script>[\s\S]*?</script>)',src)
out=[]
for p in css_parts:
    if p.startswith('<style>'):
        # light-dark(L,D): only D changes; plain colours (dark-only rules, gradients, colour-mix) change too
        # light-dark(L,D): only D changes (light values stay as they are); plain colours (dark-only rules, gradients) change too
        KEEP=[]
        def ld(m):
            KEEP.append('light-dark('+m.group(1)+','+neut(m.group(2))+')');return '\x00%d\x00'%(len(KEEP)-1)
        p=re.sub(r'light-dark\(\s*(#[0-9a-fA-F]{3,8}|rgba?\([^)]*\))\s*,\s*(#[0-9a-fA-F]{3,8}|rgba?\([^)]*\))\s*\)',ld,p)
        p=re.sub(COL,any_,p)
        p=re.sub(r'[\x00\x01](\d+)[\x00\x01]',lambda m:KEEP[int(m.group(1))],p)
    elif p.startswith('<script>'):
        p=re.sub(r"(['\"`(,:\s])(#[0-9a-fA-F]{6})\b",lambda m:m.group(1)+neut(m.group(2)),p)
    out.append(p)
s=''.join(out)
Z='#zz'*70
DLG=f"""<style>/* mock: dialogs */
html body #intm:is({Z},div){{background:light-dark(rgba(16,20,28,.38),rgba(0,0,0,.62))!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}}
html body #intm .sheet:is({Z},div){{background:light-dark(#FFFFFF,#1A1C21)!important;background-image:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;border-color:light-dark(rgba(0,0,0,.08),rgba(255,255,255,.10))!important;box-shadow:0 -8px 40px rgba(0,0,0,.35)!important}}
html:not([data-theme=light]) body #intm .sheet :is(.ppitem,.pitem,.postitem):is({Z},div){{background:#22252B!important}}
</style>"""
s=s.replace('</head>',DLG+'</head>',1)
open('zz_neutral.html','w').write(s)
print('dark surface colours neutralised:',n[0])
