"""US coins and bullion (JD, Dec 23): turn the mintage tables of the Wikipedia articles collected by coins_fetch.py
(wikitext, one JSON per article in WORK/wiki/) into rows: page, section, caption, year, mint, mintage, comment.
Handles rowspan, header rows (! ... !! ...), one-row-per-mint tables and one-column-per-mint tables.
Usage: python3 tools/coins/parse_wiki.py WORK  -> WORK/rows.json"""
import json, os, re, sys, html
W = sys.argv[1]
def clean(c):
    c = re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', c, flags=re.S)
    c = re.sub(r'\{\{(?:efn|refn|sfn|cn|citation needed)[^}]*\}\}', '', c, flags=re.I)
    c = re.sub(r'\{\{(?:nowrap|small)\|([^}]*)\}\}', r'\1', c, flags=re.I)
    c = re.sub(r'\{\{[^}]*\}\}', '', c)
    c = re.sub(r'\[\[(?:File|Image):[^\]]*\]\]', '', c)
    c = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', c)
    c = re.sub(r"'{2,}|<br\s*/?>", ' ', c); c = re.sub(r'<[^>]+>', '', c)
    return html.unescape(re.sub(r'\s+', ' ', c)).strip()
def cells(line):
    """a wikitext table line after its first | or ! -> [(attrs, text)]"""
    out = []
    for part in re.split(r'\|\||!!', line):
        m = re.match(r'^\s*([a-z-]+\s*=\s*"[^"]*"(?:\s*[a-z-]+\s*=\s*"[^"]*")*\s*)\|(?!\|)(.*)$', part, re.S)
        out.append((m.group(1), m.group(2)) if m else ('', part))
    return out
def table(tb):
    cap = ''; rows = []; cur = None
    for line in tb.split('\n'):
        s = line.strip()
        if s.startswith('|+'): cap = clean(s[2:]); continue
        if s.startswith('|-'): cur = []; rows.append(cur); continue
        if s.startswith('!') or s.startswith('|'):
            if cur is None: cur = []; rows.append(cur)
            for a, t in cells(s[1:]):
                rs = re.search(r'rowspan\s*=\s*"?(\d+)', a); cs = re.search(r'colspan\s*=\s*"?(\d+)', a)
                cur.append([clean(t), int(rs.group(1)) if rs else 1, int(cs.group(1)) if cs else 1, s.startswith('!')])
        elif cur and cur[-1] is not None and s and not s.startswith('{'):
            cur[-1][0] = (cur[-1][0] + ' ' + clean(s)).strip()
    grid = []; pend = {}
    for r in rows:
        if not r: continue
        out = []; col = 0; it = iter(r)
        cells_ = list(r); k = 0
        while k < len(cells_) or col in pend:
            if col in pend:
                v, n, hd = pend[col]; out.append((v, hd)); n -= 1
                if n: pend[col] = (v, n, hd)
                else: del pend[col]
                col += 1; continue
            t, rs, cs, hd = cells_[k]; k += 1
            for _ in range(cs):
                out.append((t, hd))
                if rs > 1: pend[col] = (t, rs - 1, hd)
                col += 1
        grid.append(out)
    return cap, grid
MINTS = {'P', 'D', 'S', 'O', 'CC', 'W', 'C', 'D (Dahlonega)', '(P)', '(D)', '(S)', '(W)'}
num = lambda s: int(re.sub(r'[^\d]', '', s)) if re.search(r'\d', s or '') else None
rows = []
for f in sorted(os.listdir(os.path.join(W, 'wiki'))):
    j = json.load(open(os.path.join(W, 'wiki', f)))
    if 'parse' not in j: continue
    page = j['parse']['title']; t = j['parse']['wikitext']['*']
    pos = 0; secs = [(m.start(), clean(m.group(2))) for m in re.finditer(r'^(={2,4})\s*(.*?)\s*\1\s*$', t, re.M)]
    for m in re.finditer(r'\{\|(.*?)\n\|\}', t, re.S):
        sec = ''
        for p, n in secs:
            if p < m.start(): sec = n
        cap, grid = table(re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', m.group(1), flags=re.S))
        if not grid: continue
        head = [c[0].lower() for c in grid[0]] if all(c[1] for c in grid[0]) else []
        body = grid[1:] if head else grid
        hy = next((i for i, h in enumerate(head) if h.startswith('year') or h in ('date', 'year/mint')), None)
        hm = next((i for i, h in enumerate(head) if h.startswith('mint') and 'mintage' not in h), None)
        hq = next((i for i, h in enumerate(head) if 'mintage' in h or h.startswith('business') or h in ('quantity', 'circulation', 'total')), None)
        hc = next((i for i, h in enumerate(head) if h.startswith('comment') or h.startswith('note') or h.startswith('remark')), None)
        hp = next((i for i, h in enumerate(head) if h.startswith('proof')), None) if hq is not None else None
        MN = {'philadelphia': 'P', 'denver': 'D', 'san francisco': 'S', 'new orleans': 'O', 'carson city': 'CC', 'west point': 'W', 'charlotte': 'C', 'dahlonega': 'D'}
        def mcol(h):
            hl = re.sub(r'[^a-z() ]', '', h.lower()).strip()
            if hl.upper().strip('()') in {'P', 'D', 'S', 'O', 'CC', 'W', 'C'}: return hl.upper().strip('()')
            for k, v in MN.items():
                if hl.startswith(k): return v
            return None
        mintcols = [(i, mcol(h)) for i, h in enumerate(head) if mcol(h)]
        for r in body:
            vals = [c[0] for c in r]
            if not vals: continue
            g = lambda i: vals[i] if i is not None and i < len(vals) else ''
            y = g(hy) if hy is not None else vals[0]
            ym = re.match(r'^\s*(1[789]\d\d|20\d\d)\b(.*)$', y)
            if not ym: continue
            year = int(ym.group(1)); rest = ym.group(2).strip()
            if mintcols:
                for i, mc in mintcols:
                    q = num(g(i))
                    if q: rows.append([page, sec, cap, year, mc, q, g(hc), rest])
            else:
                mt = g(hm) if hm is not None else (re.search(r'[-\s]([PDSOWC]{1,2})\b', rest).group(1) if re.search(r'[-\s]([PDSOWC]{1,2})\b', rest) else '')
                q = num(g(hq)) if hq is not None else None
                pq = num(g(hp)) if hp is not None else None
                if not q and pq: rows.append([page, sec, cap, year, mt.strip('() ') or 'P', pq, 'Proof only', rest]); continue
                rows.append([page, sec, cap, year, mt.strip('() ') or 'P', q, g(hc), rest])
json.dump(rows, open(os.path.join(W, 'rows.json'), 'w'))
import collections
c = collections.Counter(r[0] for r in rows)
print(len(rows), 'rows'); [print(f'{n:6d}  {p}') for p, n in c.most_common()]
