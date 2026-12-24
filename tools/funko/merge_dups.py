# (JD, Dec 24) Fold Pops added from the wiki (w:1) into the older entry for the same Pop, which the add step missed when the
# names were spelled differently ("Punxsutawney" / "Punxsatawney") or the old entry had no box number.
# The old entry keeps its id (watchlists, posts) and takes the wiki's number, year, series, exclusive and photo; the wiki
# entry is dropped. Photo files stay where they are on the CDN: data/art/funko.json maps the old id to the wiki id's file
# ({old id: wiki id}); 1 still means "the file under this Pop's own id".
# Pairs: same line, the old one has no photo, names agree (exact after normalising, or 0.9+ similar with the same words
# in brackets), and box numbers agree when both have one. Usage: python3 tools/funko/merge_dups.py [--dry]
import json, re, sys, difflib, collections
F = json.load(open('data/funko.json')); A = json.load(open('data/art/funko.json'))
N = lambda s: re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9()]+', ' ', s.lower().replace('&', ' and '))).strip()
BR = lambda s: sorted(re.findall(r'\(([^)]*)\)', N(s)))
CORE = lambda s: re.sub(r'\([^)]*\)', '', N(s)).replace(' with ', ' ').strip()
old = collections.defaultdict(list)
for m in F:
    if not m.get('w') and str(m['i']) not in A: old[m['l']].append(m)
pairs, used = [], set()
for w in (m for m in F if m.get('w') and str(m['i']) in A):
    best, sc = None, 0
    for o in old[w['l']]:
        if o['i'] in used: continue
        if o.get('n') and w.get('n') and o['n'].lstrip('0') != w['n'].lstrip('0'): continue
        if BR(o['t']) != BR(w['t']): continue
        a, b = CORE(o['t']), CORE(w['t'])
        r = 1.0 if a == b else difflib.SequenceMatcher(None, a, b).ratio()
        if r > sc: best, sc = o, r
    if best and sc >= .9:
        pairs.append((best, w, sc)); used.add(best['i'])
# second pass: an old entry with no box number on another line ("Movies" vs "Disney"), when the name matches exactly and
# no other old entry has that name (two words or more: "Lucy" or "Mac" alone could be anyone)
paired = {w['i'] for _, w, _ in pairs}
byname = collections.defaultdict(list)
for L in old.values():
    for o in L:
        if o['i'] not in used and not o.get('n'): byname[(CORE(o['t']), tuple(BR(o['t'])))].append(o)
cross = 0
for w in (m for m in F if m.get('w') and str(m['i']) in A and m['i'] not in paired):
    c = byname.get((CORE(w['t']), tuple(BR(w['t']))), [])
    c = [o for o in c if o['i'] not in used]
    if len(c) == 1 and len(CORE(w['t']).split()) >= 2 and sum(1 for x in F if x.get('w') and CORE(x['t']) == CORE(w['t']) and BR(x['t']) == BR(w['t'])) == 1:
        pairs.append((c[0], w, 1.0)); used.add(c[0]['i']); cross += 1
print('pairs', len(pairs), 'on another line', cross)
for o, w, r in [p for p in pairs if p[0]['l'] != p[1]['l']][:12]: print(f'  {o["t"]!r} [{o["l"]}]  <-  {w["t"]!r} #{w["n"]} [{w["l"]}]')
for o, w, r in [p for p in pairs if p[2] < 1][:25]: print(f'  {r:.2f}  {o["t"]!r}  <-  {w["t"]!r} #{w["n"]}')
if '--dry' in sys.argv: sys.exit()
drop = set()
for o, w, r in pairs:
    if not o.get('n') and w.get('n'): o['n'] = w['n']
    if not o.get('y') and w.get('y'): o['y'] = w['y']
    if o['s'] == o['l'] and w['s'] != w['l']: o['s'] = w['s']
    if not o.get('x') and w.get('x'): o['x'] = w['x']
    A[str(o['i'])] = A.pop(str(w['i'])) if A.get(str(w['i'])) not in (None, 1) else w['i']
    A.pop(str(w['i']), None); drop.add(w['i'])
F = [m for m in F if m['i'] not in drop]
json.dump(F, open('data/funko.json', 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump(A, open('data/art/funko.json', 'w'), separators=(',', ':'))
print('Pops now', len(F), 'with photos', len(A))
