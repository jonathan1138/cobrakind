# Dec 17: speed benchmark — load, page changes (script/layout/style time per route), idle CPU; phone profile, 4x CPU slowdown
import sys,json;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
from playwright.sync_api import sync_playwright
ROUTES=['#home','#games','#arcade','#pinball','#g-snes-1674','#g-snes-1674-reviews','#baskets','#basket-b2','#messages','#watchlist','#search','#me-posts','#me','#u-tom-w','#cars','#sneakers','#watches','#games-lots' ]
def M(c):return {m['name']:m['value'] for m in c.send('Performance.getMetrics')['metrics']}
out={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx,pg,errs=page(b,True,False,'');c=ctx.new_cdp_session(pg);c.send('Performance.enable');c.send('Emulation.setCPUThrottlingRate',{'rate':4})
    m0=M(c);pg.goto(BASE+'#home');pg.wait_for_load_state('load');pg.wait_for_timeout(4000);m1=M(c)
    nav=pg.evaluate("(()=>{const n=performance.getEntriesByType('navigation')[0];return {dcl:Math.round(n.domContentLoadedEventEnd),load:Math.round(n.loadEventEnd)}})()")
    out['load']={**nav,'script':round(m1['ScriptDuration']-m0.get('ScriptDuration',0),3),'style':round(m1['RecalcStyleDuration'],3),'layout':round(m1['LayoutDuration'],3),'task':round(m1['TaskDuration'],3)}
    a=M(c);pg.wait_for_timeout(5000);z=M(c);out['idle_home_5s']={'task':round(z['TaskDuration']-a['TaskDuration'],3),'script':round(z['ScriptDuration']-a['ScriptDuration'],3)}
    R={}
    for r in ROUTES:
        a=M(c);t=pg.evaluate("h=>{const t=performance.now();location.hash=h;return t}",r);pg.wait_for_timeout(2500);z=M(c)
        R[r]={k:round(z[k2]-a[k2],3) for k,k2 in [('task','TaskDuration'),('script','ScriptDuration'),('style','RecalcStyleDuration'),('layout','LayoutDuration')]}
    out['routes']=R
    a=M(c);pg.wait_for_timeout(5000);z=M(c);out['idle_last_5s']={'task':round(z['TaskDuration']-a['TaskDuration'],3)}
    out['nodes']=pg.evaluate("document.getElementsByTagName('*').length");out['errs']=[e for e in errs if 'ERR_FAILED' not in e]
    ctx.close();b.close()
tag=sys.argv[1] if len(sys.argv)>1 else 'now'
json.dump(out,open(f'/tmp/ks/bench_{tag}.json','w'),indent=1)
print(json.dumps(out,indent=1))
