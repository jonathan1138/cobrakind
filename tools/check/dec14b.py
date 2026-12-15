# JD Dec 14 (late): basket page beside performance from 761px, floating ⋯ menu, cobra placeholder, Performance sheet, collapsible builder, Explore shelves
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':'pm:1062','cond':'Excellent','note':'','photos':[],'added':1}]},
 {'id':'pp','name':'Popeye Buys','desc':'','side':'have','vis':'private','created':2,'items':[]}]
INIT="try{localStorage.setItem('ck-colls',%s);localStorage.removeItem('ck-bkwb')}catch(e){}"%json.dumps(json.dumps(colls))
SHOT='--shots' in sys.argv;ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
def rect(pg,s):return pg.evaluate("(s=>{const e=document.querySelector(s);if(!e)return null;const b=e.getBoundingClientRect();return {t:b.top,b:b.bottom,l:b.left,r:b.right,w:b.width,h:b.height}})",s)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [False,True]:
        tag='l' if LT else 'k'
        ctx,pg,errs=page(b,False,LT,INIT)
        for w in [1094,800,1440]:
            pg.set_viewport_size({'width':w,'height':1000});pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3500)
            pb=rect(pg,'.pfw>.pfb');ps=rect(pg,'.pfperf .pfpt')
            chk(ps and ps['l']>pb['r'] and abs(ps['t']-pb['t'])<2,'%d: performance beside, tops meet'%w)
            chk(pg.locator('.pfperf>.pfph').is_hidden(),'%d: no Performance header'%w)
            if SHOT:pg.screenshot(path='/tmp/ks/c_page%d_%s.png'%(w,tag))
        # menu
        pg.evaluate("(document.querySelector('.bxpv.cur .pfm>summary')||document.querySelector('.pfm>summary')).scrollIntoView({block:'center'})");pg.wait_for_timeout(700)
        pg.evaluate("(document.querySelector('.bxpv.cur .pfm>summary')||document.querySelector('.pfm>summary')).click()");pg.wait_for_timeout(400)
        m=rect(pg,'.pfm[open] .bxmenu');top=pg.evaluate("(()=>{const m=document.querySelector('.pfm[open] .bxmenu').getBoundingClientRect();const e=document.elementFromPoint(m.left+m.width/2,m.top+m.height/2);return !!(e&&e.closest('.bxmenu'))})()")
        chk(m and m['h']>40 and top,'menu shows on top, %s'%(m and round(m['h'])))
        if SHOT:pg.screenshot(path='/tmp/ks/c_menu_%s.png'%tag)
        pg.mouse.click(5,500);pg.wait_for_timeout(300);chk(pg.locator('.pfm[open]').count()==0,'menu closes on outside click')
        # baskets tab
        pg.goto(BASE+'#baskets');pg.wait_for_timeout(4500)
        chk(pg.locator('.bkperf').count()==0,'no performance row')
        chk(pg.locator('.bkr2 .bkcob').count()==1,'cobra placeholder on the empty basket')
        a=rect(pg,'.bkr2 .bkmrt');a2=rect(pg,'.bkr2 .bkmrc')
        n=pg.locator('.bkexc').count();chk(n>=10,'explore cards %d'%n);chk(pg.locator('.bkexm').count()>=3,'shelves %d'%pg.locator('.bkexm').count())
        if SHOT:pg.screenshot(path='/tmp/ks/c_tab_%s.png'%tag,full_page=True)
        pg.locator('[data-exk="want"]').click();pg.wait_for_timeout(600)
        chk(pg.locator('.bkexc').count()==pg.locator('.bkexc.want').count()>0,'Wanted filter')
        pg.locator('[data-exk="all"]').click();pg.wait_for_timeout(600)
        sc=pg.locator('.bkexsc').first;x0=sc.evaluate('e=>e.scrollLeft')
        if pg.locator('.bkexr.can .bkexar.r').count():pg.locator('.bkexr.can .bkexar.r').first.click();pg.wait_for_timeout(800);chk(pg.locator('.bkexr.can .bkexsc').first.evaluate('e=>e.scrollLeft')>x0,'arrow scrolls the shelf')
        pg.locator('[data-wbtog]').click();pg.wait_for_timeout(1200);chk(pg.locator('.bkwb.shut').count()==1 and pg.locator('#bkwbq').count()==0,'builder folds')
        pg.goto(BASE+'#baskets');pg.wait_for_timeout(3500);chk(pg.locator('.bkwb.shut').count()==1,'stays folded')
        pg.locator('[data-wbtog]').click();pg.wait_for_timeout(1500);chk(pg.locator('#bkwbq').count()==1,'opens again')
        pg.locator('[data-stperf]').click();pg.wait_for_timeout(4500)
        sh=rect(pg,'.pfpsh');chk(sh and sh['h']>850 and abs(sh['b']-1000)<2,'sheet 90%% from bottom %s'%(sh and round(sh['h'])))
        chk(pg.locator('.pfpsh .pfpt').count()==6,'sheet tiles')
        if SHOT:pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ks/c_sheet_%s.png'%tag)
        print('  errs',errs);ctx.close()
    ctx,pg,errs=page(b,True,False,INIT);pg.goto(BASE+'#baskets');pg.wait_for_timeout(4500)
    chk(pg.locator('.bkexc').count()>=10,'phone explore');chk(pg.locator('#bkwb').count()==0,'no builder on phone')
    if SHOT:pg.screenshot(path='/tmp/ks/c_phone.png',full_page=True)
    pg.locator('[data-stperf]').click();pg.wait_for_timeout(4000)
    if SHOT:pg.screenshot(path='/tmp/ks/c_phone_sheet.png')
    print('  errs',errs);ctx.close();b.close()
print('ALL PASS' if ok else 'SOME FAIL')
