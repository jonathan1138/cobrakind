import sys, os, glob, json, re, collections
sys.path.insert(0, '/home/claude/scripts')
from gbuild_common import *

# key, dat file, repo name (libretro-thumbnails style), gamedb folder, vgchartz code, metadat system name
PLATS = [
 ('ps2', 'ps2.dat', 'Sony_-_PlayStation_2', 'PS2', 'PS2', None),
 ('gba', 'gba.dat', 'Nintendo_-_Game_Boy_Advance', None, 'GBA', 'Nintendo_-_Game_Boy_Advance'),
 ('gc', 'gc.dat', 'Nintendo_-_GameCube', 'GC', 'GC', None),
 ('xbox', 'xbox.dat', 'Microsoft_-_Xbox', 'XBOX', 'XB', None),
 ('pokemini', 'pokemini.dat', 'Nintendo_-_Pokemon_Mini', None, None, None),
 ('nds', 'nds.dat', 'Nintendo_-_Nintendo_DS', None, 'DS', 'Nintendo_-_Nintendo_DS'),
 ('psp', 'psp.dat', 'Sony_-_PlayStation_Portable', 'PSP', 'PSP', 'Sony_-_PlayStation_Portable'),
 ('x360', 'x360.dat', 'Microsoft_-_Xbox_360', 'XBOX360', 'X360', None),
 ('ps3', 'ps3.dat', 'Sony_-_PlayStation_3', 'PS3', 'PS3', None),
 ('wii', 'wii.dat', 'Nintendo_-_Wii', 'Wii', 'Wii', None),
 ('3ds', '3ds.dat', 'Nintendo_-_Nintendo_3DS', None, '3DS', 'Nintendo_-_Nintendo_3DS'),
 ('vita', 'vita.dat', 'Sony_-_PlayStation_Vita', None, 'PSV', None),
]

def ns(s): return re.sub(r'[^A-Z0-9]', '', (s or '').upper())

def load_gdb(folder):
    out = {}
    for d in glob.glob(f'{SRC}/gdb/{folder}/games/*'):
        def rd(f):
            p = os.path.join(d, f)
            return open(p, encoding='utf-8', errors='replace').read().strip() if os.path.exists(p) else ''
        s = rd('serial.txt'); y = rd('release_date.txt')[:4]
        rec = {'y': int(y) if y.isdigit() else 0, 'p': rd('publisher.txt').split('\n')[0], 'd': rd('developer.txt').split('\n')[0], 'g': rd('genre.txt').split('\n')[0]}
        for k in {ns(s), ns(re.sub(r'^DL-', '', s))}:
            if k: out[k] = rec
    return out

def load_meta(sysname):
    by = collections.defaultdict(dict)
    for t in ['releaseyear', 'genre', 'publisher', 'developer', 'franchise']:
        p = f'{SRC}/dat/{t}-{sysname}.dat'
        if not os.path.exists(p): continue
        for e in parse_dat(p):
            v = e['f'].get(t)
            if not v: continue
            for k in [e['crc'], 'S' + ns(e['serial'])]:
                if k and k != 'S': by[k][t] = v
    return by

