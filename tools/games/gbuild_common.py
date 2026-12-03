import re, json, csv, os, unicodedata, collections

SRC = '/home/claude/src'
SITE = '/home/claude/cobrakind/data'

def strip_marks(s):
    s = re.sub('[\u2122\u00ae\u00a9]', '', s or '').replace('\xa0', ' ')
    return s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').strip()

def norm(t):
    t = strip_marks(t)
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    t = t.replace('&', ' and ')
    t = re.sub(r'^the\s+', '', t)
    t = re.sub(r',\s*the\b', '', t)
    t = re.sub(r'\s\(\d{4}\)$', '', t)
    t = re.sub(r'\b(x{0,1})(ix|iv|v?i{0,3})\b', lambda m: str({'i':1,'ii':2,'iii':3,'iv':4,'v':5,'vi':6,'vii':7,'viii':8,'ix':9,'x':10,'xi':11,'xii':12,'xiii':13}.get(m.group(0),m.group(0))) if m.group(0) else '', t)
    t = re.sub(r'[^a-z0-9]+', '', t)
    return t

REGION_WORDS = {'USA','Europe','Japan','World','Asia','Korea','Australia','Germany','France','Italy','Spain','UK','United Kingdom',
 'Canada','Brazil','Netherlands','Russia','Sweden','Denmark','Norway','Finland','Scandinavia','Portugal','China','Taiwan','Hong Kong',
 'Greece','Poland','Belgium','Austria','Switzerland','Ireland','Israel','India','Mexico','Argentina','Latin America','New Zealand',
 'Turkey','South Africa','Czech','Hungary','Croatia','Singapore','Thailand','Indonesia','Philippines','Malaysia','Unknown','Chile','Colombia','Peru','UAE','Saudi Arabia'}
PAL = {'Europe','Australia','Germany','France','Italy','Spain','UK','United Kingdom','Brazil','Netherlands','Russia','Sweden','Denmark',
 'Norway','Finland','Scandinavia','Portugal','Greece','Poland','Belgium','Austria','Switzerland','Ireland','New Zealand','Turkey',
 'South Africa','Czech','Hungary','Croatia','Mexico','Argentina','Latin America','Chile','Colombia','Peru'}
ASIA = {'Asia','Korea','China','Taiwan','Hong Kong','Singapore','Thailand','Indonesia','Philippines','Malaysia'}

def rc_of(reg):
    L = [x.strip() for x in reg.split(',')]
    if any(x in ('USA','World','Canada') for x in L): return 'NA'
    if L and L[0] in PAL: return 'PAL'
    if L and L[0] == 'Japan': return 'JP'
    if L and L[0] in ASIA: return 'ASIA'
    if any(x in PAL for x in L): return 'PAL'
    if 'Japan' in L: return 'JP'
    if any(x in ASIA for x in L): return 'ASIA'
    return 'OTHER'

RC_ORDER = {'NA':0,'PAL':1,'JP':2,'ASIA':3,'OTHER':4}

SKIP_TAG = re.compile(r'^(Unl|Proto.*|Beta.*|Demo.*|Trade Demo|Taikenban.*|Kiosk.*|Wi-Fi Kiosk|DS Broadcast|DS Download Station.*|Aftermarket|'
    r'Virtual Console|Wii U Virtual Console|Switch Online|GBA Jam.*|Sample|Promo|Pirate|Video|Save Data|Program|Test.*|Preview|Debug|Hack|'
    r'Tentoumushi.*|Shokai Taikenban|Sega Channel|Competition Cart.*|Enhancement Chip|SDK Build|Update|DLC|Patch|Not for Resale|'
    r'Arcade|e-Reader|Download Play|Homebrew|Rev .*Kiosk|.*Demo.*|.*Taikenban.*|.*Trial.*|Event|Multiboot|Store Demo|Jitsuen.*|Kiosk Demo)$', re.I)
LANG = re.compile(r'^([A-Z][a-z](-[A-Za-z]+)?)(,[A-Z][a-z](-[A-Za-z]+)?)*$')
VER = re.compile(r'^(Rev \S+|v\d[\d.]*\S*|Version \S+)$', re.I)
DISC = re.compile(r'^Disc (\d+)', re.I)

def the_front(t):
    m = re.match(r'^(.*?), (The|A|An)(\s-\s.*|:\s.*)?$', t)
    if m:
        return f"{m.group(2)} {m.group(1)}{m.group(3) or ''}"
    return t

