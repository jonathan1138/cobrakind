import asyncio,sys
from playwright.async_api import async_playwright
tag=sys.argv[1] if len(sys.argv)>1 else 'a'
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,mob,th in [(390,844,True,'light'),(390,844,True,'dark'),(1280,860,False,'dark')]:
            ctx=await br.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if mob else 1,is_mobile=mob,has_touch=mob)
            await ctx.add_init_script(f"try{{localStorage.setItem('ck.theme','{th}')}}catch(e){{}}")
            pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('http://localhost:8765/#u-dana-k');await pg.wait_for_timeout(2500)
            m=await pg.evaluate("""(()=>{const r=s=>{const e=document.querySelector(s);if(!e)return null;const b=e.getBoundingClientRect();return [Math.round(b.top),Math.round(b.height)]};return {head:r('.mhead'),act:r('.mhact .pa'),stats:r('.mstats'),tile:r('.mstats>div'),tabs:r('.mtabs2')}})()""")
            print(w,th,m,errs)
            await pg.screenshot(path=f'/tmp/mem_{tag}_{w}_{th}.png')
            await ctx.close()
        await br.close()
asyncio.run(main())