def build(key, datf, repo, gdbf, vcode, meta, vidx):
    E = parse_dat(f'{SRC}/dat/{datf}')
    G = load_gdb(gdbf) if gdbf else {}
    M = load_meta(meta) if meta else {}
    V = vidx.get(vcode, {}) if vcode else {}
    games = collections.OrderedDict()
    for e in E:
        t, reg, disc, skip = parse_name(e['name'])
        if skip or not t or RETRO_JUNK.search(t) or re.search(r'[A-Z]{2}\d{4}-[A-Z]{4}\d{5}', t): continue
        if key == 'vita' and not e['serial'].startswith('PCS'): continue
        if re.search(r'(Companion App|Theme\b|Avatar|Wallpaper|Soundtrack|Manual|Firmware|System Update|Network Update|Bonus Disc|Making of|Trailer|Video Disc)', t, re.I): continue
        g = games.setdefault(t, {'t': t, 'rel': collections.OrderedDict(), 'img': None, 'meta': {}})
        r = g['rel'].get(reg)
        if r is None:
            r = g['rel'][reg] = {'r': reg, 'rc': rc_of(reg), 's': e['serial'], 'dc': 1}
        r['dc'] = max(r['dc'], disc)
        if g['img'] is None or (rc_of(reg) == 'NA' and not g.get('imgna')):
            g['img'] = re.sub(r'\s*\(Disc \d+\)', '', e['name']) if False else e['name']
            if rc_of(reg) == 'NA': g['imgna'] = 1
        md = g['meta']
        for src in (M.get(e['crc'], {}), M.get('S' + ns(e['serial']), {})):
            for a, b in (('releaseyear', 'y'), ('genre', 'g'), ('publisher', 'p'), ('developer', 'd'), ('franchise', 'fr')):
                if src.get(a) and not md.get(b): md[b] = src[a]
        gd = G.get(ns(e['serial'])) or G.get(ns(re.sub(r'^DL-', '', e['serial'])))
        if gd:
            if gd['y'] and (not md.get('y') or (rc_of(reg) == 'NA')): md['y'] = md.get('y') if md.get('y') and int(str(md['y'])[:4]) <= gd['y'] else gd['y']
            for a in 'pdg':
                if gd[a] and not md.get(a): md[a] = gd[a]
    out = []
    for t in sorted(games, key=lambda s: (re.sub(r'^[^A-Za-z0-9]+', '', s).lower(), s)):
        g = games[t]; md = g['meta']
        v = V.get(norm(t))
        if v:
            vy = vyear(v)
            if vy and (not md.get('y') or vy < int(str(md['y'])[:4])): md['y'] = vy
            if not md.get('p') and v['publisher'] not in ('', 'Unknown'): md['p'] = v['publisher']
            if not md.get('d') and v['developer'] not in ('', 'Unknown'): md['d'] = v['developer']
            if not md.get('g') and v['genre'] not in ('Misc',): md['g'] = v['genre']
        rel = sorted(g['rel'].values(), key=lambda r: RC_ORDER[r['rc']])
        for r in rel:
            if r['dc'] == 1: del r['dc']
        o = {'t': t, 'rel': rel}
        y = str(md.get('y') or '')[:4]
        if y.isdigit() and 1990 < int(y) < 2030: o['y'] = int(y)
        if md.get('p'): o['p'] = md['p']
        if md.get('d'): o['d'] = md['d']
        gg = map_genre(md.get('g'))
        if gg: o['g'] = gg
        if md.get('fr'): o['fr'] = md['fr']
        o['img'] = re.sub(r'\.\w+$', '', g['img'] or '')
        o['_sales'] = float(v['total_sales']) if v and v['total_sales'] else 0
        out.append(o)
    for n, o in enumerate(out):
        o['i'] = f'{key}-{n+1}'
    return {'key': key, 'repo': repo, 'games': out}

if __name__ == '__main__':
    R, vidx = load_vgc()
    os.makedirs(f'{SRC}/out/p', exist_ok=True)
    for key, datf, repo, gdbf, vcode, meta in PLATS:
        if not os.path.exists(f'{SRC}/dat/{datf}'): print('missing', datf); continue
        d = build(key, datf, repo, gdbf, vcode, meta, vidx)
        G = d['games']
        print(key, len(G), 'rel', sum(len(g['rel']) for g in G), 'na', sum(1 for g in G if any(r['rc'] == 'NA' for r in g['rel'])),
              'y', sum(1 for g in G if 'y' in g), 'p', sum(1 for g in G if 'p' in g), 'g', sum(1 for g in G if 'g' in g), 'fr', sum(1 for g in G if 'fr' in g))
        json.dump(d, open(f'{SRC}/out/p/{key}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
