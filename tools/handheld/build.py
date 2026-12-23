# (JD, Dec 22) Handheld electronic games market: build data/handheld.json from MAME's handheld driver source.
# Usage: python3 build.py <mame>/src/mame/handheld <MAME_SupportFiles>/catver.ini/catver.ini [out.json]
# Keeps games only (catver "Electronic Game", LCD / pocket games, electronic board games, LCD game watches and a few
# uncategorised games). Virtual pets, toy gadgets, child computers and learning toys are written to
# handheld_other.json for a later "Electronic toys & digital pets" market. Calculators, smartwatches, cartridge
# consoles and modern N-in-1 plug-and-plays are left out.
#
# data/handheld.json  {v, src, m:[makers], s:[series], g:[genres], r:[rows]}
# row: [set, title, maker#, year, yearText, form, display, genre#, series#|-1, model, flags, fullTitle, parentSet, aka]
#   form 0 handheld, 1 tabletop, 2 game watch;  display 'LCD' | 'VFD' | 'LED' | '' (lamps, mechanical, unknown)
#   flags 1 prototype, 2 not yet working in MAME
import re, glob, json, sys, collections, os

HH, CATVER = sys.argv[1], sys.argv[2]
OUT = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../data/handheld.json')

cat = {}
sec = None
for l in open(CATVER, encoding='utf-8-sig', errors='replace'):
    l = l.strip()
    if l.startswith('[') and l.endswith(']'):
        sec = l[1:-1]; continue
    if sec == 'Category' and '=' in l and not l.startswith(';'):
        k, v = l.split('=', 1); cat[k] = v

GAMES = {'Handheld / Electronic Game', 'Handheld / Electronic LCD Game', 'Handheld / Pocket Electronic Game',
         'Misc. / Electronic Board Game', 'Watch / LCD Game', 'Tabletop / Misc.'}
OTHER = {'Handheld / Virtual Pet Toy', 'Handheld / Toy Gadget', 'Handheld / Child Computer', 'Handheld / Dedicated Game',
         'Calculator / Math Game Learning', 'Computer / Child Computer'}
GAME_IDS = {'supkubik', 'rocoball'}                      # uncategorised in catver, but games
PET_IDS = {'digimon', 'digimonv2', 'digimonv3', 'venusdm', 'tamasmrt', 'tamasmrta', 'teriermn', 'chiikawa', 'smkfrnd',
           'kenshino', 'pixlstar', 'l2lelmo', 'mylifei4', 'mathmarv', 'digicolr'}
SKIP_FILES = {'hh_mediatek_mt6260a.cpp'}

SYST = re.compile(r'^\s*(?:SYST|CONS|COMP)\(\s*([\d?]{4})\s*,\s*(\w+)\s*,\s*(\w+)\s*,[^"\n]*"([^"]*)"\s*,\s*"([^"]*)"\s*,\s*([^)\n]*)\)', re.M)
BLOCK = re.compile(r'/\*{20,}(.*?)\*{20,}/', re.S)

rows, other = [], []
for f in sorted(glob.glob(os.path.join(HH, '*.cpp'))):
    fn = os.path.basename(f)
    if fn in SKIP_FILES:
        continue
    s = open(f, encoding='utf-8', errors='replace').read()
    blocks = [(m.end(), m.group(1)) for m in BLOCK.finditer(s)]

    def note(name):
        # the comment block just above the game's own class / config / input ports
        for pat in (r'class\s+%s_state\b' % name, r'void\s+%s_state::%s\s*\(' % (name, name), r'INPUT_PORTS_START\(\s*%s\s*\)' % name,
                    r'ROM_START\(\s*%s\s*\)' % name):
            m = re.search(pat, s)
            if m:
                prev = [b for b in blocks if b[0] <= m.start()]
                if prev:
                    return prev[-1][1]
        return ''
    for m in SYST.finditer(s):
        yr, name, parent, co, title, flags = m.groups()
        c = cat.get(name, '?')
        kind = 'game' if (c in GAMES or name in GAME_IDS) and name not in PET_IDS else ('other' if c in OTHER or name in PET_IDS else None)
        if not kind:
            continue
        rows.append(dict(kind=kind, file=fn, y=yr, k=name, par='' if parent == '0' else parent, co=co, full=title,
                         fl=flags, c=c, note=note(name) or (note(parent) if parent != '0' else '')))

