# Dec 17: make `... :is(A, B, #zz#zz)` rules indexable. Chrome (and WebKit) file a rule under the id/class/tag of its rightmost
# compound; a compound that is only :is(list) has none, so the rule is tried on every element. Each argument A becomes its own
# selector `... :where(K):is(A, Z)`: K is A's own id/class/tag (adds nothing to specificity), Z never matches but carries the
# original :is() list's specificity, so matches and cascade are exactly as before. Usage: cssbucket.py in.html out.html
import re,sys
def scan_close(t,i):
    """t[i]=='(' or '[': return index of matching close"""
    op=t[i];cl={'(' :')','[':']'}[op];d=0;q=None;j=i
    while j<len(t):
        c=t[j]
        if q:
            if c=='\\':j+=2;continue
            if c==q:q=None
        elif c in '"\'':q=c
        elif c in '([':d+=1
        elif c in ')]':
            d-=1
            if d==0:return j
        j+=1
    raise ValueError('unbalanced '+t[i:i+60])
def split_top(t,sep=','):
    out=[];d=0;q=None;cur=0;i=0
    while i<len(t):
        c=t[i]
        if q:
            if c=='\\':i+=2;continue
            if c==q:q=None
        elif c in '"\'':q=c
        elif c in '([':d+=1
        elif c in ')]':d-=1
        elif c==sep and d==0:out.append(t[cur:i]);cur=i+1
        i+=1
    out.append(t[cur:]);return out
def last_compound(sel):
    """split selector into (prefix, compound) at the last top-level combinator"""
    sel=sel.rstrip();d=0;q=None;last=-1;i=0
    while i<len(sel):
        c=sel[i]
        if q:
            if c=='\\':i+=2;continue
            if c==q:q=None
        elif c in '"\'':q=c
        elif c in '([':d+=1
        elif c in ')]':d-=1
        elif d==0 and c in ' >+~\n\t':last=i
        i+=1
    return sel[:last+1],sel[last+1:]
IDENT=r'-?[_a-zA-Z\u00a0-\uffff][_a-zA-Z0-9\u00a0-\uffff-]*'
LEGACY_PE={'before','after','first-line','first-letter'}
def spec_list(lst):
    m=(0,0,0)
    for a in split_top(lst):m=max(m,spec(a.strip()))
    return m
def spec(sel):
    a=b=c=0;i=0;t=sel
    while i<len(t):
        ch=t[i]
        if ch=='#':m=re.match(IDENT,t[i+1:]);a+=1;i+=1+len(m.group(0));continue
        if ch=='.':m=re.match(IDENT,t[i+1:]);b+=1;i+=1+len(m.group(0));continue
        if ch=='[':j=scan_close(t,i);b+=1;i=j+1;continue
        if ch==':':
            if t[i+1:i+2]==':':
                m=re.match(IDENT,t[i+2:]);c+=1;i+=2+len(m.group(0))
                if i<len(t) and t[i]=='(':i=scan_close(t,i)+1
                continue
            m=re.match(IDENT,t[i+1:]);n=m.group(0).lower();i+=1+len(n)
            arg=None
            if i<len(t) and t[i]=='(':j=scan_close(t,i);arg=t[i+1:j];i=j+1
            if n=='where':continue
            if n in('is','not','has','matches','-webkit-any'):x=spec_list(arg);a+=x[0];b+=x[1];c+=x[2];continue
            if n in('nth-child','nth-last-child') and arg and re.search(r'\sof\s',arg):
                x=spec_list(re.split(r'\sof\s',arg,1)[1]);a+=x[0];b+=x[1]+1;c+=x[2];continue
            if n in LEGACY_PE:c+=1;continue
            b+=1;continue
        if ch=='*':i+=1;continue
        if ch in ' >+~\n\t':i+=1;continue
        m=re.match(IDENT,t[i:])
        if m:c+=1;i+=len(m.group(0));continue
        i+=1
    return (a,b,c)
def key_of(arg):
    _,comp=last_compound(arg.strip());d=0;i=0;cls=None;tag=None
    m=re.match(IDENT,comp)
    if m and comp[:1] not in ':.#[':tag=m.group(0)
    while i<len(comp):
        ch=comp[i]
        if ch in '([':i=scan_close(comp,i)+1;continue
        if ch=='#':m=re.match(IDENT,comp[i+1:]);return '#'+m.group(0)
        if ch=='.' and not cls:m=re.match(IDENT,comp[i+1:]);cls='.'+m.group(0)
        i+=1
    return cls or tag
