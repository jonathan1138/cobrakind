# Match arcade items to libretro-thumbnails/MAME pictures by MAME description (libretro replaces &*/:`<>?\| with _).
import json,re,collections
G=json.load(open('games_raw.json'));I=json.load(open('items_stage.json'))
F=collections.defaultdict(set)
for l in open('/tmp/lt_files.txt'):
    l=l.rstrip('\n')
    if '/' in l and l.endswith('.png'):d,f=l.split('/',1);F[d].add(f[:-4])
lr=lambda t:re.sub(r'[&*/:`<>?\\|]','_',t)
fam=collections.defaultdict(list)
for k,g in G.items():fam[g['p'] or k].append(k)
def base(t):
    t=t.split(' / ')[0];t=re.sub(r'\s*\([^()]*\)','',t);t=re.sub(r'\s*\([^()]*\)','',t);return re.sub(r'\s+',' ',t).strip(' -/')
tcount=collections.Counter(i['t'].lower() for i in I)
BI={d:collections.defaultdict(list) for d in F}
for d,S in F.items():
    for n in S:
        if re.search(r'bootleg|hack',n,re.I):continue
        BI[d][base(n).lower()].append(n)
out={};c=collections.Counter()
for it in I:
    k=it['k'];root=it['par'] or k
    cands=[k]+[x for x in sorted(fam[root]) if x!=k and base(G[x]['t']).lower()==it['t'].lower() and 'bootleg' not in G[x]['t'].lower()]+([root] if root!=k else [])
    hit=None
    for kind,d in (('f','Named_Boxarts'),('s','Named_Titles'),('s','Named_Snaps')):
        for x in cands:
            n=lr(G[x]['t'])
            if n in F[d]:hit=(kind,d+'/'+n+'.png',x);break
        if hit:break
    if not hit and tcount[it['t'].lower()]==1:
        key=lr(it['t']).lower()
        for kind,d in (('f','Named_Boxarts'),('s','Named_Titles'),('s','Named_Snaps')):
            L=sorted(BI[d].get(key,[]))
            if L:hit=(kind,d+'/'+L[0]+'.png','~');break
    if hit:out[k]=hit;c[hit[0]+('~' if hit[2]=='~' else '')]+=1
    else:c['none']+=1
print(c,len(I))
json.dump(out,open('match.json','w'))
