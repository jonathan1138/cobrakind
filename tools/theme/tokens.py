"""Put every UI colour in the CSS on the colour list (docs/COLOURS.md). Dec 24 revamp, run once:
    python3 tools/theme/tokenize.py index.html [--dry] [--report]
What it does, rule by rule (pictures and drawings are left exactly as they are, see ART):
- light-only rules (html[data-theme=light] ...): their colour declarations go; light mode now comes from the tokens.
- dark-only rules (html:not([data-theme=light]) ...): kept for both modes (same specificity, qualifier always true).
- each colour is read at its dark value and replaced by the token for its job: page/surfaces (bg s1 s2 s3), text (t1 t2 t3,
  on = text on a filled button), lines, and the four accents (want sell up dn). Faint accent tints survive only on the board.
- gradients on surfaces become one flat colour; glows (colour fading to transparent) and coloured shadows go; plain shadows stay
  only on things that float (menus, sheets, dialogs, toasts); backdrop blur and text shadows go.
"""
import re,sys,math,colorsys,collections
sys.path.insert(0,'tools/theme');import csstree as T

TOK_ROOT=(":root{--n-bg:light-dark(#F4F6F9,#0E1524);--n-s1:light-dark(#FFFFFF,#151D2E);--n-s2:light-dark(#EDF0F5,#1C2538);"
 "--n-s3:light-dark(#E3E8EF,#2A354B);--n-line:light-dark(#DDE2EA,#2A354B);--n-t1:light-dark(#0E1524,#E7E9EE);--n-px:light-dark(#384052,#E7E9EE);--n-edge:light-dark(#9199AC,#65718B);--x-good:light-dark(#065431,#71B898);--x-bad:light-dark(#6E3B2A,#CE835F);--x-badf:light-dark(#6E3B2A,#83452E);--x-badon:light-dark(#FFFFFF,#E7E9EE);"
 "--n-t2:light-dark(#4E576B,#9199AC);--n-t3:light-dark(#6B7487,#65718B);--n-on:light-dark(#FFFFFF,#0E1524);"
 "--x-want:light-dark(#8A5A00,#F5B82E);--x-sell:light-dark(#0D6E89,#67E8F9);--x-up:light-dark(#00873C,#4ADE80);--x-dn:light-dark(#C2364D,#FB7185);"
 "--x-want-t:light-dark(rgb(138 90 0/.09),rgb(245 184 46/.11));--x-sell-t:light-dark(rgb(13 110 137/.09),rgb(103 232 249/.10));"
 "--x-up-t:light-dark(rgb(0 135 60/.09),rgb(74 222 128/.10));--x-dn-t:light-dark(rgb(194 54 77/.09),rgb(251 113 133/.10));"
 "--n-tint:light-dark(rgb(14 21 36/.05),rgb(255 255 255/.06));--n-veil:light-dark(rgb(14 21 36/.08),rgb(0 0 0/.22));"
 "--n-dlg:light-dark(#FFFFFF,#1C2538);--n-scrim:light-dark(rgb(16 20 28/.38),rgb(0 0 0/.62));--n-shc:light-dark(rgb(16 20 28/.14),rgb(0 0 0/.5))}\n")
# tokens' dark values (for nearest picks)
DK={'bg':'#0E1524','s1':'#151D2E','s2':'#1C2538','s3':'#2A354B','t1':'#E7E9EE','t2':'#9199AC','t3':'#65718B'}
# pictures, drawings, logos, avatars, maps: never touched
ART=re.compile(r'\.(obj|pm|thumb|pinth|pframe|hwo|hwth|setart|bkst-art|hmart|heroart|tcob|tcwin|tccard|fkbox|fkwin|fkstk|pkbx|pkbxw|'
 r'carob|clstrip|clart|clcov|phnew|hasdrw|admdrw|arob|pnob|zraw|bdav|av|hmav|ckmark|ckbk|cvshot|bkexa|bkexfan|bkmrc|bmart|bklia|'
 r'mkring|setcard|cv|ppart|logo|hmk|fkob|tcard|zin)(?![\w-])|leaflet|(?<![\w-])(img|video|canvas|picture)(?![\w-])|\[data-art')
