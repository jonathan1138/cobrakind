exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
from PIL import Image
P=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG);pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
        H=lambda r:r.abort();ctx.route('**/data/search.json',H);go(pg,'#search',1000);pg.wait_for_selector('#app .ckerr',timeout=15000);pg.wait_for_timeout(400)
        p=f'/tmp/ks/rerr{int(light)}.png';pg.screenshot(path=p);P.append(p);ctx.close()
    b.close()
I=[Image.open(p) for p in P];w,h=I[0].size;S=Image.new('RGB',(w+20+w,h),'white')
for i,im in enumerate(I):S.paste(im,(i*(w+20),0))
S.resize((w,h//2)).save('/tmp/ks/rerr.png')
