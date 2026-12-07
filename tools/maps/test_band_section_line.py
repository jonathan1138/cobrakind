import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,mob in [(390,844,True),(1280,900,False)]:
            ctx=await br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=mob,has_touch=mob)
            pg=await ctx.new_page()
            for H in ['modern','jobs','pinball']:
                await pg.goto('http://localhost:8765/#'+H);await pg.wait_for_timeout(2500)
                print(w,H,await pg.evaluate("""(()=>{const sp=document.querySelector('#band .split'),s=sp.getBoundingClientRect();const ha=sp.querySelector('.half.a>h3'),hb=sp.querySelector('.half.b>h3');
                  const line=Math.round(ha.getBoundingClientRect().bottom-s.top-9);const sw=[...sp.querySelectorAll('.sortw')].map(e=>e.getBoundingClientRect().bottom-s.top);
                  const cards=[...sp.querySelectorAll('.list')].map(l=>{const c=l.querySelector('.tick,.tickw,.bempty');return c?Math.round(c.getBoundingClientRect().top-s.top):null});
                  return {line,lineB:Math.round(hb.getBoundingClientRect().bottom-s.top-9),after:getComputedStyle(ha,'::after').content,sortToLine:Math.round(line-Math.max(...sw)),lineToCards:cards.map(c=>c-line),dvt:sp.style.getPropertyValue('--dvt'),glass:ha.parentElement.classList.contains('ghd')}})()"""))
            if w==390: await pg.goto('http://localhost:8765/#modern');await pg.wait_for_timeout(2500)
            await ctx.close()
        await br.close()
asyncio.run(main())
