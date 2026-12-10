import asyncio
from playwright.async_api import async_playwright
JS="""()=>{const out={};const q=(k,sel)=>{const e=document.querySelector(sel);if(e){const r=e.getBoundingClientRect();out[k]=[Math.round(r.left),Math.round(r.top+scrollY),Math.round(r.width),Math.round(r.height)]}};
q('ghead','.ghead');q('figs','.figs');q('ctl','.ghead .ctlrow')||0;q('gc','.ghead .gc');q('gp','.ghead .gp');q('book','.book');q('gi','.ghead .gi');q('art','.ghead>:first-child');return out}"""
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome');errs=[]
        for w,mob in ((1100,False),(1000,False),(1366,False),(390,True)):
            pg=await (await br.new_context(viewport={'width':w,'height':900},is_mobile=mob,has_touch=mob)).new_page()
            pg.on('pageerror',lambda e:errs.append(str(e)))
            for r in ['car-chevrolet-blazer','g-switch2-150','car-ford-mustang','pm-1','pkmn-base1-4','pkmn-sv3pt5-199','mtgc-2xm-1','mtgc-leb-233','arc-pacman','arc-sf2','phone-apple-iphone-16-pro','phone-motorola-razr-v3']:
                await pg.goto(f'http://localhost:8765/#{r}-market');await pg.wait_for_timeout(1300)
                a=await pg.evaluate(JS)
                await pg.locator('[data-mode="ratings"]:visible').first.click();await pg.wait_for_timeout(500)
                b=await pg.evaluate(JS)
                await pg.locator('[data-mode="market"]:visible').first.click();await pg.wait_for_timeout(500)
                c=await pg.evaluate(JS)
                diff={k:(a[k],b.get(k)) for k in a if k!='book' and a[k]!=b.get(k)}
                diff2={k:(a[k],c.get(k)) for k in a if a[k]!=c.get(k)}
                print(w,r,'mkt->rev diffs:',diff or 'none','| back:',diff2 or 'none','| book top',a.get('book',[0,0])[1],b.get('book',[0,0])[1])
        print('ERR',errs);await br.close()
asyncio.run(main())
