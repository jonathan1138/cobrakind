import json,re,unicodedata
d=json.load(open('/home/claude/cobrakind/data/arcade.json'))
W=json.load(open('wiki.json'))
def N(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\(.*?\)','',s);s=s.replace('&',' and ');s=re.sub(r'\bthe\b','',s);s=re.sub(r'[^a-z0-9]','',s);return s
ours={}
for r in d['r']:
    for k in {N(r[1]),N(r[13] or ''),N((r[1].split(':')[0]))}:
        if k:ours.setdefault(k,r)
miss=[]
for w in W:
    ks=[N(w['t'])]+[N(a) for a in re.split(r' / |,|;',w['alt']) if a.strip() and a.strip()!='—']
    ks+= [N(w['t'].split(':')[0])]
    if not any(k in ours for k in ks if k):miss.append(w)
print('wiki rows',len(W),'missing from ours',len(miss))
json.dump(miss,open('miss.json','w'),indent=0)
import collections
print(collections.Counter((w['y'][:3]+'0s') for w in miss).most_common(12))
print(collections.Counter(w['m'] for w in miss).most_common(25))
for w in miss[:40]:print(w['t'],'|',w['y'],'|',w['m'])
