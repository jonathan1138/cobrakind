import asyncio,time
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));cdp=await ctx.new_cdp_session(pg)
        clk=[time.time()]
        async def t(type,x,y,dt=16):
            clk[0]+=dt/1000;await cdp.send('Input.dispatchTouchEvent',{'type':type,'timestamp':clk[0],'touchPoints':[] if type=='touchEnd' else [{'x':x,'y':y}]})
        async def openmap():
            await pg.goto('http://localhost:8765/#g-wii-14');await pg.wait_for_timeout(2300)
            await pg.tap('.mapcta');await pg.wait_for_timeout(2300)
        # back from a post
        await openmap()
        who=await pg.evaluate("document.querySelectorAll('.maprow')[3].querySelector('.mrt span').textContent")
        await pg.tap('.maprow:nth-child(4) .mrview');await pg.wait_for_timeout(1500)
        print('opened',await pg.evaluate('location.hash'),'for',who)
        clk[0]=time.time();await t('touchStart',6,500)
        for i in range(1,22): await t('touchMove',6+i*15,500)
        await t('touchEnd',0,0);await pg.wait_for_timeout(3500)
        print('after edge swipe back:',await pg.evaluate("[location.hash,!document.getElementById('intm').hidden&&!!document.querySelector('.mapsheet'),(document.querySelector('.maprow.on .mrt span')||{}).textContent,!!document.querySelector('.leaflet-popup .mpd')]"))
        await pg.screenshot(path='/tmp/t7_back.png')
        # close map, then go elsewhere and back: map should NOT reopen
        await pg.tap('.mapft .mapclose');await pg.wait_for_timeout(400)
        await pg.evaluate("location.hash='#baskets'");await pg.wait_for_timeout(1200);await pg.evaluate("location.hash='#g-wii-14'");await pg.wait_for_timeout(1500)
        print('later visit, map stays shut:',await pg.evaluate("document.getElementById('intm').hidden"))
        # handle drags
        for sel,label in [('.mapft','bottom bar'),('.mapctl','filters'),('.sheethd h2','title'),('.mapsub','subtitle')]:
            await openmap()
            y=await pg.evaluate(f"(()=>{{const r=document.querySelector('{sel}').getBoundingClientRect();return r.top+r.height/2}})()")
            x=await pg.evaluate(f"(()=>{{const r=document.querySelector('{sel}').getBoundingClientRect();return r.left+r.width/2}})()")
            ta=await pg.evaluate(f"getComputedStyle(document.querySelector('{sel}').closest('.mapft,.mapctl,.sheethd,.mapsub')).touchAction")
            clk[0]=time.time();await t('touchStart',x,y)
            for i in range(1,8): await t('touchMove',x,y+i*22)
            await t('touchEnd',0,0);await pg.wait_for_timeout(700)
            print(label,'touch-action',ta,'-> closed:',await pg.evaluate("document.getElementById('intm').hidden"))
        print(errs);await br.close()
asyncio.run(main())
