"""US coins and Bullion (JD, Dec 23): build data/coins.json and data/bullion.json from the Wikipedia mintage tables
parsed by tools/coins/parse_wiki.py (WORK/rows.json) and the bullion programs below.
Usage: python3 tools/coins/build.py WORK   (run from the repo root)

data/coins.json: {v, src, s:[[series, denomination, face cents, metal, first year, last year, family]],
                  c:[[series#, year, mint, mintage or 0, variety, proof 0/1, key]]}  (key: stable id, e.g. morgan-dollar-1893s)
  One item per series, year, mint and variety (the variety is the table's caption or comment where it names one).
  Mint 'P' with no mint mark is kept as P. Families: Cents, Nickels, Dimes, Quarters, Half dollars, Dollars, Gold.
data/bullion.json: {v, src, p:[[program, metal, country, mint, [[size in troy oz, first year of that size]], first year, last year or 0 (ongoing), family]],
                    b:[[program#, year, mintage or 0]]}
Eisenhower, Sacagawea and Presidential dollars and American Women quarters come from the lists parse_extra.py reads.
Not covered yet (no year-by-year list on Wikipedia): dimes before 1946, Seated Liberty and Trade dollars, Susan B. Anthony
dollars, quarter and half eagles, $3, $5 and $20 gold before 1907."""
import json, os, re, sys, collections
W = sys.argv[1]
R = json.load(open(os.path.join(W, 'rows.json')))
FAM = {1: 'Cents', 5: 'Nickels', 10: 'Dimes', 25: 'Quarters', 50: 'Half dollars', 100: 'Dollars'}
# (page, section regex) -> series, face in cents, metal. The first match wins. Variety comes from caption/comment.
RULES = [
 ('United States cent mintage figures', r'Flowing Hair', 'Flowing Hair large cent', 1, 'Copper'),
 ('United States cent mintage figures', r'Liberty Cap', 'Liberty Cap large cent', 1, 'Copper'),
 ('United States cent mintage figures', r'Draped Bust', 'Draped Bust large cent', 1, 'Copper'),
 ('United States cent mintage figures', r'Classic Head', 'Classic Head large cent', 1, 'Copper'),
 ('United States cent mintage figures', r'Matron Head', 'Coronet (Matron Head) large cent', 1, 'Copper'),
 ('United States cent mintage figures', r'Braided Hair', 'Braided Hair large cent', 1, 'Copper'),
 ('United States cent mintage figures', r'Flying Eagle', 'Flying Eagle cent', 1, 'Copper-nickel'),
 ('United States cent mintage figures', r'Cupronickel Indian', 'Indian Head cent', 1, 'Copper-nickel'),
 ('United States cent mintage figures', r'Bronze Indian', 'Indian Head cent', 1, 'Bronze'),
 ('Lincoln cent mintage figures', r'Wheat', 'Lincoln Wheat cent', 1, 'Bronze'),
 ('Lincoln cent mintage figures', r'Memorial', 'Lincoln Memorial cent', 1, 'Bronze'),
 ('Lincoln cent mintage figures', r'Bicentennial', 'Lincoln Bicentennial cent', 1, 'Copper-plated zinc'),
 ('Lincoln cent mintage figures', r'Shield', 'Lincoln Shield cent', 1, 'Copper-plated zinc'),
 ('United States nickel mintage figures', r'Shield', 'Shield nickel', 5, 'Copper-nickel'),
 ('United States nickel mintage figures', r'Liberty Head', 'Liberty Head (V) nickel', 5, 'Copper-nickel'),
 ('United States nickel mintage figures', r'Buffalo', 'Buffalo nickel', 5, 'Copper-nickel'),
 ('United States nickel mintage figures', r'Jefferson', 'Jefferson nickel', 5, 'Copper-nickel'),
 ('Roosevelt dime mintage figures', r'Silver', 'Roosevelt dime', 10, 'Silver'),
 ('Roosevelt dime mintage figures', r'Clad', 'Roosevelt dime', 10, 'Copper-nickel clad'),
 ('United States quarter mintage figures', r'Small Eagle|Heraldic', 'Draped Bust quarter', 25, 'Silver'),
 ('United States quarter mintage figures', r'diameter', 'Capped Bust quarter', 25, 'Silver'),
 ('United States quarter mintage figures', r'drapery|motto|arrows', 'Seated Liberty quarter', 25, 'Silver'),
 ('United States quarter mintage figures', r'Barber', 'Barber quarter', 25, 'Silver'),
 ('United States quarter mintage figures', r'Type \d|Breast|Recessed', 'Standing Liberty quarter', 25, 'Silver'),
 ('United States quarter mintage figures', r'Gold centennial', 'Standing Liberty quarter, gold centennial', 25, 'Gold'),
 ('Washington quarter mintage figures', r'^Silver$', 'Washington quarter', 25, 'Silver'),
 ('Washington quarter mintage figures', r'^Clad$|Eagle reverse', 'Washington quarter', 25, 'Copper-nickel clad'),
 ('Washington quarter mintage figures', r'Bicentennial', 'Washington quarter, Bicentennial', 25, 'Copper-nickel clad'),
 ('Washington quarter mintage figures', r'Columbia|Puerto|Guam|Samoa|Virgin|Mariana', 'DC and US Territories quarter', 25, 'Copper-nickel clad'),
 ('Washington quarter mintage figures', r'Crossing', 'Washington Crossing the Delaware quarter', 25, 'Copper-nickel clad'),
 ('America the Beautiful quarter mintage figures', r'.', 'America the Beautiful quarter', 25, 'Copper-nickel clad'),
 ('United States half dollar mintage figures', r'Flowing Hair', 'Flowing Hair half dollar', 50, 'Silver'),
 ('United States half dollar mintage figures', r'Small eagle|Heraldic', 'Draped Bust half dollar', 50, 'Silver'),
 ('United States half dollar mintage figures', r'Lettered|Cents|Half Dol', 'Capped Bust half dollar', 50, 'Silver'),
 ('United States half dollar mintage figures', r'motto|arrows|Motto', 'Seated Liberty half dollar', 50, 'Silver'),
 ('United States half dollar mintage figures', r'Barber', 'Barber half dollar', 50, 'Silver'),
 ('United States half dollar mintage figures', r'^Type [12]$', 'Walking Liberty half dollar', 50, 'Silver'),
 ('United States half dollar mintage figures', r'Franklin', 'Franklin half dollar', 50, 'Silver'),
 ('Kennedy half dollar mintage figures', r'.', 'Kennedy half dollar', 50, 'Silver'),
 ('Morgan dollar', r'.', 'Morgan dollar', 100, 'Silver'),
 ('Peace dollar', r'.', 'Peace dollar', 100, 'Silver'),
 ('Gold dollar', r'.', 'Gold dollar', 100, 'Gold'),
 ('Indian Head eagle', r'.', 'Indian Head eagle ($10)', 1000, 'Gold'),
 # lists read by parse_extra.py
 ('Eisenhower dollar', r'^Extra:', 'Eisenhower dollar', 100, 'Copper-nickel clad'),
 ('Sacagawea dollar', r'^Extra:', 'Sacagawea dollar', 100, 'Manganese brass'),
 ('Presidential dollar coin', r'^Extra:', 'Presidential dollar', 100, 'Manganese brass'),
 ('American Women quarters', r'^Extra:', 'American Women quarter', 25, 'Copper-nickel clad'),
]
def rule(page, sec, cap):
    for p, rx, ser, face, metal in RULES:
        if p == page and re.search(rx, sec or cap or ''): return ser, face, metal
    return None
