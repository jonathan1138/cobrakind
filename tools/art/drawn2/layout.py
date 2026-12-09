"""Colour layout of a real picture: only colours and where they sit, never the artwork.
grid  : cols x rows cells, each the cell's main colour (largest colour cluster)
title : the stand-out colour in the top band (for the drawn title), and its band colour
frame : the colour just inside the edge (box frame / backglass border)
Violet hues are moved to blue (house rule: no violet)."""
import json, sys, colorsys
import numpy as np, cv2
from PIL import Image

def novi(rgb):
    r, g, b = [c / 255 for c in rgb]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if 0.70 <= h <= 0.90 and s > 0.18:      # ~252°..324°: violet / purple / magenta-violet
        h = 0.62 if h < 0.80 else 0.97      # to blue, or to red-pink side
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return tuple(int(round(c * 255)) for c in (r, g, b))

def hx(c): c = novi(c); return '#%02X%02X%02X' % c

def main_col(px, k=3):
    px = px.reshape(-1, 3).astype(np.float32)
    if len(px) > 4000: px = px[np.random.RandomState(1).choice(len(px), 4000, replace=False)]
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1)
    _, lab, cen = cv2.kmeans(px, k, None, crit, 2, cv2.KMEANS_PP_CENTERS)
    n = np.bincount(lab.ravel(), minlength=k)
    return cen, n / n.sum()

CROP = {'snes': (0, 0, 1, .82), 'genesis': (0, .1, 1, 1), 'gameboy': (.15, 0, 1, 1), 'gbc': (.15, 0, 1, 1), 'gba': (.14, 0, 1, 1), 'psx': (.11, 0, 1, 1)}

def layout(path, cols, rows, vivid=False, plat=None):
    full = np.array(Image.open(path).convert('RGB'))
    H0, W0 = full.shape[:2]
    x0, y0, x1, y1 = CROP.get(plat, (0, 0, 1, 1))
    im = full[int(y0 * H0):int(y1 * H0), int(x0 * W0):int(x1 * W0)]
    h, w = im.shape[:2]
    if cols is None:  # follow the picture's shape
        cols, rows = (7, 5) if w > h * 1.15 else (5, 7) if h > w * 1.15 else (6, 6)
    im = cv2.GaussianBlur(im, (0, 0), 1.2)
    grid = []
    for r in range(rows):
        for c in range(cols):
            cell = im[r * h // rows:(r + 1) * h // rows, c * w // cols:(c + 1) * w // cols]
            cen, share = main_col(cell, 4 if vivid else 3)
            if vivid:  # backglasses: dark grounds with bright art; favour the bright, saturated colour that has real area
                def score(i):
                    c = cen[i]; mx, mn = max(c), min(c); sat = (mx - mn) / (mx + 1e-3)
                    return share[i] ** .6 * (0.25 + sat * (mx / 255) + .35 * mx / 255) if share[i] >= .12 else -1
                pick = max(range(len(share)), key=score)
            else: pick = share.argmax()
            cc = cen[pick]
            if vivid: cc = 255 * (np.clip(cc, 0, 255) / 255) ** .82   # lift dark backglasses a touch
            grid.append(hx(tuple(int(x) for x in cc)))
    # frame: thin ring just inside the edge
    m = max(3, min(h, w) // 40)
    ring = np.concatenate([im[:m].reshape(-1, 3), im[-m:].reshape(-1, 3), im[:, :m].reshape(-1, 3), im[:, -m:].reshape(-1, 3)])
    cen, share = main_col(ring)
    frame = hx(tuple(int(x) for x in cen[share.argmax()]))
    # title band: top 32%; band colour = main, title colour = most contrasting cluster with real area
    top = im[: int(h * .32)]
    th = top.shape[0]; e = max(3, w // 25)
    edge = np.concatenate([top[:max(3, th // 8)].reshape(-1, 3), top[:, :e].reshape(-1, 3), top[:, -e:].reshape(-1, 3)])
    ec, es = main_col(edge)
    band = ec[es.argmax()]
    cen, share = main_col(top, 6)
    bi = int(np.argmin([np.linalg.norm(c - band) for c in cen]))
    def lum(c): return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    def sat(c): mx, mn = max(c), min(c); return (mx - mn) / (mx + 1e-3)
    best, bs = None, -1
    for i, (c, s) in enumerate(zip(cen, share)):
        if i == bi or s < .03: continue
        sc = (abs(lum(c) - lum(band)) / 255 + .6 * np.linalg.norm(c - band) / 441) * (0.6 + sat(c)) * np.sqrt(s)
        if sc > bs: best, bs = c, sc
    if best is None: best = np.array([255, 255, 255]) if lum(band) < 128 else np.array([20, 20, 20])
    lc, ls = main_col(full[:, : max(4, W0 // 12)])
    def sat3(c): mx, mn = max(c), min(c); return (mx - mn) / (mx + 1e-3)
    cand = [i for i in range(len(ls)) if ls[i] >= .2] or [int(ls.argmax())]
    left = hx(tuple(int(x) for x in lc[max(cand, key=lambda i: sat3(lc[i]))]))
    return {'left': left, 'grid': grid, 'cols': cols, 'rows': rows, 'frame': frame,
            'band': hx(tuple(int(x) for x in band)), 'title': hx(tuple(int(x) for x in best))}

if __name__ == '__main__':
    items = json.load(open(sys.argv[1]))
    out = {}
    for it in items:
        cols, rows = (None, None) if it['kind'] == 'game' else (8, 5)
        out[it['id']] = layout(it['src'], cols, rows, vivid=it['kind'] == 'pin', plat=it.get('plat'))
    json.dump(out, open(sys.argv[2], 'w'), indent=0)
    print(len(out))
