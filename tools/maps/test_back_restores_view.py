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
        ST="(()=>{const m=document.querySelector('#mpbox')._ckmap;const c=m.getCenter();return [c.lat.toFixed(4),c.lng.toFixed(4),m.getZoom(),(document.querySelector('.leaflet-popup .mpdw b')||{}).textContent||null,(document.querySelector('.mapsd .on')||{}).textContent,document.querySelector('.maprows').scrollTop]})()"
        for way in ('row','popup'):
            await pg.evaluate("(()=>{const b=document.querySelector('#intm [data-close]');if(b&&!document.getElementById('intm').hidden)b.click()})()");await pg.goto('http://localhost:8765/#home');await pg.wait_for_timeout(600)
            await pg.goto('http://localhost:8765/#g-wii-14');await pg.wait_for_timeout(2300)
            await pg.tap('.mapcta');await pg.wait_for_timeout(2300)
            await pg.tap('.mapsd [data-ms="b"]');await pg.wait_for_timeout(400)   # Offers only
            await pg.evaluate("document.querySelector('.maprows').scrollTop=60");await pg.wait_for_timeout(200)
            if way=='row':
                await pg.evaluate("document.querySelectorAll('.maprow')[3].querySelector('.mrview').click()")
            else:
                await pg.evaluate("document.querySelectorAll('.maprow')[3].click()");await pg.wait_for_timeout(1500)
                before=await pg.evaluate(ST)
                await pg.tap('.leaflet-popup .mpview')
            if way=='row':
                pass
            await pg.wait_for_timeout(1500)
            clk[0]=time.time();await t('touchStart',6,500)
            for i in range(1,24): await t('touchMove',6+i*15,500)
            await t('touchEnd',0,0);await pg.wait_for_timeout(2500)
            print(way,'landed:',await pg.evaluate(ST),'| before:',before if way=='popup' else '-')
            await pg.screenshot(path=f'/tmp/t10_{way}.png')
        print(errs);await br.close()
asyncio.run(main())
