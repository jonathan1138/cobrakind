"""Run before every update (2 seconds): python3 tools/check/guard.py
- every script in index.html parses
- no CSS rule has a broad target after :has(), like `X:has(Y) > *` or `X:has(Y) > :not(.z)`: with one of those the browser re-styles the
  whole page on every small change (this made one change on the games page cost 107 ms instead of 5). Put a class in the markup instead
- tools/theme/standard.css has been applied"""
import re,subprocess,sys
s=open('index.html').read();F=[]
open('/tmp/guard.js','w').write('\n;\n'.join(re.findall(r'<script>(.*?)</script>',s,re.S)))
r=subprocess.run(['node','--check','/tmp/guard.js'],capture_output=True,text=True)
if r.returncode:F.append('script does not parse: '+r.stderr[:300])
css=re.sub(r'/\*[\s\S]*?\*/','',s[s.index('<style>')+7:s.index('</style>',s.index('<style>'))])
def tail(sel):
    """the last simple selector, and whether a :has() stands before it"""
    d=0;cut=0
    for i,c in enumerate(sel):
        if c in'([':d+=1
        elif c in')]':d-=1
        elif d==0 and c in' >+~':cut=i+1
    return sel[cut:],':has(' in sel[:cut]
def split(x):
    d=0;o=['']
    for c in x:
        if c=='(':d+=1
        elif c==')':d-=1
        if c==','and d==0:o.append('')
        else:o[-1]+=c
    return o
for m in re.finditer(r'([^{}]+)\{[^{}]*\}',css):
    if ':has(' not in m[1]:continue
    for sel in split(m[1]):
        t,h=tail(sel.strip())
        if h and not re.match(r'[a-zA-Z.#\[]',t) and not re.match(r'(:(is|where)\()*:(is|where)\([.#a-z]',t):F.append('broad target after :has(): '+re.sub('(#zz)+','Z',sel.strip())[:160])
src=open('tools/theme/standard.css').read()
sys.path.insert(0,'tools/perf')
from cssbucket import walk
if walk(re.sub(r'\bZ(\d+)\b',lambda m:'#zz'*int(m[1]),src)) not in s:F.append('standard.css is not applied: python3 tools/theme/apply_standard.py')
print('\n'.join(F) or 'guard: all good');sys.exit(bool(F))
