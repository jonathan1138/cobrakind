# (Dec 24 colour list: the keyboard Done button is the inverse fill, t1 with --n-on text) (JD, Dec 23 15:46) market chips: Add sheet with none / two markets ticked (kinds list follows them), ✕ takes one off; Search page chips.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image
F=[];S=[]
def shot(pg,y=0,h=520):
    pg.screenshot(path='/tmp/c.png',clip={'x':0,'y':y,'width':390,'height':h});S.append(Image.open('/tmp/c.png').copy())
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(3000)
        pg.evaluate("document.querySelector('[data-additem]').click()");pg.wait_for_timeout(1500)
        top=pg.evaluate("document.querySelector('#intm .sheet').getBoundingClientRect().top")
        pg.focus('#mkq');pg.wait_for_timeout(900)
        kd=pg.evaluate("()=>{const b=document.getElementById('kbdone');if(!b||b.hidden)return null;const r=b.getBoundingClientRect(),c=getComputedStyle(b);return [Math.round(r.top),Math.round(r.right),innerHeight,innerWidth,c.backgroundColor,c.color,c.fontWeight]}")
        print(' done btn',kd)
        if not kd or kd[0]<innerH*0.4 if False else (not kd or kd[0]<300 or kd[4]!=('rgb(14, 21, 36)' if light else 'rgb(231, 233, 238)') or kd[5]!=('rgb(255, 255, 255)' if light else 'rgb(14, 21, 36)')):F.append(('kbdone',kd))
        shot(pg,0,844)
        pg.evaluate("document.activeElement.blur()");pg.wait_for_timeout(300)
        g=pg.evaluate("()=>{const l=document.querySelector('.admkrow>label').getBoundingClientRect(),c=document.querySelector('.admkrow>[data-mkadd]').getBoundingClientRect();return [Math.round(c.left-l.right),Math.round(l.height),Math.round(c.height)]}")
        print(' row gap/heights',g)
        if g[0]<8 or abs(g[1]-g[2])>1:F.append(('row',g))
        pg.evaluate("document.querySelector('.admkrow [data-mkadd]').click()");pg.wait_for_timeout(600)
        pg.evaluate("()=>{[...document.querySelectorAll('#intm [data-c]')].filter(x=>/Arcade machines|Pinball machines/.test(x.textContent)).forEach(b=>b.click())}");pg.wait_for_timeout(200)
        pg.evaluate("document.querySelector('#intm [data-go]').click()");pg.wait_for_timeout(900)
        k=pg.evaluate("[...document.querySelectorAll('#mkright .mklist>.mkrow b')].map(e=>e.textContent)");h=pg.evaluate("document.querySelector('#mkright .mkph').textContent")
        print('light' if light else 'dark','kinds',k,h)
        if k!=['Arcade machines','Pinball machines'] or 'In 2' not in h:F.append(('kinds',k,h))
        shot(pg,top)
        pg.evaluate("document.querySelector('.admkbar [data-mkx]').click()");pg.wait_for_timeout(500)
        n=pg.evaluate("document.querySelectorAll('.admkbar [data-mkx]').length");print(' after x',n)
        if n!=1:F.append('x')
        pg.goto(BASE+'#search');pg.wait_for_timeout(2500)
        pg.evaluate("document.querySelector('#srf [data-mkadd]').click()");pg.wait_for_timeout(600)
        pg.evaluate("()=>{[...document.querySelectorAll('#intm [data-c]')].filter(x=>/Pinball machines|Arcade machines/.test(x.textContent)).forEach(b=>b.click())}");pg.wait_for_timeout(200)
        pg.evaluate("document.querySelector('#intm [data-go]').click()");pg.wait_for_timeout(1200)
        shot(pg,0,420)
        pg.evaluate("document.querySelector('.srbar [data-mkx]').click()");pg.wait_for_timeout(900)
        sm=pg.evaluate("document.getElementById('srsum').textContent");print(' search after x',sm,errs[:1])
        if 'in ' not in sm:F.append(('search',sm))
        ctx.close()
W0=sum(i.width for i in S)+10*len(S);H=max(i.height for i in S);im=Image.new('RGB',(W0,H),'red');x=0
for i in S:im.paste(i,(x,0));x+=i.width+10
im.save('/tmp/mkchips.png')
print('FAILS',len(F),F)
