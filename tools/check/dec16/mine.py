# Dec 16: your own want/listing on the Level 2 board keeps full-size rows (the old ".me" class clash made them 36px circles)
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
posts=[{'id':now-10,'side':'bid','title':'The Legend of Zelda - A Link to the Past','price':230,'cat':'retro-video-games','href':'#g-snes-1887','item':'snes1887','condName':'Complete in box','cond':-1,'days':'30 days','ts':now},
       {'id':now-11,'side':'sell','title':'The Legend of Zelda - A Link to the Past','price':240,'cat':'retro-video-games','href':'#g-snes-1887','item':'snes1887','condName':'Complete in box','cond':-1,'days':'30 days','ts':now}]
INIT="try{localStorage.setItem('ck-posts',%s)}catch(e){}"%json.dumps(json.dumps(posts))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph,light in [(False,False),(True,True)]:
        ctx,pg,errs=page(b,ph,light,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#g-snes-1887');pg.wait_for_timeout(3200)
        r=pg.evaluate("(()=>{const M=[...document.querySelectorAll('.dpb .dpme')];const all=[...document.querySelectorAll('.dpb .dpc')];return {mine:M.length,minW:Math.min(...all.map(e=>e.getBoundingClientRect().width)),meW:M.map(e=>Math.round(e.getBoundingClientRect().width))}})()");print(ph,light,r)
        if r['mine']<1 or min(r['meW'])<100:F+=1
        pg.evaluate("document.querySelector('.dpb').scrollIntoView({block:'start'});scrollBy(0,-60)");pg.wait_for_timeout(1500);pg.screenshot(path=f'/tmp/ks/mine_{"p" if ph else "d"}.png')
        F+=len([e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('FAILS',F)
