import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));cdp=await ctx.new_cdp_session(pg)
        import time
        clk=[time.time()]
        async def t(type,x,y,dt=None):
            if dt is not None: clk[0]+=dt/1000
            await cdp.send('Input.dispatchTouchEvent',{'type':type,'timestamp':clk[0],'touchPoints':[] if type=='touchEnd' else [{'x':x,'y':y}]})
        async def openmap():
            await pg.goto('http://localhost:8765/#g-wii-14');await pg.wait_for_timeout(2300)
            await pg.evaluate("document.querySelector('[data-mapit]').click()");await pg.wait_for_timeout(2300)
        S="[!document.getElementById('intm').hidden,location.hash]"
        async def drag(sel,steps,step,dt,label,shot=None):
            await openmap()
            y=await pg.evaluate(f"(()=>{{const r=document.querySelector('{sel}').getBoundingClientRect();return r.top+Math.min(20,r.height/2)}})()")
            clk[0]=time.time()
            await t('touchStart',200,y)
            for i in range(1,steps+1):
                await t('touchMove',200,y+i*step,16 if dt==0 else dt)
                if dt: await pg.wait_for_timeout(dt)
            if shot: await pg.screenshot(path=shot)
            await t('touchEnd',0,0,16);await pg.wait_for_timeout(700)
            print(label,'open,hash =',await pg.evaluate(S))
        await drag('.mapctl',6,25,0,'fast flick from the filters (150px)')
        await drag('.maprow',6,25,0,'fast flick from a row (150px)')
        await drag('.maprow',10,8,60,'slow short drag from a row (80px)')
        await drag('.mapctl',14,20,50,'slow long drag (280px > 30%)','/tmp/sw3_mid.png')
        await drag('.mapbox',8,25,12,'flick on the map itself (pans, should stay)')
        # list scrolled: a downward swipe should scroll the list, not close
        await openmap();await pg.evaluate("document.querySelector('.maprows').scrollTop=200")
        y=await pg.evaluate("document.querySelector('.maprow').getBoundingClientRect().top+200")
        await t('touchStart',200,400)
        for i in range(1,7): await t('touchMove',200,400+i*25);await pg.wait_for_timeout(12)
        await t('touchEnd',0,0);await pg.wait_for_timeout(700);print('list scrolled, flick down: open =',await pg.evaluate(S),'scrollTop',await pg.evaluate("document.querySelector('.maprows').scrollTop"))
        # tap on row still works after all this
        await openmap();await pg.tap('.maprow');await pg.wait_for_timeout(1500);print('row tap still opens details:',await pg.evaluate("!!document.querySelector('.leaflet-popup .mpd')"))
        await pg.evaluate("document.querySelector('.maprows').scrollTop=0");await pg.wait_for_timeout(200)
        await pg.screenshot(path='/tmp/sw3_close.png')
        print(errs);await br.close()
asyncio.run(main())
