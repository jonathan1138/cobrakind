# Dec 16 (JD): holding a finger at the left edge of an item page reached from a market whose panel was pinned blanked the item's
# top (the hidden copy of the market page made a page-wide rule hide it). Also: a swipe with no picture of the page before falls back
# to a finger-following slide over the real page (Dec 16 evening); the join bar lands on the tab bar's top edge after a swipe back; a sliding picture never covers the tab bar
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
TOP="(()=>{const q=s=>document.querySelector('body>#app '+s);const g=q('.ghead'),c=q('.crumb');return [g?getComputedStyle(g).opacity:'-',c?getComputedStyle(c).opacity:'-',document.querySelectorAll('.ckunder').length]})()"
GAP="(()=>{const j=document.querySelector('body>#app .joinrow[data-join=item]'),t=document.getElementById('tabbar');return j&&t?Math.round(t.getBoundingClientRect().top-j.getBoundingClientRect().bottom):null})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [True,False]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1200);go(pg,'#games',2500)
        pg.evaluate("document.querySelector('body>#app #band .hotb.mpb').scrollIntoView({block:'start'})");pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('body>#app #band .mppanel').scrollTop=700");pg.wait_for_timeout(500)
        pinned=pg.evaluate("!!document.querySelector('body>#app #band .hotb.mpb.attop,body>#app #band .hotb.mpb.mppin')")
        pg.evaluate("(()=>{const sp=document.querySelector('body>#app #band .mppanel');const r=sp.getBoundingClientRect();const a=[...sp.querySelectorAll('a[href^=\"#g-\"]')].find(a=>{const q=a.getBoundingClientRect();return q.top>r.top+40&&q.bottom<r.bottom-40});a.click()})()")
        pg.wait_for_timeout(2500);h=pg.evaluate("location.hash")
        T('touchStart',[{'x':8,'y':420}]);pg.wait_for_timeout(700);held=pg.evaluate(TOP)
        T('touchCancel',[]);pg.wait_for_timeout(300);after=pg.evaluate(TOP)
        print('light' if light else 'dark','pinned',pinned,h,'held',held,'after cancel',after)
        if held[0]!='1' or held[1]!='1':F+=1
        if after[2]!=0:F+=1
        # swipe back all the way: join bar on the tab bar edge as it lands, and the market comes back
        g0=pg.evaluate(GAP)
        T('touchStart',[{'x':8,'y':420}])
        for i in range(1,14):T('touchMove',[{'x':8+i*24,'y':420}]);pg.wait_for_timeout(16)
        T('touchEnd',[]);pg.wait_for_timeout(1600);print(' back to',pg.evaluate("location.hash"),'gap before',g0)
        if pg.evaluate("location.hash")!='#games' or g0 not in (0,None):F+=1  # (Dec 19) items have no Join bar now: None is right
        # forward again, swipe back: sample the join bar gap on the item page right after landing back on it is covered by pinAt
        F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    # opened straight on an item page: no picture of the page before; a swipe still goes back, with the standard slide
    ctx,pg,errs=page(b,True,True,'');gfonts.use(pg);cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000)
    pg.evaluate("window.__P=0;new MutationObserver(()=>{if(document.getElementById('cklive'))__P=1}).observe(document.body,{childList:true})")
    T('touchStart',[{'x':8,'y':420}])
    for i in range(1,8):T('touchMove',[{'x':8+i*24,'y':420}]);pg.wait_for_timeout(16)
    T('touchEnd',[]);pg.wait_for_timeout(1600)
    r=pg.evaluate("[location.hash,__P,document.querySelectorAll('.ckunder').length,document.body.className]");print('no picture',r)
    if r[0]=='#g-snes-1887' or not r[1] or r[2]:F+=1
    # the sliding picture stops at the tab bar's top edge
    pg.evaluate("window.__C=[];new MutationObserver(()=>{const n=document.getElementById('ckpushn');if(n)__C.push([n.style.clipPath,Math.round(innerHeight-document.getElementById('tabbar').getBoundingClientRect().top)])}).observe(document.body,{childList:true})")
    pg.evaluate("(()=>{const a=[...document.querySelectorAll('body>#app a[href^=\"#g-\"],body>#app a[href^=\"#p-\"]')].find(a=>a.offsetParent);a&&a.click()})()");pg.wait_for_timeout(3500)
    C=pg.evaluate("__C");print('clip',C[:6],pg.evaluate("[location.hash,document.body.className,!!document.getElementById('ckpushu'),!!document.getElementById('ckpushn'),document.querySelectorAll('.ckpushl').length]"))
    def bot(c):
        v=[float(x) for x in c[c.index('(')+1:-1].replace('px','').split()];return v[0] if len(v)<3 else v[2]
    if not C or abs(bot(C[0][0])-C[0][1])>1:F+=1
    F+=len([x for x in errs if 'ERR_FAILED' not in x]);ctx.close()
    b.close()
print('FAILS',F)
