# Dec 26 11:16: what is waiting in a basket, and the price check, show the item's own picture; the full-screen viewer shows the photo, not a blank page
exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
import io,re
from PIL import Image
o=io.BytesIO();Image.new('RGB',(300,420),(200,60,40)).save(o,'JPEG');J=o.getvalue();F=0
def ok(n,v,x=''):
    global F
    print(n,bool(v),x)
    if not v:F+=1
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in(True,False):
        ctx,pg,errs=page(br,ph,ph,INIT);ctx.route(re.compile('https://(img.cobra|cobraki)'),lambda r:r.fulfill(status=200,content_type='image/jpeg',body=J))
        pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3500)
        # tap an item in All my stuff, then its picture
        for t in('Gorgar','F-Zero'):
            pg.evaluate("t=>[...document.querySelectorAll('[data-itd]')].find(e=>e.offsetWidth&&(e.closest('.pfr,.clit,.bxr,.bxtile')||e).textContent.includes(t)).click()",t);pg.wait_for_timeout(1500)
            if not pg.evaluate("!!document.querySelector('.dtgs')"):ok('details '+t,0);pg.screenshot(path='/tmp/th_dt.png');continue
            pg.evaluate("document.querySelector('.dtgs').click()");pg.wait_for_timeout(1000)
            r=pg.evaluate("()=>{const i=document.querySelector('#ckzoom .zart img'),b=i&&i.getBoundingClientRect();return b&&[b.x,b.width,b.height,i.naturalWidth].map(Math.round)}")
            ok('zoom '+t,r and r[1]>200 and r[2]>300 and r[3]>0,r);pg.screenshot(path=f"/tmp/th_{int(ph)}_z.png")
            pg.evaluate("()=>{const z=document.getElementById('ckzoom');if(z)z.querySelector('.zx').click();document.getElementById('intm').hidden=true;const d=document.querySelector('.dsbg');if(d)d.remove()}");pg.wait_for_timeout(500)
        # a Magic name with several printings asks which one
        pg.evaluate("[...document.querySelectorAll('#app button')].find(b=>b.offsetWidth&&/^.?\\s*Add$/.test(b.textContent.trim())).click()");pg.wait_for_timeout(1500);pg.fill('#mkq','Contract from Below');pg.wait_for_timeout(2500);pg.click('#mkright [data-fi]');pg.wait_for_timeout(3000)
        r=pg.evaluate("[(document.querySelector('#fdq')||{}).value,document.querySelectorAll('#fdres button').length]");ok('printings',r[0]=='Contract from Below' and r[1]>1,r);pg.screenshot(path='/tmp/th_pr.png')
        pg.evaluate("document.getElementById('intm').hidden=true");pg.wait_for_timeout(400)
        # two things waiting in the basket
        for n,q in enumerate(('Mario Kart 64','Jubilee 8-Bit')):
            pg.evaluate("[...document.querySelectorAll('#app button')].find(b=>b.offsetWidth&&/^.?\\s*Add$/.test(b.textContent.trim())).click()") if not n else None
            pg.wait_for_timeout(1500);pg.fill('#mkq',q);pg.wait_for_timeout(2500);pg.click('#mkright [data-fi]');pg.wait_for_timeout(2000)
            pg.screenshot(path='/tmp/th_st.png');pg.evaluate("[...document.querySelectorAll('#intm .sheetft button')].pop().click()");pg.wait_for_timeout(2000)
        r=pg.evaluate("[...document.querySelectorAll('.adbr .bksth')].map(e=>{const i=e.querySelector('img');return [!!i&&i.naturalWidth>0,i&&Math.round(i.getBoundingClientRect().width),i&&Math.round(i.getBoundingClientRect().height),e.offsetWidth]})")
        ok('tray',len(r)==2 and all(x[0] and x[1]>20 and x[2]>20 for x in r),r);pg.screenshot(path=f'/tmp/th_{int(ph)}_tray.png')
        pg.evaluate("[...document.querySelectorAll('#intm .sheetft button')].pop().click()");pg.wait_for_timeout(2500)
        pg.evaluate("[...document.querySelectorAll('[data-itd]')].find(e=>e.offsetWidth&&(e.closest('.pfr,.clit,.bxr,.bxtile')||e).textContent.includes('Jubilee')).click()");pg.wait_for_timeout(1500)
        pg.evaluate("document.querySelector('.dtgs').click()");pg.wait_for_timeout(1000)
        r=pg.evaluate("()=>{const i=document.querySelector('#ckzoom .zart img'),b=i&&i.getBoundingClientRect();return b&&[b.x,b.width,b.height,i.naturalWidth].map(Math.round)}")
        ok('zoom Funko',r and r[1]>200 and r[2]>300 and r[3]>0,r);pg.screenshot(path=f"/tmp/th_{int(ph)}_z.png");pg.evaluate("document.querySelector('#ckzoom .zx').click()")
        pg.evaluate("""()=>{openCross({np:{side:'bid',price:300,cond:1,condName:'Good',deliver:'Any'},rows:[{p:280,n:'Dana K.',d:4,st:4}],art:itTh('#g-snes-431','<span class="thumb"><i></i></span>'),post(){}})}""")
        pg.evaluate("document.getElementById('intm').hidden=false");pg.wait_for_timeout(1200)
        r=pg.evaluate("[...document.querySelectorAll('.xspic')].map(e=>{const i=e.querySelector('img'),b=i&&i.getBoundingClientRect(),c=e.getBoundingClientRect();return b&&[b.width,b.height,c.width,c.height].map(Math.round)})")
        ok('cross',len(r)==2 and all(x and x[0]>30 for x in r),r);pg.screenshot(path=f'/tmp/th_{int(ph)}_x.png')
        ok('errors',not [e for e in errs if 'ERR_' not in e],errs[:2]);ctx.close()
print('FAILS',F)
