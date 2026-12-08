import os,sys,urllib.request,urllib.parse,concurrent.futures as cf
repo=sys.argv[1];d=f'repos/{repo}'
B=f'https://raw.githubusercontent.com/libretro-thumbnails/{repo}/master/'
L=[l.strip() for l in open(f'{d}.need') if l.strip()]
miss=[p for p in L if not os.path.isfile(os.path.join(d,p))]
def get(p):
    fp=os.path.join(d,p)
    for _ in range(4):
        try:
            b=urllib.request.urlopen(B+urllib.parse.quote(p),timeout=60).read()
        except Exception as e:return 'err'
        if b[:4]==b'\x89PNG':
            os.makedirs(os.path.dirname(fp),exist_ok=True)
            if os.path.islink(fp):os.remove(fp)
            open(fp,'wb').write(b);return 'ok'
        p='Named_Boxarts/'+b.decode(errors='ignore').strip()   # a link: fetch its target
    return 'bad'
from collections import Counter
with cf.ThreadPoolExecutor(12) as ex:R=list(ex.map(get,miss))
print(repo,'missing',len(miss),Counter(R))