def variety(page, sec, cap, ser, comment, rest):
    v = ''
    c = cap or ''
    if str(sec).startswith('Extra:'): return (comment or '')[:70]
    if page == 'Lincoln cent mintage figures':
        v = 'VDB on reverse' if c.startswith('VDB on reverse') else 'Steel (wartime)' if 'Steel' in c else ('Shell-case brass (wartime)' if c.startswith('Wartime cent, 1944') else '')
        m = re.match(r'^Lincoln Bicentennial cent "(.*?)"', c)
        if m: v = m.group(1)
    elif page in ('United States half dollar mintage figures', 'United States quarter mintage figures') and ser.startswith(('Draped', 'Capped', 'Seated', 'Standing', 'Walking')):
        v = re.sub(r',\s*\d{4}.*$', '', c).strip()
    elif page == 'America the Beautiful quarter mintage figures':
        v = sec
    elif page == 'Washington quarter mintage figures' and ser.startswith('DC'):
        v = sec
    elif page == 'United States nickel mintage figures' and ser.startswith('Jefferson'):
        v = 'Wartime (35% silver)' if c.startswith('Wartime') else 'Westward Journey' if c.startswith('Westward') else ''
    elif page == 'United States cent mintage figures' and ser == 'Indian Head cent':
        v = 'No shield on reverse' if c.startswith('No shield') else ''
    elif page == 'Gold dollar':
        v = 'Type 1' if 'Type 1' in c else ('Proof' if 'Proof' in c else '')
    co = re.sub(r'\[.*?\]', '', comment or '').strip()
    if co and len(co) <= 40 and re.search(r'(?i)variet|type|proof|doubled|over|large|small|no |with |open|closed|reverse|obverse|vdb|denticles|arrows|rays|plain|serif|mintmark|mint mark', co) and not re.search(r'(?i)first year|last year|key date|semi|lowest|highest|minted|mintage|struck|included|estimate', co):
        v = (v + '; ' if v else '') + co
    return v[:70]
