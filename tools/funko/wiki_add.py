# (JD, Dec 23) Fill out data/funko.json from the Funko fandom wiki's line pages (CC BY-SA):
#  1. every Pop already matched to a wiki row (WORK/fk_match.json) gets the row's Series ("Metallica", "Kiss", "Stranger Things")
#     as its series (s), plus the box number and year when ours are blank, so a search for the band or show finds it;
#  2. every wiki row with a photo that no Pop of ours matches is added as a new Pop (new id after the highest),
#     on our line for that wiki page, with its number, year, series, exclusive and photo file.
# Writes data/funko.json and WORK/fk_new.json {new Pop id: wiki image file} for the picture fetch.
# Usage: python3 tools/funko/wiki_add.py WORK      (WORK holds wt/<page>.json wikitext and fk_match.json)
import json, re, sys, glob, os, collections
W0 = sys.argv[1]
F = json.load(open('data/funko.json')); M = json.load(open(W0 + '/fk_match.json'))
DUP = {'Pop! Ad-Icons': 'Pop! Ad Icons', 'Pop! Wrestling': 'Pop! WWE', 'Pop! Soccer': 'Pop! Football'}
RET = ['Hot Topic', 'Walmart', 'Target', 'GameStop', 'Amazon', 'Barnes & Noble', 'BoxLunch', 'FYE', 'F.Y.E.', 'Funko Shop', 'Toys R Us', 'Toys "R" Us',
       'Best Buy', 'Entertainment Earth', 'Chalice Collectibles', 'Specialty Series', 'Books-A-Million', 'Walgreens', 'Hot Topic', 'Box Lunch', 'Thinkgeek',
       'ThinkGeek', 'Fanatics', 'Costco', 'Disney Store', 'Toy Tokyo', 'SDCC', 'NYCC', 'ECCC', 'Summer Convention', 'Fall Convention', 'Spring Convention',
       'Wondrous Convention', 'Galactic Convention', '7-Eleven', 'Big Bad Toy Store', 'Previews', 'PX Previews', 'Pop in a Box', 'Zavvi', 'EB Games', 'Smeye World']


def clean(c):
    c = re.sub(r'<ref.*?(</ref>|/>)', '', c, flags=re.S)
    c = re.sub(r'\[\[(?:File|Image):[^\]]*\]\]', '', c)
    c = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', c)
    c = re.sub(r'\[https?://\S+\s+([^\]]*)\]', r'\1', c)
    c = re.sub(r'<br\s*/?>', ' / ', c); c = re.sub(r'<[^>]+>', '', c)
    c = c.replace("'''", '').replace("''", '').replace('&amp;', '&').replace('&nbsp;', ' ')
    c = re.sub(r'^\s*#\s*', '', c, flags=re.M)
    return re.sub(r'\s+', ' ', c).strip(' /|')


def cells(row):
    out = []
    for ln in row.split('\n'):
        if not ln or ln[0] not in '!|' or ln.startswith('|+') or ln.startswith('|}'):
            if out and ln and ln[0] not in '!|': out[-1] += '\n' + ln
            continue
        for p in re.split(r'\|\||!!', ln[1:]):
            p = re.sub(r'^\s*(?:style|class|rowspan|colspan|align|width)="[^"]*"\s*\|', '', p)
            out.append(p)
    return out


SER = lambda h: h.endswith('series') or h in ('artist', 'franchise', 'property', 'license')
rows = []
for f in sorted(glob.glob(W0 + '/wt/*.json')):
    page = json.load(open(f))['parse']['title']
    if not re.match(r'^Pop! [^0-9]*$', page) or '(' in page or re.match(r'^Pop! (Pins|Tees|Ornaments|Trading Cards|Custom|Coming Soon|Masks|Die-Cast|Home)\b', page): continue
    page = DUP.get(page, page)
    s = json.load(open(f))['parse']['wikitext']['*']
    for t in re.findall(r'\{\|(.*?)\n\|\}', s, re.S):
        R = t.split('\n|-'); hd = None
        for r in R:
            c = [(clean(x).lower() or ('#' if '#' in x else '')) for x in cells(r)]
            if any(SER(x) for x in c) and len(c) >= 4: hd = c; break
        if not hd: continue
        ix = lambda *k: next((i for i, h in enumerate(hd) if any(h.startswith(x) for x in k)), None)
        iN, iT, iY, iS, iX = ix('#', 'number', 'no.', 'qty', 'quantity'), ix('album name', 'pop', 'name', 'figure', 'outfit'), ix('release'), next(i for i, h in enumerate(hd) if SER(h)), ix('notes', 'exclusiv', 'variant', 'features')
        iI = ix('image')
        for r in R:
            raw = cells(r)
            if len(raw) != len(hd): continue
            c = [clean(x) for x in raw]
            if SER(c[iS].lower()): continue
            fm = re.search(r'\[\[(?:File|Image):([^|\]]+)', raw[iI] if iI is not None else r)
            num = re.sub(r'^#\s*0*', '', c[iN]) if iN is not None else ''
            if not re.fullmatch(r'\d{1,4}', num or ''): num = ''
            nm = c[iT] if iT is not None else ''
            yr = re.search(r'(19|20)\d\d', c[iY]) if iY is not None else None
            if not nm or len(nm) > 90: continue
            rows.append({'page': page, 'num': num, 'name': nm, 'yr': int(yr.group(0)) if yr else 0, 'series': c[iS][:60],
                         'notes': c[iX] if iX is not None else '', 'file': fm.group(1).strip().replace('_', ' ') if fm else ''})