# ---- clean up each row
def base(t):
    t = re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)\s*$', '', t)        # drop the trailing (Tiger) / (COP420 version) part
    return re.sub(r'\s+', ' ', t).strip()

MAKER_FIX = {'bootleg (Elektronika)': 'Elektronika', 'Mattel Electronics': 'Mattel Electronics', 'Tiger Electronics': 'Tiger Electronics'}
def maker(co):
    co = MAKER_FIX.get(co, co)
    m = re.match(r'bootleg \((.+)\)$', co)
    if m:
        return m.group(1).strip()
    co = re.sub(r'\s*\(.*?\)', '', co).strip()
    return co or 'Unknown'

def display(n):
    t = n.lower()
    if re.search(r'\blcd\b', t): return 'LCD'
    if re.search(r'\bvfd\b', t): return 'VFD'
    if re.search(r'\bleds?\b|led display|led matrix|7seg', t): return 'LED'
    return ''

MINI_ARCADE = {'cpacman', 'cmspacmn', 'cdkong', 'cgalaxn', 'cfrogger', 'czaxxon', 'cbtime'}   # Coleco Mini-Arcade tabletops
def form(r):
    if r['k'] in MINI_ARCADE or r['par'] in MINI_ARCADE:
        return 1
    t = (r['note'] + ' ' + r['full']).lower()
    if r['c'] == 'Watch / LCD Game' or re.search(r'\bwatch\b(?! *:)', r['full'].lower()) and 'game & watch' not in r['full'].lower():
        return 2
    if re.search(r'tabletop|table-top|table top', t):
        return 1
    return 0

def model(n):
    m = re.search(r'\(model ([^)]+)\)', n)
    return m.group(1).strip() if m else ''

def aka(n):
    m = re.findall(r'(?:distributed|released|sold|known) as ([A-Z][^.,;\n]{2,40}?)(?: by ([A-Z][\w&.\' -]{1,30}))?(?:[.,;\n]| in )', n)
    out = []
    for t, by in m:
        t = t.strip().strip('"')
        if len(t) > 2 and t not in out:
            out.append(t + (' (' + by.strip() + ')' if by else ''))
    return '; '.join(out[:3])

GENRE = [('Sports', r'football|baseball|basketball|soccer|hockey|golf|tennis|bowling|boxing|wrestling|volleyball|skiing|ski\b|sports|pinball|billiard|pool\b|horse race|track|olympic|fishing|surf|skate'),
         ('Racing', r'racing|race\b|grand prix|speedway|rally|motocross|road|turbo|car\b|cars\b|driving|f-?1\b|kart'),
         ('Space and shooting', r'space|invader|galax|alien|star|astro|asteroid|missile|defender|zaxxon|scramble|laser|cosmic|planet|ufo|sub\b|submarine|bomb|attack|war\b|battle|commando|tank|fighter|shoot|gun|sky'),
         ('Puzzle and memory', r'simon|merlin|master ?mind|memory|code|puzzle|quiz|word|scrabble|logic|brain|maze|labyrinth|computer perfection|touch me|follow me|bop|bridge|cubik|stack'),
         ('Arcade conversions', r'pac-?man|donkey kong|frogger|q\*?bert|dig dug|burgertime|centipede|ms\. pac|mario|galaga|popeye|zaxxon|berzerk|crazy climber|scramble|\btron\b|congo|pengo|lady bug|time pilot|vanguard|mr\. do')]
def genre(t):
    tl = t.lower()
    for g, rx in [GENRE[4]] + GENRE[:4]:
        if re.search(rx, tl):
            return g
    return 'Action'