S = {}; SR = []; C = []; seen = set()
proof = lambda co, rest, mint: 1 if re.search(r'(?i)^proof\b|proof only|;\s*proof$|^proof$', (co or '').strip()) or re.search(r'(?i)\bproof\b', rest or '') else 0
for page, sec, cap, year, mint, q, co, rest in R:
    r = rule(page, sec, cap)
    if not r: continue
    ser, face, metal = r
    if ser == 'Eisenhower dollar' and re.search(r'40% silver', co or ''): metal = '40% silver'
    if ser == 'Kennedy half dollar': metal = 'Silver' if year == 1964 else ('40% silver' if year <= 1970 else 'Copper-nickel clad')
    if page == 'Gold dollar' and 'Proof' in (cap or ''): continue
    mint = (mint or 'P').strip('() ').upper() or 'P'
    if mint not in ('P', 'D', 'S', 'O', 'CC', 'W', 'C'): mint = 'P'
    if ser == 'Roosevelt dime' and metal == 'Silver' and year > 1964: continue
    v = variety(page, sec, cap, ser, co, rest)
    pf = proof(co, rest, mint) or (1 if re.search(r'(?i)(^|;\s*)(matte |silver )?proof( only)?$', v) else 0)
    v = re.sub(r'(?i)(^|;\s*)(proof only|proof)$', '', v).strip('; ')
    v = re.sub(r'(?i)^doubled die errors are known\.?$', '', v)
    k = (ser, metal, year, mint, v, pf)
    if k in seen: continue
    seen.add(k)
    sk = (ser, metal)
    if sk not in S:
        S[sk] = len(SR); SR.append([ser, {1: 'Cent', 5: 'Nickel', 10: 'Dime', 25: 'Quarter', 50: 'Half dollar', 100: 'Dollar', 1000: 'Eagle'}[face], face, metal, year, year, 'Gold' if metal == 'Gold' and face >= 100 else FAM.get(face, 'Gold')])
    s = SR[S[sk]]; s[4] = min(s[4], year); s[5] = max(s[5], year)
    C.append([S[sk], year, mint, q or 0, v, pf])
order = {f: i for i, f in enumerate(['Cents', 'Nickels', 'Dimes', 'Quarters', 'Half dollars', 'Dollars', 'Gold'])}
idx = sorted(range(len(SR)), key=lambda i: (order[SR[i][6]], SR[i][4], SR[i][0]))
remap = {o: n for n, o in enumerate(idx)}; SR = [SR[i] for i in idx]
C = sorted([[remap[c[0]]] + c[1:] for c in C], key=lambda c: (c[0], c[1], ['P', 'C', 'D', 'O', 'S', 'CC', 'W'].index(c[2]), c[4]))
slugify = lambda x: re.sub(r'[^a-z0-9]+', '-', x.lower()).strip('-')
SHORT = {'Lincoln Wheat cent': 'wheat-cent', 'Lincoln Memorial cent': 'memorial-cent', 'Lincoln Bicentennial cent': 'bicentennial-cent', 'Lincoln Shield cent': 'shield-cent',
         'Indian Head cent': 'indian-cent', 'Liberty Head (V) nickel': 'v-nickel', 'Coronet (Matron Head) large cent': 'coronet-cent', 'Indian Head eagle ($10)': 'indian-eagle',
         'Standing Liberty quarter, gold centennial': 'slq-gold', 'Washington quarter, Bicentennial': 'washington-quarter-bicentennial'}
used = set()
for c in C:
    ser = SR[c[0]][0]; base = SHORT.get(ser) or slugify(ser)
    k = f"{base}-{c[1]}{'' if c[2] == 'P' else c[2].lower()}" + (('-' + slugify(c[4])[:28].strip('-')) if c[4] else '') + ('-proof' if c[5] else '')
    k0, n = k, 2
    while k in used: k = f'{k0}-{n}'; n += 1
    used.add(k); c.append(k)
