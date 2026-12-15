import json
exec(open('gen5lib.py').read())
VB='-3.5 -4.6 69 63'
# A: the live basket shrunk as a whole so its head top meets the logo's (-3.1) and its foot the logo's bottom (about 56.4)
top0,bot0=-9.5,58.7;k=(56.4+3.1)/(bot0-top0);ty=-3.1-top0*k
A=icon(left=True,vb=VB,scale=f'translate({32*(1-k):.3f} {ty:.3f}) scale({k:.4f})')
# B: the head as big as the logo's and at its height; the rim drops to meet its mouth; three rows fill down to the logo's bottom
B=icon(left=True,vb=VB,SY=0,rimY=20,rows=3,sp=9.9,taper=3.2)
logo=open('/tmp/ckmark.svg').read().replace(' width="30" height="30"','').replace('viewBox="2 -3.10 60 61.60"','viewBox="%s"'%VB)
json.dump({'A':A,'B':B,'logo':logo},open('h.json','w'))
open('variants/deep-bowl-handle-faces-left-logo-height.svg','w').write(B)
open('variants/deep-bowl-handle-faces-right-logo-height.svg','w').write(icon(vb=VB,SY=0,rimY=20,rows=3,sp=9.9,taper=3.2))
