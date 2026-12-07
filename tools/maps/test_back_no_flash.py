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
        await pg.goto('http://localhost:8765/#g-wii-14');await pg.wait_for_timeout(2300)
        await pg.tap('.mapcta');await pg.wait_for_timeout(2300)
        await pg.tap('.maprow:nth-child(4) .mrview');await pg.wait_for_timeout(1500)
        await pg.evaluate("""(()=>{window.__seen=[];const tick=()=>{const m=document.getElementById('intm');const u=document.querySelector('.ckunder .ulmodal');window.__seen.push([location.hash,!m.hidden,!!u,!!document.querySelector('#intm .leaflet-popup')]);if(window.__seen.length<400)requestAnimationFrame(tick)};requestAnimationFrame(tick)})()""")
        clk[0]=time.time();await t('touchStart',6,500)
        for i in range(1,14): await t('touchMove',6+i*15,500)
        await pg.screenshot(path='/tmp/t8_mid.png')
        for i in range(14,24): await t('touchMove',6+i*15,500)
        await t('touchEnd',0,0);await pg.wait_for_timeout(2500)
        seen=await pg.evaluate("window.__seen")
        # frames on the item page with neither the real map sheet nor its picture showing
        bad=[f for f in seen if f[0]=='#g-wii-14' and not f[1] and not f[2]]
        print('frames:',len(seen),'| on board with no map showing:',len(bad))
        print('end state:',seen[-1],await pg.evaluate("(document.querySelector('.maprow.on .mrt span')||{}).textContent"))
        await pg.screenshot(path='/tmp/t8_end.png')
        print(errs);await br.close()
asyncio.run(main())
