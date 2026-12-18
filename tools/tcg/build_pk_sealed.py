# Sealed products (JD, Dec 18), Pokémon and Magic. Usage: build_pk_sealed.py <workdir/> <out.json> [pokemon|mtg]
# Pokémon sealed products (JD, Dec 18): every boxed product from TCGplayer's catalog as mirrored by tcgcsv.com (category 3).
# Input: <W>/pk_groups.json, <W>/pk/<groupId>.json (products), <W>/pr_<groupId>.json (prices), <W>/map.json (group -> our set id).
# Output data/pokemon_sealed.json: {v, src, k:[kinds], g:[other-product lines], P:[[productId, setId or '', lineIdx or -1, name, kind#, price, date, inside]]}
#   name: the product name without the set name in front; price: TCGplayer market price (0 if none); inside: "n|thing|detail;..." from the product text.
import json,re,html,os,sys
W=sys.argv[1] if len(sys.argv)>1 else '/home/claude/work/tcg/'
OUT=sys.argv[2] if len(sys.argv)>2 else '/home/claude/cobrakind/data/pokemon_sealed.json'
G={g['groupId']:g for g in json.load(open(W+'pk_groups.json'))['results']}
MAP={int(k):v for k,v in json.load(open(W+'map.json')).items()}
GAME=sys.argv[3] if len(sys.argv)>3 else 'pokemon'
if GAME=='pokemon':
    SETS={s[0]:s for s in json.load(open('/home/claude/cobrakind/data/pokemon.json'))['sets']}
    MAP.update({1863:next(k for k,s in SETS.items() if s[1]=='Sun & Moon')})
K=['Booster box','Elite Trainer Box','Booster bundle','Booster pack','Premium collection','Collection','Tin','Deck','Blister','Case','Other']
KM=['Booster box','Collector booster box','Bundle','Booster pack','Commander deck','Deck','Secret Lair','Prerelease kit','Gift box','Case','Other']
MTY={}
try:
    _ms=json.load(open('/home/claude/cobrakind/data/mtg/sets.json'));MTY={x[0]:_ms['types'][x[2]] for x in _ms['sets']}
except Exception:pass
def kind_mtg(n,sid=''):
    l=n.lower();ty=MTY.get(sid,'')
    if re.search(r'\bcase\b',l):return 9
    if 'secret lair' in l:return 6
    if 'prerelease' in l:return 7
    if 'collector booster' in l and ('display' in l or 'box' in l):return 1
    if re.search(r'(booster|pack|starter|intro|battle pack)s? (box|display)',l) or re.search(r'\bdisplay\b',l) and 'case' not in l and 'pin' not in l:return 0
    if re.search(r'\b(booster|pack)$',l) or 'booster pack' in l or 'theme booster' in l or 'collector booster' in l or 'blister' in l:return 3
    if 'bundle' in l or 'fat pack' in l:return 2
    if 'commander' in l and ('deck' in l or 'precon' in l or 'pack' in l) or ty=='commander' and ('set of' in l or not re.search(r'tin|box|kit',l)):return 4
    if 'deck' in l or 'starter' in l or 'intro pack' in l or 'quick start' in l or 'two-player' in l or 'guild kit' in l:return 5
    if re.search(r'\btins?\b',l) or 'draft night' in l or 'land station' in l or 'gift' in l or re.search(r'\bbox\b',l) or 'collection' in l or 'kit' in l or 'mythic edition' in l or 'clue edition' in l:return 8
    return 10
_SID=''
def kind(n):
    global _SID
    if GAME=='mtg':return kind_mtg(n,_SID)
    l=n.lower()
    if re.search(r'\bcase\b',l):return 9
    if 'booster box' in l or 'booster display' in l or 'half booster' in l:return 0
    if 'elite trainer' in l:return 1
    if 'booster bundle' in l or 'build & battle' in l or 'build and battle' in l:return 2
    if 'blister' in l or 'checklane' in l:return 8
    if re.search(r'\btins?\b',l):return 6
    if 'booster pack' in l or re.search(r'\bpack$',l) or re.search(r'\bpack\b',l) and 'collection' not in l:return 3
    if 'premium' in l:return 4
    if 'deck' in l or 'trainer kit' in l or 'battle academy' in l:return 7
    if 'collection' in l or re.search(r'\bbox\b',l) or 'bundle' in l:return 5
    return 10
def short(n,g):
    n=html.unescape(n);n=re.sub(r'^(Pokémon|Pokemon)\s+(TCG:?\s+)?','',n)
    for k in sorted({g['name'],re.sub(r'^[A-Za-z0-9.]+: ','',g['name']),re.sub(r'^(SM|XY|SWSH|SV) - ','',g['name']),re.sub(r'^Universes Beyond: ','',g['name']),re.sub(r'^EX ','',g['name'])},key=len,reverse=True):
        if n.lower().startswith(k.lower()+' '):n=n[len(k)+1:];break
    return n.strip(' -:')
