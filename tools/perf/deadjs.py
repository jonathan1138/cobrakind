# Dec 17: remove top-level/local declarations whose name is never used anywhere (index.html + tests). Repeats until stable.
import re,sys,glob,subprocess
P='/home/claude/cobrakind/index.html'
def scan_end(t,i,mode):
    """mode 'fn': i at '{' of body, return index after matching '}'. mode 'expr': return (index, ch) of first depth-0 ',' ';' or newline"""
    d=0;st=[];j=i;prev=''
    while j<len(t):
        c=t[j]
        if c in '"\'':
            q=c;j+=1
            while t[j]!=q:j+=2 if t[j]=='\\' else 1
            j+=1;prev=q;continue
        if c=='`':
            j+=1;dd=0
            while True:
                ch=t[j]
                if ch=='\\':j+=2;continue
                if ch=='`':j+=1;break
                if t.startswith('${',j):
                    k=scan_tpl(t,j+2);j=k;continue
                j+=1
            prev='`';continue
        if t.startswith('//',j) and prev not in ')]}\w':j=t.index('\n',j);continue
        if t.startswith('/*',j):j=t.index('*/',j)+2;continue
        if c=='/' and (prev in '(,=:[!&|?{};+-*%<>~^' or prev==''):
            # regex literal
            j+=1;cls=False
            while True:
                ch=t[j]
                if ch=='\\':j+=2;continue
                if ch=='[':cls=True
                elif ch==']':cls=False
                elif ch=='/' and not cls:break
                j+=1
            j+=1
            while j<len(t) and t[j].isalpha():j+=1
            prev='x';continue
        if c in '([{':d+=1
        elif c in ')]}':
            d-=1
            if mode=='fn' and d==0:return j+1
            if d<0:return (j,c)
        elif mode=='expr' and d==0 and c in ',;\n':return (j,c)
        if not c.isspace():prev=c
        j+=1
    raise ValueError('eof')
def scan_tpl(t,j):
    """j just after '${'; return index after matching '}'"""
    d=1
    while True:
        c=t[j]
        if c in '"\'':
            q=c;j+=1
            while t[j]!=q:j+=2 if t[j]=='\\' else 1
            j+=1;continue
        if c=='`':
            j+=1
            while True:
                ch=t[j]
                if ch=='\\':j+=2;continue
                if ch=='`':j+=1;break
                if t.startswith('${',j):j=scan_tpl(t,j+2);continue
                j+=1
            continue
        if c=='{':d+=1
        elif c=='}':
            d-=1
            if d==0:return j+1
        j+=1
def names(js,s,tests):
    N=set(re.findall(r'(?:^|[\s;{}])function\s+([A-Za-z_$][\w$]*)\s*\(',js))|set(re.findall(r'(?:^|[\s;{}(])(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=',js))
    def uses(n):
        c=0
        for m in re.finditer(r'(?<![\w$])'+re.escape(n)+r'(?![\w$])',s):
            k=m.start()
            if k>0 and s[k-1]=='.' and not s[max(0,k-3):k]=='...':continue  # obj.name is a property, ...name is a use
            c+=1
        return c
    return [n for n in sorted(N) if len(n)>=3 and uses(n)<=1 and n not in tests]
def remove(s,n):
    m=re.search(r'(?<![\w$])function\s+'+re.escape(n)+r'\s*\(',s)
    if m:
        b=s.index('{',s.index(')',m.end()-1)) if False else None
        # find body start: skip params
        k=m.end()-1;dd=0
        while True:
            if s[k]=='(':dd+=1
            elif s[k]==')':
                dd-=1
                if dd==0:break
            k+=1
        b=s.index('{',k);e=scan_end(s,b,'fn')
        st=m.start()
        a0=s.rfind('async',0,st)
        if a0>=0 and s[a0:st].strip()=='async':st=a0
        if s[e:e+1]==';':e+=1
        return s[:st]+s[e:],s[st:e]
    m=re.search(r'(?<![\w$])(const|let|var)\s+'+re.escape(n)+r'\s*=',s)
    if not m:return s,None
    e,c=scan_end(s,m.end(),'expr')
    if c==',':return s[:m.start(0)+len(m.group(1))+1]+s[e+1:].lstrip(' '),s[m.start():e+1]
    if c==';':return s[:m.start()]+s[e+1:],s[m.start():e+1]
    return s[:m.start()]+s[e:],s[m.start():e]
s=open(P).read();tests=''.join(open(f).read() for f in glob.glob('/home/claude/cobrakind/tools/check/**/*.py',recursive=True))
tot=0
for rnd in range(6):
    js=max(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S),key=len);D=names(js,s,tests)
    if not D:break
    for n in D:
        s2,cut=remove(s,n)
        if cut is None:print('skip',n);continue
        open('/tmp/big.js','w').write(max(re.findall(r'<script[^>]*>(.*?)</script>',s2,re.S),key=len))
        if subprocess.run(['node','--check','/tmp/big.js'],capture_output=True).returncode:print('SYNTAX after',n,repr(cut[:120]),'...',repr(cut[-80:]));continue
        s=s2;tot+=len(cut);print(rnd,n,len(cut),repr(cut[:70]),'…',repr(cut[-40:]))
open(P,'w').write(s);print('removed chars',tot)
