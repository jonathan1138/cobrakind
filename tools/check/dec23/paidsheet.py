# (JD, Dec 23 16:22) What did you pay? built as option B: lifted sheet and boxed price, dark and light. Shoots both.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image
F=[];S=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(3000)
        pg.evaluate("[...document.querySelectorAll('.pfr [data-pfpaid]')][1].click()");pg.wait_for_timeout(900)
        pg.evaluate("document.activeElement&&document.activeElement.blur()");pg.wait_for_timeout(300)
        i=pg.evaluate("()=>{const s=document.querySelector('#intm .sheet.pdsheet'),r=s.querySelector('.pdrow');const c=e=>getComputedStyle(e);return [c(s).backgroundColor,c(r).backgroundColor,c(r).borderRadius,c(document.getElementById('intm')).backgroundColor]}")
        print('light' if light else 'dark',i,errs[:1])
        want=('rgb(255, 255, 255)' if light else 'rgb(28, 37, 56)')   # Dec 24: dialog sheets are --n-dlg
        if i[0]!=want or i[2]!='18px':F.append((light,i))
        pg.screenshot(path='/tmp/p.png',clip={'x':0,'y':300,'width':390,'height':544});S.append(Image.open('/tmp/p.png').copy());ctx.close()
im=Image.new('RGB',(S[0].width*2+10,S[0].height),'red');im.paste(S[0],(0,0));im.paste(S[1],(S[0].width+10,0));im.save('/tmp/paidB.png')
print('FAILS',len(F),F)
