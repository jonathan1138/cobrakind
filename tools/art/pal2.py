import json,os,sys,colorsys
from PIL import Image
key=sys.argv[1]
d=json.load(open(f'/home/claude/cobrakind/data/p/{key}.json'))
def hx(c):return '#%02X%02X%02X'%tuple(c)
def top_cols(im,n,minsep=2500,satw=False):
    q=im.quantize(colors=12,method=Image.Quantize.MEDIANCUT);P=q.getpalette();cnt=q.getcolors()
    def score(t):
        k,ix=t;c=P[ix*3:ix*3+3];h,l,s=colorsys.rgb_to_hls(*[x/255 for x in c])
        return k*(0.35+s*(1-abs(l-.5)*1.2)) if satw else k
    out=[]
    for k,ix in sorted(cnt,key=score,reverse=True):
        c=tuple(P[ix*3:ix*3+3])
        if all(sum((a-b)**2 for a,b in zip(c,o))>minsep for o in out):out.append(c)
        if len(out)==n:break
    return out
res={}
for g in d['games']:
    p=f"box_{key}/{g['i']}.png"
    if not os.path.exists(p):continue
    im=Image.open(p).convert('RGBA');bgc=Image.new('RGBA',im.size,(255,255,255,255));bgc.alpha_composite(im);im=bgc.convert('RGB')
    W,H=im.size;r=int(min(W,H)*.06)
    ring=Image.new('RGB',(W,H));ring.paste(im)
    # frame colour: the outer band of the box (left, right and bottom edges)
    o=int(min(W,H)*.025);strips=[im.crop((o,o,o+r,H-o)),im.crop((W-o-r,o,W-o,H-o)),im.crop((o,H-o-r,W-o,H-o))]
    st=Image.new('RGB',(r*3,H-2*o));st.paste(strips[0],(0,0));st.paste(strips[1],(r,0));st.paste(strips[2].resize((H-2*o,r)).rotate(90,expand=True),(2*r,0))
    st.thumbnail((80,80))
    frame=top_cols(st,1)[0]
    art=im.crop((int(W*.15),int(H*.3),int(W*.85),int(H*.88)));art.thumbnail((80,80))
    ac=[c for c in top_cols(art,5,satw=True) if sum((a-b)**2 for a,b in zip(c,frame))>2500][:3]
    while len(ac)<3:ac.append((40,40,48) if len(ac)%2 else (230,225,210))
    res[g['i']]={'f':hx(frame),'a':[hx(c) for c in ac]}
json.dump(res,open(f'pal2_{key}.json','w'));print(len(res),list(res.items())[:2])