def inside(t,setn=''):
    t=html.unescape(t or '');t=re.sub(r'<br\s*/?>|</?p>|</li>|<li>','\n',t);t=re.sub(r'<[^>]+>','',t)
    SN=sorted({setn,re.sub(r'^[A-Za-z0-9.]+: ','',setn),re.sub(r'^(SM|XY|SWSH|SV) - ','',setn),re.sub(r'^Universes Beyond: ','',setn)}-{''},key=len,reverse=True)
    L=[]
    for line in t.split('\n'):
        line=line.strip()
        if not re.match(r'^[•\-\*·]\s*',line):continue
        line=re.sub(r'^[•\-\*·]\s*','',line).strip()
        if not line or line.endswith(':'):continue
        # (Dec 18) Magic's text: brand and set names in the middle, "Includes 5 ...", ranges like 1–4
        MT=GAME=='mtg'
        if MT:
            line=re.sub(r'Magic: The Gathering\s*(?:—|-|–|:)?\s*','',line).replace('™','').replace('®','')
            for k in SN:line=re.sub(re.escape(k)+r'(\s*-\s*)?\s*','',line,flags=re.I)
        else:
            for k in SN:
                if line.lower().startswith(k.lower()+' '):line=line[len(k)+1:];break
        if MT:line=re.sub(r'^(?:Includes|Contains|Each \w+ (?:contains|includes))\s+(?=\d)','',line,flags=re.I)
        m=re.match((r'^(\d+(?:\s*[-–]\s*\d+)?)' if MT else r'^(\d+)')+r'\s*(?:x\s+|x(?=[A-Z])|\s)\s*(.*)$',line,re.I)
        n,thing=(re.sub(r'\s*[-–]\s*','–',m.group(1)),m.group(2)) if m else ('',line)
        thing=re.sub(r'\s+',' ',thing).strip().lstrip('-– ').rstrip('.')
        thing=re.sub(r'^-?\s*(ct|count)\.?\s+','',thing,flags=re.I);thing=re.sub(r'^(Pok[eé]mon TCG:?\s*)','',thing,flags=re.I)
        thing=thing[0].upper()+thing[1:] if thing else thing
        if not thing:continue
        det='';m2=re.search(r'\(([^()]*)\)\s*$',thing)
        if m2:det=m2.group(1);thing=thing[:m2.start()].strip()
        if not n and (not MT or len(thing)<=70 and not re.match(r'(Each|Every|Very)\b',thing)):n='1'
        thing=re.sub(r'\s*[;|]\s*',', ',thing);det=re.sub(r'\s*[;|]\s*',', ',det)
        if MT:thing=re.sub(r'^Very booster','Every booster',thing)
        lim=110 if n else 200
        if len(thing)>lim:thing=thing[:lim].rsplit(' ',1)[0].rstrip(',;:')+'…'
        L.append(f"{n}|{thing}|{det[:60]}")
    return ';'.join(L[:14])
P=[];lines=[]
for gid,g in G.items():
    f=W+f'pk/{gid}.json'
    if not os.path.exists(f):continue
    try:prods=json.load(open(f))['results']
    except Exception:continue
    pr={}
    try:pr={p['productId']:p for p in json.load(open(W+f'pr_{gid}.json'))['results']}
    except Exception:pass
    sid=MAP.get(gid,'');_SID=sid
    for p in prods:
        ex={e['name']:e['value'] for e in p.get('extendedData',[])}
        if 'Number' in ex or 'Rarity' in ex or 'code card' in p['name'].lower():continue
        price=0
        q=pr.get(p['productId'])
        if q:price=round(q.get('marketPrice') or q.get('midPrice') or 0,2)
        li=-1
        if not sid:
            ln=g['name']
            if ln not in lines:lines.append(ln)
            li=lines.index(ln)
        d=((p.get('presaleInfo') or {}).get('releasedOn') or g.get('publishedOn') or '')[:10]
        P.append([p['productId'],sid,li,short(p['name'],g),kind(p['name']),price,d,inside(ex.get('CardText') or ex.get('OracleText',''),g['name'])])
P.sort(key=lambda r:(r[6],r[0]),reverse=True)
D={'v':'TCGplayer catalog via tcgcsv.com','game':GAME,'src':'TCGplayer product catalog (names, kinds, contents, market prices), mirrored daily by tcgcsv.com','k':KM if GAME=='mtg' else K,'g':lines,'P':P}
s=json.dumps(D,separators=(',',':'),ensure_ascii=False);open(OUT,'w').write(s)
import collections,gzip
print(len(P),'products',len(s),'bytes',len(gzip.compress(s.encode())),'gz; in sets',sum(1 for r in P if r[1]),'other lines',len(lines))
print(collections.Counter((KM if GAME=='mtg' else K)[r[4]] for r in P).most_common())
