import json,os,urllib.request,urllib.parse,concurrent.futures as cf,sys
key=sys.argv[1];d=json.load(open(f'/home/claude/cobrakind/data/p/{key}.json'));repo=d['repo']
B=f'https://raw.githubusercontent.com/libretro-thumbnails/{repo}/master/Named_Boxarts/'
def safe(n):
    for ch in '&*/:`<>?\\|"':n=n.replace(ch,'_')
    return n
out=f'box_{key}';os.makedirs(out,exist_ok=True)
def one(g):
    if not g.get('img'):return g['i'],'noref'
    p=f"{out}/{g['i']}.png"
    if os.path.exists(p):return g['i'],'ok'
    try:
        r=urllib.request.urlopen(B+urllib.parse.quote(safe(g['img'])+'.png'),timeout=60).read();open(p,'wb').write(r);return g['i'],'ok'
    except Exception as e:return g['i'],'miss:'+str(e)[:40]
with cf.ThreadPoolExecutor(8) as ex:R=list(ex.map(one,d['games']))
from collections import Counter
print(key,len(d['games']),Counter(x[1].split(':')[0] for x in R))
json.dump(dict(R),open(f'status_{key}.json','w'))
