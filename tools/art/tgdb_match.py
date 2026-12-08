"""Match games that have no box art yet to TheGamesDB (its public database file, cdn.thegamesdb.net/json/database-latest.json).
Usage: python3 tools/art/tgdb_match.py DBJSON OUTJSON   (run from the repo root)
Writes {key: {index: [tgdb_id, boxart filename, how]}} for games missing from data/art/games.json and games_modern.json.
how: e = same title and year within 1, t = same title, f = close title (difflib >= .92, flagged for checking)."""
import json, sys, re, difflib, unicodedata, collections
DB, OUT = sys.argv[1], sys.argv[2]
TG = {'odyssey': 'Magnavox Odyssey 1', 'channel_f': 'Fairchild Channel F', 'studio2': 'RCA Studio II', 'atari2600': 'Atari 2600', 'astrocade': 'Bally Astrocade',
 'odyssey2': 'Magnavox Odyssey 2', 'vc4000': 'Interton VC 4000', 'intellivision': 'Intellivision', 'creativision': 'VTech CreatiVision', 'arcadia2001': 'Emerson Arcadia 2001',
 'atari5200': 'Atari 5200', 'colecovision': 'Colecovision', 'vectrex': 'Vectrex', 'adventurevision': 'Entex Adventure Vision', 'pv1000': 'Casio PV-1000',
 'sg1000': 'SEGA SG-1000', 'nes': 'Nintendo Entertainment System (NES)', 'scv': 'Epoch Super Cassette Vision', 'fds': 'Famicom Disk System', 'sms': 'Sega Master System',
 'atari7800': 'Atari 7800', 'tg16': 'TurboGrafx 16', 'tgcd': 'TurboGrafx CD', 'genesis': ['Sega Genesis', 'Sega Mega Drive'], 'gameboy': 'Nintendo Game Boy', 'lynx': 'Atari Lynx',
 'neogeo': 'Neo Geo', 'gamegear': 'Sega Game Gear', 'snes': 'Super Nintendo (SNES)', 'cdi': 'Philips CD-i', 'segacd': 'Sega CD', 'supervision': 'Watara Supervision',
 '3do': '3DO', 'jaguar': 'Atari Jaguar', '32x': 'Sega 32X', 'neogeocd': 'Neo Geo CD', 'pcfx': 'PC-FX', 'saturn': 'Sega Saturn', 'psx': 'Sony Playstation',
 'jaguarcd': 'Atari Jaguar CD', 'virtualboy': 'Nintendo Virtual Boy', 'loopy': 'Casio Loopy', 'n64': 'Nintendo 64', 'gamecom': 'Game.com', 'gbc': 'Nintendo Game Boy Color',
 'ngp': 'Neo Geo Pocket', 'ngpc': 'Neo Geo Pocket Color', 'wonderswan': 'WonderSwan', 'dreamcast': 'Sega Dreamcast', 'wsc': 'WonderSwan Color', 'ps2': 'Sony Playstation 2',
 'gba': 'Nintendo Game Boy Advance', 'gc': 'Nintendo GameCube', 'xbox': 'Microsoft Xbox', 'pokemini': 'Nintendo Pokémon Mini', 'ngage': 'N-Gage', 'nds': 'Nintendo DS',
 'psp': 'Sony Playstation Portable', 'x360': 'Microsoft Xbox 360', 'ps3': 'Sony Playstation 3', 'wii': 'Nintendo Wii', '3ds': 'Nintendo 3DS', 'vita': 'Sony Playstation Vita',
 'wiiu': 'Nintendo Wii U', 'ps4': 'Sony Playstation 4', 'xone': 'Microsoft Xbox One', 'switch': 'Nintendo Switch', 'ps5': 'Sony Playstation 5', 'xsx': 'Microsoft Xbox Series X',
 'switch2': 'Nintendo Switch 2'}
def norm(s):
    s = unicodedata.normalize('NFKD', s.replace('&amp;', '&').replace('&#039;', "'")).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\s*[\(\[].*?[\)\]]', '', s)
    s = re.sub(r'\s*[-–:]\s*nintendo switch 2 edition$', '', s)
    s = s.replace('&', ' and ')
    s = re.sub(r'^the |, the\b', '', s.strip())
    return re.sub(r'[^a-z0-9]', '', s)
D = json.load(open(DB)); PLAT = {v['name']: int(k) for k, v in D['include']['platform']['data'].items()}
BOX = D['include']['boxart']['data']
def front(gid):
    L = [b for b in BOX.get(str(gid), []) if b['type'] == 'boxart' and b['side'] == 'front']
    return L[0]['filename'] if L else None
byp = collections.defaultdict(lambda: collections.defaultdict(list))
for g in D['data']['games']:
    byp[g['platform']][norm(g['game_title'])].append(g)
have = {}
for f in ('data/art/games.json', 'data/art/games_modern.json'):
    for k, v in json.load(open(f)).items(): have.setdefault(k, set()).update(v)
out = {}; cnt = collections.Counter()
for key, names in TG.items():
    pids = [PLAT[n] for n in ([names] if isinstance(names, str) else names) if n in PLAT]
    T = collections.defaultdict(list)
    for pid in pids:
        for n, L in byp[pid].items(): T[n] += [g for g in L if front(g['id'])]
    keys = list(T)
    G = json.load(open(f'data/p/{key}.json'))['games']
    for i, g in enumerate(G):
        if str(i) in have.get(key, ()): continue
        n = norm(g['t']); c = T.get(n); how = 't'
        if c:
            y = g.get('y') or 0
            near = [x for x in c if y and x.get('release_date') and abs(int(x['release_date'][:4]) - y) <= 1]
            if near: c, how = near, 'e'
        else:
            m = difflib.get_close_matches(n, keys, 1, .92) if len(n) > 6 else []
            if m: c, how = T[m[0]], 'f'
        if not c: cnt['none'] += 1; continue
        x = c[0]; out.setdefault(key, {})[str(i)] = [x['id'], front(x['id']), how]; cnt[how] += 1
json.dump(out, open(OUT, 'w'))
print(cnt, {k: len(v) for k, v in out.items()})
