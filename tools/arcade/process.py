# Arcade pictures -> web copies (arcade/<set>.webp), colours (data/art/arcade.json) and drawn layouts (data/art/v2/arcade.json).
# Only colours are taken from the pictures for the drawn version; no shapes, logos or text.
import json,os,colorsys,sys
from PIL import Image
LT='/home/claude/work/src/lt/';W='/home/claude/work/arcade/web/arcade/'
M=json.load(open('/home/claude/work/arcade/match.json'))
def novi(c):
    r,g,b=[v/255 for v in c];h,l,s=colorsys.rgb_to_hls(r,g,b);H=h*360
    mx,mn=max(r,g,b),min(r,g,b)
    if 250<=H<=330:
        if mx-mn>=.12: t=.7
        else: t=.6  # muted violet greys go to slate
        tgt=(0x3F,0x6F,0xB8) if mx-mn>=.12 else (0x5A,0x6B,0x7A)
        return tuple(round(c[i]+(tgt[i]-c[i])*t) for i in range(3))
    return c
h2=lambda c:'#%02x%02x%02x'%c
h3=lambda c:''.join('%x'%min(15,round(v/17)) for v in c)
def avg(im):
    a=im.resize((1,1),Image.BOX).getpixel((0,0));return tuple(a[:3])
def sat(c):
    r,g,b=[v/255 for v in c];return colorsys.rgb_to_hls(r,g,b)[2]*(1-abs(colorsys.rgb_to_hls(r,g,b)[1]-.5)*1.6)
ART={};V2={};n=0
for k,(kind,path,_) in sorted(M.items()):
    p=LT+path
    if not os.path.exists(p):continue
    try:im=Image.open(p).convert('RGB')
    except Exception as e:print('bad',k,e);continue
    w,h=im.size
    # web copy
    out=W+k+'.webp'
    if not os.path.exists(out):
        if kind=='f':
            c=im.copy();c.thumbnail((400,560),Image.LANCZOS);c.save(out,'WEBP',quality=80,method=5)
        else:
            sc=max(1,round(400/max(w,h)));c=im.resize((w*sc,h*sc),Image.NEAREST) if sc>1 else im;c.save(out,'WEBP',quality=85,method=5)
    # colours
    b=max(2,int(min(w,h)*.06))
    edge=Image.new('RGB',(w,b*2));edge.paste(im.crop((0,0,w,b)),(0,0));edge.paste(im.crop((0,h-b,w,h)),(0,b))
    frame=novi(avg(edge))
    q=im.resize((60,80),Image.BOX).quantize(5,method=Image.Quantize.MEDIANCUT)
    pal=q.getpalette()[:15];cnt=sorted(q.getcolors(),reverse=True)
    dom=[novi(tuple(pal[i*3:i*3+3])) for _,i in cnt][:3]
    while len(dom)<3:dom.append(dom[-1])
    ART[k]=[kind,h2(frame)]+[h2(c) for c in dom]+[os.path.basename(path)]
    # drawn layout: 5x7 grid (centre crop to portrait), up to 8 colours, then title / left / frame colours
    tw=min(w,int(h*5/7));th=min(h,int(w*7/5));x0=(w-tw)//2;y0=(h-th)//2
    pc=im.crop((x0,y0,x0+tw,y0+th))
    sm=pc.resize((5,7),Image.BOX).quantize(8,method=Image.Quantize.MEDIANCUT)
    sp=sm.getpalette();used=sorted(set(sm.getdata()))
    remap={u:j for j,u in enumerate(used)}
    PAL=[novi(tuple(sp[u*3:u*3+3])) for u in used]
    grid=''.join('%x'%remap[v] for v in sm.getdata())
    top=im.crop((0,0,w,max(4,int(h*.3)))).resize((24,8),Image.BOX)
    tc=max((top.getpixel((i,j)) for i in range(24) for j in range(8)),key=sat)
    left=novi(avg(im.crop((0,0,max(2,int(w*.15)),h))))
    V2[k]='57'+'%x'%len(PAL)+''.join(h3(c) for c in PAL)+grid+h3(novi(tc))+h3(left)+h3(frame)
    n+=1
os.makedirs('/home/claude/site/data/art/v2',exist_ok=True)
json.dump(ART,open('/home/claude/site/data/art/arcade.json','w'),separators=(',',':'))
json.dump(V2,open('/home/claude/site/data/art/v2/arcade.json','w'),separators=(',',':'))
print(n,'processed')
