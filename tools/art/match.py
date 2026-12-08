import json,re,os,difflib,unicodedata,subprocess
from collections import defaultdict
P=json.load(open('retro_platforms.json'))
def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\(.*?\)|\[.*?\]','',s);s=s.replace('&',' and ')
    s=re.sub(r"[’'`]",'',s);s=re.sub(r'[^a-z0-9]+',' ',s).strip()
    s=re.sub(r'^the |, the$| the$','',s).strip()
    return s
BAD=re.compile(r'\((?:Beta|Proto|Demo|Sample|Hack|Pirate|Aftermarket|Unl|Kiosk|Program|Promo|Alt)[^)]*\)',re.I)
REG=['USA','World','USA, Europe','Europe','Japan, USA','Japan']
def rscore(n,rel):
    want=[r['r'] for r in rel] if rel else []
    s=0
    for i,r in enumerate(want):
        if f'({r})' in n or f'({r},' in n or f', {r})' in n:s=max(s,100-i)
    for i,r in enumerate(REG):
        if r in n:s=max(s,50-i)
    if BAD.search(n):s-=200
    if re.search(r'\(Rev ',n):s-=1
    return s
out={};stats={}
for key,repo,cnt in P:
    games=json.load(open(f'/home/claude/cobrakind/data/p/{key}.json'))['games']
    files={}
    if repo and os.path.exists(f'lists/{repo}.txt'):
        for ln in open(f'lists/{repo}.txt',encoding='utf-8',errors='replace'):
            meta,path=ln.rstrip('\n').split('\t',1)
            if path.endswith('.png'):files[path.split('/',1)[1][:-4]]=meta.split()[0]
    by=defaultdict(list)
    for n in files:by[norm(n)].append(n)
    keys=list(by)
    st={'exact':0,'title':0,'fuzzy':0,'none':0}
    for g in games:
        pick=None;how='none'
        img=g.get('img')
        def safe(n):
            for ch in '&*/:`<>?\\|"':n=n.replace(ch,'_')
            return n
        if img and safe(img) in files:pick,how=safe(img),'exact'
        else:
            k=norm(g['t'])
            cands=by.get(k)
            if cands:how='title'
            else:
                m=difflib.get_close_matches(k,keys,n=1,cutoff=.9) if k else []
                if m:cands=by[m[0]];how='fuzzy'
            if cands:pick=max(cands,key=lambda n:rscore(n,g.get('rel')))
            else:how='none'
        st[how]+=1
        out[g['i']]={'k':key,'repo':repo,'f':pick,'m':how}
    stats[key]=st
json.dump(out,open('match.json','w'))
tot=defaultdict(int)
for s in stats.values():
    for a,b in s.items():tot[a]+=b
print(dict(tot),sum(tot.values()))
for k,s in sorted(stats.items(),key=lambda x:-sum(x[1].values()))[:12]:print(k,s)
