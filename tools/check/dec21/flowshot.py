import sys;sys.path.insert(0,'tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('tools/check/chat/flow_shots.py').read();i=src.find('SEED=r"""');j=src.find('"""',i+9);exec(src[i:j+3])
P=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED);pg.goto(BASE+'#messages-102');pg.wait_for_timeout(3000)
        p=f'/tmp/ks/fl3_{int(light)}.png';pg.locator('#app section.flow').screenshot(path=p);P.append(p);print(errs);ctx.close()
    b.close()
I=[Image.open(p) for p in P];w,h=I[0].size;S=Image.new('RGB',(w*2+30,h),'white')
for k,im in enumerate(I):S.paste(im,(k*(w+30),0))
S.resize(((w*2+30)//2,h//2)).save('/tmp/ks/fl3.png')
