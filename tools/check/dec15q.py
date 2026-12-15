# JD Dec 15: the Holdings preview card fits its pane whole, clear of the arrows, at every phone size, docked or not;
# the message board is one slim row and the footnote is gone on phones.
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','g:snes:1674','g:nes:334','pm:829']]}]
INIT="try{localStorage.setItem('ck-colls',%s);localStorage.removeItem('ck-pfview')}catch(e){}"%json.dumps(json.dumps(colls))
SH='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
M="""(()=>{const V=document.querySelector('.pfsplit .bxsv').getBoundingClientRect(),p=document.querySelector('.pfsplit .bxpv.cur'),r=p.getBoundingClientRect(),u=document.querySelector('.pfsplit .bxnav.up'),d=document.querySelector('.pfsplit .bxnav.dn'),a=p.querySelector('.bxpva').getBoundingClientRect(),m=p.querySelector('.pfpvact').getBoundingClientRect();
 const ub=u&&!u.hidden?u.getBoundingClientRect().bottom:V.top,dt=d&&!d.hidden?d.getBoundingClientRect().top:V.bottom;
 return {top:Math.round(r.top),bot:Math.round(r.bottom),vt:Math.round(V.top),vb:Math.round(V.bottom),ub:Math.round(ub),dt:Math.round(dt),art:Math.round(a.height),act:Math.round(m.bottom),
  board:Math.round(document.querySelector('.pfh .cboard').getBoundingClientRect().height),note:getComputedStyle(document.querySelector('.pfh .pfscroll>p.note')||document.body).display}})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        for (w,h) in [(393,740),(390,844),(375,667),(430,932)]:
            ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg);pg.set_viewport_size({'width':w,'height':h});tag=('l' if light else 'd')+f' {w}x{h}'
            pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
            for st in ['undocked','docked']:
                if st=='docked':pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)");pg.wait_for_timeout(1400)
                for i in range(2):
                    if i:pg.evaluate("document.querySelector('.pfsplit .bxnav.dn').click()");pg.wait_for_timeout(1100)
                    R=pg.evaluate(M)
                    fits=R['top']>=R['ub']-1 and R['bot']<=R['dt']+1 and R['act']<=R['dt']+1
                    if st=='docked' or R['vb']<=h-80:
                        chk(fits and R['art']>=(90 if h>700 else 70),f"{tag} {st} card {i+1}: whole card clear of the arrows, picture {R['art']}px {R}")
                if SH and st=='docked':pg.screenshot(path=f"/tmp/ks/d15q_{('l' if light else 'd')}_{w}x{h}.png")
            chk(R['board']<=48 and R['note']=='none',f"{tag}: message board one slim row ({R['board']}px), no footnote")
            print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    # desktop unchanged: square picture, footnote shown
    ctx,pg,errs=page(b,False,False,INIT);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
    D=pg.evaluate("(()=>{const a=document.querySelector('.pfsplit .bxpv.cur .bxpva').getBoundingClientRect();return [Math.round(a.width),Math.round(a.height),getComputedStyle(document.querySelector('.pfh .pfscroll>p.note')).display]})()")
    chk(D[2]!='none',f'desktop: footnote kept {D}')
    b.close()
print('ALL PASS' if ok else 'SOME FAIL')
