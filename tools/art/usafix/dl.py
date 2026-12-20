import json,os,urllib.request,urllib.parse,concurrent.futures as cf,io
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=json.load(open('replace.json'))
def get(repo,name,depth=0):
    u=f'https://raw.githubusercontent.com/libretro-thumbnails/{repo}/master/Named_Boxarts/'+urllib.parse.quote(name+'.png')
    b=urllib.request.urlopen(u,timeout=60).read()
    if b[:4]!=b'\x89PNG' and depth<3:
        t=b.decode().strip()
        if t.endswith('.png'):t=t[:-4]
        return get(repo,t,depth+1)
    return b
def one(o):
    out='out/'+o['path']
    if os.path.exists(out):return o['path'],'skip'
    try:
        b=get(o['repo'],o['new'])
        im=Image.open(io.BytesIO(b)).convert('RGBA');bg=Image.new('RGBA',im.size,(255,255,255,255));bg.alpha_composite(im);im=bg.convert('RGB')
        os.makedirs(os.path.dirname(out),exist_ok=True)
        w=im.copy();w.thumbnail((400,560),Image.LANCZOS);w.save(out,'WEBP',quality=80,method=4)
        return o['path'],'ok'
    except Exception as e:return o['path'],'ERR '+str(e)[:80]
with cf.ThreadPoolExecutor(8) as ex:res=list(ex.map(one,R))
bad=[r for r in res if not r[1] in('ok','skip')];print(len(res),'bad',len(bad),bad[:5])
