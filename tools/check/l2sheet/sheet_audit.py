import sys,json;sys.path.insert(0,'.')
from harness import *
from playwright.sync_api import sync_playwright
J="""(()=>{const out=[];const box=document.querySelector('#intm:not([hidden])')||document.querySelector('.dsbg')||document.querySelector('.celebg');if(!box)return ['no sheet'];const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0};
box.querySelectorAll('button,a.pbtn,a.btn,[role=button],h2,h3,p,label,small,b').forEach(e=>{if(!vis(e))return;const c=getComputedStyle(e),r=e.getBoundingClientRect();out.push([e.tagName.toLowerCase()+'.'+[...e.classList].join('.'),Math.round(r.height),c.fontSize,c.fontWeight,(e.textContent||'').trim().slice(0,24)])});return out})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,'');pg.goto(BASE);pg.wait_for_timeout(1200)
    def shot(name):
        pg.wait_for_timeout(900);print('==',name);seen=set()
        for x in pg.evaluate(J):
            k=str(x[:4]) if isinstance(x,list) else x
            if k in seen:continue
            seen.add(k);print('  ',x)
        pg.screenshot(path=f'/tmp/sh_{name}.png')
        pg.evaluate("(()=>{const m=document.querySelector('#intm');if(m)m.hidden=true;document.querySelectorAll('.dsbg,.celebg').forEach(x=>x.remove())})()")
    go(pg,'pm-852-market',2000);pg.evaluate("document.querySelector('.joinrow').click()");shot('join')
    pg.evaluate("document.querySelector('.joinrow').click()");pg.wait_for_timeout(600);pg.evaluate("document.querySelector('.goopt.jb').click()");shot('post')
    go(pg,'pinball',2500);pg.evaluate("document.querySelector('[data-mpst=view]').click()");shot('detail')
    pg.evaluate("document.querySelector('[data-mpt=rv]').click()");pg.wait_for_timeout(800);pg.evaluate("document.querySelector('[data-mprv]').click()");shot('review')
    pg.evaluate("document.querySelector('[data-mpgo=rate]').click()");shot('finder')
    b.close()
