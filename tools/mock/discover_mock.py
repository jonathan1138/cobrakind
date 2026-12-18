# Discovery mockups (JD, Dec 18): Sealed browse page and grouped search. Data: tcgcsv.com Pokémon groups/products.
import json,re,html,os
W='/home/claude/work/tcg/'
G={g['groupId']:g for g in json.load(open(W+'pk_groups.json'))['results']}
def sealed(gid):
    P=json.load(open(W+f'pk/{gid}.json'))['results'];return [p for p in P if not any(e['name'] in('Number','Rarity') for e in p.get('extendedData',[]))]
exec(open('sets_mock.py').read().split("ORDER=")[0].split("def short")[0])
def short(n,setn):
    n=re.sub(r'^(Pokémon |Pokemon )','',n)
    for k in [setn,re.sub(r'^[A-Z0-9]+: ','',setn),re.sub(r'^ME\d*: |^SV\d*: |^SWSH\d*: ','',setn)]:n=n.replace(k+' ','')
    return n.strip()
def kind(n):
    l=n.lower()
    if l.endswith(' case') or ' case ' in l:return 'case'
    if 'booster box' in l or 'booster display' in l:return 'etb'
    if 'booster pack' in l or 'blister' in l:return 'pack'
    if 'elite trainer' in l or 'booster bundle' in l:return 'etb'
    if 'premium' in l:return 'upc'
    if 'tin' in l:return 'tin'
    if 'deck' in l:return 'deck'
    return 'col'
def box(k,seed):
    hue=[150,170,190,135,205,20,265][seed%7];grad=f'linear-gradient(135deg,hsl({hue} 55% 62%),hsl({hue+40} 50% 42%))'
    if k=='case':return '<i class="bx case"><b>CASE</b></i>'
    extra='<s></s>' if k=='upc' else ''
    return f'<i class="bx {k}" style="--g:{grad}"><b>◆</b>{extra}</i>'
def tile(t,k,mp,i,setn=None):
    sub=f'<span class="ts">{html.escape(setn)}</span>' if setn else ''
    return f'<a class="tile"><span class="art">{box(k,i)}</span><span class="tn">{html.escape(t)}</span>{sub}<span class="tp">{"$"+format(round(mp),",") if mp else "No sales yet"}<em>Sealed</em></span></a>'
newest=sorted([g for g in G.values() if os.path.exists(W+f"pk/{g['groupId']}.json")],key=lambda g:g.get('publishedOn',''),reverse=True)
TOP=('elite trainer box','booster bundle','booster box','ultra-premium','booster pack')
secs=''
n=0
for g in newest:
    S=[p for p in sealed(g['groupId']) if any(t in p['name'].lower() for t in TOP) and 'case' not in p['name'].lower() and 'code card' not in p['name'].lower()]
    pr={}
    try:pr={p['productId']:p.get('marketPrice') for p in json.load(open(W+f"pr_{g['groupId']}.json"))['results']}
    except Exception:pass
    if len(S)<2 or 'Miscellaneous' in g['name'] or 'Promo' in g['name']:continue
    allc=len(sealed(g['groupId']))
    secs+=f'<section class="sec"><div class="sh"><h3>{html.escape(re.sub(r"^[A-Z]+[0-9.]*: ","",g["name"]))}</h3><span>{allc} sealed</span><a class="sa">See all ›</a></div><div class="shelf">'+''.join(tile(short(p['name'],g['name']),kind(p['name']),pr.get(p['productId']),i) for i,p in enumerate(S[:8]))+'</div></section>'
    n+=1
    if n==4:break
TOT=sum(len(sealed(g['groupId'])) for g in newest)
CH=['All','Booster boxes','Elite Trainer Boxes','Booster bundles','Premium collections','Collections','Tins','Packs','Decks','Factory cases']
head='''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="sets_mock.css"><link rel="stylesheet" href="discover_mock.css"></head><body>
<header><span class="hb">≡</span><span class="logo"><i>cobra</i>kind</span><span class="pick">Pokémon TCG ▾</span><span class="av">JD</span></header><main>'''
foot='</main><nav class="tb"><span class="on">▦<br>Markets</span><span>⌕<br>Search</span><span>↗<br>Watchlist</span><span>◫<br>Baskets</span><span>✉<br>Messages</span><span>⇄<br>Blotter</span></nav></body></html>'
expl='''<div class="exp"><span class="mk">⌁<br><b>Market</b></span><div class="eg"><p>◎ Explore</p><div class="eq"><a class="{a}"><b>Cards</b><small>Search 20,776</small></a><a class="{b}"><b>Sealed</b><small>2,995 boxes and packs</small></a><a><b>By set</b><small>177 sets</small></a><a><b>Chase cards</b><small>Ultra rares and up</small></a></div></div></div>'''
p1=head+'<p class="crumb"><span class="bk">‹</span>Pokémon cards / Sealed</p>'+expl.format(a='',b='on')+f'<h1>Sealed products</h1><p class="sub">{TOT:,} boxes, packs, tins and collections from 176 sets, each with its own market. Newest sets first.</p><div class="srch">⌕ <span>Box or set, like elite trainer box or 151</span></div><div class="chips">'+''.join(f'<button class="{"on" if i==0 else ""}">{c}</button>' for i,c in enumerate(CH))+'</div>'+secs+foot
open('disc_sealed.html','w').write(p1)
# grouped search
P30=sealed(24722);pr30={p['productId']:p.get('marketPrice') for p in json.load(open(W+'p24722.json'))['results']}
S30=[p for p in P30 if 'code card' not in p['name'].lower() and 'case' not in p['name'].lower()]
S30.sort(key=lambda p:-(pr30.get(p['productId']) or 0))
cards=[('Mew ex','152/128 · Special Illustration Rare','$140'),('Gengar ex','148/128 · Special Illustration Rare','$128'),('Sylveon ex','150/128 · Special Illustration Rare','$121'),('Pikachu','30/128 · Rare','$4')]
p2=head+'''<div class="sbox">⌕ <b>30th celebration</b><span>×</span></div>
<div class="chips tchips"><button class="on">All <small>218</small></button><button>Sets <small>2</small></button><button>Sealed <small>56</small></button><button>Cards <small>161</small></button></div>
<section class="sec"><div class="sh"><h3>Sets</h3><span>2</span></div>
<a class="srow"><span class="sic">▤</span><span class="sm"><b>30th Celebration</b><small>Set · Mega Evolution · 161 cards · 56 sealed products</small></span><span class="go">›</span></a>
<a class="srow"><span class="sic">▤</span><span class="sm"><b>30th Celebration: Classic Collection</b><small>Set · 30 cards</small></span><span class="go">›</span></a></section>
<section class="sec"><div class="sh"><h3>Sealed</h3><span>56</span><a class="sa">See all ›</a></div><div class="shelf">'''+''.join(tile(short(p['name'],'30th Celebration'),kind(p['name']),pr30.get(p['productId']),i) for i,p in enumerate(S30[:8]))+'''</div></section>
<section class="sec"><div class="sh"><h3>Cards</h3><span>161</span><a class="sa">See all ›</a></div>'''+''.join(f'<a class="srow"><span class="sic card">◆</span><span class="sm"><b>{a}</b><small>Card · 30th Celebration {b}</small></span><span class="pr">{c}</span></a>' for a,b,c in cards)+'</section>'+foot
open('disc_search.html','w').write(p2)
print(TOT,n)
