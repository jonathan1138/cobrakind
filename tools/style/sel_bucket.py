"""Cheaper selectors, same matches and same specificity (JD, Dec 22 night).
Chrome files every rule under the id, class or tag of its last compound; a last compound whose only id/class/tag sits inside a
multi-argument :is() (the ':is(#zz#zz, div)' specificity trick, or ':is(.a, .b)') can't be filed, so the rule is tried on every
element at every style update. The same goes for :is() lists in ancestor compounds, which also defeat Chrome's quick ancestor check.
This splits such :is() lists into separate selectors, padding each with never-matching :not(#zzp)/:not(.zzp)/:not(zzp) so every
selector keeps exactly the original specificity.  python3 tools/style/sel_bucket.py index.html [--dry]"""
import re,sys,itertools
ROOTPFX=re.compile(r'^(html(\[data-theme=light\]|:not\(\[data-theme=light\]\)|:root)?(\s+body(\.[\w-]+)*)?|body)$')
def split_top(s,seps=','):
    out=[];d=0;b=0;q=None;st=0
    for i,ch in enumerate(s):
        if q:
            if ch==q:q=None
            continue
        if ch in'"\'':q=ch
        elif ch=='(':d+=1
        elif ch==')':d-=1
        elif ch=='[':b+=1
        elif ch==']':b-=1
        elif ch in seps and d==0 and b==0:out.append(s[st:i]);st=i+1
    out.append(s[st:]);return out
def complex_parts(sel):
    """-> list of [compound, combinator_after] ; combinators ' ', '>', '+', '~'"""
    parts=[];d=0;b=0;q=None;cur='';i=0;s=sel.strip()
    while i<len(s):
        ch=s[i]
        if q:
            cur+=ch
            if ch==q:q=None
            i+=1;continue
        if ch in'"\'':q=ch;cur+=ch;i+=1;continue
        if ch=='(':d+=1
        elif ch==')':d-=1
        elif ch=='[':b+=1
        elif ch==']':b-=1
        if d==0 and b==0 and ch in' >+~':
            j=i;comb=' '
            while j<len(s) and s[j] in' >+~':
                if s[j]!=' ':comb=s[j]
                j+=1
            parts.append((cur,comb));cur='';i=j;continue
        cur+=ch;i+=1
    parts.append((cur,None));return parts
def simples(comp):
    """split a compound into simple selectors"""
    out=[];i=0;n=len(comp)
    while i<n:
        ch=comp[i]
        if ch=='[':
            j=comp.index(']',i);out.append(comp[i:j+1]);i=j+1;continue
        if ch in'.#':
            m=re.match(r'[.#][\w\\-]+',comp[i:]);out.append(m.group(0));i+=len(m.group(0));continue
        if ch==':':
            m=re.match(r'::?[\w-]+',comp[i:]);j=i+len(m.group(0))
            if j<n and comp[j]=='(':
                d=0;k=j
                while k<n:
                    if comp[k]=='(':d+=1
                    elif comp[k]==')':
                        d-=1
                        if d==0:break
                    k+=1
                out.append(comp[i:k+1]);i=k+1
            else:out.append(comp[i:j]);i=j
            continue
        m=re.match(r'\*|[\w-]+',comp[i:])
        if not m:raise ValueError('bad compound '+comp)
        out.append(m.group(0));i+=len(m.group(0))
    return out
def spec_sel(sel):
    a=[0,0,0]
    for comp,_ in complex_parts(sel):
        x=spec_comp(comp);a=[a[i]+x[i] for i in range(3)]
    return tuple(a)
def spec_list(lst):
    return max((spec_sel(x) for x in split_top(lst)),default=(0,0,0))
def spec_comp(comp):
    a=[0,0,0]
    for s in simples(comp):
        if s.startswith('#'):a[0]+=1
        elif s.startswith('.') or s.startswith('['):a[1]+=1
        elif s.startswith('::'):a[2]+=1
        elif s.startswith(':'):
            m=re.match(r':([\w-]+)\((.*)\)$',s,re.S)
            if m:
                nm=m.group(1).lower()
                if nm=='where':pass
                elif nm in('is','not','has','matches','-webkit-any'):
                    x=spec_list(m.group(2));a=[a[i]+x[i] for i in range(3)]
                elif nm in('nth-child','nth-last-child') and ' of ' in m.group(2):
                    x=spec_list(m.group(2).split(' of ',1)[1]);a=[a[i]+x[i] for i in range(3)];a[1]+=1
                else:a[1]+=1
            elif s.lower() in(':before',':after',':first-line',':first-letter'):a[2]+=1
            else:a[1]+=1
        elif s!='*':a[2]+=1
    return tuple(a)
def bucketable(comp):
    for s in simples(comp):
        if re.match(r'(#|\.)?zz\w*$',s):continue
        if s.startswith('#'):return True
        if s.startswith('.') or s.startswith('[') :return True
        if re.match(r'[a-zA-Z]',s):return True
        if s.startswith('::'):return True   # pseudo-element rules are filed apart
    return False
def NEVERf(x):
    try:P=complex_parts(x)
    except Exception:return False
    for c,_ in P:
        S=simples(c)
        if S and all(re.match(r'(#|\.)?zz\w*$',s) for s in S):return True
    return False
class _N:
    @staticmethod
    def match(x):return NEVERf(x)
NEVER=_N()
def is_compound(x):return len(complex_parts(x))==1
def pad(diff):
    return ':not(#zzp)'*diff[0]+':not(.zzp)'*diff[1]+':not(zzp)'*diff[2]
