import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','pm:829','g:nes:334','g:nes:1100','g:snes:394','g:snes:1561','g:atari2600:7','g:atari2600:25','g:atari2600:62']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
M="""(()=>{const p=document.querySelector('.pfh'),b=document.querySelector('.pfb');const r=p.getBoundingClientRect(),c=b.getBoundingClientRect(),cs=getComputedStyle(p);return [scrollY,p.className,Math.round(r.top),Math.round(c.bottom),cs.borderTopWidth,cs.borderTopLeftRadius,Math.round(r.left),Math.round(c.left)]})()"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,True,INIT);pg.goto(BASE+'#basket-mystuff');pg.wait_for_timeout(3000)
    print('max',pg.evaluate("document.documentElement.scrollHeight-innerHeight"))
    for y in (20,60,100,150,200,260,320,400):
        pg.evaluate("window.scrollTo(0,%d)"%y);pg.wait_for_timeout(120);print(y,pg.evaluate(M))
        if y==150:pg.screenshot(path='/tmp/ks/mid150.png')
