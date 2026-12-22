# Dec 16 (standard, second pass): phones swap sections and in-page tabs at once, holding the old page until the new one is drawn (no fade, no blank);
# desktop cross-fades every page change and in-page tab. Earlier: tabs on the Markets page switch with no slide; desktop has no slides; desktop Messages pane fades in
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
exec(open('/home/claude/cobrakind/tools/check/messages_headers.py').read().split('from playwright.sync_api import sync_playwright\n')[1].split('SEED=')[0])
SEED="try{localStorage.setItem('ck-threads',%s)}catch(e){}"%json.dumps(json.dumps(T))
F=0
OBS="window.__S=[];const t0=performance.now();const f=()=>{const a=document.querySelector('body>#app');__S.push([Math.round(performance.now()-t0),getComputedStyle(a).opacity,!!document.getElementById('ckpushn')||!!document.querySelector('.ckunder'),location.hash,!!document.getElementById('ckxf')]);if(performance.now()-t0<1500)requestAnimationFrame(f)};requestAnimationFrame(f)"
def trace(pg):
    pg.wait_for_timeout(1600);S=pg.evaluate("__S");trace.x=any(x[4] for x in S);return min(float(x[1]) for x in S),any(x[2] for x in S),S[-1][3]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
        ctx,pg,errs=page(b,phone,True,SEED);gfonts.use(pg)
        if not phone:pg.set_viewport_size({'width':1280,'height':900})
        tag='phone' if phone else 'desk'
        pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
        # group on the markets page (ruler since Dec 22): no slide, no fade
        pg.evaluate(OBS);pg.evaluate("[...document.querySelectorAll('#app .hubvt .pill:not(.cp)')].find(a=>a.offsetParent&&!a.classList.contains('on')).click()")
        mn,sl,h=trace(pg);print(tag,'tab',mn,sl,h)
        if sl:F+=1
        pg.evaluate("window.__X=0;new MutationObserver(()=>{if(document.getElementById('ckxf'))__X=1}).observe(document.body,{childList:true})")
        pg.evaluate("[...document.querySelectorAll('#app .hubvt .pill:not(.cp)')].find(a=>a.offsetParent&&!a.classList.contains('on')).click()");pg.wait_for_timeout(900)
        x=pg.evaluate("[__X,!!document.getElementById('ckxf')]");print(tag,'tab xfade',x)
        if x[0] or x[1]:F+=1  # (Dec 22) the Markets ruler swaps the card in place on both, no cross-fade
        # tool bar: fade
        sel='#tabbar a[href="#watchlist"]' if phone else '#dtabs a[href="#watchlist"]'
        pg.evaluate(OBS);pg.evaluate("s=>{const a=document.querySelector(s);a&&a.click()}",sel)
        mn,sl,h=trace(pg);print(tag,'toolbar',mn,sl,h,'held',trace.x)
        if mn<1 or sl or not trace.x:F+=1
        # market list -> item: slide on phone only
        pg.goto(BASE+'#games');pg.wait_for_timeout(2500)
        pg.evaluate(OBS);pg.evaluate("(()=>{const a=[...document.querySelectorAll('#app a[href^=\"#g-\"]')].find(a=>a.offsetParent);a.click()})()")
        mn,sl,h=trace(pg);print(tag,'item',mn,sl,h,'xfade',trace.x)
        if sl!=phone or (not phone and (not trace.x or mn<1)):F+=1
        if not phone:
            go(pg,'#messages',2500)
            pg.evaluate("window.__A=[];new MutationObserver(()=>{__A.push(!!document.getElementById('ckxf'))}).observe(document.body,{childList:true})")
            pg.evaluate("[...document.querySelectorAll('#app a.thr')][1].click()");pg.wait_for_timeout(1200)
            A=pg.evaluate("__A");print('pane xfade',any(A),pg.evaluate("location.hash"))
            if not any(A):F+=1
        # a pop-up closes with a drop / fade
        pg.goto(BASE+'#modern');pg.wait_for_timeout(3000)
        # (Dec 18) markets open on Recent now: the tiles are on Stats
        pg.evaluate("(()=>{if(!document.querySelector('#band .mpst')){const t=document.querySelector('#band [data-mpt=act]');if(t)t.click()}})()");pg.wait_for_timeout(1500)
        pg.evaluate("[...document.querySelectorAll('#band .mpst')].find(x=>x.offsetParent).click()");pg.wait_for_timeout(800)
        pg.evaluate("window.__C=0;new MutationObserver(()=>{if(document.querySelector('.ckclosing'))__C=1}).observe(document.body,{childList:true})")
        pg.evaluate("document.querySelector('#intm [data-close]').click()");pg.wait_for_timeout(900)
        c=pg.evaluate("[__C,!!document.querySelector('.ckclosing'),document.getElementById('intm').hidden]");print(tag,'sheet close',c)
        if not c[0] or c[1] or not c[2]:F+=1
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
