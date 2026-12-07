import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        await ctx.add_init_script("localStorage.setItem('ck.theme','light')")
        pg=await ctx.new_page();await pg.goto('http://localhost:8765/#games');await pg.wait_for_timeout(2500)
        await pg.screenshot(path='/tmp/hb2_top.png',clip={'x':0,'y':0,'width':390,'height':160})
        await pg.evaluate("scrollTo(0,640)");await pg.wait_for_timeout(500)
        await pg.screenshot(path='/tmp/hb2_scrolled.png',clip={'x':0,'y':0,'width':390,'height':420})
        await pg.evaluate("(()=>{const b=document.querySelector('#band .sortb');b.click()})()");await pg.wait_for_timeout(500)
        await pg.screenshot(path='/tmp/hb2_menu.png')
        await pg.goto('http://localhost:8765/#g-snes-394');await pg.wait_for_timeout(2500)
        await pg.evaluate("(()=>{const b=document.querySelector('.chipddb');b.scrollIntoView({block:'center'});b.click()})()");await pg.wait_for_timeout(600)
        await pg.screenshot(path='/tmp/hb2_item.png')
        await br.close()
asyncio.run(main())
