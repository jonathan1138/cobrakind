"""US coins (JD, Dec 23): the mintage lists that parse_wiki.py can't read, added to WORK/rows.json as extra rows.
  Eisenhower dollar   - bullet list "*1971-D 68,587,424" (circulation, uncirculated silver, proof)
  Sacagawea dollar    - year table with Philadelphia / Denver / San Francisco (proof) columns
  Presidential dollar - one row per president, Denver and Philadelphia columns, year from the release date
  American Women      - one row per honoree, year (rowspan), Denver / Philadelphia / San Francisco columns
Rows: [page, section, caption, year, mint, mintage, comment(variety), rest]. Run after parse_wiki.py; it replaces any
earlier extra rows, so it can be run again.
Usage: python3 tools/coins/parse_extra.py WORK"""
import json, os, re, sys
W = sys.argv[1]
RP = os.path.join(W, 'rows.json'); R = [r for r in json.load(open(RP)) if not str(r[1]).startswith('Extra:')]
wt = lambda f: json.load(open(os.path.join(W, 'wiki', f + '.json')))['parse']['wikitext']['*']
num = lambda s: int(re.sub(r'[^\d]', '', s)) if re.search(r'\d', s or '') else None
def strip(s):
    s = re.sub(r'<ref[^>]*/>', '', s); s = re.sub(r'<ref.*?</ref>', '', s, flags=re.S)
    s = re.sub(r'\{\{sortname\|([^|}]*)\|([^|}]*)[^}]*\}\}', r'\1 \2', s)
    s = re.sub(r'\{\{[^{}]*\}\}', '', s); s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    return s
def cells(row):
    out = []
    for ln in row.split('\n'):
        if ln.startswith('|') or ln.startswith('!'):
            for p in re.split(r'\|\||!!', ln[1:]): out.append(p)
        elif out: out[-1] += ' ' + ln
    return [re.sub(r'^\s*(?:(?:align|rowspan|colspan|bgcolor|style)=\S+\s*)+\|', '', c).strip() for c in out]
def table_after(s, k):
    a = s.find('{|', k); return s[a:s.find('\n|}', a)]
add = []
# Eisenhower dollar
s = wt('Eisenhower_dollar'); sec = s[s.find('==Mintage figures=='):]; sec = sec[:sec.find('\n==', 20)]
part = 'circ'
for ln in sec.split('\n'):
    if ln.startswith('Uncirculated silver'): part = 'unc'
    elif ln.startswith('Proof'): part = 'proof'
    m = re.match(r"\*\s*(1776–1976|\d{4})(?:-([DS]))?\s+(.*)", ln)
    if not m: continue
    yr = 1976 if m.group(1).startswith('1776') else int(m.group(1)); rest = m.group(3)
    q = num(re.match(r'[^(]*?([\d,]{5,})', rest).group(1)) if re.match(r'[^(]*?([\d,]{5,})', rest) else None
    v = []
    t = re.search(r'Type (I+)', rest)
    if t: v.append('Type ' + t.group(1))
    if part == 'unc': v.append('40% silver, uncirculated')
    if part == 'proof': v.append('40% silver' if 'silver' in rest else 'Clad')
    if yr == 1976 and not t and part != 'circ': v.append('Bicentennial')
    add.append(['Eisenhower dollar', 'Extra:' + part, '', yr, m.group(2) or 'P', q, ', '.join(v), 'proof' if part == 'proof' else ''])
# Sacagawea dollar (Native American reverse from 2009): S column is proofs
s = wt('Sacagawea_dollar'); t = table_after(s, s.find('==Mintage figures=='))
for row in t.split('\n|-')[1:]:
    c = [strip(x) for x in cells(row)]
    if len(c) < 4 or not re.fullmatch(r'\d{4}', c[0].strip()): continue
    y = int(c[0])
    for mint, cell, pf in (('P', c[1], ''), ('D', c[2], ''), ('S', c[3], 'proof')):
        q = num(cell)
        if q: add.append(['Sacagawea dollar', 'Extra:main', '', y, mint, q, '', pf])
# Presidential dollars
s = wt('Presidential_dollar_coin'); t = table_after(s, 0)
for row in t.split('\n|-')[1:]:
    c = [strip(x).strip() for x in cells(row)]
    if len(c) < 7 or not re.fullmatch(r'\d+', c[0]): continue
    y = re.search(r'(20\d\d)', c[3]); name = re.sub(r'\s+', ' ', c[2]).strip()
    if not y or not name: continue
    for mint, cell in (('D', c[4]), ('P', c[5])):
        add.append(['Presidential dollar coin', 'Extra:main', '', int(y.group(1)), mint, num(cell), name, ''])
# American Women quarters (the year cell spans its rows)
s = wt('American_Women_quarters'); t = table_after(s, 0); yr = None
for row in t.split('\n|-')[1:]:
    raw = cells(row)
    m = re.search(r'\|?(20\d\d)', raw[0]) if raw else None
    if raw and re.match(r'\s*rowspan', row.split('\n|', 1)[-1]) or (raw and re.fullmatch(r'(20\d\d)', strip(raw[0]).strip())):
        yr = int(re.search(r'20\d\d', strip(raw[0])).group(0)); raw = raw[1:]
    c = [strip(x).strip() for x in raw]
    if yr is None or len(c) < 8 or not re.fullmatch(r'\d+', c[0]): continue
    name = re.sub(r'\s+', ' ', c[1]).strip()
    ints = [num(x) for x in c[-4:]]
    for mint, q in zip(('D', 'P', 'S'), ints[:3]):
        if mint == 'S' and not q: continue
        add.append(['American Women quarters', 'Extra:main', '', yr, mint, q, name, ''])
R += add; json.dump(R, open(RP, 'w'))
import collections
print('extra rows', len(add), dict(collections.Counter(r[0] for r in add)))
for p in ('Eisenhower dollar', 'Presidential dollar coin', 'American Women quarters', 'Sacagawea dollar'):
    print(' ', [r for r in add if r[0] == p][:2])
