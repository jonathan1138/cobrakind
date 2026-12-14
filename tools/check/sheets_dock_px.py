import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','pm:829','g:nes:334','g:nes:1100','g:snes:394']
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R]},
 {'id':'w3','name':'Small one','desc':'','side':'have','vis':'private','created':1,'items':[{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1} for r in R[:3]]}]
INIT="try{localStorage.setItem('ck-colls',%s)}catch(e){}"%json.dumps(json.dumps(colls))
M="""(()=>{const e=document.querySelector('.book.gbk')||document.querySelector('#band.mpband .hotb.mpb')||document.querySelector('.pfw>.pfh');const h=document.querySelector('body>header');const r=e.getBoundingClientRect(),cs=getComputedStyle(e);
 return {top:+r.top.toFixed(2),hdr:+h.getBoundingClientRect().bottom.toFixed(2),rad:cs.borderTopLeftRadius,sq:e.style.getPropertyValue('--sq'),at:e.classList.contains('attop'),sy:+scrollY.toFixed(2),max:document.documentElement.scrollHeight-innerHeight}})()"""
DPR=float(sys.argv[1]);LT=sys.argv[2]=='l'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=DPR)
    ctx.route('**/*',serve)
    ctx.add_init_script(("try{localStorage.setItem('ck.theme','light')}catch(e){}" if LT else "try{localStorage.setItem('ck.theme','dark')}catch(e){}")+"try{localStorage.setItem('ck-onb','skip')}catch(e){}"+INIT)
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    for h in ['#basket-mystuff','#basket-w3','#g-snes-1674','#games','#pinball']:
        pg.goto(BASE+h);pg.wait_for_timeout(3500)
        path=[]
        for i in range(160):
            m=pg.evaluate(M);pg.evaluate("window.scrollBy(0,%d)"%(5 if m['top']-m['hdr']>6 else 1));pg.wait_for_timeout(12);m=pg.evaluate(M)
            if m['top']-m['hdr']<40:path.append((round(m['top']-m['hdr'],1),m['rad'],m['sq']))
            if m['top']<=m['hdr']+0.01:break
        pg.wait_for_timeout(1500);m=pg.evaluate(M);print(DPR,h,'dock',m,'| approach',path[::3][:8])
        if 'g-snes' not in h:
            pg.evaluate("window.scrollTo(0,99999)");pg.wait_for_timeout(700);pg.evaluate("window.scrollTo(0,99999)");pg.wait_for_timeout(700);print(DPR,h,'  end',pg.evaluate(M))
    print(errs[:3])
