import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
POS="""(()=>{const h=[...document.querySelectorAll('h3,h4,b,p,span,div')].filter(e=>e.children.length===0&&/^Price drops$/.test(e.textContent.trim()));return h.map(e=>Math.round(e.getBoundingClientRect().top)+(e.closest('#ckpushu,#ckpushn,.ckunder,[id^=ck]')?'@'+(e.closest('[id^=ck],.ckunder').id||'under'):'@live'))})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,'');gfonts.use(pg);pg.set_viewport_size({'width':420,'height':912})
    cdp=ctx.new_cdp_session(pg)
    pg.goto(BASE+'#games');pg.wait_for_timeout(4500)
    # scroll so that Price drops is mid-screen (scroll the page and/or the panel)
    info=pg.evaluate("""(()=>{const h=[...document.querySelectorAll('*')].find(e=>e.children.length===0&&e.textContent.trim()==='Price drops');let s=h;const sc=[];while(s){if(s.scrollHeight>s.clientHeight+2&&/(auto|scroll)/.test(getComputedStyle(s).overflowY))sc.push(s.className||s.tagName);s=s.parentElement}h.scrollIntoView({block:'start'});const P=document.querySelector('.mppanel');P.scrollTop-=120;return sc})()""")
    print('scrollers',info);pg.wait_for_timeout(800)
    print('before',pg.evaluate(POS));print('shelves',pg.evaluate("[...document.querySelectorAll('#app .mprecm')].map(e=>e.offsetHeight)"))
    print('live',pg.evaluate("(()=>{const P=document.querySelector('#app .mppanel'),H=P.closest('.hotb');const cs=getComputedStyle(H);return [Math.round(P.getBoundingClientRect().top),Math.round(H.getBoundingClientRect().top),cs.position,cs.top,H.className,scrollY,Math.round(app.getBoundingClientRect().top)]})()"))
    pg.screenshot(path='/tmp/sh/a0.png')
    cdp.send('Animation.setPlaybackRate',{'playbackRate':0.1})
    # tap "Market" button on the first price-drop card
    bt=pg.evaluate_handle("""(()=>{const h=[...document.querySelectorAll('*')].find(e=>e.children.length===0&&e.textContent.trim()==='Price drops');const sh=h.closest('.mpshelf,section,.mprs')||h.parentElement.parentElement;return [...sh.querySelectorAll('a,button')].find(a=>a.textContent.trim()==='Market')})()""")
    box=bt.bounding_box();print('btn',box)
    pg.touchscreen.tap(box['x']+box['width']/2,box['y']+box['height']/2)
    pg.wait_for_timeout(30)
    print(pg.evaluate('''(()=>{const L=document.querySelector('#app .mppanel'),C=document.querySelector('#ckpushu .mppanel');
     const g=P=>{if(!P)return null;const H=P.closest('.hotb'),cs=getComputedStyle(H);return [Math.round(P.getBoundingClientRect().top),Math.round(H.getBoundingClientRect().top),cs.position,cs.top,H.className]};return [g(L),g(C),Math.round(document.querySelector('#ckpushu .ulapp').getBoundingClientRect().top)];
     const f=P=>P?[P.scrollTop,P.scrollHeight,P.clientHeight,[...P.querySelectorAll('.mprecm')].map(e=>e.offsetTop+':'+e.offsetHeight).join(' ')]:null;return [f(L),f(C)]})()'''))
    for k in range(3):
        pg.wait_for_timeout(40)
        print(k*40,pg.evaluate(POS),pg.evaluate("location.hash"),pg.evaluate("(()=>{const C=document.querySelector('#ckpushu .mppanel');const h=[...C.querySelectorAll('*')].find(e=>e.children.length===0&&e.textContent.trim()==='Price drops');return C?[C.scrollTop,Math.round(C.getBoundingClientRect().top),C.scrollHeight,Math.round(h.getBoundingClientRect().top-C.getBoundingClientRect().top+C.scrollTop),getComputedStyle(C).getPropertyValue('content-visibility')]:null})()"))
        if k in (1,4,8):pg.screenshot(path=f'/tmp/sh/f{k}.png')
    pg.screenshot(path='/tmp/sh/a1.png')
    print(errs[:3])
