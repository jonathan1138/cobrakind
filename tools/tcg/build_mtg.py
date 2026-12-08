"""Build the Magic: The Gathering data from Scryfall's Default Cards bulk file (every card in English, or its only print language).
Usage: python3 tools/tcg/build_mtg.py RAWDIR [OUTDIR]
  RAWDIR holds default.jsonl.gz (from https://api.scryfall.com/bulk-data, type default_cards) and sets.json (https://api.scryfall.com/sets).
Writes OUTDIR (default data/mtg):
  sets.json  {"sets":[[code,name,type,released,count,chunk,parent],...] oldest first, "types":[...]}
  names.json {"n":[[name, colors, typeIdx, "setIdx:cnKey:rarity:usd;..."], ...], "ty":[type names]}  (usd in whole dollars, 0 = no price;
             the page builds each name's slug in the same order, deduplicating with -2, -3)
  c/<k>.json {code:[[cnKey, cn, name, rarity, typeLine, manaCost, colors, artist, finishes, usd, usdFoil, usdEtched, border, frame, lang], ...]}
Paper cards only (no Arena/MTGO-only printings). Prices are Scryfall's daily USD (TCGplayer market), kept as cents."""
import gzip, json, os, re, sys, collections
raw = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/work/tcg/mtg'
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'mtg')
os.makedirs(os.path.join(out, 'c'), exist_ok=True)
SETS = {s['code']: s for s in json.load(open(os.path.join(raw, 'sets.json')))['data']}
TY = ['Creature', 'Planeswalker', 'Battle', 'Instant', 'Sorcery', 'Artifact', 'Enchantment', 'Land', 'Token', 'Other']
def ptype(c, tl):
    if c['layout'] in ('token', 'double_faced_token', 'emblem') or tl.startswith('Token'): return 8
    for k, t in enumerate(TY[:8]):
        if t in tl.split('//')[0]: return k
    return 9
cents = lambda v: int(round(float(v) * 100)) if v else 0
cards = collections.defaultdict(list)
for line in gzip.open(os.path.join(raw, 'default.jsonl.gz'), 'rt'):
    c = json.loads(line)
    if c.get('digital') or 'paper' not in (c.get('games') or []): continue
    f0 = (c.get('card_faces') or [{}])[0]
    tl = c.get('type_line') or ' // '.join(x.get('type_line', '') for x in c.get('card_faces', []))
    cols = c.get('colors') if c.get('colors') is not None else f0.get('colors', c.get('color_identity', []))
    p = c.get('prices') or {}
    cards[c['set']].append(dict(cn=c['collector_number'], name=c['name'], r=(c.get('rarity') or 'c')[0], tl=tl, mc=c.get('mana_cost') or f0.get('mana_cost') or '',
        col=''.join(x for x in 'WUBRG' if x in (cols or [])), a=c.get('artist') or '', fin=''.join({'nonfoil': 'n', 'foil': 'f', 'etched': 'e'}.get(x, '') for x in c.get('finishes', [])) or 'n',
        u=cents(p.get('usd')), uf=cents(p.get('usd_foil')), ue=cents(p.get('usd_etched')), b=(c.get('border_color') or 'black')[0], fr=c.get('frame') or '', lang=c.get('lang', 'en') if c.get('lang') != 'en' else '',
        ty=ptype(c, tl), rel=c.get('released_at') or SETS.get(c['set'], {}).get('released_at', '')))
num = lambda cn: (int(re.match(r'\d*', cn).group() or 10**6), cn)
order = sorted(cards, key=lambda k: (SETS.get(k, {}).get('released_at') or min(x['rel'] for x in cards[k]), k))
# chunks of about 3,500 cards, whole sets only
chunks, cur, n = [], [], 0
for k in order:
    if cur and n + len(cards[k]) > 3500: chunks.append(cur); cur, n = [], 0
    cur.append(k); n += len(cards[k])
if cur: chunks.append(cur)
CH = {k: i for i, ks in enumerate(chunks) for k in ks}
SI = {k: i for i, k in enumerate(order)}
types = sorted({SETS.get(k, {}).get('set_type', 'other') for k in order})
def key(cn, used):
    k = re.sub(r'[^A-Za-z0-9]', '_', cn) or '_'
    b, j = k, 2
    while k in used: k = f'{b}_{j}'; j += 1
    used.add(k); return k
names = collections.OrderedDict()
for ci, ks in enumerate(chunks):
    blob = {}
    for k in ks:
        used = set(); rows = []
        for x in sorted(cards[k], key=lambda x: num(x['cn'])):
            x['key'] = key(x['cn'], used)
            rows.append([x['key'], x['cn'], x['name'], x['r'], x['tl'], x['mc'], x['col'], x['a'], x['fin'], x['u'], x['uf'], x['ue'], x['b'], x['fr'], x['lang']])
            e = names.setdefault(x['name'], [x['name'], x['col'], x['ty'], []])
            v = x['u'] or x['uf'] or x['ue']
            e[3].append(f"{SI[k]}:{x['key']}:{x['r']}:{max(1, round(v / 100)) if v else 0}")
        blob[k] = rows
    json.dump(blob, open(os.path.join(out, 'c', f'{ci}.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
for e in names.values():
    e[3] = ';'.join(e[3])
S = [[k, SETS.get(k, {}).get('name', k.upper()), types.index(SETS.get(k, {}).get('set_type', 'other')), SETS.get(k, {}).get('released_at') or min(x['rel'] for x in cards[k]),
      len(cards[k]), CH[k], SETS.get(k, {}).get('parent_set_code') or ''] for k in order]
json.dump({'sets': S, 'types': types}, open(os.path.join(out, 'sets.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump({'n': list(names.values()), 'ty': TY}, open(os.path.join(out, 'names.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
tot = sum(len(v) for v in cards.values())
print(f'{len(S)} sets, {tot} paper printings, {len(names)} names, {len(chunks)} chunks')
for f in ['sets.json', 'names.json']: print(f, os.path.getsize(os.path.join(out, f)))
print('chunks bytes', sum(os.path.getsize(os.path.join(out, 'c', f)) for f in os.listdir(os.path.join(out, 'c'))))
