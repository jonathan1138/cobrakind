"""Catalogue freshness check: compares every market with its upstream sources and writes data/fresh.json.
What it finds goes to tools/fresh/pending/<market>.json for fill.py to add.
Usage: python3 tools/fresh/check.py [market ...]   (run from the repo root; work files in /home/claude/work/fresh)
Sources the workspace can reach (GitHub, Scryfall) are checked here. Web-only sources (maker announcements,
Wikipedia) are checked by Claude with web search, which writes the pending file by hand; this script then counts it."""
import sys, os, re, json, csv, io, subprocess, collections, datetime, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

W = '/home/claude/work/fresh'; os.makedirs(W, exist_ok=True)
PEND = os.path.join(ROOT, 'tools', 'fresh', 'pending'); os.makedirs(PEND, exist_ok=True)
def pend_load(k):
    p = os.path.join(PEND, k + '.json'); return jload(p) if os.path.exists(p) else None
def pend_save(k, v):
    json.dump(v, open(os.path.join(PEND, k + '.json'), 'w'), ensure_ascii=False, indent=1)
def git(repo, *a):
    return subprocess.run(['git', '-C', os.path.join(W, repo), *a], capture_output=True, text=True).stdout
def clone(r, since=None):
    d = os.path.join(W, r.split('/')[1])
    if not os.path.isdir(d):
        subprocess.run(['git', 'clone', '-q', '--filter=blob:none', '--no-checkout'] + (['--shallow-since=' + since] if since else ['--depth', '1']) + [f'https://github.com/{r}', d], check=True)
    else:
        subprocess.run(['git', '-C', d, 'fetch', '-q'] + (['--shallow-since=' + since] if since else ['--depth', '1']), check=False)
        subprocess.run(['git', '-C', d, 'reset', '-q', '--soft', 'FETCH_HEAD'], check=False)
    return d.split('/')[-1]
def head_date(repo):
    return git(repo, 'log', '-1', '--format=%cd', '--date=short').strip()
