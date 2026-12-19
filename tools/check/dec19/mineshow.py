# Dec 19: your own want and sell on an item board are ringed and tinted in their side's colour with a "You" pill; others' cells aren't
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
posts=[{'id':now-10,'side':'bid','title':'F-Zero','price':205,'cat':'retro-video-games','href':'#g-snes-431','item':'snes431','condName':'Complete in box','cond':1,'days':'30 days','ts':now},
       {'id':now-20,'side':'sell','title':'F-Zero','price':380,'cat':'retro-video-games','href':'#g-snes-431','item':'snes431','condName':'Complete in box','cond':1,'days':'30 days','ts':now}]
INIT="try{localStorage.setItem('ck-posts',%s)}catch(e){}"%json.dumps(json.dumps(posts))
J="""(()=>{const B=[...document.querySelectorAll('.hmbook')].find(b=>b.getBoundingClientRect().height>0);if(!B)return null;const g=e=>{if(!e)return null;const c=getComputedStyle(e),p=e.querySelector('.dpst small>b');return {bs:c.boxShadow.slice(0,40),bg:c.backgroundColor,pill:p?getComputedStyle(p).backgroundColor:null}};
return {a:g(B.querySelector('.hmob .hmc.a.dpme')),b:g(B.querySelector('.hmob .hmc.b.dpme')),other:g(B.querySelector('.hmob .hmc.a:not(.dpme)')),sides:getComputedStyle(document.documentElement).getPropertyValue('--cobra')+' / '+getComputedStyle(document.documentElement).getPropertyValue('--kind')}})()"""
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone,light in ((True,True),(True,False),(False,True)):
        ctx,pg,errs=page(b,phone,light,INIT);gfonts.use(pg)
        if not phone: pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(1000);go(pg,'#g-snes-431',3500)
        r=pg.evaluate(J)
        ok=bool(r and r['a'] and r['b'] and 'inset' in r['a']['bs'] and 'inset' in r['b']['bs'] and (not phone or r['a']['pill']!=r['b']['pill']) and r['other'] and 'inset' not in r['other']['bs'])
        F+=0 if ok else 1
        print('phone' if phone else 'desk','light' if light else 'dark',r,'OK' if ok else 'FAIL',[e for e in errs if 'ERR_FAILED' not in e][:2])
        el=pg.query_selector('.hmbook .hmob .hmc.a.dpme')
        if el: el.scroll_into_view_if_needed();pg.wait_for_timeout(300);pg.screenshot(path=f"/tmp/ks/mineshow_{'P' if phone else 'D'}_{'L' if light else 'K'}.png")
        ctx.close()
    b.close()
print('FAILS',F)
