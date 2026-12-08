"""Download card images for every Magic printing in data/mtg from Scryfall (cards.scryfall.io, 'normal' 488x680), as WebP.
Double-faced cards get both faces: <cn>.webp (front) and <cn>-b.webp (back face). Full card faces only: no cropping,
no recolouring, proportional resize only, per Scryfall's image guidelines.
Usage: python3 tools/cards/mtg_images.py RAWDIR OUTDIR [SETS...]   (RAWDIR holds Scryfall's default.jsonl.gz; resumable)
Writes OUTDIR/mtg/<set>/<cn>.webp, OUTDIR/mtg-manifest.csv and data/art/mtg.json {set: {cn: 1 | 2}} (2 = has a back face)."""
import json, os, re, sys, csv, io, gzip, glob, time, urllib.request, concurrent.futures as cf
from PIL import Image
RAW, OUT = sys.argv[1], sys.argv[2]; ONLY = set(sys.argv[3:])
UA = {'User-Agent': 'CobraKind/0.1 (card catalogue images)', 'Accept': '*/*'}
ours = {}
for f in glob.glob('data/mtg/c/*.json'):
    for code, L in json.load(open(f)).items():
        for r in L: ours.setdefault(code, set()).add(r[1])
jobs = []
for line in gzip.open(os.path.join(RAW, 'default.jsonl.gz'), 'rt'):
    c = json.loads(line)
    if c['set'] not in ours or c['collector_number'] not in ours[c['set']] or (ONLY and c['set'] not in ONLY): continue
    faces = c.get('card_faces') or []
    if c.get('image_uris'): urls = [c['image_uris'].get('normal')]
    elif faces and all(f.get('image_uris') for f in faces): urls = [f['image_uris'].get('normal') for f in faces[:2]]
    else: continue
    jobs.append((c['set'], c['collector_number'], c['name'], c['id'], [u for u in urls if u]))
seen = set(); jobs = [j for j in jobs if not ((j[0], j[1]) in seen or seen.add((j[0], j[1])))]
NAMES = {(j[0], j[1]): (j[2], j[3]) for j in jobs}
print('printings to fetch', len(jobs), 'of', sum(len(v) for v in ours.values()), flush=True)
def get(u):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except Exception:
            if t == 3: raise
            time.sleep(2 + 4 * t)
def one(j):
    code, cn, name, sid, urls = j; fn = re.sub(r'[^A-Za-z0-9._-]', '_', cn); out = []
    for k, u in enumerate(urls):
        p = f'{OUT}/mtg/{code}/{fn}{"-b" if k else ""}.webp'
        if not (os.path.exists(p) and os.path.getsize(p) > 1500):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            try:
                im = Image.open(io.BytesIO(get(u))).convert('RGB'); im.save(p, 'WEBP', quality=82, method=4)
            except Exception: return j, None
        out.append(p)
    return j, out
done = []; miss = []; n = 0
with cf.ThreadPoolExecutor(10) as ex:
    for j, ps in ex.map(one, jobs):
        n += 1
        if ps: done.append((j, ps))
        else: miss.append(j[:3])
        if n % 2000 == 0: print('mtg', n, 'of', len(jobs), flush=True)
artp = 'data/art/mtg.json'; art = json.load(open(artp)) if os.path.exists(artp) else {}
for (code, cn, name, sid, urls), ps in done: art.setdefault(code, {})[cn] = len(ps)
json.dump(art, open(artp, 'w'), separators=(',', ':'))
with open(f'{OUT}/mtg-manifest.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['upload_path', 'set', 'collector_number', 'card', 'face', 'scryfall_id'])
    for code, d in sorted(art.items()):
        for cn, k in d.items():
            fn = re.sub(r'[^A-Za-z0-9._-]', '_', cn)
            nm, sid = NAMES.get((code, cn), ('', ''))
            for i in range(k): w.writerow([f'mtg/{code}/{fn}{"-b" if i else ""}.webp', code, cn, nm, 'back' if i else 'front', sid])
json.dump(miss, open(f'{OUT}/mtg-missing.json', 'w'))
print('mtg done', len(done), 'missing', len(miss), flush=True)
