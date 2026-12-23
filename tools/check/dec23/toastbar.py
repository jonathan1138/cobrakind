exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image
S=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone,light,h in [(True,True,'#games'),(True,False,'#g-nes-46'),(False,True,'#games')]:
        ctx,pg,errs=page(b,phone,light,SEED+';'+IMG+W);pg.goto(BASE+h);pg.wait_for_timeout(2500)
        pg.evaluate("window.scrollTo(0,300)");pg.wait_for_timeout(200)
        pg.evaluate("toast('Added to your watchlist')");pg.wait_for_timeout(120)
        mid=pg.evaluate("()=>{const t=document.getElementById('toast'),r=t.getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom)]}")
        pg.wait_for_timeout(500)
        print(h,phone,light,pg.evaluate("()=>{const t=document.getElementById('toast'),r=t.getBoundingClientRect(),h=document.querySelector('body>header').getBoundingClientRect();return {par:t.parentNode.className,t:[r.top,r.bottom],hd:[h.top,h.bottom],pos:getComputedStyle(t).position}}"),'mid-slide',mid,errs)
        pg.screenshot(path='/tmp/t.png',clip={'x':0,'y':0,'width':420 if phone else 900,'height':140});S.append(Image.open('/tmp/t.png').copy())
        pg.wait_for_timeout(2400);print(' after',pg.evaluate("()=>getComputedStyle(document.getElementById('toast')).opacity"));ctx.close()
H=sum(i.height for i in S)+20;Wd=max(i.width for i in S);im=Image.new('RGB',(Wd,H),'red');y=0
for i in S:im.paste(i,(0,y));y+=i.height+10
im.save('/tmp/toast.png')
