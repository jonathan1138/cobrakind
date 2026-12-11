# CSS housekeeping for Cobra Kind's single <style> block.
# Parses the CSS into a tree that keeps original text, then applies safe passes:
#   dead     - selectors needing a class or id that appears nowhere outside the CSS
#   dupes    - earlier copies of an identical rule (same context, selector and body)
#   over     - declarations always overridden by a later rule with the identical selector in the same context
#   empty    - rules left with no declarations
# Usage: python3 csstool.py index.html [--write] [--passes dead,dupes,over]
import re,sys,json,collections

def skip_ws(t,i):
    while i<len(t) and t[i].isspace():i+=1
    return i

def scan_to(t,i,stops):
    """index of the first char in stops at nesting depth 0, skipping strings, comments and (...)"""
    depth=0;n=len(t)
    while i<n:
        c=t[i]
        if c in '"\'':
            q=c;i+=1
            while i<n and t[i]!=q:
                if t[i]=='\\':i+=1
                i+=1
        elif t.startswith('/*',i):
            j=t.find('*/',i+2);i=(j+2 if j>=0 else n);continue
        elif c=='(' or c=='[':depth+=1
        elif c==')' or c==']':depth-=1
        elif depth==0 and c in stops:return i
        i+=1
    return n

def match_brace(t,i):
    """t[i]=='{' -> index of matching '}'"""
    depth=0;n=len(t)
    while i<n:
        c=t[i]
        if c in '"\'':
            q=c;i+=1
            while i<n and t[i]!=q:
                if t[i]=='\\':i+=1
                i+=1
        elif t.startswith('/*',i):
            j=t.find('*/',i+2);i=(j+2 if j>=0 else n);continue
        elif c=='{':depth+=1
        elif c=='}':
            depth-=1
            if depth==0:return i
        i+=1
    raise ValueError('unbalanced at %d'%i)

NEST=('@media','@supports','@container','@layer','@document')

def parse(t,a,b,ctx,out):
    i=a
    while True:
        i=skip_ws(t,i)
        if i>=b:return
        if t.startswith('/*',i):
            j=t.find('*/',i+2)+2;out.append({'k':'c','a':i,'b':j,'ctx':ctx});i=j;continue
        if t[i]=='@':
            j=scan_to(t,i,'{;')
            if j>=b or t[j]==';':
                out.append({'k':'at1','a':i,'b':min(j+1,b),'ctx':ctx});i=j+1;continue
            k=match_brace(t,j);head=re.sub(r'\s+',' ',t[i:j].strip())
            if head.split(' ')[0].split('(')[0] in NEST:
                node={'k':'grp','a':i,'b':k+1,'head':head,'ctx':ctx,'kids':[]};out.append(node)
                parse(t,j+1,k,ctx+(head,),node['kids'])
            else:out.append({'k':'opaque','a':i,'b':k+1,'ctx':ctx,'head':head})
            i=k+1;continue
        if t[i]=='}':i+=1;continue
        j=scan_to(t,i,'{}')
        if j>=b or t[j]=='}':i=j+1;continue
        k=match_brace(t,j)
        out.append({'k':'r','a':i,'b':k+1,'sel':t[i:j],'ba':j+1,'bb':k,'ctx':ctx})
        i=k+1

def walk(nodes):
    for n in nodes:
        yield n
        if n['k']=='grp':yield from walk(n['kids'])

def split_top(s,sep):
    parts=[];d=0;cur=[];q=None;i=0
    while i<len(s):
        c=s[i]
        if q:
            cur.append(c)
            if c=='\\' and i+1<len(s):cur.append(s[i+1]);i+=1
            elif c==q:q=None
        elif c in '"\'':q=c;cur.append(c)
        elif c in '([':d+=1;cur.append(c)
        elif c in ')]':d-=1;cur.append(c)
        elif c==sep and d==0:parts.append(''.join(cur));cur=[]
        else:cur.append(c)
        i+=1
    parts.append(''.join(cur));return parts

