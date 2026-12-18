import json,re,unicodedata,collections
G=json.load(open('/home/claude/work/games_raw.json'))
d=json.load(open('/home/claude/cobrakind/data/arcade.json'))
ourset={r[0] for r in d['r']}
miss=json.load(open('miss.json'))
def N(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\(.*?\)','',s);s=s.replace('&',' and ');s=re.sub(r'\bthe\b','',s);s=re.sub(r'[^a-z0-9]','',s);return s
idx=collections.defaultdict(list)
for k,v in G.items():
    t=v['t'];
    for part in {t, t.split(' (')[0]}|set(re.split(r' / | - ',t.split(' (')[0])):
        n=N(part)
        if n:idx[n].append(k)
out={'ours_other_name':[],'mame_not_ours':[],'not_in_mame':[]}
for w in miss:
    ks=[N(w['t'])]+[N(a) for a in re.split(r' / |,|;',w['alt']) if a.strip() and a.strip()!='—']
    hits=[]
    for k in ks:
        if k:hits+=idx.get(k,[])
    hits=list(dict.fromkeys(hits))
    if not hits:out['not_in_mame'].append(w);continue
    fam=set()
    for h in hits:fam.add(h);fam.add(G[h]['p'] or h)
    if fam&ourset:out['ours_other_name'].append((w,sorted(fam&ourset)))
    else:out['mame_not_ours'].append((w,hits))
for k,v in out.items():print(k,len(v))
json.dump(out,open('classified.json','w'),indent=0)
print('--- mame_not_ours sample');
for w,h in out['mame_not_ours'][:60]:
    g=G[h[0]];print(w['t'],'|',w['y'],w['m'],'| MAME',h[0],'p=',g['p'],g['src'],g['fl'][:40])
