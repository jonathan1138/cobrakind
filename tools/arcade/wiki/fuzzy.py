import json,re,unicodedata
from rapidfuzz import process,fuzz
G=json.load(open('games_raw.json'))
K=json.load(open('notmame_keep.json'))
def N(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=s.replace('&',' and ');s=re.sub(r'\bthe\b',' ',s);s=re.sub(r'[^a-z0-9 ]',' ',s);return re.sub(r'\s+',' ',s).strip()
names=[];keys=[]
for k,g in G.items():
    t=g['t']
    for part in {t,t.split(' (')[0]}|set(re.split(r' / | - ',t.split(' (')[0]))|set(re.findall(r'\(([^()]{4,})\)',t)):
        n=N(part)
        if len(n)>=3:names.append(n);keys.append(k)
out=[];dup=[]
for w in K:
    cands=[w['t']]+[a for a in re.split(r' / |,|;|\n',w['alt']) if a.strip() and a.strip()!='—']
    best=(0,None,None)
    for c in cands:
        n=N(c)
        if not n:continue
        m=process.extractOne(n,names,scorer=fuzz.token_sort_ratio)
        if m and m[1]>best[0]:best=(m[1],m[0],keys[m[2]])
        m2=process.extractOne(n,names,scorer=fuzz.ratio)
        if m2 and m2[1]>best[0]:best=(m2[1],m2[0],keys[m2[2]])
    if best[0]>=88:dup.append((w['t'],w['y'],best))
    else:out.append((w,best))
print('likely already in MAME (alt name):',len(dup),' truly new:',len(out))
for w,b in out:print(' ',w['t'],'|',w['y'],'|',w['m'],'|',w['g'][:25],'| nearest',b[0],b[1])
json.dump([w for w,b in out],open('new_candidates.json','w'),indent=0)
