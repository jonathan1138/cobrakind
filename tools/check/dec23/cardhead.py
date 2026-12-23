exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image
import sys,json
S=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in ([True] if len(sys.argv)<2 else [True,False]):
     for light in (True,False):
        ctx,pg,errs=page(b,phone,light,SEED+';'+IMG+W);pg.goto(BASE+'#games');pg.wait_for_timeout(3000)
        pg.evaluate("document.querySelector('.mptabs [data-mpt=\"act\"]').click()");pg.wait_for_timeout(1400)
        r=pg.evaluate("""()=>{const c=[...document.querySelectorAll('#band .mpcard.mplist')].find(x=>/Top fallers/.test(x.textContent));c.scrollIntoView({block:'center'});return 1}""");pg.wait_for_timeout(500)
        info=pg.evaluate("""()=>{const c=[...document.querySelectorAll('#band .mpcard.mplist')].find(x=>/Top fallers/.test(x.textContent)),h=c.querySelector('.mph2'),l=c.querySelector('.mpli');const f=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return [e.className,s.backgroundColor,s.backgroundImage.slice(0,60),s.border,s.borderRadius,s.boxShadow.slice(0,60),Math.round(r.top),Math.round(r.height)]};return {card:f(c),h:f(h),li:f(l),lp:f(l.parentNode)}}""")
        print('phone' if phone else 'desk','light' if light else 'dark',json.dumps(info))
        r=pg.evaluate("()=>{const c=[...document.querySelectorAll('#band .mpcard.mplist')].find(x=>/Top fallers/.test(x.textContent)).getBoundingClientRect();return [c.left,c.top]}")
        pg.screenshot(path='/tmp/mc.png',clip={'x':0,'y':max(0,r[1]-60),'width':420 if phone else 1100,'height':330});S.append(Image.open('/tmp/mc.png').copy());ctx.close()
H=sum(i.height for i in S)+10*len(S);Wd=max(i.width for i in S);im=Image.new('RGB',(Wd,H),'red');y=0
for i in S:im.paste(i,(0,y));y+=i.height+10
im.save('/tmp/mpcard.png')
