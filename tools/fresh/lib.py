"""Shared helpers for the catalogue freshness checks and fills.
New entries are always appended, so every existing item keeps its index and id
(watchlists, posts and baskets point at them). Run from the repo root."""
import json, os, re, subprocess, datetime, unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
D = lambda *p: os.path.join(ROOT, 'data', *p)
FRESH = D('fresh.json')
TODAY = datetime.date.today().isoformat()

def jload(p):
    return json.load(open(p))

def jsave(p, v):
    json.dump(v, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))

def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'(nintendo switch 2 edition|ps4 & ps5|ps5 & ps4|\(ps[45]\)|\b(ps4|ps5)\b$)', '', s)
    return re.sub(r'[^a-z0-9]', '', s)

# ---------- games ----------
RC = {'USA': 'NA', 'World': 'NA', 'Europe': 'PAL', 'Japan': 'JP', 'Asia': 'ASIA'}

def add_games(key, items):
    """items: [{t, y, p, d, g, rel:[{'r':'USA'}]}]. Appends to data/p/<key>.json, search.json, search_facets.json,
    platforms.json counts and the modern region masks. Skips titles already in the console's list. Returns added titles."""
    P = jload(D('p', key + '.json')); G = P['games']
    have = {norm(g['t']) for g in G}
    S = jload(D('search.json')); F = jload(D('search_facets.json')); PL = jload(D('platforms.json'))
    gi = {g: i for i, g in enumerate(F['g'])}; pi = {p: i for i, p in enumerate(F['p'])}
    out = []
    for it in items:
        if norm(it['t']) in have: continue
        have.add(norm(it['t']))
        rel = [{'r': r['r'], 'rc': RC.get(r['r'], r.get('rc', 'NA')), 's': ''} for r in it.get('rel') or [{'r': 'World'}]]
        idx = len(G)
        g = {'t': it['t'], 'rel': rel}
        for k in ('y', 'p', 'd', 'g'):
            if it.get(k): g[k] = it[k]
        g['i'] = f'{key}-{idx + 1}'
        G.append(g)
        na = 1 if any(r['rc'] == 'NA' for r in rel) else 0
        S.append([g['t'], key, idx, g.get('y', 0), na])
        gx = gi.get(g.get('g'), -1)
        if g.get('p'):
            if g['p'] not in pi: pi[g['p']] = len(F['p']); F['p'].append(g['p'])
            px = pi[g['p']]
        else: px = -1
        F['r'].append([gx, px])
        out.append(g['t'])
    if not out: return out
    for p in PL:
        if p['key'] == key:
            p['games'] = len(G); p['releases'] = sum(len(g['rel']) for g in G); p['na'] = sum(1 for g in G if any(r['rc'] == 'NA' for r in g['rel']))
    jsave(D('p', key + '.json'), P); jsave(D('search.json'), S); jsave(D('search_facets.json'), F)
    json.dump(PL, open(D('platforms.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    subprocess.run(['python3', 'tools/games/build_mregion.py'], cwd=ROOT, check=True, capture_output=True)
    return out

# ---------- pinball ----------
def add_pinball(machines, editions=None):
    """machines: [{t, mf, co, y, mo, ty, pl, d, th, ed:[...]}] (src 'n', ids from 90001 up).
    editions: {machine id: [names]} added to a machine already listed. Updates pinball_meta counts."""
    PB = jload(D('pinball.json')); M = jload(D('pinball_meta.json'))
    have = {(norm(m['t']), m['mf']) for m in PB}
    nid = max([m['i'] for m in PB if m['i'] >= 90000] + [90000]) + 1
    added = []
    for x in machines:
        if (norm(x['t']), x['mf']) in have: continue
        m = {'i': nid, 't': x['t'], 'mf': x['mf'], 'co': x.get('co', 'USA'), 'y': x['y'], 'ty': x.get('ty', 'SS'), 'pl': x.get('pl', 4), 'era': 'Modern', 'src': 'n'}
        for k in ('mo', 'd', 'th', 'ab'):
            if x.get(k): m[k] = x[k]
        if x.get('ed'): m['ed'] = [{'n': e} for e in x['ed']]
        PB.append(m); added.append(m['t']); nid += 1
        mk = next((k for k in M['makers'] if k['n'] == m['mf']), None)
        if mk: mk['c'] += 1; mk['y1'] = max(mk.get('y1') or 0, m['y'])
        else: M['makers'].append({'n': m['mf'], 'c': 1, 'co': m['co'], 'y0': m['y'], 'y1': m['y']})
        M['eras']['Modern'] = M['eras'].get('Modern', 0) + 1
        M['machines'] += 1; M['records'] += 1; M['added'] = M.get('added', 0) + 1
    for mid, names in (editions or {}).items():
        m = next(m for m in PB if m['i'] == int(mid))
        ed = m.setdefault('ed', [])
        if not ed: ed.append({'n': 'Standard', 'id': m['i']})
        for n in names:
            if all(e['n'] != n for e in ed): ed.append({'n': n}); added.append(f"{m['t']}: {n}")
    if added:
        M['addedThrough'] = TODAY[:7]
        jsave(D('pinball.json'), PB); jsave(D('pinball_meta.json'), M)
    return added

# ---------- the freshness log ----------
def fresh():
    return jload(FRESH) if os.path.exists(FRESH) else {'markets': {}}

def log_fill(F, key, added, note):
    m = F['markets'][key]
    m.setdefault('history', []).insert(0, {'d': TODAY, 'n': len(added), 'what': added[:12], 'note': note})
    m['history'] = m['history'][:20]
    m['filled'] = TODAY

# ---------- cars ----------
def _ranges(R, years):
    R = [list(r) for r in R]
    for y in sorted(years):
        if any(a <= y <= b for a, b in R): continue
        if R and y == R[-1][1] + 1: R[-1][1] = y
        else: R.append([y, y])
    return R

def add_cars(extend, items):
    """extend: {slug: [model years]} for models we list; items: [{mk, md, years, bs}] new models (appended)."""
    C = jload(D('cars.json')); by = {e['s']: e for e in C}; out = []
    for s, ys in extend.items():
        e = by.get(s)
        if not e: continue
        R = _ranges(e['y'], ys)
        if R != e['y']: e['y'] = R; out.append(f"{e['mk']} {e['md']} to {R[-1][1]}")
    for it in items:
        s = re.sub(r'[^a-z0-9]+', '-', f"{it['mk']} {it['md']}".lower()).strip('-')
        if s in by: continue
        e = {'s': s, 'mk': it['mk'], 'md': it['md'], 'y': _ranges([], it['years']), 'bs': it.get('bs') or []}
        C.append(e); by[s] = e; out.append(f"{it['mk']} {it['md']} (new)")
    if out: json.dump(C, open(D('cars.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    return out
