# Dec 16 (JD): no scroll bars visible anywhere: every scrolling box (and the page) takes no width for a bar; phone + desktop
import sys;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
F=0
Q="(()=>{const bad=[];for(const e of document.querySelectorAll('*')){const cs=getComputedStyle(e);if(!/(auto|scroll)/.test(cs.overflowY+cs.overflowX))continue;const bw=parseFloat(cs.borderLeftWidth)+parseFloat(cs.borderRightWidth),bh=parseFloat(cs.borderTopWidth)+parseFloat(cs.borderBottomWidth);if(e.offsetWidth&&e.scrollHeight>e.clientHeight+1&&cs.scrollbarWidth!=='none')bad.push('sw:'+(e.className||e.tagName));if(e.offsetWidth&&(e.offsetWidth-e.clientWidth-bw>0.5||e.offsetHeight-e.clientHeight-bh>0.5))bad.push(e.className||e.tagName)}if(innerWidth-document.documentElement.clientWidth>0||getComputedStyle(document.documentElement).scrollbarWidth!=='none')bad.push('page');return bad.slice(0,5)})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for phone in [True,False]:
        ctx,pg,errs=page(b,phone,True,'');gfonts.use(pg);pg.goto(BASE+'#home');pg.wait_for_timeout(1500)
        for h in ['#home','#games','#g-snes-1887','#basket-l4','#messages','#blotter']:
            go(pg,h,2500);pg.evaluate("const p=document.querySelector('body>#app #band .hotb.mpb');p&&p.scrollIntoView({block:'start'})");pg.wait_for_timeout(700);r=pg.evaluate(Q);print('phone' if phone else 'desk',h,r)
            if r:F+=1
        ctx.close()
    b.close()
print('FAILS',F)