BOARD=re.compile(r'\.(hmc|dpc|lvl|fill|nga|ngb|lvcol|hrow|dpob)(?![\w-])')
STATE=re.compile(r'\.on\b|:focus|\[aria-(selected|pressed|current|checked)|\.sel\b|\.cur\b|\.act\b|:checked|\.pick\b|\.active\b')
FLOAT=re.compile(r'menu|pop|drop|sheet|dlg|dialog|modal|toast|tip(?![a-z])|ctx|drawer|zoom|tray|#mem|sug|float|lens|picker|ticket|ptk|#ckshdn|hud|flyout|ac-list|combo',re.I)
CONTENT_VARS={'mc','gt','ac','c','tc','s1','s2','g1','g2','bd','ec','gl','pal','lgln','lga','lgad','lgb','lgbd','lgsn','lgeye','lggl','p','w','d','pfac'}
COLOR_PROP=re.compile(r'^(color|background(-color|-image)?|border(-(top|right|bottom|left))?(-color)?|outline(-color)?|box-shadow|fill|stroke|'
 r'caret-color|accent-color|text-decoration(-color)?|column-rule(-color)?|scrollbar-color|-webkit-text-fill-color|-webkit-tap-highlight-color|stop-color|text-emphasis-color)$')
DROP_PROP=re.compile(r'^(-webkit-)?backdrop-filter$|^text-shadow$')
NAMED={'white':(255,255,255),'black':(0,0,0),'red':(255,0,0),'blue':(0,0,255),'green':(0,128,0),'gray':(128,128,128),'grey':(128,128,128),
 'orange':(255,165,0),'yellow':(255,255,0),'gold':(255,215,0),'navy':(0,0,128),'silver':(192,192,192)}
def hexrgb(h):
    h=h.lstrip('#')
    if len(h) in(3,4):h=''.join(c*2 for c in h)
    a=int(h[6:8],16)/255 if len(h)==8 else 1.0
    return (int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),a)
def lstar(rgb):
    def lin(c):
        c/=255;return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
    r,g,b=rgb[:3];Y=.2126*lin(r)+.7152*lin(g)+.0722*lin(b)
    return 116*(Y**(1/3) if Y>.008856 else 7.787*Y+16/116)-16
def over(c,base):
    r,g,b,a=c;R,G,B=hexrgb(base)[:3]
    return (r*a+R*(1-a),g*a+G*(1-a),b*a+B*(1-a),1.0)
def mp(s,i):
    d=0;q=None
    for j in range(i,len(s)):
        ch=s[j]
        if q:
            if ch==q:q=None
        elif ch in'"\'':q=ch
        elif ch=='(':d+=1
        elif ch==')':
            d-=1
            if d==0:return j
    return len(s)-1
def topsplit(s,sep=','):
    out=[];d=0;st=0;q=None
    for k,ch in enumerate(s):
        if q:
            if ch==q:q=None
        elif ch in'"\'':q=ch
        elif ch=='(':d+=1
        elif ch==')':d-=1
        elif ch==sep and d==0:out.append(s[st:k]);st=k+1
    out.append(s[st:]);return out
def wsplit(s):
    out=[];d=0;cur=''
    for ch in s:
        if ch=='(':d+=1
        elif ch==')':d-=1
        if ch.isspace() and d==0:
            if cur:out.append(cur);cur=''
        else:cur+=ch
    if cur:out.append(cur)
    return out
ENV={}   # custom property -> dark colour expr
class Unknown(Exception):pass
def num(t,scale=255):
    t=t.strip()
    if t.endswith('%'):return float(t[:-1])/100*scale
    return float(t)
