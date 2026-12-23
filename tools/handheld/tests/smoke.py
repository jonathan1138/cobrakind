import os;os.makedirs('/tmp/hhshots',exist_ok=True)
import sys,os,json
sys.path+=['/home/claude/cobrakind/tools/check/l2sheet','/home/claude/cobrakind/tools/check']
os.environ.setdefault('CKROOT','/home/claude/cobrakind')
from harness import *
from playwright.sync_api import sync_playwright
R=['#handheld','#handheld-all','#hhmakers','#hhmk-nintendo','#hhmk-tiger-electronics','#hhgenres','#hheras','#hhseries','#hh-gnw_ball','#hh-gnw_ball-reviews','#hh-cpacman-market','#hh-simon','#hh-mfootb','#hh-tsonic2','#hh-gnw_dkong','#hh-gnw_mariocmt','#hh-nsmb3','#admin-handheld','#arcade','#home']
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in (False,True):
        for light in (False,True):
            ctx,pg,errs=page(b,phone,light);pg.goto(BASE+'#home');pg.wait_for_timeout(2500)
            for h in R:
                n=len(errs);go(pg,h,1600)
                t=pg.evaluate("()=>{const a=document.getElementById('app');return a?a.innerText.slice(0,120).replace(/\\s+/g,' '):''}")
                new=errs[n:]
                if new or not t:out[(phone,light,h)]=(t,new[:3])
                if not light and h in('#handheld','#hh-gnw_ball','#handheld-all','#hhmk-nintendo','#admin-handheld','#hh-mfootb'):
                    pg.screenshot(path=f"/tmp/hhshots/{'ph' if phone else 'dt'}_{h[1:]}.png",full_page=False)
            ctx.close()
    b.close()
for k,v in out.items():print(k,v)
print('PROBLEMS',len(out))
