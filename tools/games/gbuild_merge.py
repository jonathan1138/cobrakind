import sys, os, json, re, collections, shutil
sys.path.insert(0, '/home/claude/scripts')
from gbuild_common import *

OUT = f'{SRC}/out'
DST = '/home/claude/cobrakind/data'
ORIG = f'{SRC}/orig'   # untouched copies of the site's data before this change

def hw(*L): return [{'n': n, 'k': k, 'y': y} for n, k, y in L]
C, H, A, AO, CT = 'console', 'handheld', 'accessory', 'add-on', 'controller'
NEW = [
 # key, name, maker, short, year, kind, gen, src, market, hardware
 ('ps2', 'Sony PlayStation 2', 'Sony', 'PlayStation 2', 2000, C, 6, 'redump', 'retro', hw(('PlayStation 2 (SCPH-30001)', C, 2000), ('PlayStation 2 Slim (SCPH-70001)', C, 2004), ('PlayStation 2 Slim (SCPH-90001)', C, 2007), ('PSX (DESR)', C, 2003), ('DualShock 2', CT, 2000), ('Memory Card (8MB)', A, 2000), ('Multitap', A, 2000), ('Network Adaptor', AO, 2002), ('Hard Disk Drive (40GB)', AO, 2002), ('EyeToy', A, 2003))),
 ('gba', 'Game Boy Advance', 'Nintendo', 'Game Boy Advance', 2001, H, 6, 'nointro', 'retro', hw(('Game Boy Advance', H, 2001), ('Game Boy Advance SP (AGS-001)', H, 2003), ('Game Boy Advance SP (AGS-101)', H, 2005), ('Game Boy micro', H, 2005), ('e-Reader', AO, 2002), ('Game Link Cable', A, 2001), ('Wireless Adapter', A, 2004))),
 ('gc', 'Nintendo GameCube', 'Nintendo', 'GameCube', 2001, C, 6, 'redump', 'retro', hw(('GameCube (DOL-001)', C, 2001), ('GameCube (DOL-101)', C, 2004), ('Panasonic Q', C, 2001), ('GameCube Controller', CT, 2001), ('WaveBird', CT, 2002), ('DK Bongos', CT, 2004), ('Memory Card 251', A, 2002), ('Broadband Adapter', AO, 2002), ('Game Boy Player', AO, 2003))),
 ('xbox', 'Microsoft Xbox', 'Microsoft', 'Xbox', 2001, C, 6, 'redump', 'retro', hw(('Xbox', C, 2001), ('Xbox Controller (Duke)', CT, 2001), ('Xbox Controller S', CT, 2002), ('Memory Unit', A, 2001), ('DVD Movie Playback Kit', A, 2001), ('Xbox Live Communicator', A, 2002), ('System Link Cable', A, 2001))),
 ('pokemini', 'Pokémon mini', 'Nintendo', 'Pokémon mini', 2001, H, 6, 'nointro', 'retro', hw(('Pokémon mini', H, 2001))),
 ('ngage', 'Nokia N-Gage', 'Nokia', 'N-Gage', 2003, H, 6, 'vgchartz', 'retro', hw(('N-Gage', H, 2003), ('N-Gage QD', H, 2004))),
 ('nds', 'Nintendo DS', 'Nintendo', 'DS', 2004, H, 7, 'nointro', 'retro', hw(('Nintendo DS', H, 2004), ('Nintendo DS Lite', H, 2006), ('Nintendo DSi', H, 2008), ('Nintendo DSi XL', H, 2009), ('Rumble Pak', AO, 2006), ('Wi-Fi USB Connector', A, 2005))),
 ('psp', 'Sony PSP', 'Sony', 'PSP', 2004, H, 7, 'redump', 'retro', hw(('PSP-1000', H, 2004), ('PSP-2000', H, 2007), ('PSP-3000', H, 2008), ('PSP Go', H, 2009), ('PSP Street (E1000)', H, 2011), ('Memory Stick PRO Duo', A, 2004), ('Go!Cam', A, 2007))),
 ('x360', 'Microsoft Xbox 360', 'Microsoft', 'Xbox 360', 2005, C, 7, 'redump', 'retro', hw(('Xbox 360', C, 2005), ('Xbox 360 Elite', C, 2007), ('Xbox 360 S', C, 2010), ('Xbox 360 E', C, 2013), ('Xbox 360 Wireless Controller', CT, 2005), ('Kinect', AO, 2010), ('HD DVD Player', AO, 2006), ('Wireless Network Adapter', A, 2006))),
 ('ps3', 'Sony PlayStation 3', 'Sony', 'PlayStation 3', 2006, C, 7, 'redump', 'retro', hw(('PlayStation 3 (60GB)', C, 2006), ('PlayStation 3 (80GB)', C, 2007), ('PlayStation 3 Slim', C, 2009), ('PlayStation 3 Super Slim', C, 2012), ('Sixaxis', CT, 2006), ('DualShock 3', CT, 2007), ('PlayStation Move', CT, 2010), ('PlayStation Eye', A, 2007), ('PlayTV', AO, 2008))),
 ('wii', 'Nintendo Wii', 'Nintendo', 'Wii', 2006, C, 7, 'redump', 'retro', hw(('Wii (RVL-001)', C, 2006), ('Wii Family Edition', C, 2011), ('Wii Mini', C, 2012), ('Wii Remote', CT, 2006), ('Nunchuk', CT, 2006), ('Classic Controller', CT, 2006), ('Classic Controller Pro', CT, 2009), ('Wii Remote Plus', CT, 2010), ('Wii MotionPlus', AO, 2009), ('Wii Balance Board', A, 2007), ('Wii Zapper', A, 2007), ('Wii Wheel', A, 2008))),
 ('3ds', 'Nintendo 3DS', 'Nintendo', '3DS', 2011, H, 8, 'nointro', 'modern', hw(('Nintendo 3DS', H, 2011), ('Nintendo 3DS XL', H, 2012), ('Nintendo 2DS', H, 2013), ('New Nintendo 3DS', H, 2014), ('New Nintendo 3DS XL', H, 2014), ('New Nintendo 2DS XL', H, 2017), ('Circle Pad Pro', AO, 2011))),
 ('vita', 'PlayStation Vita', 'Sony', 'PS Vita', 2011, H, 8, 'nointro', 'modern', hw(('PS Vita (PCH-1000)', H, 2011), ('PS Vita Slim (PCH-2000)', H, 2013), ('PlayStation TV', C, 2013), ('PS Vita Memory Card', A, 2011))),
 ('wiiu', 'Nintendo Wii U', 'Nintendo', 'Wii U', 2012, C, 8, 'vgchartz', 'modern', hw(('Wii U Basic (8GB)', C, 2012), ('Wii U Deluxe (32GB)', C, 2012), ('Wii U GamePad', CT, 2012), ('Wii U Pro Controller', CT, 2012))),
 ('ps4', 'PlayStation 4', 'Sony', 'PS4', 2013, C, 8, 'vgchartz', 'modern', hw(('PlayStation 4', C, 2013), ('PlayStation 4 Slim', C, 2016), ('PlayStation 4 Pro', C, 2016), ('DualShock 4', CT, 2013), ('PlayStation Camera', A, 2013), ('PlayStation VR', AO, 2016), ('PlayStation VR Aim Controller', CT, 2017))),
 ('xone', 'Xbox One', 'Microsoft', 'Xbox One', 2013, C, 8, 'vgchartz', 'modern', hw(('Xbox One', C, 2013), ('Xbox One S', C, 2016), ('Xbox One X', C, 2017), ('Xbox One S All-Digital', C, 2019), ('Xbox One Controller', CT, 2013), ('Xbox Elite Controller', CT, 2015), ('Xbox Adaptive Controller', CT, 2018), ('Kinect for Xbox One', AO, 2013))),
 ('switch', 'Nintendo Switch', 'Nintendo', 'Switch', 2017, C, 8, 'nintendo', 'modern', hw(('Nintendo Switch', C, 2017), ('Nintendo Switch (longer battery)', C, 2019), ('Nintendo Switch Lite', H, 2019), ('Nintendo Switch OLED', C, 2021), ('Joy-Con', CT, 2017), ('Pro Controller', CT, 2017), ('Poké Ball Plus', CT, 2018), ('Nintendo Labo', A, 2018))),
 ('ps5', 'PlayStation 5', 'Sony', 'PS5', 2020, C, 9, 'store', 'modern', hw(('PlayStation 5', C, 2020), ('PlayStation 5 Digital Edition', C, 2020), ('PlayStation 5 Slim', C, 2023), ('PlayStation 5 Pro', C, 2024), ('DualSense', CT, 2020), ('DualSense Edge', CT, 2023), ('PlayStation VR2', AO, 2023), ('PlayStation Portal', A, 2023), ('Pulse 3D Headset', A, 2020))),
 ('xsx', 'Xbox Series X|S', 'Microsoft', 'Xbox Series', 2020, C, 9, 'store', 'modern', hw(('Xbox Series X', C, 2020), ('Xbox Series S', C, 2020), ('Xbox Series S (1TB)', C, 2023), ('Xbox Series X Digital', C, 2024), ('Xbox Wireless Controller', CT, 2020), ('Xbox Elite Controller Series 2', CT, 2019), ('Storage Expansion Card', A, 2020))),
 ('switch2', 'Nintendo Switch 2', 'Nintendo', 'Switch 2', 2025, C, 9, 'wikipedia', 'modern', hw(('Nintendo Switch 2', C, 2025), ('Joy-Con 2', CT, 2025), ('Switch 2 Pro Controller', CT, 2025), ('Nintendo Switch 2 Camera', A, 2025), ('GameCube Controller (Switch 2)', CT, 2025))),
]

