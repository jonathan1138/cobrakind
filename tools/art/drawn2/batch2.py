"""Drawn v2 colour layouts for every market that has real pictures, written in lazy-load groups:
  g/<platform>      games (retro and modern)   id = index
  pinball           pinball                    id = ipdb
  pk/<n>            Pokemon cards (16 buckets) id = set/number
  mtg/<n>           Magic cards (32 buckets)   id = set/collector number
Games/pinball string: C R n PAL GRID TITLE LEFT FRAME (see batch.py). Cards: C R n PAL GRID (art window only).
Colours only; pictures stay in the work folder."""
import json, zipfile, io, re, os, sys
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import batch as B

CASE = {'ps2', 'xbox', 'x360', 'ps3', 'wii', 'gc', 'nds', 'psp', '3ds', 'vita', 'wiiu', 'ps4', 'xone', 'switch', 'ps5', 'xsx', 'switch2'}
for k in CASE: B.CROP[k] = (0, .12, 1, 1)
CARDCROP = {'pk': (.08, .10, .92, .48), 'mtg': (.08, .11, .92, .55)}
def bucket(s, n): return sum(ord(c) for c in s) % n

def card(data, kind):
    full = np.array(Image.open(io.BytesIO(data)).convert('RGB'))
    H0, W0 = full.shape[:2]; sc = 160 / max(H0, W0)
    full = cv2.resize(full, (max(8, round(W0 * sc)), max(8, round(H0 * sc))), interpolation=cv2.INTER_AREA); H0, W0 = full.shape[:2]
    x0, y0, x1, y1 = CARDCROP[kind]
    im = cv2.GaussianBlur(full[int(y0 * H0):int(y1 * H0), int(x0 * W0):int(x1 * W0)], (0, 0), .8)
    h, w = im.shape[:2]; cols, rows = 5, 3; grid = []
    for r in range(rows):
        for c in range(cols):
            cell = im[r * h // rows:(r + 1) * h // rows, c * w // cols:(c + 1) * w // cols]
            cen, sh = B.km(cell, 3); grid.append(B.novi(cen[sh.argmax()]))
    G = np.array(grid, np.float32); uniq = sorted(set(B.h3(c) for c in G))
    if len(uniq) <= 8: pal = uniq; idx = [pal.index(B.h3(c)) for c in G]
    else:
        _, lab, cen = cv2.kmeans(G, 8, None, B.CRIT, 2, cv2.KMEANS_PP_CENTERS); pal = [B.h3(c) for c in cen]; idx = list(lab.ravel())
    return f"{cols}{rows}{'%X' % len(pal)}{''.join(pal)}{''.join('%x' % i for i in idx)}"

ZC = {}
def work(job):
    src, name, group, ident, kind, plat = job
    try:
        if src.endswith('.zip'): z = ZC.get(src) or ZC.setdefault(src, zipfile.ZipFile(src)); data = z.read(name)
        else: data = open(os.path.join(src, name), 'rb').read()
        s = card(data, kind) if kind in ('pk', 'mtg') else B.layout(data, plat, kind == 'pin')
        return group, ident, s
    except Exception:
        return group, ident, None

if __name__ == '__main__':
    CK = '/home/claude/cobrakind/'; BX = '/home/claude/work/boxart/'; CD = '/home/claude/work/cards/'
    retro = json.load(open(CK + 'data/art/games.json')); modern = json.load(open(CK + 'data/art/games_modern.json'))
    pin = json.load(open(CK + 'data/art/pinball.json')); pk = json.load(open(CK + 'data/art/pokemon.json')); mt = json.load(open(CK + 'data/art/mtg.json'))
    jobs = {}
    for zn in ['boxart-web-part1.zip', 'boxart-web-part2.zip', 'boxart-web-part3.zip', 'boxart-web-part4.zip', 'boxart-games-tgdb.zip', 'boxart-modern.zip', 'boxart-pinball.zip']:
        with zipfile.ZipFile(BX + zn) as z:
            for n in z.namelist():
                m = re.match(r'games/([^/]+)/(\d+)\.webp$', n)
                if m:
                    k, i = m.groups(); art = modern if zn == 'boxart-modern.zip' else retro
                    if k in art and i in art[k]: jobs[('g/' + k, i)] = (BX + zn, n, 'g/' + k, i, 'game', k)
                    continue
                m = re.match(r'pinball/(\d+)\.webp$', n)
                if m and m.group(1) in pin: jobs[('pinball', m.group(1))] = (BX + zn, n, 'pinball', m.group(1), 'pin', None)
    fix = lambda x: re.sub(r'[^A-Za-z0-9._-]', '_', str(x))
    for sid, cards in pk.items():
        for n in cards:
            f = f'pokemon/{sid}/{fix(n)}.webp'
            if os.path.exists(CD + f): g = f'pk/{bucket(sid, 16)}'; jobs[(g, f'{sid}/{n}')] = (CD, f, g, f'{sid}/{n}', 'pk', None)
    for code, cards in mt.items():
        for cn in cards:
            f = f'mtg/{code}/{fix(cn)}.webp'
            if os.path.exists(CD + f): g = f'mtg/{bucket(code, 32)}'; jobs[(g, f'{code}/{cn}')] = (CD, f, g, f'{code}/{cn}', 'mtg', None)
    jobs = list(jobs.values()); print('jobs', len(jobs), flush=True)
    out = {}
    with Pool(2) as P:
        for k, (g, i, s) in enumerate(P.imap_unordered(work, jobs, chunksize=96)):
            if s: out.setdefault(g, {})[i] = s
            if k % 5000 == 0: print(k, flush=True)
    od = CK + 'data/art/v2/'
    for g, d in out.items():
        os.makedirs(os.path.dirname(od + g + '.json'), exist_ok=True)
        json.dump(d, open(od + g + '.json', 'w'), separators=(',', ':'))
    print('done', {g: len(d) for g, d in sorted(out.items())}, flush=True)
