import sys, os, glob, json, re, csv, collections
sys.path.insert(0, '/home/claude/scripts')
from gbuild_common import *

TODAY = '2026-12-03'
JUNK = re.compile(r'\b(demo|trial|beta|bundle|season pass|soundtrack|artbook|art book|upgrade pack|upgrade|theme|avatar|dlc|expansion pass|'
                  r'add-on|addon|costume|wallpaper|pre-?order|insider|test|entitlement|prologue demo|playtest|tech test|server|companion|'
                  r'video app|netflix|youtube|spotify|twitch|hulu|disney\+|prime video|crunchyroll|plex|media player|web browser|virtual currency|'
                  r'coins|credits pack|points|vbucks|v-bucks|cash card|starter pack|founder|booster|currency)\b', re.I)

def clean_title(t):
    t = strip_marks(t)
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'\s*[\(\[]\s*(PS4|PS5|PS4 & PS5|PS4 and PS5|PS5 & PS4|Xbox One|Xbox Series X\|S|Nintendo Switch)\s*[\)\]]\s*$', '', t, flags=re.I)
    t = re.sub(r'\s*[-–:]\s*(PS4|PS5|PS4 & PS5|PS4 and PS5)\s*$', '', t, flags=re.I)
    t = re.sub(r'\s+(PS4|PS5) (Version|Edition)$', '', t, flags=re.I)
    t = re.sub(r'\s+for (PS4|PS5|PlayStation 4|PlayStation 5)$', '', t, flags=re.I)
    t = re.sub(r'\s*[-–]\s*Standard Edition$|\s+Standard Edition$', '', t, flags=re.I)
    t = re.sub(r'\s\((19|20)\d\d\)$', '', t)
    t = re.sub(r"(\w)\?s\b", r"\1's", t)
    t = re.sub(r'\s+(for )?(Xbox One|Xbox Series X\|S|Xbox Series X|PS4|PS5)$', '', t)
    if t.isupper() and len(t) > 4:
        keep = {'II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','HD','VR','2K','NBA','NHL','NFL','MLB','WWE','UFC',
                'FIFA','EA','PGA','WRC','F1','DX','RPG','EX','SNK','KOF','DLC','UK','USA','TV','3D','2D','GT','FC','MX','ATV','UFO','WWII','DC','RC'}
        def tc(w):
            core = re.sub(r'[^A-Z0-9]', '', w)
            if core in keep or re.match(r'^\d', core): return w
            return w[:1] + w[1:].lower()
        t = ' '.join(tc(w) for w in t.split(' '))
    return t

SKIPN = re.compile(r'(\((Windows|X1|Xbox One|Xbox Series X\|S|PC)\)|\bEpisode \d|^ACA NEOGEO|^Aca Neogeo|^Arcade Archives|^Console Archives|Grand Theft Auto Online|^Roblox$|Puzzle by Nikoli|Single Player \(|Multiplayer \(|^Pinball FX.*Table|Free to Play|Free-to-Play|Early Access)', re.I)
FIXY = {'callofdutyblackops6': 2024, 'callofdutymodernwarfare2': 2022, 'callofdutymodernwarfare3': 2023, 'callofdutyblackops7': 2025, 'astrobot': 2024,
        'callofdutyvanguard': 2021, 'callofdutyblackopscoldwar': 2020, 'eldenring': 2022, 'grandtheftauto5': 0}
PUBFIX = {'playstationpc': 'Sony Interactive Entertainment', 'sonyinteractive': 'Sony Interactive Entertainment', 'sonycomputer': 'Sony Interactive Entertainment',
          'activisionpublishing': 'Activision', 'microsoft': 'Xbox Game Studios', 'microsoftstudios': 'Xbox Game Studios', 'xbox': 'Xbox Game Studios'}
