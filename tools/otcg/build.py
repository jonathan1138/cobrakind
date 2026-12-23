"""Other TCGs (JD, Dec 23): build the catalogue from TCGplayer's catalog as mirrored by tcgcsv.com.
Usage: python3 tools/otcg/build.py WORKDIR [IMGDIR]   (run from the repo root)
Writes data/otcg/games.json and data/otcg/<slug>.json, one file per game, loaded when the game is opened.

games.json: {v, src, g:[{s:slug, n:name, col, f:[fact labels], sets:[[groupId, name, code, 'YYYY-MM-DD', cards, sealed]], cards, sealed, pics,
  top:[the 24 dearest cards, decoded: [productId, set#, number, name, rarity, [facts], [[printing, price]], pic]], tops:[8 dearest sealed: [productId, set#, name, kind, price, pic]]}]}
<slug>.json: {r:[rarities], e:[printings], v:[fact values], k:[sealed kinds],
  c:[[productId, set#, number, name, rarity#, [fact value# or -1 per fact], [printing#, price, ...], pic 0/1]],
  p:[[productId, set#, name, kind#, price, pic]]}
Prices are TCGplayer market prices, else the lowest listing when it is not a wild asking price (cards up to $500, sealed
up to $3,000); to the cent under $10, else whole dollars; 0 = no price (the app estimates one)."""
import json, os, re, sys, html, collections
sys.path.insert(0, os.path.dirname(__file__))
from games import GAMES
W = sys.argv[1]; IMG = sys.argv[2] if len(sys.argv) > 2 else None
OUT = 'data/otcg'; os.makedirs(OUT, exist_ok=True)
KINDS = ['Booster box', 'Booster pack', 'Starter deck', 'Bundle', 'Collection', 'Tin', 'Case', 'Other']
def kind(n):
    l = n.lower()
    if re.search(r'\bcase\b', l): return 6
    if re.search(r'booster (box|display)|display box|\bdisplay\b', l): return 0
    if re.search(r'starter|structure deck|\bdeck\b|trial deck|precon', l): return 2
    if re.search(r'booster pack|\bpack\b|blister|sleeved booster', l): return 1
    if re.search(r'\btins?\b', l): return 5
    if re.search(r'bundle|gift|illumineer|trove|prerelease|kit', l): return 3
    if re.search(r'collection|\bbox\b|set\b', l): return 4
    return 7
def price(r, cap=500):
    # the market price (recent sales); else the lowest listing, unless it is a wild asking price; 0 = the app estimates
    v = r.get('marketPrice') or ((r.get('lowPrice') or 0) if (r.get('lowPrice') or 0) <= cap else 0)
    return (round(v, 2) if v < 10 else round(v)) if v else 0
clean = lambda s: re.sub(r'\s+', ' ', html.unescape(str(s or ''))).strip()
games_out = []
for g in GAMES:
    slug, cat = g['slug'], g['cat']
    ok = set()
    if IMG and os.path.exists(f'{IMG}/ok_{slug}.txt'):
        ok = {int(x) for x in open(f'{IMG}/ok_{slug}.txt').read().split()}
    G = sorted(json.load(open(f'{W}/c{cat}/groups.json'))['results'], key=lambda x: (x.get('publishedOn') or '9999', x['groupId']))
    R, E, V = [], [], []
    ri, ei, vi = {}, {}, {}
    def ix(lst, idx, v):
        if v not in idx: idx[v] = len(lst); lst.append(v)
        return idx[v]
    sets, C, P = [], [], []
    for gr in G:
        gid = gr['groupId']
        prods = json.load(open(f'{W}/c{cat}/p{gid}.json'))['results']
        try: prices = json.load(open(f'{W}/c{cat}/r{gid}.json'))['results']
        except Exception: prices = []
        pr = collections.defaultdict(list)
        for r in prices: pr[r['productId']].append(r)
        si = len(sets); nc = ns = 0
        for p in prods:
            ed = {e['name']: clean(e['value']) for e in p.get('extendedData', [])}
            pid = p['productId']; name = clean(p.get('name'))
            pic = 1 if pid in ok else 0
            if 'Number' in ed or 'Rarity' in ed:
                facts = []
                for lab, fld in g['facts']:
                    v = ed.get(fld, '')
                    v = re.sub(r'<[^>]+>', ' ', v).strip()[:40]
                    facts.append(ix(V, vi, v) if v else -1)
                pp = []
                for r in sorted(pr.get(pid, []), key=lambda r: (r['subTypeName'] not in ('Normal', '1st Edition', 'Unlimited'), r['subTypeName'])):
                    pp += [ix(E, ei, r['subTypeName']), price(r)]
                C.append([pid, si, ed.get('Number', ''), name, ix(R, ri, ed.get('Rarity', '')), facts, pp, pic]); nc += 1
            else:
                best = max((price(r, 3000) for r in pr.get(pid, [])), default=0)
                P.append([pid, si, name, kind(name), best, pic]); ns += 1
        if nc or ns:
            sets.append([gid, clean(gr['name']), gr.get('abbreviation') or '', (gr.get('publishedOn') or '')[:10], nc, ns])
        else:
            pass
    # drop empty sets and renumber
    json.dump({'r': R, 'e': E, 'v': V, 'k': KINDS, 'c': C, 'p': P}, open(f'{OUT}/{slug}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
    pics = sum(1 for c in C if c[7]) + sum(1 for p in P if p[5])
    mx = lambda c: max(c[6][1::2] or [0])
    top = sorted(C, key=lambda c: -mx(c))[:24]
    top = [[c[0], c[1], c[2], c[3], R[c[4]], [V[v] if v >= 0 else '' for v in c[5]], [[E[c[6][j]], c[6][j + 1]] for j in range(0, len(c[6]), 2)], c[7]] for c in top]
    tops = [[p[0], p[1], p[2], KINDS[p[3]], p[4], p[5]] for p in sorted(P, key=lambda p: -p[4]) if p[3] != 6][:8]
    games_out.append({'top': top, 'tops': tops, 's': slug, 'n': g['n'], 'col': g['col'], 'f': [l for l, _ in g['facts']], 'sets': sets, 'cards': len(C), 'sealed': len(P), 'pics': pics})
    print(slug, len(sets), 'sets', len(C), 'cards', len(P), 'sealed', pics, 'pics', os.path.getsize(f'{OUT}/{slug}.json') // 1024, 'KB')
json.dump({'v': 'TCGplayer catalog via tcgcsv.com (Dec 2026)', 'src': "TCGplayer's catalog and market prices, mirrored daily by tcgcsv.com", 'g': games_out},
          open(f'{OUT}/games.json', 'w'), separators=(',', ':'), ensure_ascii=False)
