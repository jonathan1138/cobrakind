# The wired app shows listing averages, and the admin page works.  CKROOT=<repo> python3 tools/refupdate/tests/app.py [shots]
import os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','..'));os.environ['CKROOT']=ROOT;sys.path.insert(0,ROOT+'/tools/check/l2sheet')
from harness import *
from playwright.sync_api import sync_playwright
SH=sys.argv[1] if len(sys.argv)>1 else '';F=[]
def ok(c,m):
    if not c:F.append(m);print('FAIL',m)
SRC="()=>{const e=document.querySelector('.figs.f4 .rfsrc');return e?[e.textContent.trim(),e.parentElement.querySelector('.d').textContent.replace(/[^0-9]/g,'')|0]:null}"
L=json.load(open(ROOT+'/data/ref/live.json'))['m']['pinball']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for ph,li in ((True,False),(True,True),(False,False)):
        ctx,pg,errs=page(b,ph,li);pg.goto(BASE+'#home');pg.wait_for_timeout(900);go(pg,'#pm-6841',1800)
        for ed in ('Pro','Premium'):
            pg.evaluate("ed=>{const b=[...document.querySelectorAll('[data-ed]')].find(x=>x.textContent.trim()===ed);b&&b.click()}",ed);pg.wait_for_timeout(900)
            want=L['6841~'+ed];v=[pg.evaluate(SRC)];
            for c in range(5):
                pg.evaluate("c=>{const b=[...document.querySelectorAll('[data-c]')].find(x=>x.dataset.c==c);b&&b.click()}",c);pg.wait_for_timeout(500)
                if pg.evaluate("()=>{const b=document.querySelector('.pill[data-c].on');return b&&b.textContent.trim()}")=='Excellent':v=[pg.evaluate(SRC)];break
            v=v[0];ok(v and v[0]==f"Based on {want['n']} listings" and abs(v[1]-want['p'])<=50,f'{ed} phone={ph}: {v} want {want}')
        if SH and not li:pg.screenshot(path=f'{SH}/gz-{int(ph)}.png')
        go(pg,'#admin',900);ok(pg.evaluate("()=>!!document.querySelector('a[href=\"#admin-ref\"]')"),'link from the admin console')
        go(pg,'#admin-ref',1200);n=pg.evaluate("()=>document.querySelectorAll('.rfrow').length");ok(n>=13,f'pinball sites {n}');ok(pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1"),'no sideways scroll')
        if SH:pg.screenshot(path=f'{SH}/adm-{int(ph)}{int(li)}.png')
        pg.evaluate("()=>document.querySelector('[data-rfm=lego]').click()");pg.wait_for_timeout(700);ok(pg.evaluate("()=>/BrickLink/.test(document.querySelector('.rfa').textContent)"),'other market')
        ok(not [e for e in errs if 'ERR_FAILED' not in e],str(errs[:3]));ctx.close()
    b.close()
print('FAILS',len(F))