def insert_pad(comp,p):
    k=comp.find('::')
    return comp+p if k<0 else comp[:k]+p+comp[k:]
def expand_compound(comp):
    """compound with no bucketable simple selector and a top-level multi-argument :is() -> list of equivalent compounds, or None.
    Each argument becomes its own compound: merged in plainly when the padding works out, else as :where(arg) (Chrome files a
    one-argument :where/:is by its contents) padded to the whole :is()'s specificity."""
    S=simples(comp)
    for idx,s in enumerate(S):
        m=re.match(r':(is|matches)\((.*)\)$',s,re.S)
        if not m:continue
        args=[x.strip() for x in split_top(m.group(2))]
        live=[x for x in args if not NEVER.match(x)]
        if len(args)<2 or not live or any('::' in x for x in live):continue
        top=spec_list(m.group(2));out=[]
        rest=S[:idx]+S[idx+1:]
        typ=''
        if rest and re.match(r'[a-zA-Z*]',rest[0]):typ=rest[0];rest=rest[1:]
        for x in live:
            sx=spec_sel(x);diff=tuple(top[i]-sx[i] for i in range(3))
            if is_compound(x) and min(diff)>=0 and not (typ and typ!='*' and re.match(r'[a-zA-Z]',x)):
                xs=simples(x)
                if xs and re.match(r'[a-zA-Z*]',xs[0]):
                    new=xs[0]+''.join(xs[1:])+''.join(rest)
                else:new=(typ if typ!='*' else '')+x+''.join(rest)
                out.append(insert_pad(new,pad(diff)))
            else:
                new=(typ if typ!='*' else '')+':where('+x+')'+''.join(rest)
                out.append(insert_pad(new,pad(top)))
        return out
    return None
def rewrite_sel(sel):
    sel=sel.strip()
    if not sel or sel.startswith('@'):return [sel]
    try:P=complex_parts(sel)
    except Exception:return [sel]
    choices=[];changed=False
    for k,(comp,comb) in enumerate(P):
        try:
            last=(k==len(P)-1)
            if bucketable(comp):choices.append([comp]);continue
            # last compound that is just :is(complex args...) under a root-level prefix
            if last and k>0:
                pfx=' '.join(c+('' if cb==' ' else ' '+cb) for c,cb in P[:k]).strip()
                S=simples(comp);m=re.match(r':(is|matches)\((.*)\)$',S[0],re.S) if len(S)==1 else None
                if m and ROOTPFX.match(re.sub(r'\s+',' ',pfx)) and all(cb==' ' for _,cb in P[:k]):
                    args=[x.strip() for x in split_top(m.group(2))];live=[x for x in args if not NEVER.match(x)]
                    if live and not any(re.match(r'(html|body)\b',x) or x.startswith(('>','+','~')) or '::' in x or ':host' in x for x in live):
                        top=spec_list(m.group(2));res=[]
                        for x in live:
                            xp=complex_parts(x);parts=[]
                            for c,cb in xp:
                                w=c if c=='*' else ':where('+c+')'
                                parts.append(w+('' if cb is None else (' ' if cb==' ' else ' '+cb+' ')))
                            s2=''.join(parts);res.append(pfx+' '+insert_pad(s2,pad(top)))
                        if res:return res
            e=expand_compound(comp)
            if e and len(e)<=8:choices.append(e);changed=True;continue
        except Exception:pass
        choices.append([comp])
    if not changed:return [sel]
    out=[]
    for combo in itertools.product(*choices):
        s=''
        for (c,(_,cb)) in zip(combo,P):s+=c+('' if cb is None else (' ' if cb==' ' else ' '+cb+' '))
        out.append(s)
    if len(out)>12:return [sel]
    return out
def process(css):
    out=[];i=0;n=len(css);kf=0;stack=[]
    while i<n:
        if css.startswith('/*',i):
            j=css.find('*/',i+2)+2;out.append(css[i:j]);i=j;continue
        # find next { or } or comment
        j=i;q=None
        while j<n:
            ch=css[j]
            if q:
                if ch==q:q=None
            elif ch in'"\'':q=ch
            elif css.startswith('/*',j):break
            elif ch in'{}':break
            j+=1
        pre=css[i:j]
        if j>=n:out.append(pre);break
        if css.startswith('/*',j):out.append(pre);i=j;continue
        if css[j]=='}':
            out.append(pre+'}');stack and stack.pop();i=j+1;continue
        p=pre.strip()
        if p.startswith('@'):
            stack.append('kf' if re.match(r'@(-webkit-)?keyframes',p) else 'at');out.append(pre+'{');i=j+1;continue
        if 'kf' in stack:
            stack.append('r');out.append(pre+'{');i=j+1;continue
        # style rule: rewrite prelude, copy body
        lead=pre[:len(pre)-len(pre.lstrip())]
        sels=split_top(p);new=[]
        for s in sels:new.extend(rewrite_sel(s))
        stack.append('r');out.append(lead+','.join(new)+'{');i=j+1
    return ''.join(out)
if __name__=='__main__':
    p=sys.argv[1];s=open(p).read();a=s.index('<style>')+7;b=s.index('</style>',a)
    css=s[a:b];new=process(css)
    print('css',len(css),'->',len(new))
    if '--dry' not in sys.argv:open(p,'w').write(s[:a]+new+s[b:])
    else:
        import difflib
        A=re.findall(r'[^{}]+\{',css);B=re.findall(r'[^{}]+\{',new)
        ch=[(x,y) for x,y in zip(A,B) if x!=y][:25]
        for x,y in ch:print('-',x.strip()[-150:]);print('+',y.strip()[-300:]);print()
