import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','hw:snes:0']
colls=[{'id':'shelf','name':'SNES shelf','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1} for r in R]},
 {'id':'zw','name':'Zelda I am missing','desc':'','side':'want','vis':'private','created':2,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1} for r in ['g:snes:1674','g:nes:1100']]}]
INIT="try{localStorage.setItem('ck-agg','[\"m:items\"]');localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
CSS="""
.pfb{--pfac:var(--ckm);--pfbg:color-mix(in srgb,var(--pfac) 15%,var(--pg))!important;--pfb2:color-mix(in srgb,var(--pfac) 30%,var(--pg))!important}
.pfw.isall .pfb{--pfac:var(--upc)}
.pfw:not(.isw):not(.isall) .pfb{--pfac:var(--kind)}
.pfb .pfa:first-child>span,.pfb .pfgear.on{background:var(--pfac)!important}
"""
MODE=sys.argv[1]  # now|new
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for LT in [False,True]:
        ctx,pg,errs=page(b,True,LT,INIT)
        pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
        for k,h in [('all','#collections'),('sell','#basket-shelf'),('want','#basket-zw')]:
            if k=='all':
                go(pg,'#collections',1800);pg.evaluate("location.hash='#basket-'+JSON.parse(localStorage.getItem('ck-colls')).find(c=>c.all).id");pg.wait_for_timeout(2000)
            else: go(pg,h,2000)
            if MODE=='new':
                pg.add_style_tag(content=CSS);pg.evaluate("(()=>{const w=document.querySelector('.pfw');if(w&&/Everything you own/.test(w.innerText))w.classList.add('isall')})()");pg.wait_for_timeout(300)
            r=pg.evaluate("(()=>{const e=document.querySelector('.pfb').getBoundingClientRect();return [e.top,e.bottom]})()")
            pg.screenshot(path='/tmp/ks/m2_%s_%s_%s.png'%(MODE,'l' if LT else 'k',k),clip={'x':0,'y':max(0,r[0]-8),'width':390,'height':r[1]-r[0]+16})
        print(errs);ctx.close()
