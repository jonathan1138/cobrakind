"""Build data/pokemon.json from the raw PokemonTCG/pokemon-tcg-data files (see fetch_pokemon.py).
Usage: python3 tools/tcg/build_pokemon.py RAWDIR [OUT]
Output: {"sets": [[id, name, series, "YYYY-MM-DD", printedTotal, total, ptcgoCode], ...]  (oldest first)
         "rar":  [rarity names],  "sup": ["Pokémon","Trainer","Energy"],
         "cards":[[setIndex, number, name, rarityIndex, supIndex, subtypes, types, artist, dex, hp, idSuffix], ...]}
idSuffix is only set when the card id is not "<set>-<number>" (about 30 cards, incl. Unown ! and ? as excl/quest)."""
import json, glob, os, sys
raw = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/work/tcg/pokemon'
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'pokemon.json')
sets = sorted(json.load(open(os.path.join(raw, 'sets.json'))), key=lambda s: (s['releaseDate'], s['id']))
SI = {s['id']: k for k, s in enumerate(sets)}
SUP = ['Pokémon', 'Trainer', 'Energy']
rar, RI = [], {}
cards = []
for s in sets:
    p = os.path.join(raw, 'cards', s['id'] + '.json')
    if not os.path.exists(p):
        continue
    for c in json.load(open(p)):
        r = c.get('rarity') or ''
        if r not in RI:
            RI[r] = len(rar); rar.append(r)
        suf = c['id'][len(s['id']) + 1:]
        suf = {'!': 'excl', '?': 'quest'}.get(suf, suf)  # keep ids URL-safe (Unown ! and ?)
        cards.append([SI[s['id']], c['number'], c['name'], RI[r], SUP.index(c['supertype']),
                      ', '.join(c.get('subtypes') or []), ', '.join(c.get('types') or []), c.get('artist') or '',
                      (c.get('nationalPokedexNumbers') or [0])[0], int(c['hp']) if str(c.get('hp', '')).isdigit() else 0,
                      '' if suf == c['number'] else suf])
for row in cards:  # drop trailing empties to save bytes
    while row and row[-1] in ('', 0) and len(row) > 5:
        row.pop()
S = [[s['id'], s['name'], s['series'], s['releaseDate'].replace('/', '-'), s.get('printedTotal', 0), s.get('total', 0), s.get('ptcgoCode', '')] for s in sets]
json.dump({'sets': S, 'rar': rar, 'sup': SUP, 'cards': cards}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(S), 'sets,', len(cards), 'cards,', len(rar), 'rarities ->', out, os.path.getsize(out), 'bytes')
