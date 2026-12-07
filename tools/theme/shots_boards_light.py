import asyncio,sys
from playwright.async_api import async_playwright
TAG=sys.argv[1]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,mob in [(390,844,True),(1280,860,False)]:
            ctx=await br.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if mob else 1,is_mobile=mob,has_touch=mob)
            await ctx.add_init_script("try{localStorage.setItem('ck.theme','light')}catch(e){}")
            pg=await ctx.new_page()
            for H,y in [('g-snes-394',560 if mob else 470),('games',520 if mob else 330)]:
                await pg.goto('http://localhost:8765/#'+H);await pg.wait_for_timeout(2600)
                await pg.evaluate(f"scrollTo(0,{y})");await pg.wait_for_timeout(400)
                await pg.screenshot(path=f'/tmp/lm4_{TAG}_{w}_{H}.png')
            await ctx.close()
        await br.close()
asyncio.run(main())
