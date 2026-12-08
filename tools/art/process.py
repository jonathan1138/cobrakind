import json,os,sys,colorsys,concurrent.futures as cf
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
M=json.load(open('/home/claude/work/boxart/match.json'))
P=json.load(open('/home/claude/work/boxart/retro_platforms.json'))
OUT='/home/claude/work/boxart/web'
def hx(c):return '#%02X%02X%02X'%tuple(c)
def top_cols(im,n,minsep=2500,satw=False):
    q=im.quantize(colors=12,method=Image.Quantize.MEDIANCUT);Pl=q.getpalette();cnt=q.getcolors()
    def score(t):
        k,ix=t;c=Pl[ix*3:ix*3+3];h,l,s=colorsys.rgb_to_hls(*[x/255 for x in c]);return k*(0.35+s*(1-abs(l-.5)*1.2)) if satw else k
    out=[]
    for k,ix in sorted(cnt,key=score,reverse=True):
        c=tuple(Pl[ix*3:ix*3+3])
        if all(sum((a-b)**2 for a,b in zip(c,o))>minsep for o in out):out.append(c)
        if len(out)==n:break
    return out
def one(args):
    key,idx,gid,v=args
    src=f"/home/claude/work/boxart/repos/{v['repo']}/Named_Boxarts/{v['f']}.png"
    if os.path.islink(src):src=os.path.join(os.path.dirname(src),os.readlink(src))
    if not os.path.isfile(src):return key,idx,None
    try:
        im=Image.open(src).convert('RGBA');bg=Image.new('RGBA',im.size,(255,255,255,255));bg.alpha_composite(im);im=bg.convert('RGB')
        W,H=im.size;os.makedirs(f'{OUT}/{key}',exist_ok=True)
        w=im.copy();w.thumbnail((400,560),Image.LANCZOS);w.save(f'{OUT}/{key}/{idx}.webp','WEBP',quality=80,method=4)
        r=int(min(W,H)*.06);o=int(min(W,H)*.025)
        strips=[im.crop((o,o,o+r,H-o)),im.crop((W-o-r,o,W-o,H-o)),im.crop((o,H-o-r,W-o,H-o))]
        st=Image.new('RGB',(r*3,H-2*o));st.paste(strips[0],(0,0));st.paste(strips[1],(r,0));st.paste(strips[2].resize((H-2*o,r)).rotate(90,expand=True),(2*r,0));st.thumbnail((80,80))
        fr=top_cols(st,1)[0]
        art=im.crop((int(W*.15),int(H*.3),int(W*.85),int(H*.88)));art.thumbnail((80,80))
        ac=[c for c in top_cols(art,5,satw=True) if sum((a-b)**2 for a,b in zip(c,fr))>2500][:3]
        while len(ac)<3:ac.append((40,40,48) if len(ac)%2 else (230,225,210))
        return key,idx,[v['m'][0],hx(fr)]+[hx(c) for c in ac]+[v['f']]
    except Exception as e:
        return key,idx,None
jobs=[]
for key,repo,cnt in P:
    G=json.load(open(f'/home/claude/cobrakind/data/p/{key}.json'))['games']
    for idx,g in enumerate(G):
        v=M.get(g['i'])
        if v and v['f']:jobs.append((key,idx,g['i'],v))
res={};bad=0
with cf.ProcessPoolExecutor(8) as ex:
    for key,idx,a in ex.map(one,jobs,chunksize=64):
        if a:res.setdefault(key,{})[str(idx)]=a
        else:bad+=1
json.dump(res,open('/home/claude/cobrakind/data/art/games.json','w'),separators=(',',':'))
print('jobs',len(jobs),'done',sum(len(v) for v in res.values()),'failed',bad)
