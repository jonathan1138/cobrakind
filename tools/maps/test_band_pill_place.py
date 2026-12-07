import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,mob in [(390,844,True),(360,780,True),(1280,900,False)]:
            ctx=await br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=mob,has_touch=mob)
            pg=await ctx.new_page()
            for H in ['games','modern','pinball','funko','jobs']:
                await pg.goto('http://localhost:8765/#'+H);await pg.wait_for_timeout(2500)
                r=await pg.evaluate("""(()=>{const sp=document.querySelector('#band .split.hasmap');if(!sp)return 'no map';const m=sp.querySelector('.bmapc').getBoundingClientRect();
                  const tx=h=>{const n=[...h.childNodes].find(c=>c.nodeType===3&&c.textContent.trim());const r=document.createRange();r.selectNodeContents(n);return r.getBoundingClientRect()};
                  const A=tx(sp.querySelector('.half.a>h3')),B=tx(sp.querySelector('.half.b>h3'));const sa=sp.querySelector('.half.a .sortw').getBoundingClientRect();
                  const la=(sa.top<A.bottom&&sa.bottom>A.top)?Math.max(A.right,sa.right):A.right;return [Math.round(m.left-la),Math.round(B.left-m.right),Math.round((m.top+m.bottom)/2-(A.top+A.bottom)/2)]})()""")
                print(w,H,'gap left/right, vertical offset:',r)
            await ctx.close()
        await br.close()
asyncio.run(main())
