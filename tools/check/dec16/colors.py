# Dec 16: want/sell in marigold/cyan everywhere (market hero, join sheet, post sheets, Level 2 pills); reviews and trades keep green/rose;
# Blotter rows on white
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
posts=[{'id':now-10,'side':'bid','title':'Wanted: Mega Man 2','price':140,'cat':'retro-video-games','href':'#g-nes-1','item':'x','cond':-1,'condName':'Complete','days':'30 days','ts':now}]
INIT="try{localStorage.setItem('ck-posts',%s)}catch(e){}"%json.dumps(json.dumps(posts))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph,light in [(False,True),(True,False),(True,True)]:
        T=('phone' if ph else 'desk')+('_l' if light else '_d')
        ctx,pg,errs=page(b,ph,light,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#games');pg.wait_for_timeout(3000);pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(300);pg.screenshot(path=f'/tmp/ks/col_hero_{T}.png')
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3000)
        j=pg.query_selector('.joinrow');
        if j and j.is_visible():j.click();pg.wait_for_timeout(900);pg.screenshot(path=f'/tmp/ks/col_join_{T}.png');pg.keyboard.press('Escape');pg.wait_for_timeout(400)
        pg.goto(BASE+'#g-snes-1887-reviews');pg.wait_for_timeout(2500);pg.evaluate("document.querySelector('.dpb').scrollIntoView({block:'start'});scrollBy(0,-60)");pg.wait_for_timeout(1500);pg.screenshot(path=f'/tmp/ks/col_rv_{T}.png')
        pg.goto(BASE+'#me-posts');pg.wait_for_timeout(2500);pg.screenshot(path=f'/tmp/ks/col_blot_{T}.png')
        print(T,[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