ZZ=re.compile(r'^(#zz[\w-]*)+$')
def has_key(t):
    """does a compound (outside parens) carry an id/class/attr/tag key"""
    if re.match(IDENT,t) and t[:1] not in ':.#[':return True
    i=0
    while i<len(t):
        ch=t[i]
        if ch=='(':i=scan_close(t,i)+1;continue
        if ch in '.#[':return True
        i+=1
    return False
stats={'rules':0,'split':0,'fallback':0}
def fix_selector(sel):
    pre,comp=last_compound(sel)
    m=re.match(r':(is|where)\(',comp)
    if not m:return [sel]
    kind=m.group(1);j=scan_close(comp,len(m.group(0))-1);L=comp[len(m.group(0)):j];suf=comp[j+1:]
    if has_key(suf):return [sel]
    if kind=='where' and suf.startswith(':is('):return [sel]  # already split
    if ':hover' in L:return [sel]  # touch screens drop whole selectors that mention :hover; splitting would keep parts of them
    args=[x.strip() for x in split_top(L)];real=[x for x in args if not ZZ.match(x)]
    S=spec_list(L) if kind=='is' else (0,0,0)
    # Z never matches but weighs exactly S: type parts as separate ancestor compounds (a compound holds one type), then ids/classes
    Z=' '.join(['zz']*S[2]+(['#zz'*S[0]+'.zz'*S[1]] if S[0] or S[1] else [])) if kind=='is' else ''
    keyed={};fb=False
    for a in real:
        k=key_of(a)
        if not k:fb=True;continue
        keyed.setdefault(k,[]).append(a)
    if not keyed:return [sel]
    out=[]
    for k,As in keyed.items():
        inner=', '.join(As)+(', '+Z if Z and spec_list(', '.join(As))!=S else '')
        out.append(f"{pre}:where({k}):{kind}({inner}){suf}")
    if fb:
        rest=[a for a in real if not key_of(a)];inner=', '.join(rest)+(', '+Z if Z and spec_list(', '.join(rest))!=S else '')
        out.append(f"{pre}:{kind}({inner}){suf}");stats['fallback']+=1
    stats['split']+=1;return out
def fix_prelude(p):
    lead=p[:len(p)-len(p.lstrip())];body=p.strip()
    sels=split_top(body);new=[]
    for s in sels:new+=fix_selector(s.strip())
    r=',\n'.join(new) if len(new)>len(sels) else ', '.join(x.strip() for x in sels) if False else body
    if len(new)!=len(sels) or any(a.strip()!=b for a,b in zip(sels,new)):r=', '.join(new)
    return lead+r
def walk(css):
    out=[];i=0;n=len(css);stack=[]  # stack of 'group'|'kf'|'decl'
    buf_start=0
    while i<n:
        c=css[i]
        if css.startswith('/*',i):j=css.index('*/',i)+2;i=j;continue
        if c in '"\'':
            q=c;i+=1
            while css[i]!=q:i+=2 if css[i]=='\\' else 1
            i+=1;continue
        if c=='{':
            # prelude is from last boundary to here
            pre=css[buf_start:i]
            ctx=stack[-1] if stack else 'group'
            if ctx=='decl':raise ValueError('nested block in declarations at '+str(i))
            # separate leading comments from prelude
            m=re.match(r'((?:\s|/\*.*?\*/)*)(.*)$',pre,re.S);lc,pr=m.group(1),m.group(2)
            if pr.lstrip().startswith('@'):
                kw=pr.strip().split()[0].lower();stack.append('kf' if 'keyframes' in kw else 'group');out.append(css[len(''.join(out)) if False else 0:0])
                out.append(pre+'{')
            else:
                if ctx=='kf':out.append(pre+'{')
                else:stats['rules']+=1;out.append(lc+fix_prelude(pr)+'{')
                stack.append('decl')
            i+=1;buf_start=i;continue
        if c=='}':
            ctx=stack.pop() if stack else None
            out.append(css[buf_start:i+1]);i+=1;buf_start=i;continue
        if c==';' and stack and stack[-1]=='decl':i+=1;continue
        if c==';' and (not stack or stack[-1]=='group'):
            out.append(css[buf_start:i+1]);i+=1;buf_start=i;continue
        i+=1
    out.append(css[buf_start:]);return ''.join(out)
if __name__=='__main__':
    s=open(sys.argv[1]).read();m=re.search(r'(<style[^>]*>)(.*?)(</style>)',s,re.S)
    new=walk(m.group(2));s2=s[:m.start(2)]+new+s[m.end(2):]
    open(sys.argv[2],'w').write(s2);print(stats,len(m.group(2)),'->',len(new))
