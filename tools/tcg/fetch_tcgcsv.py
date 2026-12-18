# Fetch TCGplayer's catalog for one category from tcgcsv.com (allowed host): groups, then products and prices per group.
# python3 fetch_tcgcsv.py 3 /home/claude/work/tcg/   (3 = Pokémon, 1 = Magic). Then build_pk_sealed.py (after matching groups to our sets -> map.json).
import json,os,subprocess,sys,concurrent.futures as cf
cat=sys.argv[1];W=sys.argv[2];os.makedirs(W+'pk',exist_ok=True)
g=W+'pk_groups.json';subprocess.run(['curl','-s','--max-time','60','-o',g,f'https://tcgcsv.com/tcgplayer/{cat}/groups'])
G=json.load(open(g))['results']
def one(x):
    i=x['groupId']
    subprocess.run(['curl','-s','--max-time','60','-o',W+f'pk/{i}.json',f'https://tcgcsv.com/tcgplayer/{cat}/{i}/products'])
    subprocess.run(['curl','-s','--max-time','60','-o',W+f'pr_{i}.json',f'https://tcgcsv.com/tcgplayer/{cat}/{i}/prices'])
with cf.ThreadPoolExecutor(4) as ex:list(ex.map(one,G))
print(len(G),'groups')
