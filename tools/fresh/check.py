"""Catalogue freshness check: compares every market with its upstream sources and writes data/fresh.json.
What it finds goes to tools/fresh/pending/<market>.json for fill.py to add.
Usage: python3 tools/fresh/check.py [market ...]   (run from the repo root; work files in /home/claude/work/fresh)
Sources the workspace can reach (GitHub, Scryfall) are checked here. Web-only sources (maker announcements,
Wikipedia) are checked by Claude with web search, which writes the pending file by hand; this script then counts it."""
import sys, os, re, json, csv, io, subprocess, collections, datetime, time, urllib.request, urllib.parse, urllib.error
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
# Switch 2: Wikipedia's list of Switch 2 games (CC BY-SA), released titles we don't have
def _wclean(c):
    c = re.sub(r'\{\{\s*sort\s*\|[^|}]*\|(.*?)\}\}', r'\1', c, flags=re.I)
    c = re.sub(r'\{\{\s*nihongo[^|]*\|([^|}]*)[^}]*\}\}', r'\1', c, flags=re.I)
    c = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r'\1', c); c = re.sub(r'\{\{.*?\}\}', '', c)
    c = c.replace("''", '').strip(); c = re.sub(r'<br\s*/?>', ', ', c)
    return re.sub(r'<[^>]+>', '', c).strip()
def switch2_wiki():
    u = 'https://en.wikipedia.org/w/api.php?action=parse&page=List_of_Nintendo_Switch_2_games&prop=wikitext&format=json&formatversion=2'
    cache = os.path.join(W, 's2.json')
    if os.path.exists(cache) and datetime.date.fromtimestamp(os.path.getmtime(cache)).isoformat() == TODAY: raw = open(cache).read()
    else:
        for k in range(5):
            try: raw = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'CobraKind/0.1 (catalogue freshness check)'}), timeout=60).read().decode(); break
            except urllib.error.HTTPError as e:
                if e.code != 429 or k == 4: raise
                time.sleep(20 * (k + 1))
        open(cache, 'w').write(raw)
    t = json.loads(raw)['parse']['wikitext']
    t = re.sub(r'<ref[^>]*/>', '', t); t = re.sub(r'<ref.*?</ref>', '', t, flags=re.S)
    ours = {norm(g['t']) for g in jload(D('p', 'switch2.json'))['games']}; out = {}
    for r in t.split('\n|-'):
        cells = [_wclean(x) for x in re.split(r'\n\||\|\|', r) if x.strip()]
        if len(cells) < 4 or not cells[0]: continue
        try: d = datetime.datetime.strptime(cells[3], '%B %d, %Y').date().isoformat()
        except ValueError: continue
        if d > TODAY or norm(cells[0]) in ours or norm(cells[0]) in out: continue
        out[norm(cells[0])] = {'key': 'switch2', 'src': 'wiki', 't': cells[0], 'd': cells[1], 'p': cells[2], 'y': int(d[:4]), 'rd': d, 'rel': [{'r': 'World'}]}
    return list(out.values())
def modern():
    pl = [p for p in jload(D('platforms.json')) if p.get('mk') == 'modern']
    m = base('modern', name='Modern video games', unit='games', route='modern', items=sum(p['games'] for p in pl), cadence=7, fill='auto')
    m.setdefault('pulled', '2026-12-03')
    ps, psd = ps_store(m)
    x = clone('jnetu/XboxAllTitle'); xd = head_date(x)
    t = clone('blawar/titledb'); td = head_date(t)
    web = switch2_wiki()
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
                      {'n': 'Switch 2: Wikipedia list of Switch 2 games', 'kind': 'auto', 'upstream': TODAY, 'found': len(web)},
                      {'n': 'Xbox title list (jnetu/XboxAllTitle)', 'kind': 'auto', 'upstream': xd, 'stale': True, 'est': est_x},
                      {'n': 'Switch title database (blawar/titledb)', 'kind': 'auto', 'upstream': td, 'stale': True, 'est': est_s},
                      {'n': '3DS, Vita and Wii U', 'kind': 'closed'}],
             gap=len(items), est=est_x + est_s, newest=TODAY[:7],
             status='gap' if items else ('stale' if est_x + est_s else 'current'),
             note=f'The Xbox list stopped updating on {nice(xd)} and the Switch list on {nice(td)}: about {est_x} Xbox and {est_s} Switch releases since then need another source. TheGamesDB has none of them yet; IGDB would (needs a Twitch developer key).')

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
VT = {'car': [], 'truck': ['Pickup'], 'multipurpose passenger vehicle (mpv)': []}
def vpic(make, year, vt):
    u = f'https://vpic.nhtsa.dot.gov/api/vehicles/GetModelsForMakeYear/make/{urllib.parse.quote(make)}/modelyear/{year}/vehicletype/{urllib.parse.quote(vt)}?format=json'
    for t in range(3):
        try: return [r['Model_Name'].strip() for r in json.load(urllib.request.urlopen(u, timeout=60))['Results'] if r['Make_Name'].lower() == make.lower()]
        except Exception: time.sleep(2 + 3 * t)
    return []
