import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,mob in [(390,844,True),(1280,900,False)]:
            ctx=await br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=mob,has_touch=mob)
            pg=await ctx.new_page()
            await pg.goto('http://localhost:8765/#modern');await pg.wait_for_timeout(2500)
            print(w,await pg.evaluate("""(()=>{const fr=document.querySelector('#band .bframe').getBoundingClientRect(),sp=document.querySelector('#band .split'),a=sp.querySelector('.half.a'),b=sp.querySelector('.half.b'),la=a.querySelector('.list'),lb=b.querySelector('.list'),ta=la.querySelector('.tick,.tickw'),tb=lb.querySelector('.tick,.tickw');
             const R=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left-fr.left),Math.round(r.right-fr.left)]};const P=e=>{const c=getComputedStyle(e);return [c.paddingLeft,c.paddingRight,c.marginLeft,c.marginRight]};
             const tk=la.querySelector('a.tick');return {frameW:Math.round(fr.width),halfA:R(a),halfB:R(b),listA:[R(la),P(la)],listB:[R(lb),P(lb)],cardA:R(ta),cardB:R(tb),tickPad:P(tk),split:P(sp),halfAP:P(a),halfBP:P(b),frameP:P(document.querySelector('#band .bframe'))}})()"""))
            await ctx.close()
        await br.close()
asyncio.run(main())
