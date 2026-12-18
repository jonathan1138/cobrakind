# Mockup: a Pokémon set page with Cards | Sealed | Complete set (JD, Dec 18). Data: tcgcsv.com (TCGplayer catalog), 30th Celebration.
import json,re,html
P=json.load(open('/home/claude/work/tcg/g24722.json'))['results'];PR={p['productId']:p for p in json.load(open('/home/claude/work/tcg/p24722.json'))['results']}
S=[p for p in P if not any(e['name'] in('Number','Rarity') for e in p.get('extendedData',[]))]
def short(n):
    n=re.sub(r'^(Pokémon |Pokemon )?30th Celebration ','',n);return n
def kind(n):
    l=n.lower()
    if 'costco' in l or "sam's" in l:return 'store','Store exclusives'
    if l.endswith(' case') or ' case ' in l or 'display case' in l:return 'case','Factory cases'
    if 'booster pack' in l or 'classic collection pack' in l or 'blister' in l:return 'pack','Packs'
    if 'elite trainer' in l or 'booster bundle' in l:return 'etb','Boxes and bundles'
    if 'ultra-premium' in l or 'premium collection' in l:return 'upc','Premium collections'
    if 'tin' in l or 'display' in l:return 'tin','Tins'
    if 'battle deck' in l:return 'deck','Decks'
    return 'col','Collections'
ORDER=['Boxes and bundles','Premium collections','Packs','Collections','Tins','Decks','Store exclusives','Factory cases']
G={}
for p in S:
    k,g=kind(p['name']);mp=PR.get(p['productId'],{}).get('marketPrice')
    G.setdefault(g,[]).append((short(p['name']),k,mp))
for g in G:G[g].sort(key=lambda x:-(x[2] or 0))
N=sum(len(v) for v in G.values())
def box(k,seed):
    hue=[150,170,190,135,205][seed%5]
    grad=f'linear-gradient(135deg,hsl({hue} 55% 62%),hsl({hue+40} 50% 42%))'
    if k=='pack':return f'<i class="bx pack" style="--g:{grad}"><b>30</b></i>'
    if k=='tin':return f'<i class="bx tin" style="--g:{grad}"><b>30</b></i>'
    if k=='case':return f'<i class="bx case"><b>CASE</b></i>'
    if k=='deck':return f'<i class="bx deck" style="--g:{grad}"><b>30</b></i>'
    if k=='upc':return f'<i class="bx upc" style="--g:{grad}"><b>30</b><s></s></i>'
    return f'<i class="bx {k}" style="--g:{grad}"><b>30</b></i>'
def tile(t,k,mp,i):
    return f'<a class="tile"><span class="art">{box(k,i)}</span><span class="tn">{html.escape(t)}</span><span class="tp">{"$"+format(round(mp),",") if mp else "No sales yet"}<em>Sealed</em></span></a>'
secs=''.join(f'<section class="sec"><div class="sh"><h3>{g}</h3><span>{len(G[g])}</span></div><div class="shelf">{"".join(tile(t,k,mp,i) for i,(t,k,mp) in enumerate(G[g]))}</div></section>' for g in ORDER if g in G)
upc=next(x for x in G['Premium collections'] if 'Day' in x[0])
page=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<link rel="stylesheet" href="sets_mock.css"></head><body>
<header><span class="hb">≡</span><span class="logo"><i>cobra</i>kind</span><span class="pick">Pokémon TCG ▾</span><span class="av">JD</span></header>
<main><p class="crumb"><span class="bk">‹</span>Pokémon cards / Mega Evolution / 30th Celebration</p>
<div class="hero"><div class="ht"><h1>30th Celebration <span class="code">30C</span></h1>
<p class="sub">Mega Evolution era · released Sept 16, 2026</p>
<div class="stats"><div><b>161</b><span>cards</span></div><div><b>{N}</b><span>sealed products</span></div><div><b>$2,140</b><span>complete set</span></div><div><b>$8</b><span>booster pack</span></div></div></div>
<div class="hart">{box('upc',0)}{box('etb',2)}{box('pack',1)}</div></div>
<div class="tabs"><button>Cards <small>161</small></button><button class="on">Sealed <small>{N}</small></button><button>Complete set</button></div>
<p class="lede">Every boxed product for this set, each with its own market. Prices are the last sale for a factory-sealed copy.</p>
<div class="chips"><button class="on">All</button>{"".join(f"<button>{g}</button>" for g in ORDER if g in G)}</div>
{secs}
</main><nav class="tb"><span class="on">▦<br>Markets</span><span>⌕<br>Search</span><span>↗<br>Watchlist</span><span>◫<br>Baskets</span><span>✉<br>Messages</span><span>⇄<br>Blotter</span></nav>
</body></html>'''
open('sets_mock.html','w').write(page)
print(N,{g:len(v) for g,v in G.items()})