# one row per (page, number, name)
seen, R = set(), []
for r in rows:
    k = (r['page'], r['num'], r['name'].lower())
    if k in seen: continue
    seen.add(k); R.append(r)
print('wiki rows', len(R), 'with series', sum(1 for r in R if r['series']), 'with photo', sum(1 for r in R if r['file']))
byfile = collections.defaultdict(list)
for r in R:
    if r['file']: byfile[r['file']].append(r)
# 1. enrich matched Pops
byid = {m['i']: m for m in F}; en = 0
pagel = collections.defaultdict(collections.Counter)
for pid, fl in M.items():
    m = byid.get(int(pid)); rr = byfile.get(fl)
    if not m or not rr: continue
    r = rr[0]; pagel[r['page']][m['l']] += 1
    ser = r['series']
    if ser and ser.lower() not in ('n/a', 'none', '-', m['l'].lower()) and m['s'] == m['l']:
        m['s'] = ser; en += 1
    if not m.get('n') and r['num']: m['n'] = r['num'].zfill(2)
    if not m.get('y') and r['yr']: m['y'] = r['yr']
print('Pops given a series', en)
# 2. add unmatched wiki rows with a photo, on our line for that page
used = set(M.values()); have = collections.defaultdict(set)
N = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
HK = {}
for m in F:
    k = (str(m.get('n', '')).lstrip('0'), N(m['t'])); have[m['l']].add(k); HK.setdefault((m['l'],) + k, m)
line = {p: c.most_common(1)[0][0] for p, c in pagel.items()}
line.update({'Pop! Rocks': 'Music'})
names = collections.defaultdict(set)
for m in F: names[m['l']].add(N(m['t']))
print('pages with no line of ours', sorted({r['page'] for r in R} - set(line)))
nid = max(m['i'] for m in F) + 1; new = {}; skipped = collections.Counter()
for r in R:
    if not r['file'] or r['file'] in used: skipped['photo used or none'] += 1; continue
    ln = line.get(r['page']) or r['page'].replace('Pop! ', '')
    if (r['num'], N(r['name'])) in have[ln] or ('', N(r['name'])) in have[ln] or (not r['num'] and N(r['name']) in names[ln]):
        skipped['already have'] += 1
        o = HK.get((ln, r['num'], N(r['name']))) or HK.get((ln, '', N(r['name'])))
        if o and not o.get('w'):  # one of ours that the photo matcher missed: give it the row's series, number, year and photo
            ser = r['series']
            if ser and ser.lower() not in ('n/a', 'none', '-') and o['s'] == o['l']: o['s'] = ser; en += 1
            if not o.get('n') and r['num']: o['n'] = r['num'].zfill(2)
            if not o.get('y') and r['yr']: o['y'] = r['yr']
            if str(o['i']) not in M: new[o['i']] = r['file']; used.add(r['file']); skipped['photo for one of ours'] += 1
        continue
    ex = next((x for x in RET if x.lower() in r['notes'].lower()), '')
    ex = {'F.Y.E.': 'FYE', 'Box Lunch': 'BoxLunch', 'Thinkgeek': 'ThinkGeek', 'Toys "R" Us': 'Toys R Us'}.get(ex, ex)
    ser = r['series'] if r['series'] and r['series'].lower() not in ('n/a', 'none', '-') else ln
    m = {'i': nid, 'n': r['num'].zfill(2) if r['num'] else '', 't': r['name'], 'l': ln, 's': ser, 'y': r['yr'], 'w': 1}
    if ex: m['x'] = ex
    F.append(m); new[nid] = r['file']; used.add(r['file']); have[ln].add((r['num'], N(r['name']))); nid += 1
print('new Pops', sum(1 for m in F if m.get('w')), 'photos to fetch', len(new), 'series now', sum(1 for m in F if m['s'] != m['l']), dict(skipped))
json.dump(F, open('data/funko.json', 'w'), separators=(',', ':'), ensure_ascii=False)
json.dump(new, open(W0 + '/fk_new.json', 'w'))