json.dump({'v': 'Wikipedia mintage tables (Dec 2026)', 'src': 'Mintage figures from Wikipedia (CC BY-SA), from US Mint records', 's': SR, 'c': C},
          open('data/coins.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print(len(C), 'US coins in', len(SR), 'series'); print(collections.Counter(SR[c[0]][6] for c in C))

# ---- bullion programs: sizes and years are the programs' published specs; mintages from Wikipedia where a table gives one by year
P = [
 # program, metal, country, mint, sizes (oz), first, last (0 = still made), family
 ['American Silver Eagle', 'Silver', 'United States', 'US Mint', [[1, 1986]], 1986, 0, 'US Mint'],
 ['American Gold Eagle', 'Gold', 'United States', 'US Mint', [[1, 1986], [.5, 1986], [.25, 1986], [.1, 1986]], 1986, 0, 'US Mint'],
 ['American Gold Buffalo', 'Gold', 'United States', 'US Mint', [[1, 2006]], 2006, 0, 'US Mint'],
 ['American Platinum Eagle', 'Platinum', 'United States', 'US Mint', [[1, 1997]], 1997, 0, 'US Mint'],
 ['American Palladium Eagle', 'Palladium', 'United States', 'US Mint', [[1, 2017]], 2017, 0, 'US Mint'],
 ['America the Beautiful 5 oz silver', 'Silver', 'United States', 'US Mint', [[5, 2010]], 2010, 2021, 'US Mint'],
 ['Canadian Silver Maple Leaf', 'Silver', 'Canada', 'Royal Canadian Mint', [[1, 1988]], 1988, 0, 'World mints'],
 ['Canadian Gold Maple Leaf', 'Gold', 'Canada', 'Royal Canadian Mint', [[1, 1979], [.5, 1986], [.25, 1982], [.1, 1982]], 1979, 0, 'World mints'],
 ['Krugerrand', 'Gold', 'South Africa', 'South African Mint', [[1, 1967], [.5, 1980], [.25, 1980], [.1, 1980]], 1967, 0, 'World mints'],
 ['Silver Britannia', 'Silver', 'United Kingdom', 'Royal Mint', [[1, 1997]], 1997, 0, 'World mints'],
 ['Gold Britannia', 'Gold', 'United Kingdom', 'Royal Mint', [[1, 1987]], 1987, 0, 'World mints'],
 ['Vienna Philharmonic, gold', 'Gold', 'Austria', 'Austrian Mint', [[1, 1989], [.5, 1994], [.25, 1989], [.1, 1989]], 1989, 0, 'World mints'],
 ['Vienna Philharmonic, silver', 'Silver', 'Austria', 'Austrian Mint', [[1, 2008]], 2008, 0, 'World mints'],
 ['Chinese Silver Panda', 'Silver', 'China', 'China Gold Coin', [[1, 1983]], 1983, 0, 'World mints'],
 ['Chinese Gold Panda', 'Gold', 'China', 'China Gold Coin', [[1, 1982]], 1982, 0, 'World mints'],
 ['Australian Silver Kookaburra', 'Silver', 'Australia', 'Perth Mint', [[1, 1990]], 1990, 0, 'World mints'],
 ['Australian Gold Nugget (Kangaroo)', 'Gold', 'Australia', 'Perth Mint', [[1, 1986]], 1986, 0, 'World mints'],
 ['Australian Silver Kangaroo', 'Silver', 'Australia', 'Perth Mint', [[1, 2016]], 2016, 0, 'World mints'],
]
cur = 2026
PI = {p[0]: i for i, p in enumerate(P)}
MQ = collections.defaultdict(int)
for page, sec, cap, year, mint, q, co, rest in R:
    key = {'American Buffalo (coin)': 'American Gold Buffalo', 'American Palladium Eagle': 'American Palladium Eagle',
           'America the Beautiful silver bullion coins': 'America the Beautiful 5 oz silver'}.get(page)
    if page == 'Canadian Silver Maple Leaf' and sec == 'Mintage (main series)': key = 'Canadian Silver Maple Leaf'
    if page == 'Chinese Silver Panda': key = 'Chinese Silver Panda'
    if key and q: MQ[(key, year)] = max(MQ[(key, year)], q)
B = []
for i, p in enumerate(P):
    for y in range(p[5], (p[6] or cur) + 1):
        B.append([i, y, MQ.get((p[0], y), 0)])
json.dump({'v': 'Mint programs (Dec 2026)', 'src': 'Programs, sizes and years: the mints\' published specifications; mintages from Wikipedia where listed', 'p': P, 'b': B},
          open('data/bullion.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print(len(B), 'bullion coin-years in', len(P), 'programs,', sum(1 for b in B if b[2]), 'with a mintage')
for f in ('data/coins.json', 'data/bullion.json'): print(f, os.path.getsize(f) // 1024, 'KB')