def series(r, t):
    if t.startswith('Game & Watch'): return 'Game & Watch'
    if r['file'] == 'hh_sm510.cpp' and r['co'].startswith('Tiger') or ('Tiger' in r['co'] and 'lcd' in r['note'].lower()): return 'Tiger LCD'
    if t.startswith('Head to Head'): return 'Coleco Head to Head'
    if t.startswith('Funtronics'): return 'Mattel Funtronics'
    if t.startswith('Tomytronic') or 'Tomytronic' in r['note']: return 'Tomytronic'
    if r['k'] in MINI_ARCADE or r['par'] in MINI_ARCADE: return 'Coleco Mini-Arcade'
    if r['co'] == 'Konami' and r['file'] == 'hh_sm510.cpp': return 'Konami LCD'
    if 'Elektronika' in r['co']: return 'Elektronika'
    if r['co'].startswith('Tronica'): return 'Tronica'
    if r['co'].startswith('Nelsonic'): return 'Nelsonic Game Watch'
    return ''

items = []
for r in rows:
    if r['kind'] != 'game':
        other.append(r); continue
    t = base(r['full'])
    t = re.sub(r'^Game & Watch: ', 'Game & Watch: ', t)
    y = r['y'] if r['y'].isdigit() else ''
    fl = (1 if 'prototype' in r['full'].lower() else 0) | (2 if 'MACHINE_NOT_WORKING' in r['fl'] else 0)
    items.append(dict(k=r['k'], t=t, mf=maker(r['co']), co=r['co'], y=int(y) if y else 0, ys='' if y else r['y'],
                      form=form(r), disp=display(r['note']), g=genre(t), se=series(r, t), model=model(r['note']),
                      fl=fl, full=r['full'], par=r['par'], aka=aka(r['note'])))

# parents plus clones that carry their own name (drop hardware/version clones of the same game)
par_t = {i['k']: i['t'] for i in items}
keep = []
for i in items:
    if i['par'] and i['par'] in par_t and base(i['t']).lower() == base(par_t[i['par']]).lower():
        continue
    keep.append(i)

# same maker and title but a different product (Game & Watch Silver vs Wide Screen, Panorama, Tabletop...): keep MAME's own name
dup = collections.Counter((i['mf'], i['t'].lower()) for i in keep)
for i in keep:
    if dup[(i['mf'], i['t'].lower())] > 1 and i['full'] != i['t']:
        i['t'] = re.sub(r',\s*version [^)]*', '', re.sub(r'\s*\((?:set \d|rev\.?[^)]*)\)', '', i['full'])).strip()
M = sorted({i['mf'] for i in keep}); S = sorted({i['se'] for i in keep if i['se']}); G = sorted({i['g'] for i in keep})
mi = {m: n for n, m in enumerate(M)}; si = {s: n for n, s in enumerate(S)}; gi = {g: n for n, g in enumerate(G)}
R = []
for i in sorted(keep, key=lambda x: x['t'].lower()):
    R.append([i['k'], i['t'], mi[i['mf']], i['y'], i['ys'], i['form'], i['disp'], gi[i['g']], si.get(i['se'], -1), i['model'], i['fl'],
              i['full'] if i['full'] != i['t'] else '', i['par'], i['aka']])
D = {'v': 'MAME (Dec 2026)', 'src': "MAME handheld driver source (mamedev/mame src/mame/handheld) and progetto-SNAPS catver.ini",
     'm': M, 's': S, 'g': G, 'r': R}
s = json.dumps(D, separators=(',', ':'), ensure_ascii=False)
open(OUT, 'w').write(s)
json.dump([dict(k=r['k'], t=base(r['full']), co=r['co'], y=r['y'], c=r['c']) for r in other],
          open(os.path.join(os.path.dirname(OUT), '..', 'tools', 'handheld', 'handheld_other.json') if OUT.endswith('data/handheld.json') else OUT + '.other.json', 'w'), indent=0)
import gzip
print(len(R), 'games,', len(other), 'held back for the toys market;', len(s), 'bytes,', len(gzip.compress(s.encode())), 'gz')
print('makers', len(M), collections.Counter(M[r[2]] for r in R).most_common(12))
print('forms', collections.Counter(r[5] for r in R), 'displays', collections.Counter(r[6] for r in R))
print('genres', collections.Counter(G[r[7]] for r in R)); print('series', collections.Counter(S[r[8]] if r[8] >= 0 else '-' for r in R))