def ev(x,depth=0):
    """dark value of a colour expression -> (r,g,b,a); raises Unknown for content colours"""
    x=x.strip()
    if depth>12:raise Unknown(x)
    xl=x.lower()
    if xl=='transparent':return (0,0,0,0.0)
    if xl in('currentcolor','inherit','initial','unset','none'):raise Unknown(x)
    if xl in NAMED:return NAMED[xl]+(1.0,)
    if re.fullmatch(r'#[0-9a-fA-F]{3,8}',x):return hexrgb(x)
    m=re.match(r'([a-zA-Z-]+)\(',x)
    if not m:raise Unknown(x)
    name=m.group(1).lower();inner=x[len(m.group(0)):mp(x,len(m.group(1)))]
    if name=='light-dark':
        p=topsplit(inner);return ev(p[1],depth+1)
    if name=='var':
        p=topsplit(inner);v=p[0].strip()[2:]
        if v in CONTENT_VARS:raise Unknown(x)
        if v in ENV:return ev(ENV[v],depth+1)
        if len(p)>1:return ev(','.join(p[1:]),depth+1)
        raise Unknown(x)
    if name in('rgb','rgba'):
        if 'from ' in inner:raise Unknown(x)
        parts=[q for q in re.split(r'[\s,/]+',inner.strip()) if q]
        r,g,b=(num(q) for q in parts[:3]);a=num(parts[3],1) if len(parts)>3 else 1.0
        return (r,g,b,a)
    if name in('hsl','hsla'):
        parts=[q for q in re.split(r'[\s,/]+',inner.strip()) if q]
        h=float(parts[0].replace('deg',''))/360;s_=num(parts[1],1);l=num(parts[2],1)
        r,g,b=colorsys.hls_to_rgb(h%1,l,s_);a=num(parts[3],1) if len(parts)>3 else 1.0
        return (r*255,g*255,b*255,a)
    if name=='color':
        parts=[q for q in re.split(r'[\s/]+',inner.strip()) if q]
        if parts[0]!='srgb':raise Unknown(x)
        r,g,b=(float(q)*255 for q in parts[1:4]);a=float(parts[4]) if len(parts)>4 else 1.0
        return (r,g,b,a)
    if name=='color-mix':
        p=topsplit(inner)
        def part(t):
            t=t.strip();m2=re.search(r'\s+(\d+(?:\.\d+)?)%\s*$',t)
            if m2:return ev(t[:m2.start()],depth+1),float(m2.group(1))/100
            m2=re.match(r'^(\d+(?:\.\d+)?)%\s+',t)
            if m2:return ev(t[m2.end():],depth+1),float(m2.group(1))/100
            return ev(t,depth+1),None
        (c1,p1),(c2,p2)=part(p[1]),part(p[2])
        if p1 is None and p2 is None:p1=p2=.5
        elif p1 is None:p1=1-p2
        elif p2 is None:p2=1-p1
        tot=p1+p2;mult=min(1,tot);p1/=tot;p2/=tot
        a=c1[3]*p1+c2[3]*p2
        if a<=0:return (0,0,0,0.0)
        rgb=[(c1[i]*c1[3]*p1+c2[i]*c2[3]*p2)/a for i in range(3)]
        return (rgb[0],rgb[1],rgb[2],a*mult)
    raise Unknown(x)
def family(c):
    r,g,b,a=c;h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255);h*=360
    if s<.45 or l<.30 or l>.86:return None
    if 20<=h<62:return 'want'
    if 75<=h<166:return 'up'
    if 166<=h<200:return 'sell'
    if h>=320 or h<20:return 'dn'
    return None
def nearest(L,names):
    return min(names,key=lambda n:abs(lstar(hexrgb(DK[n]))-L))
STATS=collections.Counter()
class Ctx:
    def __init__(s,sel):s.sel=sel;s.board=bool(BOARD.search(sel));s.float=bool(FLOAT.search(sel));s.fill=None
