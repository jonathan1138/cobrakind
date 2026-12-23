# (JD, Dec 23) Match data/funko.json Pops to photos on the Funko fandom wiki's line pages.
# 1. Download each "Pop! <line>" page's wikitext (funko.fandom.com/api.php?action=parse&page=...&prop=wikitext) into WORK/wt/.
# 2. Parse its tables into rows (number, name, notes, year, image file) -> tools/funko/fandom_rows.json.
# 3. Match each Pop: same line page, same box number when both have one, base name (outside brackets) 67%+ the same words,
#    the variant words (brackets, variant, exclusive) found in the row's name or notes; ties between different photos are skipped.
#    -> WORK/fk_match.json {Pop id: image file}. Then fetch_fandom.py looks up and downloads the files (600 px WebP).
# Usage: python3 tools/funko/match_fandom.py WORK
import json, re, collections, sys
W0 = sys.argv[1]
F = json.load(open('data/funko.json')); rows = json.load(open('tools/funko/fandom_rows.json'))
PAGE = {'DC Heroes': 'Pop! Heroes', 'Pop! Asia': 'Pop! Asia', 'Pez': 'Pop! + PEZ', 'Garbage Pail Kids': 'Pop! GPK'}
N = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
STOP = {'the', 'a', 'of', 'and', 'with', 'pop', 'exclusive', 'edition', 'in', 'n'}
W = lambda s: frozenset(w for w in N(s).split() if w not in STOP)
base = lambda t: re.sub(r'\s*\(.*?\)', '', t)
byp = collections.defaultdict(list)
for r in rows:
    r['bw'] = W(base(r['name'])); r['vw'] = W(' '.join(re.findall(r'\((.*?)\)', r['name'])) + ' ' + r['notes']); byp[r['page'].lower()].append(r)
hit = {}
for m in F:
    pg = PAGE.get(m['l'], 'Pop! ' + m['l']).lower(); n = str(m.get('n', '')).lstrip('0'); P = byp.get(pg, [])
    bw = W(base(m['t'])); vw = W(' '.join(re.findall(r'\((.*?)\)', m['t'])) + ' ' + (m.get('v') or '') + ' ' + (m.get('x') or ''))
    if not P or not bw: continue
    C = [r for r in P if (not n or not r['num'] or r['num'] == n) and r['bw'] and len(bw & r['bw']) / len(bw | r['bw']) >= .67]
    if not C: continue
    def sc(r):
        nm = len(bw & r['bw']) / len(bw | r['bw']); v = (len(vw & r['vw']) / len(vw)) if vw else (1 if not r['vw'] else .55)
        return nm * 3 + v * 1.6 - len(r['vw'] - vw) / (1 + len(r['vw'])) * .4 + (.6 if n and r['num'] == n else 0) + (.2 if r['yr'] and str(m.get('y')) == r['yr'] else 0)
    L = sorted(C, key=sc, reverse=True); s0 = sc(L[0])
    if vw and not (vw & L[0]['vw']): continue
    if len(L) > 1 and abs(sc(L[1]) - s0) < .03 and L[1]['file'] != L[0]['file']: continue
    hit[m['i']] = L[0]['file']
json.dump(hit, open(W0 + '/fk_match.json', 'w')); print(len(F), 'Pops', len(hit), 'matched')
