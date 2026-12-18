# Build data/arcade.json: one market per arcade game (parent sets plus distinctly titled official clones) from MAME 0.289 drivers
# and the progetto-SNAPS support files (catver.ini genres, players.ini, series.ini, bestgames.ini).
import json,re,collections,sys
S='/home/claude/work/src/sf/'
G=json.load(open('games_raw.json'))
def secs(p):
    d={};sec=None
    for l in open(S+p,encoding='utf-8-sig',errors='replace'):
        l=l.strip()
        if not l or l.startswith(';'):continue
        if l.startswith('[') and l.endswith(']'):sec=l[1:-1];continue
        d.setdefault(sec,[]).append(l)
    return d
cat={}
for l in secs('catver.ini/catver.ini').get('Category',[]):
    if '=' in l:k,v=l.split('=',1);cat[k]=v
par=set(secs('category.ini/Parents Arcade.ini')['ROOT_FOLDER'])
mech=set(secs('category.ini/Mechanical Arcade.ini')['ROOT_FOLDER'])
boot=set(secs('category.ini/Bootlegs.ini').get('ROOT_FOLDER',[]))
proto=set(secs('category.ini/Prototype.ini').get('ROOT_FOLDER',[]))
pl={}
for sec,L in secs('category.ini/players.ini').items():
    m=re.match(r'(\d+)_Player',sec or '')
    if m:
        for k in L:pl[k]=int(m.group(1))
    elif sec and sec!='FOLDER_SETTINGS':
        for k in L:pl.setdefault(k,sec)
ser={}
for sec,L in secs('series.ini/series.ini').items():
    if sec in(None,'FOLDER_SETTINGS','ROOT_FOLDER') or '* Slot' in sec:continue
    for k in L:ser.setdefault(k,sec)
best={}
for sec,L in secs('bestgames.ini/bestgames.ini').items():
    m=re.match(r'(\d+) to (\d+)',sec or '')
    if m:
        for k in L:best[k]=int(m.group(2))
CARTSYS={'playch10.cpp','megatech.cpp','megaplay.cpp','nss.cpp','sfcbox.cpp'}
KEEP={'Shooter','Sports','Fighter','Platform','Puzzle','Driving','Maze','Quiz','Music Game','Misc.','Ball & Paddle','Climbing','Multiplay','Whac-A-Mole','Touchscreen','Arcade','Simulation','Board Game','Card Games','Bartop'}
def topcat(k):
    c=cat.get(k,'');a=c.replace(' * Mature *','').split(' / ')
    t=a[0].strip()
    if t.startswith('TTL * '):return t[6:],(a[1].strip() if len(a)>1 else ''),True
    return t,(a[1].strip() if len(a)>1 else ''),False
# (Dec 18) whole words only: 'hack' inside Chack'n Pop / Shackled and 'pirate' in Pirate Ship Higemaru dropped real games
BAD=re.compile(r'bootleg|\bhack(?:ed|s)?\b|\(pirate\)|\bpirate\)|homebrew|\bdemo\b|\btest\b|prototype',re.I)
def base(t):
    t=t.split(' / ')[0]
    t=re.sub(r'\s*\([^()]*\)','',t);t=re.sub(r'\s*\([^()]*\)','',t)
    return re.sub(r'\s+',' ',t).strip(' -/')
def yr(y):
    y=y.strip('"')
    if re.fullmatch(r'\d{4}',y):return int(y),y
    if re.fullmatch(r'\d{3}\?',y):return int(y[:3]+'5'),y[:3]+'0s'
    return 0,''
CON={'Data East Corporation':'Data East','Nintendo of America':'Nintendo','Data East USA':'Data East','Taito Corporation':'Taito','Taito Corporation Japan':'Taito','Sega Enterprises':'Sega','Namco America':'Namco','Atari Games':'Atari Games','Capcom U.S.A.':'Capcom','Konami Inc.':'Konami'}
def company(c):
    c=re.sub(r'\s*\([^()]*\)$','',c.split(' / ')[0].strip())
    c=re.sub(r',?\s+(Corporation|Corp\.|Co\., Ltd\.|Co\.,Ltd\.|Ltd\.|Inc\.|Co\.)$','',c).strip()
    return CON.get(c,c)
def company0(c):
    c=re.sub(r'\s*\((?:[^()]*license[^()]*|[^()]*licensed[^()]*)\)','',c)
    return c.split(' / ')[0].strip()
fam=collections.defaultdict(list)
for k,g in G.items():
    root=g['p'] or k
    fam[root].append(k)
items=[];seen=set()
for root in sorted(par-mech):
    if root not in G:continue
    t,sub,ttl=topcat(root)
    # (JD, Dec 18) adult-tagged games (catver '* Mature *') are kept now, marked mat so the app can label them
    if t not in KEEP and cat.get(root,'')!='MultiGame / Mini-Games':continue
    if G[root]['src'].split('/')[-1] in CARTSYS:continue
    if root in boot or BAD.search(G[root]['t']+' '+G[root]['co']):continue
    fl=G[root]['fl']
    kids=[root]+sorted([c for c in fam[root] if c!=root],key=lambda c:c)
    used={}
    for c in kids:
        g=G[c]
        if c!=root and (c in boot or BAD.search(g['t']+' '+g['co']) or c in proto):continue
        b=base(g['t'])
        if not b or b.lower() in used:continue
        used[b.lower()]=c
        y,ys=yr(g['y'])
        rot=g['rot'];vert=1 if rot in('ROT90','ROT270') else 0
        it={'k':c,'t':b,'full':g['t'],'mf':company(g['co']),'co':g['co'],'y':y,'ys':ys,'v':vert,'g':t,'sg':sub,'ttl':1 if ttl else 0,
            'pl':pl.get(c) if isinstance(pl.get(c),int) else (pl.get(root) if isinstance(pl.get(root),int) else 0),
            'se':ser.get(c) or ser.get(root) or '','b':best.get(c) or best.get(root) or 0,'pr':1 if (c in proto or root in proto or 'prototype' in g['t'].lower()) else 0,
            'par':'' if c==root else root,'mat':1 if ('Mature' in cat.get(c,'') or 'Mature' in cat.get(root,'')) else 0,'nw':1 if 'MACHINE_NOT_WORKING' in g['fl'] else 0,'drv':g['src'].split('/')[0],'src':g['src']}
        items.append(it)
print(len(items))
c=collections.Counter(i['g'] for i in items);print(c.most_common())
print(collections.Counter(i['mf'] for i in items).most_common(40))
print(sum(1 for i in items if i['par']),'clone items')
print(sum(1 for i in items if i['b']), 'with bestgames rank')
json.dump(items,open('items_stage.json','w'))
