"""Build the small lookup tables the app's "Vendor link" picture option needs (Admin -> Market images).
- data/art/pk_tcgdex.json: {our Pokemon set id: [TCGdex series id, TCGdex set id]} from TCGdex's set list
  (tcgdex_sets.json cached by tools/cards/pokemon_images.py) and data/art/pokemon.json (TCGdex card ids).
- data/art/sf/<0-31>.json: {"set/collector number": Scryfall id without dashes}, front faces, from data/art/mtg-manifest.csv.
  Bucket = sum of the set code's char codes % 32 (same as d2b in the app), so one set is one file.
Usage (repo root): python3 tools/cards/build_vendor_links.py <path to tcgdex_sets.json>"""
import csv, json, os, sys, collections
T = json.load(open(sys.argv[1])); A = json.load(open('data/art/pokemon.json'))
idx = {c['id']: (t['serie']['id'], t['id']) for t in T for c in t.get('cards', [])}
out = {}
for s, cards in A.items():
    for v in cards.values():
        if v[0] in idx: out[s] = list(idx[v[0]]); break
json.dump(out, open('data/art/pk_tcgdex.json', 'w'), separators=(',', ':'))
d2b = lambda s, n: sum(ord(c) for c in s) % n
B = collections.defaultdict(dict)
for r in csv.DictReader(open('data/art/mtg-manifest.csv')):
    if r['face'] == 'front' and r['scryfall_id']: B[d2b(r['set'], 32)][r['set'] + '/' + r['collector_number']] = r['scryfall_id'].replace('-', '')
os.makedirs('data/art/sf', exist_ok=True)
for k, v in B.items(): json.dump(v, open(f'data/art/sf/{k}.json', 'w'), separators=(',', ':'))
print('pokemon sets', len(out), 'magic ids', sum(len(v) for v in B.values()))
