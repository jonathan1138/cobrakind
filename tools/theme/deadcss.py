"""Find (and with --apply remove) CSS selectors that can never match: they need a class or id that appears nowhere in the
page's markup/scripts or data/art. Tokens inside (...) (:not, :is, :where, :has) are ignored, so this errs on keeping."""
import re,sys,glob,collections
sys.path.insert(0,'tools/theme');import csstree as T
s,a,b=T.load();css=s[a:b]
corpus=s[:a]+s[b:]
for f in glob.glob('data/art/*.json')+['data/markets.json']:corpus+=open(f).read()
tree=T.parse(css)
def strip_paren(x):
    o=[];d=0
    for c in x:
        if c=='(':d+=1
        elif c==')':d-=1
        elif d==0:o.append(c)
    return ''.join(o)
def strip_attr(x):return re.sub(r'\[[^\]]*\]','',x)
cache={}
def alive_tok(t):
    if t in cache:return cache[t]
    ok=t in corpus or t.startswith('leaflet')
    if not ok:
        # dynamic names: stem + number or stem- + suffix built in code
        m=re.match(r'^(.*?[a-zA-Z])(\d+)$',t)
        if m and len(m.group(1))>=1 and re.search(re.escape(m.group(1))+r"(\$\{|'\s*\+|\"\s*\+|`)",corpus):ok=True
        k=t.rfind('-')
        while not ok and k>0:
            stem=t[:k+1]
            if re.search(re.escape(stem)+r"(\$\{|'\s*\+|\"\s*\+)",corpus):ok=True
            k=t.rfind('-',0,k)
    cache[t]=ok;return ok
def dead_sel(sel):
    x=strip_attr(strip_paren(sel))
    toks=re.findall(r'[.#]([a-zA-Z_][\w-]*)',x)
    bad=[t for t in toks if not alive_tok(t)]
    return bad
stats=collections.Counter();rm_rules=0;rm_sels=0;saved=0
def proc(nodes):
    global rm_rules,rm_sels,saved
    out=[]
    for x in nodes:
        if x['t']=='at':
            x['kids']=proc(x['kids'])
            if not any(k['t']!='raw' or k['txt'].strip() for k in x['kids']):saved+=len(x['pre'])+2;continue
            out.append(x);continue
        if x['t']!='rule':out.append(x);continue
        sels=T.split_sel(x['sel']);keep=[]
        for sl in sels:
            bad=dead_sel(sl)
            if bad:
                rm_sels+=1
                for t in bad:stats[t]+=1
            else:keep.append(sl)
        if not keep:rm_rules+=1;saved+=len(x['sel'])+len(x['body'])+2;continue
        if len(keep)<len(sels):
            saved+=len(x['sel'])-len(','.join(keep));x['sel']=','.join(keep)
        out.append(x)
    return out
new=proc(tree)
print('rules removed',rm_rules,'selectors removed',rm_sels,'bytes saved',saved)
print(stats.most_common(400))
if '--apply' in sys.argv:
    nc=T.ser(new);open('index.html','w').write(s[:a]+nc+s[b:]);print('css',len(css),'->',len(nc))
