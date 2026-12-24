"""60-30-10 check on the crawl's screenshots: share of coloured (accent) pixels per page, old vs new. python3 audit.py DIR MODE"""
import sys,glob,os,colorsys
from PIL import Image
D,mode=sys.argv[1],sys.argv[2]
def share(f):
    im=Image.open(f).convert('RGB');im=im.resize((im.width//4,im.height//4));px=list(im.getdata())
    col=sum(1 for r,g,b in px if (max(r,g,b)-min(r,g,b))>40)
    return col/len(px)*100
rows=[]
for f in sorted(glob.glob(f'{D}/new_{mode}_*.png')):
    n=os.path.basename(f)[len('new_'+mode+'_'):-4];o=f.replace('/new_','/old_')
    rows.append((n,share(o) if os.path.exists(o) else None,share(f)))
for n,o,v in rows:print(f'{n:22s} old {o if o is None else round(o,1)!s:>6}  new {v:5.1f}')
