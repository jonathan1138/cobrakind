exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
import io
from PIL import Image,ImageDraw
D='tools/mock/dec24/colour/'
NOW=BASE;NEW=BASE.replace('index.html','zz_neutral.html')
def dlg(pg,kind):
    if kind=='post':pg.click('.gpost .gpb.a >> visible=true')
    elif kind=='basket':pg.click('button[aria-label="Add to a basket"] >> visible=true',timeout=5000)
    elif kind=='market':pg.click('button.mkp >> visible=true',timeout=5000)
    pg.wait_for_timeout(1000)
SETS=[('phone','dark',[('#welcome',None),('#games',None),('#g-nes-46',None),('#basket-mystuff',None),('#search',None),('#g-nes-46','post'),('#g-nes-46','basket'),('#g-nes-46','market')]),
      ('phone','light',[('#g-nes-46','post'),('#g-nes-46','basket')]),
      ('desk','dark',[('#welcome',None),('#g-nes-46',None),('#basket-mystuff',None),('#search',None),('#g-nes-46','post')])]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for dev,mode,L in SETS:
        pairs=[]
        for h,k in L:
            row=[]
            for base in (NOW,NEW):
                ctx,pg,errs=page(b,dev=='phone',mode=='light',SEED+';'+IMG+W)
                if dev=='desk':pg.set_viewport_size({'width':1300,'height':860})
                pg.goto(base+h);pg.wait_for_timeout(3000)
                try:
                    if k:dlg(pg,k)
                except Exception as e:print('dlg fail',h,k,str(e)[:80])
                im=Image.open(io.BytesIO(pg.screenshot()));row.append(im);ctx.close()
            pairs.append((h+(' '+k if k else ''),row))
        w,hh=pairs[0][1][0].size;sc=0.5 if dev=='phone' else 0.42
        PW,PH=int(w*sc),int(hh*sc)
        per=4 if dev=='phone' else 2
        for part in range(0,len(pairs),per):
            sub=pairs[part:part+per];o=Image.new('RGB',((PW*2+16)*len(sub)+20 if dev=='phone' else PW*2+30,(PH+30)*(1 if dev=='phone' else len(sub))+10),'#777');d=ImageDraw.Draw(o)
            for j,(nm,(a,bb)) in enumerate(sub):
                if dev=='phone':x=10+j*(PW*2+16);y=24
                else:x=10;y=24+j*(PH+30)
                d.text((x,y-16),nm+'   now | neutral',fill='white')
                o.paste(a.resize((PW,PH)),(x,y));o.paste(bb.resize((PW,PH)),(x+PW+4,y))
            o.save(D+f'{dev}_{mode}_{part//per+1}.png')
