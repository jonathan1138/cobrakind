import asyncio
from playwright.async_api import async_playwright
U=['home','start-stuff','pinball','games','modern','cars','funko','consoles','makers','pmakers','peras','p-snes','m-electronics','m-aggregator','search','arcade','arcade-all','armakers','argenres','arc-pacman','admin-arcade','phones','phones-all','phones-brands','phones-brand-nokia','phones-years','phones-types','phone-apple-iphone','phone-samsung-galaxy-z-fold7','phone-motorola-dynatac-8000x','phone-nokia-3310','admin-phones']
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome');errs=[]
        for vp in [dict(viewport={'width':1366,'height':900}),dict(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)]:
            c=await br.new_context(**vp);await c.add_init_script("localStorage.setItem('ck.theme','light')");pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
            for u in U: await pg.goto('http://localhost:8765/#'+u);await pg.wait_for_timeout(900)
        print('ERR',errs);await br.close()
asyncio.run(main())
