"""Drop declarations that a later rule with the very same selector (normalized) always overrides: same property (or a later
shorthand that resets it), equal-or-stronger importance, and the later rule applies wherever the earlier one does (its @media/
@supports context is a prefix of the earlier one's). Rules left empty are removed. --apply writes index.html."""
import re,sys,collections
sys.path.insert(0,'tools/theme');import csstree as T
s,a,b=T.load();css=s[a:b];tree=T.parse(css)
SH={'background':re.compile(r'^background(-|$)'),'border':re.compile(r'^border(-(top|right|bottom|left))?(-(width|style|color))?$'),
 'margin':re.compile(r'^margin(-|$)'),'padding':re.compile(r'^padding(-|$)'),'inset':re.compile(r'^(inset|top|right|bottom|left)$'),
 'overflow':re.compile(r'^overflow(-x|-y)?$'),'gap':re.compile(r'^(gap|row-gap|column-gap)$'),'flex':re.compile(r'^flex(-grow|-shrink|-basis)?$'),
 'outline':re.compile(r'^outline(-|$)'),'transition':re.compile(r'^transition(-|$)'),'animation':re.compile(r'^animation(-|$)'),
 'font':re.compile(r'^font(-|$)|^line-height$'),'border-radius':re.compile(r'^border-(top|bottom)-(left|right)-radius$|^border-radius$'),
 'grid-template':re.compile(r'^grid-template(-|$)'),'place-items':re.compile(r'^(align|justify)-items$'),'mask':re.compile(r'^mask(-|$)'),
 '-webkit-mask':re.compile(r'^-webkit-mask(-|$)')}
def norm(sel):return re.sub(r'\s+',' ',re.sub(r'\s*([>+~,])\s*',r'\1',sel.strip()))
def parse_decl(d):
    k=d.find(':')
    if k<0 or not d[:k].strip():return None
    p=d[:k].strip().lower();v=d[k+1:]
    imp=bool(re.search(r'!\s*important\s*$',v))
    return p,imp
rules=list(T.walk(tree))
# map selector -> list of (index, rule, ctx)
by=collections.defaultdict(list)
for i,(r,ctx) in enumerate(rules):by[norm(r['sel'])].append((i,r,ctx))
removed=0;emptied=0
for sel,lst in by.items():
    if len(lst)<2:continue
    # later -> set of (prop, imp, ctx)
    for j,(i,r,ctx) in enumerate(lst):
        later=lst[j+1:]
        if not later:continue
        decls=T.split_decls(r['body']);keep=[];changed=False
        for d in decls:
            pd=parse_decl(d)
            if not pd:keep.append(d);continue
            p,imp=pd;dead=False
            for (_,r2,ctx2) in later:
                if ctx2!=ctx[:len(ctx2)]:continue
                for d2 in T.split_decls(r2['body']):
                    q=parse_decl(d2)
                    if not q:continue
                    p2,imp2=q
                    if imp and not imp2:continue
                    if p2==p or (p2 in SH and SH[p2].match(p) and not p.startswith('--')):dead=True;break
                if dead:break
            if dead:removed+=1;changed=True
            else:keep.append(d)
        if changed:
            body=';'.join(keep)
            r['body']=body
            if not body.strip(' ;\n'):r['_dead']=True;emptied+=1
def prune(nodes):
    out=[]
    for x in nodes:
        if x['t']=='rule' and x.get('_dead'):continue
        if x['t']=='at':
            x['kids']=prune(x['kids'])
            if not any(k['t']!='raw' or k['txt'].strip() for k in x['kids']):continue
        out.append(x)
    return out
tree=prune(tree);nc=T.ser(tree)
print('decls removed',removed,'rules emptied',emptied,'css',len(css),'->',len(nc))
if '--apply' in sys.argv:open('index.html','w').write(s[:a]+nc+s[b:])
