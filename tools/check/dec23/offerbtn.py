exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image
S=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
      for want in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#baskets');pg.wait_for_timeout(3000)
        hs=pg.evaluate("()=>commBaskets().slice(0,40).map(c=>'#coll-'+c.id)")
        ok=False
        for h in hs:
            pg.goto(BASE+h);pg.wait_for_timeout(1200)
            t=pg.evaluate("()=>{const b=document.querySelector('[data-offerbk]');return b?b.textContent:''}")
            if t and (('I have' in t)==want):ok=True;break
        if not ok:print('none',light,want,len(hs));ctx.close();continue
        pg.evaluate("document.querySelector('[data-offerbk]').click()");pg.wait_for_timeout(1200)
        if want:pg.evaluate("()=>document.querySelectorAll('#intm .bohave input[type=checkbox]').forEach(i=>{if(!i.checked)i.click()})");pg.wait_for_timeout(400)
        print(light,want,h,pg.evaluate("()=>{const x=document.querySelector('#intm [data-send]');const s=getComputedStyle(x);return [x.className,x.disabled,s.backgroundColor,s.color,x.textContent]}"))
        r=pg.evaluate("()=>{const r=document.querySelector('#intm .sheetft').getBoundingClientRect();return r.top}")
        pg.screenshot(path='/tmp/o.png',clip={'x':0,'y':r-6,'width':420,'height':80});S.append(Image.open('/tmp/o.png').copy());ctx.close()
H=sum(i.height for i in S)+10*len(S);im=Image.new('RGB',(S[0].width,H),'red');y=0
for i in S:im.paste(i,(0,y));y+=i.height+10
im.save('/tmp/bkoff.png')
