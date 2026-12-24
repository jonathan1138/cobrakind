# (JD, Dec 24) Handheld games: add every game the Handheld Museum (handheldmuseum.com, Rik Morgan) lists, to the MAME list.
# Facts only (name, maker, year, screen, power, model number, original price, the other names it was sold under, and the
# museum page to link to). No text or photos are copied: the museum's photos are its owner's (or eBay sellers').
#
# Input:  WORK/rows.json from the crawl parser (tools/handheld/museum_parse.py)   Output: data/handheld.json (rewritten)
# A museum game that MAME already has (same maker family and the same model number, or the same name) is merged into
# the MAME row: it gains the museum link, price and power, and keeps its MAME key. Others get new rows with keys
# 'hm' + folder + page name (letters and digits only), e.g. hmtandyholdup.
# Row (after the 14 MAME fields): [14] museum page ('Tandy/HoldUp.htm'), [15] power, [16] original price (US$) or 0,
# [17] keys of the same game sold under other names.
# Usage: python3 tools/handheld/museum.py WORK
import json, os, re, sys, difflib, collections
W = sys.argv[1]
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
D = json.load(open(os.path.join(ROOT, 'data', 'handheld.json')))
M = json.load(open(os.path.join(W, 'rows.json')))
D['r'] = [r[:14] for r in D['r'] if not r[0].startswith('hm')]          # rebuildable: drop rows this script added before
for r in D['r']:
    r += ['', '', 0, []]
# museum folder -> our maker name (MAME's spelling where MAME has the maker)
MAKER = {'Actronics': 'Actronics / Hanzawa', 'Hanzawa': 'Actronics / Hanzawa', 'CastleToy': 'Castle Toy', 'Mattel': 'Mattel Electronics',
         'MB': 'Milton Bradley', 'ParkerBros': 'Parker Brothers', 'Tandy': 'Tandy Corporation', 'TI': 'Texas Instruments',
         'Tiger': 'Tiger Electronics', 'Vtech': 'VTech', 'Takatoku': 'Takatoku Toys', 'Popy': 'Popy', 'GripLend': 'Grip Lend',
         'Innovator': 'Innovator Electronics', 'Masudaya': 'Masudaya', 'Matsushima': 'Matsushima', 'Misc': '<unknown>',
         'Unknown': '<unknown>', 'Commodoor': 'Commodoor', 'Q&Q': 'Q&Q', 'Q&amp;Q': 'Q&Q', 'Yonezawa': 'Yonezawa', 'GCE': 'GCE'}
FAM = lambda m: re.sub(r'[^a-z]', '', m.lower().split('/')[0].split(' ')[0])
N = lambda s: re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9]+', ' ', s.lower())).strip()
NM = lambda s: re.sub(r'^(the|electronic|mini|pocket|lcd|vfd|led)\s+', '', N(re.sub(r'\([^)]*\)', '', s)))
MOD = lambda s: re.sub(r'[^0-9a-z]', '', (s or '').lower())
mk = list(D['m']); mki = {m: i for i, m in enumerate(mk)}
def mkid(name):
    if name not in mki: mki[name] = len(mk); mk.append(name)
    return mki[name]
G = D['g']; gi = {g: i for i, g in enumerate(G)}
def genre(t):
    t = t.lower()
    if re.search(r'football|baseball|basketball|soccer|hockey|golf|tennis|bowling|boxing|wrestl|ski|track|olymp|volley|pinball|derby|horse|fishing|sumo|karate|judo|kung fu|darts|billiard|pool|sports', t): return 'Sports'
    if re.search(r'race|racing|raceway|speedway|rally|grand prix|motocross|cycle|car|highway|road|turbo|buggy|truck', t): return 'Racing'
    if re.search(r'space|alien|invader|galax|astro|star|cosmic|ufo|missile|rocket|zap|blast|attack|war|fighter|bomber|sub|battle|defender|scramble|shoot|gun|laser|tank|copter|jet', t): return 'Space and shooting'
    if re.search(r'memory|simon|repeat|puzzle|maze|chess|checker|backgammon|blackjack|poker|bridge|dice|quiz|math|word|code|merlin|brain|bingo|slot|card|casino|mastermind|othello|reversi', t): return 'Puzzle and memory'
    if re.search(r'pac|munch|gobble|monster|frog|donkey|kong|burger|popeye|zaxxon|qbert|q\*bert|centipede|frogger|galaga|dig|pepper|mario|zelda', t): return 'Arcade conversions'
    return 'Action'
