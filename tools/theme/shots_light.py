import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,mob in [(390,844,True),(1280,860,False)]:
            ctx=await br.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if mob else 1,is_mobile=mob,has_touch=mob)
            await ctx.add_init_script("try{localStorage.setItem('ck.theme','light')}catch(e){}")
            pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            for H,y in [('g-snes-394',700 if mob else 520),('games',560 if mob else 380),('basket-s2',0),('search',0),('home',0)]:
                await pg.goto('http://localhost:8765/#'+H);await pg.wait_for_timeout(2600)
                await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(400)
                await pg.screenshot(path=f'/tmp/lm_{w}_{H}.png')
            await pg.goto('http://localhost:8765/#g-snes-394');await pg.wait_for_timeout(2500)
            await pg.evaluate("document.querySelector('.mapcta').click()");await pg.wait_for_timeout(2500)
            await pg.evaluate("document.querySelectorAll('.maprow')[1].click()");await pg.wait_for_timeout(1800)
            await pg.screenshot(path=f'/tmp/lm_{w}_map.png')
            await pg.evaluate("document.querySelector('#intm [data-close]').click()");await pg.wait_for_timeout(300)
            await pg.evaluate("scrollTo(0,0)");await pg.evaluate("document.getElementById('me').click()");await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'/tmp/lm_{w}_menu.png')
            print(w,errs)
            await ctx.close()
        await br.close()
asyncio.run(main())
