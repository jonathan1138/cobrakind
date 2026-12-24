"""Tiny CSS tree for the one big <style> in index.html: parse -> list of nodes, serialize back byte-for-byte when unchanged.
Node: {'t':'rule','sel':str,'body':str} | {'t':'at','pre':str,'kids':[...]} (block at-rules: @media/@supports/@container/@layer)
      | {'t':'raw','txt':str} (comments, @keyframes/@font-face/@property blocks and statements kept as text)."""
import re
def _skip(s,i):
    n=len(s)
    while i<n:
        if s.startswith('/*',i):
            j=s.find('*/',i+2);i=n if j<0 else j+2
        elif s[i] in'"\'':
            q=s[i];i+=1
            while i<n and s[i]!=q:i+=2 if s[i]=='\\' else 1
            i+=1
        else:return i
    return i
def _block_end(s,i):
    """s[i]=='{' -> index of matching '}'"""
    d=0;n=len(s)
    while i<n:
        if s.startswith('/*',i):
            j=s.find('*/',i+2);i=n if j<0 else j+2;continue
        c=s[i]
        if c in'"\'':
            q=c;i+=1
            while i<n and s[i]!=q:i+=2 if s[i]=='\\' else 1
        elif c=='{':d+=1
        elif c=='}':
            d-=1
            if d==0:return i
        i+=1
    return n-1
NEST=re.compile(r'@(media|supports|container|layer|document|scope)\b',re.I)
def parse(s):
    out=[];i=0;n=len(s)
    while i<n:
        m=re.match(r'\s+',s[i:]) 
        if m:out.append({'t':'raw','txt':m.group(0)});i+=len(m.group(0));continue
        if s.startswith('/*',i):
            j=s.find('*/',i+2);j=n if j<0 else j+2;out.append({'t':'raw','txt':s[i:j]});i=j;continue
        # find next { or ; at top level
        j=i;q=None
        while j<n:
            if s.startswith('/*',j):
                e=s.find('*/',j+2);j=n if e<0 else e+2;continue
            c=s[j]
            if c in'"\'':
                q=c;j+=1
                while j<n and s[j]!=q:j+=2 if s[j]=='\\' else 1
            elif c in'{;}':break
            j+=1
        if j>=n:out.append({'t':'raw','txt':s[i:]});break
        if s[j]==';' or s[j]=='}':out.append({'t':'raw','txt':s[i:j+1]});i=j+1;continue
        pre=s[i:j];e=_block_end(s,j)
        if pre.lstrip().startswith('@'):
            if NEST.match(pre.lstrip()):out.append({'t':'at','pre':pre,'kids':parse(s[j+1:e])})
            else:out.append({'t':'raw','txt':s[i:e+1]})
        else:out.append({'t':'rule','sel':pre,'body':s[j+1:e]})
        i=e+1
    return out
def ser(nodes):
    o=[]
    for x in nodes:
        if x['t']=='raw':o.append(x['txt'])
        elif x['t']=='rule':o.append(x['sel']+'{'+x['body']+'}')
        else:o.append(x['pre']+'{'+ser(x['kids'])+'}')
    return ''.join(o)
def walk(nodes,ctx=()):
    for x in nodes:
        if x['t']=='rule':yield x,ctx
        elif x['t']=='at':yield from walk(x['kids'],ctx+(x['pre'].strip(),))
def split_sel(sel):
    """top-level comma split"""
    out=[];d=0;st=0;q=None
    for k,c in enumerate(sel):
        if q:
            if c==q:q=None
        elif c in'"\'':q=c
        elif c in'([':d+=1
        elif c in')]':d-=1
        elif c==',' and d==0:out.append(sel[st:k]);st=k+1
    out.append(sel[st:]);return out
def split_decls(body):
    out=[];d=0;st=0;q=None
    for k,c in enumerate(body):
        if q:
            if c==q:q=None
        elif c in'"\'':q=c
        elif c=='(':d+=1
        elif c==')':d-=1
        elif c==';' and d==0:out.append(body[st:k]);st=k+1
    out.append(body[st:]);return out
def load(path='index.html'):
    s=open(path).read();a=s.index('<style>')+7;b=s.index('</style>',a);return s,a,b
