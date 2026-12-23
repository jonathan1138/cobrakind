"""Light mode without the page flip (JD, Dec 22).
Every colour written in the CSS becomes light-dark(FLIP, ORIGINAL), where FLIP is exactly what the old full-page flip
(invert(1) hue-rotate(180deg)) made of it. With color-scheme:light on the page in light mode, the browser picks FLIP; dark mode
picks ORIGINAL (identical to before). Already wrapped values (light-dark(...)) are left alone, so this can be run again after
CSS edits:  python3 tools/theme/ld_compile.py index.html
var() references are left as they are: the colours they hold are wrapped where they are defined (CSS) or set (JS, see LD())."""
import re,sys
M=[(-0.574,1.43,0.144),(0.426,0.43,0.144),(0.426,1.43,-0.856)]
def flip(r,g,b):
    o=[]
    for row in M:
        v=255-(row[0]*r+row[1]*g+row[2]*b);o.append(max(0,min(255,round(v))))
    return o
REL='rgb(from {c} calc(255 + .574*r - 1.43*g - .144*b) calc(255 - .426*r - .43*g - .144*b) calc(255 - .426*r - 1.43*g + .856*b) / alpha)'
NAMED={'white':(255,255,255),'black':(0,0,0),'red':(255,0,0),'blue':(0,0,255),'green':(0,128,0),'gray':(128,128,128),'grey':(128,128,128),
 'orange':(255,165,0),'yellow':(255,255,0),'gold':(255,215,0),'navy':(0,0,128),'silver':(192,192,192)}
# custom properties that scripts set with plain colours (style="--mc:#..."): they are kept plain everywhere, and wrapped where CSS
# uses them as a colour, so script values and CSS defaults agree
JSRAW={'mc','gt','ac','c','tc','s1','s2','g1','g2','bd','ec'}
SKIP_PROP=re.compile(r'^(-webkit-)?mask|^content$|^font|^grid|^transition|^animation(?!-)|^animation-name|^will-change|^counter|^quotes|^src$|^unicode')
COLOR_PROPS=re.compile(r'color|background|border|outline|shadow|^fill$|^stroke$|^caret|^accent|^column-rule|^scrollbar|tap-highlight|text-stroke|text-decoration|stop-color|flood-color|lighting-color|^filter$|^backdrop-filter$|^-webkit-backdrop-filter$|^--')
def hx(c):return '#'+''.join(f'{v:02x}' for v in c)
def parse_hex(h):
    h=h[1:]
    if len(h) in(3,4):h=''.join(ch*2 for ch in h)
    r,g,b=int(h[0:2],16),int(h[2:4],16),int(h[4:6],16);a=int(h[6:8],16) if len(h)==8 else None
    return r,g,b,a
def num(t,scale=255):
    t=t.strip()
    if t.endswith('%'):return float(t[:-1])/100*scale
    return float(t)
def lit_func(name,args):
    """rgb()/rgba()/hsl() with plain numbers -> (r,g,b,alpha_str) or None"""
    if re.search(r'[a-z(]',args.replace('deg','').replace('turn','')):return None
    parts=re.split(r'\s*,\s*|\s+/\s+|\s*/\s*|\s+',args.strip())
    parts=[p for p in parts if p]
    try:
        if name in('rgb','rgba'):
            if len(parts) not in(3,4):return None
            r,g,b=(num(p) for p in parts[:3]);a=parts[3] if len(parts)==4 else None
            return r,g,b,a
        if name in('hsl','hsla'):
            if len(parts) not in(3,4):return None
            import colorsys
            h=float(parts[0].replace('deg',''))/360;s=num(parts[1],1);l=num(parts[2],1)
            r,g,b=colorsys.hls_to_rgb(h%1,l,s);a=parts[3] if len(parts)==4 else None
            return r*255,g*255,b*255,a
    except ValueError:return None
    return None
def wrap_lit(r,g,b,a,orig):
    f=flip(r,g,b)
    if a is None:return f'light-dark({hx(f)},{orig})'
    return f'light-dark(rgb({f[0]} {f[1]} {f[2]}/{a}),{orig})'
def match_paren(s,i):
    d=0;q=None;j=i
    while j<len(s):
        ch=s[j]
        if q:
            if ch==q:q=None
        elif ch in'"\'':q=ch
        elif ch=='(':d+=1
        elif ch==')':
            d-=1
            if d==0:return j
        j+=1
    return len(s)-1
