import json,os,io,time,hashlib,urllib.request,concurrent.futures as cf
from PIL import Image
U=json.load(open('fk_urls.json'));M=json.load(open('fk_match.json'))
os.makedirs('raw',exist_ok=True);os.makedirs('img/funko',exist_ok=True)
UA={'User-Agent':'CobraKind/0.1 (catalogue pictures)'}
def one(name):
    x=U.get(name)
    if not x:return name,None
    f='raw/'+hashlib.md5(name.encode()).hexdigest()+'.webp'
    if os.path.exists(f):return name,f
    for t in range(4):
        try:
            b=urllib.request.urlopen(urllib.request.Request(x['u'],headers=UA),timeout=60).read();break
        except Exception:time.sleep(2+3*t);b=None
    if not b:return name,None
    try:
        im=Image.open(io.BytesIO(b));im.load()
        if im.mode in('RGBA','LA','P'):
            im=im.convert('RGBA');bg=Image.new('RGB',im.size,(255,255,255));bg.paste(im,mask=im.split()[-1]);im=bg
        else:im=im.convert('RGB')
        if min(im.size)<120:return name,None
        im.thumbnail((600,600),Image.LANCZOS);im.save(f,'WEBP',quality=80,method=4);return name,f
    except Exception:return name,None
names=sorted(set(M.values()))
R={}
with cf.ThreadPoolExecutor(8) as ex:
    for k,(n,f) in enumerate(ex.map(one,names)):
        R[n]=f
        if k%500==0:print(k,len(names),flush=True)
ok=0;cred={}
for i,n in M.items():
    f=R.get(n)
    if not f:continue
    dst=f'img/funko/{i}.webp'
    if not os.path.exists(dst):os.link(f,dst)
    ok+=1;cred[i]=U[n]['page']
json.dump(cred,open('fk_ok.json','w'))
print('files ok',sum(1 for v in R.values() if v),'pops with picture',ok)
