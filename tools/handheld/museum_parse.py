# Parse the crawled Handheld Museum pages into one row per game (facts only; no text or photos kept).
import os, re, sys, json, html, urllib.parse
RAW = sys.argv[1]; OUT = sys.argv[2]
L = json.load(open(os.path.join(RAW, '_list.json')))
rd = lambda p: open(os.path.join(RAW, p), encoding='latin-1').read() if os.path.exists(os.path.join(RAW, p)) else ''
clean = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
main = rd('index.html') or rd('_root')
# maker names as the main page writes them, by folder
MK = {}
for h, t in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', main, re.I | re.S):
    m = re.match(r'(?:https?://(?:www\.)?handheldmuseum\.com/)?([^/]+)/index\.html?$', h.strip(), re.I)
    if m and clean(t): MK.setdefault(m.group(1), clean(t))
rows = []
for mu in L['makers']:
    folder = mu.split('/')[-2]; s = rd(urllib.parse.urlparse(mu).path.strip('/').replace('/', '__'))
    # the maker page's list: <a href="Game.htm">Name</a> trailing text (display, model)
    for h, t, tail in re.findall(r'<a\s+href="([^"#:]+\.html?)"[^>]*>(.*?)</a>([^<]{0,80})', s, re.I | re.S):
        if re.search(r'index\.html?$', h, re.I) or '/' in h.strip('./') and not h.startswith(folder): continue
        name = clean(t); tail = clean(tail)
        if not name or len(name) > 90: continue
        page = folder + '/' + h.split('/')[-1]
        rows.append({'f': folder, 'p': page, 'n': name, 'tail': tail})
seen, R = set(), []
for r in rows:
    if r['p'] in seen: continue
    seen.add(r['p'])
    s = rd(r['p'].replace('/', '__'))
    if not s: continue
    b = s[s.lower().find('<body'):]
    tt = clean((re.search(r'<title>(.*?)</title>', s, re.I | re.S) or [None, ''])[1] if re.search(r'<title>', s, re.I) else '')
    fact = re.search(r'\(\s*((?:19|20)[\d?]{2}[^()]{0,120}?(?:Model\s*#?[^)]*)?)\)', clean(b))
    y = disp = power = model = ''
    if fact:
        parts = [x.strip() for x in fact.group(1).split(',')]
        y = parts[0]
        for x in parts[1:]:
            if re.fullmatch(r'(LCD|LED|VFD|LCD/LED|Lamp|Lamps|Mechanical|Plasma|CRT|Light bulbs?)', x, re.I): disp = x.upper() if len(x) <= 7 else x
            elif re.match(r'Model\s*#?', x, re.I): model = re.sub(r'^Model\s*#?\s*', '', x, flags=re.I).strip()
            elif not power: power = x
    pr = re.search(r'(?:original|retail)\s+price[^$]{0,30}\$\s?(\d{1,4}(?:\.\d\d)?)', clean(b), re.I)
    # other names: links in the text to other game pages (not the empty prev/next arrows, not back links)
    aka = []
    for mm in re.finditer(r'<a\s+href="([^"#:]+\.html?)"[^>]*>(.*?)</a>', b, re.I | re.S):
        h, t = mm.group(1), clean(mm.group(2))
        if not t or re.search(r'index\.html?$', h, re.I) or re.match(r'back to', t, re.I): continue
        # only "sold as / released as / same game as" links, not "see also the rest of the series"
        before = clean(b[max(0, mm.start() - 400):mm.start()])[-90:].lower()
        if not re.search(r'\b(as|a\.?k\.?a\.?|same|identical|renamed|rebadged|called|known|clone|version of|licensed|re-?released|sold|copy)\b[^.]{0,40}$', before): continue
        tgt = urllib.parse.urljoin(r['p'], h)
        tgt = tgt if '/' in tgt else r['f'] + '/' + tgt
        aka.append([tgt, t])
    R.append({**r, 'title': tt, 'y': y, 'disp': disp, 'power': power, 'model': model if model not in ('??', '?') else '',
              'price': pr.group(1) if pr else '', 'aka': aka, 'mk': MK.get(r['f'], r['f'])})
json.dump(R, open(OUT, 'w'), indent=0)
import collections
print('rows', len(R), 'with year', sum(1 for r in R if re.match(r'\d{4}$', r['y'])), 'display', collections.Counter(r['disp'] for r in R).most_common(8),
      'model', sum(1 for r in R if r['model']), 'price', sum(1 for r in R if r['price']), 'aka', sum(1 for r in R if r['aka']))
