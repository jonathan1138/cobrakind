"""Drawn v2 colour layouts for every retro game and pinball machine that has a real picture.
Reads the pictures straight from the work-folder zips (never committed), writes one compact string per item:
  C R n PAL(n x 3 hex) GRID(C*R index chars, 0-9a-b) TITLE(3) LEFT(3) FRAME(3)
Colours are 12-bit (#ABC = #AABBCC). Violet hues are moved to blue (house rule)."""
import sys, json, zipfile, io, re, colorsys
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image

CROP = {'snes': (0, 0, 1, .82), 'genesis': (0, .1, 1, 1), 'gameboy': (.15, 0, 1, 1), 'gbc': (.15, 0, 1, 1), 'gba': (.14, 0, 1, 1), 'psx': (.11, 0, 1, 1)}
CRIT = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 15, 1)

def novi(c):
    r, g, b = [x / 255 for x in c]; h, l, s = colorsys.rgb_to_hls(r, g, b)
    if 0.70 <= h <= 0.90 and s > 0.18: h = 0.62 if h < 0.80 else 0.97
    return np.array([round(x * 255) for x in colorsys.hls_to_rgb(h, l, s)], float)

def km(px, k):
    px = px.reshape(-1, 3).astype(np.float32)
    k = max(1, min(k, len(px)))
    _, lab, cen = cv2.kmeans(px, k, None, CRIT, 1, cv2.KMEANS_PP_CENTERS)
    n = np.bincount(lab.ravel(), minlength=k); return cen, n / n.sum()

def sat(c): mx, mn = max(c), min(c); return (mx - mn) / (mx + 1e-3)
def h3(c): c = np.clip(np.round(np.asarray(c, float) / 17), 0, 15).astype(int); return ''.join('%X' % v for v in c)

def layout(data, plat, vivid):
    full = np.array(Image.open(io.BytesIO(data)).convert('RGB'))
    H0, W0 = full.shape[:2]
    sc = 140 / max(H0, W0); full = cv2.resize(full, (max(8, round(W0 * sc)), max(8, round(H0 * sc))), interpolation=cv2.INTER_AREA)
    H0, W0 = full.shape[:2]
    x0, y0, x1, y1 = CROP.get(plat, (0, 0, 1, 1))
    im = cv2.GaussianBlur(full[int(y0 * H0):int(y1 * H0), int(x0 * W0):int(x1 * W0)], (0, 0), .8)
    h, w = im.shape[:2]
    if vivid: cols, rows = 8, 5
    else: cols, rows = (7, 5) if w > h * 1.15 else (5, 7) if h > w * 1.15 else (6, 6)
    grid = []
    for r in range(rows):
        for c in range(cols):
            cell = im[r * h // rows:(r + 1) * h // rows, c * w // cols:(c + 1) * w // cols]
            cen, sh = km(cell, 4 if vivid else 3)
            if vivid:
                def score(i):
                    cc = cen[i]; mx = max(cc)
                    return sh[i] ** .6 * (.25 + sat(cc) * mx / 255 + .35 * mx / 255) if sh[i] >= .12 else -1
                p = max(range(len(sh)), key=score); cc = 255 * (np.clip(cen[p], 0, 255) / 255) ** .82
            else: cc = cen[sh.argmax()]
            grid.append(novi(cc))
    m = max(2, min(h, w) // 40)
    ring = np.concatenate([im[:m].reshape(-1, 3), im[-m:].reshape(-1, 3), im[:, :m].reshape(-1, 3), im[:, -m:].reshape(-1, 3)])
    cen, sh = km(ring, 3); frame = novi(cen[sh.argmax()])
    top = im[: max(2, int(h * .32))]; e = max(2, w // 25)
    edge = np.concatenate([top[:max(2, top.shape[0] // 8)].reshape(-1, 3), top[:, :e].reshape(-1, 3), top[:, -e:].reshape(-1, 3)])
    ec, es = km(edge, 3); band = ec[es.argmax()]
    cen, sh = km(top, 6); bi = int(np.argmin([np.linalg.norm(c - band) for c in cen]))
    lum = lambda c: .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    best, bs = None, -1
    for i, (c, s) in enumerate(zip(cen, sh)):
        if i == bi or s < .03: continue
        v = (abs(lum(c) - lum(band)) / 255 + .6 * np.linalg.norm(c - band) / 441) * (.6 + sat(c)) * np.sqrt(s)
        if v > bs: best, bs = c, v
    if best is None: best = np.array([255, 255, 255.]) if lum(band) < 128 else np.array([20, 20, 20.])
    lc, ls = km(full[:, :max(3, W0 // 12)], 3)
    cand = [i for i in range(len(ls)) if ls[i] >= .2] or [int(ls.argmax())]
    left = novi(lc[max(cand, key=lambda i: sat(lc[i]))])
    # palette: up to 12 colours for the grid
    G = np.array(grid, np.float32)
    uniq = sorted(set(h3(c) for c in G))
    if len(uniq) <= 12:
        pal = uniq; idx = [pal.index(h3(c)) for c in G]
    else:
        _, lab, cen = cv2.kmeans(G, 12, None, CRIT, 2, cv2.KMEANS_PP_CENTERS)
        pal = [h3(c) for c in cen]; idx = list(lab.ravel())
    return f"{cols}{rows}{'%X' % len(pal)}{''.join(pal)}{''.join('%x' % i for i in idx)}{h3(novi(best))}{h3(left)}{h3(frame)}"

ZC = {}
def work(job):
    zp, name, key, plat, vivid = job
    try:
        z = ZC.get(zp) or ZC.setdefault(zp, zipfile.ZipFile(zp)); data = z.read(name)
        return key, layout(data, plat, vivid)
    except Exception as ex:
        return key, None

if __name__ == '__main__':
    CK = '/home/claude/cobrakind/'; BX = '/home/claude/work/boxart/'
    retro = json.load(open(CK + 'data/art/games.json'))
    pin = json.load(open(CK + 'data/art/pinball.json'))
    jobs = []
    for zn in ['boxart-web-part1.zip', 'boxart-web-part2.zip', 'boxart-web-part3.zip', 'boxart-web-part4.zip', 'boxart-games-tgdb.zip', 'boxart-pinball.zip']:
        with zipfile.ZipFile(BX + zn) as z:
            for n in z.namelist():
                m = re.match(r'games/([^/]+)/(\d+)\.webp$', n)
                if m and m.group(1) in retro and m.group(2) in retro[m.group(1)]:
                    jobs.append((BX + zn, n, f'g/{m.group(1)}/{m.group(2)}', m.group(1), False)); continue
                m = re.match(r'pinball/(\d+)\.webp$', n)
                if m and m.group(1) in pin: jobs.append((BX + zn, n, f'p/{m.group(1)}', None, True))
    seen = {}
    for j in jobs: seen[j[2]] = j          # last zip wins (tgdb fills come after the web parts)
    jobs = list(seen.values())
    print('jobs', len(jobs), flush=True)
    out = {}
    with Pool(2) as P:
        for k, (key, s) in enumerate(P.imap_unordered(work, jobs, chunksize=64)):
            if s: out[key] = s
            if k % 2000 == 0: print(k, flush=True)
    json.dump(out, open('/home/claude/work/drawn2/lay_all.json', 'w'))
    print('done', len(out), flush=True)
