# (JD, Dec 24) Polite crawl of handheldmuseum.com (JD allowed the host): main page -> maker pages -> game pages. One request a second; raw HTML kept in RAW.
import os, re, sys, time, json, html, urllib.request, urllib.parse
RAW = sys.argv[1]; os.makedirs(RAW, exist_ok=True)
UA = 'CobraKindCatalog/0.1 (catalogue facts with links back; github.com/jonathan1138)'
BASE = 'https://handheldmuseum.com/'
def fn(u): return os.path.join(RAW, urllib.parse.unquote(urllib.parse.urlparse(u).path).strip('/').replace('/', '__') or '_root')
def get(u):
    f = fn(u)
    if os.path.exists(f): return open(f, encoding='latin-1').read()
    for t in range(3):
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=40).read()
            open(f, 'wb').write(b); time.sleep(1); return b.decode('latin-1')
        except urllib.error.HTTPError as e:
            if e.code == 404: open(f, 'w').write(''); time.sleep(1); return ''
            time.sleep(5 + 10 * t)
        except Exception: time.sleep(5 + 10 * t)
    return ''
main = get(BASE + 'index.html')
makers = []
for h in re.findall(r'href="([^"]+)"', main, re.I):
    h2 = urllib.parse.urljoin(BASE + 'index.html', html.unescape(h)).replace('http://', 'https://').replace('://www.', '://')
    m = re.match(r'https://handheldmuseum\.com/([^/]+)/index\.html?$', h2, re.I)
    if m and m.group(1) not in ('Manuals', 'Repair', 'Personal', 'Movies', 'BooksMagazines', 'Guts', 'Conventions', 'forum', 'PSP') and h2 not in makers: makers.append(h2)
print('makers', len(makers), flush=True)
pages = {}
for mu in makers:
    s = get(mu); folder = mu.split('/')[-2]
    # sub-index pages inside the folder (e.g. Game & Watch series pages) are followed one level
    for h in re.findall(r'href="([^"#]+\.html?)"', s, re.I):
        u = urllib.parse.urljoin(mu, html.unescape(h)).replace('http://', 'https://').replace('://www.', '://')
        if not u.startswith(BASE) or re.search(r'/index\.html?$', u, re.I) and u != mu and u.split('/')[-2] != folder: continue
        if u == mu or u.rstrip('/') + '/' == BASE: continue
        pages.setdefault(u, folder)
print('pages', len(pages), flush=True)
json.dump({'makers': makers, 'pages': pages}, open(os.path.join(RAW, '_list.json'), 'w'))
for k, u in enumerate(list(pages)):
    get(u)
    if k % 100 == 0: print(k, len(pages), flush=True)
print('done', flush=True)
