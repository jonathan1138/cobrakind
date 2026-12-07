import asyncio,sys
from playwright.async_api import async_playwright
TAG=sys.argv[1]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        await ctx.add_init_script("localStorage.setItem('ck.theme','light')")
        pg=await ctx.new_page()
        await pg.goto('http://localhost:8765/#games');await pg.wait_for_timeout(2600);await pg.evaluate("scrollTo(0,520)");await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'/tmp/br_{TAG}_mc.png')
        await pg.goto('http://localhost:8765/#g-snes-394');await pg.wait_for_timeout(2600);await pg.evaluate("scrollTo(0,520)");await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'/tmp/br_{TAG}_l2.png')
        await pg.evaluate("document.querySelector('.mapcta').click()");await pg.wait_for_timeout(2500)
        await pg.screenshot(path=f'/tmp/br_{TAG}_map.png')
        await br.close()
asyncio.run(main())
