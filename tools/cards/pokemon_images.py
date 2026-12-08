"""Download a card-face image for every Pokémon card in data/pokemon.json from TCGdex (assets.tcgdex.net), as WebP.
Our sets use the old pokemontcg.io ids; TCGdex sets are matched by name, release date and card count.
Usage: python3 tools/cards/pokemon_images.py OUTDIR   (run from the repo root; resumable)
Writes OUTDIR/pokemon/<set>/<number>.webp, OUTDIR/pokemon-manifest.csv and data/art/pokemon.json {set: {number: tcgdex card id}}."""
import json, os, re, sys, csv, io, time, difflib, urllib.request, concurrent.futures as cf
from PIL import Image
OUT = sys.argv[1]; API = 'https://api.tcgdex.net/v2/en/'
UA = {'User-Agent': 'CobraKind/0.1 (card catalogue images)'}
def get(u, tries=4):
    for t in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except Exception as e:
            if t == tries - 1: raise
            time.sleep(2 + 4 * t)
n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower().replace('&', 'and').replace('base set', 'base'))
P = json.load(open('data/pokemon.json'))
os.makedirs(OUT, exist_ok=True); cache = os.path.join(OUT, 'tcgdex_sets.json')
if os.path.exists(cache): TS = json.load(open(cache))
else:
    L = json.loads(get(API + 'sets'))
    with cf.ThreadPoolExecutor(6) as ex: TS = list(ex.map(lambda s: json.loads(get(API + 'sets/' + s['id'])), L))
    json.dump(TS, open(cache, 'w'))
def pick(s):
    sid, name, ser, date, printed, total, code = s
    best = None
    for t in TS:
        sc = 5 if t['id'] == sid else 0
        if n(t['name']) == n(name): sc += 4
        else: sc += 3 * difflib.SequenceMatcher(None, n(t['name']), n(name)).ratio()
        if t.get('releaseDate') == date: sc += 3
        if code and (t.get('tcgOnline') == code or (t.get('abbreviation') or {}).get('official') == code): sc += 2
        if (t.get('cardCount') or {}).get('total') == total: sc += 1
        if not best or sc > best[0]: best = (sc, t)
    return best if best and best[0] >= 5 else (0, None)
cards_by_set = {}
for c in P['cards']: cards_by_set.setdefault(c[0], []).append(c)
jobs = []; MAP = {}; miss = []; unmatched_sets = []
for si, s in enumerate(P['sets']):
    sc, t = pick(s)
    if not t: unmatched_sets.append(s[1]); miss += [(s[0], c[1], c[2]) for c in cards_by_set.get(si, [])]; continue
    byl = {}
    for x in t.get('cards', []):
        byl[x['localId'].lstrip('0').lower() or '0'] = x
    for c in cards_by_set.get(si, []):
        x = byl.get(str(c[1]).lstrip('0').lower() or '0')
        if not x or not x.get('image'): miss.append((s[0], c[1], c[2])); continue
        jobs.append((s[0], c[1], c[2], x['id'], x['image'] + '/high.webp'))
print('sets', len(P['sets']), 'unmatched', unmatched_sets, 'cards to fetch', len(jobs), 'no image', len(miss), flush=True)
def one(j):
    sid, num, name, tid, url = j; fn = re.sub(r'[^A-Za-z0-9._-]', '_', str(num))
    p = f'{OUT}/pokemon/{sid}/{fn}.webp'
    if os.path.exists(p) and os.path.getsize(p) > 1500: return j, p
    os.makedirs(os.path.dirname(p), exist_ok=True)
    try:
        im = Image.open(io.BytesIO(get(url))); im = im.convert('RGBA') if im.mode in ('P', 'LA', 'RGBA') else im.convert('RGB')
        im.thumbnail((488, 680), Image.LANCZOS); im.save(p, 'WEBP', quality=82, method=4); return j, p
    except Exception: return j, None
done = []; k = 0
with cf.ThreadPoolExecutor(8) as ex:
    for j, p in ex.map(one, jobs):
        k += 1
        if p: done.append((j, p))
        else: miss.append(j[:3])
        if k % 1000 == 0: print('pokemon', k, 'of', len(jobs), flush=True)
art = {}
with open(f'{OUT}/pokemon-manifest.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['upload_path', 'set', 'number', 'card', 'tcgdex_id'])
    for (sid, num, name, tid, url), p in done:
        w.writerow([p[len(OUT) + 1:], sid, num, name, tid]); art.setdefault(sid, {})[str(num)] = tid
json.dump(art, open('data/art/pokemon.json', 'w'), separators=(',', ':'))
json.dump(miss, open(f'{OUT}/pokemon-missing.json', 'w'))
print('pokemon done', len(done), 'missing', len(miss), flush=True)
