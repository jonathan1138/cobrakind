import asyncio,time
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        pg=await ctx.new_page();cdp=await ctx.new_cdp_session(pg)
        clk=[time.time()]
        async def t(type,x,y,dt=16):
            clk[0]+=dt/1000;await cdp.send('Input.dispatchTouchEvent',{'type':type,'timestamp':clk[0],'touchPoints':[] if type=='touchEnd' else [{'x':x,'y':y}]})
        await pg.goto('http://localhost:8765/#g-wii-14');await pg.wait_for_timeout(2300)
        await pg.evaluate("document.querySelector('[data-mapit]').click()");await pg.wait_for_timeout(2500)
        for jit in (0,2,4,6):
            await pg.evaluate("document.querySelector('#mpbox')._ckmap.closePopup();document.querySelectorAll('.maprow.on').forEach(r=>r.classList.remove('on'))")
            r=await pg.evaluate("(()=>{const r=document.querySelectorAll('.maprow')[1].getBoundingClientRect();return [r.left+60,r.top+r.height/2]})()")
            clk[0]=time.time()
            await t('touchStart',r[0],r[1]);await t('touchMove',r[0],r[1]+jit/2);await t('touchMove',r[0],r[1]+jit);await t('touchEnd',0,0,60)
            await pg.wait_for_timeout(1500)
            print('jitter',jit,'px -> row tap registered:',await pg.evaluate("!!document.querySelector('.maprow.on')"),'sheet open:',await pg.evaluate("!document.getElementById('intm').hidden"))
        await br.close()
asyncio.run(main())
