"""LEGO (JD, Dec 23): build data/lego.json and data/lego_figs.json from Rebrickable's CSV downloads (cdn.rebrickable.com/media/downloads).
Usage: python3 tools/lego/build.py WORKDIR   (themes, sets, minifigs, inventories, inventory_minifigs .csv in WORKDIR; run from the repo root)
Sets: every set with parts, without the Gear, Books, Service Packs and Bulk Bricks themes (keyrings, clothing, books, spare parts).
data/lego.json:      {v, src, th:[[name, parent# or -1]], s:[[set_num, name, year, theme#, parts, pic 0/1, minifigs in it]]}
data/lego_figs.json: {f:[[fig_num, name, parts, pic 0/1, [set# it comes in, up to 6], sets in all]]}
tools/lego/images.json: {set_num or fig_num: Rebrickable image path after /media/sets/}, for the picture upload script."""
import csv, json, os, sys, collections
W = sys.argv[1]
rd = lambda f: list(csv.DictReader(open(os.path.join(W, f + '.csv'), encoding='utf-8')))
TH = rd('themes'); TI = {t['id']: t for t in TH}
def root(t):
    while TI[t]['parent_id']: t = TI[t]['parent_id']
    return TI[t]['name']
EX = {'Gear', 'Books', 'Service Packs', 'Bulk Bricks'}
S = [s for s in rd('sets') if root(s['theme_id']) not in EX and int(s['num_parts']) > 0]
S.sort(key=lambda s: (int(s['year']), s['set_num']))
used = set()
for s in S:
    t = s['theme_id']
    while t: used.add(t); t = TI[t]['parent_id']
tl = sorted(used, key=lambda t: TI[t]['name']); tix = {t: i for i, t in enumerate(tl)}
th = [[TI[t]['name'], tix[TI[t]['parent_id']] if TI[t]['parent_id'] else -1] for t in tl]
six = {s['set_num']: i for i, s in enumerate(S)}
# which minifigs each set has (its newest inventory version)
inv = {}
for r in rd('inventories'):
    if r['set_num'] in six and (r['set_num'] not in inv or int(r['version']) > inv[r['set_num']][1]): inv[r['set_num']] = (r['id'], int(r['version']))
invset = {v[0]: k for k, v in inv.items()}
figsets = collections.defaultdict(list); nf = collections.Counter()
for r in rd('inventory_minifigs'):
    sn = invset.get(r['inventory_id'])
    if sn: figsets[r['fig_num']].append(six[sn]); nf[sn] += int(r['quantity'] or 1)
F = rd('minifigs')
IMG = {}
pth = lambda u: u.split('/media/sets/', 1)[1] if '/media/sets/' in u else ''
rows = []
for s in S:
    p = pth(s['img_url'])
    if p: IMG[s['set_num']] = p
    rows.append([s['set_num'], s['name'], int(s['year']), tix[s['theme_id']], int(s['num_parts']), 1 if p else 0, nf[s['set_num']]])
frows = []
for f in sorted(F, key=lambda f: f['fig_num']):
    p = pth(f['img_url'])
    if p: IMG[f['fig_num']] = p
    L = sorted(set(figsets.get(f['fig_num'], [])))
    frows.append([f['fig_num'], f['name'], int(f['num_parts'] or 0), 1 if p else 0, L[:6], len(L)])
os.makedirs('data', exist_ok=True)
json.dump({'v': 'Rebrickable (Dec 2026)', 'src': 'Rebrickable LEGO catalog database (rebrickable.com/downloads)', 'th': th, 's': rows}, open('data/lego.json', 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump({'f': frows}, open('data/lego_figs.json', 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump(IMG, open('tools/lego/images.json', 'w'), separators=(',', ':'))
print(len(rows), 'sets', len(th), 'themes', len(frows), 'minifigs', sum(1 for f in frows if f[5]), 'in a set', len(IMG), 'pictures')
for f in ('data/lego.json', 'data/lego_figs.json', 'tools/lego/images.json'): print(f, os.path.getsize(f) // 1024, 'KB')