PUBNAME = {}
def pubname(p):
    p = strip_marks(p or '').strip()
    if not p or p == 'Unknown': return ''
    k = npub(p)
    if k in PUBFIX: return PUBFIX[k]
    if k in PUBNAME: return PUBNAME[k]
    q = re.sub(r',?\s*(Inc\.?|Ltd\.?|LLC|Co\.,? ?Ltd\.?|Corp\.?|Corporation|S\.L\.|S\.A\.|GmbH|AB|B\.V\.|Pty\.? Ltd\.?|Limited|K\.K\.|Publishing Inc\.?)$', '', p).strip(' ,')
    if q.isupper() and len(q) > 4: q = ' '.join(w if len(w) <= 3 else w.capitalize() for w in q.split())
    return q

def npub(p):
    p = strip_marks(p or '').lower()
    p = re.sub(r'[^a-z0-9 ]', ' ', p)
    p = re.sub(r'\b(inc|ltd|llc|co|corp|corporation|company|limited|sl|s l|sa|s a|gmbh|ab|bv|plc|pty|kk|s r l|srl|entertainment|games?|interactive|studios?|software|publishing|digital|international|america|europe|japan|of|the|and)\b', ' ', p)
    return re.sub(r'\s+', '', p)

BOUTIQUE = ['Limited Run Games','Strictly Limited Games','Super Rare Games','Red Art Games','Premium Edition Games','ININ Games','PixelHeart',
 'Clear River Games','Eastasiasoft','Aksys Games','XSEED Games','NIS America','Atlus','PQube','Merge Games','Numskull Games','Maximum Games',
 'Maximum Entertainment','Microids','Nacon','Bigben Interactive','Focus Entertainment','Focus Home Interactive','Kalypso Media','THQ Nordic','Deep Silver','Koch Media',
 'Fireshine Games','Perp Games','Wired Productions','Curve Games','Team17','Devolver Digital','Annapurna Interactive','Skybound Games','iam8bit','Fangamer',
 'Atari','Digital Eclipse','Spike Chunsoft','Idea Factory','Compile Heart','Marvelous','Natsume','Arc System Works','Koei Tecmo','Square Enix','Capcom',
 'Sega','Bandai Namco Entertainment','Konami','Nintendo','Sony Interactive Entertainment','Xbox Game Studios','Microsoft Studios','Bethesda Softworks',
 'Electronic Arts','EA Sports','Activision','Ubisoft','Warner Bros. Games','2K','Take-Two Interactive','Rockstar Games','CD Projekt','Level-5','Hamster Corporation',
 'Outright Games','GameMill Entertainment','Mindscape','Just For Games','Modus Games','Hound Picked Games','Funstock','Silver Lining Interactive','Dotemu',
 'Playstack','Raw Fury','Humble Games','Annapurna','Thunderful','Headup Games','Kepler Interactive','Nicalis','Yacht Club Games','Inti Creates','Kemco',
 'Rising Star Games','PM Studios','Mastiff','Aspyr','Nightdive Studios','505 Games','Milestone','Saber Interactive','Embracer','Plaion','Square Enix','Tecmo Koei',
 'Hello Games','Supergiant Games','Team Cherry','Mojang','Blizzard Entertainment','Epic Games','Gearbox','Codemasters','Frontier Developments','Paradox Interactive',
 'SNK','D3 Publisher','FuRyu','Gust','Falcom','Nihon Falcom','Cygames','Krafton','Nexon','NetEase','Tencent','Shift Up','Neowiz','Bloober Team','CI Games',
 'Remedy','Larian Studios','Owlcat Games','Daedalic Entertainment','Astragon','Giants Software','Focus','Kwalee','Tinybuild','Coffee Stain','Landfall']

def load_titledb():
    v = json.load(open(f'{SRC}/tdb/US.en.json')).values()
    out = {}
    for x in v:
        n = x.get('name'); i = x.get('id') or ''
        if not n or x.get('isDemo') or not i.endswith('000'): continue
        rd = str(x.get('releaseDate') or '')
        out.setdefault(norm(clean_title(n)), x | {'_rd': f'{rd[:4]}-{rd[4:6]}-{rd[6:8]}' if len(rd) == 8 else ''})
    return out

