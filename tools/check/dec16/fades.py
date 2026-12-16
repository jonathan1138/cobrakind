# Dec 16: tool bar fades; tabs on the Markets page switch with no slide; desktop has no slides; desktop Messages pane fades in
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
exec(open('/home/claude/cobrakind/tools/check/messages_headers.py').read().split('from playwright.sync_api import sync_playwright\n')[1].split('SEED=')[0])
SEED="try{localStorage.setItem('ck-threads',%s)}catch(e){}"%json.dumps(json.dumps(T))
F=0
OBS="window.__S=[];const t0=performance.now();const f=()=>{const a=document.querySelector('body>#app');__S.push([Math.round(performance.now()-t0),getComputedStyle(a).opacity,!!document.getElementById('ckpushn')||!!document.querySelector('.ckunder'),location.hash]);if(performance.now()-t0<1500)requestAnimationFrame(f)};requestAnimationFrame(f)"
def trace(pg):
    pg.wait_for_timeout(1600);S=pg.evaluate("__S");return min(float(x[1]) for x in S),any(x[2] for x in S),S[-1][3]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
        ctx,pg,errs=page(b,phone,True,SEED);gfonts.use(pg)
        if not phone:pg.set_viewport_size({'width':1280,'height':900})
        tag='phone' if phone else 'desk'
        pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
        # tab on the markets page: no slide, no fade
        pg.evaluate(OBS);pg.evaluate("[...document.querySelectorAll('#app .ptabs a')].find(a=>a.offsetParent&&!a.classList.contains('on')).click()")
        mn,sl,h=trace(pg);print(tag,'tab',mn,sl,h)
        if sl:F+=1
        # tool bar: fade
        sel='#tabbar a[href="#watchlist"]' if phone else '#dtabs a[href="#watchlist"]'
        pg.evaluate(OBS);pg.evaluate("s=>{const a=document.querySelector(s);a&&a.click()}",sel)
        mn,sl,h=trace(pg);print(tag,'toolbar',mn,sl,h)
        if mn>0.5 or sl:F+=1
        # market list -> item: slide on phone only
        pg.goto(BASE+'#games');pg.wait_for_timeout(2500)
        pg.evaluate(OBS);pg.evaluate("(()=>{const a=[...document.querySelectorAll('#app a[href^=\"#g-\"]')].find(a=>a.offsetParent);a.click()})()")
        mn,sl,h=trace(pg);print(tag,'item',mn,sl,h)
        if sl!=phone:F+=1
        if not phone:
            go(pg,'#messages',2500)
            pg.evaluate("window.__A=[];new MutationObserver(()=>{const p=document.querySelector('.inbox>.thpane');if(p)__A.push(getComputedStyle(p).animationName)}).observe(document.body,{subtree:true,childList:true})")
            pg.evaluate("[...document.querySelectorAll('#app a.thr')][1].click()");pg.wait_for_timeout(1200)
            A=pg.evaluate("__A");print('pane',A[:3],pg.evaluate("location.hash"))
            if 'ckfadein' not in A:F+=1
        e=[x for x in errs if 'ERR_FAILED' not in x];F+=len(e);e and print(e);ctx.close()
    b.close()
print('FAILS',F)