def tok_surface(c,cx):
    r,g,b,a=c
    if a<.03:return 'transparent'
    f=family(c)
    if f:
        if a>=.5:return f'var(--x-{f})'
        if cx.board:return f'var(--x-{f}-t)'
        c=over(c,DK['s1'])
    L=lstar(over(c,DK['s1']) if a<1 else c)
    Lraw=lstar(c[:3]+(1,))
    if a<1 and Lraw<12:  # black veils
        if a>=.3:
            if re.search(r'scrim|veil|shade|backdrop|overlay|\.modal|#intm|celebg|#ov\b|\.ov\b',cx.sel):return 'var(--n-scrim)'   # behind a dialog
            if cx.float:return 'var(--n-dlg)'   # menus, pickers, popovers: solid, one step above the page
            return 'var(--n-bg)'
        return 'var(--n-veil)'
    if a<.2 and Lraw>60:return 'var(--n-tint)'   # faint white wash: stays a wash (works on fills and photos too)
    if cx.sheet and L<18:return 'var(--n-dlg)'   # a dialog sheet itself (or its footer): solid, one step above the page
    if L<8.6:return 'var(--n-bg)'
    if L<12.3:return 'var(--n-s1)'
    if L<18:return 'var(--n-s2)'
    if STATE.search(cx.sel) and L>=40:return 'var(--n-t1)' if L>=68 else 'var(--n-t2)'   # a switched-on track, a picked dot
    if L>=68 and (cx.darktext or cx.mark):return 'var(--n-t1)'   # inverse fill (white button) or a knob / dot / mark
    return 'var(--n-s3)'
def tok_text(c,cx):
    r,g,b,a=c
    if a<.03:return 'transparent'
    f=family(c)
    if f:return f'var(--x-{f})'
    if cx.fill:return 'var(--n-on)'
    L=lstar(over(c,DK['s1']))
    if L>=80:return 'var(--n-t1)'
    if L>=55:return 'var(--n-t2)'
    if L>=30:return 'var(--n-t3)'
    return 'var(--n-on)'
def tok_line(c,cx):
    r,g,b,a=c
    if a<.03:return 'transparent'
    f=family(c)
    if f and a>=.25:
        if cx.board or STATE.search(cx.sel) or re.search(r'\.top\b',cx.sel) or cx.textfam==f:
            return f'var(--x-{f})'
        return 'var(--n-line)'
    L=lstar(over(c,DK['s1']))
    if L>=40 and STATE.search(cx.sel):return 'var(--n-t2)'   # a selected thing's ring
    return 'var(--n-line)'
COLFN=re.compile(r'(?<![\w-])(light-dark|rgba?|hsla?|color-mix|color|var)\(|#[0-9a-fA-F]{3,8}(?![\w-])|(?<![\w#-])(transparent|white|black|red|blue|green|gray|grey|orange|yellow|gold|navy|silver)(?![\w-])',re.I)
def map_colours(v,fn,cx):
    """replace each colour expression in v (outside gradients) by fn(colour)"""
    out=[];i=0
    while i<len(v):
        m=COLFN.search(v,i)
        if not m:out.append(v[i:]);break
        out.append(v[i:m.start()])
        if m.group(1):
            e=mp(v,m.start()+len(m.group(1)));expr=v[m.start():e+1]
        else:expr=m.group(0);e=m.end()-1
        if m.group(1) and m.group(1).lower()=='var' and not is_colour_var(expr):
            out.append(expr)
        else:
            try:out.append(fn(ev(expr),cx));STATS['mapped']+=1
            except Unknown:out.append(expr);STATS['kept-content']+=1
            except Exception:out.append(expr);STATS['kept-error']+=1
        i=e+1
    return ''.join(out)
def is_colour_var(expr):
    m=re.match(r'var\(\s*--([\w-]+)',expr)
    if not m:return False
    n=m.group(1)
    return n in ENV and n not in CONTENT_VARS
GRAD=re.compile(r'(?<![\w-])(repeating-)?(linear|radial|conic)-gradient\(',re.I)
def grad_stops(g):
    inner=g[g.index('(')+1:mp(g,g.index('('))];parts=topsplit(inner);cols=[]
    for p in parts:
        p=p.strip()
        m=COLFN.search(p)
        if not m:continue
        if m.group(1):expr=p[m.start():mp(p,m.start()+len(m.group(1)))+1]
        else:expr=m.group(0)
        if m.group(1) and m.group(1).lower()=='var' and not is_colour_var(expr):raise Unknown(expr)
        cols.append(ev(expr))
    return cols
