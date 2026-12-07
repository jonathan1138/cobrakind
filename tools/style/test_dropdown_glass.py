import asyncio
from playwright.async_api import async_playwright
JS="""(sel)=>{const e=[...document.querySelectorAll(sel)].find(x=>!x.hidden&&x.getClientRects().length);if(!e)return sel+' not open';const c=getComputedStyle(e);return [sel,c.backgroundColor,c.backdropFilter]}"""
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True);pg=await ctx.new_page()
        await pg.goto('http://localhost:8765/#g-snes-394');await pg.wait_for_timeout(2500)
        await pg.evaluate("(()=>{const b=document.querySelector('.chipddb');b.scrollIntoView({block:'center'});b.click()})()");await pg.wait_for_timeout(600)
        print(await pg.evaluate(JS,'.chipdd .menu'));await pg.screenshot(path='/tmp/dd_item.png')
        await pg.goto('http://localhost:8765/#all-games');await pg.wait_for_timeout(2500)
        await pg.evaluate("(()=>{const w=document.querySelector('.ssw');w.scrollIntoView({block:'center'});w.click()})()");await pg.wait_for_timeout(600)
        print(await pg.evaluate(JS,'.ckpick'));await pg.screenshot(path='/tmp/dd_pick.png')
        await pg.goto('http://localhost:8765/#games');await pg.wait_for_timeout(2500)
        await pg.evaluate("(()=>{const b=document.querySelector('#band .sortb');b.scrollIntoView({block:'center'});b.click()})()");await pg.wait_for_timeout(500)
        print(await pg.evaluate(JS,'#band .menu'));await pg.screenshot(path='/tmp/dd_band.png')
        ctx2=await br.new_context(viewport={'width':1280,'height':860});pg2=await ctx2.new_page()
        await pg2.goto('http://localhost:8765/#g-snes-394');await pg2.wait_for_timeout(2500)
        for b,sel in [('me','.memenu#mem'),('mk','#mkm'),('fav','#favm')]:
            await pg2.evaluate(f"(()=>{{document.body.click();const x=document.getElementById('{b}');x&&x.click()}})()");await pg2.wait_for_timeout(700)
            print(await pg2.evaluate(JS,sel))
        await br.close()
asyncio.run(main())
