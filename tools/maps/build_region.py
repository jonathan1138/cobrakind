"""Build data/geo/<key>.json for one metro area from public datasets.
Usage: python3 build_region.py <srcdir> <key>
srcdir holds Natural Earth 10m geojson (roads, lakes, lakes_north_america, rivers_north_america,
urban_areas, populated_places_simple), us-atlas counties-10m.json and the US Cities Database us_cities.csv."""
import json, csv, collections, sys, os
REG = {
 'mke': dict(name='Milwaukee area', st='WI', fips='55', bb=(-89.05, 42.35, -86.95, 43.75),
   cities={'Milwaukee':0,'Waukesha':1,'Racine':1,'Kenosha':1,'Brookfield':1,'Oak Creek':1,'Mequon':1,'West Bend':1,'Menomonee Falls':1,'Franklin':1,'New Berlin':1,'Port Washington':1,'Oconomowoc':1,
     'Cudahy':2,'South Milwaukee':2,'Germantown':2,'Cedarburg':2,'Grafton':2,'Muskego':2,'Pewaukee':2,'Hartland':2,'Mukwonago':2,'Hales Corners':2,'Greendale':2,'Sussex':2,'Elm Grove':2,'Butler':2,'Caledonia':2,'Sturtevant':2,'Thiensville':2,'Richfield':2,'Delafield':2,'Big Bend':2,'Pleasant Prairie':2,'Burlington':2,'Union Grove':2,'Hartford':2,'Jackson':2,'Slinger':2,'Saukville':2,'Lannon':2,'Merton':2,'Nashotah':2,'Dousman':2,'Eagle':2,'Waterford':2},
   extra=[('West Allis',43.0167,-88.0070,1),('Wauwatosa',43.0495,-88.0076,1),('Greenfield',42.9614,-88.0126,2),('Glendale',43.1353,-87.9356,2),('Shorewood',43.0889,-87.8876,2),('Whitefish Bay',43.1133,-87.9001,2),('Fox Point',43.1575,-87.9017,2),('Brown Deer',43.1633,-88.0137,2),('St. Francis',42.9675,-87.8776,2)]),
 'dfw': dict(name='Dallas–Fort Worth area', st='TX', fips='48', bb=(-98.35, 31.95, -95.85, 33.85),
   cities={'Dallas':0,'Fort Worth':0,'Arlington':1,'Plano':1,'Irving':1,'Garland':1,'Frisco':1,'Mckinney':1,'Grand Prairie':1,'Denton':1,'Mesquite':1,'Carrollton':1,'Richardson':1,'Lewisville':1,'Allen':1,'Rockwall':1,'Waxahachie':1,'Weatherford':1,'Mansfield':1,'Grapevine':1,'Cleburne':1,'Terrell':1,'Decatur':1,
     'Flower Mound':2,'Rowlett':2,'Euless':2,'Desoto':2,'Bedford':2,'Cedar Hill':2,'Wylie':2,'Keller':2,'Coppell':2,'Duncanville':2,'The Colony':2,'Southlake':2,'Burleson':2,'Little Elm':2,'Prosper':2,'Forney':2,'Haltom City':2,'Hurst':2,'Lancaster':2,'Addison':2,'Sachse':2,'Midlothian':2,'Celina':2,'Princeton':2,'Colleyville':2,'North Richland Hills':2,'Azle':2,'Seagoville':2,'Crowley':2,'Royse City':2,'Anna':2,'Red Oak':2,'Ennis':2,'Kaufman':2,'Sanger':2,'Aubrey':2,'Melissa':2,'Fate':2,'Sunnyvale':2,'Granbury':2,'Gainesville':2,'Sherman':2,'Corsicana':2,'Greenville':2},
   extra=[]),
}
FIX={'Mckinney':'McKinney','Desoto':'DeSoto','Ft.  Worth':'Fort Worth','Saint Francis':'St. Francis'}
src, key = sys.argv[1], sys.argv[2]; G = REG[key]; BB = G['bb']
inb = lambda c: BB[0] <= c[0] <= BB[2] and BB[1] <= c[1] <= BB[3]
R = lambda c: [round(c[0], 4), round(c[1], 4)]
def pts(g):
    t, c = g['type'], g['coordinates']
    return [c] if t == 'Point' else c if t in ('LineString', 'MultiPoint') else [p for r in c for p in r] if t in ('Polygon', 'MultiLineString') else [p for P in c for r in P for p in r]
