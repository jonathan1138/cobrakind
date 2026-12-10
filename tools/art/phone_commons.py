"""Phone photos from Wikimedia Commons, through the English Wikipedia API (same method as car_commons.py).
Each phone: the Wikipedia article for its name (redirects followed), tried as written, then without the brand ("Apple iPhone X"
-> "iPhone X"), then without a trailing "5G" or year in brackets; last, the series article without Pro / Plus / Ultra / mini
(flagged 'series', shown as "Check match" on the admin page). The lead image is kept only if the article is about a phone
and the file is on Commons under a free licence (CC0, public domain, CC BY, CC BY-SA). Author, licence and file page are
kept for the credit line. Resumable: state in work folder state.json.
    python3 tools/art/phone_commons.py match info      # find articles, then licences
    python3 tools/art/phone_commons.py dl [N]          # download up to N photos here (Wikimedia throttles this workspace)
    python3 tools/art/phone_commons.py out             # data/art/phones.json + data/art/phones-manifest.csv
"""
import json,re,time,sys,os,html,urllib.parse,urllib.request,io,csv
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK=os.environ.get('PHWORK','/home/claude/work/phones')
API='https://en.wikipedia.org/w/api.php'
UA='CobraKindCatalog/0.1 (collectibles marketplace prototype; credits kept per image; github.com/jonathan1138)'
D=json.load(open(os.path.join(ROOT,'data/phones.json')));BR=D['b']
PH=[{'id':r[0],'n':r[1],'b':BR[r[2]],'y':r[3],'add':r[13]&1} for r in D['r']]
# phones people collect or look up most: matched first (same list as PNTOP and PNFAME in index.html)
FIRST=set(re.findall(r"'([a-z0-9-]+)'",open(os.path.join(ROOT,'index.html'),encoding='utf-8').read().split('const PNFAME=')[1].split('async function pnData')[0])) if os.path.exists(os.path.join(ROOT,'index.html')) else set()
ST=os.path.join(WORK,'state.json');S=json.load(open(ST)) if os.path.exists(ST) else {}
def save():json.dump(S,open(ST,'w'),indent=0)
def get(params,tries=12):
    params=dict(params,format='json',formatversion=2);url=API+'?'+urllib.parse.urlencode(params)
    for k in range(tries):
        try:return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=40))
        except urllib.error.HTTPError as e:
            if e.code in (429,503):time.sleep(min(300,45*(k+1)));continue
            raise
        except Exception:time.sleep(5*(k+1))
    raise RuntimeError('api failed')
PHONE=re.compile(r'phone|smartphone|handset|mobile|cellular|phablet|communicator|\bpda\b|feature phone|cell',re.I)
def cands(p):
    n=p['n'];b=p['b'];c=[n]
    nb=n[len(b):].strip() if n.lower().startswith(b.lower()+' ') else n
    for x in [nb,re.sub(r'\s+5G$','',n),re.sub(r'\s+5G$','',nb),re.sub(r'\s*\(\d{4}\)$','',n),re.sub(r'^HTC Google ','',n),re.sub(r'^(LG|Samsung|Huawei|Motorola) Google ','',n)]:
        if x and x not in c:c.append(x)
    return c
def series(p):
    n=re.sub(r'\s+(5G|4G|LTE)$','',p['n'])
    s=re.sub(r'\s+(Pro Max|Pro XL|Pro Fold|Pro|Plus|\+|Ultra|mini|Max|XL|Lite|FE|Edge|e|a)$','',n,flags=re.I)
    return [s] if s!=n else []
def pages(titles):
    out={}
    for i in range(0,len(titles),50):
        d=get({'action':'query','titles':'|'.join(titles[i:i+50]),'redirects':1,'prop':'pageimages|description|pageprops','piprop':'name','ppprop':'disambiguation'})
        q=d.get('query',{});norm={n['from']:n['to'] for n in q.get('normalized',[])};red={r['from']:r['to'] for r in q.get('redirects',[])}
        P={p['title']:p for p in q.get('pages',[])}
        for t in titles[i:i+50]:
            t2=norm.get(t,t);t2=red.get(t2,t2);pg=P.get(t2)
            if pg and not pg.get('missing'):out[t]=pg
        time.sleep(4)
    return out
def ok(pg):return bool(pg) and 'disambiguation' not in (pg.get('pageprops') or {}) and bool(pg.get('pageimage')) and bool(PHONE.search(pg.get('description','') or ''))
NOTABLE=re.compile(r'iphone|galaxy (s|note|z|fold)|pixel|nexus|razr|startac|dynatac|microtac|blackberry|lumia|\bn(8|9)\d\b|n-gage|communicator|htc (one|dream|evo|hero|touch)|moto (x|g|z)|droid|xperia (z|1|5|10|x)|oneplus|sidekick|treo|\blg (g|v)\d|optimus|huawei (p|mate)|xiaomi mi \d|nothing phone|essential|simon|nokia (3310|3210|8110|7110|5110|6110|8210|8800|1100|6600|7650|9210|e7|n95|n97|n900|n9)\b|ericsson|siemens s|palm pre|kin|chocolate|e(9|8)0\b',re.I)
def prio(p):
    sc=30 if p['id'] in FIRST else 0
    if p.get('add'):sc+=12
    if NOTABLE.search(p['n']):sc+=10
    if p['b'] in ('Apple','Google','BlackBerry','Palm','OnePlus','Nothing','Essential'):sc+=5
    if p['y'] and p['y']<=2004:sc+=3
    return -sc