def parse_name(name):
    """returns (title, region, disc, skip)"""
    m = re.match(r'^(.*?)((\s*\([^)]*\))*)\s*(\[.*)?$', name)
    base = m.group(1).strip()
    tags = re.findall(r'\(([^)]*)\)', name[len(m.group(1)):])
    region = None; disc = 1; skip = False
    for t in tags:
        parts = [x.strip() for x in t.split(',')]
        if region is None and parts and all(x in REGION_WORDS for x in parts):
            region = t; continue
        if LANG.match(t) or VER.match(t): continue
        dm = DISC.match(t)
        if dm: disc = int(dm.group(1)); continue
        if SKIP_TAG.match(t): skip = True
    return the_front(base), region or 'Unknown', disc, skip

def parse_dat(path):
    txt = open(path, encoding='utf-8', errors='replace').read()
    out = []
    for blk in re.finditer(r'^game \((.*?)^\)', txt, re.S | re.M):
        b = blk.group(1)
        nm = re.search(r'^\s*name "(.*)"', b, re.M)
        cm = re.search(r'^\s*comment "(.*)"', b, re.M)
        sr = re.search(r'serial "([^"]*)"', b)
        crc = re.search(r'crc ([0-9A-Fa-f]{8})', b)
        fields = dict(re.findall(r'^\s*(\w+) "(.*)"', b, re.M))
        out.append({'name': (nm or cm).group(1) if (nm or cm) else '', 'serial': sr.group(1) if sr else '',
                    'crc': crc.group(1).upper() if crc else '', 'f': fields})
    return out

GENRES_TARGET = None
def map_genre(g):
    if not g: return ''
    g = g.strip().rstrip('.').strip()
    l = g.lower()
    table = [
        (r'^(role.?playing|rpg|mmo|action rpg|role playing|jrpg)', 'Role-playing (RPG)'),
        (r'beat.?em', "Beat'em Up"), (r"shoot.?em", "Shoot'em Up"),
        (r'(first|third) person shooter|^shooter|^fps|^tps', 'Shooter'),
        (r'^platform', 'Platform'), (r'^(racing|driving|racing & flying)', 'Racing'),
        (r'^fighting', 'Fighting'), (r'^puzzle', 'Puzzle'), (r'^sports?$|^sports', 'Sports'),
        (r'^strategy', 'Strategy'), (r'^(simulation|sandbox)', 'Simulation'),
        (r'^(music|rhythm)', 'Music / Dancing'), (r'^(party|family|casual)', 'Casual Game'),
        (r'^(board|card & board)', 'Board'), (r'^card', 'Card'), (r'^(educat|education)', 'Educational'),
        (r'^casino', 'Casino'), (r'^pinball', 'Pinball'), (r'^compilation', 'Compilation'), (r'^quiz|trivia', 'Quiz'),
        (r'^(visual novel|adventure|survival horror|horror)', 'Adventure'),
        (r'^(action|action-adventure|action & adventure)', 'Action'),
        (r'^(hunting|fishing)', 'Hunting and Fishing'),
    ]
    for pat, v in table:
        if re.search(pat, l): return v
    return ''

def load_vgc():
    R = list(csv.DictReader(open(f'{SRC}/vgc/vgc.csv', encoding='utf-8', errors='replace')))
    idx = collections.defaultdict(dict)
    for r in R:
        k = norm(r['title'])
        if not k: continue
        cur = idx[r['console']].get(k)
        if cur is None or (r['total_sales'] and not cur['total_sales']):
            idx[r['console']][k] = r
    return R, idx

def vyear(r):
    d = (r.get('release_date') or '')[:4]
    return int(d) if d.isdigit() and 1970 < int(d) < 2030 else 0

RETRO_JUNK = re.compile(r'(Action Replay|GameShark|Game Shark|Code ?Breaker|Max Drive|Xploder|Demo Disc|Demo Disk|Magazine|Update Disc|Download Station|'
    r'Interactive Multi-Game|Jampack|Kiosk|Sampler|Bonus Disc|Preview Disc|Trial Disc|Taikenban|Movie Disc|Utility Disc|Network Adaptor|Startup Disc|'
    r'Memory Card|Channel Installer|System Menu|Disc Channel|Test Disc|Promo Disc|Press Disc|Making of|Trailer Disc|PSX Update)', re.I)
