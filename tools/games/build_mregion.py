"""Region masks for the modern games market: one hex digit per game, in the same order as data/p/<key>.json.
1 = North America, 2 = Europe (PAL), 4 = Japan, 8 = Asia. Run from the repo root."""
import json
P=json.load(open('data/platforms.json'));B={'NA':1,'PAL':2,'JP':4,'ASIA':8};out={}
for p in P:
    if p.get('mk')!='modern':continue
    G=json.load(open(f"data/p/{p['key']}.json"))['games']
    out[p['key']]=''.join('%x'%sum({B.get(r['rc'],0) for r in g['rel']}) for g in G)
json.dump(out,open('data/mregion.json','w'),separators=(',',':'))
print({k:len(v) for k,v in out.items()})
