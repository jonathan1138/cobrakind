import sys,os
from PIL import Image,ImageChops
A,B=sys.argv[1],sys.argv[2];bad=[]
for f in sorted(os.listdir(A)):
    if not f.endswith('.png'):continue
    pb=os.path.join(B,f)
    if not os.path.exists(pb):bad.append((f,'missing'));continue
    a=Image.open(os.path.join(A,f)).convert('RGB');b=Image.open(pb).convert('RGB')
    if a.size!=b.size:bad.append((f,f'size {a.size} vs {b.size}'));continue
    if f.startswith(('pd_','pl_')) and a.size[0]==780:
        from PIL import ImageDraw
        for im in (a,b):ImageDraw.Draw(im).rectangle((505,1570,595,1660),fill=(0,0,0))  # the pulsing Messages bell
    d=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>24 else 0)
    n=sum(d.histogram()[255:]);bb=d.getbbox()
    if n>40:bad.append((f,f'{n} px differ in {bb}'))
for f,w in bad:print(f,w)
print('compared',len([f for f in os.listdir(A) if f.endswith('.png')]),'differ',len(bad))
for f in sorted(os.listdir(A)):
    if f.endswith('_errs.json'):
        ea=open(os.path.join(A,f)).read();eb=open(os.path.join(B,f)).read() if os.path.exists(os.path.join(B,f)) else 'missing'
        if ea!=eb or ea!='[]':print('errs',f,ea[:200],'|',eb[:200])
