# (JD, Dec 23 15:46) market chips: Add sheet with none / two markets ticked (kinds list follows them), ✕ takes one off; Search page chips.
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
        shot(pg,top)
        pg.evaluate("document.querySelector('.admkbar [data-mkadd]').click()");pg.wait_for_timeout(600)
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
        pg.evaluate("document.querySelector('.srbar [data-mkadd]').click()");pg.wait_for_timeout(600)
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
