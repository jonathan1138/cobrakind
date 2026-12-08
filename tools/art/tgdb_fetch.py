"""Download the TheGamesDB front box art found by tgdb_match.py, make the web copies and colours, and merge into
data/art/games.json (retro) and data/art/games_modern.json (modern). Resumable: files already downloaded are kept.
Usage: python3 tools/art/tgdb_fetch.py MATCHJSON WORKDIR   (run from the repo root)
Web copies go to /home/claude/work/boxart/web/<key>/<i>.webp (retro) and web_modern/<key>/<i>.webp (modern)."""
import json, os, sys, time, urllib.request, concurrent.futures as cf
from PIL import Image
M = json.load(open(sys.argv[1])); W = sys.argv[2]
BASE = 'https://cdn.thegamesdb.net/images/medium/'
MODERN = {p['key'] for p in json.load(open('data/platforms.json')) if p.get('mk') == 'modern'}
OUT = {True: '/home/claude/work/boxart/web_modern', False: '/home/claude/work/boxart/web'}
jobs = [(k, i, v) for k, d in M.items() for i, v in d.items()]
def dl(j):
    k, i, v = j; p = f'{W}/img/{k}/{i}.jpg'
    if os.path.exists(p) and os.path.getsize(p) > 2000: return j, p
    os.makedirs(os.path.dirname(p), exist_ok=True)
    for t in range(3):
        try:
            req = urllib.request.Request(BASE + v[1], headers={'User-Agent': 'CobraKind/0.1 (catalogue images; contact via cobrakind)'})
            data = urllib.request.urlopen(req, timeout=60).read()
            open(p, 'wb').write(data); return j, p
        except Exception as e:
            time.sleep(2 + 3 * t)
    return j, None
got = []; n = 0
with cf.ThreadPoolExecutor(8) as ex:
    for j, p in ex.map(dl, jobs):
        n += 1
        if p: got.append((j, p))
        if n % 500 == 0: print('downloaded', n, 'of', len(jobs), flush=True)
print('downloaded', len(got), 'of', len(jobs), flush=True)
import colorsys, types
def _hx(c): return '#%02X%02X%02X' % tuple(c)
def _top(im, n, minsep=2500, satw=False):
    q = im.quantize(colors=12, method=Image.Quantize.MEDIANCUT); Pl = q.getpalette(); cnt = q.getcolors()
    def score(t):
        k, ix = t; c = Pl[ix * 3:ix * 3 + 3]; h, l, s = colorsys.rgb_to_hls(*[x / 255 for x in c]); return k * (0.35 + s * (1 - abs(l - .5) * 1.2)) if satw else k
    out = []
    for k, ix in sorted(cnt, key=score, reverse=True):
        c = tuple(Pl[ix * 3:ix * 3 + 3])
        if all(sum((a - b) ** 2 for a, b in zip(c, o)) > minsep for o in out): out.append(c)
        if len(out) == n: break
    return out
P0 = types.SimpleNamespace(top_cols=_top, hx=_hx)  # same colour picker as the retro pipeline (process.py)
def one(a):
    (k, i, v), p = a
    try:
        im = Image.open(p).convert('RGB'); Wd, H = im.size
        od = f'{OUT[k in MODERN]}/{k}'; os.makedirs(od, exist_ok=True)
        w = im.copy(); w.thumbnail((400, 560), Image.LANCZOS); w.save(f'{od}/{i}.webp', 'WEBP', quality=80, method=4)
        r = int(min(Wd, H) * .06); o = int(min(Wd, H) * .025)
        strips = [im.crop((o, o, o + r, H - o)), im.crop((Wd - o - r, o, Wd - o, H - o)), im.crop((o, H - o - r, Wd - o, H - o))]
        st = Image.new('RGB', (r * 3, H - 2 * o)); st.paste(strips[0], (0, 0)); st.paste(strips[1], (r, 0)); st.paste(strips[2].resize((H - 2 * o, r)).rotate(90, expand=True), (2 * r, 0)); st.thumbnail((80, 80))
        fr = P0.top_cols(st, 1)[0]
        art = im.crop((int(Wd * .15), int(H * .3), int(Wd * .85), int(H * .88))); art.thumbnail((80, 80))
        ac = [c for c in P0.top_cols(art, 5, satw=True) if sum((x - y) ** 2 for x, y in zip(c, fr)) > 2500][:3]
        while len(ac) < 3: ac.append((40, 40, 48) if len(ac) % 2 else (230, 225, 210))
        return k, i, [v[2], P0.hx(fr)] + [P0.hx(c) for c in ac] + [f'tgdb:{v[0]}']
    except Exception:
        return k, i, None
R = {True: json.load(open('data/art/games_modern.json')), False: json.load(open('data/art/games.json'))}
ok = bad = 0
with cf.ProcessPoolExecutor(6) as ex:
    for k, i, v in ex.map(one, got, chunksize=16):
        if v: R[k in MODERN].setdefault(k, {})[i] = v; ok += 1
        else: bad += 1
json.dump(R[True], open('data/art/games_modern.json', 'w'), separators=(',', ':'))
json.dump(R[False], open('data/art/games.json', 'w'), separators=(',', ':'))
print('processed', ok, 'failed', bad)
