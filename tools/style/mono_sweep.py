import re,sys,json,collections
p='/home/claude/cobrakind/index.html'; s=open(p).read()
EXCL=re.compile(r'(\.thumb|\.obj\b|\.pm\b|\.pm |\.glass|\.fk|\.car[a-z]|\.cart|devart|heroart|\.cv\b|\.cvbox|\.ppimg|\.ppthumbs|\.av\b|\.mix\b|\.fmix\b|\.lbl|bezel|screen|svg|scrollbar|knob|\.tog|switch|::|:hover|:focus|:active|\.on\b|aria-|:checked|\.cur\b|\.sel\b|\.mine|\.dim\b|\.dot\b|\.pin\b|\.pip|\.lamp|\.spark|\.meter|\.trk|\.track|\.bar i|\bi\b\{|\.prog|\.fill\b|\.hand|\.tl\b|\.lane|\.years|\.agera|\.gld|\.badge|\.toast|\.wlnew|\.ldot|\.live)')
def col(c):
    c=c.strip()
    m=re.fullmatch(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+)\s*)?\)',c)
    if m: r,g,b=map(int,m.groups()[:3]);a=float(m.group(4)) if m.group(4) else 1;return r,g,b,a
    m=re.fullmatch(r'#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})',c)
    if m:
        h=m.group(1); h=''.join(x*2 for x in h) if len(h)==3 else h
        return int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),1
    return None
def classify(v):
    v0=re.sub(r'\s*!important\s*$','',v).strip()
    if v0 in ('transparent','none','var(--k)','#000','#000000'):return None
    if re.search(r'url\(|var\(--(cobra|kind|a|b|like|dislike|bone|mka|mkb|mc|ec|c|ac|tc)\b|currentColor',v0):return None
    if re.search(r'var\(--gt\)',v0) and not re.search(r'#[0-9a-fA-F]{6}(?![0-9a-fA-F])',v0.replace('#fff','')) and 'rgba(255,255,255' not in v0 and '#fff' not in v0: return '#000'
    v1=re.sub(r'var\(--(s1|glass|hair|gline)\)','rgba(255,255,255,.05)',v0)
    v1=re.sub(r'color-mix\(in srgb,var\(--gt\)[^)]*\)','#111',v1)
    v1=re.sub(r'\b(padding-box|border-box|content-box)\b','',v1)
    v1=re.sub(r'\b\d+(\.\d+)?(%|px|deg)\b','',v1)
    v1=re.sub(r'\b(to|top|bottom|left|right|center|at|circle|ellipse|closest-side|farthest-corner)\b','',v1)
    cols=re.findall(r'rgba?\([^)]*\)|#[0-9a-fA-F]{3,6}\b',v1)
    rest=re.sub(r'rgba?\([^)]*\)|#[0-9a-fA-F]{3,6}\b|linear-gradient|radial-gradient|var\(--s2\)|transparent|[(),\s]','',v1)
    if rest or not cols and 'var(--s2)' not in v1: return None
    solid=False
    for c in cols:
        x=col(c)
        if not x:return None
        r,g,b,a=x
        if max(r,g,b)-min(r,g,b)>26:return None
        lum=(r+g+b)/3
        if lum>200 and a>.25:return None          # white-ish solid: keep
        if lum<=70 and a>=.85: solid=True
        elif lum>200 and a<=.25: pass
        elif lum<=70: pass
        else: return None
    return '#000' if solid else 'transparent'
out=[];n=collections.Counter();changed=0
def fix_css(css):
    global changed
    def rule(m):
        global changed
        sel,body=m.group(1),m.group(2)
        if EXCL.search(sel) or sel.strip().startswith('@'):return m.group(0)
        def dec(d):
            global changed
            k,v=d.group(1),d.group(2)
            nv=classify(v)
            if nv is None:return d.group(0)
            imp=' !important' if '!important' in v else ''
            changed+=1;n[nv]+=1
            return f'{k}:{nv}{imp.strip() and "!important"}'
        body2=re.sub(r'(background(?:-color|-image)?)\s*:\s*([^;]+)',dec,body)
        return sel+'{'+body2+'}'
    return re.sub(r'([^{}]+)\{([^{}]*)\}',rule,css)
s=re.sub(r'(<style>)(.*?)(</style>)',lambda m:m.group(1)+fix_css(m.group(2))+m.group(3),s,flags=re.S)
print(changed,n)
open(p,'w').write(s)
