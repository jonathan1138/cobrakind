"""Other TCGs (JD, Dec 23): a picture for every card and sealed product, from TCGplayer's image CDN (allowed host).
Usage: python3 tools/otcg/images.py WORKDIR OUTDIR [slug,slug...]   (resumable)
WORKDIR holds the tcgcsv mirror (c<category>/groups.json, p<group>.json). Writes OUTDIR/tcg/<productId>.webp
(longest side 600, WebP q80) and OUTDIR/ok_<slug>.txt (product ids that have a picture), OUTDIR/miss_<slug>.txt."""
import json, os, sys, io, time, urllib.request, concurrent.futures as cf
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from games import GAMES
W, OUT = sys.argv[1], sys.argv[2]
ONLY = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None
os.makedirs(os.path.join(OUT, 'tcg'), exist_ok=True)
UA = {'User-Agent': 'CobraKind/0.1 (catalogue images)'}
def get(u):
    for t in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)
            return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 404): return None
            time.sleep(2 + 3 * t)
        except Exception:
            time.sleep(2 + 3 * t)
    return None
def one(pid):
    dst = os.path.join(OUT, 'tcg', f'{pid}.webp')
    if os.path.exists(dst) and os.path.getsize(dst) > 0: return pid, True
    b = get(f'https://tcgplayer-cdn.tcgplayer.com/product/{pid}_in_1000x1000.jpg')
    if not b or len(b) < 1500: return pid, False
    try:
        im = Image.open(io.BytesIO(b)).convert('RGB')
        if im.size[0] < 60: return pid, False
        im.thumbnail((600, 600), Image.LANCZOS)
        im.save(dst + '.tmp', 'WEBP', quality=80, method=4); os.replace(dst + '.tmp', dst)
        return pid, True
    except Exception:
        return pid, False
for g in GAMES:
    slug, cat = g['slug'], g['cat']
    if ONLY and slug not in ONLY: continue
    okf = os.path.join(OUT, f'ok_{slug}.txt')
    if os.path.exists(okf): print(slug, 'done already', flush=True); continue
    ids = []
    for gr in json.load(open(f'{W}/c{cat}/groups.json'))['results']:
        ids += [p['productId'] for p in json.load(open(f"{W}/c{cat}/p{gr['groupId']}.json"))['results']]
    t0 = time.time(); ok, miss = [], []
    with cf.ThreadPoolExecutor(24) as ex:
        for k, (pid, good) in enumerate(ex.map(one, ids)):
            (ok if good else miss).append(pid)
            if k % 2000 == 0: print(slug, k, len(ids), f'{time.time()-t0:.0f}s', flush=True)
    open(os.path.join(OUT, f'miss_{slug}.txt'), 'w').write('\n'.join(map(str, miss)))
    open(okf, 'w').write('\n'.join(map(str, ok)))
    print(slug, 'ok', len(ok), 'missing', len(miss), f'{time.time()-t0:.0f}s', flush=True)
