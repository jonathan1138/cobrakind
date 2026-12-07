import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,mob in [(390,844,True),(360,780,True),(1280,900,False)]:
            ctx=await br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=mob,has_touch=mob)
            pg=await ctx.new_page()
            for H in ['g-wii-14','g-ps5-556','g-snes-394']:
                await pg.goto('http://localhost:8765/#'+H);await pg.wait_for_timeout(2500)
                print(w,H,await pg.evaluate("""(()=>{const h=document.querySelector('#app .book>.bkh'),m=h&&h.querySelector('.smap .mapcta');if(!m)return 'no pill';
                  const ext=el=>{const r=document.createRange();r.selectNodeContents(el);const R=[...r.getClientRects()].filter(x=>x.width>0);return {l:Math.min(...R.map(x=>x.left)),r:Math.max(...R.map(x=>x.right)),t:Math.min(...R.map(x=>x.top)),b:Math.max(...R.map(x=>x.bottom))}};
                  const A=ext(h.querySelector('.ka')),B=ext(h.querySelector('.kb')),M=m.getBoundingClientRect();return {gapL:Math.round(M.left-A.r),gapR:Math.round(B.l-M.right),dy:Math.round(((M.top+M.bottom)/2-((A.t+A.b)/2+(B.t+B.b)/2)/2)*10)/10}})()"""))
            await ctx.close()
        await br.close()
asyncio.run(main())
