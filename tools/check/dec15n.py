# JD Dec 15: pull-up sheets on Blotter (P&L on top), Watchlist (summary on top) and Baskets, phones only; desktop untouched.
import sys,json,time;sys.path.insert(0,'/home/claude/cobrakind/tools/check/l2sheet');sys.path.insert(0,'/home/claude/cobrakind/tools/check')
from harness import *
import gfonts
from playwright.sync_api import sync_playwright
I=lambda r:{'ref':r,'cond':'Excellent','note':'','photos':[],'added':1}
colls=[{'id':'mystuff','name':'All my stuff','desc':'','side':'have','vis':'private','created':1,'all':1,'items':[I(r) for r in ['pm:1062','pm:829','g:snes:1674','g:nes:334']]},
 {'id':'zb','name':'Zelda basket','desc':'','side':'have','vis':'sale','sale':{'mode':'pieces','price':'set'},'created':2,'items':[I('g:snes:1674'),I('g:nes:334')]},
 {'id':'pp','name':'Popeye Buys','desc':'','side':'have','vis':'private','created':3,'items':[]},
 {'id':'ww','name':'Rocky collection','desc':'','side':'want','vis':'private','created':4,'items':[I('pm:829')]}]
now=int(time.time()*1000)
watch=[{'ref':r,'c':1,'e':0,'at':now-k*1000,'t':''} for k,r in enumerate(['pm:1062','pm:829','pm:852','g:snes:1674','g:nes:334','g:snes:1671','g:snes:340','g:nes:2093','g:snes:1887','pm:4683','g:genesis:901','g:nes:265'])]
deals=[{'id':now-k,'role':role,'price':price,'step':4,'canceled':False,'item':{'t':t,'href':href,'cond':'Excellent'},'with':{'n':'Noah P.'},'ts':now-9e8,'doneTs':now-8e8} for k,(role,price,t,href) in enumerate([('buyer',2600,'Gorgar','#pm-1062'),('seller',190,'Super Mario World','#g-snes-1674'),('buyer',120,'Contra','#g-nes-334')])]
posts=[{'id':now-10,'side':'bid','title':'Twilight Zone','price':9000,'cat':'pinball-machines','href':'#pm-2684','days':'30 days','ts':now},{'id':now-11,'side':'sell','title':'Fathom','price':1800,'cat':'pinball-machines','href':'#pm-829','days':'30 days','ts':now}]
INIT="try{localStorage.setItem('ck-colls',%s);localStorage.setItem('ck-watch',%s);localStorage.setItem('ck-deals',%s);localStorage.setItem('ck-posts',%s)}catch(e){}"%tuple(json.dumps(json.dumps(x)) for x in (colls,watch,deals,posts))
SH='--shots' in sys.argv
ok=True
def chk(c,m):
    global ok
    print(('PASS ' if c else 'FAIL ')+m);ok=ok and c
S="(()=>{const s=document.querySelector('.pugw>.pfh.pug');if(!s)return null;const r=s.getBoundingClientRect(),h=document.querySelector('header').getBoundingClientRect();return {top:Math.round(r.top*10)/10,hb:Math.round(h.bottom*10)/10,attop:s.classList.contains('attop'),pin:s.classList.contains('mppin'),y:Math.round(scrollY),max:Math.round(document.documentElement.scrollHeight-innerHeight),tiles:[...document.querySelectorAll('.pugw .pust>small')].map(x=>x.textContent),title:(s.querySelector('.pfgrab')||{}).textContent}})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for light in [False,True]:
        ctx,pg,errs=page(b,True,light,INIT);gfonts.use(pg);tag='l' if light else 'd';cdp=ctx.new_cdp_session(pg)
        T=lambda t,pts:cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        def drag(y0,y1,steps=16,x=200,wait=1300):
            T('touchStart',[{'x':x,'y':y0}])
            for i in range(1,steps+1):T('touchMove',[{'x':x,'y':y0+(y1-y0)*i/steps}]);pg.wait_for_timeout(16)
            T('touchEnd',[]);pg.wait_for_timeout(wait)
        pg.goto(BASE);pg.wait_for_timeout(1200)
        for h,tiles in [('me-posts',['Profit and loss','Sold','Bought','Open now']),('watchlist',['Watching','Worth']),('baskets',['All my stuff','Selling','Want lists'])]:
            go(pg,h,3500);R=pg.evaluate(S)
            chk(R and all(t in R['tiles'] for t in tiles),f"{tag} {h}: summary on top {R and R['tiles']}, sheet '{R and R['title']}'")
            if SH:pg.screenshot(path=f'/tmp/ks/d15n_{h}_{tag}.png')
            drag(700,250);R=pg.evaluate(S)
            chk(R['attop'] and R['top']>=R['hb']-.5 and R['top']<R['hb']+1.5 and R['y']==R['max'],f"{tag} {h}: one swipe docks it under the header {R['top']} vs {R['hb']}, page ends at the dock {R['y']}/{R['max']}")
            sc=pg.evaluate("(()=>{const s=document.querySelector('.pugw>.pfh>.pfscroll');return [s.scrollHeight>s.clientHeight+4,getComputedStyle(s).overflowY]})()")
            if sc[0]:
                drag(650,350);st0=pg.evaluate("document.querySelector('.pugw>.pfh>.pfscroll').scrollTop")
                chk(st0>50,f'{tag} {h}: docked, the next swipe scrolls the list ({st0})')
                pg.evaluate("document.querySelector('.pugw>.pfh>.pfscroll').scrollTop=0");pg.wait_for_timeout(300)
            if SH:pg.screenshot(path=f'/tmp/ks/d15n_{h}_{tag}_docked.png')
            drag(350,650,wait=1600);R=pg.evaluate(S)
            chk(R['y']==0 and not R['attop'],f"{tag} {h}: pull down at the list's top brings it back down (y {R['y']})")
            tb=pg.evaluate("(()=>{const t=document.getElementById('tabbar').getBoundingClientRect();const e=document.elementFromPoint(150,t.top+t.height/2);return !!e.closest('#tabbar')})()")
            chk(tb,f'{tag} {h}: bottom bar showing')
        print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);ctx.close()
    ctx,pg,errs=page(b,False,False,INIT);pg.goto(BASE);pg.wait_for_timeout(1200)
    for h in ['me-posts','watchlist','baskets']:
        go(pg,h,3000);chk(pg.evaluate("!!document.querySelector('.pugw>.pfh.pug')"),f'desktop {h}: the same pull-up sheet on desktop (JD, Dec 15)')
    print('  errs',[e for e in errs if 'ERR_FAILED' not in e]);b.close()
print('ALL PASS' if ok else 'SOME FAIL')
