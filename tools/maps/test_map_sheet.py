import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));cdp=await ctx.new_cdp_session(pg)
        async def openmap(h):
            await pg.goto('http://localhost:8765/#'+h);await pg.wait_for_timeout(2500)
            await pg.evaluate("document.querySelector('[data-mapit]').click()");await pg.wait_for_timeout(2500)
        S="(()=>({open:!document.getElementById('intm').hidden&&!!document.querySelector('.mapsheet'),hash:location.hash,h2:(document.querySelector('#intm:not([hidden]) h2')||{}).textContent}))()"
        await openmap('g-wii-14')
        await pg.screenshot(path='/tmp/mt_open.png')
        # 1 row -> fly + popup; popup view button
        await pg.tap('.maprow:nth-child(2)');await pg.wait_for_timeout(1200)
        await pg.screenshot(path='/tmp/mt_pop.png')
        print('popup btn',await pg.evaluate("(document.querySelector('.leaflet-popup .mpview')||{}).textContent"))
        # recenter
        z1=await pg.evaluate("document.querySelector('.leaflet-popup')?1:0")
        await pg.tap('.ckrecenter a');await pg.wait_for_timeout(1200);print('recenter: popup closed',await pg.evaluate("!document.querySelector('.leaflet-popup')"))
        # view from row
        who=await pg.evaluate("document.querySelector('.maprow .mrt span').textContent")
        await pg.tap('.maprow .mrview');await pg.wait_for_timeout(1500)
        print('row view ->',who,await pg.evaluate(S));await pg.screenshot(path='/tmp/mt_view.png')
        # popup view
        await openmap('g-wii-14');await pg.tap('.maprow:nth-child(3)');await pg.wait_for_timeout(1200)
        await pg.tap('.leaflet-popup .mpview');await pg.wait_for_timeout(1500);print('popup view ->',await pg.evaluate(S))
        # bottom close
        await openmap('g-wii-14');await pg.tap('.mapft .mapclose');await pg.wait_for_timeout(400);print('bottom close ->',await pg.evaluate(S))
        # swipe down on header
        await openmap('g-wii-14')
        y=await pg.evaluate("document.querySelector('.mapsheet .sheethd h2').getBoundingClientRect().top+10")
        async def t(type,x,y):
            await cdp.send('Input.dispatchTouchEvent',{'type':type,'touchPoints':[] if type=='touchEnd' else [{'x':x,'y':y}]})
        await t('touchStart',150,y)
        for i in range(1,12):
            await t('touchMove',150,y+i*20);await pg.wait_for_timeout(20)
        await pg.screenshot(path='/tmp/mt_drag.png')
        await t('touchEnd',0,0);await pg.wait_for_timeout(600);print('swipe ->',await pg.evaluate(S))
        # short drag snaps back
        await openmap('g-wii-14')
        await t('touchStart',150,y)
        for i in range(1,4):
            await t('touchMove',150,y+i*15);await pg.wait_for_timeout(60)
        await t('touchEnd',0,0);await pg.wait_for_timeout(600);print('short drag ->',await pg.evaluate(S),await pg.evaluate("document.querySelector('.mapsheet').style.transform"))
        # jobs
        await openmap('job-'+(await pg.evaluate("1") and 'barista'))
        print('job map',await pg.evaluate(S))
        print(errs);await br.close()
asyncio.run(main())