def proc(v,colorctx=True):
    out=[];i=0;n=len(v)
    while i<n:
        ch=v[i]
        if ch in'"\'':
            j=v.find(ch,i+1);j=n-1 if j<0 else j;out.append(v[i:j+1]);i=j+1;continue
        if ch=='#':
            m=re.match(r'#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![0-9a-zA-Z_-])',v[i:])
            if m:
                r,g,b,a=parse_hex(m.group(0));out.append(wrap_lit(r,g,b,(f'{a/255:.4g}' if a is not None else None),m.group(0)));i+=len(m.group(0));continue
        m=re.match(r'([a-zA-Z_-][\w-]*)\(',v[i:])
        if m and (i==0 or not re.match(r'[\w-]',v[i-1])):
            name=m.group(1).lower();j=match_paren(v,i+len(m.group(1)));inner=v[i+len(m.group(0)):j];whole=v[i:j+1]
            vn=re.match(r'\s*--([\w-]+)',inner) if name=='var' else None
            if vn and vn.group(1) in JSRAW and colorctx:
                fb=''
                if ',' in inner:k=inner.index(',');fb=','+inner[k+1:]
                raw='var(--'+vn.group(1)+fb+')'
                out.append('light-dark('+REL.format(c=raw)+','+raw+')')
            elif name in('light-dark','url','var','env','attr','format','local','image-set','-webkit-image-set'):
                if name=='var' and ',' in inner:
                    k=inner.index(',');out.append(v[i:i+len(m.group(0))]+inner[:k+1]+proc(inner[k+1:])+')')
                else:out.append(whole)
            elif name in('rgb','rgba','hsl','hsla'):
                L=lit_func(name,inner)
                if L:out.append(wrap_lit(L[0],L[1],L[2],L[3],whole))
                else:out.append('light-dark('+REL.format(c=whole)+','+whole+')')
            elif name in('hwb','lab','lch','oklab','oklch','color'):
                out.append('light-dark('+REL.format(c=whole)+','+whole+')')
            else:
                out.append(v[i:i+len(m.group(0))]+proc(inner)+')')
            i=j+1;continue
        m=re.match(r'[a-zA-Z][\w-]*',v[i:])
        if m and (i==0 or not re.match(r'[\w#-]',v[i-1])):
            w=m.group(0)
            if colorctx and w.lower() in NAMED:
                c=NAMED[w.lower()];out.append(wrap_lit(*c,None,w))
            else:out.append(w)
            i+=len(w);continue
        out.append(ch);i+=1
    return ''.join(out)
def proc_decls(block):
    # split on ; at top level
    parts=[];d=0;q=None;st=0
    for j,ch in enumerate(block):
        if q:
            if ch==q:q=None
        elif ch in'"\'':q=ch
        elif ch=='(':d+=1
        elif ch==')':d-=1
        elif ch==';' and d==0:parts.append(block[st:j]);st=j+1
    parts.append(block[st:])
    res=[]
    for p in parts:
        k=p.find(':')
        if k<0:res.append(p);continue
        prop=p[:k].strip()
        pl=prop.lower()
        if not prop or SKIP_PROP.search(pl) or not COLOR_PROPS.search(pl):res.append(p);continue
        val=p[k+1:]
        if pl.startswith('--') and pl[2:] in JSRAW:res.append(p);continue
        # named colours only in plain colour properties
        res.append(p[:k+1]+proc(val,colorctx=not pl.startswith('--') or True))
    return ';'.join(res)
def uncompile(css):
    out=[];i=0
    while True:
        j=css.find('light-dark(',i)
        if j<0:out.append(css[i:]);break
        e=match_paren(css,j+10);inner=css[j+11:e]
        # split at the top-level comma
        d=0;k=None
        for x,ch in enumerate(inner):
            if ch=='(':d+=1
            elif ch==')':d-=1
            elif ch==',' and d==0:k=x;break
        out.append(css[i:j]);out.append(uncompile(inner[k+1:]) if k is not None else inner);i=e+1
    return ''.join(out)
def compile_css(css):
    out=[];i=0;n=len(css)
    # walk: copy comments, find innermost {...} blocks without nested braces
    while i<n:
        if css.startswith('/*',i):
            j=css.find('*/',i+2);j=n if j<0 else j+2;out.append(css[i:j]);i=j;continue
        ch=css[i]
        if ch=='{':
            # find end; if nested '{' before '}', it's an at-rule block: copy brace and continue
            j=i+1;nested=False;q=None
            while j<n:
                c2=css[j]
                if css.startswith('/*',j):
                    e=css.find('*/',j+2);j=n if e<0 else e+2;continue
                if q:
                    if c2==q:q=None
                elif c2 in'"\'':q=c2
                elif c2=='{':nested=True;break
                elif c2=='}':break
                j+=1
            if nested:out.append('{');i+=1;continue
            body=css[i+1:j]
            # protect comments inside
            segs=re.split(r'(/\*[\s\S]*?\*/)',body)
            body2=''.join(s if s.startswith('/*') else proc_decls(s) for s in segs)
            out.append('{'+body2+'}');i=j+1;continue
        out.append(ch);i+=1
    return ''.join(out)
if __name__=='__main__':
    p=sys.argv[1];s=open(p).read()
    a=s.index('<style>')+len('<style>');b=s.index('</style>',a)
    css=s[a:b]
    if '--fresh' in sys.argv:css=uncompile(css)
    new=compile_css(css)
    print('css',len(css),'->',len(new),'light-dark',new.count('light-dark('))
    if '--dry' not in sys.argv:open(p,'w').write(s[:a]+new+s[b:])