nice = lambda d: datetime.date.fromisoformat(d).strftime('%b %-d, %Y')
months = lambda a, b: max(0, (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days / 30.44)
F = fresh(); MK = F['markets']

def base(key, **kw):
    m = MK.setdefault(key, {}); m.update(kw); m['checked'] = TODAY; return m

# ---------- retro video games: a closed era ----------
def retro():
    pl = [p for p in jload(D('platforms.json')) if p.get('mk') == 'retro']
    r = clone('libretro/libretro-database')
    base('retro', name='Retro video games', unit='games', route='games', items=sum(p['games'] for p in pl), newest='2020', cadence=365, fill='auto',
         sources=[{'n': 'Redump and No-Intro lists (libretro database)', 'kind': 'auto', 'upstream': head_date(r)}],
         gap=0, est=0, status='current', pulled=MK.get('retro', {}).get('pulled', '2026-12-03'), note='Closed era: new entries are rare finds (prototypes, unreleased games). Members add them; a yearly check is enough.')

# ---------- modern video games ----------
PSREG = {'UP': 'USA', 'EP': 'Europe', 'JP': 'Japan', 'HP': 'Asia', 'IP': 'World', 'UB': 'USA', 'EB': 'Europe', 'JB': 'Japan', 'HB': 'Asia'}
JUNK = re.compile(r'\b(demo|trial|beta|bundle|season pass|soundtrack|art ?book|upgrade|theme|avatar|dlc|expansion|add-?on|costume|wallpaper|pre-?order|test|entitlement|'
                  r'playtest|server|companion|credits|currency|coins|pack|edition upgrade|ps vr2? content)\b|^arcade archives|^aca neogeo|^console archives', re.I)
def ps_store(m):
    st = m.setdefault('state', {}); since = st.get('ps_commit', '73e6bd1')
    r = clone('andshrew/PlayStation-Titles', since='2026-11-25')
    head = git(r, 'rev-parse', '--short', 'HEAD').strip(); cands = []
    for key, f in (('ps5', 'PS5_Titles.tsv'), ('ps4', 'PS4_Titles.tsv')):
        rows = lambda c: list(csv.DictReader(io.StringIO(git(r, 'show', f'{c}:{f}')), delimiter='\t'))
        old, new = rows(since), rows('HEAD')
        G = jload(D('p', key + '.json'))['games']; ours = {norm(g['t']): g for g in G}
        pubmap = collections.defaultdict(collections.Counter)
        for x in old:
            g = ours.get(norm(x['name']))
            if g and g.get('p') and x['publisherId']: pubmap[x['publisherId']][g['p']] += 1
        seen = {x['titleId'] for x in old}; got = {}
        for x in new:
            if x['titleId'] in seen or JUNK.search(x['name'] or '') or not x['publisherId']: continue
            pid = x['publisherId']; sony = re.match(r'^(UP|EP|JP|HP|IP)9\d{3}$', pid)
            pc = pubmap.get(pid); top = pc.most_common(1)[0] if pc else None
            known = top and top[1] >= 2 and top[1] >= .6 * sum(pc.values())
            if not known and not sony: continue
            n = norm(x['name'])
            if n in ours: continue
            e = got.setdefault(n, {'t': re.sub(r'\s+(PS4 & PS5|PS5 & PS4|PS4|PS5)$', '', x['name'].strip()), 'y': int(TODAY[:4]), 'p': (top[0] if not top[0].startswith('Sony') or sony else '') if known else 'Sony Interactive Entertainment', 'rel': []})
            reg = PSREG.get(x['region'], 'World')
            if all(q['r'] != reg for q in e['rel']): e['rel'].append({'r': reg})
        cands += [dict(e, key=key) for e in got.values()]
    st['ps_head'] = head
    return cands, head_date(r)
def modern():
    pl = [p for p in jload(D('platforms.json')) if p.get('mk') == 'modern']
    m = base('modern', name='Modern video games', unit='games', route='modern', items=sum(p['games'] for p in pl), cadence=7, fill='auto')
    m.setdefault('pulled', '2026-12-03')
    ps, psd = ps_store(m)
    x = clone('jnetu/XboxAllTitle'); xd = head_date(x)
    t = clone('blawar/titledb'); td = head_date(t)
    p = pend_load('modern') or {'items': []}
    web = [i for i in p['items'] if i.get('src') == 'web']
    wp = {norm(i['t']): i for i in web}
    for i in ps:
        w = wp.get(norm(i['t']))
        if w and not i.get('p'): i['p'] = w['p']; i['d'] = w.get('d', '')
        if not i.get('p'): i.pop('p', None)
    items = web + ps
    pend_save('modern', {'checked': TODAY, 'items': items})
    # releases per month on the consoles whose list has gone stale upstream (2025 counts in our data)
    rate = lambda k: sum(1 for g in jload(D('p', k + '.json'))['games'] if g.get('y') == 2025) / 12
    est_x = round((rate('xsx') + rate('xone')) * months(xd, TODAY)); est_s = round(rate('switch') * months(td, TODAY))
    m.update(sources=[{'n': 'PlayStation Store title list (andshrew/PlayStation-Titles)', 'kind': 'auto', 'upstream': psd, 'found': len(ps)},
                      {'n': 'Switch 2: Wikipedia list of Switch 2 games', 'kind': 'web', 'upstream': TODAY, 'found': len(web)},
                      {'n': 'Xbox title list (jnetu/XboxAllTitle)', 'kind': 'auto', 'upstream': xd, 'stale': True, 'est': est_x},
                      {'n': 'Switch title database (blawar/titledb)', 'kind': 'auto', 'upstream': td, 'stale': True, 'est': est_s},
                      {'n': '3DS, Vita and Wii U', 'kind': 'closed'}],
             gap=len(items), est=est_x + est_s, newest=TODAY[:7],
             status='gap' if items else ('stale' if est_x + est_s else 'current'),
             note=f'The Xbox list stopped updating on {nice(xd)} and the Switch list on {nice(td)}: about {est_x} Xbox and {est_s} Switch releases since then need another source (retail lists or the stores).')

# ---------- pinball ----------
def pinball():
    PB = jload(D('pinball.json')); M = jload(D('pinball_meta.json'))
    p = pend_load('pinball') or {'items': [], 'editions': {}}
    n = len(p['items']) + sum(len(v) for v in p.get('editions', {}).values())
    base('pinball', name='Pinball', unit='machines', route='pinball', items=len(PB), cadence=30, fill='web',
         newest=max(f"{m.get('y', 0)}-{m.get('mo', 1):02d}" for m in PB if m.get('y') and f"{m['y']}-{m.get('mo', 1):02d}" <= TODAY[:7]),
         sources=[{'n': 'Internet Pinball Database snapshot', 'kind': 'none', 'upstream': M['refreshed'][:10], 'note': 'ipdb.org is not reachable from here'},
                  {'n': 'Maker announcements (Stern, Jersey Jack, Spooky and others) via web search', 'kind': 'web', 'upstream': p.get('checked', TODAY), 'found': n}],
         gap=n, est=0, status='gap' if n else 'current',
         note='New machines are announced a few times a month across all makers. Machines Cobra Kind adds carry "not yet in IPDB" until IPDB lists them.')
    MK['pinball'].setdefault('pulled', M.get('addedThrough', '2026-11') + '-30')

# ---------- Pokémon cards ----------
def pokemon():
    P = jload(D('pokemon.json')); ours = {norm(s[1]) for s in P['sets']}
    r = clone('tcgdex/cards-database')
    ser = [l for l in git(r, 'ls-tree', '--name-only', 'HEAD:data').split('\n') if l.endswith('.ts')]
    latest = sorted(ser, key=lambda s: s)[-1]
    newest = max(s[3] for s in P['sets'])
    files = [l for l in git(r, 'ls-tree', '--name-only', 'HEAD:data/Mega Evolution').split('\n') if l.endswith('.ts')]
    new = []
    for f in files:
        t = git(r, 'show', f'HEAD:data/Mega Evolution/{f}')
        nm = re.search(r"en:\s*['\"](.+?)['\"]", t); d = re.search(r"releaseDate:\s*(?:\{[^}]*en:\s*)?['\"]([\d-]+)", t)
        if nm and d and d.group(1) > newest and norm(nm.group(1)) not in ours: new.append({'t': nm.group(1), 'd': d.group(1)})
    pend_save('pokemon', {'checked': TODAY, 'items': new})
    base('pokemon', name='Pokémon cards', unit='cards', route='pokemon', items=len(P['cards']), cadence=14, fill='auto', newest=newest,
         sources=[{'n': 'TCGdex card database (GitHub)', 'kind': 'auto', 'upstream': head_date(r), 'found': len(new)},
                  {'n': 'PokemonTCG/pokemon-tcg-data', 'kind': 'closed', 'note': 'frozen; the pokemontcg.io API closes Mar 1, 2027'}],
         gap=len(new), est=0, status='gap' if new else 'current', note='English sets come out about every two months, with promos in between.')
    MK['pokemon'].setdefault('pulled', '2026-12-07')

# ---------- Magic cards ----------
def magic():
    S = jload(D('mtg', 'sets.json'))['sets']; ours = {s[0] for s in S}
    req = urllib.request.Request('https://api.scryfall.com/sets', headers={'User-Agent': 'CobraKind/0.1', 'Accept': 'application/json'})
    up = json.load(urllib.request.urlopen(req, timeout=60))['data']
    new = [{'t': s['name'], 'code': s['code'], 'd': s.get('released_at', ''), 'n': s['card_count']} for s in up if not s.get('digital') and s['code'] not in ours and s['card_count'] > 0]
    pend_save('magic', {'checked': TODAY, 'items': new})
    names = jload(D('mtg', 'names.json'))
    base('magic', name='Magic: The Gathering cards', unit='cards', route='mtg', items=sum(s[4] for s in S), cadence=7, fill='auto',
         newest=max(s[3] for s in S if s[3] <= TODAY),
         sources=[{'n': 'Scryfall sets and cards', 'kind': 'auto', 'upstream': TODAY, 'found': len(new)}],
         gap=len(new), est=0, status='gap' if new else 'current', note='Scryfall adds preview cards for coming sets every week; prices change daily.')
    MK['magic'].setdefault('pulled', '2026-12-07')

# ---------- cars ----------
def cars():
    C = jload(D('cars.json')); ny = max(r[1] for e in C for r in e['y'])
    r = clone('abhionlyone/us-car-models-data')
    ys = sorted(int(f[:4]) for f in git(r, 'ls-tree', '--name-only', 'HEAD').split('\n') if re.match(r'\d{4}\.csv$', f))
    newer = [y for y in ys if y > ny]
    base('cars', name='Cars and trucks', unit='models', route='cars', items=len(C), cadence=90, fill='auto', newest=str(ny),
         sources=[{'n': 'US car models data (GitHub, CC BY 4.0)', 'kind': 'auto', 'upstream': head_date(r), 'found': len(newer), 'note': f'latest model year in the source: {ys[-1]}'}],
         gap=len(newer), est=0, status='gap' if newer else ('stale' if int(TODAY[:4]) + 1 > ys[-1] else 'current'),
         note=f'Model year {int(TODAY[:4]) + 1} cars are on sale, but the source stops at {ys[-1]} (last updated {nice(head_date(r))}). New model years need another source.')
    MK['cars'].setdefault('pulled', '2026-12-01')

# ---------- Funko ----------
def funko():
    for key, f, name, route in (('funko', 'funko.json', 'Funko Pop! Vinyl', 'funko'), ('funko_more', 'funko_more.json', 'Other Funko lines', 'funko-lines')):
        L = jload(D(f)); yc = collections.Counter(m.get('y') or 0 for m in L)
        rate = sum(yc[y] for y in (2017, 2018, 2019)) / 36
        est = round(rate * months('2021-01-31', TODAY))
        base(key, name=name, unit='items', route=route, items=len(L), cadence=7, fill='none', newest='2021-01',
             sources=[{'n': 'Open Funko Pop database (kennymkchan, GitHub)', 'kind': 'none', 'upstream': '2021-01-31', 'note': 'last updated January 2021; the repo is no longer online'},
                      {'n': 'Funko fandom wiki (Star Wars line)', 'kind': 'none', 'note': 'funko.fandom.com is not reachable from here'}],
             gap=0, est=est, status='nosource',
             note=f'The list stops in January 2021. At the 2017 to 2019 pace in our own data that is about {est:,} items missing; Funko itself releases far more. New items come only from members until a licensed feed (hobbyDB, Funko) or an allowed source is set up.')
        MK[key].setdefault('pulled', '2021-01-31')

ALL = {'retro': retro, 'modern': modern, 'pinball': pinball, 'pokemon': pokemon, 'magic': magic, 'cars': cars, 'funko': funko}
for k in (sys.argv[1:] or ALL):
    try: ALL[k](); print(k, 'ok')
    except Exception as e: print(k, 'FAILED', e)
F['checked'] = TODAY
ORDER = ['retro', 'modern', 'pinball', 'pokemon', 'magic', 'cars', 'funko', 'funko_more']
F['markets'] = {k: MK[k] for k in ORDER if k in MK}
json.dump(F, open(FRESH, 'w'), ensure_ascii=False, indent=1)
for k, m in F['markets'].items(): print(f"{k:11} {m['status']:9} gap {m.get('gap', 0):5}  est {m.get('est', 0):6}  {m['items']:7} {m['unit']}")