HEAVY = re.compile(r'^(Freightliner|International|Western Star|Peterbilt|Kenworth|Mack|Hino|Isuzu Commercial)$')
SKIPMD = re.compile(r"(cab over|cab behind|w/f7|semi|xcient|brightdrop|^rcv$|^edv$|platform truck|chassis|^'?\d+$)", re.I)
def cars():
    C = jload(D('cars.json')); ny = max(r[1] for e in C for r in e['y'])
    makes = sorted({e['mk'] for e in C})
    years = list(range(2025, int(TODAY[:4]) + 2))
    rawp = os.path.join(W, 'vpic.json'); raw = jload(rawp) if os.path.exists(rawp) and jload(rawp).get('d') == TODAY else None
    if not raw:
        raw = {'d': TODAY, 'r': {}}
        for mk in makes:
            for y in years:
                L = set()
                for vt in ('car', 'truck', 'multipurpose passenger vehicle (mpv)'):
                    L |= {(m, vt) for m in vpic(mk, y, vt)}; time.sleep(.15)
                raw['r'][f'{mk}|{y}'] = sorted(L)
        json.dump(raw, open(rawp, 'w'))
    bym = collections.defaultdict(list)
    for e in C: bym[e['mk']].append(e)
    ext = collections.defaultdict(set); new = {}
    for ky, L in raw['r'].items():
        mk, y = ky.split('|'); y = int(y)
        for md, vt in L:
            n = norm(md)
            if not n: continue
            hit = [e for e in bym[mk] if norm(e['md']) == n] or [e for e in bym[mk] if len(n) >= 2 and norm(e['md']).startswith(n) and e['y'][-1][1] >= 2024]
            if hit:
                for e in hit: ext[e['s']].add(y)
                continue
            related = any(len(n) >= 3 and (norm(e['md']).startswith(n) or n.startswith(norm(e['md']))) for e in bym[mk])
            trim = mk == 'BMW' and re.fullmatch(r'[a-z]{0,2}\d{2,3}[a-z]?', n)
            if related or trim or HEAVY.match(mk) or SKIPMD.search(md) or (mk == 'Volvo' and n in ('vs', 'vt', 'vnl', 'vnr', 'vhd', 'vah')): continue
            x = new.setdefault((mk, n), {'mk': mk, 'md': md, 'years': set(), 'bs': set()}); x['years'].add(y)
            if vt == 'truck': x['bs'].add('Pickup')
    last = {e['s']: e['y'][-1][1] for e in C}
    extend = {s: sorted(v) for s, v in ext.items() if max(v) > last[s]}
    newl = [{'mk': n['mk'], 'md': n['md'], 'years': sorted(n['years']), 'bs': sorted(n['bs'])} for n in new.values()]
    pend_save('cars', {'checked': TODAY, 'extend': extend, 'items': newl})
    gap = len(extend) + len(newl)
    base('cars', name='Cars and trucks', unit='models', route='cars', items=len(C), cadence=90, fill='auto', newest=str(ny),
         sources=[{'n': 'NHTSA vehicle model list (vPIC, US government)', 'kind': 'auto', 'upstream': TODAY, 'found': gap, 'note': f'model years {years[0]} to {years[-1]}; heavy trucks and trim names left out'},
                  {'n': 'US car models data (GitHub, CC BY 4.0)', 'kind': 'closed', 'note': 'the original list; it stops at model year 2024 for most models'}],
         gap=gap, est=0, status='gap' if gap else 'current',
         note=f'{len(extend)} models we list are still sold in later model years, and {len(newl)} models are new to us. Model years run a year ahead: {int(TODAY[:4]) + 1} cars are on sale now.')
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
             note=f'The list stops in January 2021. At the 2017 to 2019 pace in our own data that is about {est:,} items missing; Funko itself releases far more. hobbyDB and the Funko wiki block automated access, and funko.com\'s terms need checking, so new items come only from members until a licence (hobbyDB or Funko) is in place.')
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
