# Dec 19 (JD): the Explore bar must not move when you tap its buttons. For every market with an Explore bar, measure the bar, the
# Market tile, the Explore box and the first card on the market page and on every page its buttons open, at several desktop widths
# (light) and a phone. Prints each difference from the market page; FAILS counts pages that differ by more than 1px.
import sys,os,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
M="""(()=>{const g=s=>{const e=[...document.querySelectorAll('#app '+s)].find(x=>x.getClientRects().length);if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top+scrollY),Math.round(r.width),Math.round(r.height)]};const b=g('.brbar');if(!b)return null;return {bar:b,tile:g('.brbrowse'),grp:g('.brgrp'),card:g('.brquick>a'),links:[...document.querySelectorAll('#app .brquick>a')].map(a=>a.getAttribute('href'))}})()"""
MK=os.environ.get('MK','#games,#pinball,#pokemon,#magic,#arcade,#phones,#cars,#mgames,#funko').split(',')
WS=[int(x) for x in os.environ.get('WS','1100,1227,1280,1440,390').split(',')]
F=0;rows=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w in WS:
        ctx,pg,errs=page(b,w<700,True,'');gfonts.use(pg)
        if w>=700:pg.set_viewport_size({'width':w,'height':900})
        pg.goto(BASE+'#home');pg.wait_for_timeout(900)
        for mk in MK:
            go(pg,mk,2500);pg.evaluate('scrollTo(0,0)');base=pg.evaluate(M)
            if not base:continue
            seen=set()
            for h in base['links']:
                if not h or h in seen or h==mk:continue
                seen.add(h);go(pg,h,2200);pg.evaluate('scrollTo(0,0)');m=pg.evaluate(M)
                if not m:print(w,mk,'->',h,'no bar');continue
                d={k:[m[k][i]-base[k][i] for i in range(4)] for k in ('bar','tile','grp','card') if m[k] and base[k]}
                bad={k:v for k,v in d.items() if any(abs(x)>1 for x in v)}
                if bad:F+=1;print(w,mk,'->',h,'DIFF',bad)
            go(pg,mk,1500)
        print(w,'done');ctx.close()
    b.close()
print('FAILS',F)