def decls(body):
    out=[]
    for p in split_top(body,';'):
        if not p.strip():continue
        if ':' not in p:out.append((None,p,False));continue
        k,v=p.split(':',1);imp=bool(re.search(r'!\s*important\s*$',v.strip()))
        out.append((k.strip().lower(),p,imp))
    return out

def depth0(sel):
    """the selector with everything inside (...) and [...] blanked out"""
    o=[];d=0
    for c in sel:
        if c in '([':d+=1;o.append(' ');continue
        if c in ')]':d-=1;o.append(' ');continue
        o.append(c if d==0 else ' ')
    return ''.join(o)

def main():
    path=sys.argv[1];write='--write' in sys.argv
    passes=sys.argv[sys.argv.index('--passes')+1].split(',') if '--passes' in sys.argv else ['dead','isargs','dupes','over','empty']
    s=open(path).read()
    m=re.search(r'<style[^>]*>(.*?)</style>',s,re.S);A,B=m.start(1),m.end(1);css=s[A:B]
    other=s[:A]+s[B:]
    tree=[];parse(css,0,len(css),(),tree)
    rules=[n for n in walk(tree) if n['k']=='r']
    stats=collections.Counter()
    # ---------- dead selectors ----------
    words=set(re.findall(r'[A-Za-z_][\w-]*',other))
    # prefixes that are glued to a value at runtime: 'mp-'+t , `ph-${x}` , "agh-"+c
    dyn=set(m.group(1) for m in re.finditer(r'([A-Za-z_][\w-]*)(?:[\'"`]\s*\+|\$\{)',other))
    def alive(tok):
        if tok.startswith(('zz','leaflet-')):return True   # specificity hacks; classes the map library adds
        if tok in words:return True
        for p in dyn:
            if p.endswith('-') and tok.startswith(p):return True
            if re.fullmatch(re.escape(p)+r'(\d+|[-_].*)',tok):return True
        return False
    newsel={}
    if 'dead' in passes:
        for r in rules:
            parts=split_top(r['sel'],',');keep=[]
            for p in parts:
                d0=depth0(p)
                toks=re.findall(r'[.#]([A-Za-z_][\w-]*)',d0)
                if all(alive(t) for t in toks):keep.append(p)
                else:stats['dead selector parts']+=1
            if len(keep)!=len(parts):
                if keep:
                    sel=','.join(keep)
                    # keep the original leading whitespace / trailing spacing tidy
                    newsel[id(r)]=sel.strip()
                else:r['drop']=1;stats['dead rules']+=1
    # ---------- dead alternatives inside :is( ) / :where( ) ----------
    def prune_is(sel):
        out=[];i=0;changed=False
        while i<len(sel):
            m=re.compile(r':(is|where)\(').match(sel,i)
            if m:
                j=m.end();d=1;k=j
                while k<len(sel) and d:
                    if sel[k]=='(':d+=1
                    elif sel[k]==')':d-=1
                    k+=1
                inner=sel[j:k-1];inner2,ch=prune_is(inner);args=split_top(inner2,',')
                keep=[a for a in args if 'zz' in a or all(alive(t) for t in re.findall(r'[.#]([A-Za-z_][\w-]*)',depth0(a)))]
                if len(keep)!=len(args) or ch:changed=True;stats['dead :is() entries']+=len(args)-len(keep)
                if not keep or all('zz' in a for a in keep):return None,True
                out.append(sel[i:j]+','.join(keep)+')');i=k;continue
            out.append(sel[i]);i+=1
        return ''.join(out),changed
    if 'isargs' in passes:
        for r in rules:
            if r.get('drop'):continue
            cur=newsel.get(id(r),r['sel']);parts=split_top(cur,',');keep=[];ch=False
            for p in parts:
                q,c=prune_is(p)
                if q is None:ch=True;stats['dead selector parts']+=1;continue
                keep.append(q);ch=ch or c
            if ch:
                if keep:newsel[id(r)]=','.join(keep).strip()
                else:r['drop']=1;stats['dead rules']+=1
    # ---------- body edits ----------
    body={id(r):decls(css[r['ba']:r['bb']]) for r in rules}
    norm=lambda x:re.sub(r'\s+',' ',x.strip())
    if 'dupes' in passes:
        seen={}
        for r in reversed(rules):
            if r.get('drop'):continue
            key=(r['ctx'],norm(newsel.get(id(r),r['sel'])),norm(css[r['ba']:r['bb']]))
            if key in seen:r['drop']=1;stats['duplicate rules']+=1
            else:seen[key]=1
    FALLBACK=re.compile(r'dvh|svh|lvh|color-mix|\bcq[whib]|oklch|oklab|\blab\(|\blch\(|round\(|:has|anchor|@container|text-wrap|light-dark',re.I)
    if 'over' in passes:
        later={}   # (ctx, selector) -> {prop: important?} declared by a later rule
        for r in reversed(rules):
            if r.get('drop'):continue
            key=(r['ctx'],norm(newsel.get(id(r),r['sel'])))
            L=later.setdefault(key,{});D=body[id(r)];keep=[]
            for (p,txt,imp) in D:
                if p and p in L and (L[p] or not imp):stats['overridden declarations']+=1;continue
                keep.append((p,txt,imp))
            for (p,txt,imp) in D:
                if p:
                    v=txt.split(':',1)[1]
                    if FALLBACK.search(v):continue   # a later value a browser might reject must not erase its fallback
                    L[p]=L.get(p,False) or imp
            body[id(r)]=keep
    if 'empty' in passes:
        for r in rules:
            if not r.get('drop') and not [d for d in body[id(r)] if d[0] or d[1].strip()]:r['drop']=1;stats['empty rules']+=1
    # ---------- comments whose rules are all gone ----------
    def prune(nodes):
        i=0
        while i<len(nodes):
            n=nodes[i]
            if n['k']=='grp':
                prune(n['kids'])
                if n['kids'] and all(k.get('drop') or k['k']=='c' for k in n['kids']) and any(k['k']=='r' for k in walk(n['kids'])):
                    n['drop']=1;stats['empty @media blocks']+=1
            if n['k']=='c':
                j=i+1;grp=[]
                while j<len(nodes) and nodes[j]['k']!='c':grp.append(nodes[j]);j+=1
                if grp and all(g.get('drop') for g in grp):n['drop']=1;stats['orphaned comments']+=1
            i+=1
    prune(tree)
    # ---------- rebuild ----------
    def emit(nodes,a,b):
        out=[];pos=a
        for n in nodes:
            out.append(css[pos:n['a']]) if not n.get('drop') else out.append(re.sub(r'[ \t]+$','',css[pos:n['a']]))
            if n.get('drop'):
                pos=n['b']
                # swallow the newline after a dropped node
                if pos<b and css[pos]=='\n':pos+=1
                continue
            if n['k']=='grp':
                j=css.index('{',n['a'])
                out.append(css[n['a']:j+1]);out.append(emit(n['kids'],j+1,n['b']-1));out.append('}')
            elif n['k']=='r':
                sel=newsel.get(id(n),css[n['a']:n['ba']-1]);D=body[id(n)]
                orig=css[n['ba']:n['bb']]
                if [d[1] for d in D]==[d[1] for d in decls(orig)]:bd=orig
                else:bd=';'.join(d[1] for d in D)
                out.append(sel+'{'+bd+'}')
            else:out.append(css[n['a']:n['b']])
            pos=n['b']
        out.append(css[pos:b]);return ''.join(out)
    new=emit(tree,0,len(css))
    new=re.sub(r'\n{3,}','\n\n',new)
    print(json.dumps(stats),'css',len(css),'->',len(new),'(-%d)'%(len(css)-len(new)))
    if write:open(path,'w').write(s[:A]+new+s[B:])
main()