def form(name, tail):
    x = (name + ' ' + tail).lower()
    if 'watch' in x and 'game & watch' not in x: return 2
    if 'tabletop' in x or 'table top' in x or 'mini-arcade' in x or 'mini arcade' in x: return 1
    return 0
idx = collections.defaultdict(list)                                    # MAME rows by maker family
for r in D['r']: idx[FAM(D['m'][r[2]])].append(r)
key_of_page, merged, added = {}, 0, 0
for g in M:
    folder = g['f'].replace('&amp;', '&'); maker = MAKER.get(folder, g['mk'].split(' (')[0].strip())
    fam = FAM(maker)
    disp = g['disp'] if g['disp'] in ('LCD', 'LED', 'VFD') else ''
    if not disp:
        dm = re.search(r'\b(LCD|LED|VFD)\b', g['tail'] + ' ' + g['n']); disp = dm.group(1) if dm else ''
    yr = int(g['y']) if re.fullmatch(r'(19|20)\d\d', g['y']) else 0
    ys = g['y'] if g['y'] and not yr and re.search(r'\d', g['y']) else ''
    model = g['model'] if g['model'] and not re.fullmatch(r'[?\s]*', g['model']) else ''
    if not model:
        mm = re.search(r'\b(\d{2}-\d{3,4}[A-Z]?|[A-Z]{1,3}-?\d{2,4}[A-Z]?)\b', g['tail']); model = mm.group(1) if mm else ''
    price = float(g['price']) if g['price'] else 0
    name = re.sub(r'\s*\((LCD|LED|VFD)\)\s*$', '', g['n']).strip()
    if re.search(r'\b(catalogs?|advert\w*|trade ad|flyers?|commercials?|manuals?|patents?|instructions|games wanted|japanese games|prototypes? list)\b', name, re.I): continue
    if folder in ('Misc', 'Unknown'):
        mm = re.match(r'^(.+?)-\s+(.+)$', name)                     # the Misc page lists "Maker- Game"
        if mm: maker, name = mm.group(1).strip(), mm.group(2).strip()
        fam = FAM(maker)
        same = [x for x in mk if FAM(x) == fam and x != '<unknown>']   # reuse MAME's spelling of a maker it knows
        if same and maker != '<unknown>': maker = same[0]
    # already in MAME?
    hit = None
    for r in idx.get(fam, []):
        if r[14]: continue
        if model and r[9] and MOD(model) == MOD(r[9]): hit = r; break
    if not hit:
        best, sc = None, 0
        for r in idx.get(fam, []):
            if r[14]: continue
            a, b = NM(name), NM(r[1])
            s2 = 1.0 if a == b else difflib.SequenceMatcher(None, a, b).ratio()
            if s2 > sc: best, sc = r, s2
        if best and sc >= .92 and (not yr or not best[3] or abs(best[3] - yr) <= 1): hit = best
    if hit:
        hit[14], hit[15], hit[16] = g['p'], g['power'], price
        if not hit[9] and model: hit[9] = model
        if not hit[3] and yr: hit[3] = yr
        key_of_page[g['p']] = hit[0]; merged += 1; continue
    k = 'hm' + re.sub(r'[^a-z0-9]', '', (folder + g['p'].split('/')[-1].rsplit('.', 1)[0]).lower())
    row = [k, name, mkid(maker), yr, ys, form(name, g['tail']), disp, gi[genre(name)], -1, model, 0, '', '', '', g['p'], g['power'], price, []]
    D['r'].append(row); key_of_page[g['p']] = k; added += 1
# other names: links between museum pages of the same game (Tandy Hold Up <-> Bandai Bank Gang)
byk = {r[0]: r for r in D['r']}
for g in M:
    k = key_of_page.get(g['p'])
    for p, t in g['aka']:
        o = key_of_page.get(p.replace('&amp;', '&'))
        if k and o and o != k:
            for a, b in ((k, o), (o, k)):
                if b not in byk[a][17]: byk[a][17].append(b)
D['m'] = mk
D['src'] = D['src'] + ' and the Handheld Museum (handheldmuseum.com, Rik Morgan): names, makers, years, screens, model numbers, prices'
D['v'] = 'MAME + Handheld Museum (Dec 2026)'
D['r'].sort(key=lambda r: r[1].lower())
json.dump(D, open(os.path.join(ROOT, 'data', 'handheld.json'), 'w'), separators=(',', ':'), ensure_ascii=False)
print('MAME rows', sum(1 for r in D['r'] if not r[0].startswith('hm')), 'matched to the museum', merged, 'added', added,
      'total', len(D['r']), 'with other names', sum(1 for r in D['r'] if r[17]), 'makers', len(mk))
