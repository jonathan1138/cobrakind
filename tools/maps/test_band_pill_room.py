import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,mob in [(390,844,True),(360,780,True),(1280,900,False)]:
            ctx=await br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=mob,has_touch=mob)
            pg=await ctx.new_page()
            for H in ['modern','jobs']:
                await pg.goto('http://localhost:8765/#'+H);await pg.wait_for_timeout(2500)
                print(w,H,await pg.evaluate("""(()=>{const sp=document.querySelector('#band .split.hasmap'),m=sp.querySelector('.bmapc').getBoundingClientRect(),s=sp.getBoundingClientRect(),ha=sp.querySelector('.half.a>h3');
                  const tx=h=>{const n=[...h.childNodes].find(c=>c.nodeType===3&&c.textContent.trim());const r=document.createRange();r.selectNodeContents(n);return r.getBoundingClientRect()};const A=tx(ha);
                  const sw=ha.querySelector('.sortw').getBoundingClientRect();const sc=document.querySelector('#band .bscope');const scb=sc?sc.getBoundingClientRect().bottom:null;
                  return {pillTopVsBoardTop:Math.round(m.top-s.top),pillTopVsTabsBottom:scb==null?null:Math.round(m.top-scb),centreOffset:Math.round((m.top+m.bottom)/2-(A.top+A.bottom)/2),gapToSort:sw.top>A.bottom?Math.round(sw.top-m.bottom):null,h3pt:getComputedStyle(ha).paddingTop}})()"""))
            await ctx.close()
        await br.close()
asyncio.run(main())
