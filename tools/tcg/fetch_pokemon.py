"""Pull the English Pokémon TCG card list from the PokemonTCG/pokemon-tcg-data GitHub repo (MIT).
That repo is frozen (the pokemontcg.io API goes offline Mar 1 2027), so later sets come from TCGdex.
Usage: python3 tools/tcg/fetch_pokemon.py OUTDIR   -> OUTDIR/sets.json and OUTDIR/cards/<set>.json (raw)"""
import json,os,sys,urllib.request,concurrent.futures as cf
B='https://raw.githubusercontent.com/PokemonTCG/pokemon-tcg-data/master/'
out=sys.argv[1] if len(sys.argv)>1 else '/tmp/pokemon_raw';os.makedirs(out+'/cards',exist_ok=True)
get=lambda p:urllib.request.urlopen(B+p,timeout=60).read()
sets=json.loads(get('sets/en.json'));open(out+'/sets.json','w').write(json.dumps(sets))
def one(s):
    p=f"{out}/cards/{s['id']}.json"
    if not os.path.exists(p):open(p,'wb').write(get(f"cards/en/{s['id']}.json"))
    return s['id']
with cf.ThreadPoolExecutor(4) as ex:done=list(ex.map(one,sets))
print(len(sets),'sets fetched to',out)
