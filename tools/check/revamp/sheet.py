"""Contact sheets of old|new pairs: python3 sheet.py DIR MODE [cols] -> DIR/sheet_MODE_N.png"""
import sys,glob,os
from PIL import Image,ImageDraw
D,mode=sys.argv[1],sys.argv[2];cols=int(sys.argv[3]) if len(sys.argv)>3 else 3
names=sorted({os.path.basename(f)[len('new_'+mode+'_'):-4] for f in glob.glob(f'{D}/new_{mode}_*.png')})
ph=mode[0]=='p';W=180 if ph else 300
cells=[]
for n in names:
    ims=[]
    for t in ('old','new'):
        f=f'{D}/{t}_{mode}_{n}.png'
        im=Image.open(f).convert('RGB') if os.path.exists(f) else Image.new('RGB',(10,10),'#555')
        h=int(im.height*W/im.width);ims.append(im.resize((W,h)))
    h=max(i.height for i in ims);c=Image.new('RGB',(W*2+6,h+16),'#666');d=ImageDraw.Draw(c);d.text((3,2),n,fill='white')
    c.paste(ims[0],(0,16));c.paste(ims[1],(W+6,16));cells.append(c)
per=cols*3
for k in range(0,len(cells),per):
    grp=cells[k:k+per];rows=[grp[i:i+cols] for i in range(0,len(grp),cols)]
    H=sum(max(c.height for c in r)+8 for r in rows);S=Image.new('RGB',(cols*(W*2+14),H),'#333');y=0
    for r in rows:
        for j,c in enumerate(r):S.paste(c,(j*(W*2+14),y))
        y+=max(c.height for c in r)+8
    S.save(f'{D}/sheet_{mode}_{k//per}.png');print(f'{D}/sheet_{mode}_{k//per}.png')
