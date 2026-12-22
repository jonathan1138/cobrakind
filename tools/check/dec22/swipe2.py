# (JD, Dec 22 "swipe to go back, then swipe is all messed up") two swipes back in a row: Markets -> market -> item, back, back.
# Screenshots mid-swipe and after each landing; reports hash and scroll after each
exec(open('/tmp/bk/bx.py').read().split('\nwith sync_playwright()')[0])
import sys
from PIL import Image
LIGHT=len(sys.argv)>1 and sys.argv[1]=='light'
def swipe(pg,cdp,tag,mid=True):
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    T('touchStart',[{'x':8,'y':500}])
    for k in range(1,16):
        T('touchMove',[{'x':8+k*18,'y':500}]);pg.wait_for_timeout(16)
        if mid and k==8:pg.screenshot(path=f'/tmp/ks/sw_{tag}_mid.png')
    T('touchEnd',[]);pg.wait_for_timeout(1400);pg.screenshot(path=f'/tmp/ks/sw_{tag}_land.png')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,LIGHT,SEED+';'+IMG+W);cdp=ctx.new_cdp_session(pg)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    pg.evaluate("()=>{const a=[...document.querySelectorAll('#app a[href=\"#games\"]')][0];a.click()}");pg.wait_for_timeout(2500)
    pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(900)
    pg.evaluate("()=>{const a=[...document.querySelectorAll('body>#app .mppanel a[href^=\"#g-\"]')][2];a.click()}");pg.wait_for_timeout(2500)
    st=lambda:pg.evaluate("[location.hash,Math.round(scrollY),document.querySelectorAll('.ulapp').length,document.body.className]")
    print('on item',st())
    swipe(pg,cdp,'1');print('after 1',st())
    swipe(pg,cdp,'2');print('after 2',st())
    print([e for e in errs if 'ERR_FAILED' not in e][:3]);ctx.close();b.close()
I=[Image.open(f'/tmp/ks/sw_{t}.png').resize((390,844)) for t in ['1_mid','1_land','2_mid','2_land']]
S=Image.new('RGB',(4*400,844),'white')
for i,im in enumerate(I):S.paste(im,(i*400,0))
S.save('/tmp/ks/sw_all.png')