# series that the old catalog does not have yet: name -> title prefixes (normalized match on word boundary)
NEWFR = ['Call of Duty', 'Grand Theft Auto', 'Halo', 'Resident Evil', 'Kingdom Hearts', 'Persona', 'Gran Turismo', 'Tekken', 'Silent Hill', 'God of War',
 'Uncharted', 'Ratchet & Clank', 'Jak and Daxter', 'Sly Cooper', 'Gears of War', 'Forza', 'Fable', 'Assassin\'s Creed', 'Battlefield', 'Need for Speed',
 'Far Cry', 'Tomb Raider', 'Guitar Hero', 'Rock Band', 'Monster Hunter', 'Yakuza', 'Like a Dragon', 'Splatoon', 'Xenoblade', 'Animal Crossing',
 'Super Smash Bros.', 'Mario Kart', 'Mario Party', 'Super Mario', 'Paper Mario', 'Luigi\'s Mansion', 'Pikmin', 'The Legend of Zelda', 'Dark Souls',
 'Soulcalibur', 'Tales of', 'Ace Attorney', 'Professor Layton', 'Devil May Cry', 'Spyro', 'Crash Bandicoot', 'Lego', 'Marvel\'s Spider-Man',
 'The Elder Scrolls', 'Fallout', 'Mass Effect', 'Dragon Age', 'BioShock', 'Borderlands', 'Hitman', 'Just Dance', 'SingStar', 'Dead or Alive',
 'Ninja Gaiden', 'Metal Gear', 'Burnout', 'Ridge Racer', 'Tony Hawk\'s', 'NBA 2K', 'WWE 2K', 'EA Sports FC', 'Pro Evolution Soccer', 'Danganronpa',
 'Atelier', 'Disgaea', 'Shin Megami Tensei', 'Trails', 'Ys', 'Dynasty Warriors', 'Samurai Warriors', 'Armored Core', 'Ace Combat', 'Killzone',
 'Infamous', 'Horizon', 'The Last of Us', 'Destiny', 'Watch Dogs', 'Splinter Cell', 'Ghost Recon', 'Rainbow Six', 'Prince of Persia', 'Rayman',
 'Banjo-Kazooie', 'Kirby', 'Metroid', 'Fire Emblem', 'Final Fantasy', 'Dragon Quest', 'Mega Man', 'Street Fighter', 'Mortal Kombat', 'Sonic',
 'Pokémon', 'Donkey Kong', 'Castlevania', 'Bomberman', 'Pac-Man', 'Tetris', 'Madden NFL', 'FIFA', 'NHL', 'Star Wars', 'Batman', 'Digimon', 'Dragon Ball']

