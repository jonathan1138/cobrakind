# JD Dec 15: someone else's basket (and want list) on a phone: In this basket is a pull-up sheet like Holdings.
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
SH='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
S="""(()=>{const s=document.querySelector('.pubx>.pfh.pug');if(!s)return null;const r=s.getBoundingClientRect(),h=document.querySelector('body>header').getBoundingClientRect(),d=document.querySelector('.ppdock');
 return {top:+r.top.toFixed(1),hb:+h.bottom.toFixed(1),bot:Math.round(r.bottom),dock:d?Math.round(d.getBoundingClientRect().top):null,attop:s.classList.contains('attop'),y:Math.round(scrollY),max:Math.round(document.documentElement.scrollHeight-innerHeight),title:s.querySelector('.pfgrab').textContent,
  board:!!s.querySelector('.cboard'),who:!!document.querySelector('.bkx>.ppwho'),old:!!document.querySelector('.bxsec.bxsplit')}})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        ctx,pg,errs=page(b,True,light,'');gfonts.use(pg);tag='l' if light else 'd';cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        def drag(y0,y1,steps=16,x=200,wait=1400):
            T('touchStart',[{'x':x,'y':y0}])
            for i in range(1,steps+1):T('touchMove',[{'x':x,'y':y0+(y1-y0)*i/steps}]);pg.wait_for_timeout(16)
            T('touchEnd',[]);pg.wait_for_timeout(wait)
        for h in ['basket-l2','basket-b1']:
            pg.goto(BASE+'#'+h);pg.wait_for_timeout(3500)
            R=pg.evaluate(S)
            chk(R and R['title'].startswith('In this basket') and R['board'] and R['who'] and not R['old'],f'{tag} {h}: In this basket is a sheet, Posted by stays on the page above {R and R["title"]}')
            pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(1500);R=pg.evaluate(S)
            chk(R['attop'] and R['hb']-.5<=R['top']<R['hb']+1.5 and R['y']==R['max'] and (R['dock'] is None or 0<=R['dock']-R['bot']<=40),f"{tag} {h}: docks under the header, clear of the offer bar {R['top']}/{R['hb']} bottom {R['bot']} bar {R['dock']}")
            if SH:pg.screenshot(path=f'/tmp/ks/d15t_{h}_{tag}.png')
            n0=pg.evaluate("document.querySelector('.pubx .bxsl').scrollTop");drag(560,260,x=100);n1=pg.evaluate("document.querySelector('.pubx .bxsl').scrollTop")
            L=pg.evaluate("document.querySelector('.pubx .bxsl').scrollHeight>document.querySelector('.pubx .bxsl').clientHeight+4")
            if L:chk(n1>n0+40,f'{tag} {h}: docked, a swipe on the list scrolls it ({n0}→{n1})')
            pg.evaluate("document.querySelector('.pubx .bxsl').scrollTop=0");pg.wait_for_timeout(300)
            v0=pg.evaluate("document.querySelector('.pubx .bxsv').scrollTop");drag(520,300,x=300);v1=pg.evaluate("document.querySelector('.pubx .bxsv').scrollTop")
            chk(v1>v0+40,f'{tag} {h}: docked, a swipe on the previews turns the wheel ({v0}→{v1})')
            pg.evaluate("document.querySelectorAll('.pubx .bxli')[1].click()");pg.wait_for_timeout(1300)
            chk(pg.evaluate("[...document.querySelectorAll('.pubx .bxpv')].findIndex(p=>p.classList.contains('cur'))")==1,f'{tag} {h}: rows still pick previews in the sheet')
            drag(150,600,wait=1800);R=pg.evaluate(S)
            chk(R['y']<R['max']-100 and not R['attop'],f"{tag} {h}: pulling the sheet down undocks it (y {R['y']}/{R['max']})")
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    ctx,pg,errs=page(b,False,False,'');pg.goto(BASE+'#basket-l2');pg.wait_for_timeout(3500)
    chk(pg.evaluate("!!document.querySelector('.pubx>.pfh.pug .bxsp')&&!document.querySelector('.bxsec.bxsplit')"),'desktop: the same pull-up sheet on desktop (JD, Dec 15)')
    print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);b.close()
print('ALL PASS' if ok else 'SOME FAIL')
