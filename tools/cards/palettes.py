"""Colours for the drawn cards: for every stored Pokémon and Magic scan, the frame colour and three art colours
(same picker as the box-art pipeline). Updates data/art/pokemon.json -> {set: {num: [tcgdex id, frame, a0, a1, a2]}}
and data/art/mtg.json -> {set: {cn: [flag, frame, a0, a1, a2]}} (flag 1 | 2 | 'L').
Usage: python3 tools/cards/palettes.py CARDSDIR   (run from the repo root)"""
import json, os, re, sys, colorsys, concurrent.futures as cf
from PIL import Image
W = sys.argv[1]
def hx(c): return '#%02X%02X%02X' % tuple(c)
def top(im, n, minsep=2500, satw=False):
    q = im.quantize(colors=12, method=Image.Quantize.MEDIANCUT); Pl = q.getpalette(); cnt = q.getcolors()
    def score(t):
        k, ix = t; c = Pl[ix*3:ix*3+3]; h, l, s = colorsys.rgb_to_hls(*[x/255 for x in c]); return k*(0.35+s*(1-abs(l-.5)*1.2)) if satw else k
    out = []
    for k, ix in sorted(cnt, key=score, reverse=True):
        c = tuple(Pl[ix*3:ix*3+3])
        if all(sum((a-b)**2 for a, b in zip(c, o)) > minsep for o in out): out.append(c)
        if len(out) == n: break
    return out
fn = lambda x: re.sub(r'[^A-Za-z0-9._-]', '_', str(x))
def one(a):
    p, box = a
    try:
        im = Image.open(p).convert('RGB'); W_, H = im.size
        fr = top(im.crop((int(W_*.04), int(H*.03), int(W_*.96), int(H*.09))).resize((60, 8)), 1)[0]
        art = im.crop(tuple(int(v) for v in (W_*box[0], H*box[1], W_*box[2], H*box[3]))); art.thumbnail((64, 64))
        ac = top(art, 4, satw=True)[:3]
        while len(ac) < 3: ac.append((40, 40, 48) if len(ac) % 2 else (230, 225, 210))
        return p, [hx(fr)] + [hx(c) for c in ac]
    except Exception: return p, None
PK = json.load(open('data/art/pokemon.json')); MT = json.load(open('data/art/mtg.json'))
jobs = [(f'{W}/pokemon/{s}/{fn(n)}.webp', (.1, .1, .9, .47)) for s, d in PK.items() for n in d] + \
       [(f'{W}/mtg/{s}/{fn(c)}.webp', (.09, .11, .91, .55)) for s, d in MT.items() for c in d]
R = {}
with cf.ProcessPoolExecutor(8) as ex:
    for k, (p, v) in enumerate(ex.map(one, jobs, chunksize=64)):
        if v: R[p] = v
        if k % 20000 == 0: print(k, 'of', len(jobs), flush=True)
for s, d in PK.items():
    for n, v in list(d.items()):
        tid = v if isinstance(v, str) else v[0]; d[n] = [tid] + R.get(f'{W}/pokemon/{s}/{fn(n)}.webp', ['#555555', '#777777', '#999999', '#BBBBBB'])
for s, d in MT.items():
    for c, v in list(d.items()):
        fl = v if not isinstance(v, list) else v[0]; d[c] = [fl] + R.get(f'{W}/mtg/{s}/{fn(c)}.webp', ['#555555', '#777777', '#999999', '#BBBBBB'])
json.dump(PK, open('data/art/pokemon.json', 'w'), separators=(',', ':')); json.dump(MT, open('data/art/mtg.json', 'w'), separators=(',', ':'))
print('done', len(R), 'of', len(jobs))
