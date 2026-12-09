"""Car photos from Wikimedia Commons, through the English Wikipedia API (commons.wikimedia.org itself is not reachable here).
Each model: the Wikipedia article "<make> <model>" (redirects followed; a search if that is missing or not a vehicle),
its lead image, kept only if the file is on Commons under a free licence (CC0, public domain, CC BY, CC BY-SA).
Records author, licence and source page for the credit line. Resumable: state in state.json."""
import json,re,time,sys,os,html,urllib.parse,urllib.request,io
from PIL import Image
API='https://en.wikipedia.org/w/api.php'
UA='CobraKindCatalog/0.1 (collectibles marketplace prototype; credits kept per image; github.com/jonathan1138)'
CARS=json.load(open('/home/claude/cobrakind/data/cars.json'))
ST='state.json';S=json.load(open(ST)) if os.path.exists(ST) else {}
def save():json.dump(S,open(ST,'w'),indent=0)
def get(params,tries=6):
    params=dict(params,format='json',formatversion=2)
    url=API+'?'+urllib.parse.urlencode(params)
    for k in range(tries):
        try:
            r=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=40)
            return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429,503):time.sleep(8*(k+1));continue
            raise
        except Exception:time.sleep(5*(k+1))
    raise RuntimeError('api failed')
VEH=re.compile(r'\b(car|cars|automobile|vehicle|truck|pickup|suv|crossover|van|minivan|coupe|coupé|sedan|saloon|roadster|convertible|hatchback|wagon|estate|muscle|sports|luxury|compact|subcompact|mid-size|full-size|executive|grand tourer|supercar|hypercar|utility|ev|electric)\b',re.I)
def pages(titles):
    d=get({'action':'query','titles':'|'.join(titles),'redirects':1,'prop':'pageimages|description|pageprops','piprop':'name','ppprop':'disambiguation'})
    q=d.get('query',{});norm={n['from']:n['to'] for n in q.get('normalized',[])};red={r['from']:r['to'] for r in q.get('redirects',[])}
    P={p['title']:p for p in q.get('pages',[])}
    out={}
    for t in titles:
        t2=norm.get(t,t);t2=red.get(t2,t2);p=P.get(t2)
        if p and not p.get('missing'):out[t]=p
    return out
def ok_page(p):
    if not p or 'pageprops' in p and 'disambiguation' in p.get('pageprops',{}):return False
    return bool(p.get('pageimage')) and bool(VEH.search(p.get('description','') or ''))
def cands(e):
    mk,md=e['mk'],e['md'];c=[f'{mk} {md}']
    md2=re.sub(r'\s+(HD|\d{4}|\d{3,4}HD|Hybrid|Plug-In.*|EV|Electric|Cab.*|Crew.*|Extended.*|Regular.*|Access.*|Chassis.*|Van|Wagon|Coupe|Convertible|Sedan|Hatchback)$','',md,flags=re.I)
    if md2!=md:c.append(f'{mk} {md2}')
    first=md.split()[0]
    if first!=md and f'{mk} {first}' not in c:c.append(f'{mk} {first}')
    return c
def step_match():
    todo=[e for e in CARS if e['s'] not in S]
    print('to match',len(todo),flush=True)
    for i in range(0,len(todo),15):
        chunk=todo[i:i+15];T=[t for e in chunk for t in cands(e)]
        P=pages(T)
        for e in chunk:
            hit=None
            for t in cands(e):
                p=P.get(t)
                if ok_page(p):hit=p;break
            S[e['s']]={'page':hit['title'],'file':hit['pageimage'],'how':'title'} if hit else {'page':None}
        save();time.sleep(1.2)
    # search for the rest
    miss=[e for e in CARS if not S[e['s']].get('page') and not S[e['s']].get('searched')]
    print('search',len(miss),flush=True)
    for e in miss:
        d=get({'action':'query','list':'search','srsearch':f'{e["mk"]} {e["md"]} automobile','srlimit':3,'srprop':''})
        T=[h['title'] for h in d.get('query',{}).get('search',[]) if e['mk'].split('-')[0].lower() in h['title'].lower()]
        hit=None
        if T:
            P=pages(T)
            for t in T:
                if ok_page(P.get(t)):hit=P[t];break
        S[e['s']]=({'page':hit['title'],'file':hit['pageimage'],'how':'search'} if hit else {'page':None})
        S[e['s']]['searched']=1;save();time.sleep(1.1)