def is_shape(g):
    inner=g[g.index('(')+1:mp(g,g.index('('))];pos=[]
    parts=topsplit(inner)
    if parts and not COLFN.search(parts[0]):parts=parts[1:]   # the size / position / angle part is not a colour stop
    for p in parts:
        ps=re.findall(r'(-?[\d.]+)(px|%)',re.sub(r'\([^()]*(\([^()]*\))*[^()]*\)','',p))
        if len(ps)>=2:return True
        if ps:pos.append(ps[0])
    for (v1,u1),(v2,u2) in zip(pos,pos[1:]):
        if u1==u2=='px' and abs(float(v2)-float(v1))<=2:return True
        if u1==u2=='%' and abs(float(v2)-float(v1))<=1:return True
    return False
def avg(cols):
    ws=[c[3] for c in cols];W=sum(ws)
    if W<=0:return (0,0,0,0.0)
    return tuple(sum(c[i]*c[3] for c in cols)/W for i in range(3))+(W/len(cols),)
def do_background(v,cx):
    """returns new value; layers: drop glows, flatten gradients to one colour"""
    imp=''
    m=re.search(r'\s*!\s*important\s*$',v)
    if m:imp=v[m.start():];v=v[:m.start()]
    if 'url(' in v or 'image-set' in v:return map_colours(v,tok_surface,cx)+imp
    layers=topsplit(v);keep=[]
    for L in layers:
        g=GRAD.search(L)
        if not g:
            keep.append(map_colours(L,tok_surface,cx).strip());continue
        gstart=g.start();gend=mp(L,g.end()-1);gx=L[gstart:gend+1]
        try:cols=grad_stops(gx)
        except Unknown:keep.append('var(--n-s1)');STATS['grad-content']+=1;continue
        if not cols:keep.append(L.strip());continue
        has_clear=any(c[3]<.03 for c in cols);solid=[c for c in cols if c[3]>=.03]
        if is_shape(gx):keep.append(map_colours(gx,tok_text,cx));STATS['shape-kept']+=1;continue
        if g.group(1):STATS['grad-repeat-drop']+=1;continue   # stripes / dots on UI
        if has_clear and (g.group(2).lower()!='linear' or not re.search(r'fade|scd|atl|atr|mask|edge|shade',cx.sel)):
            STATS['glow-drop']+=1;continue
        if has_clear:
            keep.append(map_colours(gx,tok_surface,cx));STATS['fade-kept']+=1;continue
        c=avg(solid);STATS['grad-flat']+=1
        keep.append(tok_surface(c,cx))
    if not keep:return 'transparent'+imp
    # a flat colour can only be the last layer
    flats=[k for k in keep if not GRAD.search(k) and 'url(' not in k]
    grads=[k for k in keep if GRAD.search(k)]
    if flats:
        f0=flats[0].strip() or 'transparent'
        col=f0.split()[0] if re.match(r'(var\(--[nx]-[\w-]+\)|transparent)(\s|$)',f0) and len(flats)>1 else f0
        res=grads+[col]
    else:res=grads
    return ','.join(res)+imp
def do_shadow(v,cx):
    imp=''
    m=re.search(r'\s*!\s*important\s*$',v)
    if m:imp=v[m.start():];v=v[:m.start()]
    if v.strip().lower() in('none','initial','unset','inherit'):return v+imp
    out=[]
    for L in topsplit(v):
        parts=wsplit(L.strip())
        inset='inset' in [p.lower() for p in parts]
        lens=[p for p in parts if re.fullmatch(r'-?[\d.]+(px|em|rem)?|0',p)]
        cparts=[p for p in parts if p.lower()!='inset' and p not in lens]
        cexpr=' '.join(cparts) or 'currentcolor'
        try:c=ev(cexpr)
        except Unknown:out.append(L.strip());STATS['shadow-content']+=1;continue
        except Exception:out.append(L.strip());continue
        nums=[float(re.sub(r'[a-z]+','',p) or 0) for p in lens]+[0,0,0,0]
        blur,spread=nums[2],nums[3]
        if c[3]<.03:continue
        if inset and blur==0:   # ring
            out.append(' '.join(['inset']+lens+[tok_line(c,cx)]));STATS['ring']+=1;continue
        if not inset and blur==0 and nums[0]==0 and nums[1]==0 and spread>0:
            out.append(' '.join(lens+[tok_line(c,cx)]));STATS['ring']+=1;continue
        if family(c) or inset:STATS['shadow-drop-colour']+=1;continue
        if cx.float and nums[1]>=0:
            out.append(' '.join(lens+['var(--n-shc)']));STATS['shadow-float']+=1;continue
        STATS['shadow-drop']+=1
    return (','.join(out) if out else 'none')+imp
