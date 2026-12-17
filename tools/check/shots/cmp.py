import sys,os
from PIL import Image,ImageChops
A,B=sys.argv[1],sys.argv[2];bad=0
for f in sorted(os.listdir(A)):
    if not os.path.exists(f'{B}/{f}'):print('missing',f);bad+=1;continue
    a=Image.open(f'{A}/{f}').convert('RGB');b=Image.open(f'{B}/{f}').convert('RGB')
    if a.size!=b.size:print('size',f,a.size,b.size);bad+=1;continue
    d=ImageChops.difference(a,b).point(lambda v:255 if v>24 else 0).convert('L');n=sum(1 for v in d.getdata() if v)
    if n>40:print('diff',f,n,d.getbbox());bad+=1
print('DIFFS',bad,'of',len(os.listdir(A)))