def main():
    R, vidx = load_vgc()
    # established publishers
    cnt = collections.Counter(npub(r['publisher']) for r in R if r['total_sales'])
    EST = {p for p, c in cnt.items() if c >= 3 and p} | {npub(p) for p in BOUTIQUE}
    EST.discard('')
    pc = collections.defaultdict(collections.Counter)
    for r in R:
        if r['publisher'] and r['publisher'] != 'Unknown': pc[npub(r['publisher'])][r['publisher']] += 1
    for k, c in pc.items(): PUBNAME[k] = c.most_common(1)[0][0]
    est = lambda p: npub(p) in EST

    TDB = load_titledb()
    XAT = json.load(open(f'{SRC}/xat/XboxTitleIDs.json'))
    xat_ok = []
    for x in XAT:
        if x.get('MediaItemType') not in ('Application', 'Xbox360Game', 'XboxArcadeGame') or x.get('MediaItemType') != 'Application': continue
        rd = (x.get('ReleaseDate') or '')[:10]
        if not rd or rd > TODAY or rd < '2013-01-01': continue
        n = clean_title(x.get('Name') or '')
        if not n or JUNK.search(n) or not est(x.get('PublisherName')): continue
        xat_ok.append({'t': n, 'p': strip_marks(x.get('PublisherName')), 'd': strip_marks(x.get('DeveloperName') or ''), 'rd': rd,
                       'g': map_genre((x.get('Genres') or [''])[0]), 'dev': x.get('Devices') or []})

    # cross-ref index of names (for PS store titles)
    xref = {}
    def addx(t, y=0, p='', d='', g=''):
        k = norm(t)
        if not k: return
        cur = xref.get(k)
        if not cur: xref[k] = {'t': t, 'y': y, 'p': p, 'd': d, 'g': g}
        else:
            if y and (not cur['y'] or y < cur['y']): cur['y'] = y
            for a, b in (('p', p), ('d', d), ('g', g)):
                if b and not cur[a]: cur[a] = b
    for r in R:
        if r['console'] in ('PS4', 'PS5', 'XOne', 'XS', 'NS', 'PC', 'WiiU', 'PS3', 'X360') and r['publisher'] not in ('Unknown',):
            addx(clean_title(r['title']), vyear(r), r['publisher'], r['developer'] if r['developer'] != 'Unknown' else '', map_genre(r['genre']) if r['genre'] != 'Misc' else '')
    for x in xat_ok: addx(x['t'], int(x['rd'][:4]), x['p'], x['d'], x['g'])
    for k, x in TDB.items():
        if est(x.get('publisher')) and x['_rd'] and x['_rd'] <= TODAY:
            addx(clean_title(x['name']), int(x['_rd'][:4]), strip_marks(x.get('publisher') or ''), strip_marks(x.get('developer') or ''), map_genre((x.get('category') or [''])[0]))

    plats = {}
    def put(key, t, y=0, p='', d='', g='', regs=('USA',), sales=0):
        t = clean_title(t)
        if not t or JUNK.search(t) or SKIPN.search(t): return
        p = pubname(p); d = pubname(d) if d else ''
        k = norm(t)
        if k in FIXY: y = FIXY[k] or y
        G = plats.setdefault(key, {})
        cur = G.get(k)
        if not cur:
            cur = G[k] = {'t': t, 'rel': collections.OrderedDict(), '_sales': 0}
        for rg in regs:
            if rg not in cur['rel']: cur['rel'][rg] = {'r': rg, 'rc': rc_of(rg), 's': ''}
        if y and 2000 < y <= 2026 and (not cur.get('y') or y < cur['y']): cur['y'] = y
        for a, b in (('p', p), ('d', d), ('g', g)):
            if b and not cur.get(a): cur[a] = b
        cur['_sales'] = max(cur['_sales'], sales)

    def vregs(r):
        L = []
        if r['na_sales']: L.append('USA')
        if r['pal_sales']: L.append('Europe')
        if r['jp_sales']: L.append('Japan')
        return L or ['USA']

    VMAP = {'NGage': 'ngage', 'WiiU': 'wiiu', 'PS4': 'ps4', 'XOne': 'xone', 'PS5': 'ps5', 'XS': 'xsx', 'NS': 'switch'}
    for r in R:
        key = VMAP.get(r['console'])
        if not key: continue
        sales = float(r['total_sales'] or 0)
        y = vyear(r)
        if key == 'ngage': pass
        elif key == 'wiiu':
            if not sales and not est(r['publisher']): continue
        elif not sales and (not y or not est(r['publisher'])): continue
        if y and str(y) > TODAY[:4]: continue
        put(key, r['title'], y, r['publisher'] if r['publisher'] != 'Unknown' else '', r['developer'] if r['developer'] != 'Unknown' else '',
            map_genre(r['genre']) if r['genre'] != 'Misc' else '', vregs(r), sales)

    # Xbox store catalog
    for x in xat_ok:
        y = int(x['rd'][:4])
        if 'XboxSeries' in x['dev'] and x['rd'] >= '2020-11-10':
            put('xsx', x['t'], y, x['p'], x['d'], x['g'], ('World',))
        if 'XboxOne' in x['dev'] and x['rd'] < '2024-01-01':
            put('xone', x['t'], y, x['p'], x['d'], x['g'], ('World',))

    # PlayStation store titles, cross-referenced
    REG = {'UP': 'USA', 'EP': 'Europe', 'JP': 'Japan', 'HP': 'Asia', 'IP': 'USA', 'UB': 'USA', 'EB': 'Europe', 'HB': 'Asia'}
    for key, f in (('ps5', 'PS5_Titles.tsv'), ('ps4', 'PS4_Titles.tsv')):
        con = collections.OrderedDict()
        for r in csv.DictReader(open(f'{SRC}/pst/{f}', encoding='utf-8'), delimiter='\t'):
            c = con.setdefault(r['conceptId'], {'names': [], 'regs': set(), 'sony': False})
            c['names'].append((r['region'], r['name']))
            if r['region'] in REG: c['regs'].add(REG[r['region']])
            if re.match(r'^(UP|EP|JP|HP|IP)9\d{3}$', r['publisherId'] or ''): c['sony'] = True
        for cid, c in con.items():
            nm = next((n for rg, n in c['names'] if rg == 'UP'), None) or next((n for rg, n in c['names'] if rg == 'EP'), None) or c['names'][0][1]
            t = clean_title(nm)
            if not t or JUNK.search(t) or re.search(r'Entitlement|\(Prod\)|^PS[45] |Ryders', t): continue
            x = xref.get(norm(t))
            regs = sorted(c['regs'], key=lambda s: ['USA', 'Europe', 'Japan', 'Asia'].index(s)) or ['USA']
            if x:
                if key == 'ps4' and (not x['y'] or x['y'] < 2021): continue
                put(key, x['t'], x['y'] if x['y'] >= 2020 else 0, x['p'], x['d'], x['g'], regs)
            elif c['sony'] and key == 'ps5':
                put(key, t, 0, 'Sony Interactive Entertainment', '', '', regs)

    for key, t, y, pb in (('ps5', 'Black Myth: Wukong', 2024, 'Game Science'), ('xsx', 'Black Myth: Wukong', 2025, 'Game Science'),
                          ('ps5', "Baldur's Gate 3", 2023, 'Larian Studios'), ('ps5', 'Death Stranding 2: On the Beach', 2025, 'Sony Interactive Entertainment')):
        put(key, t, y, pb, '', 'Action' if 'Wukong' in t else 'Role-playing (RPG)' if 'Baldur' in t else 'Action', ('USA', 'Europe', 'Japan'))
    # Switch: physical cart list, then newer titles from the store
    RG = {'USA': 'USA', 'EUR': 'Europe', 'JPN': 'Japan', 'KOR': 'Korea', 'CHT': 'Asia', 'ASI': 'Asia', 'AUS': 'Australia', 'UKV': 'UK'}
    for d in glob.glob(f'{SRC}/gdb/Switch/games/*'):
        t = open(f'{d}/title.txt', encoding='utf-8').read().strip()
        rg = RG.get(open(f'{d}/region.txt').read().strip(), 'USA')
        x = TDB.get(norm(clean_title(t)))
        y = int(x['_rd'][:4]) if x and x['_rd'] else 0
        put('switch', t, y, strip_marks(x.get('publisher') or '') if x else '', strip_marks(x.get('developer') or '') if x else '',
            map_genre((x.get('category') or [''])[0]) if x else '', (rg,))
        s = open(f'{d}/serial.txt').read().strip()
        g = plats['switch'].get(norm(clean_title(t)))
        if g and s and not g['rel'][rg]['s']: g['rel'][rg]['s'] = s
    S2ONLY = set()
    for line in open(f'{SRC}/switch2_wiki.txt', encoding='utf-8'):
        t = line.rstrip('\n').split('|')[1]
        if 'Switch 2 Edition' not in t and 'Switch 2' not in t: S2ONLY.add(norm(clean_title(t)))
    for k, x in TDB.items():
        if norm(clean_title(x.get('name') or '')) in S2ONLY: continue
        if not x['_rd'] or x['_rd'] < '2025-07-01' or x['_rd'] > TODAY: continue
        if 'Switch 2' in (x.get('name') or '') or not est(x.get('publisher')): continue
        put('switch', x['name'], int(x['_rd'][:4]), strip_marks(x.get('publisher') or ''), strip_marks(x.get('developer') or ''), map_genre((x.get('category') or [''])[0]), ('USA',))
    # Switch 2 (Wikipedia list, released titles)
    for line in open(f'{SRC}/switch2_wiki.txt', encoding='utf-8'):
        rd, t, p = line.rstrip('\n').split('|')
        if rd > TODAY: continue
        x = xref.get(norm(re.sub(r'\s*–\s*Nintendo Switch 2 Edition.*$', '', t)))
        put('switch2', t, int(rd[:4]), p, (x or {}).get('d', ''), (x or {}).get('g', ''), ('World',))

    os.makedirs(f'{SRC}/out/p', exist_ok=True)
    REPO = {'ngage': 'Nokia_-_N-Gage', 'wiiu': 'Nintendo_-_Wii_U', 'ps4': 'Sony_-_PlayStation_4', 'xone': 'Microsoft_-_Xbox_One', 'ps5': 'Sony_-_PlayStation_5',
            'xsx': 'Microsoft_-_Xbox_Series_X_S', 'switch': 'Nintendo_-_Nintendo_Switch', 'switch2': 'Nintendo_-_Nintendo_Switch_2'}
    for key, G in plats.items():
        L = sorted(G.values(), key=lambda g: (re.sub(r'^[^A-Za-z0-9]+', '', g['t']).lower(), g['t']))
        out = []
        for n, g in enumerate(L):
            rel = sorted(g['rel'].values(), key=lambda r: RC_ORDER[r['rc']])
            o = {'t': g['t'], 'rel': rel}
            for a in ('y', 'p', 'd', 'g'):
                if g.get(a): o[a] = g[a]
            o['_sales'] = g['_sales']
            o['i'] = f'{key}-{n+1}'
            out.append(o)
        print(key, len(out), 'y', sum(1 for o in out if 'y' in o), 'p', sum(1 for o in out if 'p' in o), 'g', sum(1 for o in out if 'g' in o))
        json.dump({'key': key, 'repo': REPO[key], 'games': out}, open(f'{SRC}/out/p/{key}.json', 'w'), ensure_ascii=False, separators=(',', ':'))

main()