lines = lambda g: [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
polys = lambda g: [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
def clipline(L):
    out, cur = [], []
    for i, p in enumerate(L):
        if inb(p) or (i + 1 < len(L) and inb(L[i + 1])) or (i and inb(L[i - 1])): cur.append(R(p))
        else:
            if len(cur) > 1: out.append(cur)
            cur = []
    if len(cur) > 1: out.append(cur)
    return out
def clipring(P):
    x0, y0, x1, y1 = BB
    ix = lambda x: (lambda a, b: [x, a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])])
    iy = lambda y: (lambda a, b: [a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]), y])
    for ins, it in [(lambda p: p[0] >= x0, ix(x0)), (lambda p: p[0] <= x1, ix(x1)), (lambda p: p[1] >= y0, iy(y0)), (lambda p: p[1] <= y1, iy(y1))]:
        out = []
        for i in range(len(P)):
            a, b = P[i - 1], P[i]
            if ins(b):
                if not ins(a): out.append(it(a, b))
                out.append(b)
            elif ins(a): out.append(it(a, b))
        P = out
        if not P: break
    return [R(p) for p in P]
def clippolys(g):
    P = [[clipring(r) for r in poly] for poly in polys(g)]
    P = [[r for r in poly if len(r) > 2] for poly in P]
    return [poly for poly in P if poly]
load = lambda f: [x for x in json.load(open(os.path.join(src, f + '.geojson')))['features'] if x['geometry'] and any(inb(p) for p in pts(x['geometry']))]
roads = [{'n': f['properties'].get('name') or '', 't': 'i' if f['properties'].get('type') in ('Major Highway', 'Beltway') else 's', 'c': s}
         for f in load('ne_10m_roads') if f['properties'].get('featurecla') == 'Road' and 'Ferry' not in (f['properties'].get('type') or '') for L in lines(f['geometry']) for s in clipline(L)]
rivers = [{'n': (f['properties'].get('name') or '').replace('  ', ' '), 'c': s} for f in load('ne_10m_rivers_north_america') for L in lines(f['geometry']) for s in clipline(L)]
lakes = [{'n': f['properties'].get('name'), 'p': P} for f in load('ne_10m_lakes') + load('ne_10m_lakes_north_america') for P in [clippolys(f['geometry'])] if P]
urban = [{'p': P} for f in load('ne_10m_urban_areas') for P in [clippolys(f['geometry'])] if P]
T = json.load(open(os.path.join(src, 'counties-10m.json'))); sc, tl = T['transform']['scale'], T['transform']['translate']
arcs = []
for a in T['arcs']:
    x = y = 0; ps = []
    for dx, dy in a: x += dx; y += dy; ps.append([x * sc[0] + tl[0], y * sc[1] + tl[1]])
    arcs.append(ps)
arc = lambda i: arcs[i] if i >= 0 else arcs[~i][::-1]
def ring(idx):
    ps = []
    for i in idx: a = arc(i); ps += a if not ps else a[1:]
    return ps
counties = []
for g in T['objects']['counties']['geometries']:
    if not str(g.get('id', '')).startswith(G['fips']): continue
    rs = [ring(r) for r in (g['arcs'] if g['type'] == 'Polygon' else [r for P in g['arcs'] for r in P])]
    if any(inb(p) for r in rs for p in r): counties.append({'n': g['properties']['name'], 'p': [[R(p) for p in r] for r in rs]})
acc = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(src, 'us_cities.csv'))):
    if r['STATE_CODE'] == G['st'] and r['CITY'] in G['cities']: acc[r['CITY']].append((float(r['LONGITUDE']), float(r['LATITUDE'])))
NE = {FIX.get(f['properties']['name'], f['properties']['name']): f['geometry']['coordinates'] for f in load('ne_10m_populated_places_simple')}
cities = []
for n, rk in G['cities'].items():
    nn = FIX.get(n, n)
    if nn in NE: lon, lat = NE[nn]
    elif acc[n]: L = acc[n]; lon = sorted(x for x, y in L)[len(L) // 2]; lat = sorted(y for x, y in L)[len(L) // 2]
    else: continue
    if inb((lon, lat)): cities.append({'n': nn, 'c': [round(lon, 4), round(lat, 4)], 'r': rk})
have = {c['n'] for c in cities}
cities += [{'n': n, 'c': [lon, lat], 'r': rk} for n, lat, lon, rk in G['extra'] if n not in have]
D = {'name': G['name'], 'src': 'Natural Earth (public domain), US Census via us-atlas (ISC), US Cities Database (MIT)' + ('; inner-ring suburb points from public gazetteer coordinates' if G['extra'] else ''),
     'bbox': BB, 'roads': roads, 'rivers': rivers, 'lakes': lakes, 'urban': urban, 'counties': counties, 'cities': cities}
s = json.dumps(D, separators=(',', ':'))
open(os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'geo', key + '.json'), 'w').write(s)
print(key, len(s), 'roads', len(roads), 'lakes', [l['n'] for l in lakes], 'counties', len(counties), 'cities', len(cities))
