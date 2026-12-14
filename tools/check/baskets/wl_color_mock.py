import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
colls=[{'id':'zw','name':'Rocky collection','desc':'','side':'want','vis':'private','created':2,'items':[{'ref':r,'cond':'','note':'','photos':[],'added':1} for r in ['g:snes:1674','g:nes:1100']]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
# name, dark value, light value (light mode is an inverted page, so this is written pre-flip)
OPTS=[('violet','#A78BFA','#8A6CE0'),('rose','#F472B6','#E05A9E'),('indigo','#818CF8','#6A76E6'),('coral','#FB923C','#E8823A')]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [False,True]:
        ctx,pg,errs=page(b,True,LT,INIT);pg.goto(BASE+'#basket-zw');pg.wait_for_timeout(3000)
        for n,dk,lt in OPTS:
            pg.evaluate("document.querySelectorAll('style.wlmock').forEach(s=>s.remove())")
            pg.add_style_tag(content="html body .pfw.isw .pfb{--pfac:%s!important}"%(lt if LT else dk));pg.evaluate("document.querySelector('head style:last-of-type').classList.add('wlmock')");pg.wait_for_timeout(250)
            r=pg.evaluate("(()=>{const e=document.querySelector('.pfb').getBoundingClientRect();return [e.top,e.bottom]})()")
            pg.screenshot(path='/tmp/ks/wl_%s_%s.png'%('l' if LT else 'k',n),clip={'x':0,'y':max(0,r[0]-8),'width':390,'height':r[1]-r[0]+16})
        print(errs);ctx.close()