def strip_tags(d):
    for g in d['games']: g.pop('_sales', None); g.pop('img', None)
    return d

def main():
    if not os.path.exists(ORIG):
        os.makedirs(f'{ORIG}/p')
        for f in ('platforms.json', 'search.json', 'search_facets.json', 'franchises.json'):
            shutil.copy(f'{DST}/{f}', f'{ORIG}/{f}')
    P = [p for p in json.load(open(f'{ORIG}/platforms.json'))]
    S = json.load(open(f'{ORIG}/search.json'))
    F = json.load(open(f'{ORIG}/search_facets.json'))
    FR = json.load(open(f'{ORIG}/franchises.json'))
    for p in P: p['mk'] = 'retro'
    gi = {g: i for i, g in enumerate(F['g'])}; pi = {p: i for i, p in enumerate(F['p'])}
    def gidx(v):
        if not v: return -1
        if v not in gi: gi[v] = len(F['g']); F['g'].append(v)
        return gi[v]
    def pidx(v):
        if not v: return -1
        if v not in pi: pi[v] = len(F['p']); F['p'].append(v)
        return pi[v]
    frnorm = {norm(n): n for n in FR}
    allgames = {}
    for key, name, maker, short, year, kind, gen, src, mk, hwl in NEW:
        d = json.load(open(f'{OUT}/p/{key}.json'))
        G = d['games']
        sal = [g.get('_sales', 0) for g in G]
        nimg = sum(1 for g in G if g.get('img'))
        strip_tags(d)
        json.dump(d, open(f'{DST}/p/{key}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
        P.append({'key': key, 'name': name, 'maker': maker, 'short': short, 'year': year, 'kind': kind, 'gen': gen,
                  'games': len(G), 'releases': sum(len(g['rel']) for g in G), 'na': sum(1 for g in G if any(r['rc'] == 'NA' for r in g['rel'])),
                  'img': nimg, 'hw': hwl, 'src': src, 'mk': mk})
        for i, g in enumerate(G):
            na = 1 if any(r['rc'] == 'NA' for r in g['rel']) else 0
            S.append([g['t'], key, i, g.get('y', 0), na + (1 if sal[i] >= 1.0 else 0)])
            F['r'].append([gidx(g.get('g')), pidx(g.get('p'))])
            allgames[(key, i)] = g
            fr = g.get('fr')
            if fr:
                nm = frnorm.get(norm(fr), fr)
                FR.setdefault(nm, []).append([key, i]); frnorm[norm(nm)] = nm
    # title-prefix series tagging (precomputed keys)
    have = {(k, i) for L in FR.values() for k, i in L}
    def nw(t):
        t = unicodedata.normalize('NFKD', strip_marks(t)).encode('ascii', 'ignore').decode().lower().replace('&', ' and ')
        t = re.sub(r"['’.]", '', t)
        t = re.sub(r'[^a-z0-9]+', ' ', t).strip()
        return re.sub(r'\b(ii|iii|iv|vi|vii|viii|ix)\b', lambda m: str({'ii':2,'iii':3,'iv':4,'vi':6,'vii':7,'viii':8,'ix':9}[m.group(0)]), t)
    cand = sorted({(nw(n), frnorm.get(norm(n), n)) for n in set(NEWFR) | set(FR) if len(norm(n)) >= 3}, key=lambda x: -len(x[0]))
    newonly = [c for c in cand if c[1] not in FR_ORIG_NAMES]
    pre = re.compile(r"^(The |Marvel's |Tom Clancy's |Sid Meier's |Disney |Disney/Pixar |Lego )")
    def tag(key, i, t, C):
        a = nw(t) + ' '; b = nw(pre.sub('', t)) + ' '
        for k, nm in C:
            if a.startswith(k + ' ') or b.startswith(k + ' '):
                FR.setdefault(nm, []).append([key, i]); return
    for (key, i), g in allgames.items():
        if (key, i) not in have: tag(key, i, g['t'], cand)
    oldkeys = [p['key'] for p in P if p['key'] not in {n[0] for n in NEW}]
    for key in oldkeys:
        d = json.load(open(f'{DST}/p/{key}.json'))
        for i, g in enumerate(d['games']):
            if (key, i) not in have: tag(key, i, g['t'], newonly)
    FR = {k: sorted(v, key=lambda x: (x[0], x[1])) for k, v in FR.items() if len(v) >= 3}
    json.dump(P, open(f'{DST}/platforms.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump(S, open(f'{DST}/search.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump(F, open(f'{DST}/search_facets.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump(FR, open(f'{DST}/franchises.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print('platforms', len(P), 'games', len(S), 'series', len(FR))
    for p in P[-21:]: print(p['key'], p['games'], p['mk'])

FR_ORIG_NAMES = set(json.load(open(f'{ORIG}/franchises.json')) if os.path.exists(f'{ORIG}/franchises.json') else json.load(open(f'{DST}/franchises.json')))
main()
