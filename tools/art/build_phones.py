# Build data/phones.json: one market per phone model.
# Base: github.com/ilyasozkurt/mobilephone-brands-and-models (GSMArena listing, mined Sept 2021, GPL-3.0 repository): names,
# release year, size, storage options, colours, dimensions, keyboard. Facts only; GSMArena pictures are never used.
# Tablets, watches and bands are left out, and cancelled phones. Phones from late 2021 to 2026 and a few early classics the
# listing lacks are added by hand below (src 'n').
# Row: [id, name, brand#, year, form, screen inches (x10), os#, storage GB list, colours, height mm, width mm, thickness mm (x10), weight g, flags]
# form: touch, bar, flip, qwerty, slider, fold, flipfold, brick.   flags: 1 added by Cobra Kind (not in the listing)
import json,re,sys,os,collections,html
SRC=os.environ.get('PHSRC','/tmp/mb').rstrip('/')+'/'
OUT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/cobrakind/data/phones.json'
D=json.load(open(SRC+'devices.json'))['RECORDS'];B={b['id']:b['name'] for b in json.load(open(SRC+'brands.json'))['RECORDS']}
NOTPHONE=re.compile(r'\b(tab|tablet|pad|ipad|watch|band|gear (?:s|live|fit|2|sport)|fit|mediapad|slate|xoom|kindle|surface|nook|matepad|vivotab|transformer|sensation watch|smartwatch|tv|e-reader)\b',re.I)
FLIPN=re.compile(r'razr|startac|\bflip\b|clam|\bfold\b|folder|v3[a-z0-9]*\b|\bv60|\bv70|krzr|\bv8\b|\bv9\b|w(510|490|377)|e(700|720|820)|x(427|495)|t(300|720)\b|microtac',re.I)
SLIDN=re.compile(r'slide|slider|\bn95\b|\bn96\b|\bn97\b|n900\b|\bx10 mini pro|8800|e75\b|n86\b|n85\b|n81\b|\bn80\b|g1\b|\bdroid\b',re.I)
def year(d):
    m=re.findall(r'(19\d\d|20\d\d)',d['released_at'] or '')
    if not m:
        s=json.loads(d['specifications'] or '{}');m=re.findall(r'(19\d\d|20\d\d)',s.get('Announced') or '')
    return int(m[0]) if m else 0
def inches(s):
    m=re.match(r'\s*([\d.]+)\s*inches',s or '');return float(m.group(1)) if m else 0
def storage(s):
    s=(s or '').replace('&nbsp;',' ')
    if not s or 'MB' in s and 'GB' not in s:return []
    out=[]
    for part in re.split(r',',s):
        m=re.match(r'\s*(\d+)\s*(GB|TB)',part)
        if m:
            v=int(m.group(1))*(1024 if m.group(2)=='TB' else 1)
            if v not in out:out.append(v)
    if not out:
        m=re.match(r'\s*([\d/]+)GB',s)
        if m:out=[int(x) for x in m.group(1).split('/') if x]
    return sorted(set(out))[:6]
def dims(s):
    m=re.match(r'\s*(?:Unfolded:\s*)?([\d.]+)\s*x\s*([\d.]+)\s*x\s*([\d.]+)',s or '')
    return (float(m.group(1)),float(m.group(2)),float(m.group(3))) if m else (0,0,0)
OSN=['Feature phone','iOS','Android','Windows Phone','Windows Mobile','Symbian','BlackBerry','Palm','Other']
def osk(o):
    o=(o or '').lower()
    return 1 if 'ios' in o else 2 if 'android' in o else 3 if 'windows phone' in o or 'windows 10' in o else 4 if 'windows mobile' in o or 'pocket pc' in o else 5 if 'symbian' in o or 's60' in o else 6 if 'blackberry' in o else 7 if 'palm' in o or 'webos' in o else 0 if 'feature' in o or not o else 8
def colours(s):
    s=html.unescape(s or '');s=re.sub(r'\(.*?\)','',s)
    if 'exchangeable' in s.lower():return []
    return [c.strip() for c in s.split(',') if c.strip()][:6]
R=[];seen=set();brands=collections.Counter()
for d in D:
    if (d['released_at'] or '').startswith('Cancelled'):continue
    name=html.unescape(d['name']).strip();s=json.loads(d['specifications'] or '{}')
    sc=inches(s.get('Size'))
    if NOTPHONE.search(name) or (sc>=7.6 and 'nfolded' not in (s.get('Dimensions') or '')):continue
    y=year(d)
    if not y:continue
    o=osk(d['os']);kb=(s.get('Keyboard') or '')+(s.get('&nbsp;') or '')
    dm=s.get('Dimensions') or '';h,w,t=dims(dm)
    if 'Unfolded' in dm or 'Folded' in dm:form='flipfold' if re.search(r'flip|razr',name,re.I) else 'fold'
    elif FLIPN.search(name) and (o==0 or re.search(r'razr|flip',name,re.I)):form='flip'
    elif 'QWERTY' in kb and not SLIDN.search(name):form='qwerty'
    elif SLIDN.search(name):form='slider'
    elif o in(1,2,3) or sc>=3.2 or (o in (4,6,7,8) and sc>=2.8 and 'QWERTY' not in kb):form='touch'
    else:form='bar'
    br=B.get(d['brand_id'],'Other');brands[br]+=1
    sid=re.sub(r'[^a-z0-9]+','-',name.lower().replace('+',' plus ')).strip('-')
    if sid in seen:sid+='-'+str(y)
    seen.add(sid)
    R.append([sid,name,br,y,form,round(sc*10),o,storage(s.get('Internal')),colours(s.get('Colors')),round(h),round(w),round(t*10),int(re.match(r'\s*(\d+)',s.get('Weight') or '0').group(1)) if re.match(r'\s*(\d+)',s.get('Weight') or '') else 0,0])
ADD=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'phones','added.json')))
for a in ADD:
    name,br,y,form,sc,o,stg,col=a[:8]
    sid=re.sub(r'[^a-z0-9]+','-',name.lower().replace('+',' plus ')).strip('-')
    if sid in seen:print('dup add',sid);continue
    seen.add(sid);R.append([sid,name,br,y,form,round(sc*10),OSN.index(o),stg,col,0,0,0,0,1])
BR=sorted({r[2] for r in R});bi={b:i for i,b in enumerate(BR)}
for r in R:r[2]=bi[r[2]]
R.sort(key=lambda r:(BR[r[2]].lower(),-r[3],r[1].lower()))
out={'v':'GSMArena listing via ilyasozkurt/mobilephone-brands-and-models (Sept 2021) plus Cobra Kind additions to 2026','b':BR,'os':OSN,'r':R}
s=json.dumps(out,separators=(',',':'),ensure_ascii=False);open(OUT,'w').write(s)
import gzip;print(len(R),'phones',len(BR),'brands',len(s),'bytes',len(gzip.compress(s.encode())),'gz')
print(collections.Counter(r[4] for r in R))
EOF_MARK=None
