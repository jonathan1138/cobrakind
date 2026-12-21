import sys,os,json
sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
exec(open('/tmp/bk/bx.py').read().split('with sync_playwright()')[0].split('from playwright.sync_api import sync_playwright')[1])
V=os.environ.get('V','A');D='/home/claude/cobrakind/tools/mock/bx21/'
CSS='' if V=='0' else open(D+'common.css').read()+open(D+V+'.css').read()
INFO="()=>{const e=document.querySelector('#app .bkrow3');if(!e)return 'none';const c=getComputedStyle(e);return [c.display,c.gap,c.backgroundColor,[...e.children].map(x=>x.tagName+'.'+x.className+':'+Math.round(x.getBoundingClientRect().top)).join(',')].join(' | ')}"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,SEED+';'+IMG+W);pg.goto(BASE+'#home');pg.wait_for_timeout(900)
    for r in ('#baskets','#basket-mystuff'):
        go(pg,r,2500)
        if CSS:pg.add_style_tag(content=CSS)
        pg.evaluate("()=>{if(window.pfTabTap)pfTabTap()}");pg.wait_for_timeout(900)
        if r=='#baskets':print(pg.evaluate(INFO))
        pg.screenshot(path=f'/tmp/ks/mk_{V}_{r[1:]}.png')
        if r=='#baskets':
            pg.evaluate("()=>{const s=document.querySelector('#app .pfh .pfscroll');if(s)s.scrollTop+=380}");pg.wait_for_timeout(500);pg.screenshot(path=f'/tmp/ks/mk_{V}_baskets2.png')
    ctx.close();b.close()
