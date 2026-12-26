# Dec 17: drop selectors that need a class or id (outside any :not()) that the page and script never produce.
# A selector list keeps its live members; a rule with no live selector goes. Usage: deadcss.py [--apply]
import re,sys
sys.path.insert(0,'/home/claude/cobrakind/tools/perf')
from cssbucket import split_top,scan_close,IDENT
P='/home/claude/cobrakind/index.html';s=open(P).read()
m=re.search(r'(<style[^>]*>)(.*?)(</style>)',s,re.S);css=m.group(2);rest=s[:m.start(2)]+s[m.end(2):]
SAFE={'zz'}
def produced(tok):
    if tok.startswith('zz'):return True
    if re.search(r'(?<![\w-])'+re.escape(tok)+r'(?![\w-])',rest):return True
    # built from parts: a prefix like 'mk-' or 'lt' right before ${ or '+ in the script
    md=re.match(r'^(.*?)(\d+)$',tok)
    if md and md.group(1) and re.search(re.escape(md.group(1))+r"(\$\{|'\+|\"\+|`\+)",rest):return True
    for k in range(2,len(tok)):
        p=tok[:k]
        if re.search(re.escape(p)+r"(\$\{|'\+|\"\+|`\+)",rest):return True
    return False
cache={}
def live(tok):
    if tok not in cache:cache[tok]=produced(tok)
    return cache[tok]
def needs(sel):
    """class/id tokens it needs: its own, and one from a :has()/:is()/:where() when every choice there is dead"""
    out=[];i=0
    while i<len(sel):
        c=sel[i]
        if c in '([':
            j=scan_close(sel,i);k=re.search(r':(has|is|where)$',sel[:i])
            if k:
                alt=[needs(x) for x in split_top(sel[i+1:j])]
                if all(any(not live(t) for t in L) for L in alt):out.append(next(t for t in alt[0] if not live(t)))
            i=j+1;continue
        if c in '"\'':
            q=c;i+=1
            while sel[i]!=q:i+=1
            i+=1;continue
        if c in '.#' :
            mm=re.match(IDENT,sel[i+1:])
            if mm:out.append(mm.group(0));i+=1+len(mm.group(0));continue
        i+=1
    return out
dead_sel=0;dead_rules=0;out=[];i=0;n=len(css);buf=0;stack=[];removed=[]
while i<n:
    c=css[i]
    if css.startswith('/*',i):i=css.index('*/',i)+2;continue
    if c in '"\'':
        q=c;i+=1
        while css[i]!=q:i+=2 if css[i]=='\\' else 1
        i+=1;continue
    if c=='{':
        pre=css[buf:i];mm=re.match(r'((?:\s|/\*.*?\*/)*)(.*)$',pre,re.S);lc,pr=mm.group(1),mm.group(2)
        ctx=stack[-1] if stack else 'group'
        if pr.lstrip().startswith('@'):stack.append('kf' if 'keyframes' in pr else 'group');out.append(pre+'{');i+=1;buf=i;continue
        if ctx=='kf':stack.append('decl');out.append(pre+'{');i+=1;buf=i;continue
        sels=[x.strip() for x in split_top(pr)];keep=[x for x in sels if all(live(t) for t in needs(x))]
        dead_sel+=len(sels)-len(keep)
        if not keep:
            j=css.index('}',i);dead_rules+=1;removed.append(pr.strip()[:140]);out.append(lc);i=j+1;buf=i;continue
        out.append(lc+(pr if len(keep)==len(sels) else ', '.join(keep))+'{');stack.append('decl');i+=1;buf=i;continue
    if c=='}':
        if stack:stack.pop()
        out.append(css[buf:i+1]);i+=1;buf=i;continue
    i+=1
out.append(css[buf:]);new=''.join(out)
print('dead selectors',dead_sel,'dead rules',dead_rules,len(css),'->',len(new))
print(sorted(t for t,v in cache.items() if not v)[:400])
if '--apply' in sys.argv:open(P,'w').write(s[:m.start(2)]+new+s[m.end(2):]);print('applied')
