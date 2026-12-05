"""Fix pinball editions in data/pinball.json (run once; idempotent).

Why editions were missing:
  1. IPDB lists every edition as its own record. Our import only grouped the records IPDB links
     together (usually Pro / Premium / LE), so other editions (Vault, Home, named LEs, Comic Art,
     anniversary runs) were left as separate machines with no editions.
  2. Some grouped lists leave out the base record itself (TRON's list only held its LE), so the
     machine's own edition never showed.
  3. Machines Cobra Kind added after the IPDB snapshot (src 'n', 2024 on) had no editions at all,
     and anniversary editions released after the snapshot (Godzilla 70th, Jaws 50th) were absent.
Sources for 3: Stern Pinball press releases and product pages (checked Dec 2026).
"""
import json, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'data' / 'pinball.json'
D = json.loads(P.read_text())
B = {m['i']: m for m in D}

def by_title(t, y=None):
    L = [m for m in D if m['t'] == t and m.get('mf') == 'Stern' and (y is None or m.get('y') == y)]
    assert len(L) == 1, (t, y, len(L))
    return L[0]

def ensure_self(m, label=None):
    ed = m.setdefault('ed', [])
    if not any(e.get('id') == m['i'] for e in ed):
        lab = label or ('Pro' if (m.get('mf') == 'Stern' and (m.get('y') or 0) >= 2011) else 'Standard')
        if not any(e['n'] == lab for e in ed):
            ed.insert(0, {'n': lab, 'id': m['i']})

def add(base, name, vid=None):
    m = B[base] if isinstance(base, int) else base
    ensure_self(m)
    if any(e['n'] == name for e in m['ed']):
        if vid:
            for e in m['ed']:
                if e['n'] == name and not e.get('id'): e['id'] = vid
        return
    m['ed'].append({'n': name, 'id': vid} if vid else {'n': name})

def merge(vid, base, name):
    """fold the separate record vid into base as edition `name`; the record goes away and its id redirects"""
    if vid not in B: return
    v = B.pop(vid); D.remove(v)
    m = B[base]
    for e in v.get('ed', []):          # keep any editions the variant carried, except itself
        if e.get('id') not in (vid, None) and not any(x.get('id') == e['id'] for x in m.get('ed', [])):
            add(m, e['n'], e['id'])
    add(m, name, vid)

def base_from(vid, title, label):
    m = B[vid]; m['t'] = title; m['ed'] = [{'n': label, 'id': vid}]; return m

# --- 2. lists that leave out the machine itself (any maker) ---
for m in D:
    if m.get('ed') and not any(e.get('id') == m['i'] for e in m['ed']):
        ensure_self(m)

# --- 1. separate edition records folded into their machine (Stern since 2006) ---
merge(5777, 5767, 'Back in Black Limited Edition')
merge(5776, 5767, 'Let There Be Rock Limited Edition')
merge(6060, 5767, 'LUCI Premium')
merge(6440, 5767, 'Premium Vault Edition')
merge(6502, 5767, 'LUCI Vault Edition')
merge(5583, 5307, 'Standard Model (2010)')
if 6354 in B and B[6354]['t'] != 'Batman 66':
    base_from(6354, 'Batman 66', 'Premium')
merge(6355, 6354, 'Limited Edition'); merge(6356, 6354, 'Super Limited Edition')
merge(6018, 5682, '3rd Edition'); merge(6019, 5682, '4th Edition')
if 6896 in B and B[6896]['t'] != 'James Bond 007':
    base_from(6896, 'James Bond 007', 'Pro (Dr. No)')
merge(6897, 6896, 'Premium (You Only Live Twice)'); merge(6898, 6896, 'Limited Edition (Thunderball)')
merge(6596, 6597, 'Premium')
merge(6476, 6474, 'Limited Edition')
merge(5652, 5550, 'Classic')
merge(90008, 6573, 'Home Edition')
merge(6030, 6028, 'Premium Monsters'); merge(6029, 6028, 'Premium Road Case'); merge(6031, 6028, 'Master of Puppets Limited Edition')
merge(6099, 6098, 'Premium (Boss)')
merge(5650, 5237, 'Black Suited')
if 6044 in B and B[6044]['t'] != 'Star Trek':
    base_from(6044, 'Star Trek', 'Pro (Starfleet)')
merge(6045, 6044, 'Premium (Vengeance)'); merge(6046, 6044, 'Limited Edition (Enterprise)')
merge(6553, 6044, 'Pro Vault Edition'); merge(6554, 6044, 'Premium Vault Edition')
merge(6430, 6428, 'Limited Edition'); merge(6614, 6428, 'Comic Art Pro'); merge(6615, 6428, 'Comic Art Premium')
merge(6611, 6428, 'Original Home Edition'); merge(6770, 6428, 'Yellow Stripe Home Edition')
merge(6563, 6561, 'Diamond Edition')
merge(6566, 6564, 'Limited Edition')
merge(5754, 5709, 'Autobot Crimson Limited Edition'); merge(5755, 5709, 'Decepticon Violet Limited Edition')
merge(5753, 5709, 'Limited Edition (Combo)'); merge(5861, 5709, 'The Pin')
merge(6373, 5938, 'The Pin'); merge(5941, 5938, 'Hulk Limited Edition')
merge(5823, 5822, 'Magneto Limited Edition'); merge(5824, 5822, 'Wolverine Limited Edition')
merge(6216, 6215, 'Legends of Wrestlemania Limited Edition')

# --- 3. editions released after the IPDB snapshot, and machines Cobra Kind added ---
add(B[6841], '70th Anniversary Premium')                 # Godzilla, July 2024
PPL = ['Pro', 'Premium', 'Limited Edition']
NEW = {"Jaws": PPL + ['50th Anniversary Premium'], "John Wick": PPL, "Dungeons & Dragons: The Tyrant's Eye": PPL,
       "King Kong: Myth of Terror Island": PPL, "Star Wars: Fall of the Empire": PPL, "Pokémon": PPL,
       "Transformers: More Than Meets the Eye": PPL, "Fallout": PPL,
       "Metallica Remastered": ['Premium', 'Limited Edition'], "The Walking Dead Remastered": ['Premium', 'Limited Edition'],
       "AC/DC Remastered": ['Premium', 'Limited Edition']}
for t, eds in NEW.items():
    m = next(x for x in D if x['t'] == t and x.get('mf') == 'Stern' and x.get('src') == 'n')
    m['ed'] = [{'n': eds[0], 'id': m['i']}] + [{'n': n} for n in eds[1:]]

# order: Pro, Premium, Limited Edition first, then the rest as listed
def rank(n):
    n = n.lower()
    return 0 if n.startswith('pro') and 'vault' not in n and 'led' not in n else 1 if n.startswith('premium') and 'vault' not in n else 2 if n.startswith('limited') else 3 if n.startswith('standard') else 4
for m in D:
    if m.get('ed'): m['ed'].sort(key=lambda e: rank(e['n']))
P.write_text(json.dumps(D, ensure_ascii=False, separators=(',', ':')))
print('machines', len(D))

# keep pinball_meta.json counts in step with the merged list
import collections
MP = P.parent / 'pinball_meta.json'
M = json.loads(MP.read_text())
M['machines'] = len(D)
C = collections.Counter(m.get('mf') for m in D)
for x in M['makers']: x['c'] = C.get(x['n'], 0)
E = collections.Counter(m.get('era') for m in D)
M['eras'] = {k: E.get(k, 0) for k in M['eras']}
MP.write_text(json.dumps(M, ensure_ascii=False, separators=(',', ':')))
