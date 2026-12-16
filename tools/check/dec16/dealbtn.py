# Dec 16: deal page buttons centred (Finish and post rating / Report a problem)
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
now=int(time.time()*1000)
DL=[{"id":now,"role":"buyer","with":{"n":"Retro Corner","ini":"RC","ac":"#77726A","st":3},"item":{"t":"The Legend of Zelda - A Link to the Past","href":"#g-snes-1887","cond":"Complete in box"},"price":235,"step":3,"thread":None,"ts":now,"meet":None,"rated":0,"stars":4}]
INIT="try{localStorage.setItem('ck-deals',%s)}catch(e){}"%json.dumps(json.dumps(DL))
F=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ph in [False,True]:
        ctx,pg,errs=page(b,ph,True,INIT);gfonts.use(pg)
        if not ph:pg.set_viewport_size({'width':1280,'height':900})
        pg.goto(BASE+'#deal-%d'%now);pg.wait_for_timeout(2500)
        r=pg.evaluate("(()=>{const a=[...document.querySelectorAll('.admact')].find(x=>x.querySelector('[data-ds=done]'));if(!a)return null;const R=a.getBoundingClientRect(),B=[...a.children].map(c=>c.getBoundingClientRect());const l=Math.min(...B.map(b=>b.left))-R.left,rr=R.right-Math.max(...B.map(b=>b.right));return [Math.round(l),Math.round(rr)]})()")
        print('phone' if ph else 'desk',r);F+=(not r) or abs(r[0]-r[1])>2
        a=pg.query_selector('.admact [data-ds=done]')
        if a:a.scroll_into_view_if_needed();pg.wait_for_timeout(300);pg.screenshot(path='/tmp/ks/dealbtn_%s.png'%('phone' if ph else 'desk'))
        F+=len([e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    b.close()
print('FAILS',F)
