# Dec 19: screenshots of every page the simplify changes touched (phone and desktop, light). Writes /tmp/simp/look/<dev>_<name>.png
import sys,os;exec(open('/home/claude/cobrakind/tools/audit/buttons.py').read().split('out={}')[0])
EXTRA=[('own-menu','#g-snes-431',"(()=>{const c=[...document.querySelectorAll('.hmbook .hmob .hmc.dpme')].find(x=>x.getBoundingClientRect().height>0);c&&c.click();setTimeout(()=>{const b=document.querySelector('#app [data-pa=more]');b&&b.click()},2500)})()"),
 ('sheet-more','#g-snes-431',"(()=>{document.querySelector('#app [data-act=a]').click();setTimeout(()=>{const b=document.querySelector('#intm [data-pxtra]');b&&b.click()},1200)})()"),
 ('sheet-swap','#g-snes-431',"(()=>{document.querySelector('#app [data-act=a]').click();setTimeout(()=>{const b=document.querySelector('#intm .pswap');b&&b.click()},1200)})()"),
 ('deals','#me-deals',None)]
EXTRA+=[('item-rv','#g-snes-431',"document.querySelector('#app .msr').click()"),('allg','#all-games',None),('mkt','#games',None)]
P=dict((n,(r,a)) for n,r,a in PAGES+EXTRA)
NAMES=os.environ.get('N','item,listing,own-listing,own-menu,sheet-post,sheet-more,sheet-swap,watchlist,baskets,basket-all,basket-lot,blotter,messages,chat,deals').split(',')
DEV=os.environ.get('DEV','phone,desk').split(',')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for dev in DEV:
        for name in NAMES:
            route,act=P[name];ctx,pg,errs=page(b,dev=='phone',os.environ.get('DARK')!='1',INIT);gfonts.use(pg)
            pg.goto(BASE+'#home');pg.wait_for_timeout(900)
            if route!='#home':go(pg,route,3000)
            if act:pg.evaluate(act);pg.wait_for_timeout(3600)
            y=int(os.environ.get('Y_'+name.replace('-','_'),'0'))
            if y:pg.evaluate(f'scrollTo(0,{y})');pg.wait_for_timeout(400)
            pg.screenshot(path=os.environ.get('OUT','/tmp/simp/look')+f'/{dev}_{name}.png')
            e=[x for x in errs if 'ERR_FAILED' not in x]
            print(dev,name,pg.evaluate('location.hash'),e[:3]);ctx.close()
    b.close()
