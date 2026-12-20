import json,csv,re,glob,unicodedata,collections,sys
def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\(.*?\)|\[.*?\]','',s);s=s.replace('&',' and ')
    s=re.sub(r"[’'`]",'',s);s=re.sub(r'[^a-z0-9]+',' ',s).strip()
    s=re.sub(r'^the |, the$| the$','',s).strip();return s
BAD=re.compile(r'\((?:Beta|Proto|Demo|Sample|Hack|Pirate|Aftermarket|Unl|Kiosk|Program|Promo|Alt)[^)]*\)',re.I)
def isus(n):
    rg=re.findall(r'\(([^)]*)\)',n);r=rg[0] if rg else ''
    return bool(re.search(r'\bUSA\b|\bWorld\b',r))
def score(n):
    rg=re.findall(r'\(([^)]*)\)',n);r=rg[0] if rg else ''
    s=0
    if re.search(r'\bUSA\b',r):s=100-(5 if ',' in r else 0)
    elif 'World' in r:s=90
    if BAD.search(n):s-=200
    if '(Rev' in n:s-=1
    if re.search(r'\((?:Fr|De|Es|It|Ja)[,)]',n):s-=3
    if re.search(r'\(Disc [2-9]',n):s-=8
    if re.search(r'Virtual Console|Mini|Evercade|Switch Online|Collection\)|Classics\)',n):s-=6
    if '[h' in n or '[b' in n:s-=7
    return s
P={}
for f in glob.glob('/home/claude/cobrakind/data/p/*.json'):
    d=json.load(open(f));P[d['key']]=d
L={}
def files(repo):
    if repo in L:return L[repo]
    fs={}
    for ln in open(f'lists/{repo}.txt',encoding='utf-8',errors='replace'):
        meta,path=ln.rstrip('\n').split('\t',1)
        if path.endswith('.png'):fs[path.split('/',1)[1][:-4]]=meta.split()
    by=collections.defaultdict(list)
    for n in fs:by[norm(n)].append(n)
    L[repo]=(fs,by);return L[repo]
out=[];st=collections.Counter();chk=0
for mf in ['boxart-manifest.csv','boxart-modern-manifest.csv']:
    for r in csv.DictReader(open('/home/claude/cobrakind/data/art/'+mf)):
        st['rows']+=1
        src=r['source_file'][:-4] if r['source_file'].endswith('.png') else r['source_file']
        if isus(src):st['already us/world']+=1;continue
        key=r['upload_path'].split('/')[1];idx=int(r['upload_path'].split('/')[2].split('.')[0])
        d=P.get(key)
        if not d or not d.get('repo'):st['no repo']+=1;continue
        g=d['games'][idx] if idx<len(d['games']) else None
        if g is None or norm(g['t'])!=norm(r['game']):
            g2=[x for x in d['games'] if norm(x['t'])==norm(r['game'])]
            if not g2:st['game?']+=1;continue
            g=g2[0];chk+=1
        na=any(x.get('rc')=='NA' or x.get('r') in('USA','World','Canada') for x in g.get('rel',[]))
        fs,by=files(d['repo'])
        cands=set(by.get(norm(src),[]))|set(by.get(norm(g['t']),[]))
        best=max(cands,key=score) if cands else None
        if best and score(best)>=90:
            out.append({'path':r['upload_path'],'key':key,'repo':d['repo'],'game':r['game'],'old':src,'new':best,'mode':fs[best][0],'na':na});st['replace'+(' (NA release)' if na else ' (no NA release listed)')]+=1
        else:st['no us scan'+(' but NA release' if na else '')]+=1
print(st,chk)
json.dump(out,open('replace.json','w'))
import random
for o in random.sample(out,12):print(o['path'],'|',o['old'],'->',o['new'],o['na'])
print([o for o in out if 'Link to the Past' in o['game']])