def step_info():
    files=sorted({v['file'] for v in S.values() if v.get('file') and 'lic' not in v})
    info={}
    for i in range(0,len(files),40):
        ch=files[i:i+40]
        d=get({'action':'query','titles':'|'.join('File:'+f for f in ch),'prop':'imageinfo','iiprop':'url|extmetadata|size|mime','iiurlwidth':800})
        q=d.get('query',{});norm={n['to']:n['from'] for n in q.get('normalized',[])}
        for p in q.get('pages',[]):
            ii=(p.get('imageinfo') or [{}])[0];m=ii.get('extmetadata',{})
            g=lambda k:html.unescape(re.sub('<[^>]+>','',(m.get(k,{}) or {}).get('value','') or '')).strip()
            name=p['title'][5:]
            info[name]={'repo':p.get('imagerepository',''),'lic':g('LicenseShortName'),'licurl':g('LicenseUrl'),'artist':g('Artist')[:160],'credit':g('Credit')[:160],
                        'thumb':ii.get('thumburl',''),'desc':ii.get('descriptionurl',''),'mime':ii.get('mime',''),'w':ii.get('width',0),'h':ii.get('height',0)}
        time.sleep(1.2)
    for v in S.values():
        f=v.get('file')
        if not f:continue
        k=f.replace('_',' ')
        I=info.get(k) or info.get(f)
        if I:v.update(I)
    save()
FREE=re.compile(r'^(cc0|public domain|pd|cc[ -]by(-sa)?[ -][0-9.]+|cc[ -]by(-sa)?$|cc by(-sa)? [0-9.]+( [a-z]+)?|cc-by(-sa)?-[0-9.]+.*)',re.I)
def free(v):return v.get('repo')=='shared' and bool(FREE.match(v.get('lic','') or '')) and v.get('mime','').startswith('image/') and v.get('mime')!='image/svg+xml'
def step_dl():
    # thumb.wikimedia.org is blocked here; the same thumbnail is on upload.wikimedia.org. That host rate-limits a shared
    # address hard, so the pace adapts: back off on 429, ease back toward the floor after a run of successes
    todo=[(k,v) for k,v in S.items() if v.get('thumb') and free(v) and not v.get('got') and not v.get('bad')]
    print('download',len(todo),flush=True)
    gap=3.0;ok=0;t0=time.time()
    for n,(k,v) in enumerate(todo):
        url=re.sub(r'^https://thumb\.wikimedia\.org/','https://upload.wikimedia.org/',v['thumb']).split('?')[0]
        b=None
        for t in range(8):
            try:
                b=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=60).read();break
            except urllib.error.HTTPError as e:
                if e.code==429:gap=min(20,gap+1.5);ok=0;time.sleep(30+15*t);continue
                v['bad']='http %d'%e.code;break
            except Exception as e:time.sleep(8)
        if b:
            try:
                im=Image.open(io.BytesIO(b)).convert('RGB');im.thumbnail((640,640));im.save(f'img/{k}.webp','WEBP',quality=80,method=5);v['got']=1
            except Exception as e:v['bad']=str(e)[:80]
            ok+=1
            if ok>=10:gap=max(2.0,gap-.5);ok=0
        if n%10==0:
            save();print(n,round(gap,1),round(time.time()-t0),flush=True)
        time.sleep(gap)
    save()
if __name__=='__main__':
    for s in sys.argv[1:]:globals()['step_'+s]()
