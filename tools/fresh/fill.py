"""Fill: add what the last check found (tools/fresh/pending/<market>.json) to the market's data, log it in data/fresh.json,
then re-run the check for that market. Usage: python3 tools/fresh/fill.py market [market ...]  (run from the repo root)."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
PEND = os.path.join(ROOT, 'tools', 'fresh', 'pending')
F = fresh()

def pend(k):
    p = os.path.join(PEND, k + '.json'); return jload(p) if os.path.exists(p) else {'items': []}

def modern():
    P = pend('modern'); by = {}
    for i in P['items']: by.setdefault(i['key'], []).append(i)
    added = []
    for key, items in by.items(): added += [f'{t} ({key})' for t in add_games(key, items)]
    return added, 'Switch 2 from the Wikipedia list; PS4/PS5 from the PlayStation Store list, publishers we already carry'

def pinball():
    P = pend('pinball')
    return add_pinball(P['items'], P.get('editions')), P.get('source', 'web search')

def cars():
    P = pend('cars')
    return add_cars(P.get('extend', {}), P['items']), 'NHTSA vPIC model list, model years 2025 on'

def nothing(k):
    def f():
        P = pend(k)
        if P['items']: raise SystemExit(f'{k}: {len(P["items"])} found; rebuild with tools/tcg first (see HANDOFF)')
        return [], 'nothing new upstream'
    return f

def nosource():
    return [], 'no source this workspace can reach'

FILL = {'modern': modern, 'pinball': pinball, 'pokemon': nothing('pokemon'), 'magic': nothing('magic'),
        'retro': lambda: ([], 'closed era'), 'cars': cars, 'funko': nosource, 'funko_more': nosource}
for k in sys.argv[1:]:
    added, note = FILL[k]()
    log_fill(F, k, added, note)
    m = F['markets'][k]; m['pulled'] = TODAY
    st = m.get('state', {})
    if st.get('ps_head'): st['ps_commit'] = st['ps_head']
    p = os.path.join(PEND, k + '.json')
    if os.path.exists(p):
        P = jload(p); P['items'] = []; P['editions'] = {}; P['extend'] = {}; P['filled'] = TODAY
        json.dump(P, open(p, 'w'), ensure_ascii=False, indent=1)
    json.dump(F, open(FRESH, 'w'), ensure_ascii=False, indent=1)
    print(k, len(added), 'added:', added[:30])
    subprocess.run(['python3', 'tools/fresh/check.py', k.replace('funko_more', 'funko')], cwd=ROOT)
    F = fresh()
