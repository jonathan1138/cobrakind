"""Magic card -> its number at TCGplayer, from Scryfall's free Default Cards file (ids only, no prices).
Usage (repo root): python3 tools/refupdate/cards/mtg_ids.py <default_cards .jsonl or .jsonl.gz>   -> tools/refupdate/cards/mtg_ids.json
{set: {our card number: [number, number of the etched version]}}"""
import json, sys, glob, gzip
f = sys.argv[1]; op = gzip.open if open(f, 'rb').read(2) == b'\x1f\x8b' else open
ours = {}
for g in glob.glob('data/mtg/c/*.json'):
    for s, L in json.load(open(g)).items():
        for r in L: ours[(s, r[1])] = r[0]
out, n = {}, 0
for line in op(f, 'rt'):
    line = line.strip().rstrip(',')
    if not line.startswith('{'): continue
    c = json.loads(line); k = ours.get((c['set'], c['collector_number']))
    if k is None or c.get('lang') != 'en' and k in out.get(c['set'], {}): continue
    a, b = c.get('tcgplayer_id'), c.get('tcgplayer_etched_id')
    if a or b: n += k not in out.get(c['set'], {}); out.setdefault(c['set'], {})[k] = [a or 0, b] if b else [a]
json.dump(out, open('tools/refupdate/cards/mtg_ids.json', 'w'), separators=(',', ':'))
print(n, 'of', len(ours), 'cards have a number')
