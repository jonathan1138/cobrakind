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
        async def swipe(y,dy,steps=8,x=200):
            clk[0]=time.time();await t('touchStart',x,y)
            for i in range(1,steps+1): await t('touchMove',x,y+dy*i/steps)
            await t('touchEnd',0,0);await pg.wait_for_timeout(500)
        ST="(()=>{const c=document.getElementById('mplist'),w=document.querySelector('.mapwrap'),m=document.getElementById('mpbox');return {state:c.dataset.state,card:Math.round(c.getBoundingClientRect().height),wrap:Math.round(w.clientHeight),map:Math.round(m.getBoundingClientRect().height),open:!document.getElementById('intm').hidden,rowsTop:document.querySelector('.maprows').scrollTop}})()"
        async def openmap():
            await pg.goto('http://localhost:8765/#g-wii-14');await pg.wait_for_timeout(2200)
            await pg.tap('.mapcta');await pg.wait_for_timeout(2200)
        await openmap();print('rest      ',await pg.evaluate(ST));await pg.screenshot(path='/tmp/t12_min.png')
        rowy=await pg.evaluate("document.querySelectorAll('.maprow')[1].getBoundingClientRect().top+20")
        await swipe(rowy,-220);print('up on rows',await pg.evaluate(ST));await pg.screenshot(path='/tmp/t12_max.png')
        await swipe(600,-250);print('scroll up ',await pg.evaluate(ST))
        await swipe(400,200);print('scroll dn ',await pg.evaluate(ST))
        await pg.evaluate("document.querySelector('.maprows').scrollTop=0")
        await swipe(400,160);print('down @top ',await pg.evaluate(ST))
        await pg.tap('.maprow:nth-child(3)');await pg.wait_for_timeout(1400);print('row tap   ',await pg.evaluate("!!document.querySelector('.leaflet-popup .mpd')"))
        # expanded then tap row -> collapses
        gy=await pg.evaluate("document.querySelector('.mlgrab').getBoundingClientRect().top+8")
        await swipe(gy,-300);print('up on grab',await pg.evaluate(ST))
        await pg.tap('.maprow:nth-child(2)');await pg.wait_for_timeout(1400);print('row tap when up -> card',await pg.evaluate(ST),'details',await pg.evaluate("!!document.querySelector('.leaflet-popup .mpd')"))
        gy=await pg.evaluate("document.querySelector('.mlgrab').getBoundingClientRect().top+8")
        await swipe(gy,300);print('down @half ',await pg.evaluate("!document.getElementById('intm').hidden"),'(false = closed)')
        await openmap();cy=await pg.evaluate("document.querySelector('.mapctl').getBoundingClientRect().top+10")
        await swipe(cy,60,4);print('short down',await pg.evaluate(ST))
        print(errs);await br.close()
asyncio.run(main())