def step_match():
    todo=sorted([p for p in PH if p['id'] not in S],key=prio)[:int(os.environ.get('PHMAX','100000'))];print('to match',len(todo),flush=True)
    for i in range(0,len(todo),40):
        ch=todo[i:i+40];T=sorted({t for p in ch for t in cands(p)+series(p)});P=pages(T)
        for p in ch:
            hit=None;how=''
            for t in cands(p):
                if ok(P.get(t)):hit=P[t];how='title';break
            if not hit:
                for t in series(p):
                    if ok(P.get(t)):hit=P[t];how='series';break
            S[p['id']]={'page':hit['title'],'file':hit['pageimage'],'how':how} if hit else {'page':None}
        save();print(i+len(ch),sum(1 for v in S.values() if v.get('page')),flush=True)
def step_info():
    files=sorted({v['file'] for v in S.values() if v.get('file') and 'lic' not in v});info={}
    for i in range(0,len(files),40):
        ch=files[i:i+40]
        d=get({'action':'query','titles':'|'.join('File:'+f for f in ch),'prop':'imageinfo','iiprop':'url|extmetadata|size|mime','iiurlwidth':640})
        for p in d.get('query',{}).get('pages',[]):
            ii=(p.get('imageinfo') or [{}])[0];m=ii.get('extmetadata',{})
            g=lambda k:html.unescape(re.sub('<[^>]+>','',(m.get(k,{}) or {}).get('value','') or '')).strip()
            info[p['title'][5:]]={'repo':p.get('imagerepository',''),'lic':g('LicenseShortName'),'artist':g('Artist')[:160],'thumb':ii.get('thumburl',''),'desc':ii.get('descriptionurl',''),'mime':ii.get('mime','')}
        time.sleep(1.2)
    for v in S.values():
        f=v.get('file')
        if f:
            I=info.get(f.replace('_',' ')) or info.get(f)
            if I:v.update(I)
    save()
FREE=re.compile(r'^(cc0|public domain|pd|cc[ -]by(-sa)?[ -][0-9.]+|cc[ -]by(-sa)?$|cc by(-sa)? [0-9.]+( [a-z]+)?|cc-by(-sa)?-[0-9.]+.*)',re.I)
def free(v):return v.get('repo')=='shared' and bool(FREE.match(v.get('lic','') or '')) and (v.get('mime','') or '').startswith('image/') and v.get('mime')!='image/svg+xml'
def step_dl(n=40,order=None):
    from PIL import Image
    os.makedirs(os.path.join(WORK,'img'),exist_ok=True)
    keys=[k for k in (order or S) if k in S and free(S[k]) and S[k].get('thumb') and not S[k].get('got') and not S[k].get('bad')][:int(n)]
    gap=3.0
    for j,k in enumerate(keys):
        v=S[k];url=re.sub(r'^https://thumb\.wikimedia\.org/','https://upload.wikimedia.org/',v['thumb']).split('?')[0];b=None
        for t in range(6):
            try:b=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=60).read();break
            except urllib.error.HTTPError as e:
                if e.code==429:gap=min(30,gap+2);time.sleep(30+20*t);continue
                v['bad']='http %d'%e.code;break
            except Exception:time.sleep(8)
        if b:
            try:
                im=Image.open(io.BytesIO(b)).convert('RGB');im.thumbnail((640,640));im.save(os.path.join(WORK,'img',k+'.webp'),'WEBP',quality=80,method=5);v['got']=1
            except Exception as e:v['bad']=str(e)[:80]
        save();print(j,k,'ok' if v.get('got') else v.get('bad'),flush=True);time.sleep(gap)
def step_out():
    A={};rows=[]
    for p in PH:
        v=S.get(p['id']) or {}
        if not free(v):continue
        A[p['id']]=[v.get('artist',''),v.get('lic',''),v.get('desc',''),'s' if v.get('how')=='series' else 'p']
        rows.append([p['id'],p['n'],v.get('page',''),v.get('how',''),re.sub(r'^https://thumb\.wikimedia\.org/','https://upload.wikimedia.org/',v.get('thumb','')).split('?')[0],'phones/'+p['id']+'.webp',v.get('lic',''),v.get('artist',''),v.get('desc','')])
    json.dump(A,open(os.path.join(ROOT,'data/art/phones.json'),'w'),separators=(',',':'),ensure_ascii=False)
    with open(os.path.join(ROOT,'data/art/phones-manifest.csv'),'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['id','phone','wikipedia_article','match','image_url','upload_path','licence','author','file_page']);w.writerows(rows)
    print(len(A),'phones with a free photo')
if __name__=='__main__':
    a=sys.argv[1:]
    for k,s in enumerate(a):
        if s in('match','info','out'):globals()['step_'+s]()
        elif s=='dl':step_dl(a[k+1] if k+1<len(a) and a[k+1].isdigit() else 40)
