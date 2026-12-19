"""Basket portfolio page (owner): band with value, change and chart, Staged / Live bar,
   action icons, settings, holdings with sort, filters, swipe actions and what you paid.
   python3 tools/check/baskets/portfolio.py [light] [desktop]   (screenshots to /tmp/ks/pf_*.png)"""
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
LT='light' in sys.argv;PH='desktop' not in sys.argv;tag=('l' if LT else 'k')+('p' if PH else 'd')
R=['g:snes:1674','g:snes:1671','g:snes:1887','g:snes:340','hw:snes:0','g:nes:100','pm:1','g:switch2:153','g:cdi:1724','g:snes:239']
mk=lambda i,n,v,rs,side='have',extra={}:{'id':i,'name':n,'desc':'','side':side,'vis':v,'created':1,'items':[{'ref':r,'cond':'Complete in box','note':'','photos':[],'added':1+k} for k,r in enumerate(rs)],**extra}
colls=[mk('shelf','SNES shelf','show',R[:5]),mk('keep','Garage finds','private',R[5:]),mk('forsale','Mario lot','sale',R[:3],extra={'sale':{'ask':190,'pieces':True}}),mk('wants','Still hunting','private',['g:snes:1561','g:snes:394'],side='want')]
colls[0]['items'][0]['paid']=40
INIT="try{localStorage.setItem('ck-colls',%s);localStorage.setItem('ck-pfview2','list')}catch(e){}"%json.dumps(json.dumps(colls))
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,PH,LT,INIT)
    def tap(sel,wait=700):
        el=pg.locator(sel).first;el.scroll_into_view_if_needed();(el.tap() if PH else el.click());pg.wait_for_timeout(wait)
    pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
    for h in ['mystuff','shelf','forsale','wants']:
        go(pg,'#coll-'+h,2200);pg.screenshot(path='/tmp/ks/pf_%s_%s.png'%(tag,h))
        print(h,pg.evaluate("[!!document.querySelector('.pfw'),document.querySelectorAll('.pfr').length,(document.querySelector('.pfv')||{}).innerText,(document.querySelector('.pflx b')||{}).innerText,[...document.querySelectorAll('.pfa')].map(a=>a.innerText).join('|')]"))
    go(pg,'#coll-mystuff',2000)
    print('bar',pg.evaluate("document.querySelector('.pfb .pfk').innerText.replace(/\\s+/g,' ')"))
    tap('[data-pfr="1Y"]',1200);print('1Y',pg.evaluate("document.querySelector('.pfchg').innerText"))
    pg.select_option('[data-pfsort]','change');pg.wait_for_timeout(1200);print('by change',pg.evaluate("[...document.querySelectorAll('.pfrv small')].slice(0,4).map(s=>s.innerText).join(' ')"))
    pg.select_option('[data-pfsort]','fall');pg.wait_for_timeout(1200);print('falling first',pg.evaluate("[...document.querySelectorAll('.pfr')].length"))  # (Dec 19) Rising / Falling are sorts now
    pg.select_option('[data-pfsort]','value');pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelectorAll('.pfr')[1].classList.add('open')");pg.wait_for_timeout(400);pg.screenshot(path='/tmp/ks/pf_%s_swipe.png'%tag)
    tap('.pfr.open [data-pfcopy]',1200);print('copy sheet',pg.evaluate("[(document.querySelector('#intm h2')||{}).innerText,document.querySelectorAll('#intm .trpk.on').length]"));tap('#intm [data-close]',500)
    tap('.pfr .pfm summary',300);tap('.pfr .pfm[open] [data-pfpaid], #intm .pfms [data-pfpaid]',600);pg.fill('#pdin','150');pg.click('#pdgo');pg.wait_for_timeout(1200)
    print('paid line',pg.evaluate("(document.querySelector('.pfpaid')||{}).innerText"))
    tap('[data-pfset]',600);pg.screenshot(path='/tmp/ks/pf_%s_set.png'%tag);print('settings',pg.evaluate("document.querySelector('#pfset').innerText.replace(/\\s+/g,' ').slice(0,160)"))
    print([e for e in errs if 'ERR_FAILED' not in e][:3])