def textfam(body):
    for d in T.split_decls(body):
        k=d.find(':')
        if k>0 and d[:k].strip().lower()=='color':
            try:return family(ev(re.sub(r'!\s*important','',d[k+1:])))
            except Exception:return None
    return None
def fill_of(body):
    """does this rule paint a filled button (accent or inverse fill)?"""
    for d in T.split_decls(body):
        k=d.find(':')
        if k<0:continue
        p=d[:k].strip().lower()
        if p in('background','background-color'):
            v=re.sub(r'!\s*important','',d[k+1:])
            try:
                g=GRAD.search(v)
                c=avg([x for x in grad_stops(v[g.start():mp(v,g.end()-1)+1]) if x[3]>=.03]) if g else ev(topsplit(v)[-1].split()[0] if not v.strip().startswith(('var','light','rgb','hsl','color','#')) else v)
            except Exception:continue
            if c[3]>=.5 and (family(c) or lstar(c)>=68):return True
    return False
def darktext(body):
    for d in T.split_decls(body):
        k=d.find(':')
        if k>0 and d[:k].strip().lower()=='color':
            try:c=ev(re.sub(r'!\s*important','',d[k+1:]));return lstar(over(c,DK['s1']))<40
            except Exception:return False
    return False
def is_light_only(sel):
    sels=T.split_sel(sel)
    def lo(x):
        y=re.sub(r':not\([^)]*\)','',x)
        return '[data-theme=light]' in y
    return all(lo(x) for x in sels)
def is_art(sel):return bool(ART.search(sel))
def colour_decl(p,v):
    if p.startswith('--'):
        return bool(re.search(r'#[0-9a-fA-F]{3}|\brgba?\(|\bhsla?\(|light-dark\(|color-mix\(|gradient\(|(?<![\w-])transparent(?![\w-])|var\(--',v))
    return bool(COLOR_PROP.match(p)) or p=='color-scheme'
def build_env(tree):
    """dark values of custom properties: the page's own (:root/html) value, or the only value it is ever given. A property set to
    different values by different parts and never on the page (--kc, each Recent card's side colour) is contextual: it stays a
    var() and each of its definitions is mapped on its own"""
    defs=collections.defaultdict(set);root={}
    for r,ctx in T.walk(tree):
        if is_light_only(r['sel']):continue
        isroot=not ctx and re.fullmatch(r'\s*(:root|html)\s*',r['sel']) is not None
        for d in T.split_decls(r['body']):
            k=d.find(':')
            if k<0:continue
            p=d[:k].strip()
            if p.startswith('--') and p[2:] not in CONTENT_VARS:
                v=re.sub(r'!\s*important','',d[k+1:]).strip()
                if not GRAD.search(v):
                    defs[p[2:]].add(v)
                    if isroot and p[2:] not in root:root[p[2:]]=v
    for n,vs in defs.items():
        if n in root:ENV[n]=root[n]          # a palette colour of the page (its other values are per-part overrides)
        elif len(vs)==1:ENV[n]=next(iter(vs))
    for n in list(ENV):
        try:ev(ENV[n])
        except Exception:del ENV[n]
def var_token(n,v,cx):
    """custom property holding a colour: map by what it looks like"""
    try:c=ev(v)
    except Exception:return None
    f=family(c)
    if f:return f'var(--x-{f})' if c[3]>=.5 else f'var(--x-{f}-t)'
    L=lstar(over(c,DK['s1']));Lr=lstar(c[:3]+(1,))
    if c[3]<.4 and Lr>60:return 'var(--n-line)'
    if L>=55:return tok_text(c,cx)
    return tok_surface(c,cx)
