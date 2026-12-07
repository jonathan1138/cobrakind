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
        await pg.goto('http://localhost:8765/#games');await pg.wait_for_timeout(3000)
        await pg.evaluate("document.querySelector('#band .bmapc').scrollIntoView({block:'center'})");await pg.wait_for_timeout(300)
        await pg.tap('#band .bmapc');await pg.wait_for_timeout(2500)
        print('title:',await pg.evaluate("document.querySelector('#mp-h').textContent"),'| rows:',await pg.evaluate("document.querySelectorAll('.maprow').length"),'| first:',await pg.evaluate("document.querySelector('.maprow .mrt').innerText.replace(/\\n/g,' / ')"))
        print('recenter on map (phone):',await pg.evaluate("(()=>{const e=document.querySelector('.ckrecenter');return !!e&&getComputedStyle(e).display!=='none'&&e.getBoundingClientRect().height>0})()"))
        await pg.screenshot(path='/tmp/t14_open.png')
        await pg.tap('.maprow:nth-child(2)');await pg.wait_for_timeout(1500)
        print('dot details:',await pg.evaluate("(document.querySelector('.leaflet-popup .mpd')||{}).innerText"))
        await pg.screenshot(path='/tmp/t14_pop.png')
        await pg.tap('.leaflet-popup .mpview');await pg.wait_for_timeout(1500)
        print('view ->',await pg.evaluate("location.hash"))
        clk[0]=time.time();await t('touchStart',6,500)
        for i in range(1,24): await t('touchMove',6+i*15,500)
        await t('touchEnd',0,0);await pg.wait_for_timeout(3000)
        print('back ->',await pg.evaluate("[location.hash,!document.getElementById('intm').hidden,(document.querySelector('.leaflet-popup .mpdw b')||{}).textContent]"))
        print(errs);await br.close()
asyncio.run(main())
