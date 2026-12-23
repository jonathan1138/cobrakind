# (JD, Dec 23) the shared market picker: Add to All my stuff narrows its items by market (and comes back to the sheet as it was);
# Search's market button still works through the same picker. Shoots both.
exec(open('/tmp/bk/bx.py').read().split('\ntag=')[0])
from PIL import Image
F=[];S=[]
def shot(pg):pg.screenshot(path='/tmp/m.png');S.append(Image.open('/tmp/m.png').copy())
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in (False,True):
        ctx,pg,errs=page(b,True,light,SEED+';'+IMG+W);pg.goto(BASE+'#coll-mystuff');pg.wait_for_timeout(3000)
        pg.evaluate("document.querySelector('[data-additem]').click()");pg.wait_for_timeout(1500)
        pg.fill('#mkq','Pik');pg.wait_for_timeout(1500)
        n0=pg.evaluate("(document.querySelector('#mkright .mkph span')||{}).textContent")
        if not light:shot(pg)
        pg.evaluate("document.querySelector('.admkrow [data-mkadd]').click()");pg.wait_for_timeout(700)
        pg.fill('#srmq','poke');pg.wait_for_timeout(400)
        if not light:shot(pg)
        ok=pg.evaluate("()=>{const b=[...document.querySelectorAll('#intm [data-c]')].find(x=>/Pok/.test(x.textContent));if(!b)return false;b.click();return true}");pg.wait_for_timeout(300)
        pg.evaluate("document.querySelector('#intm [data-go]').click()");pg.wait_for_timeout(900)
        n1=pg.evaluate("(document.querySelector('#mkright .mkph span')||{}).textContent");lab=pg.evaluate("((document.querySelector('.admkbar')||{}).textContent||'')+(document.querySelector('.admkrow [data-mkadd]')||{}).textContent")
        q=pg.evaluate("(document.querySelector('#mkq')||{}).value");kinds=pg.evaluate("[...new Set([...document.querySelectorAll('#mkright .mklist [data-fi] .mkk')].map(e=>e.textContent))]")
        print('light' if light else 'dark',n0,'->',n1,'|',lab,'| q',q,kinds,errs[:1])
        if not ok or n0==n1 or q!='Pik' or kinds!=['Pokémon']:F.append(('add',n0,n1,q,kinds))
        shot(pg)
        # close the picker without Done keeps the old choice and the sheet
        pg.evaluate("document.querySelector('.admkrow [data-mkadd]').click()");pg.wait_for_timeout(600);pg.evaluate("document.querySelector('#intm [data-close]').click()");pg.wait_for_timeout(500)
        if pg.evaluate("!document.querySelector('#mkq')||document.querySelector('#mkq').value!=='Pik'"):F.append('sheet not back')
        pg.goto(BASE+'#search');pg.wait_for_timeout(2500)
        pg.evaluate("document.querySelector('#srf [data-mkadd]').click()");pg.wait_for_timeout(700)
        pg.evaluate("()=>{const b=[...document.querySelectorAll('#intm [data-c]')].find(x=>/Pinball/.test(x.textContent));b&&b.click()}");pg.wait_for_timeout(200)
        pg.evaluate("document.querySelector('#intm [data-go]').click()");pg.wait_for_timeout(1200)
        sl=pg.evaluate("[(document.querySelector('.srbar .mkchips')||{}).textContent+(document.querySelector('#srf [data-mkadd]')||{}).textContent,document.getElementById('intm').hidden,(document.getElementById('srsum')||{}).textContent]");print(' search',sl)
        if 'Pinball' not in sl[0] or not sl[1]:F.append(('search',sl))
        ctx.close()
W0=sum(i.width*900//i.height for i in S);im=Image.new('RGB',(W0+10*len(S),900),'red');x=0
for i in S:j=i.resize((i.width*900//i.height,900));im.paste(j,(x,0));x+=j.width+10
im.save('/tmp/mkpick.png')
print('FAILS',len(F),F)