def process(tree,report):
    removed_light=0;kept_art=0
    def proc_nodes(nodes):
        nonlocal removed_light,kept_art
        out=[]
        for x in nodes:
            if x['t']=='at':x['kids']=proc_nodes(x['kids']);out.append(x);continue
            if x['t']!='rule':out.append(x);continue
            sel=x['sel']
            if is_art(sel):
                kept_art+=1;out.append(x);continue
            decls=T.split_decls(x['body']);new=[]
            if is_light_only(sel):
                # light mode is the same page as dark with the tokens' light values: light-only rules go (layout ones too),
                # except the page's own colour-scheme switch
                for d in decls:
                    k=d.find(':')
                    if k>0:
                        p=d[:k].strip().lower();v=d[k+1:]
                        if p=='color-scheme' and not re.search(r'\s',sel.strip()):new.append(d);continue
                        if p.startswith('--') and not colour_decl(p,v) and not re.search(r'\s',sel.strip()):new.append(d);continue
                        if re.match(r'--(lg|ldu)',p):new.append(d);continue   # the logo's and CSS pictures' own light colours (art)
                    if d.strip():removed_light+=1
                x['body']=';'.join(new)
                if x['body'].strip(' ;\n\t'):out.append(x)
                continue
            x['sel']=sel.replace(':not([data-theme=light])',':not([data-ckx])')
            cx=Ctx(sel);cx.sheet=all(re.search(r'\.[\w-]*sheet(ft)?(?![\w-])[^\s>+~]*$',x2.strip()) for x2 in T.split_sel(re.sub(r'::?[\w-]+(\([^)]*\))?$','',sel.strip())));cx.fill=fill_of(x['body']);cx.textfam=textfam(x['body']);cx.darktext=darktext(x['body']);cx.mark=bool(re.search(r'border-radius:\s*50%|(?<![\w-])(width|height):\s*([0-9]|1[0-9]|2[0-4])(\.\d+)?px',x['body']))
            for d in decls:
                k=d.find(':')
                if k<0 or not d[:k].strip():new.append(d);continue
                p=d[:k].strip();pl=p.lower();v=d[k+1:]
                if DROP_PROP.match(pl):STATS['drop-'+pl]+=1;continue
                if pl=='color-scheme':
                    if re.fullmatch(r'\s*(:root|html)\s*',sel):new.append(d)
                    else:STATS['drop-color-scheme']+=1
                    continue
                if pl.startswith('--'):
                    if pl[2:] in CONTENT_VARS or not colour_decl(pl,v):new.append(d);continue
                    if GRAD.search(v):new.append(p+':'+do_background(v,cx));continue
                    imp=re.search(r'\s*!\s*important\s*$',v);vv=v[:imp.start()] if imp else v
                    t=var_token(pl[2:],vv,cx)
                    new.append(p+':'+(t+(imp.group(0) if imp else '') if t else v));continue
                if not COLOR_PROP.match(pl):new.append(d);continue
                if pl in('background','background-color'):nv=do_background(v,cx)
                elif pl=='background-image':
                    nv=do_background(v,cx)
                    if not GRAD.search(nv) and 'url(' not in nv:nv='none'+(' !important' if 'important' in nv else '')
                elif pl=='box-shadow':nv=do_shadow(v,cx)
                elif pl in('color','fill','stroke','caret-color','accent-color','-webkit-text-fill-color','text-decoration-color','text-decoration','stop-color','text-emphasis-color'):
                    nv=map_colours(v,tok_text,cx)
                elif pl=='scrollbar-color':nv=map_colours(v,lambda c,cx:'transparent' if c[3]<.03 else 'var(--n-line)',cx)
                elif pl=='-webkit-tap-highlight-color':nv=v
                else:nv=map_colours(v,tok_line,cx)   # borders, outlines, column rules
                new.append(p+':'+nv)
            x['body']=';'.join(new);out.append(x)
        return out
    t=proc_nodes(tree)
    if report:print('light-only colour decls removed',removed_light,'art rules kept',kept_art)
    return t
if __name__=='__main__':
    path=sys.argv[1];s,a,b=T.load(path);css=s[a:b];tree=T.parse(css)
    build_env(tree)
    tree=process(tree,True)
    nc=TOK_ROOT+T.ser(tree)
    print(dict(STATS));print('css',len(css),'->',len(nc))
    if '--dry' not in sys.argv:open(path,'w').write(s[:a]+nc+s[b:])
