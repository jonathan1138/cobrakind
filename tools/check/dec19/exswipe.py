# Dec 19 (JD's recording 4:32, "swipe back to same page markets should never be allowed"): a market and its Explore pages are one
# page. From any of them the edge swipe goes back to the page before the market (here Collectibles), never to the market or an Explore page.
# Phone, light. Prints the page under each swipe and where it lands.
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
F=0
H="(()=>{const h=document.querySelector('#app h1');return location.hash+' | '+(h?h.textContent.trim().slice(0,28):'')})()"
U="(()=>{const u=document.querySelector('.ckunder h1');return u?u.textContent.trim().slice(0,28):null})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    def tap(js):
        el=pg.evaluate_handle(js);el.as_element().tap();pg.wait_for_timeout(2600)
    def swipe():
        T('touchStart',[{'x':6,'y':500}])
        for i in range(1,8):T('touchMove',[{'x':6+i*14,'y':500}]);pg.wait_for_timeout(16)
        pg.wait_for_timeout(250);u=pg.evaluate(U)
        for i in range(8,16):T('touchMove',[{'x':6+i*14,'y':500}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(2600);return u,pg.evaluate(H)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#m-items',2500)
    RETRO="[...document.querySelectorAll('#app a')].find(a=>a.getAttribute('href')==='#games')"
    ALLG="document.querySelector('#app .brquick a[href=\"#all-games\"]')"
    MKT="document.querySelector('#app .brbrowse')"
    steps=[('tap Retro',RETRO,'games'),('tap All games',ALLG,'all-games'),('swipe','','m-items'),
           ('tap Retro',RETRO,'games'),('tap All games',ALLG,'all-games'),('tap Market',MKT,'games'),('swipe','','m-items'),
           ('tap Retro',RETRO,'games'),('tap All games',ALLG,'all-games'),('tap By series','document.querySelector(\'#app .brquick a[href=\"#franchises\"]\')','franchises'),('swipe','','m-items'),
           ('tap Retro',RETRO,'games'),('swipe','','m-items')]
    for name,js,want in steps:
        if name=='swipe':u,h=swipe();print(f'{name:14} under={u!r:32} -> {h}')
        else:tap(js);h=pg.evaluate(H);print(f'{name:14} -> {h}')
        ok=h.split(' | ')[0]=='#'+want;F+=0 if ok else 1
        if not ok:print('   FAIL want #'+want)
    F+=len([e for e in errs if 'ERR_FAILED' not in e]);ctx.close();b.close()
print('FAILS',F)
